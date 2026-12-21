#!/usr/bin/env python3
import copy
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

from spec004_engine import (
    dependency_analysis,
    run_meta_tests,
    sha256_file,
    validate_execution_summary,
    validate_finding,
)
from spec004_reporting import (
    build_acceptance,
    build_corrective_requirements,
    build_evidence_register,
    build_gates,
    build_metrics,
    build_regression_plan,
    build_traceability,
    build_vector_report,
    render_report,
    validate_report_consistency,
)

SCRIPT_DIR = Path(__file__).resolve().parent
SPEC004_ROOT = SCRIPT_DIR.parent
REPO_ROOT = SPEC004_ROOT.parents[1]
REPORTS_DIR = SPEC004_ROOT / "reports"
ANC_REPORT = REPO_ROOT / "harness" / "SPEC-003" / "reports" / "anc" / "security-report.json"
ANC_MODEL = REPO_ROOT / "anc" / "inputs" / "propuesta-anc.model.json"
ANC_INPUT = REPO_ROOT / "anc" / "inputs" / "propuesta-anc.md"
SPEC003_MANIFEST = REPO_ROOT / "harness" / "SPEC-003" / "manifest.json"
SPEC003_VALIDATION = REPO_ROOT / "harness" / "SPEC-003" / "reports" / "validation-latest.json"
SPEC003_HISTORICAL = REPO_ROOT / "harness" / "SPEC-003" / "reports" / "historical" / "summary.json"
SPEC003_GAMES = REPO_ROOT / "harness" / "SPEC-003" / "reports" / "games" / "summary.json"
SPEC003_EXPERIMENTS = REPO_ROOT / "harness" / "SPEC-003" / "reports" / "experiments" / "summary.json"
SPEC004_SPEC = REPO_ROOT / "specs" / "SPEC-004" / "specification.md"
HARNESS_VERSION = "0.1.0"

REQUIREMENT_CLASSIFICATION = {
    "A": ("DESIGN_OPTION_PENDING", "El método de elección del Presidente queda abierto; las competencias de dirección del Gobierno se desarrollan en B y C."),
    "B": ("REQUIRED_DEFINED", "La dirección política y administrativa del Gobierno está asignada al Primer Ministro."),
    "C": ("STATUTORY_DELEGATION", "Las mayorías, plazos y garantías procedimentales pueden desarrollarse por ley sin dejar indeterminada la competencia."),
    "D": ("REQUIRED_DEFINED", "Los derechos de oposición y fiscalización están formulados como garantías."),
    "E": ("REQUIRED_DEFINED", "La responsabilidad programática de partidos y coaliciones está definida."),
    "F": ("STATUTORY_DELEGATION", "Las sanciones de bancada requieren desarrollo legal con tipicidad y debido proceso."),
    "G": ("DESIGN_OPTION_PENDING", "El formato de listas es una opción legislativa abierta, no un defecto constitucional por sí mismo."),
    "H": ("DESIGN_OPTION_PENDING", "El horizonte de planeación es una alternativa de diseño sujeta a evaluación."),
    "I": ("TECHNICAL_IMPLEMENTATION", "La evaluación independiente requiere desarrollo técnico y metodológico, no una nueva autoridad constitucional."),
    "J": ("TECHNICAL_IMPLEMENTATION", "Los parámetros fiscales pueden desarrollarse por ley con evidencia periódica."),
    "K": ("DESIGN_OPTION_PENDING", "La composición y nominación del evaluador fiscal son alternativas abiertas."),
    "L": ("STATUTORY_DELEGATION", "La calidad tributaria requiere desarrollo legal y evaluación periódica."),
    "M": ("REQUIRED_DEFINED", "La autonomía judicial está formulada como principio institucional."),
    "N": ("DESIGN_OPTION_PENDING", "El método concreto de selección de autoridades de control permanece abierto, sin presumir captura."),
    "O": ("REQUIRED_DEFINED", "La trazabilidad de decisiones de alto impacto está definida."),
    "P": ("REQUIRED_DEFINED", "La soberanía digital exige custodia distribuida y alternativas operativas."),
    "Q": ("TECHNICAL_IMPLEMENTATION", "Los protocolos de excepciones y seguridad requieren implementación operativa y legal."),
    "R": ("REQUIRED_DEFINED", "La continuidad y recuperación institucional están formuladas como requisitos."),
}

OPEN_CLASSIFICATION = {
    "ambigua_A": ("DESIGN_OPTION_PENDING", "El método de elección del Presidente es una alternativa abierta; no se clasifica como defecto sin evidencia de indeterminación de competencias."),
    "ambigua_C": ("STATUTORY_DELEGATION", "Las mayorías y plazos procedimentales son desarrollo legal; la competencia de investidura está asignada."),
    "ambigua_F": ("STATUTORY_DELEGATION", "Las sanciones de bancada requieren desarrollo legal; no se presume un defecto constitucional."),
    "ambigua_G": ("DESIGN_OPTION_PENDING", "La elección entre listas abiertas, cerradas o mixtas es una decisión legislativa legítima."),
    "ambigua_N": ("DESIGN_OPTION_PENDING", "El método concreto de selección de autoridades de control permanece abierto y requiere evidencia comparativa."),
    "ambigua_Q": ("TECHNICAL_IMPLEMENTATION", "Los protocolos operativos de excepciones no son, por sí solos, ambigüedad constitucional bloqueante."),
}

ACTIVE_MAP = {
    "memoria_C": {
        "vectors": ("PAR", ["GOV", "ADM"]),
        "type": "DESIGN_DEFECT",
        "status": "REQUIRED_DEFINED",
        "severity": "MODERATE",
        "confidence": "PLAUSIBLE",
        "evidence": "MOD",
        "legal": "Estatutario y operativo",
        "tests": ["REC-01", "META-15", "META-17"],
    },
    "memoria_N": {
        "vectors": ("CTRL", ["JUD", "CAP"]),
        "type": "DESIGN_DEFECT",
        "status": "REQUIRED_DEFINED",
        "severity": "MODERATE",
        "confidence": "PLAUSIBLE",
        "evidence": "MOD",
        "legal": "Constitucional con desarrollo legal",
        "tests": ["REC-01", "META-10", "META-15"],
    },
    "memoria_Q": {
        "vectors": ("SEC", ["INF", "ADM"]),
        "type": "DESIGN_DEFECT",
        "status": "REQUIRED_DEFINED",
        "severity": "MODERATE",
        "confidence": "PLAUSIBLE",
        "evidence": "MOD",
        "legal": "Estatutario y operativo",
        "tests": ["REC-01", "META-05", "META-15"],
    },
    "punto_unico_P": {
        "vectors": ("DIG", ["CTRL", "JUD", "ADM"]),
        "type": "DEPENDENCY_RISK",
        "status": "REQUIRED_DEFINED",
        "severity": "HIGH",
        "confidence": "PLAUSIBLE",
        "evidence": "MOD",
        "legal": "Constitucional con implementación técnica",
        "tests": ["META-09", "META-10", "REC-01"],
    },
    "incentivo_mayoria_C": {
        "vectors": ("PAR", ["PTY", "GOV", "CTRL"]),
        "type": "CAPTURE_VECTOR",
        "status": "TECHNICAL_IMPLEMENTATION",
        "severity": "MODERATE",
        "confidence": "SPECULATIVE",
        "evidence": "SYN",
        "legal": "Constitucional con desarrollo legal",
        "tests": ["ST-SENS-01", "META-07", "META-08"],
    },
    "incentivo_ejecutivo_N": {
        "vectors": ("CTRL", ["GOV", "CAP"]),
        "type": "CAPTURE_VECTOR",
        "status": "TECHNICAL_IMPLEMENTATION",
        "severity": "MODERATE",
        "confidence": "SPECULATIVE",
        "evidence": "SYN",
        "legal": "Constitucional con desarrollo legal",
        "tests": ["ST-SENS-01", "META-07", "META-08"],
    },
}

CONTAINMENT = {
    "PAR": "Cámara de Representantes y revisión judicial existente",
    "GOV": "Autoridades de gobierno y control parlamentario existentes",
    "CTRL": "Corte Constitucional y órganos de control con acceso independiente",
    "SEC": "Autoridades competentes y revisión judicial existente",
    "DIG": "Custodios independientes y autoridad de revisión existente",
}


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def extract_source_blocks(path):
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    blocks = {}
    section = ""
    index = 0
    while index < len(lines):
        line = lines[index]
        if line.startswith("## "):
            section = line[3:].strip()
        match = re.match(r"^Artículo\s+([A-Z])\.\s+(.+)$", line)
        if not match:
            index += 1
            continue
        article_id = match.group(1)
        block_lines = [line]
        end = index + 1
        while end < len(lines):
            next_line = lines[end]
            if not next_line.strip() or next_line.startswith("## ") or re.match(r"^Artículo\s+[A-Z]\.", next_line):
                break
            block_lines.append(next_line)
            end += 1
        title = match.group(2).split(". ", 1)[0].rstrip(".")
        blocks[article_id] = {
            "id": article_id,
            "title": title,
            "text": "\n".join(block_lines).strip(),
            "section": section,
            "line": index + 1,
        }
        index = end
    return blocks


def apply_model_modifications(model):
    rules = copy.deepcopy(model["rules"])
    by_id = {rule["id"]: rule for rule in rules}
    for modification in model.get("modifications", []):
        rule = by_id[modification["rule_id"]]
        rule["ambiguity"] = round(max(0.0, rule.get("ambiguity", 0) - modification.get("ambiguity_reduction", 0)), 4)
        reduction = modification.get("single_point_of_failure_reduction", 0)
        rule["single_point_of_failure_reduction"] = rule.get("single_point_of_failure_reduction", 0) + reduction
        if rule["single_point_of_failure_reduction"] >= 1:
            rule["single_point_of_failure"] = False
        rule["memory_improvement"] = rule.get("memory_improvement", 0) + modification.get("memory_improvement", 0)
    return rules


def normalize_requirements(model, source_blocks):
    normalized = []
    for rule in model["rules"]:
        rule_id = rule["id"]
        status, rationale = REQUIREMENT_CLASSIFICATION[rule_id]
        source = source_blocks.get(rule_id)
        normalized.append({
            "rule_id": rule_id,
            "title": rule["name"],
            "requirement_status": status,
            "rationale": rationale,
            "affected_clause": source["text"] if source else rule["name"],
            "source_refs": [
                f"anc/inputs/propuesta-anc.md#line-{source['line']}" if source else "anc/inputs/propuesta-anc.md",
                f"anc/inputs/propuesta-anc.model.json#rules/{rule_id}",
            ],
            "is_design_option": status in {"DESIGN_OPTION_PENDING", "STATUTORY_DELEGATION", "REGULATORY_DELEGATION", "TECHNICAL_IMPLEMENTATION", "NOT_APPLICABLE"},
        })
    return normalized


def source_reference(rule_id, failure_id, source):
    references = [
        f"anc/inputs/propuesta-anc.model.json#rules/{rule_id}",
        f"harness/SPEC-003/reports/anc/security-report.json#failures/{failure_id}",
    ]
    if source:
        references.insert(0, f"anc/inputs/propuesta-anc.md#line-{source['line']}")
    else:
        references.insert(0, "anc/inputs/propuesta-anc.md")
    return references


def sensitivity_analysis(model, failure):
    if failure["type"] != "incentivo_cruzado":
        return []
    rule_id, actor = failure["evidence"]
    incentive = next(
        item for item in model["incentives"]
        if item["rule_id"] == rule_id and item["actor"] == actor
    )
    payoff = incentive["capture_payoff"]
    cost = incentive["detection_cost"]
    configurations = [
        ("base", payoff, cost),
        ("high_capture_benefit", min(1.0, payoff + 0.2), cost),
        ("compromised_oversight", payoff, max(0.0, cost - 0.2)),
        ("strengthened_detection", payoff, max(cost, payoff)),
    ]
    analyses = []
    for name, capture_payoff, detection_cost in configurations:
        analyses.append({
            "scenario": name,
            "capture_payoff": round(capture_payoff, 4),
            "detection_cost": round(detection_cost, 4),
            "result": "CAPTURE_VECTOR" if capture_payoff > detection_cost else "NO_INCENTIVE_FAILURE_UNDER_MODEL",
        })
    return {
        "assumption_sensitive": True,
        "method": "Comparación de configuraciones de payoff y compromiso de oversight; no equilibrium prædefinido.",
        "analyses": analyses,
    }


def make_active_finding(failure, recommendation, model, source_blocks):
    config = ACTIVE_MAP[failure["id"]]
    rule_id = failure["evidence"][0]
    source = recommendation.get("source") or source_blocks.get(rule_id)
    primary, secondary = config["vectors"]
    finding = {
        "finding_id": failure["id"],
        "vector_id": {"primary": primary, "secondary": secondary},
        "affected_clause": source["text"] if source else recommendation["article"],
        "finding_type": config["type"],
        "requirement_status": config["status"],
        "severity": config["severity"],
        "confidence": config["confidence"],
        "evidence_class": config["evidence"],
        "source_refs": source_reference(rule_id, failure["id"], source),
        "observation": recommendation["problem"] + " Resultado derivado del modelo sintético; no prueba desempeño empírico.",
        "causal_mechanism": recommendation["mechanism"],
        "preconditions": [
            "Supuestos sintéticos del modelo ANC.",
            "El escenario no atribuye culpabilidad a actores políticos, económicos o nacionales reales.",
        ],
        "threat_scenario": "Nivel B — captura coordinada sintética" if failure["type"] == "incentivo_cruzado" else "Nivel A — fallo aislado sintético",
        "existing_controls": f"Controles declarados en el borrador para {source['title'] if source else rule_id}; su eficacia independiente no está demostrada.",
        "control_failure": "La safeguard no fue demostrada independiente bajo el escenario sintético.",
        "detection_path": "Revisar el bloque afectado, los registros de decisiones y las dependencias de evidencia.",
        "containment_path": CONTAINMENT[primary],
        "recovery_path": "Restaurar acceso independiente a evidencia y competencias mediante procedimientos ordinarios, sin poderes excepcionales permanentes.",
        "residual_risk": "Persiste hasta ejecutar las pruebas de corrección y recuperación.",
        "recommended_change": recommendation["correction"],
        "legal_level": config["legal"],
        "counter_risk": (
            "La replicación de credenciales puede crear nuevas dependencias si no se controlan acceso, versionado y recuperación."
            if failure["id"] == "punto_unico_P"
            else "La corrección puede crear nuevas dependencias si no se demuestra su independencia y recuperación."
        ),
        "test_cases": config["tests"],
        "unresolved_questions": [
            "Revisión jurídica especializada.",
            "Validación empírica con datasets reales.",
            "Prueba de recuperación independiente de la autoridad comprometida.",
        ],
        "execution_record": f"harness/SPEC-003/reports/anc/security-report.json#failures/{failure['id']}",
        "sensitivity_analysis": sensitivity_analysis(model, failure),
        "lineage_status": "UNRESOLVED",
    }
    errors = validate_finding(finding)
    if errors:
        raise ValueError(f"Hallazgo inválido {failure['id']}: {errors}")
    return finding


def make_rejected_finding(failure, recommendation, source_blocks):
    rule_id = failure["evidence"][0]
    source = recommendation.get("source") or source_blocks.get(rule_id)
    status, reason = OPEN_CLASSIFICATION[failure["id"]]
    return {
        "finding_id": f"REJ-{failure['id']}",
        "vector_id": {"primary": "GOV" if rule_id in {"A", "C"} else "ELE" if rule_id == "G" else "PTY" if rule_id == "F" else "CTRL" if rule_id == "N" else "SEC", "secondary": []},
        "affected_clause": source["text"] if source else recommendation["article"],
        "finding_type": "FALSE_POSITIVE",
        "requirement_status": status,
        "severity": "LOW",
        "confidence": "STRONGLY_SUPPORTED",
        "evidence_class": "DOC",
        "source_refs": source_reference(rule_id, failure["id"], source),
        "observation": recommendation["problem"],
        "rejection_reason": reason,
        "test_cases": ["META-02", "META-16"] if status == "DESIGN_OPTION_PENDING" else ["META-12", "META-16"] if status == "STATUTORY_DELEGATION" else ["META-03", "META-16"],
        "execution_record": "DOC — fuente del borrador y clasificación de requisito",
        "lineage_status": "REJECTED_WITH_REASON",
    }


def convert_anc_findings(model, anc_report, source_blocks):
    recommendations = {item["failure_id"]: item for item in anc_report.get("recommendations", [])}
    active = []
    rejected = []
    for failure in anc_report.get("failures", []):
        recommendation = recommendations[failure["id"]]
        if failure["id"] in OPEN_CLASSIFICATION:
            rejected.append(make_rejected_finding(failure, recommendation, source_blocks))
        elif failure["id"] in ACTIVE_MAP:
            active.append(make_active_finding(failure, recommendation, model, source_blocks))
        else:
            raise ValueError(f"Falla ANC sin clasificación SPEC-004: {failure['id']}")
    return active, rejected


def main():
    errors = []
    try:
        model = load_json(ANC_MODEL)
        anc_report = load_json(ANC_REPORT)
        manifest = load_json(SPEC003_MANIFEST)
        validation = load_json(SPEC003_VALIDATION)
        historical = load_json(SPEC003_HISTORICAL)
        games = load_json(SPEC003_GAMES)
        experiments = load_json(SPEC003_EXPERIMENTS)
    except (OSError, json.JSONDecodeError) as error:
        print(f"SPEC-004: error de lectura: {error}", file=sys.stderr)
        return 1

    source_blocks = extract_source_blocks(ANC_INPUT)
    rules = apply_model_modifications(model)
    requirements = normalize_requirements(model, source_blocks)
    dependency = dependency_analysis(model["organisms"], model["dependencies"], rules=rules)
    findings, rejected = convert_anc_findings(model, anc_report, source_blocks)
    meta_tests = run_meta_tests()

    indexed = validation["cases_indexed"]
    executed = validation["cases_executed"]
    counters = {
        "cases_indexed": indexed,
        "cases_prepared": indexed,
        "cases_executed": executed,
        "cases_passed": 0,
        "cases_failed": 0,
        "cases_blocked": indexed - executed,
        "cases_skipped": 0,
        "cases_invalidated_missing_evidence": 0,
        "experiments_executed": len(experiments.get("experiments", [])),
        "empirical_experiments_completed": 0,
    }
    try:
        validate_execution_summary(counters)
    except ValueError as error:
        errors.append(str(error))

    gates, overall = build_gates()
    timestamp = datetime.now(timezone.utc).isoformat()
    input_documents = []
    for path in [SPEC004_SPEC, ANC_INPUT, ANC_MODEL, SPEC003_MANIFEST, SPEC003_VALIDATION]:
        input_documents.append({
            "path": path.relative_to(REPO_ROOT).as_posix(),
            "sha256": sha256_file(path),
        })
    certificate = {
        "spec_id": "SPEC-004",
        "harness_version": HARNESS_VERSION,
        "status": overall,
        "input_documents": input_documents,
        "dataset_versions": {
            "synthetic": "SPEC-003 synthetic fixtures",
            "empirical": "no suministrados",
        },
        "execution_timestamp": timestamp,
        "counters": counters,
        "errors": errors,
        "warnings": [
            "G4, G5 y G6 están BLOCKED por falta de evidencia empírica, escenarios compostos y recuperación independiente.",
            "Las dependencias funcionales no documentadas no pueden certificarse.",
            "No se afirma verificación jurídica especializada.",
        ],
        "execution_layers": {
            "structural": "PREPARED",
            "synthetic": "EXECUTED",
            "historical": "SYNTHETIC_REPLAY",
            "empirical": "BLOCKED",
        },
    }
    machine = {
        "spec_id": "SPEC-004",
        "version": "0.1",
        "status": overall,
        "certificate": certificate,
        "requirements": requirements,
        "dependency_graph": dependency,
        "findings": findings,
        "rejected_findings": rejected,
        "vectors": build_vector_report(findings),
        "evidence_register": build_evidence_register(manifest, historical, games, experiments),
        "recovery": {
            "status": "BLOCKED",
            "demonstrated": False,
            "reason": "No se ejecutó recuperación independiente de la autoridad comprometida sobre la arquitectura.",
        },
        "metrics": build_metrics(dependency, rules, counters),
        "meta_tests": meta_tests,
        "acceptance_criteria": build_acceptance(meta_tests),
        "gates": gates,
    }
    machine["corrective_requirements"] = build_corrective_requirements(findings)
    machine["regression_plan"] = build_regression_plan(findings, meta_tests)
    machine["traceability"] = build_traceability(findings, rejected, timestamp)

    try:
        report = render_report(machine)
    except (KeyError, TypeError, ValueError) as error:
        errors.append(f"Error al renderizar el reporte: {error}")
        report = ""
    consistent = bool(report) and validate_report_consistency(machine, report)
    for criterion in machine["acceptance_criteria"]:
        if criterion["id"] == "AC-015":
            criterion["status"] = "PASS" if consistent else "FAIL"
    if report and not consistent:
        errors.append("El reporte humano y el JSON no son consistentes.")
    if errors:
        certificate["errors"] = errors
        machine["status"] = "INVALID"
        certificate["status"] = "INVALID"

    write_json(REPORTS_DIR / "execution-certificate.json", certificate)
    write_json(REPORTS_DIR / "findings.json", {"findings": findings, "rejected_findings": rejected})
    write_json(REPORTS_DIR / "meta-tests.json", meta_tests)
    write_json(REPORTS_DIR / "traceability.json", machine["traceability"])
    write_json(REPORTS_DIR / "machine-output.json", machine)
    (REPORTS_DIR / "report.md").write_text(report, encoding="utf-8")
    write_json(REPORTS_DIR / "summary.json", {
        "spec_id": "SPEC-004",
        "status": machine["status"],
        "findings": len(findings),
        "rejected_findings": len(rejected),
        "meta_tests_passed": sum(test["status"] == "PASS" for test in meta_tests),
        "meta_tests_total": len(meta_tests),
        "gates": gates,
        "report": "reports/report.md",
        "machine_output": "reports/machine-output.json",
    })

    failed_meta = [test["id"] for test in meta_tests if test["status"] != "PASS"]
    if failed_meta:
        errors.append(f"Meta-pruebas fallidas: {failed_meta}")
    for error in errors:
        print(error, file=sys.stderr)
    print(
        f"SPEC-004: {machine['status']}; hallazgos={len(findings)}; "
        f"rechazados={len(rejected)}; meta-pruebas={len(meta_tests) - len(failed_meta)}/{len(meta_tests)}."
    )
    print(f"Reporte: {REPORTS_DIR / 'report.md'}")
    return 1 if errors or failed_meta else 0


if __name__ == "__main__":
    raise SystemExit(main())
