#!/usr/bin/env python3
import json
import subprocess
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
HARNESS_ROOT = SCRIPT_DIR.parent
REPO_ROOT = HARNESS_ROOT.parent.parent
ERRORS_PATH = HARNESS_ROOT / "reports" / "synthetic" / "pipeline-errors.json"
PIPELINE_SCRIPTS = [
    "generate_synthetic.py",
    "run_historical.py",
    "run_games.py",
    "run_experiments.py",
    "run_anc.py",
]


def write_errors(errors):
    ERRORS_PATH.parent.mkdir(parents=True, exist_ok=True)
    ERRORS_PATH.write_text(json.dumps(errors, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def run_step(script_name, errors):
    script = SCRIPT_DIR / script_name
    if not script.is_file():
        errors.append(f"No existe el script requerido: {script_name}.")
        return False

    result = subprocess.run([sys.executable, "-B", str(script)], cwd=REPO_ROOT)
    if result.returncode != 0:
        errors.append(f"{script_name}: terminó con código {result.returncode}.")
        return False
    return True


def main():
    errors = []
    for script_name in PIPELINE_SCRIPTS:
        if not run_step(script_name, errors):
            write_errors(errors)
            for error in errors:
                print(error, file=sys.stderr)
            return 1

    for report_script in ("build_synthetic_report.py", "build_report.py"):
        if not run_step(report_script, errors):
            write_errors(errors)
            for error in errors:
                print(error, file=sys.stderr)
            return 1

    write_errors(errors)
    print("Pipeline sintético completado sin errores de ejecución.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
