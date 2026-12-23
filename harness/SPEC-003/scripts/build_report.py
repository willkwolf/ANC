#!/usr/bin/env python3
import json
import sys

from validate_harness import HARNESS_ROOT, MANIFEST_PATH, load_json


def cell(value):
    return str(value).replace("|", "\\|").replace("\n", " ")


def optional_json(path):
    try:
        return load_json(path)
    except (OSError, json.JSONDecodeError):
        return {}


def main():
    try:
        manifest = load_json(MANIFEST_PATH)
        validation = load_json(HARNESS_ROOT / "reports" / "validation-latest.json")
    except (OSError, json.JSONDecodeError) as error:
        print(f"Error de lectura: {error}", file=sys.stderr)
        return 1

    anc_summary = optional_json(HARNESS_ROOT / "reports" / "anc" / "summary.json")
    fiscal = optional_json(HARNESS_ROOT / "reports" / "anc" / "fiscal-report.json")
    spec004 = optional_json(HARNESS_ROOT.parent / "SPEC-004" / "reports" / "summary.json")

    lines = [
        "# Informe de investigación SPEC-003",
        "",
        "## Resumen",
        "",
        f"- Estado estructural: `{validation.get('status', 'unknown')}`.",
        f"- Casos indexados: {validation.get('cases_indexed', 0)}.",
        f"- Casos ejecutados: {validation.get('cases_executed', 0)}.",
        f"- Experimentos pendientes: {len(validation.get('experiments_pending', []))}.",
        "",
        "> Este informe presenta estructura y enlaces a las capas SYN, EMP y DOC. Los resultados ANC/FIS son hipótesis de modelo; los snapshots EMP son descriptivos y no prueban causalidad.",
        "",
        "## Pruebas del harness",
        "",
        "| Caso | Categoría | Objetivo | Estado | Requisitos |",
        "|---|---|---|---|---|",
    ]

    for entry in manifest.get("cases", []):
        case = load_json(HARNESS_ROOT / entry["path"])
        lines.append(
            "| {id} | {category} | {objective} | {status} | {requirements} |".format(
                id=cell(entry["id"]),
                category=cell(entry["category"]),
                objective=cell(case.get("objective", "")),
                status=cell(entry["status"]),
                requirements=cell(", ".join(case.get("requirements", []))),
            )
        )

    lines.extend([
        "",
        "## Experimentos, verificación y pruebas operativas",
        "",
        "| Experimento | Clase | Tipo | Estado | Validación | Datos | Resultado |",
        "|---|---|---|---|---|---|---|",
    ])

    for experiment in manifest.get("experiments", []):
        evidence_type = experiment.get("evidence_type", "empirical")
        if evidence_type == "formal_verification":
            result = "Ejecución sintética; verificación formal de invariantes y transiciones pendiente."
        elif evidence_type == "operational_test":
            result = "Ejecución sintética; prueba operativa pendiente y vinculada a REC-01/G6."
        else:
            result = "No ejecutado como experimento empírico con datos reales; la capa sintética se reporta por separado."
        lines.append(
            "| {id} | {evidence_class} | {evidence_type} | {status} | {validation_state} | {data} | {result} |".format(
                id=cell(experiment.get("id", "")),
                evidence_class=cell(experiment.get("evidence_class", "UNKNOWN")),
                evidence_type=cell(evidence_type),
                status=cell(experiment.get("status", "")),
                validation_state=cell(experiment.get("validation_state", "PENDING")),
                data=cell(experiment.get("data", "")),
                result=cell(result),
            )
        )

    lines.extend([
        "",
        "## Evaluación ANC y fiscal sintética",
        "",
    ])
    if anc_summary.get("document_id"):
        lines.append(f"- Documento evaluado: `{anc_summary['document_id']}`.")
    else:
        lines.append(f"- Documento evaluado: `{manifest.get('anc', {}).get('input', 'propuesta-anc.md')}`.")
    if fiscal.get("criteria"):
        lines.extend([
            f"- Estado fiscal sintético: `{fiscal['status']}`; validación formal SPEC-004: {'completada' if fiscal.get('formal_spec004_executed') else 'pendiente'}.",
            "",
            "| Criterio | Estado sintético |",
            "|---|---|",
        ])
        for item in fiscal["criteria"]:
            lines.append(f"| {item['id']} — {cell(item['name'])} | {item['status']} |")
        lines.extend([
            "",
            f"- Escenarios FIS evaluados sintéticamente: {fiscal.get('summary', {}).get('scenarios_total', 0)}.",
            "- [Informe ANC detallado](anc/security-report.md) y [informe fiscal](anc/fiscal-report.md).",
        ])
    else:
        lines.append("- El reporte fiscal aún no está disponible; ejecute `run_anc.py` o `run_synthetic.py`.")

    if spec004:
        lines.extend([
            "",
            "## Validación SPEC-004",
            "",
            f"- Estado: `{spec004.get('status')}`; meta-tests: {spec004.get('meta_tests_passed', 0)}/{spec004.get('meta_tests_total', 0)}.",
            "- Evidencia EMP descriptiva y escenarios SYN vinculados sin afirmaciones causales.",
            "- [Informe SPEC-004](../../SPEC-004/reports/report.md).",
            "",
            "| Criterio | Estado sintético | Estado formal |",
            "|---|---|---|",
        ])
        for item in spec004.get("acceptance_matrix", []):
            lines.append(f"| {item['id']} — {cell(item['name'])} | {item['synthetic_status']} | {item['formal_status']} |")
        lines.extend([
            "",
            f"- Escenarios sintéticos ejecutados: {spec004.get('counters', {}).get('scenario_runs_executed', 0)}.",
            "- G6 y G7 permanecen bloqueados hasta evidencia de recuperación real y revisión jurídica.",
        ])

    if validation.get("errors"):
        lines.extend(["", "## Errores de validación", ""])
        lines.extend(f"- {error}" for error in validation["errors"])

    lines.extend([
        "",
        "## Reproducción",
        "",
        "```bash",
        "python3 -B harness/SPEC-003/scripts/validate_harness.py --report harness/SPEC-003/reports/validation-latest.json",
        "python3 -B harness/SPEC-003/scripts/run_all.py",
        "python3 -B harness/SPEC-003/scripts/build_report.py",
        "python3 -B harness/SPEC-003/scripts/run_anc.py",
        "python3 -B harness/SPEC-003/scripts/run_synthetic.py",
        "python3 -B harness/SPEC-003/scripts/run_research.py",
        "python3 -B harness/SPEC-004/scripts/run_spec004.py",
        "python3 -B -m unittest discover -s tests -v",
        "```",
        "",
    ])

    output = HARNESS_ROOT / "reports" / "research-report.md"
    output.write_text("\n".join(lines), encoding="utf-8")
    print(f"Informe Markdown: {output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
