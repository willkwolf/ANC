#!/usr/bin/env python3
import json
import subprocess
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
HARNESS_ROOT = SCRIPT_DIR.parent
REPO_ROOT = HARNESS_ROOT.parents[1]
REPORTS_DIR = HARNESS_ROOT / "reports"


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def run_step(script, args, errors):
    command = [sys.executable, "-B", str(SCRIPT_DIR / script), *args]
    result = subprocess.run(command, cwd=REPO_ROOT)
    if result.returncode != 0:
        errors.append(f"{script}: terminó con código {result.returncode}.")


def main():
    errors = []
    run_step("validate_harness.py", ["--report", str(REPORTS_DIR / "validation-latest.json")], errors)
    run_step("run_all.py", [], errors)
    run_step("build_report.py", [], errors)
    run_step("run_synthetic.py", [], errors)
    run_step("build_dataset_catalog.py", [], errors)
    run_step("run_empirical.py", [], errors)
    run_step("run_historical_documents.py", [], errors)
    run_step("build_report.py", [], errors)
    run_step("build_synthetic_report.py", [], errors)

    def optional_json(relative_path):
        path = REPORTS_DIR / relative_path
        if not path.exists():
            errors.append(f"Reporte esperado no disponible: {relative_path}.")
            return {}
        try:
            return load_json(path)
        except (OSError, json.JSONDecodeError) as error:
            errors.append(f"No se pudo leer {relative_path}: {error}.")
            return {}

    structural = optional_json("validation-latest.json")
    synthetic = optional_json("synthetic-results.json")
    empirical = optional_json("empirical/summary.json")
    documentary = optional_json("historical/documentary-summary.json")
    catalog = optional_json("datasets/catalog.json")
    games = synthetic.get("games", {})
    execution_counts = {
        "cases_indexed": structural.get("cases_indexed", 0),
        "cases_prepared": structural.get("cases_prepared", 0),
        "cases_executed": structural.get("cases_executed", 0),
        "cases_passed": structural.get("cases_passed", 0),
        "cases_failed": structural.get("cases_failed", 0),
        "cases_blocked": structural.get("cases_blocked", 0),
        "cases_skipped": structural.get("cases_skipped", 0),
        "cases_invalidated": structural.get("cases_invalidated", 0),
        "experiments_executed": structural.get("experiments_executed", 0),
        "experiments_pending": len(structural.get("experiments_pending", [])),
        "synthetic_games_executed": games.get("cases_executed", 0),
        "synthetic_game_evaluations": games.get("evaluations", 0),
        "empirical_datasets_descriptivos_ejecutados": empirical.get("datasets_descriptivos_ejecutados", 0),
        "empirical_formal_experiments_completed": empirical.get("experimentos_formales_completados", 0),
        "historical_documents_indexed": documentary.get("documents_indexed", 0),
        "historical_replays_executed": documentary.get("replays_executed", 0),
        "dataset_catalog_status": catalog.get("status", "unavailable"),
    }
    if errors:
        status = "PARTIAL"
    elif execution_counts["empirical_formal_experiments_completed"] or execution_counts["historical_replays_executed"]:
        status = "EXECUTED_WITH_SEPARATED_EVIDENCE"
    else:
        status = "DESCRIPTIVE_COMPLETE_FORMAL_PENDING"
    aggregate = {
        "schema_version": "1.0",
        "status": status,
        "not_causal": True,
        "evidence_separation": {
            "structural": "Estructura y estado de ejecución de casos; no valida la arquitectura.",
            "synthetic": "SYN/MOD: fixtures, juegos y evaluación ANC sintéticos.",
            "empirical": "EMP: snapshots reales descriptivos; no inferencia causal.",
            "documentary": "DOC/HIS/LEG: registro de fuentes; no ejecuta replays.",
        },
        "execution_counts": execution_counts,
        "counter_scope": structural.get("counter_scope", "Contadores estructurales; consultar execution_counts por capa."),
        "unavailable_counters": [],
        "structural": structural,
        "synthetic": synthetic,
        "empirical_descriptive": empirical,
        "documentary": documentary,
        "dataset_catalog": catalog,
        "errors": errors,
        "notice": "El pipeline ejecutó capas descriptivas y sintéticas. No certifica la ausencia de captura ni reemplaza experimentos formales con microdatos.",
    }
    write_json(REPORTS_DIR / "research-results.json", aggregate)
    write_json(REPORTS_DIR / "research-errors.json", errors)
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    print(
        "Pipeline de investigación completado: capas separadas; "
        f"experimentos formales pendientes={execution_counts['experiments_pending']}; "
        f"replays históricos={execution_counts['historical_replays_executed']}."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
