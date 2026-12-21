#!/usr/bin/env python3
import csv
import json
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
HARNESS_ROOT = SCRIPT_DIR.parent
REPO_ROOT = HARNESS_ROOT.parents[1]
INPUT_ROOT = HARNESS_ROOT / "data" / "inputs" / "empirical"
MANIFEST_PATH = INPUT_ROOT / "manifest.json"
REPORTS_DIR = HARNESS_ROOT / "reports" / "empirical"


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def metric(name, numerator, denominator, population, provenance, period, limitations, formula=None, missing_treatment="No se imputan datos faltantes."):
    if denominator in (None, 0):
        raise ValueError(f"La métrica {name} requiere denominador conocido y distinto de cero.")
    return {
        "name": name,
        "formula": formula or f"{numerator} / {denominator}",
        "numerator": numerator,
        "denominator": denominator,
        "population": population,
        "sample_size": denominator,
        "data_provenance": provenance,
        "time_period": period,
        "missing_data_treatment": missing_treatment,
        "confidence_interval": None,
        "limitations": limitations,
        "value": numerator / denominator,
    }


def base_report(dataset, rows, metrics, observations):
    return {
        "dataset_id": dataset["id"],
        "evidence_class": "EMP",
        "status": "DESCRIPTIVE_EXECUTED",
        "causal_inference": False,
        "representativeness": "LIMITED_SAMPLE_OR_FILTERED_SNAPSHOT",
        "sha256": dataset["sha256"],
        "source": dataset["source"],
        "rows": rows,
        "metrics": metrics,
        "not_calculated": [],
        "observations": observations,
        "limitations": dataset["limitations"],
    }


def secop_report(dataset):
    rows = read_csv(REPO_ROOT / dataset["path"])
    contracts = sum(int(row["contracts"]) for row in rows)
    valued = sum(int(row["valued_contracts"]) for row in rows)
    total_value = sum(float(row["total_contract_value_cop"]) for row in rows if row["total_contract_value_cop"])
    direct = sum(
        int(row["contracts"]) for row in rows
        if "directa" in row["modality"].lower()
    )
    provenance = f"EMP-SECOP-001 — {dataset['source']['dataset_url']}"
    period = "2024-01; muestra acotada de 500 registros fuente"
    population = "Contratos de la muestra acotada, agregados por mes, modalidad y departamento; no población nacional."
    limitations = dataset["limitations"]
    metrics = []
    not_calculated = []
    if contracts:
        metrics.extend([
            metric(
                "contract_value_coverage",
                valued,
                contracts,
                population,
                provenance,
                period,
                limitations,
                missing_treatment="Los contratos sin valor se cuentan como missing y no se imputan.",
            ),
            metric(
                "direct_award_share_in_sample",
                direct,
                contracts,
                population,
                provenance,
                period,
                limitations + ["La categoría se clasifica por la cadena 'directa' en la modalidad publicada."],
            ),
        ])
    else:
        not_calculated.extend([
            {"name": "contract_value_coverage", "reason": "La muestra agregada no contiene contratos."},
            {"name": "direct_award_share_in_sample", "reason": "La muestra agregada no contiene contratos."},
        ])
    if valued:
        metrics.append(metric(
            "average_contract_value_cop_per_valued_contract",
            round(total_value, 2),
            valued,
            population,
            provenance,
            period,
            limitations,
            formula="sum(total_contract_value_cop) / sum(valued_contracts)",
        ))
    else:
        not_calculated.append({
            "name": "average_contract_value_cop_per_valued_contract",
            "reason": "No hay contratos con valor; el promedio no es calculable.",
        })
    observations = {
        "source_rows": dataset["source_rows"],
        "aggregate_rows": len(rows),
        "contracts": contracts,
        "total_contract_value_cop": round(total_value, 2),
        "missing_contract_value_rows": dataset["source"].get("missing_contract_value_rows", 0),
        "modalities": sorted({row["modality"] for row in rows}),
    }
    report = base_report(dataset, len(rows), metrics, observations)
    report["not_calculated"] = not_calculated
    return report


def vdem_report(dataset):
    rows = read_csv(REPO_ROOT / dataset["path"])
    index_field = "Electoral democracy index"
    nonmissing = [row for row in rows if row.get(index_field, "") not in (None, "")]
    countries = sorted({row["Code"] for row in rows})
    years = sorted({int(row["Year"]) for row in rows})
    provenance = f"EMP-VDEM-001 — {dataset['source']['dataset_url']}"
    population = "Celdas país-año del snapshot filtrado por OWID/V-Dem."
    limitations = dataset["limitations"]
    metrics = []
    not_calculated = []
    if not rows:
        period = "snapshot vacío"
        not_calculated.extend([
            {"name": name, "reason": "El snapshot no contiene filas."}
            for name in ["index_coverage", "expected_country_year_cell_coverage", "mean_electoral_democracy_index"]
        ])
        observations = {
            "countries": [], "year_min": None, "year_max": None, "expected_cells": 0,
            "missing_index_rows": 0, "colombia_first": None, "colombia_last": None,
            "processing_note": dataset["source"].get("processing_note", ""),
        }
        report = base_report(dataset, 0, metrics, observations)
        report["not_calculated"] = not_calculated
        return report

    expected_cells = len(countries) * (max(years) - min(years) + 1)
    period = f"{min(years)}-{max(years)}; países: {', '.join(countries)}"
    metrics.extend([
        metric(
            "index_coverage",
            len(nonmissing),
            len(rows),
            population,
            provenance,
            period,
            limitations,
        ),
        metric(
            "expected_country_year_cell_coverage",
            len(rows),
            expected_cells,
            population,
            provenance,
            period,
            limitations + ["El denominador esperado se calcula como países × años entre el mínimo y máximo observado."],
        ),
    ])
    if nonmissing:
        metrics.append(metric(
            "mean_electoral_democracy_index",
            round(sum(float(row[index_field]) for row in nonmissing), 6),
            len(nonmissing),
            population,
            provenance,
            period,
            limitations,
            formula="sum(Electoral democracy index) / nonmissing_rows",
        ))
    else:
        not_calculated.append({
            "name": "mean_electoral_democracy_index",
            "reason": "No hay valores no faltantes; el promedio no es calculable.",
        })
    colombia = sorted(
        (row for row in nonmissing if row["Code"] == "COL"),
        key=lambda row: int(row["Year"]),
    )
    observations = {
        "countries": countries,
        "year_min": min(years),
        "year_max": max(years),
        "expected_cells": expected_cells,
        "missing_index_rows": len(rows) - len(nonmissing),
        "colombia_first": colombia[0] if colombia else None,
        "colombia_last": colombia[-1] if colombia else None,
        "processing_note": dataset["source"].get("processing_note", ""),
    }
    report = base_report(dataset, len(rows), metrics, observations)
    report["not_calculated"] = not_calculated
    return report


def world_bank_report(dataset):
    rows = read_csv(REPO_ROOT / dataset["path"])
    indicators = sorted({row["indicator_id"] for row in rows})
    provenance = f"EMP-WB-001 — {dataset['source']['dataset_url']}"
    period = "2000-2023"
    limitations = dataset["limitations"]
    metrics = []
    not_calculated = []
    observations = {"indicators": {}}
    for indicator in indicators:
        subset = [row for row in rows if row["indicator_id"] == indicator]
        nonmissing = [row for row in subset if row["value_missing"].lower() != "true" and row["value"] != ""]
        missing = len(subset) - len(nonmissing)
        name = subset[0]["indicator_name"]
        pop = f"Serie {indicator} ({name}) para los países del snapshot."
        metrics.append(metric(
            f"{indicator}_nonmissing_coverage",
            len(nonmissing),
            len(subset),
            pop,
            provenance,
            period,
            limitations,
            missing_treatment="Valores nulos conservados como faltantes; no se imputan.",
        ))
        if nonmissing:
            metrics.append(metric(
                f"{indicator}_mean_nonmissing",
                round(sum(float(row["value"]) for row in nonmissing), 6),
                len(nonmissing),
                pop,
                provenance,
                period,
                limitations + ["El promedio se calcula solo sobre observaciones no faltantes."],
                formula="sum(value) / nonmissing_rows",
            ))
        else:
            not_calculated.append({
                "name": f"{indicator}_mean_nonmissing",
                "reason": "No hay observaciones no faltantes; no se calcula el promedio.",
                "population": pop,
                "data_provenance": provenance,
                "time_period": period,
            })
        observations["indicators"][indicator] = {
            "name": name,
            "rows": len(subset),
            "nonmissing": len(nonmissing),
            "missing": missing,
        }
    report = base_report(dataset, len(rows), metrics, observations)
    report["not_calculated"] = not_calculated
    return report


def main():
    try:
        manifest = load_json(MANIFEST_PATH)
    except (OSError, json.JSONDecodeError) as error:
        print(f"Error de lectura del manifest empírico: {error}", file=sys.stderr)
        return 1
    reporters = {
        "EMP-SECOP-001": secop_report,
        "EMP-VDEM-001": vdem_report,
        "EMP-WB-001": world_bank_report,
    }
    reports = []
    errors = []
    for dataset in manifest.get("datasets", []):
        reporter = reporters.get(dataset.get("id"))
        if reporter is None:
            errors.append(f"{dataset.get('id')}: no hay runner descriptivo.")
            continue
        try:
            report = reporter(dataset)
        except (OSError, KeyError, ValueError, TypeError, csv.Error) as error:
            errors.append(f"{dataset.get('id')}: {type(error).__name__}: {error}")
            continue
        write_json(REPORTS_DIR / f"{report['dataset_id']}.json", report)
        reports.append(report)
    summary = {
        "status": "DESCRIPTIVE_ONLY" if reports and not errors else "PARTIAL",
        "evidence_class": "EMP",
        "causal_inference": False,
        "datasets_descriptivos_ejecutados": len(reports),
        "experimentos_formales_completados": 0,
        "datasets": [
            {
                "dataset_id": report["dataset_id"],
                "status": report["status"],
                "rows": report["rows"],
                "metrics": len(report["metrics"]),
                "not_calculated": len(report.get("not_calculated", [])),
                "report": f"reports/empirical/{report['dataset_id']}.json",
            }
            for report in reports
        ],
        "limitations": [limitation for report in reports for limitation in report["limitations"]],
        "errors": errors,
        "notice": "Snapshots reales y descriptivos. No son experimentos causales, estimaciones nacionales ni validación de una arquitectura constitucional.",
    }
    write_json(REPORTS_DIR / "summary.json", summary)
    lines = [
        "# Evidencia empírica descriptiva SPEC-003",
        "",
        "> ADVERTENCIA: estos snapshots son descriptivos y tienen muestras o filtros limitados. No demuestran captura, causalidad, resiliencia nacional ni validez jurídica.",
        "",
        f"- Datasets descriptivos ejecutados: **{summary['datasets_descriptivos_ejecutados']}**.",
        f"- Experimentos formales completados: **{summary['experimentos_formales_completados']}**.",
        "",
        "| Dataset | Filas | Métricas | Estado |",
        "|---|---:|---:|---|",
    ]
    for dataset in summary["datasets"]:
        lines.append(f"| {dataset['dataset_id']} | {dataset['rows']} | {dataset['metrics']} | {dataset['status']} |")
    for report in reports:
        lines.extend([
            "",
            f"## {report['dataset_id']}",
            "",
            f"- Procedencia: {report['source'].get('dataset_url', 'ver manifest')}",
            f"- Hash: `{report['sha256']}`",
            "",
            "| Métrica | Valor | Numerador | Denominador | Población |",
            "|---|---:|---:|---:|---|",
        ])
        for item in report["metrics"]:
            value = item["value"] if item["value"] is not None else "no calculable"
            lines.append(f"| {item['name']} | {value} | {item['numerator']} | {item['denominator']} | {item['population']} |")
        if report.get("not_calculated"):
            lines.extend(["", "Métricas no calculables:"])
            lines.extend(f"- {item['name']}: {item['reason']}" for item in report["not_calculated"])
        lines.extend(["", "Limitaciones:"])
        lines.extend(f"- {limitation}" for limitation in report["limitations"])
    lines.extend(["", "## Errores", ""])
    lines.extend(f"- {error}" for error in errors) if errors else lines.append("- Ninguno.")
    lines.extend([
        "",
        "## Reproducción local sin red",
        "",
        "```bash",
        "python3 -B harness/SPEC-003/scripts/build_dataset_catalog.py",
        "python3 -B harness/SPEC-003/scripts/run_empirical.py",
        "```",
        "",
        "La refrescación opcional de snapshots requiere red y está en `scripts/fetch_empirical.py`.",
        "",
    ])
    (REPORTS_DIR / "report.md").write_text("\n".join(lines), encoding="utf-8")
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    print(f"Evidencia empírica descriptiva: {len(reports)} datasets; experimentos formales completados=0.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
