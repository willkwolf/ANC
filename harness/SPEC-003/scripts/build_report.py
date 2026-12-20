#!/usr/bin/env python3
import json
import sys

from validate_harness import HARNESS_ROOT, MANIFEST_PATH, load_json


def cell(value):
    return str(value).replace("|", "\\|").replace("\n", " ")


def main():
    try:
        manifest = load_json(MANIFEST_PATH)
        validation = load_json(HARNESS_ROOT / "reports" / "validation-latest.json")
    except (OSError, json.JSONDecodeError) as error:
        print(f"Error de lectura: {error}", file=sys.stderr)
        return 1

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
        "> Este informe presenta resultados estructurales. No contiene resultados empíricos ni causales porque los datasets y el motor de simulación no están versionados.",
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
        result = "No ejecutado; faltan datasets y motor de simulación." if experiment.get("status") == "pending" else "Revisar evidencia versionada."
        lines.append(
            "| {id} | {status} | {data} | {result} |".format(
                id=cell(experiment.get("id", "")),
                status=cell(experiment.get("status", "")),
                data=cell(experiment.get("data", "")),
                result=cell(result),
            )
        )

    if validation.get("errors"):
        lines.extend(["", "## Errores de validación", ""])
        lines.extend(f"- {error}" for error in validation["errors"])

    lines.extend([
        "",
        "## Reproducción",
        "",
        "```bash",
        "python3 -B harness/SPEC-003/scripts/run_all.py",
        "python3 -B harness/SPEC-003/scripts/build_report.py",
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
