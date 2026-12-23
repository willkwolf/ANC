import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class DebateBriefTests(unittest.TestCase):
    def test_pipeline_generates_debate_brief_without_closing_evidence_gaps(self):
        result = subprocess.run(
            [sys.executable, "-B", str(ROOT / "harness" / "SPEC-003" / "scripts" / "run_research.py")],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
        path = ROOT / "harness" / "SPEC-003" / "reports" / "debate-brief.md"
        self.assertTrue(path.is_file())
        text = path.read_text(encoding="utf-8")
        self.assertIn("Estado de la evidencia: `PARTIAL`", text)
        self.assertIn("13 de 31 reglas", text)
        self.assertIn("0 conjuntos de datos de EXP reproducidos", text)
        self.assertIn("Lentes de teoría de juegos y decisión", text)
        self.assertIn("Referencias conceptuales, no evidencia empírica", text)
        self.assertIn("Valores y principios en juego", text)
        self.assertIn("El quid duro que queda para las mesas de trabajo", text)
        self.assertIn("no declara captura real", text)
        self.assertIn("No se calcula una puntuación universal", text)
        self.assertIn("El estado global permanece `PARTIAL`", text)


if __name__ == "__main__":
    unittest.main()
