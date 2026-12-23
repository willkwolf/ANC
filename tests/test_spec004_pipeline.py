import csv
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SPEC004_SCRIPTS = ROOT / "harness" / "SPEC-004" / "scripts"
sys.dont_write_bytecode = True
sys.path.insert(0, str(SPEC004_SCRIPTS))

import spec004_engine
import evidence_contracts


class Spec004PipelineTests(unittest.TestCase):
    def test_versioned_empirical_snapshots_are_reproducible_and_private(self):
        manifest = json.loads((ROOT / "harness" / "SPEC-004" / "data" / "inputs" / "empirical" / "manifest.json").read_text(encoding="utf-8"))
        errors, entries = spec004_engine.validate_dataset_manifest(manifest)
        self.assertEqual([], errors)
        self.assertEqual(2, len(entries))
        self.assertTrue(all(entry["permitted_use"] == "DESCRIPTIVE_ONLY" for entry in entries))
        secop_fields = next(entry["variables"] for entry in entries if entry["dataset_id"] == "EMP-SECOP-001")
        self.assertTrue(spec004_engine.FORBIDDEN_SECOP_FIELDS.isdisjoint(secop_fields))

    def test_missing_world_bank_values_are_preserved_not_imputed(self):
        path = ROOT / "harness" / "SPEC-004" / "data" / "inputs" / "empirical" / "world_bank" / "macro_fiscal.csv"
        with path.open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))
        self.assertTrue(rows)
        self.assertTrue(any(row["value_missing"] == "true" and row["value"] == "" for row in rows))
        self.assertTrue(all(row["value_missing"] in {"true", "false"} for row in rows))

    def test_hash_and_sensitive_field_violations_are_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            path = root / "secop.csv"
            path.write_text("month,proveedor_adjudicado\n2024-01,Example\n", encoding="utf-8")
            manifest = {
                "datasets": [{
                    "id": "EMP-SECOP-001",
                    "path": "secop.csv",
                    "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                    "rows": 1,
                    "variables": ["month", "proveedor_adjudicado"],
                    "permitted_use": "DESCRIPTIVE_ONLY",
                }]
            }
            with patch.object(spec004_engine, "REPO_ROOT", root):
                errors, _ = spec004_engine.validate_dataset_manifest(manifest)
            self.assertTrue(any("campos sensibles" in error for error in errors))
            manifest["datasets"][0]["sha256"] = "0" * 64
            with patch.object(spec004_engine, "REPO_ROOT", root):
                errors, _ = spec004_engine.validate_dataset_manifest(manifest)
            self.assertTrue(any("hash no coincide" in error for error in errors))

    def test_contradictory_execution_counters_are_rejected(self):
        counters = {
            "cases_indexed": 1,
            "cases_prepared": 1,
            "cases_executed": 0,
            "cases_passed": 1,
            "cases_failed": 0,
            "cases_blocked": 0,
            "cases_skipped": 0,
            "cases_invalidated_missing_evidence": 0,
            "synthetic_experiments_executed": 5,
            "datasets_reproduced": 0,
            "formal_models_verified": 0,
            "empirical_experiments_completed": 0,
            "operational_tests_passed": 0,
            "legal_reviews_signed": 0,
        }
        errors = spec004_engine.validate_execution_summary(counters, claimed_all_executed=True)
        self.assertTrue(any("excede cases_executed" in error for error in errors))
        self.assertTrue(any("todos los casos ejecutados" in error for error in errors))
        counters["experiments_executed"] = 5
        errors = spec004_engine.validate_execution_summary(counters)
        self.assertTrue(any("ambiguo" in error for error in errors))

    def test_runner_generates_c1_c5_matrix_and_keeps_formal_pending(self):
        result = subprocess.run(
            [sys.executable, "-B", str(SPEC004_SCRIPTS / "run_spec004.py")],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
        reports = ROOT / "harness" / "SPEC-004" / "reports"
        summary = json.loads((reports / "summary.json").read_text(encoding="utf-8"))
        machine = json.loads((reports / "machine-output.json").read_text(encoding="utf-8"))
        self.assertEqual("PARTIAL", summary["status"])
        self.assertEqual(summary["meta_tests_total"], summary["meta_tests_passed"])
        self.assertEqual(["C1", "C2", "C3", "C4", "C5"], [item["id"] for item in machine["acceptance_matrix"]])
        self.assertTrue(all(item["formal_status"] == "PENDING" and not item["superada_formalmente"] for item in machine["acceptance_matrix"]))
        gates = {gate["gate"]: gate["status"] for gate in machine["gates"]}
        self.assertEqual("BLOCKED", gates["G6"])
        self.assertEqual("BLOCKED", gates["G7"])
        self.assertIsNone(machine["universal_score"])
        self.assertEqual({f"FIS-{index:02d}" for index in range(1, 9)}, {log["case_id"] for log in machine["scenarios"] if log["family"] == "FIS"})
        self.assertEqual(21, summary["meta_tests_total"])
        self.assertNotIn("experiments_executed", summary["counters"])
        self.assertEqual(5, summary["counters"]["synthetic_experiments_executed"])
        self.assertEqual(0, summary["counters"]["datasets_reproduced"])
        self.assertEqual(2, summary["counters"]["empirical_datasets_descriptivos"])
        self.assertEqual(0, summary["counters"]["formal_models_verified"])
        self.assertEqual(0, summary["counters"]["empirical_experiments_completed"])
        self.assertEqual(0, summary["counters"]["operational_tests_passed"])
        self.assertEqual(0, summary["counters"]["legal_reviews_signed"])
        self.assertTrue(summary["source_integrity"]["manifest_references_valid"])
        self.assertTrue(summary["source_integrity"]["documentation_references_valid"])
        self.assertTrue(all(log["validation_state"] == "SYNTHETIC_EXECUTED" for log in machine["scenarios"]))
        self.assertTrue(all(not log["formal_verified"] and not log["operational_test_passed"] and not log["legal_review_signed"] for log in machine["scenarios"]))

    def test_canonical_source_references_are_enforced(self):
        manifest = json.loads((ROOT / "harness" / "SPEC-004" / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual([], evidence_contracts.validate_manifest_inputs(manifest, ROOT))
        self.assertEqual([], evidence_contracts.validate_documentation_references(ROOT))
        errors = evidence_contracts.validate_source_references(
            ["anc/inputs/propuesta-anc.model.json", "docs/missing.md"], ROOT
        )
        self.assertTrue(any("modelo lateral retirado" in error for error in errors))
        self.assertTrue(any("Referencia inexistente" in error for error in errors))

    def test_evidence_protocols_are_complete_but_not_approved(self):
        protocol_dir = ROOT / "harness" / "SPEC-004" / "data" / "inputs" / "protocols"
        model = evidence_contracts.load_embedded_model(ROOT / "anc" / "inputs" / "propuesta-anc.md")
        fiscal = json.loads((ROOT / "harness" / "SPEC-003" / "reports" / "anc" / "fiscal-report.json").read_text(encoding="utf-8"))
        contract = evidence_contracts.load_json(protocol_dir / "evidence-contract.json")
        fis = evidence_contracts.load_json(protocol_dir / "fis-adversarial-protocol.json")
        capture = evidence_contracts.load_json(protocol_dir / "capture-detection-protocol.json")
        recovery = evidence_contracts.load_json(protocol_dir / "recovery-reference-architecture.json")
        legal = evidence_contracts.load_json(protocol_dir / "legal-review-matrix.json")
        self.assertEqual([], evidence_contracts.validate_evidence_contract(contract))
        self.assertEqual([], evidence_contracts.validate_fis_protocol(fis, fiscal))
        self.assertEqual([], evidence_contracts.validate_capture_detection_protocol(capture))
        self.assertEqual([], evidence_contracts.validate_recovery_architecture(recovery))
        self.assertEqual([], evidence_contracts.validate_legal_matrix(legal, model["rules"]))
        self.assertFalse(recovery["operational_test_passed"])
        self.assertIsNone(recovery["recovery_test"]["observed_result"])
        self.assertEqual("PENDING", capture["pilot"]["status"])
        self.assertIsNone(capture["pilot"]["result"])
        self.assertIsNone(legal["signed_concept"])
        self.assertTrue(all(row["review_status"] == "PENDING" and not row["signed"] for row in legal["dispositions"]))
        self.assertEqual("PENDING", fis["composite_scenarios"][0]["validation_state"])

    def test_experiment_classes_and_counters_are_separate(self):
        result = subprocess.run(
            [sys.executable, "-B", str(ROOT / "harness" / "SPEC-003" / "scripts" / "run_experiments.py")],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
        summary = json.loads((ROOT / "harness" / "SPEC-003" / "reports" / "experiments" / "summary.json").read_text(encoding="utf-8"))
        self.assertEqual([], evidence_contracts.validate_experiment_summary(summary))
        self.assertEqual(5, summary["synthetic_experiments_executed"])
        self.assertEqual(0, summary["datasets_reproduced"])
        self.assertEqual(0, summary["formal_models_verified"])
        self.assertEqual(0, summary["empirical_experiments_completed"])
        self.assertEqual(0, summary["operational_tests_passed"])
        self.assertEqual(0, summary["legal_reviews_signed"])
        experiments = {item["id"]: item for item in summary["experiments"]}
        self.assertEqual("MOD", experiments["EXP-04"]["evidence_class"])
        self.assertEqual("formal_verification", experiments["EXP-04"]["evidence_type"])
        self.assertEqual("SYN", experiments["EXP-05"]["evidence_class"])
        self.assertEqual("operational_test", experiments["EXP-05"]["evidence_type"])
        self.assertTrue(all(item["validation_state"] == "SYNTHETIC_EXECUTED" for item in experiments.values()))

    def test_integral_pipeline_links_layers_without_overwriting_mx_models(self):
        mx_paths = [ROOT / "harness" / "SPEC-003" / "game" / "models" / f"MX-{index:02d}.json" for index in range(1, 5)]
        before = {path: path.read_bytes() for path in mx_paths}
        result = subprocess.run(
            [sys.executable, "-B", str(ROOT / "harness" / "SPEC-003" / "scripts" / "run_research.py")],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
        self.assertEqual(before, {path: path.read_bytes() for path in mx_paths})
        synthetic = json.loads((ROOT / "harness" / "SPEC-003" / "reports" / "synthetic-results.json").read_text(encoding="utf-8"))
        self.assertIn("spec004", synthetic)
        self.assertEqual("PARTIAL", synthetic["spec004"]["status"])
        report = (ROOT / "harness" / "SPEC-003" / "reports" / "synthetic-report.md").read_text(encoding="utf-8")
        self.assertIn("Validación SPEC-004", report)
        self.assertIn("C1", report)
        self.assertIn("Distinción operativa", report)
        research = (ROOT / "harness" / "SPEC-003" / "reports" / "research-report.md").read_text(encoding="utf-8")
        self.assertIn("Validación SPEC-004", research)


if __name__ == "__main__":
    unittest.main()
