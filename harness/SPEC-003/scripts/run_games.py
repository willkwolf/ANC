#!/usr/bin/env python3
import json
import sys
from pathlib import Path

from extensive_engine import evaluate_extensive_model

SCRIPT_DIR = Path(__file__).resolve().parent
HARNESS_ROOT = SCRIPT_DIR.parent
GAME_ROOT = HARNESS_ROOT / "game"
REGISTRY_PATH = GAME_ROOT / "registry.json"
REPORTS_DIR = HARNESS_ROOT / "reports" / "games"
EPSILON = 1e-9


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def probabilities(strategy, actions):
    if strategy.get("type") == "pure":
        action = strategy.get("action")
        if action not in actions:
            raise ValueError(f"Acción inválida: {action}")
        return [1.0 if candidate == action else 0.0 for candidate in actions]
    if strategy.get("type") == "mixed":
        probs = strategy.get("probs", [])
        if (
            len(probs) != len(actions)
            or any(not isinstance(value, (int, float)) or value < 0 or value > 1 for value in probs)
            or abs(sum(probs) - 1.0) > EPSILON
        ):
            raise ValueError("Distribución mixta inválida")
        return [float(value) for value in probs]
    raise ValueError(f"Tipo de estrategia inválido: {strategy.get('type')}")


def expected_payoff(matrix, actor_probs, opponent_probs):
    return sum(
        actor_probs[i] * opponent_probs[j] * matrix[i][j]
        for i in range(len(actor_probs))
        for j in range(len(opponent_probs))
    )


def evaluate_profile(model, variant, profile_name):
    actions = model["actions"]
    strategies = model["strategy_profiles"][profile_name]
    probs = [probabilities(strategy, actions[index]) for index, strategy in enumerate(strategies)]
    matrices = [model["payoffs"][variant]["actor"], model["payoffs"][variant]["opponent"]]
    current = [expected_payoff(matrices[player], probs[0], probs[1]) for player in range(2)]
    player_results = []
    deviations = []

    for player in range(2):
        if player == 0:
            values = [
                sum(probs[1][j] * matrices[player][i][j] for j in range(len(probs[1])))
                for i in range(len(actions[0]))
            ]
            best_index = max(range(len(values)), key=lambda index: values[index])
            best_action = actions[0][best_index]
        else:
            values = [
                sum(probs[0][i] * matrices[player][i][j] for i in range(len(probs[0])))
                for j in range(len(actions[1]))
            ]
            best_index = max(range(len(values)), key=lambda index: values[index])
            best_action = actions[1][best_index]
        best_payoff = values[best_index]
        is_equilibrium = current[player] >= best_payoff - EPSILON
        player_results.append({
            "player": model["players"][player],
            "current_payoff": round(current[player], 6),
            "best_pure_deviation": best_action,
            "best_payoff": round(best_payoff, 6),
            "is_equilibrium": is_equilibrium,
        })
        if not is_equilibrium:
            deviations.append({
                "player": model["players"][player],
                "best_pure_deviation": best_action,
                "current_payoff": round(current[player], 6),
                "best_payoff": round(best_payoff, 6),
            })

    return {
        "variant": variant,
        "profile": profile_name,
        "equilibrium": all(result["is_equilibrium"] for result in player_results),
        "players": player_results,
        "deviations": deviations,
    }


def normal_form_sensitivity(model, evaluations):
    by_profile = {}
    for evaluation in evaluations:
        by_profile.setdefault(evaluation["profile"], []).append(evaluation)
    analyses = []
    for profile, items in by_profile.items():
        equilibrium_by_variant = {item["variant"]: item["equilibrium"] for item in items}
        analyses.append({
            "profile": profile,
            "equilibrium_by_variant": equilibrium_by_variant,
            "assumption_sensitive": len(set(equilibrium_by_variant.values())) > 1,
        })
    return {
        "assumption_sensitive": any(item["assumption_sensitive"] for item in analyses),
        "method": "Comparación de equilibria de perfiles proporcionados entre variantes de payoff; no calcula todos los equilibrios mixtos.",
        "profiles": analyses,
    }


def evaluate_model(model):
    model_type = model.get("model_type", "normal_form")
    if model_type == "extensive_form":
        result = evaluate_extensive_model(model)
        evaluations = result["evaluations"]
        sensitivity = result["sensitivity_analysis"]
        return {
            "model_type": model_type,
            "evaluations": evaluations,
            "sensitivity_analysis": sensitivity,
            "equilibria": sum(len(evaluation["pure_equilibria"]) for evaluation in evaluations),
            "profiles_evaluated": sum(evaluation["profiles_evaluated"] for evaluation in evaluations),
            "reform_controls_equilibrium": None,
            "sensitivity_analyses": len(model.get("sensitivity_analyses", [])),
            "dataset_refs": model.get("dataset_refs", []),
            "calibration_status": model.get("calibration_status", "synthetic_not_calibrated"),
            "design_principles": model.get("design_principles", []),
        }
    if model_type != "normal_form":
        raise ValueError(f"Tipo de modelo inválido: {model_type}")
    evaluations = [
        evaluate_profile(model, variant, profile)
        for variant in model["payoffs"]
        for profile in model["strategy_profiles"]
    ]
    sensitivity = normal_form_sensitivity(model, evaluations)
    return {
        "model_type": model_type,
        "evaluations": evaluations,
        "sensitivity_analysis": sensitivity,
        "equilibria": sum(evaluation["equilibrium"] for evaluation in evaluations),
        "profiles_evaluated": len(evaluations),
        "reform_controls_equilibrium": next(
            (
                evaluation["equilibrium"]
                for evaluation in evaluations
                if evaluation["variant"] == "reform" and evaluation["profile"] == "controls"
            ),
            None,
        ),
        "sensitivity_analyses": len(model.get("sensitivity_analyses", [])) or 1,
        "dataset_refs": model.get("dataset_refs", []),
        "calibration_status": model.get("calibration_status", "synthetic_not_calibrated"),
        "design_principles": model.get("design_principles", []),
    }


def main():
    try:
        registry = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        print(f"Error de lectura: {error}", file=sys.stderr)
        return 1

    errors = []
    summaries = []
    total_evaluations = 0
    total_equilibria = 0
    model_types = {}
    for entry in registry.get("cases", []):
        case_id = entry.get("case_id", "sin_id")
        try:
            model = json.loads((GAME_ROOT / entry["path"]).read_text(encoding="utf-8"))
            result = evaluate_model(model)
        except (OSError, json.JSONDecodeError, KeyError, ValueError, IndexError, TypeError) as error:
            errors.append(f"{case_id}: {error}")
            continue

        report = {
            "case_id": case_id,
            "synthetic": True,
            "not_empirical": True,
            **result,
            "limitations": model.get("limitations", []),
        }
        write_json(REPORTS_DIR / f"{case_id}.json", report)
        total_evaluations += result["profiles_evaluated"]
        total_equilibria += result["equilibria"]
        model_types[result["model_type"]] = model_types.get(result["model_type"], 0) + 1
        summaries.append({
            "case_id": case_id,
            "model_type": result["model_type"],
            "evaluations": result["profiles_evaluated"],
            "equilibria": result["equilibria"],
            "reform_controls_equilibrium": result["reform_controls_equilibrium"],
            "sensitivity_analyses": result["sensitivity_analyses"],
            "assumption_sensitive": result["sensitivity_analysis"]["assumption_sensitive"],
            "dataset_refs": result["dataset_refs"],
            "calibration_status": result["calibration_status"],
        })

    summary = {
        "synthetic": True,
        "not_empirical": True,
        "cases_executed": len(summaries),
        "evaluations": total_evaluations,
        "equilibria": total_equilibria,
        "model_types": model_types,
        "cases": summaries,
        "limitations": [
            "Resultados de modelos sintéticos; no son evidencia empírica ni prueba de legitimidad constitucional.",
            "Los modelos normales evalúan perfiles proporcionados; los extensivos calculan equilibrios puros y backward induction con información perfecta.",
            "Los datasets empíricos referenciados por los modelos son contexto descriptivo y no calibran payoffs.",
            "El número de equilibrios no es una puntuación de resiliencia ni es comparable entre tipos de modelo.",
        ],
        "errors": errors,
    }
    write_json(REPORTS_DIR / "summary.json", summary)
    print(f"Modelos de juego sintéticos: {len(summaries)}; evaluaciones: {total_evaluations}; equilibrios: {total_equilibria}.")
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
