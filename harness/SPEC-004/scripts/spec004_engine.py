import copy
import hashlib
import re
from pathlib import Path

EVIDENCE_CLASSES = {"SYN", "DOC", "HIS", "EMP", "MOD", "LEG", "INF"}
REQUIREMENT_STATUSES = {
    "REQUIRED_DEFINED",
    "DESIGN_OPTION_PENDING",
    "STATUTORY_DELEGATION",
    "REGULATORY_DELEGATION",
    "TECHNICAL_IMPLEMENTATION",
    "BLOCKING_AMBIGUITY",
    "CONFLICTING_REQUIREMENT",
    "NOT_APPLICABLE",
}
FINDING_TYPES = {
    "DESIGN_DEFECT",
    "COMPETENCE_AMBIGUITY",
    "DEPENDENCY_RISK",
    "CAPTURE_VECTOR",
    "CONTROL_FAILURE",
    "RECOVERY_FAILURE",
    "HISTORICAL_CORRELATION",
    "EMPIRICAL_FINDING",
    "SYNTHETIC_FINDING",
    "DESIGN_OPTION",
    "STATUTORY_GAP",
    "LEGAL_UNCERTAINTY",
    "FALSE_POSITIVE",
}
SEVERITIES = {"CRITICAL", "HIGH", "MODERATE", "LOW"}
CONFIDENCE_LEVELS = {"CONFIRMED", "STRONGLY_SUPPORTED", "PLAUSIBLE", "SPECULATIVE"}
VECTORS = {
    "GOV": "Executive architecture",
    "PAR": "Parliament",
    "PTY": "Parties and coalitions",
    "JUD": "Judiciary",
    "CTRL": "Oversight institutions",
    "ELE": "Electoral architecture",
    "FIS": "Fiscal sovereignty",
    "DEV": "Development capacity",
    "ADM": "Administrative state",
    "SEC": "National security",
    "DIG": "Digital sovereignty",
    "INF": "Information governance",
    "CAP": "Institutional capture",
    "TER": "Territorial governance",
    "RGT": "Rights and rule of law",
    "ANC": "Constituent process",
}
FINDING_FIELDS = {
    "finding_id",
    "vector_id",
    "affected_clause",
    "finding_type",
    "requirement_status",
    "severity",
    "confidence",
    "evidence_class",
    "source_refs",
    "observation",
    "causal_mechanism",
    "preconditions",
    "threat_scenario",
    "existing_controls",
    "control_failure",
    "detection_path",
    "containment_path",
    "recovery_path",
    "residual_risk",
    "recommended_change",
    "legal_level",
    "counter_risk",
    "test_cases",
    "unresolved_questions",
}
COUNTERS = {
    "cases_indexed",
    "cases_prepared",
    "cases_executed",
    "cases_passed",
    "cases_failed",
    "cases_blocked",
    "cases_skipped",
    "cases_invalidated_missing_evidence",
    "experiments_executed",
    "empirical_experiments_completed",
}


def sha256_file(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_execution_summary(summary, claimed_all_executed=False):
    missing = COUNTERS - summary.keys()
    if missing:
        raise ValueError(f"Faltan contadores: {sorted(missing)}")
    for key in COUNTERS:
        if not isinstance(summary[key], int) or summary[key] < 0:
            raise ValueError(f"Contador inválido: {key}")
    if summary["cases_executed"] > summary["cases_prepared"]:
        raise ValueError("Los casos ejecutados superan los prepared.")
    if summary["cases_prepared"] > summary["cases_indexed"]:
        raise ValueError("Los casos prepared superan los indexed.")
    if summary["cases_passed"] + summary["cases_failed"] > summary["cases_executed"]:
        raise ValueError("Los resultados passed/failed superan los executed.")
    if claimed_all_executed and summary["cases_executed"] != summary["cases_indexed"]:
        raise ValueError("No se puede afirmar ejecución completa con casos executed menores que indexed.")
    if summary["cases_executed"] == 0 and claimed_all_executed:
        raise ValueError("No hay ejecución para sostener la afirmación de casos aprobados.")
    return summary


def classify_requirement(text, explicit_status=None, missing_competence=False):
    if explicit_status:
        if explicit_status not in REQUIREMENT_STATUSES:
            raise ValueError(f"Estado de requisito inválido: {explicit_status}")
        return explicit_status
    normalized = text.lower()
    if missing_competence or any(
        phrase in normalized
        for phrase in ["quién dirige", "who directs", "competencia no definida", "missing executive competence"]
    ):
        return "BLOCKING_AMBIGUITY"
    if any(phrase in normalized for phrase in ["abiert", "open", "pending", "alternativa", "alternative"]):
        return "DESIGN_OPTION_PENDING"
    if any(phrase in normalized for phrase in ["ley", "legisl", "statutory"]):
        return "STATUTORY_DELEGATION"
    if any(phrase in normalized for phrase in ["técnic", "technical", "operativo"]):
        return "TECHNICAL_IMPLEMENTATION"
    return "REQUIRED_DEFINED"


def is_defect_status(status):
    return status in {"BLOCKING_AMBIGUITY", "CONFLICTING_REQUIREMENT", "REQUIRED_DEFINED"}


def classify_evidence(kind):
    normalized = kind.lower()
    if "empirical" in normalized or normalized == "emp":
        return "EMP"
    if "historical" in normalized or normalized == "his":
        if "synthetic" in normalized or "sintétic" in normalized:
            return "SYN"
        return "HIS"
    if "legal" in normalized or normalized == "leg":
        return "LEG"
    if "document" in normalized or normalized == "doc":
        return "DOC"
    if "model" in normalized or normalized == "mod":
        return "MOD"
    if "synthetic" in normalized or normalized == "syn":
        return "SYN"
    return "INF"


def validate_legal_claim(claim):
    if not claim.get("source_refs"):
        return {"verified": False, "reason": "missing legal source"}
    if not claim.get("legal_review"):
        return {"verified": False, "reason": "revisión legal requerida"}
    return {"verified": True, "reason": "legal review recorded"}


def build_metric(name, numerator, denominator, population, provenance, period, limitations=None):
    if denominator is None or denominator == 0:
        raise ValueError(f"La métrica {name} requiere denominador conocido.")
    return {
        "name": name,
        "formula": f"{numerator} / {denominator}",
        "numerator": numerator,
        "denominator": denominator,
        "population": population,
        "sample_size": denominator,
        "data_provenance": provenance,
        "time_period": period,
        "missing_data_treatment": "No se imputan datos faltantes.",
        "confidence_interval": None,
        "limitations": limitations or [],
        "value": numerator / denominator,
    }


def check_equilibrium_sensitivity(model):
    analyses = model.get("sensitivity_analyses", [])
    if not analyses:
        return {"assumption_sensitive": True, "validation_required": True, "analyses": []}
    return {"assumption_sensitive": False, "validation_required": False, "analyses": analyses}


def detect_conflicts(provisions):
    affected = set()
    for provision in provisions:
        for other in provision.get("conflict_with", []):
            affected.add(provision.get("id"))
            affected.add(other)
    return sorted(affected)


def assess_evidence(evidence, confidence="CONFIRMED"):
    if not evidence.get("source_refs"):
        return {"confidence": "SPECULATIVE", "missing_provenance": True}
    if confidence == "CONFIRMED" and not evidence.get("execution_record"):
        return {"confidence": "PLAUSIBLE", "missing_provenance": False}
    return {"confidence": confidence, "missing_provenance": False}


def validate_execution_claim(claim):
    if claim.get("status") == "PASS" and not claim.get("execution_record"):
        raise ValueError("No se puede afirmar PASS sin registro de ejecución.")
    return claim


def check_safeguard(safeguard):
    errors = []
    if not safeguard.get("independent_recovery"):
        errors.append("La safeguard pierde su propiedad de recuperación independiente.")
    if safeguard.get("creates_central_authority") and not safeguard.get("anti_monopoly_test"):
        errors.append("Falta la prueba anti-monopolio para la nueva autoridad central.")
    return errors


def dependency_analysis(organisms, dependencies, rules=None, recovery_edges=None):
    nodes = {organism["id"]: dict(organism) for organism in organisms}
    graph = {node_id: [] for node_id in nodes}
    edges = []
    for dependency in dependencies:
        source = dependency["from"]
        target = dependency["to"]
        if source not in nodes or target not in nodes:
            raise ValueError(f"Dependencia con nodo inexistente: {source} -> {target}")
        graph[source].append(target)
        edges.append(dict(dependency))
    cycles = set()

    def visit(node, path):
        if node in path:
            cycle = path[path.index(node):]
            cycles.add(tuple(sorted(cycle)))
            return
        for next_node in graph.get(node, []):
            visit(next_node, path + [node])

    for node in graph:
        visit(node, [])
    single_points = [
        rule["id"]
        for rule in rules or []
        if rule.get("single_point_of_failure")
    ]
    shared_administrators = [node_id for node_id, node in nodes.items() if node.get("shared_administrator")]
    recovery_dependencies = list(recovery_edges or [])
    recovery_dependencies.extend(
        edge for edge in edges if edge.get("type") == "recovery"
    )
    incoming = {node_id: 0 for node_id in nodes}
    for edge in edges:
        incoming[edge["to"]] += 1
    return {
        "nodes": list(nodes.values()),
        "edges": edges,
        "cycles": [list(cycle) for cycle in sorted(cycles)],
        "single_points": single_points,
        "shared_administrators": shared_administrators,
        "recovery_dependencies": recovery_dependencies,
        "incoming_dependencies": incoming,
    }


def validate_finding(finding):
    errors = []
    missing = FINDING_FIELDS - finding.keys()
    if missing:
        errors.append(f"Faltan campos: {sorted(missing)}")
    vectors = finding.get("vector_id", {})
    if not isinstance(vectors, dict) or vectors.get("primary") not in VECTORS:
        errors.append("Vector primario inválido.")
    for vector in vectors.get("secondary", []) if isinstance(vectors, dict) else []:
        if vector not in VECTORS:
            errors.append(f"Vector secundario inválido: {vector}")
    if finding.get("finding_type") not in FINDING_TYPES:
        errors.append("Tipo de hallazgo inválido.")
    if finding.get("requirement_status") not in REQUIREMENT_STATUSES:
        errors.append("Estado de requisito inválido.")
    if finding.get("severity") not in SEVERITIES:
        errors.append("Severidad inválida.")
    if finding.get("confidence") not in CONFIDENCE_LEVELS:
        errors.append("Confianza inválida.")
    if finding.get("evidence_class") not in EVIDENCE_CLASSES:
        errors.append("Clase de evidencia inválida.")
    for field in FINDING_FIELDS - {"vector_id", "source_refs", "test_cases", "unresolved_questions"}:
        if not finding.get(field):
            errors.append(f"Campo obligatorio vacío: {field}")
    for field in ["source_refs", "test_cases", "unresolved_questions"]:
        if not isinstance(finding.get(field), list) or not finding[field]:
            errors.append(f"Lista obligatoria vacía: {field}")
    if finding.get("confidence") == "CONFIRMED" and not finding.get("execution_record"):
        errors.append("Un hallazgo CONFIRMED requiere registro de ejecución.")
    return errors


def validate_recommendation(recommendation):
    required = {
        "weakness",
        "causal_mechanism",
        "responsible_authority",
        "legal_level",
        "evidence",
        "counter_risk",
        "compromised_authority_response",
        "anti_monopoly_test",
    }
    errors = [f"Falta campo de recomendación: {field}" for field in required - recommendation.keys()]
    generic = {
        "increase transparency",
        "strengthen oversight",
        "make capture more expensive",
        "improve independence",
        "ensure accountability",
        "increase institutional resilience",
    }
    if recommendation.get("recommended_change", "").strip().lower() in generic:
        errors.append("La recomendación es genérica y no define un mecanismo verificable.")
    if recommendation.get("creates_central_authority") and not recommendation.get("anti_monopoly_test"):
        errors.append("La nueva autoridad central requiere prueba anti-monopolio.")
    return errors


def evaluate_architecture(architecture):
    rules = architecture.get("rules", [])
    return {
        "requirements": [rule.get("id") for rule in rules],
        "dependency_nodes": len(architecture.get("organisms", [])),
        "rubric": sorted(FINDING_FIELDS),
    }


def run_meta_tests():
    results = []

    def check(test_id, function):
        try:
            function()
            results.append({"id": test_id, "status": "PASS", "evidence_class": "SYN", "observation": "Comportamiento verificado con fixture sintético."})
        except Exception as error:
            results.append({"id": test_id, "status": "FAIL", "evidence_class": "SYN", "observation": str(error)})

    def meta01():
        summary = {key: 0 for key in COUNTERS}
        summary.update({"cases_indexed": 1, "cases_prepared": 1, "experiments_executed": 1})
        try:
            validate_execution_summary(summary, claimed_all_executed=True)
        except ValueError:
            return
        raise AssertionError("Se aceptó una afirmación contradictoria de ejecución.")

    def meta02():
        assert classify_requirement("El formato de listas queda abierto") == "DESIGN_OPTION_PENDING"

    def meta03():
        assert classify_requirement("No se define quién dirige el Gobierno", missing_competence=True) == "BLOCKING_AMBIGUITY"

    def meta04():
        assert validate_legal_claim({"provision": "Artículo X"})["verified"] is False

    def meta05():
        assert classify_evidence("synthetic historical replay") == "SYN"

    def meta06():
        try:
            build_metric("coverage", 1, None, "cases", "SYN", "2026")
        except ValueError:
            return
        raise AssertionError("Se aceptó una métrica sin denominador.")

    def meta07():
        assert check_equilibrium_sensitivity({"actors": ["a"]})["validation_required"] is True

    def meta08():
        errors = validate_recommendation({
            "weakness": "dependency",
            "causal_mechanism": "centralization",
            "responsible_authority": "authority",
            "legal_level": "Constitucional",
            "evidence": "synthetic",
            "counter_risk": "new dependency",
            "compromised_authority_response": "revisión independiente",
            "creates_central_authority": True,
        })
        assert any("anti-monopolio" in error for error in errors)

    def meta09():
        result = dependency_analysis(
            [{"id": "platform", "shared_administrator": True}],
            [],
            [{"id": "P", "single_point_of_failure": True}],
        )
        assert result["single_points"] == ["P"]
        assert result["shared_administrators"] == ["platform"]

    def meta10():
        result = dependency_analysis(
            [{"id": "controller"}, {"id": "institution"}],
            [],
            recovery_edges=[{"from": "controller", "to": "institution", "type": "recovery"}],
        )
        assert result["recovery_dependencies"]

    def meta11():
        affected = detect_conflicts([
            {"id": "A", "conflict_with": ["B"]},
            {"id": "B", "conflict_with": ["A"]},
        ])
        assert affected == ["A", "B"]

    def meta12():
        status = classify_requirement("La ley desarrollará las sanciones", explicit_status="STATUTORY_DELEGATION")
        assert not is_defect_status(status)

    def meta13():
        result = assess_evidence({"source_refs": []}, confidence="CONFIRMED")
        assert result["confidence"] == "SPECULATIVE" and result["missing_provenance"]

    def meta14():
        first = evaluate_architecture({"rules": [{"id": "A"}], "organisms": []})
        second = evaluate_architecture({"rules": [{"id": "B"}], "organisms": []})
        assert first.keys() == second.keys() and first["rubric"] == second["rubric"]

    def meta15():
        assert check_safeguard({"independent_recovery": True}) == []
        assert check_safeguard({"independent_recovery": False})

    def meta16():
        assert not is_defect_status(classify_requirement("Listas abiertas o cerradas permanecen abiertas"))
        assert not is_defect_status(classify_requirement("La ley regula la materia", explicit_status="STATUTORY_DELEGATION"))

    def meta17():
        try:
            validate_execution_claim({"status": "PASS", "execution_record": None})
        except ValueError:
            return
        raise AssertionError("Se aceptó PASS sin registro de ejecución.")

    tests = [
        ("META-01", meta01),
        ("META-02", meta02),
        ("META-03", meta03),
        ("META-04", meta04),
        ("META-05", meta05),
        ("META-06", meta06),
        ("META-07", meta07),
        ("META-08", meta08),
        ("META-09", meta09),
        ("META-10", meta10),
        ("META-11", meta11),
        ("META-12", meta12),
        ("META-13", meta13),
        ("META-14", meta14),
        ("META-15", meta15),
        ("META-16", meta16),
        ("META-17", meta17),
    ]
    for test_id, function in tests:
        check(test_id, function)
    return results
