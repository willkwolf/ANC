#!/usr/bin/env python3
import hashlib
import json
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
SPEC005_ROOT = SCRIPT_DIR.parent
REPO_ROOT = SPEC005_ROOT.parent.parent
REPORTS_DIR = SPEC005_ROOT / "reports"
GAME_ROOT = REPO_ROOT / "harness" / "SPEC-003" / "game"
EXPECTED_CONTRACT_FIELDS = {
    "game_id",
    "version",
    "scenarios",
    "owner",
    "status",
    "question",
    "ontology",
    "temporality",
    "information",
    "strategies",
    "preferences",
    "rules",
    "solution",
    "parameters",
    "validation",
    "reproducibility",
}
EXPECTED_SCENARIOS = {
    "ST-01", "ST-02", "ST-03", "ST-04", "ST-05", "ST-06", "ST-07", "ST-08",
    "MX-01", "MX-02", "MX-03", "MX-04",
    "EXP-01", "EXP-02", "EXP-03", "EXP-04", "EXP-05",
}


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def file_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def relative(path):
    return path.relative_to(REPO_ROOT).as_posix()


def markdown_table(headers, rows):
    lines = ["| " + " | ".join(headers) + " |", "|" + "|".join(["---"] * len(headers)) + "|"]
    for row in rows:
        lines.append("| " + " | ".join(str(value).replace("|", "\\|") for value in row) + " |")
    return lines


def build_gates():
    return [
        {
            "gate": "G0",
            "status": "BLOCKED",
            "evidence": ["harness/SPEC-005/docs/ADR-OGE-LICENSE.md"],
            "reason": "La discrepancia MIT/AGPL de OGE requiere aclaración upstream y decisión legal; no hay dependencia integrada.",
        },
        {
            "gate": "G1",
            "status": "PENDING",
            "evidence": [],
            "reason": "No existe paquete Haskell ANC ni build reproducible; GHC, Cabal y Stack no están provisionados.",
        },
        {
            "gate": "G2",
            "status": "PENDING",
            "evidence": [],
            "reason": "No se ejecutaron casos de referencia Haskell ni property-based tests semánticos.",
        },
        {
            "gate": "G3",
            "status": "PARTIAL",
            "evidence": ["harness/SPEC-005/contracts/scenario-matrix.json"],
            "reason": "La matriz inicial existe, pero las familias y solvers todavía requieren justificación por escenario.",
        },
        {
            "gate": "G4",
            "status": "PENDING",
            "evidence": [],
            "reason": "No hay perfiles, desviaciones y alcances de solver migrados a Haskell.",
        },
        {
            "gate": "G5",
            "status": "PENDING",
            "evidence": [],
            "reason": "No hay análisis de sensibilidad de pagos, priors, costos, horizonte y capacidad de control.",
        },
        {
            "gate": "G6",
            "status": "PENDING",
            "evidence": [],
            "reason": "Falta el acta de revisión de teoría de juegos e instituciones/constitución.",
        },
        {
            "gate": "G7",
            "status": "PARTIAL",
            "evidence": ["harness/SPEC-003/game/registry.json"],
            "reason": "Los fixtures legados están etiquetados sintéticos; no hay calibración empírica de parámetros nuevos.",
        },
        {
            "gate": "G8",
            "status": "PENDING",
            "evidence": [],
            "reason": "No hay ejecución Haskell reproducible con toolchain, dependencias, semilla y hashes de salida.",
        },
    ]


def main():
    errors = []
    manifest = {}
    matrix = {"scenarios": []}
    schema = {}
    registry = {"cases": []}
    fixtures = []
    try:
        manifest = read_json(SPEC005_ROOT / "manifest.json")
        matrix = read_json(SPEC005_ROOT / "contracts" / "scenario-matrix.json")
        schema = read_json(SPEC005_ROOT / "contracts" / "model-contract.schema.json")
        registry = read_json(REPO_ROOT / "harness" / "SPEC-003" / "game" / "registry.json")
        specification = (REPO_ROOT / "specs" / "SPEC-005" / "specification.md").read_text(encoding="utf-8")
        adr = (SPEC005_ROOT / "docs" / "ADR-OGE-LICENSE.md").read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError) as error:
        errors.append(f"Error de lectura de artefactos: {error}")

    if not errors:
        if manifest.get("spec_id") != "SPEC-005" or manifest.get("version") != "0.1.0":
            errors.append("El manifiesto no identifica SPEC-005 0.1.0.")
        if manifest.get("status") != "proposed" or manifest.get("implementation_ready") is not False:
            errors.append("El manifiesto no conserva el estado proposed sin implementación lista.")
        if "propuesto; no implementado" not in specification:
            errors.append("La especificación no conserva estado propuesto/no implementado.")
        if set(schema.get("required", [])) != EXPECTED_CONTRACT_FIELDS:
            errors.append("El esquema no contiene exactamente los campos mínimos del contrato.")

        scenarios = matrix.get("scenarios", [])
        scenario_ids = [item.get("scenario_id") for item in scenarios]
        if len(scenario_ids) != len(set(scenario_ids)) or set(scenario_ids) != EXPECTED_SCENARIOS:
            errors.append("La matriz debe contener los 17 escenarios ST/MX/EXP una sola vez.")
        for item in scenarios:
            scenario_id = item.get("scenario_id", "sin_id")
            if not item.get("family") or not item.get("complements") or item.get("solver") != "pendiente":
                errors.append(f"{scenario_id}: familia, complementos o solver incompleto.")
            expected_status = "por_disiguar" if scenario_id.startswith("EXP-") else "por_modelar"
            if item.get("status") != expected_status:
                errors.append(f"{scenario_id}: estado de migración inesperado.")
            expected_legacy = not scenario_id.startswith("EXP-")
            if item.get("legacy_fixture") is not expected_legacy:
                errors.append(f"{scenario_id}: clasificación de fixture legado incorrecta.")

        entries = registry.get("cases", [])
        expected_count = manifest.get("legacy", {}).get("expected_fixture_count", 12)
        if len(entries) != expected_count:
            errors.append(f"El registry legacy debe congelar {expected_count} fixtures.")
        registered_paths = set()
        for entry in entries:
            case_id = entry.get("case_id", "sin_id")
            fixture_path = GAME_ROOT / entry.get("path", "")
            registered_paths.add(entry.get("path"))
            try:
                model = read_json(fixture_path)
                if model.get("case_id") != case_id:
                    errors.append(f"{case_id}: el case_id del fixture no coincide.")
                if model.get("synthetic") is not True or model.get("not_empirical") is not True:
                    errors.append(f"{case_id}: el fixture no conserva etiquetado sintético/no empírico.")
                fixtures.append({
                    "case_id": case_id,
                    "path": relative(fixture_path),
                    "sha256": file_hash(fixture_path),
                })
            except (OSError, json.JSONDecodeError) as error:
                errors.append(f"{case_id}: fixture ilegible: {error}")
        actual_paths = {
            path.relative_to(GAME_ROOT).as_posix()
            for path in (GAME_ROOT / "models").glob("*.json")
        }
        if actual_paths != registered_paths:
            errors.append("Los JSON presentes en models/ no coinciden exactamente con el registry legacy.")

        if manifest.get("upstream", {}).get("integrated") is not False:
            errors.append("El manifiesto no puede declarar OGE integrado mientras G0 esté bloqueado.")
        if manifest.get("haskell", {}).get("integrated") is not False:
            errors.append("El manifiesto no puede declarar paquete Haskell integrado.")
        for required_text in ("BLOCKED", "MIT", "AGPL", manifest.get("upstream", {}).get("revision", "")):
            if required_text not in adr:
                errors.append(f"El ADR no contiene la evidencia requerida: {required_text}.")

    gates = build_gates()
    report = {
        "spec_id": "SPEC-005",
        "version": "0.1.0",
        "status": "proposed",
        "validation_status": "passed" if not errors else "failed",
        "implementation_ready": False,
        "gates": gates,
        "scenario_matrix": {
            "total": len(matrix.get("scenarios", [])),
            "por_modelar": sum(item.get("status") == "por_modelar" for item in matrix.get("scenarios", [])),
            "por_disiguar": sum(item.get("status") == "por_disiguar" for item in matrix.get("scenarios", [])),
        },
        "legacy_fixtures": fixtures,
        "legacy_python": {
            "status": "prototype_synthetic_legacy",
            "canonical": False,
            "fixture_count": len(fixtures),
        },
        "errors": errors,
        "limitations": [
            "La validación de artefactos no equivale a aprobación de SPEC-005.",
            "No se copió, vendorizó, enlazó ni distribuyó código OGE.",
            "No hay paquete Haskell, build, pruebas semánticas ni resultados OGE.",
            "Los fixtures Python permanecen como prototipo sintético legado.",
        ],
    }
    write_json(REPORTS_DIR / "governance-report.json", report)

    lines = [
        "# Reporte de gobierno SPEC-005",
        "",
        f"- Estado normativo: `{report['status']}`.",
        f"- Validación de artefactos: `{report['validation_status']}`.",
        f"- Implementación lista: `{str(report['implementation_ready']).lower()}`.",
        "",
        "> Este reporte valida contratos e inventarios. No certifica integración OGE, compilación, semántica, parámetros calibrados ni aprobación jurídica.",
        "",
        "## Gates",
        "",
        *markdown_table(
            ["Gate", "Estado", "Evidencia", "Motivo"],
            [[gate["gate"], gate["status"], ", ".join(gate["evidence"]) or "ninguna", gate["reason"]] for gate in gates],
        ),
        "",
        "## Inventario de fixtures legados",
        "",
        *markdown_table(
            ["Caso", "Ruta", "SHA-256"],
            [[item["case_id"], item["path"], item["sha256"]] for item in fixtures],
        ),
        "",
        "## Limitaciones",
        "",
        *[f"- {item}" for item in report["limitations"]],
        "",
    ]
    if errors:
        lines.extend(["## Errores", "", *[f"- {error}" for error in errors], ""])
    (REPORTS_DIR / "governance-report.md").write_text("\n".join(lines), encoding="utf-8")

    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    print("Gobierno SPEC-005 validado: contratos e inventarios consistentes; implementación no lista (G0 BLOCKED).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
