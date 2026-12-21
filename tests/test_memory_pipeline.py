import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "harness" / "SPEC-003" / "scripts"


class MemoryPipelineTests(unittest.TestCase):
    def test_memory_pipeline_generates_scenarios_and_limitations(self):
        for script in ["generate_memory.py", "run_memory.py"]:
            result = subprocess.run(
                [sys.executable, "-B", str(SCRIPTS / script)],
                cwd=ROOT,
                capture_output=True,
                text=True,
            )
            self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
        summary = json.loads((ROOT / "harness" / "SPEC-003" / "reports" / "memory" / "summary.json").read_text(encoding="utf-8"))
        self.assertEqual(summary["scenarios_executed"], 4)
        self.assertEqual(summary["history"]["national_events"], 3)
        self.assertEqual(summary["history"]["international_events"], 3)
        zero_memory = next(scenario for scenario in summary["scenarios"] if scenario["id"] == "memoria_cero")
        self.assertGreater(zero_memory["metrics"]["payoff_loss"], 0)
        self.assertTrue(any("ficticios" in limitation for limitation in summary["limitations"]))


if __name__ == "__main__":
    unittest.main()
