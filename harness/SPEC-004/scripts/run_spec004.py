#!/usr/bin/env python3
import json
import sys
from pathlib import Path

from evidence_contracts import (
    load_embedded_model,
    validate_capture_detection_protocol,
    validate_documentation_references,
    validate_evidence_contract,
    validate_experiment_summary,
    validate_fis_protocol,
    validate_legal_matrix,
    validate_manifest_inputs,
    validate_recovery_architecture,
    validate_source_references,
)
from spec004_engine import (
    EVIDENCE_CLASSES,
    OPEN_CLASSIFICATION,
    build_acceptance_matrix,
    build_findings,
    build_gates,
    build_scenarios,
    extract_source_blocks,
    load_json,
    now_iso,
    read_csv,
    run_meta_tests,
    sha256_file,
    summarize_scenarios,
    validate_dataset_manifest,
    validate_execution_summary,
    validate_finding,
    validate_source_register,
    write_json,
)

SCRIPT_DIR = Path(__file__).resolve().parent
SPEC004_ROOT = SCRIPT_DIR.parent
REPO_ROOT = SPEC004_ROOT.parents[1]
REPORTS_DIR = SPEC004_ROOT / "reports"
ANC_INPUT = REPO_ROOT / "anc" / "inputs" / "propuesta-anc.md"
ANC_REPORT = REPO_ROOT / "harness" / "SPEC-003" / "reports" / "anc" / "security-report.json"
FISCAL_REPORT = REPO_ROOT / "harness" / "SPEC-003" / "reports" / "anc" / "fiscal-report.json"
SPEC003_MANIFEST = REPO_ROOT / "harness" / "SPEC-003" / "manifest.json"
SPEC003_VALIDATION = REPO_ROOT / "harness" / "SPEC-003" / "reports" / "validation-latest.json"
SPEC003_HISTORICAL = REPO_ROOT / "harness" / "SPEC-003" / "reports" / "historical" / "summary.json"
SPEC003_GAMES = REPO_ROOT / "harness" / "SPEC-003" / "reports" / "games" / "summary.json"
SPEC003_EXPERIMENTS = REPO_ROOT / "harness" / "SPEC-003" / "reports" / "experiments" / "summary.json"
EMP_MANIFEST = SPEC004_ROOT / "data" / "inputs" / "empirical" / "manifest.json"
SOURCE_REGISTER = SPEC004_ROOT / "data" / "inputs" / "sources" / "source-register.json"
SPEC004_SPEC = REPO_ROOT / "specs" / "SPEC-004" / "specification.md"
SPEC004_MANIFEST = SPEC004_ROOT / "manifest.json"
PROTOCOL_DIR = SPEC004_ROOT / "data" / "inputs" / "protocols"
EVIDENCE_CONTRACT = PROTOCOL_DIR / "evidence-contract.json"
FIS_PROTOCOL = PROTOCOL_DIR / "fis-adversarial-protocol.json"
CAPTURE_PROTOCOL = PROTOCOL_DIR / "capture-detection-protocol.json"
RECOVERY_ARCHITECTURE = PROTOCOL_DIR / "recovery-reference-architecture.json"
LEGAL_MATRIX = PROTOCOL_DIR / "legal-review-matrix.json"
HARNESS_VERSION = "0.3.0"


def cell(value):
    return str(value).replace("|", "\\|").replace("\n", " ")


def required_inputs():
    return [
        ANC_INPUT, ANC_REPORT, FISCAL_REPORT, SPEC003_MANIFEST, SPEC003_VALIDATION,
        SPEC003_EXPERIMENTS, EMP_MANIFEST, SOURCE_REGISTER, SPEC004_SPEC, SPEC004_MANIFEST,
        EVIDENCE_CONTRACT, FIS_PROTOCOL, CAPTURE_PROTOCOL, RECOVERY_ARCHITECTURE, LEGAL_MATRIX,
    ]


def build_context():
    for path in required_inputs():
        if not path.is_file():
            raise FileNotFoundError(path)
    anc = load_json(ANC_REPORT)
    fiscal = load_json(FISCAL_REPORT)
    empirical_manifest = load_json(EMP_MANIFEST)
    source_register = load_json(SOURCE_REGISTER)
    experiment_summary = load_json(SPEC003_EXPERIMENTS)
    spec004_manifest = load_json(SPEC004_MANIFEST)
    evidence_contract = load_json(EVIDENCE_CONTRACT)
    fis_protocol = load_json(FIS_PROTOCOL)
    capture_protocol = load_json(CAPTURE_PROTOCOL)
    recovery_architecture = load_json(RECOVERY_ARCHITECTURE)
    legal_matrix = load_json(LEGAL_MATRIX)
    anc_model = load_embedded_model(ANC_INPUT)
    dataset_errors, empirical_entries = validate_dataset_manifest(empirical_manifest)
    source_errors = validate_source_register(source_register)
    experiment_errors = validate_experiment_summary(experiment_summary)
    protocol_errors = (
        validate_evidence_contract(evidence_contract)
        + validate_fis_protocol(fis_protocol, fiscal)
        + validate_capture_detection_protocol(capture_protocol)
        + validate_recovery_architecture(recovery_architecture)
        + validate_legal_matrix(legal_matrix, anc_model.get("rules", []))
    )
    manifest_errors = validate_manifest_inputs(spec004_manifest, REPO_ROOT)
    documentation_errors = validate_documentation_references(REPO_ROOT)
    source_blocks = extract_source_blocks(ANC_INPUT)
    active, rejected = build_findings(anc, fiscal, source_blocks)
    finding_errors = [error for finding in [*active, *rejected] for error in validate_finding(finding)]
    finding_reference_errors = validate_source_references(
        [reference for finding in [*active, *rejected] for reference in finding["source_refs"]],
        REPO_ROOT,
    )
    logs = build_scenarios(fiscal)
    counters, by_case = summarize_scenarios(
        logs,
        empirical_datasets=len(empirical_entries),
        experiment_summary=experiment_summary,
    )
    acceptance_matrix = build_acceptance_matrix(fiscal, logs)
    counter_errors = validate_execution_summary(counters)
    contradictory = dict(counters)
    contradictory["cases_executed"] = 0
    contradictory_rejected = bool(validate_execution_summary(contradictory, claimed_all_executed=True))
    expected_cases = {f"MX-{index:02d}" for index in range(1, 5)} | {f"FIS-{index:02d}" for index in range(1, 9)} | {"REC-01"}
    scenario_inventory_complete = set(by_case) == expected_cases
    scenario_assumptions_complete = all(log.get("assumptions") for log in logs)
    fis_ids_complete = {f"FIS-{index:02d}" for index in range(1, 9)} <= set(by_case)
    mx_variants_complete = all(
        {log["variant"] for log in logs if log["case_id"] == f"MX-{index:02d}"} >= {"A", "B", "C"}
        for index in range(1, 5)
    )
    recovery_independent_present = any(
        log["case_id"] == "REC-01" and log["variant"] == "independent" and log["status"] == "PASS_SYNTHETIC"
        for log in logs
    )
    active_ids = {finding["finding_id"] for finding in active}
    rejected_ids = {finding["finding_id"] for finding in rejected}
    open_choices_rejected = not (active_ids & set(OPEN_CLASSIFICATION)) and set(OPEN_CLASSIFICATION) <= rejected_ids
    acceptance_matrix_valid = (
        [item["id"] for item in acceptance_matrix] == ["C1", "C2", "C3", "C4", "C5"]
        and all(item["formal_status"] == "PENDING" and not item["superada_formalmente"] for item in acceptance_matrix)
    )
    source_references_valid = not (manifest_errors or documentation_errors or finding_reference_errors)
    protocols_valid = not protocol_errors
    inputs_valid = source_references_valid and protocols_valid and not experiment_errors
    legal_review_pending = (
        bool(fiscal.get("legal_review_pending", True))
        or legal_matrix.get("signed_concept") is None
        or counters["legal_reviews_signed"] == 0
    )
    recovery_operational_valid = (
        counters["operational_tests_passed"] > 0
        and recovery_architecture.get("operational_test_passed") is True
        and bool(recovery_architecture.get("recovery_test", {}).get("observed_result"))
        and protocols_valid
    )
    legal_review_valid = (
        counters["legal_reviews_signed"] > 0
        and legal_matrix.get("signed_concept") is not None
        and protocols_valid
    )
    adversarial_validation_pending = (
        fis_protocol.get("status") != "INDEPENDENTLY_EXECUTED"
        or any(
            criterion.get("id") == "C5" and "formal_adversarial_validation" in criterion.get("missing_controls", [])
            for criterion in fiscal.get("criteria", [])
        )
    )
    formal_evidence_pending = (
        adversarial_validation_pending
        or counters["empirical_experiments_completed"] < 3
        or counters["formal_models_verified"] < 1
        or counters["operational_tests_passed"] < 1
        or counters["legal_reviews_signed"] < 1
    )
    context = {
        "anc": anc,
        "fiscal": fiscal,
        "empirical_manifest": empirical_manifest,
        "source_register": source_register,
        "source_blocks": source_blocks,
        "active": active,
        "rejected": rejected,
        "logs": logs,
        "by_case": by_case,
        "acceptance_matrix": acceptance_matrix,
        "counters": counters,
        "dataset_errors": dataset_errors,
        "source_errors": source_errors,
        "experiment_summary": experiment_summary,
        "experiment_errors": experiment_errors,
        "evidence_contract": evidence_contract,
        "fis_protocol": fis_protocol,
        "capture_protocol": capture_protocol,
        "recovery_architecture": recovery_architecture,
        "legal_matrix": legal_matrix,
        "protocol_errors": protocol_errors,
        "manifest_errors": manifest_errors,
        "documentation_errors": documentation_errors,
        "finding_reference_errors": finding_reference_errors,
        "source_references_valid": source_references_valid,
        "protocols_valid": protocols_valid,
        "finding_errors": finding_errors,
        "empirical_entries": empirical_entries,
        "empirical_limitations": [note for dataset in empirical_manifest.get("datasets", []) for note in dataset.get("limitations", [])] + empirical_manifest.get("research_notes", []),
        "secop_privacy": not any("campos sensibles" in error for error in dataset_errors),
        "missingness_valid": not any("missing" in error or "valor" in error for error in dataset_errors),
        "evidence_classes_valid": all(finding.get("evidence_class") in EVIDENCE_CLASSES for finding in [*active, *rejected]),
        "counter_errors": counter_errors,
        "contradictory_counters_rejected": contradictory_rejected,
        "scenario_inventory_complete": scenario_inventory_complete,
        "scenario_assumptions_complete": scenario_assumptions_complete,
        "fis_ids_complete": fis_ids_complete,
        "mx_variants_complete": mx_variants_complete,
        "recovery_independent_present": recovery_independent_present,
        "universal_score_is_none": True,
        "findings_traceable": not finding_errors,
        "open_choices_rejected": open_choices_rejected,
        "fiscal_coverage_complete": len(fiscal.get("criteria", [])) == 5 and len(fiscal.get("scenarios", [])) == 8 and acceptance_matrix_valid,
        "acceptance_matrix_valid": acceptance_matrix_valid,
        "inputs_valid": inputs_valid,
        "requirements_normalized": bool(anc.get("recommendations")) and not finding_errors,
        "dependency_cycles": anc.get("metrics", {}).get("circular_dependencies", 0),
        "scenario_runs_executed": len(logs),
        "legal_review_pending": legal_review_pending,
        "legal_review_valid": legal_review_valid,
        "recovery_operational_valid": recovery_operational_valid,
        "adversarial_validation_pending": adversarial_validation_pending,
        "formal_evidence_pending": formal_evidence_pending,
        "report_consistent": not finding_errors and not counter_errors and not experiment_errors and not protocol_errors and source_references_valid,
    }
    return context


def build_traceability(active, rejected):
    trace = []
    for finding in [*active, *rejected]:
        trace.append({
            "finding_id": finding["finding_id"],
            "status": finding["lineage_status"],
            "chain": {
                "input_document": "anc/inputs/propuesta-anc.md",
                "article_clause": finding["affected_clause"],
                "requirement": finding["requirement_status"],
                "threat_vector": finding["vector_id"],
                "test_case": finding.get("test_cases", []),
                "execution": finding.get("execution_record", ""),
                "evidence": finding["source_refs"],
                "finding": finding["finding_id"],
                "corrective_requirement": finding.get("recommended_change", ""),
                "regression_test": finding.get("test_cases", []),
            },
        })
    return trace


def build_metrics(context, gates):
    counters = context["counters"]
    return {
        "cases_indexed": counters["cases_indexed"],
        "cases_executed": counters["cases_executed"],
        "scenario_runs_executed": counters["scenario_runs_executed"],
        "findings_active": len(context["active"]),
        "rejected_findings": len(context["rejected"]),
        "gates_passed": sum(gate["status"] == "PASS" for gate in gates),
        "gates_blocked": sum(gate["status"] == "BLOCKED" for gate in gates),
        "empirical_datasets_descriptivos": counters["empirical_datasets_descriptivos"],
        "datasets_reproduced": counters["datasets_reproduced"],
        "synthetic_experiments_executed": counters["synthetic_experiments_executed"],
        "formal_models_verified": counters["formal_models_verified"],
        "empirical_experiments_completed": counters["empirical_experiments_completed"],
        "operational_tests_passed": counters["operational_tests_passed"],
        "legal_reviews_signed": counters["legal_reviews_signed"],
        "universal_score": None,
    }


def build_certificate(context, gates, status, errors):
    input_documents = []
    for path in required_inputs():
        input_documents.append({"path": path.relative_to(REPO_ROOT).as_posix(), "sha256": sha256_file(path)})
    return {
        "spec_id": "SPEC-004",
        "harness_version": HARNESS_VERSION,
        "status": status,
        "input_documents": input_documents,
        "source_integrity": {
            "canonical_input": "anc/inputs/propuesta-anc.md",
            "model_source": "embedded_json",
            "manifest_references_valid": not context["manifest_errors"],
            "documentation_references_valid": not context["documentation_errors"],
            "finding_references_valid": not context["finding_reference_errors"],
            "protocol_errors": context["protocol_errors"],
        },
        "dataset_versions": {
            "empirical": [entry["dataset_id"] for entry in context["empirical_entries"]],
            "synthetic": "SPEC-003 synthetic fixtures and SPEC-004 deterministic scenarios",
            "protocols": [
                "evidence-contract.json",
                "fis-adversarial-protocol.json",
                "capture-detection-protocol.json",
                "recovery-reference-architecture.json",
                "legal-review-matrix.json",
            ],
            "legal": "source register; specialized review pending",
        },
        "execution_timestamp": now_iso(),
        "counters": context["counters"],
        "errors": errors,
        "warnings": [
            "G6 remains BLOCKED because independent recovery of the real architecture is not demonstrated."
            if not context["recovery_operational_valid"]
            else "G6 operational recovery evidence is recorded; review its scope and limitations.",
            "G7 remains BLOCKED pending specialized legal review."
            if not context["legal_review_valid"]
            else "G7 legal review is signed; it is not a definitive constitutionality certification.",
            "C5 and EXP formal, empirical or operational evidence remains pending."
            if context["formal_evidence_pending"]
            else "C5 and EXP evidence classes have been executed; review independent acceptance.",
            "EMP datasets are descriptive only; no causal or calibrated inference is claimed.",
        ],
        "execution_layers": {
            "structural": {"status": "PREPARED", "cases_indexed": context["counters"]["cases_indexed"]},
            "synthetic": {
                "status": "SYNTHETIC_EXECUTED",
                "scenario_runs": context["counters"]["scenario_runs_executed"],
                "experiments": context["counters"]["synthetic_experiments_executed"],
            },
            "empirical_descriptive": {
                "status": "DATASET_REPRODUCED" if context["empirical_entries"] else "PENDING",
                "datasets": len(context["empirical_entries"]),
                "datasets_reproduced": context["counters"]["datasets_reproduced"],
                "formal_experiments": context["counters"]["empirical_experiments_completed"],
            },
            "formal": {
                "status": "FORMAL_VERIFIED" if context["counters"]["formal_models_verified"] else "PENDING",
                "models_verified": context["counters"]["formal_models_verified"],
            },
            "operational": {
                "status": "OPERATIONAL_TEST_PASSED" if context["counters"]["operational_tests_passed"] else "PENDING",
                "tests_passed": context["counters"]["operational_tests_passed"],
            },
            "historical": {"status": "SYNTHETIC_REPLAY_ONLY", "replays_executed": 0},
            "legal": {
                "status": "LEGAL_REVIEW_SIGNED" if context["counters"]["legal_reviews_signed"] else "PENDING",
                "reviews_signed": context["counters"]["legal_reviews_signed"],
            },
        },
        "limitations_by_layer": {
            "SYN": ["Scenarios and payoffs are synthetic; no empirical institutional performance is claimed."],
            "EMP": context["empirical_limitations"],
            "DOC_LEG": ["Full legal review and some official downloads remain pending."],
            "INF": ["Inferences are hypotheses and are not observations."],
        },
        "gates": gates,
    }


def validate_machine(machine):
    errors = []
    for finding in [*machine["findings"], *machine["rejected_findings"]]:
        errors.extend(validate_finding(finding))
    errors.extend(validate_execution_summary(machine["execution_certificate"]["counters"]))
    for log in machine["scenarios"]:
        if log.get("validation_state") != "SYNTHETIC_EXECUTED":
            errors.append(f"{log.get('case_id')}: estado de validación incorrecto")
        for field in ["dataset_reproduced", "formal_verified", "operational_test_passed", "legal_review_signed"]:
            if log.get(field):
                errors.append(f"{log.get('case_id')}: {field} no puede afirmarse en una ejecución sintética")
    errors.extend(validate_source_references(
        [reference for finding in [*machine["findings"], *machine["rejected_findings"]] for reference in finding["source_refs"]],
        REPO_ROOT,
    ))
    if [gate["gate"] for gate in machine["gates"]] != [f"G{index}" for index in range(9)]:
        errors.append("Gate sequence is incomplete")
    if any(test["status"] != "PASS" for test in machine["meta_tests"]):
        errors.append("A meta-test failed")
    if machine.get("universal_score") is not None:
        errors.append("Universal score is not allowed")
    matrix = machine.get("acceptance_matrix", [])
    if [item.get("id") for item in matrix] != ["C1", "C2", "C3", "C4", "C5"]:
        errors.append("La matriz de aceptación no contiene C1–C5")
    if any(item.get("formal_status") != "PENDING" or item.get("superada_formalmente") for item in matrix):
        errors.append("La matriz no puede marcar superación formal pendiente")
    active_ids = [finding["finding_id"] for finding in machine["findings"]]
    if len(active_ids) != len(set(active_ids)):
        errors.append("Duplicate active finding IDs")
    return errors


def render_report(machine):
    certificate = machine["execution_certificate"]
    lines = [
        "# SPEC-004 — Certificado de ejecución y hallazgos",
        "",
        f"- Estado: `{machine['status']}`.",
        f"- Versión del harness: `{certificate['harness_version']}`.",
        f"- Fecha de ejecución: `{certificate['execution_timestamp']}`.",
        f"- Input canónico: `{certificate['source_integrity']['canonical_input']}`; modelo: `{certificate['source_integrity']['model_source']}`.",
        f"- Referencias válidas: manifiesto={certificate['source_integrity']['manifest_references_valid']}; documentación={certificate['source_integrity']['documentation_references_valid']}; hallazgos={certificate['source_integrity']['finding_references_valid']}.",
        "",
        "> La ejecución sintética no certifica una arquitectura constitucional ni sustituye evidencia empírica, histórica o jurídica.",
        "> Los contadores separan ejecuciones sintéticas, datasets de EXP reproducidos, snapshots EMP descriptivos, modelos formalmente verificados, experimentos empíricos, pruebas operativas y revisiones jurídicas firmadas.",
        "",
        "## 1. Certificado de ejecución",
        "",
        "| Contador | Valor |",
        "|---|---:|",
    ]
    for key, value in certificate["counters"].items():
        lines.append(f"| {key} | {value} |")
    lines.extend(["", "## 2. Gates de aceptación", "", "| Gate | Estado | Alcance | Salida | Limitaciones |", "|---|---|---|---|---|"])
    for gate in machine["gates"]:
        limitations = "; ".join(gate.get("limitations", [])) or "ninguna"
        lines.append(f"| {gate['gate']} | {gate['status']} | {gate.get('scope', 'general')} | {cell(gate['output'])} | {cell(limitations)} |")
    lines.extend([
        "",
        "## 3. Matriz de criterios de aceptación C1–C5",
        "",
        "> `PASS_SYNTHETIC` describe solo el modelo. Ningún criterio está superado formalmente mientras la validación jurídica y experimental permanezca pendiente.",
        "",
        "| Criterio | Estado sintético | Estado formal | Distinción operativa | Escenarios |",
        "|---|---|---|---|---|",
    ])
    for item in machine["acceptance_matrix"]:
        scenario_text = "; ".join(f"{scenario}: {status}" for scenario, status in item["scenario_statuses"].items())
        lines.append(f"| {item['id']} — {cell(item['name'])} | {item['synthetic_status']} | {item['formal_status']} | {cell(item['operational_distinction'])} | {cell(scenario_text)} |")
    lines.extend(["", "## 4. Hallazgos ejecutivos", "", "| ID | Vector | Severidad | Evidencia | Observación | Corrección |", "|---|---|---|---|---|---|"])
    for finding in machine["findings"]:
        vector = finding["vector_id"]["primary"]
        lines.append(f"| {finding['finding_id']} | {vector} | {finding['severity']} | {finding['evidence_class']} | {cell(finding['observation'])} | {cell(finding.get('recommended_change', ''))} |")
    lines.extend(["", "## 5. Evidencia histórica y empírica", "", "### Snapshots EMP descriptivos", "", "| Dataset | Filas | Uso | Limitaciones |", "|---|---:|---|---|"])
    for entry in machine["evidence_register"]["empirical"]:
        lines.append(f"| {entry['dataset_id']} | {entry['rows']} | {entry['permitted_use']} | {cell('; '.join(entry['limitations']))} |")
    lines.extend(["", "### Fuentes DOC/LEG", "", "| Fuente | Estado | Limitaciones |", "|---|---|---|"])
    for source in machine["evidence_register"]["documentary"]:
        lines.append(f"| {source['id']} | {source['verification_status']} | {cell('; '.join(source.get('limitations', [])))} |")
    lines.extend(["", "## 6. Análisis de recuperación", "", f"- G6: `{next(gate['status'] for gate in machine['gates'] if gate['gate'] == 'G6')}`.", "- REC-01 independiente se ejecutó como modelo sintético; la recuperación de la arquitectura real sigue sin demostrar.", "", "| Variante | Estado | Recuperación real validada |", "|---|---|---|"])
    for log in machine["scenarios"]:
        if log["case_id"] == "REC-01":
            lines.append(f"| {log['variant']} | {log['status']} | {log['outcome']['real_architecture_validated']} |")
    lines.extend(["", "## 7. Falsos positivos y hallazgos rechazados", "", "| ID | Motivo |", "|---|---|"])
    for finding in machine["rejected_findings"]:
        lines.append(f"| {finding['finding_id']} | {cell(finding.get('rejection_reason', ''))} |")
    lines.extend(["", "## 8. Preguntas sin resolver", ""])
    questions = sorted({question for finding in machine["findings"] for question in finding.get("unresolved_questions", [])})
    lines.extend(f"- {question}" for question in questions)
    lines.extend(["", "## 9. Requisitos correctivos", "", "| Hallazgo | Requisitos | Pruebas pendientes |", "|---|---|---|"])
    for finding in machine["findings"]:
        lines.append(f"| {finding['finding_id']} | {cell(finding.get('recommended_change', ''))} | {cell(', '.join(finding.get('test_cases', [])))} |")
    lines.extend(["", "## 10. Plan de regresión", "", "| Caso | Variante | Estado | Supuestos |", "|---|---|---|---|"])
    for log in machine["scenarios"]:
        lines.append(f"| {log['case_id']} | {log['variant']} | {log['status']} | {cell('; '.join(log['assumptions']))} |")
    lines.extend(["", "## 11. Salida legible por máquina", "", f"- Archivo: `harness/SPEC-004/reports/machine-output.json`.", f"- Hallazgos activos: {len(machine['findings'])}; rechazados: {len(machine['rejected_findings'])}.", "- No se calcula una puntuación universal de resiliencia.", "", "## 12. Limitaciones por capa", ""])
    for layer, limitations in certificate["limitations_by_layer"].items():
        lines.append(f"- **{layer}:** " + "; ".join(limitations))
    lines.append("")
    return "\n".join(lines)


def main():
    errors = []
    try:
        context = build_context()
        meta_tests = run_meta_tests(context)
        failed_meta = [test for test in meta_tests if test["status"] != "PASS"]
        if failed_meta:
            errors.extend(f"Meta-test {test['id']}: {test['observation']}" for test in failed_meta)
            context["report_consistent"] = False
        gates = build_gates(context)
        status = "PARTIAL" if any(gate["status"] != "PASS" for gate in gates) or context["legal_review_pending"] or context["formal_evidence_pending"] else "VALID"
        traceability = build_traceability(context["active"], context["rejected"])
        metrics = build_metrics(context, gates)
        certificate = build_certificate(context, gates, status, errors)
        machine = {
            "spec_id": "SPEC-004",
            "status": status,
            "findings": context["active"],
            "rejected_findings": context["rejected"],
            "scenarios": context["logs"],
            "acceptance_matrix": context["acceptance_matrix"],
            "gates": gates,
            "meta_tests": meta_tests,
            "metrics": metrics,
            "execution_certificate": certificate,
            "evidence_register": {
                "empirical": context["empirical_entries"],
                "documentary": context["source_register"].get("sources", []),
                "research_notes": context["empirical_manifest"].get("research_notes", []),
            },
            "traceability": traceability,
            "evidence_contracts": {
                "contract": {
                    "path": EVIDENCE_CONTRACT.relative_to(REPO_ROOT).as_posix(),
                    "id": context["evidence_contract"]["contract_id"],
                    "version": context["evidence_contract"]["version"],
                    "sha256": sha256_file(EVIDENCE_CONTRACT),
                },
                "fis_protocol": {
                    "path": FIS_PROTOCOL.relative_to(REPO_ROOT).as_posix(),
                    "id": context["fis_protocol"]["protocol_id"],
                    "version": context["fis_protocol"]["version"],
                    "sha256": sha256_file(FIS_PROTOCOL),
                    "status": context["fis_protocol"]["status"],
                },
                "capture_detection_protocol": {
                    "path": CAPTURE_PROTOCOL.relative_to(REPO_ROOT).as_posix(),
                    "id": context["capture_protocol"]["protocol_id"],
                    "version": context["capture_protocol"]["version"],
                    "sha256": sha256_file(CAPTURE_PROTOCOL),
                    "status": context["capture_protocol"]["status"],
                },
                "recovery_architecture": {
                    "path": RECOVERY_ARCHITECTURE.relative_to(REPO_ROOT).as_posix(),
                    "id": context["recovery_architecture"]["architecture_id"],
                    "version": context["recovery_architecture"]["version"],
                    "sha256": sha256_file(RECOVERY_ARCHITECTURE),
                    "status": context["recovery_architecture"]["status"],
                },
                "legal_matrix": {
                    "path": LEGAL_MATRIX.relative_to(REPO_ROOT).as_posix(),
                    "id": context["legal_matrix"]["matrix_id"],
                    "version": context["legal_matrix"]["version"],
                    "sha256": sha256_file(LEGAL_MATRIX),
                    "status": context["legal_matrix"]["status"],
                },
            },
            "experiment_evidence": {
                "path": SPEC003_EXPERIMENTS.relative_to(REPO_ROOT).as_posix(),
                "sha256": sha256_file(SPEC003_EXPERIMENTS),
                "counters": {
                    key: context["experiment_summary"].get(key, 0)
                    for key in [
                        "synthetic_experiments_executed", "datasets_reproduced",
                        "formal_models_verified", "empirical_experiments_completed",
                        "operational_tests_passed", "legal_reviews_signed",
                    ]
                },
                "experiments": [
                    {
                        "id": item["id"],
                        "evidence_class": item["evidence_class"],
                        "evidence_type": item["evidence_type"],
                        "validation_state": item["validation_state"],
                        "formal_status": item["formal_status"],
                    }
                    for item in context["experiment_summary"].get("experiments", [])
                ],
            },
            "universal_score": None,
        }
        errors.extend(validate_machine(machine))
        if errors:
            machine["status"] = "INVALID"
            certificate["status"] = "INVALID"
            certificate["errors"] = errors
        write_json(REPORTS_DIR / "execution-certificate.json", certificate)
        write_json(REPORTS_DIR / "findings.json", {"findings": machine["findings"], "rejected_findings": machine["rejected_findings"]})
        write_json(REPORTS_DIR / "scenarios.json", machine["scenarios"])
        write_json(REPORTS_DIR / "acceptance-matrix.json", machine["acceptance_matrix"])
        write_json(REPORTS_DIR / "evidence-register.json", machine["evidence_register"])
        write_json(REPORTS_DIR / "traceability.json", traceability)
        write_json(REPORTS_DIR / "meta-tests.json", meta_tests)
        write_json(REPORTS_DIR / "machine-output.json", machine)
        write_json(REPORTS_DIR / "summary.json", {
            "spec_id": "SPEC-004",
            "status": machine["status"],
            "findings": len(machine["findings"]),
            "rejected_findings": len(machine["rejected_findings"]),
            "meta_tests_passed": sum(test["status"] == "PASS" for test in meta_tests),
            "meta_tests_total": len(meta_tests),
            "gates": gates,
            "counters": certificate["counters"],
            "metrics": metrics,
            "source_integrity": certificate["source_integrity"],
            "execution_layers": certificate["execution_layers"],
            "acceptance_matrix": machine["acceptance_matrix"],
            "errors": errors,
            "warnings": certificate["warnings"],
            "limitations_by_layer": certificate["limitations_by_layer"],
            "report": "reports/report.md",
            "machine_output": "reports/machine-output.json",
        })
        (REPORTS_DIR / "report.md").write_text(render_report(machine), encoding="utf-8")
    except (OSError, KeyError, TypeError, ValueError, json.JSONDecodeError) as error:
        errors.append(f"{type(error).__name__}: {error}")
        write_json(REPORTS_DIR / "summary.json", {"spec_id": "SPEC-004", "status": "INVALID", "errors": errors})
        print(errors[-1], file=sys.stderr)
        return 1
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    print(f"SPEC-004: {machine['status']}; hallazgos={len(machine['findings'])}; meta-tests={len(meta_tests)}/{len(meta_tests)}; gates G6/G7 bloqueados por evidencia pendiente.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
