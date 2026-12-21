#!/usr/bin/env python3

STATUSES = {"defined", "partial", "missing"}


def cell(value):
    return str(value).replace("|", "\\|").replace("\n", " ")


def control_status(controls, required):
    defined = [item for item in required if controls[item]["status"] == "defined"]
    partial = [item for item in required if controls[item]["status"] == "partial"]
    missing = [item for item in required if controls[item]["status"] == "missing"]
    if required and len(defined) == len(required):
        status = "PASS_SYNTHETIC"
    elif defined or partial:
        status = "PARTIAL"
    else:
        status = "FAIL_SYNTHETIC"
    return status, defined, partial, missing


def evaluate_items(items, controls, scenario=False):
    evaluated = []
    for item in items:
        required = item["required_controls"]
        status, defined, partial, missing = control_status(controls, required)
        result = {
            "id": item["id"],
            "status": status,
            "required_controls": required,
            "covered_controls": defined,
            "partial_controls": partial,
            "missing_controls": missing,
            "rule_ids": item.get("rule_ids", []),
        }
        if scenario:
            result.update({
                "sequence": item["sequence"],
                "vulnerability": item["vulnerability"],
                "consequence": item["consequence"],
                "safeguard": item["safeguard"],
                "evidence_status": "synthetic_not_empirical",
            })
        else:
            result.update({
                "name": item["name"],
                "finding": item["finding"],
                "required_evidence": item["required_evidence"],
            })
        evaluated.append(result)
    return evaluated


def validate_architecture(architecture):
    controls = architecture.get("controls", [])
    criteria = architecture.get("criteria", [])
    scenarios = architecture.get("scenarios", [])
    if not controls or not criteria or len(scenarios) != 8:
        raise ValueError("La arquitectura fiscal requiere controles, cinco criterios y ocho escenarios FIS.")
    control_ids = [item["id"] for item in controls]
    if len(control_ids) != len(set(control_ids)):
        raise ValueError("Los identificadores de controles fiscales deben ser únicos.")
    for item in controls:
        if item.get("status") not in STATUSES:
            raise ValueError(f"Estado de control fiscal inválido: {item.get('id')}")
    known = set(control_ids)
    for item in [*criteria, *scenarios]:
        unknown = set(item.get("required_controls", [])) - known
        if unknown:
            raise ValueError(f"Controles fiscales no declarados en {item['id']}: {sorted(unknown)}")
    criterion_ids = [item["id"] for item in criteria]
    if criterion_ids != ["C1", "C2", "C3", "C4", "C5"]:
        raise ValueError("Los criterios deben estar ordenados como C1 a C5.")
    scenario_ids = [item["id"] for item in scenarios]
    if scenario_ids != [f"FIS-{index:02d}" for index in range(1, 9)]:
        raise ValueError("Los escenarios deben estar ordenados como FIS-01 a FIS-08.")


def evaluate_fiscal_architecture(proposal):
    architecture = proposal.get("fiscal_architecture")
    if not architecture:
        return {
            "status": "NOT_APPLICABLE",
            "synthetic": True,
            "not_empirical": True,
            "formal_spec004_executed": False,
            "criteria": [],
            "scenarios": [],
            "limitations": ["La propuesta no contiene el bloque fiscal ANC-ARQ-004."],
        }
    validate_architecture(architecture)
    controls = {item["id"]: item for item in architecture["controls"]}
    criteria = evaluate_items(architecture["criteria"], controls)
    scenarios = evaluate_items(architecture["scenarios"], controls, scenario=True)
    formal_pending = bool(architecture.get("legal_review_pending", True)) or not bool(architecture.get("formal_spec004_executed", False))
    all_synthetic_pass = all(item["status"] == "PASS_SYNTHETIC" for item in [*criteria, *scenarios])
    status = "PARTIAL" if formal_pending or not all_synthetic_pass else "SYNTHETIC_COMPLETE"
    acceptance = {
        item["id"]: {
            "name": item["name"],
            "synthetic_status": item["status"],
            "formal_status": "PENDING" if formal_pending else "SYNTHETIC_ONLY",
            "superada_formalmente": False if formal_pending else item["status"] == "PASS_SYNTHETIC",
        }
        for item in criteria
    }
    return {
        "addendum_id": architecture["addendum_id"],
        "addendum_version": architecture["version"],
        "status": status,
        "synthetic": True,
        "not_empirical": True,
        "formal_spec004_executed": bool(architecture.get("formal_spec004_executed", False)),
        "legal_review_pending": bool(architecture.get("legal_review_pending", True)),
        "criteria": criteria,
        "scenarios": scenarios,
        "acceptance": acceptance,
        "summary": {
            "criteria_total": len(criteria),
            "criteria_passed_synthetic": sum(item["status"] == "PASS_SYNTHETIC" for item in criteria),
            "scenarios_total": len(scenarios),
            "scenarios_passed_synthetic": sum(item["status"] == "PASS_SYNTHETIC" for item in scenarios),
            "scenarios_partial": sum(item["status"] == "PARTIAL" for item in scenarios),
            "scenarios_failed_synthetic": sum(item["status"] == "FAIL_SYNTHETIC" for item in scenarios),
        },
        "limitations": [
            "La evaluación deriva de controles declarados en el modelo; no verifica su operación jurídica ni institucional.",
            "PASS_SYNTHETIC no significa superación de SPEC-004 ni evidencia empírica de resistencia.",
            "La revisión de concordancias, del Acto Legislativo 03 de 2024 y de leyes orgánicas queda pendiente.",
            "No se ejecutaron microdatos, backtesting fiscal ni validación adversarial formal.",
        ],
    }


def build_fiscal_markdown(report):
    lines = [
        "# Evaluación fiscal ANC-ARQ-004 — capa sintética",
        "",
        f"- Adenda: `{report.get('addendum_id', 'no aplicable')}` versión `{report.get('addendum_version', 'no aplicable')}`.",
        f"- Estado: `{report['status']}`.",
        f"- Validación formal SPEC-004: {'completada' if report['formal_spec004_executed'] else 'pendiente'}.",
        "",
        "> PASS_SYNTHETIC indica que el modelo declara los controles requeridos; no demuestra operación jurídica, resistencia real ni superación de SPEC-004.",
        "",
        "## Criterios de aceptación",
        "",
        "| ID | Criterio | Estado sintético | Controles parciales | Controles faltantes |",
        "|---|---|---|---|---|",
    ]
    for item in report.get("criteria", []):
        lines.append(
            f"| {item['id']} | {cell(item['name'])} | {item['status']} | "
            f"{cell(', '.join(item['partial_controls']) or 'ninguno')} | {cell(', '.join(item['missing_controls']) or 'ninguno')} |"
        )
    lines.extend([
        "",
        "## Escenarios adversariales FIS",
        "",
        "| ID | Estado sintético | Punto de fallo | Salvaguarda requerida |",
        "|---|---|---|---|",
    ])
    for item in report.get("scenarios", []):
        lines.append(f"| {item['id']} | {item['status']} | {cell(item['vulnerability'])} | {cell(item['safeguard'])} |")
    lines.extend(["", "## Limitaciones", ""])
    lines.extend(f"- {item}" for item in report.get("limitations", []))
    lines.append("")
    return "\n".join(lines)
