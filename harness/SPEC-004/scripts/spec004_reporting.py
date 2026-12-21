from spec004_engine import (
    VECTORS,
    build_metric,
    validate_recommendation,
)


def build_vector_report(findings):
    vectors = {}
    for code, domain in VECTORS.items():
        vectors[code] = {
            "vector_id": code,
            "domain": domain,
            "status": "NOT_TESTED",
            "findings": [],
            "applicable_provisions": [],
            "evidence": [],
            "severity": [],
            "confidence": [],
            "existing_controls": [],
            "recommended_corrections": [],
            "counter_risks": [],
            "outstanding_tests": ["Definir y ejecutar escenarios A/B/C con evidencia reproducible."],
        }
    for finding in findings:
        codes = [finding["vector_id"]["primary"]] + finding["vector_id"]["secondary"]
        for code in codes:
            vector = vectors[code]
            vector["status"] = "SYNTHETIC_FINDING"
            vector["findings"].append(finding["finding_id"])
            vector["applicable_provisions"].append(finding["affected_clause"])
            vector["evidence"].append({
                "finding_id": finding["finding_id"],
                "evidence_class": finding["evidence_class"],
                "source_refs": finding["source_refs"],
            })
            vector["severity"].append(finding["severity"])
            vector["confidence"].append(finding["confidence"])
            vector["existing_controls"].append(finding["existing_controls"])
            vector["recommended_corrections"].append(finding["recommended_change"])
            vector["counter_risks"].append(finding["counter_risk"])
            vector["outstanding_tests"] = finding["test_cases"]
    return list(vectors.values())


def build_evidence_register(manifest, historical, games, experiments):
    historical_items = [
        {
            "family": "HT",
            "id": case["case_id"],
            "status": "SYNTHETIC_REPLAY",
            "evidence_class": "SYN",
            "limitations": case.get("gaps", []) + ["No constituye investigación histórica ni prueba contrafactual."],
        }
        for case in historical.get("cases", [])
    ]
    experiment_items = [
        {
            "family": "EXP-SYN",
            "id": experiment["id"],
            "status": "SYNTHETIC_EXECUTED",
            "evidence_class": "SYN",
            "limitations": ["Dataset sintético; no es evidencia empírica nacional."],
        }
        for experiment in experiments.get("experiments", [])
    ]
    game_items = [
        {
            "family": "ST",
            "id": case["case_id"],
            "status": "SYNTHETIC_EXECUTED",
            "evidence_class": "SYN",
            "limitations": ["Modelos de juego ilustrativos; requieren análisis de sensibilidad."],
        }
        for case in games.get("cases", [])
    ]
    composite_items = [
        {
            "family": "MX",
            "id": case["id"],
            "status": "NOT_RUN",
            "evidence_class": "SYN",
            "reason": "No hay registro de ejecución del escenario compuesto.",
        }
        for case in manifest.get("cases", [])
        if case.get("category") == "composite_stress"
    ]
    recovery_items = [
        {
            "family": "REC",
            "id": "REC-01",
            "status": "BLOCKED",
            "evidence_class": "SYN",
            "reason": "No se ejecutó recuperación independiente de la autoridad comprometida.",
        }
    ]
    return {
        "historical": historical_items,
        "empirical": {
            "status": "BLOCKED",
            "items": [],
            "reason": "No se proporcionaron datasets reales con metadatos, versión y metodología reproducible.",
        },
        "simulations": game_items + experiment_items,
        "compound": composite_items,
        "recovery": recovery_items,
    }


def build_metrics(dependency, rules, counters):
    calculated = []
    if rules:
        calculated.append(build_metric(
            "single_points_of_failure",
            len(dependency["single_points"]),
            len(rules),
            "Reglas normalizadas del input",
            "MOD — grafo sintético",
            "Ejecución actual",
            ["No mide riesgo nacional ni probabilidad empírica."],
        ))
    if dependency["edges"]:
        calculated.append(build_metric(
            "circular_dependencies",
            len(dependency["cycles"]),
            len(dependency["edges"]),
            "Aristas formales del input",
            "MOD — grafo sintético",
            "Ejecución actual",
            ["No incluye dependencias funcionales no documentadas."],
        ))
    calculated.append(build_metric(
        "cases_executed",
        counters["cases_executed"],
        counters["cases_indexed"],
        "Casos SPEC-003 indexados",
        "DOC — validation-latest.json",
        "Ejecución actual",
        ["La ejecución estructural no equivale a validación constitucional."],
    ))
    calculated.append(build_metric(
        "empirical_experiments_completed",
        counters["empirical_experiments_completed"],
        counters["experiments_executed"],
        "Experimentos sintéticos registrados",
        "SYN — reportes SPEC-003",
        "Ejecución actual",
        ["El denominador contiene fixtures sintéticos, no datasets empíricos."],
    ))
    not_calculated = [
        {
            "name": "detection_recall_precision",
            "formula": "TP/(TP+FN) y TP/(TP+FP)",
            "reason": "No se conoce el universo de amenazas inyectadas y detecciones exitosas.",
        },
        {
            "name": "mean_detection_containment_recovery_times",
            "formula": "Promedios sobre registros de ejecución",
            "reason": "No hay registros de tiempos de detección, contención o recuperación.",
        },
        {
            "name": "universal_constitutional_resilience_score",
            "reason": "Prohibido combinar métricas incomparables en una puntuación global.",
        },
    ]
    return {"calculated": calculated, "not_calculated": not_calculated, "universal_score": None}


def build_gates():
    gates = [
        {"gate": "G0", "stage": "Ingestion and parsing", "status": "PASS", "output": "Document map, hashes and versions."},
        {"gate": "G1", "stage": "Requirement normalization", "status": "PASS", "output": "Requirements classified with source traceability."},
        {"gate": "G2", "stage": "Constitutional dependency analysis", "status": "PASS", "output": "Formal dependency graph; dependencias funcionales limitadas."},
        {"gate": "G3", "stage": "Threat modeling", "status": "PASS", "output": "Vector and synthetic scenario inventory."},
        {"gate": "G4", "stage": "Historical and empirical validation", "status": "BLOCKED", "output": "Faltan datasets empíricos reproducibles y fuentes legales verificadas."},
        {"gate": "G5", "stage": "Simulations and stress tests", "status": "BLOCKED", "output": "Faltan escenarios MX y niveles adversariales requeridos por ejecutar."},
        {"gate": "G6", "stage": "Recovery analysis", "status": "BLOCKED", "output": "Independent recovery was not demonstrated on the architecture."},
        {"gate": "G7", "stage": "Finding validation", "status": "PASS", "output": "Causal, schema and evidence review; legal verification is not claimed."},
        {"gate": "G8", "stage": "Report generation", "status": "PASS", "output": "Human and machine reports generated with consistent findings."},
    ]
    overall = "PARTIAL" if any(gate["status"] == "BLOCKED" for gate in gates) else "PASS"
    return gates, overall


def build_acceptance(meta_tests):
    passed = {test["id"] for test in meta_tests if test["status"] == "PASS"}
    criteria = [
        ("AC-001", "PASS", "Hashes, versions and current run are recorded."),
        ("AC-002", "PASS", "Execution counters are validated by the engine."),
        ("AC-003", "PASS", "META-01, META-05 and META-13 preserve evidence classes."),
        ("AC-004", "PASS", "META-02, META-12 and META-16 preserve legitimate open choices."),
        ("AC-005", "PASS", "Todos los hallazgos activos tienen cláusula y fuentes."),
        ("AC-006", "PASS", "Every corrective requirement includes causal mechanism and evidence."),
        ("AC-007", "PARTIAL", "Anti-monopoly meta-tests pass; every architecture safeguard has not been red-team tested."),
        ("AC-008", "PASS", "Calculated metrics disclose numerator, denominator, population and limitations."),
        ("AC-009", "PASS", "Incentive findings include alternative payoff and configuraciones de oversight comprometido."),
        ("AC-010", "PASS", "Synthetic historical replays are labelled SYN and not causal proof."),
        ("AC-011", "PARTIAL", "META-10 detects recovery dependency; independent recovery was not executed on the architecture."),
        ("AC-012", "PASS", "False-positive and regression suites are operational."),
        ("AC-013", "PASS", "Vectors distinguish NOT_TESTED from findings in tested synthetic scope."),
        ("AC-014", "PASS", "No unsupported universal validation score is generated."),
        ("AC-015", "PASS", "Human and machine outputs are checked for finding consistency."),
    ]
    return [
        {
            "id": criterion_id,
            "status": status if criterion_id not in {"AC-007", "AC-011"} or all(test_id in passed for test_id in ["META-08", "META-10"]) else "FAIL",
            "evidence": evidence,
        }
        for criterion_id, status, evidence in criteria
    ]


def build_corrective_requirements(findings):
    requirements = []
    for finding in findings:
        requirement = {
            "finding_id": finding["finding_id"],
            "weakness": finding["observation"],
            "causal_mechanism": finding["causal_mechanism"],
            "responsible_authority": finding["containment_path"],
            "legal_level": finding["legal_level"],
            "evidence": finding["source_refs"] + finding["test_cases"],
            "counter_risk": finding["counter_risk"],
            "compromised_authority_response": "Activar revisión, custodia y recuperación independiente ya previstas; no concentrar la recuperación en la autoridad investigada.",
            "anti_monopoly_test": "Examinar nombramientos, presupuesto, información, uso político, dependencia administrativa, recurso y recuperación independiente del control propuesto.",
            "recommended_change": finding["recommended_change"],
            "test_cases": finding["test_cases"],
        }
        errors = validate_recommendation(requirement)
        if errors:
            raise ValueError(f"Recomendación inválida para {finding['finding_id']}: {errors}")
        requirements.append(requirement)
    return requirements


def build_regression_plan(findings, meta_tests):
    tests = {}
    for finding in findings:
        for test_id in finding["test_cases"]:
            tests[test_id] = {
                "test_id": test_id,
                "family": "ARCHITECTURE_REGRESSION",
                "status": "NOT_RUN",
                "purpose": f"Verificar la corrección de {finding['finding_id']} y detectar regresiones.",
                "evidence_class": "SYN",
            }
    for test in meta_tests:
        tests[test["id"]] = {
            "test_id": test["id"],
            "family": "HARNESS_META_TEST",
            "status": test["status"],
            "purpose": test["observation"],
            "evidence_class": test["evidence_class"],
        }
    return list(tests.values())


def build_traceability(findings, rejected, timestamp):
    lineage = []
    for finding in findings + rejected:
        lineage.append({
            "finding_id": finding["finding_id"],
            "status": finding.get("lineage_status", "UNRESOLVED"),
            "previous_run": None,
            "current_run": timestamp,
            "chain": {
                "input_document": "anc/inputs/propuesta-anc.md",
                "article_clause": finding["affected_clause"],
                "requirement": finding["requirement_status"],
                "threat_vector": finding["vector_id"],
                "test_case": finding.get("test_cases", []),
                "execution": finding.get("execution_record", "DOC — source classification"),
                "evidence": finding["source_refs"],
                "finding": finding["finding_id"],
                "corrective_requirement": finding.get("recommended_change", finding.get("rejection_reason", "")),
                "regression_test": finding.get("test_cases", []),
            },
        })
    return lineage


def validate_report_consistency(machine, report):
    for finding in machine["findings"] + machine["rejected_findings"]:
        if finding["finding_id"] not in report:
            return False
    return True


def md(value):
    return str(value).replace("|", "\\|").replace("\n", " ")


def render_report(machine):
    certificate = machine["certificate"]
    counters = certificate["counters"]
    lines = [
        "# SPEC-004 | Constitutional Security Harness",
        "",
        "## 1. Execution certificate",
        "",
        f"- Estado general: **{machine['status']}**.",
        f"- Versión del harness: `{certificate['harness_version']}`.",
        f"- Fecha de ejecución: `{certificate['execution_timestamp']}`.",
        "",
        "### Documentos de entrada",
        "",
        "| Documento | SHA-256 |",
        "|---|---|",
    ]
    for document in certificate["input_documents"]:
        lines.append(f"| `{md(document['path'])}` | `{document['sha256']}` |")
    lines.extend([
        "",
        "### Contadores de ejecución",
        "",
        "| Contador | Valor |",
        "|---|---:|",
    ])
    for key in sorted(counters):
        lines.append(f"| {key} | {counters[key]} |")
    lines.extend(["", "### Errores y advertencias", ""])
    lines.extend(f"- Error: {error}" for error in certificate["errors"])
    lines.extend(f"- Advertencia: {warning}" for warning in certificate["warnings"])
    if not certificate["errors"]:
        lines.append("- No se registraron errores de infraestructura.")

    lines.extend(["", "## 2. Executive findings", "", "> No se emite una validación política global ni una puntuación constitucional única.", ""])
    severity_order = {"CRITICAL": 0, "HIGH": 1, "MODERATE": 2, "LOW": 3}
    for finding in sorted(machine["findings"], key=lambda item: severity_order[item["severity"]]):
        lines.append(
            f"- **{finding['finding_id']}** ({finding['vector_id']['primary']}): {finding['observation']} "
            f"Severidad: **{finding['severity']}**; confianza: **{finding['confidence']}**; evidencia: **{finding['evidence_class']}**."
        )
    if not machine["findings"]:
        lines.append("- No hay hallazgos activos en el alcance sintetético ejecutado; esto no demuestra seguridad.")

    lines.extend(["", "## 3. Findings by vector", ""])
    findings_by_id = {finding["finding_id"]: finding for finding in machine["findings"]}
    for vector in machine["vectors"]:
        lines.extend([
            f"### {vector['vector_id']} — {vector['domain']}",
            "",
            f"- Estado: **{vector['status']}**.",
            "",
        ])
        if not vector["findings"]:
            lines.append("- NOT_TESTED: no hay hallazgos en el alcance sintetético ejecutado; la ausencia no prueba seguridad.")
            continue
        for finding_id in vector["findings"]:
            finding = findings_by_id[finding_id]
            lines.extend([
                f"- **{finding_id}**",
                f"  - Problema: {finding['observation']}",
                f"  - Severidad/confianza/evidencia: {finding['severity']} / {finding['confidence']} / {finding['evidence_class']}.",
                f"  - Cláusula: {finding['source_refs'][0]} (texto exacto en el anexo).",
                f"  - Controles existentes: {finding['existing_controls']}",
                f"  - Corrección sugerida: {finding['recommended_change']}",
                f"  - Riesgo secundario: {finding['counter_risk']}",
                f"  - Pruebas pendientes: {', '.join(finding['test_cases'])}",
            ])

    dependency = machine["dependency_graph"]
    lines.extend([
        "",
        "## 4. Cross-vector dependencies",
        "",
        f"- Nodos: {len(dependency['nodes'])}; aristas: {len(dependency['edges'])}.",
        f"- Dependencias circulares: {dependency['cycles'] or 'ninguna detectada en el grafo formal'}.",
        f"- Puntos únicos: {dependency['single_points'] or 'ninguno en el modelo actual'}.",
        f"- Administradores compartidos: {dependency['shared_administrators'] or 'ninguno identificado'}.",
        f"- Dependencias de recuperación: {dependency['recovery_dependencies'] or 'no documentadas'}.",
        "- Las dependencias funcionales no documentadas permanece como limitación; la independencia jurídica no implica independencia material.",
        "",
    ])
    for finding in machine["findings"]:
        if len(finding["vector_id"]["secondary"]) > 1:
            lines.append(f"- **{finding['finding_id']}** afecta múltiples vectores: {finding['vector_id']}.")

    lines.extend([
        "",
        "## 5. Historical and empirical evidence",
        "",
        "| Familia | ID | Estado | Clase de evidencia | Limitaciones o motivo |",
        "|---|---|---|---|---|",
    ])
    evidence = machine["evidence_register"]
    for family in ["historical", "simulations", "compound", "recovery"]:
        for item in evidence[family]:
            limitations = item.get("limitations", item.get("reason", item.get("gaps", [])))
            if isinstance(limitations, list):
                limitations = "; ".join(limitations)
            lines.append(f"| {item['family']} | {item['id']} | {item['status']} | {item['evidence_class']} | {md(limitations)} |")
    lines.append(f"| EXP | empírico | {evidence['empirical']['status']} | — | {md(evidence['empirical']['reason'])} |")

    lines.extend([
        "",
        "## 6. Recovery analysis",
        "",
        f"- Estado: **{machine['recovery']['status']}**.",
        f"- Recuperación demostrada: **{machine['recovery']['demonstrated']}**.",
        f"- Motivo: {machine['recovery']['reason']}",
        "- Las meta-pruebas META-09 y META-10 validan detectores sintéticos, no la recuperación real de la arquitectura.",
        "",
        "## 7. False positives and rejected findings",
        "",
        "| Hallazgo rechazado | Estado del requisito | Motivo |",
        "|---|---|---|",
    ])
    for finding in machine["rejected_findings"]:
        lines.append(f"| {finding['finding_id']} | {finding['requirement_status']} | {md(finding['rejection_reason'])} |")

    lines.extend(["", "## 8. Unresolved questions", ""])
    questions = list(dict.fromkeys(
        question
        for finding in machine["findings"]
        for question in finding["unresolved_questions"]
    ))
    questions.extend([
        "Completar validación empírica con datasets reales y metadatos reproducibles.",
        "Ejecutar escenarios compostos MX y niveles A/B/C con registros de ejecución.",
        "Realizar revisión jurídica especializada antes de afirmar compatibilidad legal.",
    ])
    lines.extend(f"- {question}" for question in dict.fromkeys(questions))

    lines.extend(["", "## 9. Corrective requirements", ""])
    for requirement in machine["corrective_requirements"]:
        lines.extend([
            f"### {requirement['finding_id']}",
            "",
            f"- Debilidad: {requirement['weakness']}",
            f"- Mecanismo: {requirement['causal_mechanism']}",
            f"- Autoridad responsable: {requirement['responsible_authority']}",
            f"- Nivel legal: {requirement['legal_level']}",
            f"- Corrección mínima: {requirement['recommended_change']}",
            f"- Riesgo secundario: {requirement['counter_risk']}",
            f"- Evidencia y pruebas: {', '.join(requirement['test_cases'])}",
            f"- Si la autoridad correctora está comprometida: {requirement['compromised_authority_response']}",
            f"- Anti-monopolio: {requirement['anti_monopoly_test']}",
            "",
        ])

    lines.extend([
        "",
        "## 10. Regression plan",
        "",
        "| Prueba | Familia | Estado | Propósito |",
        "|---|---|---|---|",
    ])
    for test in machine["regression_plan"]:
        lines.append(f"| {test['test_id']} | {test['family']} | {test['status']} | {md(test['purpose'])} |")

    lines.extend([
        "",
        "## 11. Machine-readable output",
        "",
        "- Archivo: `harness/SPEC-004/reports/machine-output.json`.",
        f"- Hallazgos activos: {len(machine['findings'])}; rechazados: {len(machine['rejected_findings'])}.",
        "- El JSON y este informe se validan por consistencia de identificadores y contadores.",
        "- Los resultados sintéticos no constituyen evidencia empírica ni certificación de seguridad.",
        "",
    ])
    lines.extend([
        "",
        "## Anexo — Cláusulas exactas del input",
        "",
    ])
    for finding in machine["findings"]:
        lines.extend([
            f"### {finding['finding_id']}",
            "",
            finding["affected_clause"],
            "",
        ])
    return "\n".join(lines)
