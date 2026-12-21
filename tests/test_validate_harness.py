import copy
import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "harness" / "SPEC-003" / "scripts" / "validate_harness.py"
SPEC = importlib.util.spec_from_file_location("validate_harness", SCRIPT)
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)


class HarnessValidationTests(unittest.TestCase):
    def setUp(self):
        self.manifest = VALIDATOR.load_json(VALIDATOR.MANIFEST_PATH)
        self.register = VALIDATOR.load_json(VALIDATOR.REGISTER_PATH)

    def test_manifest_and_register_are_valid(self):
        self.assertEqual([], VALIDATOR.validate_manifest(self.manifest))
        self.assertEqual([], VALIDATOR.validate_register(self.register))

    def test_expected_case_count(self):
        self.assertEqual(18, len(self.manifest["cases"]))

    def test_duplicate_case_id_is_detected(self):
        manifest = copy.deepcopy(self.manifest)
        manifest["cases"][1]["id"] = manifest["cases"][0]["id"]
        errors = VALIDATOR.validate_manifest(manifest)
        self.assertTrue(any("duplicado" in error for error in errors))

    def test_complete_evidence_requires_records(self):
        case = VALIDATOR.load_json(VALIDATOR.HARNESS_ROOT / "cases" / "adversarial" / "ST-02.json")
        case["observed_evidence"]["status"] = "complete"
        errors = VALIDATOR.validate_case(case, "ST-02")
        self.assertTrue(any("requiere registros" in error for error in errors))

    def test_party_format_must_remain_optional(self):
        register = copy.deepcopy(self.register)
        register["corrections"][0]["electoral_format"]["status"] = "obligatoria"
        errors = VALIDATOR.validate_register(register)
        self.assertTrue(any("formato electoral" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
