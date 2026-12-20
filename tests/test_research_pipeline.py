import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "harness" / "SPEC-003" / "scripts"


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


if __name__ == "__main__":
    unittest.main()
