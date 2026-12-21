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

    empirical = optional_json(HARNESS_ROOT / "reports" / "empirical" / "summary.json")
    documentary = optional_json(HARNESS_ROOT / "reports" / "historical" / "documentary-summary.json")
    catalog = optional_json(HARNESS_ROOT / "reports" / "datasets" / "catalog.json")

    lines = [
        "# Informe de investigación SPEC-003",
        "",
        "## Resumen",
        "",
        f"- Estado estructural: `{validation.get('status', 'unknown')}`.",
        f"- Casos indexados: {validation.get('cases_indexed', 0)}.",
        f"- Casos preparados: {validation.get('cases_prepared', 0)}.",
        f"- Casos ejecutados: {validation.get('cases_executed', 0)}.",
        f"- Casos pasados / fallidos / bloqueados: {validation.get('cases_passed', 0)} / {validation.get('cases_failed', 0)} / {validation.get('cases_blocked', 0)}.",
        f"- Experimentos pendientes: {len(validation.get('experiments_pending', []))}.",
        f"- Datasets empíricos descriptivos ejecutados: {empirical.get('datasets_descriptivos_ejecutados', 0)}.",
        f"- Experimentos formales con microdatos completados: {empirical.get('experimentos_formales_completados', 0)}.",
        f"- Replays históricos documentales ejecutados: {documentary.get('replays_executed', 0)}.",
        "",
        "> Este informe separa estructura, modelos sintéticos, snapshots empíricos descriptivos y fuentes documentales. Ninguna capa certifica por sí sola la ausencia de captura o demuestra causalidad.",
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
        "## Evidencia empírica descriptiva (capa separada)",
        "",
        "> Los snapshots EMP son reales pero descriptivos; no son experimentos causales ni calibran los payoffs.",
        "",
    ])
    if empirical.get("datasets"):
        lines.extend([
            "| Dataset | Filas | Métricas | Métricas no calculables | Estado |",
            "|---|---:|---:|---:|---|",
        ])
        for dataset in empirical["datasets"]:
            lines.append(
                f"| {cell(dataset['dataset_id'])} | {dataset['rows']} | {dataset['metrics']} | "
                f"{dataset.get('not_calculated', 0)} | {cell(dataset['status'])} |"
            )
        lines.extend(["", "[Informe empírico descriptivo](empirical/report.md)."])
    else:
        lines.append("No hay snapshots empíricos descriptivos disponibles en esta ejecución.")

    lines.extend([
        "",
        "## Fuentes documentales y modelos sintéticos",
        "",
        f"- Documentos históricos indexados: {documentary.get('documents_indexed', 0)}; replays ejecutados: {documentary.get('replays_executed', 0)}.",
        f"- Catálogo de datasets: `{catalog.get('status', 'no disponible')}`.",
        "- [Registro documental](historical/documentary-report.md).",
        "- [Catálogo reproducible](datasets/report.md).",
        "- [Informe sintético y modelos de juego](synthetic-report.md).",
        "",
    ])

    if validation.get("errors"):
        lines.extend(["", "## Errores de validación", ""])
        lines.extend(f"- {error}" for error in validation["errors"])

    lines.extend([
        "",
        "## Reproducción",
        "",
        "```bash",
        "python3 -B harness/SPEC-003/scripts/run_research.py",
        "# Opcional: refresca snapshots reales y requiere red; puede cambiar hashes:",
        "python3 -B harness/SPEC-003/scripts/fetch_empirical.py",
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
