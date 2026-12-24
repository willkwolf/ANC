#!/usr/bin/env python3
import json
import subprocess
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
HARNESS_ROOT = SCRIPT_DIR.parent
REPO_ROOT = HARNESS_ROOT.parent.parent
SPEC004_SCRIPT = REPO_ROOT / "harness" / "SPEC-004" / "scripts" / "run_spec004.py"
SPEC005_SCRIPT = REPO_ROOT / "harness" / "SPEC-005" / "scripts" / "run_spec005.py"
ERRORS_PATH = HARNESS_ROOT / "reports" / "research-pipeline-errors.json"


def write_errors(errors):
    ERRORS_PATH.parent.mkdir(parents=True, exist_ok=True)
    ERRORS_PATH.write_text(json.dumps(errors, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def run_step(script, errors):
    result = subprocess.run([sys.executable, "-B", str(script)], cwd=REPO_ROOT)
    if result.returncode != 0:
        errors.append(f"{script.name}: terminó con código {result.returncode}.")
        return False
    return True


def main():
    errors = []
    steps = [
        SCRIPT_DIR / "run_all.py",
        SCRIPT_DIR / "run_synthetic.py",
        SPEC004_SCRIPT,
        SCRIPT_DIR / "build_synthetic_report.py",
        SCRIPT_DIR / "build_report.py",
        SPEC005_SCRIPT,
    ]

    for script in steps:
        if not script.is_file():
            errors.append(f"No existe el script requerido: {script}")
            break
        if not run_step(script, errors):
            break

    write_errors(errors)
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1

    print("Pipeline integral completado: SPEC-003, SPEC-004 y gobierno SPEC-005, con reports consolidados.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
