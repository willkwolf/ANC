import copy
import hashlib
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "harness" / "SPEC-003" / "scripts"
REPORTS = ROOT / "harness" / "SPEC-003" / "reports"
sys.dont_write_bytecode = True
sys.path.insert(0, str(SCRIPTS))

import extensive_engine
import run_empirical
import run_games


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def path_actions(evaluation):
    return {
        tuple(step["action"] for step in outcome["path"])
        for outcome in evaluation["backward_induction"]["equilibrium_paths"]
    }


class EvidenceAndGameTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        result = subprocess.run(
            [sys.executable, "-B", str(SCRIPTS / "run_research.py")],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            raise AssertionError(result.stdout + result.stderr)

    def test_research_aggregate_separates_execution_layers(self):
        aggregate = load_json(REPORTS / "research-results.json")
        counts = aggregate["execution_counts"]
        self.assertTrue(aggregate["not_causal"])
        self.assertEqual(18, counts["cases_indexed"])
        self.assertEqual(18, counts["cases_prepared"])
        self.assertEqual(0, counts["cases_executed"])
        self.assertEqual(13, counts["synthetic_games_executed"])
        self.assertEqual(3, counts["empirical_datasets_descriptivos_ejecutados"])
        self.assertEqual(0, counts["empirical_formal_experiments_completed"])
        self.assertEqual(0, counts["historical_replays_executed"])
        self.assertEqual("VALID", counts["dataset_catalog_status"])

    def test_empirical_metrics_have_known_denominators(self):
        summary = load_json(REPORTS / "empirical" / "summary.json")
        self.assertFalse(summary["causal_inference"])
        self.assertEqual(0, summary["experimentos_formales_completados"])
        for dataset in summary["datasets"]:
            report = load_json(ROOT / "harness" / "SPEC-003" / dataset["report"])
            self.assertFalse(report["causal_inference"])
            self.assertIn("not_calculated", report)
            for metric in report["metrics"]:
                self.assertGreater(metric["denominator"], 0)
                self.assertEqual(metric["denominator"], metric["sample_size"])
                self.assertTrue(metric["formula"])
                self.assertTrue(metric["data_provenance"])

    def test_zero_denominator_is_rejected(self):
        with self.assertRaises(ValueError):
            run_empirical.metric("invalid", 0, 0, "p", "p", "p", [])

    def test_secop_snapshot_excludes_sensitive_fields(self):
        catalog = load_json(REPORTS / "datasets" / "catalog.json")
        secop = next(entry for entry in catalog["datasets"] if entry["id"] == "EMP-SECOP-001")
        forbidden = {
            "proveedor_adjudicado", "documento_proveedor", "tipodocproveedor",
            "n_mero_de_cuenta", "nombre_representante_legal",
            "identificaci_n_representante_legal", "id_contrato",
        }
        self.assertTrue(forbidden.isdisjoint(secop["actual"]["fields"]))

    def test_documentary_register_does_not_claim_replays(self):
        summary = load_json(REPORTS / "historical" / "documentary-summary.json")
        self.assertEqual(0, summary["replays_executed"])
        self.assertEqual(0, summary["cases_executed"])
        self.assertTrue(all(event["replay_status"] == "not_executed" for event in summary["events"]))

    def test_extensive_scenarios_produce_distinct_capture_paths(self):
        model = load_json(ROOT / "harness" / "SPEC-003" / "game" / "models" / "MX-01.json")
        result = extensive_engine.evaluate_extensive_model(model)
        evaluations = {item["variant"]: item for item in result["evaluations"]}
        self.assertNotEqual(path_actions(evaluations["level_A"]), path_actions(evaluations["level_B"]))
        self.assertNotEqual(path_actions(evaluations["level_A"]), path_actions(evaluations["level_C"]))
        self.assertEqual(path_actions(evaluations["level_A"]), path_actions(evaluations["high_capture_benefit"]))
        self.assertNotEqual(path_actions(evaluations["level_A"]), path_actions(evaluations["compromised_oversight"]))

    def test_sensitivity_ignores_variant_labels(self):
        model = load_json(ROOT / "harness" / "SPEC-003" / "game" / "models" / "MX-01.json")
        base = copy.deepcopy(model["payoff_variants"]["level_A"])
        model["payoff_variants"] = {"first": copy.deepcopy(base), "second": copy.deepcopy(base)}
        result = extensive_engine.evaluate_extensive_model(model)
        self.assertFalse(result["sensitivity_analysis"]["assumption_sensitive"])

    def test_invalid_mixed_probability_is_rejected(self):
        with self.assertRaises(ValueError):
            run_games.probabilities({"type": "mixed", "probs": [1.2, -0.2]}, ["a", "b"])

    def test_game_registry_and_manifest_are_aligned(self):
        registry = load_json(ROOT / "harness" / "SPEC-003" / "game" / "registry.json")
        manifest = load_json(ROOT / "harness" / "SPEC-003" / "manifest.json")
        registry_ids = {entry["case_id"] for entry in registry["cases"]}
        manifest_ids = {entry["id"] for entry in manifest["cases"] if entry["id"].startswith(("ST-", "MX-"))}
        self.assertEqual(manifest_ids, registry_ids)

    def test_external_interference_model_is_abstract_and_synthetic(self):
        model = load_json(ROOT / "harness" / "SPEC-003" / "game" / "models" / "MX-05.json")
        self.assertTrue(model["synthetic"])
        self.assertTrue(model["not_empirical"])
        self.assertEqual([], model["dataset_refs"])
        self.assertIn("no atribuye interferencia", " ".join(model["limitations"]).lower())
        result = extensive_engine.evaluate_extensive_model(model)
        evaluations = {item["variant"]: item for item in result["evaluations"]}
        self.assertNotEqual(path_actions(evaluations["level_A"]), path_actions(evaluations["level_B"]))

    def test_synthetic_generator_does_not_overwrite_game_inputs(self):
        game_root = ROOT / "harness" / "SPEC-003" / "game"
        before = {
            path.relative_to(game_root): hashlib.sha256(path.read_bytes()).hexdigest()
            for path in game_root.rglob("*") if path.is_file()
        }
        subprocess.run(
            [sys.executable, "-B", str(SCRIPTS / "generate_synthetic.py")],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
        after = {
            path.relative_to(game_root): hashlib.sha256(path.read_bytes()).hexdigest()
            for path in game_root.rglob("*") if path.is_file()
        }
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
