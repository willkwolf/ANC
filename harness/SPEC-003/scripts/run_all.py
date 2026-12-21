#!/usr/bin/env python3
import json
import sys

from run_case import build_case_report
from validate_harness import (
    HARNESS_ROOT,
    MANIFEST_PATH,
    REGISTER_PATH,
    build_report,
    load_json,
    validate_manifest,
    validate_register,
)


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    try:
        manifest = load_json(MANIFEST_PATH)
        register = load_json(REGISTER_PATH)
    except (OSError, json.JSONDecodeError) as error:
        print(f"Error de lectura: {error}", file=sys.stderr)
        return 1

    errors = []
    errors.extend(validate_manifest(manifest))
    errors.extend(validate_register(register))

    reports_dir = HARNESS_ROOT / "reports"
    cases_dir = reports_dir / "cases"
    cases_dir.mkdir(parents=True, exist_ok=True)
    prepared = 0
    invalidated = 0

    for entry in manifest.get("cases", []):
        if not isinstance(entry, dict) or not entry.get("id") or not entry.get("path"):
            continue
        case_id = entry["id"]
        try:
            case = load_json(HARNESS_ROOT / entry["path"])
        except (OSError, json.JSONDecodeError) as error:
            errors.append(f"{case_id}: error de lectura: {error}")
            invalidated += 1
            continue
        case_report = build_case_report(case, case_id)
        write_json(cases_dir / f"{case_id}.json", case_report)
        case_errors = case_report["errors"]
        errors.extend(case_errors)
        if case_errors:
            invalidated += 1
        else:
            prepared += 1

    validation_report = build_report(manifest, errors)
    validation_report["cases_prepared"] = prepared
    validation_report["cases_invalidated"] = invalidated
    write_json(reports_dir / "validation-latest.json", validation_report)

    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1

    print(f"Casos preparados: {len(manifest['cases'])}.")
    print(f"Reporte de validación: {reports_dir / 'validation-latest.json'}")
    print(f"Reportes de casos: {cases_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
