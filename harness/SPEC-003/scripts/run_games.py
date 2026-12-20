#!/usr/bin/env python3
import json
import sys
from pathlib import Path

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
        if len(probs) != len(actions) or abs(sum(probs) - 1.0) > EPSILON:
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
    for entry in registry.get("cases", []):
        case_id = entry.get("case_id", "sin_id")
        try:
            model = json.loads((GAME_ROOT / entry["path"]).read_text(encoding="utf-8"))
            evaluations = [
                evaluate_profile(model, variant, profile)
                for variant in model["payoffs"]
                for profile in model["strategy_profiles"]
            ]
        except (OSError, json.JSONDecodeError, KeyError, ValueError, IndexError) as error:
            errors.append(f"{case_id}: {error}")
            continue

        report = {
            "case_id": case_id,
            "synthetic": True,
            "not_empirical": True,
            "evaluations": evaluations,
            "limitations": model.get("limitations", []),
        }
        write_json(REPORTS_DIR / f"{case_id}.json", report)
        total_evaluations += len(evaluations)
        total_equilibria += sum(evaluation["equilibrium"] for evaluation in evaluations)
        summaries.append({
            "case_id": case_id,
            "evaluations": len(evaluations),
            "equilibria": sum(evaluation["equilibrium"] for evaluation in evaluations),
            "reform_controls_equilibrium": next(
                evaluation["equilibrium"]
                for evaluation in evaluations
                if evaluation["variant"] == "reform" and evaluation["profile"] == "controls"
            ),
        })

    summary = {
        "synthetic": True,
        "not_empirical": True,
        "cases_executed": len(summaries),
        "evaluations": total_evaluations,
        "equilibria": total_equilibria,
        "cases": summaries,
        "limitations": ["Resultados de modelos sintéticos de dos jugadores; no son evidencia empírica ni prueba de legitimidad constitucional."],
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
