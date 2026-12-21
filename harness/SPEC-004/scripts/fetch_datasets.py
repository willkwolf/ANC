#!/usr/bin/env python3
import csv
import hashlib
import json
import time
import urllib.parse
import urllib.request
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
SPEC004_ROOT = SCRIPT_DIR.parent
REPO_ROOT = SPEC004_ROOT.parents[1]
DATA_ROOT = SPEC004_ROOT / "data" / "inputs" / "empirical"
COUNTRIES = ["COL", "ARG", "BRA", "CHL", "MEX", "PER", "ECU", "VEN", "USA"]
INDICATORS = [
    "NY.GDP.MKTP.KD.ZG",
    "FP.CPI.TOTL.ZG",
    "GC.DOD.TOTL.GD.ZS",
    "GC.REV.XGRT.GD.ZS",
    "GC.XPN.TOTL.GD.ZS",
]
YEARS = "2000:2024"


def now_iso():
    return datetime.now(timezone.utc).isoformat()


def fetch_json(url, attempts=3):
    last_error = None
    for attempt in range(attempts):
        try:
            request = urllib.request.Request(url, headers={"Accept": "application/json"})
            with urllib.request.urlopen(request, timeout=45) as response:
                return json.loads(response.read().decode("utf-8"))
        except Exception as error:
            last_error = error
            if attempt + 1 < attempts:
                time.sleep(1)
    raise RuntimeError(f"No se pudo obtener {url}: {last_error}")


def write_csv(path, fieldnames, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fetch_world_bank(retrieved_at):
    rows = []
    source_urls = []
    last_updated = set()
    for indicator in INDICATORS:
        query = {
            "format": "json",
            "per_page": "1000",
            "date": YEARS,
        }
        url = f"https://api.worldbank.org/v2/country/{';'.join(COUNTRIES)}/indicator/{indicator}?{urllib.parse.urlencode(query)}"
        payload = fetch_json(url)
        if not isinstance(payload, list) or len(payload) < 2:
            raise RuntimeError(f"Respuesta inesperada del Banco Mundial para {indicator}")
        metadata, items = payload[0], payload[1]
        last_updated.add(metadata.get("lastupdated", ""))
        source_urls.append(url)
        for item in items:
            value = item.get("value")
            rows.append({
                "indicator_id": indicator,
                "indicator_name": item["indicator"]["value"],
                "country_code": item["countryiso3code"],
                "country_name": item["country"]["value"],
                "year": item["date"],
                "value": "" if value is None else value,
                "value_missing": "true" if value is None else "false",
                "source_last_updated": metadata.get("lastupdated", ""),
                "source_url": url,
            })
    rows.sort(key=lambda row: (row["indicator_id"], row["country_code"], int(row["year"])))
    path = DATA_ROOT / "world_bank" / "macro_fiscal.csv"
    fieldnames = ["indicator_id", "indicator_name", "country_code", "country_name", "year", "value", "value_missing", "source_last_updated", "source_url"]
    write_csv(path, fieldnames, rows)
    return {
        "id": "EMP-WB-FISCAL-001",
        "evidence_class": "EMP",
        "path": path.relative_to(REPO_ROOT).as_posix(),
        "sha256": sha256(path),
        "rows": len(rows),
        "variables": fieldnames,
        "source": {
            "publisher": "World Bank",
            "dataset": "World Development Indicators",
            "dataset_url": "https://data.worldbank.org/",
            "api_url": "https://api.worldbank.org/v2/",
            "documentation_url": "https://datahelpdesk.worldbank.org/knowledgebase/articles/889392-about-the-indicators-api-documentation",
            "query": {"countries": COUNTRIES, "indicators": INDICATORS, "years": YEARS},
            "request_urls": source_urls,
            "retrieved_at": retrieved_at,
            "source_last_updated": sorted(last_updated),
            "license": "Consult World Bank terms of use; no additional license is asserted.",
            "transformation": "Normalización JSON a CSV; valores nulos conservados como missing; sin imputación.",
        },
        "limitations": [
            "Las series son contexto macro y fiscal descriptivo; no calibran payoffs ni demuestran causalidad.",
            "La cobertura de deuda, ingresos y gastos es parcial y depende del indicador y país.",
            "Las definiciones y actualizaciones pertenecen al Banco Mundial y a sus fuentes nacionales.",
        ],
        "permitted_use": "DESCRIPTIVE_ONLY",
    }


def fetch_secop(retrieved_at):
    base = "https://www.datos.gov.co/resource/jbjy-vk9h.json"
    query = {
        "$select": "fecha_de_firma,modalidad_de_contratacion,departamento,valor_del_contrato",
        "$where": "fecha_de_firma between '2024-01-01T00:00:00' and '2024-02-01T00:00:00'",
        "$order": "fecha_de_firma",
        "$limit": "500",
    }
    url = base + "?" + urllib.parse.urlencode(query)
    items = fetch_json(url)
    if not isinstance(items, list):
        raise RuntimeError("Respuesta inesperada de SECOP")
    metadata = fetch_json("https://www.datos.gov.co/api/views/jbjy-vk9h")
    groups = {}
    missing_values = 0
    for item in items:
        month = item.get("fecha_de_firma", "")[:7] or "No definido"
        modality = item.get("modalidad_de_contratacion") or "No definido"
        department = item.get("departamento") or "No definido"
        key = (month, modality, department)
        group = groups.setdefault(key, {"contracts": 0, "total": 0.0, "valued": 0, "direct": 0})
        group["contracts"] += 1
        raw_value = item.get("valor_del_contrato")
        if raw_value in (None, ""):
            missing_values += 1
            continue
        try:
            value = float(raw_value)
        except (TypeError, ValueError):
            missing_values += 1
            continue
        group["total"] += value
        group["valued"] += 1
        if "directa" in modality.lower():
            group["direct"] += 1
    rows = []
    for (month, modality, department), group in sorted(groups.items()):
        rows.append({
            "month": month,
            "modality": modality,
            "department": department,
            "contracts": group["contracts"],
            "total_contract_value_cop": round(group["total"], 2),
            "average_contract_value_cop": round(group["total"] / group["valued"], 2) if group["valued"] else "",
            "valued_contracts": group["valued"],
            "direct_awards": group["direct"],
        })
    path = DATA_ROOT / "secop" / "contracts_monthly.csv"
    fieldnames = ["month", "modality", "department", "contracts", "total_contract_value_cop", "average_contract_value_cop", "valued_contracts", "direct_awards"]
    write_csv(path, fieldnames, rows)
    return {
        "id": "EMP-SECOP-001",
        "evidence_class": "EMP",
        "path": path.relative_to(REPO_ROOT).as_posix(),
        "sha256": sha256(path),
        "rows": len(rows),
        "variables": fieldnames,
        "source": {
            "publisher": "Agencia Nacional de Contratación Pública - Colombia Compra Eficiente",
            "dataset": "SECOP II - Contratos Electrónicos",
            "dataset_url": "https://www.datos.gov.co/Estad-sticas-Nacionales/SECOP-II-Contratos-Electr-nicos/jbjy-vk9h",
            "api_url": base,
            "metadata_url": "https://www.datos.gov.co/api/views/jbjy-vk9h",
            "query": query,
            "request_url": url,
            "retrieved_at": retrieved_at,
            "source_last_updated": metadata.get("rowsUpdatedAt") or metadata.get("viewLastModified") or metadata.get("publicationDate"),
            "license": "Consultar términos del portal; no se afirma una licencia adicional.",
            "transformation": "Muestra ordenada de 500 contratos de enero de 2024; agregación local por mes, modalidad y departamento. Se excluyeron proveedores, documentos, cuentas, nombres e identificadores.",
            "source_row_count": len(items),
            "aggregate_row_count": len(rows),
            "missing_contract_value_rows": missing_values,
        },
        "limitations": [
            "Muestra acotada y no aleatoria; no permite estimar totales nacionales ni inferencias causales.",
            "La agregación no reconstruye redes de beneficiarios ni conflictos de interés.",
            "Los valores faltantes se excluyen del promedio y se contabilizan por separado.",
        ],
        "permitted_use": "DESCRIPTIVE_ONLY",
    }


def main():
    retrieved_at = now_iso()
    datasets = [fetch_world_bank(retrieved_at), fetch_secop(retrieved_at)]
    manifest = {
        "schema_version": "1.0",
        "retrieved_at": retrieved_at,
        "datasets": datasets,
        "research_notes": [
            "Se consultaron fuentes oficiales de Minhacienda, Banco de la República, DANE, V-Dem, OWID y Banco Mundial.",
            "La descarga directa de XLSX del MFMP 2026 fue bloqueada por Radware; no se eludió el control ni se versionó ese archivo.",
            "OWID/V-Dem no se incorporó como snapshot porque la descarga CSV devolvió 403 y el formulario oficial requiere datos de contacto; se deja como limitación documentada.",
        ],
    }
    path = DATA_ROOT / "manifest.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Snapshots EMP guardados en {DATA_ROOT}; datasets={len(datasets)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
