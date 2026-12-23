#!/usr/bin/env python3
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
SPEC004_ROOT = SCRIPT_DIR.parent
REPO_ROOT = SPEC004_ROOT.parents[1]
SPEC003_SCRIPTS = REPO_ROOT / "harness" / "SPEC-003" / "scripts"
if str(SPEC003_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SPEC003_SCRIPTS))

from fiscal_engine import evaluate_fiscal_architecture

EVIDENCE_CLASSES = {"SYN", "DOC", "HIS", "EMP", "MOD", "LEG", "INF"}
ANC_CANONICAL_REF = "anc/inputs/propuesta-anc.md"
ANC_EMBEDDED_MODEL_REF = "anc/inputs/propuesta-anc.md#embedded_json"
FORBIDDEN_SECOP_FIELDS = {
    "proveedor_adjudicado", "documento_proveedor", "tipodocproveedor", "n_mero_de_cuenta",
    "nombre_representante_legal", "identificaci_n_representante_legal", "id_contrato",
}
OPEN_CLASSIFICATION = {
    "ambigua_A": ("DESIGN_OPTION_PENDING", "El método de elección del Presidente es una alternativa abierta."),
    "ambigua_C": ("STATUTORY_DELEGATION", "Las mayorías y plazos procedimentales son desarrollo legal."),
    "ambigua_F": ("STATUTORY_DELEGATION", "Las sanciones de bancada requieren desarrollo legal."),
    "ambigua_G": ("DESIGN_OPTION_PENDING", "El formato de listas es una opción legislativa abierta."),
    "ambigua_N": ("DESIGN_OPTION_PENDING", "El método concreto de selección de autoridades de control permanece abierto."),
    "ambigua_Q": ("TECHNICAL_IMPLEMENTATION", "Los protocolos operativos de excepciones requieren implementación técnica."),
}
ACCEPTANCE_DETAILS = {
    "C1": {
        "operational_distinction": "Gasto corriente permanente, conservación/mantenimiento, inversión bruta, formación de capital neto y obligaciones contingentes se evalúan por separado.",
        "linked_scenarios": ["FIS-03", "FIS-08"],
    },
    "C2": {
        "operational_distinction": "Hacienda administra finanzas; Planeación formula estrategia; el Gobierno arbitra y responde políticamente; la autoridad fiscal independiente evalúa sin formular presupuesto.",
        "linked_scenarios": ["FIS-05"],
    },
    "C3": {
        "operational_distinction": "Capacidades habilitantes y derechos se protegen con evaluación distributiva, territorial e intergeneracional; las excepciones tienen límites y retorno.",
        "linked_scenarios": ["FIS-01"],
    },
    "C4": {
        "operational_distinction": "Competencias, recursos, capacidades de ejecución y estabilización territorial se relacionan sin desconocer el régimen constitucional vigente.",
        "linked_scenarios": ["FIS-07"],
    },
    "C5": {
        "operational_distinction": "FIS-01 a FIS-08 registran escenario, secuencia, vulnerabilidad, consecuencia, salvaguardia y evidencia; la superación formal sigue pendiente.",
        "linked_scenarios": [f"FIS-{index:02d}" for index in range(1, 9)],
    },
}
VECTOR_MAP = {
    "memoria_C": ("PAR", ["GOV", "ADM"]),
    "memoria_N": ("CTRL", ["JUD", "CAP"]),
    "punto_unico_P": ("DIG", ["CTRL", "JUD", "ADM"]),
    "memoria_Q": ("SEC", ["INF", "ADM"]),
    "incentivo_mayoria_C": ("PAR", ["PTY", "GOV", "CTRL"]),
    "incentivo_ejecutivo_N": ("CTRL", ["GOV", "CAP"]),
}


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def now_iso():
    return datetime.now(timezone.utc).isoformat()


def read_csv(path):
    with Path(path).open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        return reader.fieldnames or [], list(reader)


def validate_execution_summary(counters, claimed_all_executed=False):
    errors = []
    indexed = counters.get("cases_indexed", 0)
    prepared = counters.get("cases_prepared", 0)
    executed = counters.get("cases_executed", 0)
    passed = counters.get("cases_passed", 0)
    failed = counters.get("cases_failed", 0)
    blocked = counters.get("cases_blocked", 0)
    skipped = counters.get("cases_skipped", 0)
    invalidated = counters.get("cases_invalidated_missing_evidence", 0)
    if "experiments_executed" in counters:
        errors.append("experiments_executed es ambiguo; usar contadores por clase de evidencia")
    if prepared > indexed:
        errors.append("cases_prepared no puede exceder cases_indexed")
    if executed > prepared:
        errors.append("cases_executed no puede exceder cases_prepared")
    if passed + failed > executed:
        errors.append("cases_passed + cases_failed excede cases_executed")
    if blocked + skipped + invalidated > indexed:
        errors.append("Los estados no ejecutados exceden cases_indexed")
    count_keys = [
        "cases_indexed", "cases_prepared", "cases_executed", "cases_passed", "cases_failed",
        "cases_blocked", "cases_skipped", "cases_invalidated_missing_evidence",
        "synthetic_experiments_executed", "datasets_reproduced", "formal_models_verified", "empirical_experiments_completed", "operational_tests_passed",
        "legal_reviews_signed",
    ]
    for key in count_keys:
        value = counters.get(key, 0)
        if not isinstance(value, int) or isinstance(value, bool) or value < 0:
            errors.append(f"{key} debe ser un entero no negativo")
    if claimed_all_executed and executed != indexed:
        errors.append("No se pueden reclamar todos los casos ejecutados")
    return errors


def validate_dataset_manifest(manifest):
    errors = []
    entries = []
    identifiers = set()
    for dataset in manifest.get("datasets", []):
        dataset_id = dataset.get("id", "sin_id")
        if dataset_id in identifiers:
            errors.append(f"Dataset duplicado: {dataset_id}")
        identifiers.add(dataset_id)
        path = REPO_ROOT / dataset.get("path", "")
        if not path.is_file():
            errors.append(f"{dataset_id}: no existe {dataset['path']}")
            continue
        if sha256_file(path) != dataset.get("sha256"):
            errors.append(f"{dataset_id}: hash no coincide")
        fields, rows = read_csv(path)
        if len(rows) != dataset.get("rows"):
            errors.append(f"{dataset_id}: número de filas no coincide")
        if fields != dataset.get("variables"):
            errors.append(f"{dataset_id}: variables no coinciden")
        if dataset_id == "EMP-SECOP-001" and not FORBIDDEN_SECOP_FIELDS.isdisjoint(fields):
            errors.append(f"{dataset_id}: contiene campos sensibles")
        if dataset.get("permitted_use", "DESCRIPTIVE_ONLY") != "DESCRIPTIVE_ONLY":
            errors.append(f"{dataset_id}: el uso permitido debe ser DESCRIPTIVE_ONLY")
        if dataset_id == "EMP-WB-FISCAL-001":
            for row in rows:
                if row.get("value_missing") not in {"true", "false"}:
                    errors.append(f"{dataset_id}: valor_missing inválido")
                    break
                if row["value_missing"] == "true" and row.get("value") != "":
                    errors.append(f"{dataset_id}: missing con valor")
                    break
                if row["value_missing"] == "false" and row.get("value") == "":
                    errors.append(f"{dataset_id}: valor presente vacío")
                    break
        entries.append({
            "dataset_id": dataset_id,
            "evidence_class": "EMP",
            "path": dataset["path"],
            "sha256": dataset["sha256"],
            "rows": len(rows),
            "variables": fields,
            "source": dataset.get("source", {}),
            "limitations": dataset.get("limitations", []),
            "permitted_use": dataset.get("permitted_use", "DESCRIPTIVE_ONLY"),
        })
    return errors, entries


def validate_source_register(register):
    errors = []
    identifiers = set()
    for source in register.get("sources", []):
        source_id = source.get("id", "sin_id")
        if source_id in identifiers:
            errors.append(f"Fuente duplicada: {source_id}")
        identifiers.add(source_id)
        if source.get("evidence_class") not in EVIDENCE_CLASSES:
            errors.append(f"{source_id}: clase de evidencia inválida")
        if not source.get("url"):
            errors.append(f"{source_id}: falta URL")
        if source.get("legal_review_required") and not source.get("limitations"):
            errors.append(f"{source_id}: revisión jurídica sin limitaciones")
    return errors


def extract_source_blocks(path):
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    blocks = {}
    section = ""
    index = 0
    while index < len(lines):
        line = lines[index]
        if line.startswith("## "):
            section = line[3:].strip()
        match = re.match(r"^Artículo\s+([A-Z]|\d+)\.\s+(.+)$", line)
        if not match:
            index += 1
            continue
        article_id = match.group(1)
        block_lines = [line]
        end = index + 1
        while end < len(lines):
            next_line = lines[end]
            if not next_line.strip() or next_line.startswith("## ") or re.match(r"^Artículo\s+(?:[A-Z]|\d+)\.", next_line):
                break
            block_lines.append(next_line)
            end += 1
        blocks[article_id] = {
            "id": article_id,
            "title": match.group(2).split(". ", 1)[0].rstrip("."),
            "text": "\n".join(block_lines).strip(),
            "section": section,
            "line": index + 1,
        }
        index = end
    return blocks


def scenario_log(case_id, family, variant, status, assumptions, events, outcome, evidence_class="SYN"):
    return {
        "case_id": case_id,
        "family": family,
        "variant": variant,
        "status": status,
        "evidence_class": evidence_class,
        "assumptions": assumptions,
        "events": [{"step": index + 1, "event": event} for index, event in enumerate(events)],
        "outcome": outcome,
        "validation_state": "SYNTHETIC_EXECUTED",
        "dataset_reproduced": False,
        "formal_verified": False,
        "operational_test_passed": False,
        "legal_review_signed": False,
        "formal_validation": False,
    }


def build_scenarios(fiscal_report):
    logs = []
    mx_definitions = {
        "MX-01": ("Mayoría y control de agenda", 0.75, 0.45),
        "MX-02": ("Coalición y contratación", 0.70, 0.50),
        "MX-03": ("Emergencia y registros", 0.80, 0.40),
        "MX-04": ("Captura y recuperación", 0.85, 0.35),
    }
    for case_id, (name, pressure_b, detection_b) in mx_definitions.items():
        for variant in ["A", "B", "C", "strengthened_detection", "compromised_oversight"]:
            pressure = {"A": 0.20, "B": pressure_b, "C": 0.90}.get(variant, pressure_b)
            detection = {"A": 0.80, "B": detection_b, "C": 0.20}.get(variant, detection_b)
            if variant == "strengthened_detection":
                detection = 0.95
            if variant == "compromised_oversight":
                detection = 0.10
            captured = pressure > detection
            status = "FAIL_SYNTHETIC" if captured else "PASS_SYNTHETIC"
            events = [
                f"{name}: presión adversarial={pressure:.2f}",
                f"Capacidad de detección={detection:.2f}",
                "Captura detectada" if captured else "Control efectivo",
            ]
            logs.append(scenario_log(
                case_id, "MX", variant, status,
                ["Modelo determinista sintético; no calibración de payoffs.", "La presión y detección son supuestos explícitos."],
                events,
                {"captured": captured, "mechanism": "pressure > detection" if captured else "pressure <= detection"},
            ))
    for item in fiscal_report.get("scenarios", []):
        logs.append(scenario_log(
            item["id"], "FIS", "synthetic", item["status"],
            ["Controles fiscales declarados en el modelo; no validación jurídica ni comprobación experimental."],
            item.get("sequence", []),
            {"vulnerability": item["vulnerability"], "consequence": item["consequence"], "safeguard": item["safeguard"]},
        ))
    logs.extend([
        scenario_log(
            "REC-01", "REC", "independent", "PASS_SYNTHETIC",
            ["Autoridad independiente y custodia distribuida declaradas como supuestos sintéticos."],
            ["Compromiso parcial", "Detección independiente", "Contención sin excepción permanente", "Restauración de custodia", "Verificación de ausencia de punto único"],
            {"detected": True, "contained": True, "recovered": True, "real_architecture_validated": False},
        ),
        scenario_log(
            "REC-01", "REC", "compromised", "FAIL_SYNTHETIC",
            ["Variante adversarial con recuperación dependiente de la autoridad investigada."],
            ["Compromiso parcial", "Detección dependiente", "Contención insuficiente", "Recuperación no independiente"],
            {"detected": False, "contained": False, "recovered": False, "real_architecture_validated": False},
        ),
    ])
    return logs


def summarize_scenarios(logs, empirical_datasets=0, experiment_summary=None):
    by_case = {}
    for log in logs:
        by_case.setdefault(log["case_id"], []).append(log)
    passed = sum(all(log["status"] == "PASS_SYNTHETIC" for log in items) for items in by_case.values())
    failed = len(by_case) - passed
    experiment_summary = experiment_summary or {}
    counters = {
        "cases_indexed": len(by_case),
        "cases_prepared": len(by_case),
        "cases_executed": len(by_case),
        "cases_passed": passed,
        "cases_failed": failed,
        "cases_blocked": 0,
        "cases_skipped": 0,
        "cases_invalidated_missing_evidence": 0,
        "synthetic_experiments_executed": experiment_summary.get("synthetic_experiments_executed", 0),
        "datasets_reproduced": experiment_summary.get("datasets_reproduced", 0),
        "formal_models_verified": experiment_summary.get("formal_models_verified", 0),
        "empirical_experiments_completed": experiment_summary.get("empirical_experiments_completed", 0),
        "operational_tests_passed": experiment_summary.get("operational_tests_passed", 0),
        "legal_reviews_signed": experiment_summary.get("legal_reviews_signed", 0),
        "scenario_runs_executed": len(logs),
        "historical_replays_executed": 0,
        "empirical_datasets_descriptivos": empirical_datasets,
    }
    return counters, by_case


def build_acceptance_matrix(fiscal_report, logs):
    scenario_status = {}
    for log in logs:
        if log["family"] == "FIS":
            scenario_status[log["case_id"]] = log["status"]
    matrix = []
    for criterion in fiscal_report.get("criteria", []):
        details = ACCEPTANCE_DETAILS.get(criterion["id"], {})
        linked = details.get("linked_scenarios", [])
        matrix.append({
            "id": criterion["id"],
            "name": criterion["name"],
            "synthetic_status": criterion["status"],
            "formal_status": "PENDING",
            "superada_formalmente": False,
            "operational_distinction": details.get("operational_distinction", ""),
            "required_controls": criterion.get("required_controls", []),
            "covered_controls": criterion.get("covered_controls", []),
            "partial_controls": criterion.get("partial_controls", []),
            "missing_controls": criterion.get("missing_controls", []),
            "linked_scenarios": linked,
            "scenario_statuses": {scenario: scenario_status.get(scenario, "NOT_EXECUTED") for scenario in linked},
            "required_evidence": criterion.get("required_evidence", ""),
        })
    return matrix


def vector_for(finding_id):
    if finding_id in VECTOR_MAP:
        primary, secondary = VECTOR_MAP[finding_id]
        return {"primary": primary, "secondary": secondary}
    if finding_id.startswith("fiscal_"):
        return {"primary": "FISC", "secondary": ["CTRL", "ADM"]}
    return {"primary": "GOV", "secondary": []}


def build_findings(anc_report, fiscal_report, source_blocks):
    recommendations = {item["failure_id"]: item for item in anc_report.get("recommendations", [])}
    active = []
    rejected = []
    for failure in anc_report.get("failures", []):
        finding_id = failure["id"]
        recommendation = recommendations.get(finding_id, {})
        source_text = recommendation.get("source_text") or finding_id
        source_refs = [
            ANC_CANONICAL_REF,
            ANC_EMBEDDED_MODEL_REF,
            f"harness/SPEC-003/reports/anc/security-report.json#failures/{finding_id}",
        ]
        if recommendation.get("source_location"):
            source_refs.insert(0, f"anc/inputs/propuesta-anc.md#{recommendation['source_location']}")
        base = {
            "finding_id": finding_id,
            "vector_id": vector_for(finding_id),
            "affected_clause": source_text,
            "requirement_status": "TECHNICAL_IMPLEMENTATION",
            "severity": "MODERATE",
            "confidence": "PLAUSIBLE",
            "evidence_class": "SYN" if failure["type"] == "incentivo_cruzado" else "MOD",
            "source_refs": source_refs,
            "observation": recommendation.get("problem") or failure["improvement_vector"],
            "causal_mechanism": recommendation.get("mechanism") or " → ".join(failure["causal_chain"]),
            "existing_controls": "Controles declarados en el modelo; eficacia no demostrada experimentalmente.",
            "control_failure": recommendation.get("effects") or failure["improvement_vector"],
            "detection_path": "Revisar el artículo, el modelo y los registros de evidencia.",
            "containment_path": "Órganos de control con acceso independiente.",
            "recovery_path": "Restaurar competencias y custodia mediante procedimientos ordinarios.",
            "residual_risk": "Persiste hasta validación jurídica, experimental y de recuperación.",
            "recommended_change": recommendation.get("correction") or failure["improvement_vector"],
            "test_cases": ["REC-01", "META-15"],
            "unresolved_questions": ["Revisión jurídica especializada.", "Validación experimental con datasets reales.", "Prueba de recuperación independiente."],
            "execution_record": f"harness/SPEC-003/reports/anc/security-report.json#failures/{finding_id}",
            "sensitivity_analysis": {},
            "lineage_status": "UNRESOLVED",
        }
        if finding_id in OPEN_CLASSIFICATION:
            status, reason = OPEN_CLASSIFICATION[finding_id]
            rejected.append({
                **base,
                "finding_type": "FALSE_POSITIVE",
                "requirement_status": status,
                "evidence_class": "DOC",
                "rejection_reason": reason,
                "lineage_status": "REJECTED_WITH_REASON",
            })
        else:
            active.append({**base, "finding_type": "DESIGN_DEFECT" if failure["type"] != "incentivo_cruzado" else "CAPTURE_VECTOR"})
    for criterion in fiscal_report.get("criteria", []):
        if criterion["status"] == "PASS_SYNTHETIC":
            continue
        finding_id = f"fiscal_{criterion['id']}"
        rule_ids = criterion.get("rule_ids", [])
        source_text = next((source_blocks[rule]["text"] for rule in rule_ids if rule in source_blocks), criterion["finding"])
        active.append({
            "finding_id": finding_id,
            "vector_id": vector_for(finding_id),
            "affected_clause": source_text,
            "finding_type": "TECHNICAL_IMPLEMENTATION",
            "requirement_status": "TECHNICAL_IMPLEMENTATION",
            "severity": "MODERATE",
            "confidence": "PLAUSIBLE",
            "evidence_class": "MOD",
            "source_refs": ["anc/inputs/propuesta-anc.md#/fiscal_architecture/criteria", ANC_CANONICAL_REF],
            "observation": criterion["finding"],
            "causal_mechanism": f"Controles parciales: {criterion['partial_controls']}; faltantes: {criterion['missing_controls']}.",
            "existing_controls": "Controles fiscales declarados; operación no verificada.",
            "control_failure": "La evidencia requerida no está completa.",
            "detection_path": "Revisar controles y fuentes del bloque fiscal.",
            "containment_path": "Evaluación fiscal independiente y órganos de control.",
            "recovery_path": "Completar controles y validación antes de consolidar.",
            "residual_risk": "Criterio no superado formalmente.",
            "recommended_change": criterion["required_evidence"],
            "test_cases": [item["id"] for item in fiscal_report.get("scenarios", [])],
            "unresolved_questions": ["Revisión jurídica especializada.", "Validación experimental con datasets reales."],
            "execution_record": "harness/SPEC-003/reports/anc/fiscal-report.json",
            "sensitivity_analysis": {},
            "lineage_status": "UNRESOLVED",
        })
    for scenario in fiscal_report.get("scenarios", []):
        if scenario["status"] == "PASS_SYNTHETIC":
            continue
        finding_id = f"fiscal_{scenario['id']}"
        active.append({
            "finding_id": finding_id,
            "vector_id": vector_for(finding_id),
            "affected_clause": f"Escenario {scenario['id']}",
            "finding_type": "ADVERSARIAL_GAP",
            "requirement_status": "TECHNICAL_IMPLEMENTATION",
            "severity": "MODERATE",
            "confidence": "SPECULATIVE",
            "evidence_class": "SYN",
            "source_refs": ["anc/inputs/propuesta-anc.md#/fiscal_architecture/scenarios", ANC_CANONICAL_REF],
            "observation": scenario["vulnerability"],
            "causal_mechanism": scenario["consequence"],
            "existing_controls": "Controles parciales declarados en el modelo.",
            "control_failure": ", ".join(scenario["partial_controls"] + scenario["missing_controls"]),
            "detection_path": "Ejecutar el escenario con registros y supuestos.",
            "containment_path": "Salvaguardas fiscales independientes.",
            "recovery_path": scenario["safeguard"],
            "residual_risk": "El escenario no supera los controles requeridos.",
            "recommended_change": scenario["safeguard"],
            "test_cases": [scenario["id"]],
            "unresolved_questions": ["Validación formal FIS.", "Revisión jurídica y experimental."],
            "execution_record": "harness/SPEC-003/reports/anc/fiscal-report.json",
            "sensitivity_analysis": {"status": scenario["status"]},
            "lineage_status": "UNRESOLVED",
        })
    return active, rejected


def validate_finding(finding):
    required = {
        "finding_id", "vector_id", "affected_clause", "finding_type", "requirement_status",
        "severity", "confidence", "evidence_class", "source_refs", "observation", "lineage_status",
    }
    errors = []
    missing = required - finding.keys()
    if missing:
        errors.append(f"{finding.get('finding_id')}: faltan {sorted(missing)}")
    if finding.get("evidence_class") not in EVIDENCE_CLASSES:
        errors.append(f"{finding.get('finding_id')}: evidencia inválida")
    if not finding.get("source_refs"):
        errors.append(f"{finding.get('finding_id')}: faltan fuentes")
    return errors


def build_gates(context):
    empirical_ok = not context["dataset_errors"] and len(context["empirical_entries"]) >= 2
    scenarios_ok = context["scenario_runs_executed"] > 0 and context["scenario_inventory_complete"]
    gates = [
        {"gate": "G0", "stage": "Ingesta y parsing", "status": "PASS" if context["inputs_valid"] else "BLOCKED", "output": "Mapa de documentos, hashes y versiones."},
        {"gate": "G1", "stage": "Normalización de requisitos", "status": "PASS" if context["requirements_normalized"] else "BLOCKED", "output": "Requisitos clasificados con trazabilidad de fuente."},
        {"gate": "G2", "stage": "Análisis de dependencias constitucionales", "status": "PASS" if not context["dependency_cycles"] else "FAIL", "output": f"Ciclos: {context['dependency_cycles']}."},
        {"gate": "G3", "stage": "Modelado de amenazas", "status": "PASS" if scenarios_ok else "BLOCKED", "output": "Inventario de escenarios MX, FIS y REC."},
        {"gate": "G4", "stage": "Validación histórica y empírica", "status": "PASS" if empirical_ok else "BLOCKED", "output": "Registro EMP reproducible y descriptivo; validación causal y con microdatos pendiente.", "scope": "DESCRIPTIVE_ONLY", "limitations": context["empirical_limitations"]},
        {"gate": "G5", "stage": "Simulaciones y pruebas de estrés", "status": "PASS" if scenarios_ok else "BLOCKED", "output": f"{context['scenario_runs_executed']} ejecuciones sintéticas de escenarios con supuestos y registros.", "scope": "SYN", "limitations": ["Sin calibración de payoffs ni validación formal FIS."]},
        {"gate": "G6", "stage": "Análisis de recuperación", "status": "PASS" if context.get("recovery_operational_valid") else "BLOCKED", "output": "Prueba operativa de recuperación observada con tres dominios, RTO/RPO, hashes y testigo independiente." if context.get("recovery_operational_valid") else "REC-01 de recuperación sintética ejecutado; la recuperación independiente de la arquitectura real no está demostrada.", "scope": "INF" if context.get("recovery_operational_valid") else "SYN", "limitations": [] if context.get("recovery_operational_valid") else ["Falta evidencia operativa de recuperación de la arquitectura real."]},
        {"gate": "G7", "stage": "Validación de hallazgos", "status": "PASS" if context.get("legal_review_valid") else "BLOCKED", "output": "Concepto jurídico escrito y firmado por especialistas; no equivale a certificación definitiva." if context.get("legal_review_valid") else "Revisión jurídica especializada pendiente; no se afirma validación jurídica.", "scope": "LEG", "limitations": [] if context.get("legal_review_valid") else ["No se afirma verificación jurídica especializada."]},
        {"gate": "G8", "stage": "Generación de reportes", "status": "PASS" if context["report_consistent"] else "BLOCKED", "output": "Reportes humano y máquina generados con hallazgos consistentes."},
    ]
    return gates


def run_meta_tests(context):
    checks = [
        ("META-01", context["inputs_valid"], "Inputs legibles y localizables."),
        ("META-02", not context["dataset_errors"], "Hashes, filas y variables EMP validados."),
        ("META-03", not context["source_errors"], "Registro documental válido."),
        ("META-04", context["secop_privacy"], "SECOP sin campos sensibles."),
        ("META-05", context["missingness_valid"], "Missing de Banco Mundial consistente."),
        ("META-06", context["evidence_classes_valid"], "Clases de evidencia válidas."),
        ("META-07", not context["counter_errors"], "Contadores consistentes."),
        ("META-08", context["contradictory_counters_rejected"], "Contadores contradictorios rechazados."),
        ("META-09", context["scenario_inventory_complete"], "Inventario MX/FIS/REC completo."),
        ("META-10", context["scenario_assumptions_complete"], "Todos los runs declaran supuestos."),
        ("META-11", context["fis_ids_complete"], "FIS-01 a FIS-08 presentes."),
        ("META-12", context["mx_variants_complete"], "Variantes A/B/C presentes en MX."),
        ("META-13", context["recovery_independent_present"], "REC-01 independiente presente."),
        ("META-14", context["universal_score_is_none"], "No hay puntuación universal."),
        ("META-15", context["findings_traceable"], "Hallazgos con fuentes."),
        ("META-16", context["open_choices_rejected"], "Opciones legítimas no son defectos activos."),
        ("META-17", context["fiscal_coverage_complete"], "Cinco criterios y ocho FIS cubiertos."),
        ("META-18", context.get("acceptance_matrix_valid", False), "Matriz C1–C5 distingue estado sintético y formal pendiente."),
        ("META-19", context.get("source_references_valid", False), "Manifiesto, hallazgos y documentación usan el input ANC canónico y referencias existentes."),
        ("META-20", context.get("protocols_valid", False), "Contratos FIS, REC, jurídico y de evidencia son completos y no anticipan aprobaciones."),
        ("META-21", not context.get("experiment_errors", []), "Los contadores separan ejecución sintética, datasets, formal, operativa, empíricos y jurídica."),
    ]
    return [{"id": identifier, "status": "PASS" if passed else "FAIL", "evidence_class": "SYN", "observation": observation} for identifier, passed, observation in checks]
