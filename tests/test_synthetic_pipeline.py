import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "harness" / "SPEC-003" / "scripts"
sys.path.insert(0, str(SCRIPTS))

import run_synthetic


class SyntheticPipelineTests(unittest.TestCase):
    def test_synthetic_pipeline_generates_report_with_limitations(self):
        result = subprocess.run(
            [sys.executable, "-B", str(SCRIPTS / "run_synthetic.py")],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
        report = (ROOT / "harness" / "SPEC-003" / "reports" / "synthetic-report.md").read_text(encoding="utf-8")
        self.assertIn("ADVERTENCIA", report)
        self.assertIn("Limitaciones acumuladas", report)
        self.assertIn("Errores de ejecución", report)
        for experiment_id in ["EXP-01", "EXP-02", "EXP-03", "EXP-04", "EXP-05"]:
            self.assertIn(experiment_id, report)

    def test_synthetic_runner_stops_before_reports_after_stage_failure(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            script_dir = root / "scripts"
            script_dir.mkdir()
            for name in (*run_synthetic.PIPELINE_SCRIPTS, "build_synthetic_report.py", "build_report.py"):
                (script_dir / name).touch()
            errors_path = root / "reports" / "errors.json"

            with (
                patch.object(run_synthetic, "SCRIPT_DIR", script_dir),
                patch.object(run_synthetic, "REPO_ROOT", root),
                patch.object(run_synthetic, "ERRORS_PATH", errors_path),
                patch(
                    "run_synthetic.subprocess.run",
                    return_value=subprocess.CompletedProcess(args=[], returncode=9),
                ) as mocked_run,
            ):
                result = run_synthetic.main()

            self.assertEqual(1, result)
            self.assertEqual(1, mocked_run.call_count)
            errors = json.loads(errors_path.read_text(encoding="utf-8"))
            self.assertEqual(["generate_synthetic.py: terminó con código 9."], errors)

    def test_synthetic_runner_stops_if_report_generation_fails(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            script_dir = root / "scripts"
            script_dir.mkdir()
            for name in (*run_synthetic.PIPELINE_SCRIPTS, "build_synthetic_report.py", "build_report.py"):
                (script_dir / name).touch()
            errors_path = root / "reports" / "errors.json"
            return_codes = [0, 0, 0, 0, 0, 4]

            def run_side_effect(*args, **kwargs):
                code = return_codes.pop(0)
                return subprocess.CompletedProcess(args=[], returncode=code)

            with (
                patch.object(run_synthetic, "SCRIPT_DIR", script_dir),
                patch.object(run_synthetic, "REPO_ROOT", root),
                patch.object(run_synthetic, "ERRORS_PATH", errors_path),
                patch("run_synthetic.subprocess.run", side_effect=run_side_effect) as mocked_run,
            ):
                result = run_synthetic.main()

            self.assertEqual(1, result)
            self.assertEqual(6, mocked_run.call_count)
            errors = json.loads(errors_path.read_text(encoding="utf-8"))
            self.assertEqual(["build_synthetic_report.py: terminó con código 4."], errors)


if __name__ == "__main__":
    unittest.main()
