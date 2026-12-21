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
        "> Este informe presenta estructura y enlaces a las capas sintéticas. Los resultados ANC y FIS son hipótesis de modelo, no evidencia empírica ni causal.",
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
        "## Experimentos empíricos",
        "",
        "| Experimento | Estado | Datos | Resultado |",
        "|---|---|---|---|",
    ])

    for experiment in manifest.get("experiments", []):
        result = "No ejecutado como experimento formal con microdatos; la capa sintética se reporta por separado." if experiment.get("status") == "pending" else "Revisar evidencia versionada."
        lines.append(
            "| {id} | {status} | {data} | {result} |".format(
                id=cell(experiment.get("id", "")),
                status=cell(experiment.get("status", "")),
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
            f"- Estado fiscal sintético: `{fiscal['status']}`; SPEC-004 formal ejecutado: {'sí' if fiscal.get('formal_spec004_executed') else 'no'}.",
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
