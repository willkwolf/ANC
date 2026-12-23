import json
import re
from pathlib import Path


VALIDATION_STATES = {
    "SYNTHETIC_EXECUTED",
    "DATASET_REPRODUCED",
    "FORMAL_VERIFIED",
    "OPERATIONAL_TEST_PASSED",
    "LEGAL_REVIEW_SIGNED",
}

EVIDENCE_CONTRACT_FIELDS = {
    "evidence_id",
    "evidence_class",
    "source",
    "retrieved_at",
    "sha256",
    "transformation",
    "method",
    "assumptions",
    "limitations",
    "result",
    "reviewer",
    "approval_status",
}

FIS_PROTOCOL_FIELDS = {
    "id",
    "actor_adversarial",
    "assets",
    "capabilities",
    "preconditions",
    "sequence",
    "safeguards",
    "expected_result",
    "failure_criterion",
    "required_evidence",
    "independent_reviewer_required",
    "validation_state",
    "formal_validation",
}

CAPTURE_ALERT_FIELDS = {
    "alert_id",
    "relationship_type",
    "source_refs",
    "temporal_evidence",
    "explanation",
    "contradictions",
    "human_reviewer",
    "review_status",
    "correction_history",
}

LEGAL_MATRIX_FIELDS = {
    "disposition_id",
    "proposed_text_ref",
    "current_text",
    "related_constitutional_articles",
    "legislative_act_or_norm",
    "jurisprudence",
    "competence_implicated",
    "legal_reserve",
    "possible_contradiction",
    "required_transition",
    "conclusion",
    "reviewer",
    "signed",
    "review_status",
}


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def load_embedded_model(path):
    text = Path(path).read_text(encoding="utf-8")
    match = re.search(r"```json\s*(\{.*?\})\s*```", text, re.DOTALL)
    if not match:
        raise ValueError("El input ANC debe contener un bloque JSON embebido.")
    model = json.loads(match.group(1))
    if not isinstance(model, dict):
        raise ValueError("El modelo ANC embebido debe ser un objeto JSON.")
    return model


def validate_source_references(references, root):
    errors = []
    root = Path(root)
    for reference in references:
        if not isinstance(reference, str) or not reference:
            errors.append(f"Referencia inválida: {reference!r}")
            continue
        path = reference.split("#", 1)[0]
        if not path or path.startswith(("https://", "http://", "mailto:")):
            continue
        if path == "anc/inputs/propuesta-anc.model.json":
            errors.append(f"Referencia a modelo lateral retirado: {reference}")
            continue
        if path.startswith("anc/inputs/") and path != "anc/inputs/propuesta-anc.md":
            errors.append(f"El input ANC debe ser único: {reference}")
            continue
        if not (root / path).is_file():
            errors.append(f"Referencia inexistente: {reference}")
    return errors


def validate_manifest_inputs(manifest, root):
    errors = validate_source_references(manifest.get("inputs", []), root)
    inputs = set(manifest.get("inputs", []))
    if "anc/inputs/propuesta-anc.md" not in inputs:
        errors.append("El manifiesto no declara el input canónico ANC.")
    if "anc/inputs/propuesta-anc.md#embedded_json" not in inputs:
        errors.append("El manifiesto no declara el modelo JSON embebido.")
    return errors


def validate_documentation_references(root):
    root = Path(root)
    files = [
        root / "AGENTS.md",
        root / "README.md",
        root / "anc" / "README.md",
        root / "docs" / "architecture.md",
        root / "harness" / "SPEC-003" / "README.md",
        root / "harness" / "SPEC-004" / "README.md",
        root / "specs" / "SPEC-004" / "specification.md",
        root / "anc" / "inputs" / "propuesta-anc.md",
    ]
    forbidden = [
        "anc/inputs/propuesta-anc.model.json",
        "propuesta canónica v0.2",
        "propuesta canónica es `0.2`",
        "versión canónica 0.2",
        "integración ANC-ARQ-004 está en v0.2",
        "lee la propuesta canónica v0.2",
        "La versión 0.2",
    ]
    errors = []
    for path in files:
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        for token in forbidden:
            if token in text:
                errors.append(f"{path.relative_to(root).as_posix()}: referencia obsoleta {token!r}")
    return errors


def validate_evidence_contract(contract):
    errors = []
    states = set(contract.get("validation_states", {}))
    missing_states = VALIDATION_STATES - states
    if missing_states:
        errors.append(f"Estados de validación incompletos: {sorted(missing_states)}")
    missing_fields = EVIDENCE_CONTRACT_FIELDS - set(contract.get("required_fields", []))
    if missing_fields:
        errors.append(f"Contrato de evidencia incompleto: {sorted(missing_fields)}")
    for state, definition in contract.get("validation_states", {}).items():
        for target in definition.get("promotes_to", []):
            if target not in states:
                errors.append(f"Transición inválida desde {state}: {target}")
    if not contract.get("human_review_required_for_promotion"):
        errors.append("La promoción de evidencia requiere revisión humana explícita.")
    return errors


def validate_fis_protocol(protocol, fiscal_report):
    errors = []
    scenarios = protocol.get("scenarios", [])
    expected = {f"FIS-{index:02d}" for index in range(1, 9)}
    actual = {item.get("id") for item in scenarios}
    if actual != expected:
        errors.append(f"Protocolo FIS no cubre FIS-01–FIS-08: {sorted(actual)}")
    for item in scenarios:
        missing = FIS_PROTOCOL_FIELDS - set(item)
        if missing:
            errors.append(f"{item.get('id')}: campos de protocolo incompletos {sorted(missing)}")
            continue
        for field in ["actor_adversarial", "assets", "capabilities", "preconditions", "sequence", "safeguards", "expected_result", "failure_criterion", "required_evidence"]:
            if not item.get(field):
                errors.append(f"{item['id']}: {field} no puede estar vacío")
        if item.get("validation_state") != "SYNTHETIC_EXECUTED":
            errors.append(f"{item['id']}: el protocolo no puede reclamar otro estado antes de ejecución independiente")
        if item.get("formal_validation") is not False:
            errors.append(f"{item['id']}: formal_validation debe ser false")
        if item.get("independent_reviewer_required") is not True:
            errors.append(f"{item['id']}: se requiere revisor independiente")
    if not protocol.get("composite_scenarios"):
        errors.append("Falta un escenario FIS compuesto.")
    for item in protocol.get("composite_scenarios", []):
        missing = FIS_PROTOCOL_FIELDS - set(item)
        if missing:
            errors.append(f"{item.get('id')}: campos compuestos incompletos {sorted(missing)}")
        if not item.get("components"):
            errors.append(f"{item.get('id')}: escenario compuesto sin componentes")
    report_ids = {item.get("id") for item in fiscal_report.get("scenarios", [])}
    if not expected <= report_ids:
        errors.append("El reporte fiscal no contiene todos los escenarios del protocolo.")
    return errors


def validate_recovery_architecture(architecture):
    errors = []
    domains = architecture.get("domains", [])
    if len(domains) != 3:
        errors.append("La arquitectura de referencia debe declarar tres dominios.")
    for field in ["administration", "identity", "key_custody"]:
        values = [domain.get(field) for domain in domains]
        if len(values) != len(set(values)) or any(not value for value in values):
            errors.append(f"Los dominios deben tener {field} independientes.")
    if architecture.get("common_root_identity") is not None:
        errors.append("No puede existir una identidad raíz común.")
    immutable = architecture.get("immutable_copy", {})
    if not immutable.get("isolated_from_admin_plane") or not immutable.get("domain"):
        errors.append("Falta una copia inmutable aislada del plano de administración.")
    test = architecture.get("recovery_test", {})
    for field in ["source_domain", "compromised_domain", "rto_target_seconds", "rpo_target_seconds", "witness", "evidence_required"]:
        if not test.get(field):
            errors.append(f"Prueba REC-01 sin {field}")
    if architecture.get("operational_test_passed") and not test.get("observed_result"):
        errors.append("Una prueba operativa no puede pasar sin resultado observado.")
    return errors


def validate_legal_matrix(matrix, rules):
    errors = []
    rows = matrix.get("dispositions", [])
    expected = {rule["id"] for rule in rules}
    actual = {row.get("disposition_id") for row in rows}
    if actual != expected:
        errors.append("La matriz jurídica no cubre todas las disposiciones ANC.")
    for row in rows:
        missing = LEGAL_MATRIX_FIELDS - set(row)
        if missing:
            errors.append(f"{row.get('disposition_id')}: columnas jurídicas incompletas {sorted(missing)}")
            continue
        if row.get("signed") and (not row.get("reviewer") or row.get("review_status") != "SIGNED"):
            errors.append(f"{row['disposition_id']}: concepto firmado sin revisor o estado inconsistente")
        if not row.get("signed") and row.get("review_status") == "SIGNED":
            errors.append(f"{row['disposition_id']}: estado SIGNED sin firma")
    concept = matrix.get("signed_concept")
    if concept is not None:
        if not isinstance(concept, dict) or not concept.get("reviewer") or concept.get("signed") is not True:
            errors.append("El concepto jurídico firmado requiere revisor y firma explícita.")
        elif any(not row.get("signed") or row.get("review_status") != "SIGNED" for row in rows):
            errors.append("El concepto firmado requiere todas las disposiciones revisadas y firmadas.")
    return errors


def validate_experiment_summary(summary):
    errors = []
    counters = [
        "synthetic_experiments_executed",
        "datasets_reproduced",
        "formal_models_verified",
        "empirical_experiments_completed",
        "operational_tests_passed",
        "legal_reviews_signed",
    ]
    for key in counters:
        value = summary.get(key, 0)
        if not isinstance(value, int) or isinstance(value, bool) or value < 0:
            errors.append(f"{key} debe ser un entero no negativo")
    if "experiments_executed" in summary:
        errors.append("experiments_executed es ambiguo; usar contadores por clase de evidencia")
    experiments = summary.get("experiments", [])
    if summary.get("synthetic_experiments_executed") != len(experiments):
        errors.append("El contador sintético no coincide con los reportes de experimentos")
    for experiment in experiments:
        if experiment.get("validation_state") != "SYNTHETIC_EXECUTED":
            errors.append(f"{experiment.get('id')}: estado de validación no válido para la capa sintética")
        for field in ["dataset_reproduced", "formal_verified", "operational_test_passed", "empirical_completed", "legal_review_signed"]:
            if experiment.get(field):
                errors.append(f"{experiment.get('id')}: {field} no puede afirmarse en una ejecución sintética")
        if experiment.get("evidence_type") == "formal_verification" and experiment.get("evidence_class") != "MOD":
            errors.append(f"{experiment.get('id')}: verificación formal debe ser clase MOD")
    return errors


def validate_capture_detection_protocol(protocol):
    errors = []
    alert = protocol.get("alert_contract", {})
    missing = CAPTURE_ALERT_FIELDS - set(alert.get("required_fields", []))
    if missing:
        errors.append(f"Contrato de alertas incompleto: {sorted(missing)}")
    if not alert.get("explanation_required") or not alert.get("contradictions_required"):
        errors.append("Las alertas deben incluir explicación y contradicciones.")
    if not alert.get("human_review_required"):
        errors.append("La revisión humana es obligatoria.")
    if not protocol.get("sources"):
        errors.append("El piloto de detección requiere fuentes.")
    for source in protocol.get("sources", []):
        if not source.get("id") or not source.get("url") or source.get("evidence_class") not in {"EMP", "DOC"}:
            errors.append(f"Fuente de detección inválida: {source.get('id')}")
    pilot = protocol.get("pilot", {})
    if pilot.get("status") != "PENDING" or pilot.get("result") is not None:
        errors.append("El piloto no puede reclamar resultados antes de ejecución independiente.")
    if pilot.get("public_data_reproduced") or pilot.get("independent_reviewer"):
        errors.append("El piloto pendiente no puede declarar datos reproducidos ni revisor independiente.")
    if len(protocol.get("prohibitions", [])) < 3:
        errors.append("Faltan prohibiciones explícitas para detección de captura.")
    return errors
