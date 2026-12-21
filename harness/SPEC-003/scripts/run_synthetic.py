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


def main():
    errors = []
    for script in PIPELINE_SCRIPTS:
        result = subprocess.run([sys.executable, "-B", str(SCRIPT_DIR / script)], cwd=REPO_ROOT)
        if result.returncode != 0:
            errors.append(f"{script}: terminó con código {result.returncode}.")

    ERRORS_PATH.parent.mkdir(parents=True, exist_ok=True)
    ERRORS_PATH.write_text(json.dumps(errors, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    report_result = subprocess.run(
        [sys.executable, "-B", str(SCRIPT_DIR / "build_synthetic_report.py")],
        cwd=REPO_ROOT,
    )
    if report_result.returncode != 0:
        errors.append(f"build_synthetic_report.py: terminó con código {report_result.returncode}.")
        ERRORS_PATH.write_text(json.dumps(errors, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    structural_report_result = subprocess.run(
        [sys.executable, "-B", str(SCRIPT_DIR / "build_report.py")],
        cwd=REPO_ROOT,
    )
    if structural_report_result.returncode != 0:
        errors.append(f"build_report.py: terminó con código {structural_report_result.returncode}.")
        ERRORS_PATH.write_text(json.dumps(errors, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    print("Pipeline sintético completado sin errores de ejecución.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
