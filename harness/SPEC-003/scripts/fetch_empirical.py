#!/usr/bin/env python3
import argparse
import csv
import hashlib
import io
import json
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
HARNESS_ROOT = SCRIPT_DIR.parent
REPO_ROOT = HARNESS_ROOT.parents[1]
DEFAULT_OUTPUT = HARNESS_ROOT / "data" / "inputs" / "empirical"
COUNTRIES = "COL;PER;HUN;POL;DEU;USA;CHN;RUS;ISR"
COUNTRY_CODES = set(COUNTRIES.split(";"))
INDICATORS = [
    "NY.GDP.MKTP.KD.ZG",
    "FP.CPI.TOTL.ZG",
    "GC.DOD.TOTL.GD.ZS",
]


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_csv(path, fieldnames, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def download(url):
    request = urllib.request.Request(url, headers={"User-Agent": "ANC-harness/0.7"})
    with urllib.request.urlopen(request, timeout=90) as response:
        return response.read()


def sha256_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def relative_path(path):
    try:
        return path.relative_to(REPO_ROOT).as_posix()
    except ValueError:
        return path.as_posix()


def fetch_secop(output_root, retrieved_at):
    params = {
        "$select": "fecha_de_firma,valor_del_contrato,modalidad_de_contratacion,tipo_de_contrato,departamento,estado_contrato",
        "$where": "fecha_de_firma between '2024-01-01T00:00:00' and '2024-02-01T00:00:00'",
        "$limit": "500",
        "$order": "fecha_de_firma,id_contrato",
    }
    url = "https://www.datos.gov.co/resource/jbjy-vk9h.json?" + urllib.parse.urlencode(params)
    rows = json.loads(download(url))
    if not isinstance(rows, list) or not rows:
        raise ValueError("SECOP returned no rows")
    grouped = {}
    missing_values = 0
    for row in rows:
        month = row.get("fecha_de_firma", "")[:7]
        key = (
            month,
            row.get("modalidad_de_contratacion", "No definido"),
            row.get("departamento", "No definido"),
        )
        group = grouped.setdefault(key, {"contracts": 0, "total_value": 0.0, "valued_contracts": 0})
        group["contracts"] += 1
        raw_value = row.get("valor_del_contrato")
        if raw_value not in (None, ""):
            group["total_value"] += float(raw_value)
            group["valued_contracts"] += 1
        else:
            missing_values += 1
    aggregate = []
    for (month, modality, department), group in sorted(grouped.items()):
        aggregate.append({
            "month": month,
            "modality": modality,
            "department": department,
            "contracts": group["contracts"],
            "total_contract_value_cop": round(group["total_value"], 2),
            "average_contract_value_cop": round(group["total_value"] / group["valued_contracts"], 2) if group["valued_contracts"] else "",
            "valued_contracts": group["valued_contracts"],
        })
    path = output_root / "secop" / "contracts_monthly.csv"
    fields = ["month", "modality", "department", "contracts", "total_contract_value_cop", "average_contract_value_cop", "valued_contracts"]
    write_csv(path, fields, aggregate)
    metadata_url = "https://www.datos.gov.co/api/views/jbjy-vk9h"
    metadata = json.loads(download(metadata_url))
    return {
        "id": "EMP-SECOP-001",
        "path": relative_path(path),
        "sha256": sha256_file(path),
        "rows": len(aggregate),
        "source_rows": len(rows),
        "source": {
            "publisher": metadata.get("attribution", "Colombia Compra Eficiente"),
            "dataset": metadata.get("name", "SECOP II - Contratos Electrónicos"),
            "dataset_url": "https://www.datos.gov.co/Estad-sticas-Nacionales/SECOP-II-Contratos-Electr-nicos/jbjy-vk9h",
            "api_url": url,
            "metadata_url": metadata_url,
            "license": metadata.get("licenseId", "consult source"),
            "retrieved_at": retrieved_at,
            "source_last_updated": metadata.get("rowsUpdatedAt"),
            "query": params,
            "transformation": "Muestra acotada de 500 contratos de enero de 2024; agregación local por mes, modalidad y departamento. Se excluyeron proveedores, documentos, cuentas y identificadores de contrato.",
            "fields": fields,
            "source_row_count": len(rows),
            "aggregate_row_count": len(aggregate),
            "missing_contract_value_rows": missing_values,
        },
        "limitations": [
            "Muestra acotada y no aleatoria; no permite estimar totales nacionales ni inferencias causales.",
            "La agregación no reconstruye redes de beneficiarios ni conflictos de interés.",
            "Los valores faltantes se excluyen del promedio y se contabilizan por separado.",
        ],
    }


def fetch_vdem(output_root, retrieved_at):
    url = "https://ourworldindata.org/grapher/electoral-democracy-index.csv"
    metadata_url = "https://ourworldindata.org/grapher/electoral-democracy-index.metadata.json"
    text = download(url).decode("utf-8-sig")
    reader = csv.DictReader(io.StringIO(text))
    fieldnames = reader.fieldnames
    rows = [
        row for row in reader
        if row.get("Code") in COUNTRY_CODES and row.get("Year", "").isdigit() and 1990 <= int(row["Year"]) <= 2023
    ]
    if not rows:
        raise ValueError("V-Dem/OWID filter returned no rows")
    path = output_root / "vdem" / "electoral_democracy.csv"
    write_csv(path, fieldnames, rows)
    metadata = json.loads(download(metadata_url))
    chart = metadata.get("chart", {})
    columns = metadata.get("columns", {})
    index_metadata = columns.get("Electoral democracy index (central estimate)", {})
    return {
        "id": "EMP-VDEM-001",
        "path": relative_path(path),
        "sha256": sha256_file(path),
        "rows": len(rows),
        "source": {
            "publisher": "Our World in Data, procesando V-Dem",
            "dataset": chart.get("title", "Electoral Democracy Index"),
            "dataset_url": "https://ourworldindata.org/grapher/electoral-democracy-index",
            "api_url": url,
            "metadata_url": metadata_url,
            "citation": chart.get("citation", index_metadata.get("citationShort", "V-Dem (2026) – processed by Our World in Data")),
            "license": "Consult V-Dem and OWID terms; V-Dem states CC BY-SA 4.0",
            "retrieved_at": retrieved_at,
            "source_last_updated": index_metadata.get("lastUpdated"),
            "timespan": index_metadata.get("timespan"),
            "query": {"countries": sorted(COUNTRY_CODES), "years": "1990-2023"},
            "transformation": "Filtrado local por país y año; se conservan las columnas originales.",
            "fields": fieldnames,
            "processing_note": index_metadata.get("descriptionProcessing", ""),
        },
        "limitations": [
            "El índice electoral no mide captura institucional ni corrupción.",
            "OWID documenta imputaciones y agregaciones; no equivale a una descarga cruda de V-Dem.",
            "No comparar valores absolutos entre versiones sin revisar la nota metodológica de la fuente.",
        ],
    }


def fetch_world_bank(output_root, retrieved_at):
    rows = []
    source_metadata = []
    for indicator in INDICATORS:
        url = f"https://api.worldbank.org/v2/country/{COUNTRIES}/indicator/{indicator}?" + urllib.parse.urlencode({
            "format": "json",
            "per_page": "1000",
            "date": "2000:2023",
        })
        payload = json.loads(download(url))
        if not isinstance(payload, list) or len(payload) < 2 or not payload[1]:
            raise ValueError(f"World Bank returned no rows for {indicator}")
        page = payload[0]
        source_metadata.append({"indicator": indicator, "api_url": url, "page": page})
        for item in payload[1]:
            rows.append({
                "indicator_id": indicator,
                "indicator_name": item["indicator"]["value"],
                "country_code": item["countryiso3code"],
                "country_name": item["country"]["value"],
                "year": item["date"],
                "value": item["value"] if item["value"] is not None else "",
                "value_missing": str(item["value"] is None).lower(),
                "source_last_updated": page.get("lastupdated", ""),
                "source_url": url,
            })
    rows.sort(key=lambda row: (row["indicator_id"], row["country_code"], int(row["year"])))
    path = output_root / "world_bank" / "macro_indicators.csv"
    fields = ["indicator_id", "indicator_name", "country_code", "country_name", "year", "value", "value_missing", "source_last_updated", "source_url"]
    write_csv(path, fields, rows)
    return {
        "id": "EMP-WB-001",
        "path": relative_path(path),
        "sha256": sha256_file(path),
        "rows": len(rows),
        "source": {
            "publisher": "World Bank Open Data",
            "dataset": "World Development Indicators API",
            "dataset_url": "https://data.worldbank.org/",
            "api_url": source_metadata,
            "license": "Consult World Bank terms of use",
            "retrieved_at": retrieved_at,
            "source_last_updated": sorted({item["page"].get("lastupdated", "") for item in source_metadata}),
            "query": {"countries": COUNTRIES, "indicators": INDICATORS, "years": "2000-2023"},
            "transformation": "Normalización local de respuestas JSON a CSV; valores nulos se conservan como missing.",
            "fields": fields,
        },
        "limitations": [
            "Las series no representan por sí solas capacidad fiscal o continuidad institucional.",
            "Los valores faltantes no se imputan; la cobertura debe revisarse por indicador y país.",
            "Las definiciones de los indicadores pertenecen al Banco Mundial y no a esta arquitectura.",
        ],
    }


def main():
    parser = argparse.ArgumentParser(description="Descarga snapshots empíricos opcionales y versiona sus metadatos.")
    parser.add_argument("--output-root", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    retrieved_at = datetime.now(timezone.utc).isoformat()
    output_root = args.output_root.resolve()
    datasets = [
        fetch_secop(output_root, retrieved_at),
        fetch_vdem(output_root, retrieved_at),
        fetch_world_bank(output_root, retrieved_at),
    ]
    manifest = {
        "schema_version": "1.0",
        "retrieved_at": retrieved_at,
        "network_required": True,
        "notice": "Snapshots reales y descriptivos; no son experimentos causales ni estimaciones nacionales.",
        "datasets": datasets,
    }
    write_json(output_root / "manifest.json", manifest)
    print(f"Snapshots empíricos guardados en {output_root}; datasets={len(datasets)}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
