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

import run_research


class ResearchPipelineTests(unittest.TestCase):
    def test_pipeline_generates_complete_markdown_report(self):
        subprocess.run(
            [sys.executable, "-B", str(SCRIPTS / "run_all.py")],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
        subprocess.run(
            [sys.executable, "-B", str(SCRIPTS / "build_report.py")],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
        manifest = json.loads((ROOT / "harness" / "SPEC-003" / "manifest.json").read_text(encoding="utf-8"))
        report = (ROOT / "harness" / "SPEC-003" / "reports" / "research-report.md").read_text(encoding="utf-8")
        for entry in manifest["cases"]:
            self.assertIn(entry["id"], report)
        for experiment in manifest["experiments"]:
            self.assertIn(experiment["id"], report)
        self.assertIn("No ejecutado", report)

    def test_integral_runner_stops_after_first_failed_stage(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            script_dir = root / "scripts"
            script_dir.mkdir()
            for name in ("run_all.py", "run_synthetic.py", "build_synthetic_report.py", "build_report.py"):
                (script_dir / name).touch()
            spec004_script = root / "run_spec004.py"
            spec004_script.touch()
            errors_path = root / "reports" / "errors.json"

            with (
                patch.object(run_research, "SCRIPT_DIR", script_dir),
                patch.object(run_research, "SPEC004_SCRIPT", spec004_script),
                patch.object(run_research, "REPO_ROOT", root),
                patch.object(run_research, "ERRORS_PATH", errors_path),
                patch(
                    "run_research.subprocess.run",
                    return_value=subprocess.CompletedProcess(args=[], returncode=7),
                ) as mocked_run,
            ):
                result = run_research.main()

            self.assertEqual(1, result)
            self.assertEqual(1, mocked_run.call_count)
            errors = json.loads(errors_path.read_text(encoding="utf-8"))
            self.assertEqual(["run_all.py: terminó con código 7."], errors)


if __name__ == "__main__":
    unittest.main()
