#!/usr/bin/env python3
import csv
import hashlib
import json
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
HARNESS_ROOT = SCRIPT_DIR.parent
REPO_ROOT = HARNESS_ROOT.parents[1]
INPUT_ROOT = HARNESS_ROOT / "data" / "inputs"
CATALOG_PATH = INPUT_ROOT / "catalog.json"
MANIFEST_PATH = INPUT_ROOT / "empirical" / "manifest.json"
REPORTS_DIR = HARNESS_ROOT / "reports" / "datasets"
EVIDENCE_CLASSES = {"SYN", "DOC", "HIS", "EMP", "MOD", "LEG", "INF"}
FORBIDDEN_SECOP_FIELDS = {
    "proveedor_adjudicado",
    "documento_proveedor",
    "tipodocproveedor",
    "n_mero_de_cuenta",
    "nombre_representante_legal",
    "identificaci_n_representante_legal",
    "id_contrato",
}


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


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


def csv_metadata(path):
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
        fields = reader.fieldnames or []
    missing = {
        field: sum(row.get(field, "") in (None, "") for row in rows)
        for field in fields
    }
    return {
        "rows": len(rows),
        "fields": fields,
        "missing_cells": missing,
        "missing_rows": sum(any(row.get(field, "") in (None, "") for field in fields) for row in rows),
    }


def file_metadata(path):
    if path.suffix.lower() == ".csv":
        return csv_metadata(path)
    if path.suffix.lower() == ".json":
        data = load_json(path)
        rows = len(data) if isinstance(data, list) else None
        return {"rows": rows, "fields": sorted(data) if isinstance(data, dict) else []}
    return {"rows": None, "fields": []}


def directory_metadata(path):
    files = []
    for file_path in sorted(item for item in path.rglob("*") if item.is_file()):
        metadata = file_metadata(file_path)
        files.append({
            "path": relative_path(file_path),
            "sha256": sha256_file(file_path),
            **metadata,
        })
    row_values = [item["rows"] for item in files if item["rows"] is not None]
    return {"files": files, "rows": sum(row_values) if row_values else None}


def main():
    errors = []
    try:
        catalog = load_json(CATALOG_PATH)
        empirical_manifest = load_json(MANIFEST_PATH)
    except (OSError, json.JSONDecodeError) as error:
        print(f"Error de lectura del catálogo: {error}", file=sys.stderr)
        return 1
    manifest_by_id = {item.get("id"): item for item in empirical_manifest.get("datasets", [])}
    entries = []
    identifiers = set()
    for entry in catalog.get("datasets", []):
        dataset_id = entry.get("id", "sin_id")
        if dataset_id in identifiers:
            errors.append(f"Dataset duplicado: {dataset_id}")
        identifiers.add(dataset_id)
        if entry.get("evidence_class") not in EVIDENCE_CLASSES:
            errors.append(f"{dataset_id}: clase de evidencia inválida.")
        path = REPO_ROOT / entry.get("path", "")
        if not path.exists():
            errors.append(f"{dataset_id}: no existe {entry.get('path')}.")
            continue
        if path.is_dir():
            actual = directory_metadata(path)
        else:
            actual = file_metadata(path)
            actual["sha256"] = sha256_file(path)
        if not entry.get("variables") or not entry.get("limitations") or not entry.get("consumers"):
            errors.append(f"{dataset_id}: faltan variables, consumidores o limitaciones.")
        manifest_item = manifest_by_id.get(entry.get("manifest_id"))
        if entry.get("evidence_class") == "EMP":
            if manifest_item is None:
                errors.append(f"{dataset_id}: falta metadato empirical manifest.")
            else:
                if manifest_item.get("sha256") != actual.get("sha256"):
                    errors.append(f"{dataset_id}: el hash no coincide con el snapshot versionado.")
                if manifest_item.get("rows") != actual.get("rows"):
                    errors.append(f"{dataset_id}: el número de filas no coincide con el manifest.")
                source = manifest_item.get("source") or {}
                if not source.get("api_url"):
                    errors.append(f"{dataset_id}: falta la URL o consulta de reproducción.")
        if dataset_id == "EMP-SECOP-001" and path.suffix.lower() == ".csv":
            fields = set(actual.get("fields", []))
            exposed = fields & FORBIDDEN_SECOP_FIELDS
            if exposed:
                errors.append(f"{dataset_id}: campos sensibles incluidos: {sorted(exposed)}.")
        entries.append({
            **entry,
            "actual": actual,
            "source": manifest_item.get("source") if manifest_item else None,
            "snapshot_sha256": actual.get("sha256"),
            "reproduction": "python3 -B harness/SPEC-003/scripts/fetch_empirical.py" if entry.get("evidence_class") == "EMP" else entry.get("producer"),
        })
    report = {
        "schema_version": "1.0",
        "status": "INVALID" if errors else "VALID",
        "evidence_separation": {
            "SYN": "fixtures sintéticos; no evidencia empírica",
            "EMP": "snapshots reales descriptivos; no inferencia causal",
            "DOC_HIS": "fuentes documentales; no ejecutan replays ni verifican claims jurídicos",
        },
        "datasets_executed": len(entries),
        "datasets_by_evidence_class": {
            evidence_class: sum(entry["evidence_class"] == evidence_class for entry in entries)
            for evidence_class in sorted(EVIDENCE_CLASSES)
        },
        "datasets": entries,
        "errors": errors,
        "network_required_for_validation": False,
        "network_required_to_refresh_snapshots": True,
    }
    write_json(REPORTS_DIR / "catalog.json", report)
    lines = [
        "# Catálogo reproducible de datasets SPEC-003",
        "",
        f"- Estado: **{report['status']}**.",
        f"- Datasets indexados: {len(entries)}.",
        "- Los snapshots `EMP` son descriptivos; los fixtures `SYN` no son evidencia empírica.",
        "- La refrescación opcional requiere red; la validación usa los archivos versionados.",
        "",
        "| Dataset | Clase | Filas | SHA-256 | Consumidores | Limitaciones |",
        "|---|---|---:|---|---|---|",
    ]
    for entry in entries:
        actual = entry["actual"]
        rows = actual.get("rows")
        if rows is None and actual.get("files"):
            rows = len(actual["files"])
        lines.append(
            f"| {entry['id']} | {entry['evidence_class']} | {rows if rows is not None else 'N/A'} | "
            f"`{str(entry.get('snapshot_sha256', 'N/A'))[:16]}…` | {', '.join(entry['consumers'])} | {'; '.join(entry['limitations'])} |"
        )
    lines.extend(["", "## Errores", ""])
    lines.extend(f"- {error}" for error in errors) if errors else lines.append("- Ninguno.")
    lines.extend([
        "",
        "## Reproducción",
        "",
        "```bash",
        "python3 -B harness/SPEC-003/scripts/build_dataset_catalog.py",
        "# Opcional, requiere red y puede cambiar los snapshots:",
        "python3 -B harness/SPEC-003/scripts/fetch_empirical.py",
        "```",
        "",
    ])
    (REPORTS_DIR / "report.md").write_text("\n".join(lines), encoding="utf-8")
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    print(f"Catálogo validado: {len(entries)} datasets; reportes en {REPORTS_DIR}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
