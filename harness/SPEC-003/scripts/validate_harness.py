#!/usr/bin/env python3
import argparse
import json
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
HARNESS_ROOT = SCRIPT_DIR.parent
REPO_ROOT = HARNESS_ROOT.parent.parent
MANIFEST_PATH = HARNESS_ROOT / "manifest.json"
REGISTER_PATH = REPO_ROOT / "requirements" / "SPEC-002" / "corrections.json"
REQUIRED_CASE_FIELDS = {
    "id",
    "title",
    "category",
    "objective",
    "input",
    "assumptions",
    "events",
    "expected_results",
    "observed_evidence",
    "approval_criteria",
    "requirements",
}
EVIDENCE_STATUSES = {"not_executed", "partial", "complete"}


def load_json(path):
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def validate_case(case, fallback_id="sin id"):
    if not isinstance(case, dict):
        return [f"{fallback_id}: el caso debe ser un objeto."]

    case_id = case.get("id", fallback_id)
    errors = []
    missing = REQUIRED_CASE_FIELDS - case.keys()
    if missing:
        errors.append(f"{case_id}: faltan campos {sorted(missing)}.")

    for field in ("assumptions", "events", "expected_results", "approval_criteria", "requirements"):
        if not isinstance(case.get(field), list) or not case.get(field):
            errors.append(f"{case_id}: {field} debe ser una lista no vacía.")

    input_data = case.get("input")
    if not isinstance(input_data, dict):
        errors.append(f"{case_id}: input debe ser un objeto.")
    else:
        if not input_data.get("context"):
            errors.append(f"{case_id}: input.context es obligatorio.")
        if not isinstance(input_data.get("initial_conditions"), list) or not input_data["initial_conditions"]:
            errors.append(f"{case_id}: input.initial_conditions debe ser una lista no vacía.")

    events = case.get("events")
    if isinstance(events, list):
        for event in events:
            if not isinstance(event, dict) or not event.get("step") or not event.get("action"):
                errors.append(f"{case_id}: cada evento requiere step y action.")

    evidence = case.get("observed_evidence")
    if not isinstance(evidence, dict):
        errors.append(f"{case_id}: observed_evidence debe ser un objeto.")
    else:
        if evidence.get("status") not in EVIDENCE_STATUSES:
            errors.append(f"{case_id}: estado de evidencia inválido.")
        if not isinstance(evidence.get("records"), list):
            errors.append(f"{case_id}: observed_evidence.records debe ser una lista.")
        if evidence.get("status") != "not_executed" and not evidence.get("records"):
            errors.append(f"{case_id}: la evidencia parcial o completa requiere registros.")

    return errors


def validate_manifest(manifest):
    errors = []
    entries = manifest.get("cases")
    if not isinstance(entries, list) or not entries:
        return ["El manifiesto debe contener una lista no vacía de casos."]

    for field in ("spec_id", "version", "case_directories", "scripts"):
        if field not in manifest:
            errors.append(f"El manifiesto no contiene {field}.")

    identifiers = set()
    indexed_paths = set()
    for index, entry in enumerate(entries):
        if not isinstance(entry, dict):
            errors.append(f"La entrada {index} del manifiesto debe ser un objeto.")
            continue

        case_id = entry.get("id", f"índice {index}")
        missing = {"id", "path", "category", "status"} - entry.keys()
        if missing:
            errors.append(f"{case_id}: entrada de manifiesto incompleta {sorted(missing)}.")
            continue
        if case_id in identifiers:
            errors.append(f"{case_id}: identificador duplicado en el manifiesto.")
        identifiers.add(case_id)
        if entry["path"] in indexed_paths:
            errors.append(f"{case_id}: ruta duplicada en el manifiesto.")
        indexed_paths.add(entry["path"])
        if entry["status"] not in EVIDENCE_STATUSES:
            errors.append(f"{case_id}: estado de manifiesto inválido.")

        case_path = HARNESS_ROOT / entry["path"]
        if not case_path.is_file():
            errors.append(f"{case_id}: no existe {entry['path']}.")
            continue
        try:
            case = load_json(case_path)
        except (OSError, json.JSONDecodeError) as error:
            errors.append(f"{case_id}: error de lectura en {entry['path']}: {error}")
            continue

        if not isinstance(case, dict):
            errors.extend(validate_case(case, case_id))
            continue
        if case.get("id") != case_id:
            errors.append(f"{case_id}: el id del archivo no coincide con el manifiesto.")
        if case.get("category") != entry["category"]:
            errors.append(f"{case_id}: la categoría no coincide con el manifiesto.")
        evidence = case.get("observed_evidence")
        if not isinstance(evidence, dict) or evidence.get("status") != entry["status"]:
            errors.append(f"{case_id}: el estado no coincide con el manifiesto.")
        errors.extend(validate_case(case, case_id))

    directories = manifest.get("case_directories", {})
    if isinstance(directories, dict):
        for directory in directories.values():
            case_dir = HARNESS_ROOT / directory
            if not case_dir.is_dir():
                errors.append(f"No existe el directorio de casos {directory}.")
                continue
            for case_path in case_dir.glob("*.json"):
                relative = case_path.relative_to(HARNESS_ROOT).as_posix()
                if relative not in indexed_paths:
                    errors.append(f"Caso no indexado en el manifiesto: {relative}.")
    else:
        errors.append("case_directories debe ser un objeto.")

    return errors


def validate_register(register):
    errors = []
    corrections = register.get("corrections")
    if not isinstance(corrections, list) or not corrections:
        return ["El registro SPEC-002 debe contener correcciones."]

    identifiers = set()
    for correction in corrections:
        if not isinstance(correction, dict):
            errors.append("Cada corrección debe ser un objeto.")
            continue

        correction_id = correction.get("id", "sin id")
        required = {"id", "requirement_id", "title", "status", "statement", "verification"}
        missing = required - correction.keys()
        if missing:
            errors.append(f"{correction_id}: faltan campos {sorted(missing)}.")
        if correction.get("id") in identifiers:
            errors.append(f"{correction_id}: identificador duplicado.")
        identifiers.add(correction.get("id"))

        if correction.get("requirement_id") == "PAR-PARTY-001":
            electoral = correction.get("electoral_format")
            discipline = correction.get("party_discipline")
            if not isinstance(electoral, dict) or electoral.get("status") != "opcional":
                errors.append("PAR-PARTY-001: el formato electoral debe ser opcional.")
            if not isinstance(discipline, dict) or discipline.get("status") != "obligatoria":
                errors.append("PAR-PARTY-001: la disciplina partidista debe ser obligatoria.")
            verification = correction.get("verification")
            tests = verification.get("tests", []) if isinstance(verification, dict) else []
            if not isinstance(tests, list) or "ST-02" not in tests or "EXP-01" not in tests:
                errors.append("PAR-PARTY-001: debe vincular ST-02 y EXP-01.")

    return errors


def build_report(manifest, errors):
    entries = manifest.get("cases", [])
    return {
        "spec_id": manifest.get("spec_id"),
        "version": manifest.get("version"),
        "status": "invalid" if errors else "valid",
        "cases_indexed": len(entries),
        "cases_executed": sum(
            isinstance(entry, dict) and entry.get("status") != "not_executed"
            for entry in entries
        ),
        "cases_prepared": 0,
        "cases_passed": 0,
        "cases_failed": 0,
        "cases_blocked": 0,
        "cases_skipped": 0,
        "cases_invalidated": 0,
        "experiments_executed": 0,
        "empirical_experiments_completed": 0,
        "counter_scope": "Casos estructurales HT/ST/MX; no incluye la capa sintética ni los snapshots EMP.",
        "experiments_pending": [
            experiment.get("id")
            for experiment in manifest.get("experiments", [])
            if isinstance(experiment, dict) and experiment.get("status") == "pending"
        ],
        "errors": errors,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--report", help="Ruta para guardar el reporte JSON de validación.")
    args = parser.parse_args()

    errors = []
    try:
        manifest = load_json(MANIFEST_PATH)
        register = load_json(REGISTER_PATH)
    except (OSError, json.JSONDecodeError) as error:
        print(f"Error de lectura: {error}", file=sys.stderr)
        return 1

    errors.extend(validate_manifest(manifest))
    errors.extend(validate_register(register))
    report = build_report(manifest, errors)

    if args.report:
        report_path = Path(args.report)
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1

    print(f"SPEC-003: {report['cases_indexed']} casos estructuralmente válidos.")
    print(f"Casos ejecutados: {report['cases_executed']}.")
    print(f"Experimentos pendientes: {len(report['experiments_pending'])}.")
    print(f"Registro SPEC-002: {len(register['corrections'])} corrección registrada.")
    if args.report:
        print(f"Reporte: {args.report}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
