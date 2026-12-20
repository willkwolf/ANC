#!/usr/bin/env python3
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HARNESS_PATH = ROOT / "harness.json"
REGISTER_PATH = ROOT.parent / "requirements" / "SPEC-002-corrections.json"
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


def load_json(path):
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def validate_harness(harness):
    errors = []
    cases = harness.get("cases")
    if not isinstance(cases, list) or not cases:
        return ["El harness debe contener una lista no vacía de casos."]

    identifiers = set()
    for index, case in enumerate(cases):
        if not isinstance(case, dict):
            errors.append(f"El caso {index} debe ser un objeto.")
            continue

        case_id = case.get("id", f"índice {index}")
        missing = REQUIRED_CASE_FIELDS - case.keys()
        if missing:
            errors.append(f"{case_id}: faltan campos {sorted(missing)}.")

        if case.get("id") in identifiers:
            errors.append(f"{case_id}: identificador duplicado.")
        identifiers.add(case.get("id"))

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
            if evidence.get("status") not in {"not_executed", "partial", "complete"}:
                errors.append(f"{case_id}: estado de evidencia inválido.")
            if not isinstance(evidence.get("records"), list):
                errors.append(f"{case_id}: observed_evidence.records debe ser una lista.")
            if evidence.get("status") != "not_executed" and not evidence.get("records"):
                errors.append(f"{case_id}: la evidencia parcial o completa requiere registros.")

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
            electoral = correction.get("electoral_format", {})
            discipline = correction.get("party_discipline", {})
            if electoral.get("status") != "opcional":
                errors.append("PAR-PARTY-001: el formato electoral debe ser opcional.")
            if discipline.get("status") != "obligatoria":
                errors.append("PAR-PARTY-001: la disciplina partidista debe ser obligatoria.")
            tests = correction.get("verification", {}).get("tests", [])
            if "ST-02" not in tests or "EXP-01" not in tests:
                errors.append("PAR-PARTY-001: debe vincular ST-02 y EXP-01.")

    return errors


def main():
    errors = []
    try:
        harness = load_json(HARNESS_PATH)
        register = load_json(REGISTER_PATH)
    except (OSError, json.JSONDecodeError) as error:
        print(f"Error de lectura: {error}", file=sys.stderr)
        return 1

    errors.extend(validate_harness(harness))
    errors.extend(validate_register(register))
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1

    print(f"SPEC-003: {len(harness['cases'])} casos estructuralmente válidos.")
    print(f"Registro SPEC-002: {len(register['corrections'])} corrección registrada.")
    print("La ejecución de casos y experimentos sigue pendiente.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
