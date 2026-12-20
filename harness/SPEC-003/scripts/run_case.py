#!/usr/bin/env python3
import argparse
import json
import sys
from pathlib import Path

from validate_harness import HARNESS_ROOT, load_json, validate_case


def build_case_report(case, case_id):
    errors = validate_case(case, case_id)
    evidence = case.get("observed_evidence", {}) if isinstance(case, dict) else {}
    if not isinstance(evidence, dict):
        evidence = {}
    records = evidence.get("records", [])
    expected_results = case.get("expected_results", []) if isinstance(case, dict) else []
    return {
        "case_id": case_id,
        "validation_status": "invalid" if errors else "valid",
        "execution_status": evidence.get("status", "not_executed"),
        "execution_mode": "structural",
        "reason": "El harness no incluye un motor de simulación constitucional; este comando valida y prepara el caso.",
        "expected_results": len(expected_results) if isinstance(expected_results, list) else 0,
        "evidence_records": len(records) if isinstance(records, list) else 0,
        "errors": errors,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("case_id", help="Identificador del caso, por ejemplo ST-02.")
    parser.add_argument("--output", help="Ruta para guardar el reporte de preparación.")
    args = parser.parse_args()

    try:
        manifest = load_json(HARNESS_ROOT / "manifest.json")
        entry = next(item for item in manifest["cases"] if item["id"] == args.case_id)
        case = load_json(HARNESS_ROOT / entry["path"])
    except (OSError, json.JSONDecodeError, StopIteration, KeyError) as error:
        print(f"No se pudo cargar el caso {args.case_id}: {error}", file=sys.stderr)
        return 1

    report = build_case_report(case, args.case_id)
    if args.output:
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 1 if report["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
