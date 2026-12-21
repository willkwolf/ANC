import copy
import itertools
import json

EPSILON = 1e-9


def validate_model(model):
    players = model.get("players", [])
    if not isinstance(players, list) or len(players) < 2 or len(set(players)) != len(players):
        raise ValueError("Los modelos extensivos requieren al menos dos jugadores únicos.")
    nodes = model.get("nodes", {})
    terminals = model.get("terminal_nodes", {})
    root = model.get("root")
    if root not in nodes:
        raise ValueError("El nodo raíz no existe.")
    if not terminals:
        raise ValueError("El modelo requiere nodos terminales.")
    for terminal_id, terminal in terminals.items():
        payoffs = terminal.get("payoffs", {})
        if set(payoffs) != set(players):
            raise ValueError(f"Payoffs incompletos en {terminal_id}.")
        if any(not isinstance(value, (int, float)) for value in payoffs.values()):
            raise ValueError(f"Payoff no numérico en {terminal_id}.")
    for node_id, node in nodes.items():
        if "player" in node:
            if node["player"] not in players:
                raise ValueError(f"Jugador inválido en {node_id}.")
            actions = node.get("actions", [])
        elif "chance" in node:
            actions = node["chance"]
            probabilities = [action.get("probability") for action in actions]
            if any(not isinstance(probability, (int, float)) or probability < 0 for probability in probabilities):
                raise ValueError(f"Probabilidad inválida en {node_id}.")
            if abs(sum(probabilities) - 1.0) > EPSILON:
                raise ValueError(f"Las probabilidades de {node_id} no suman 1.")
        else:
            raise ValueError(f"Nodo sin jugador o azar: {node_id}.")
        if not actions:
            raise ValueError(f"Nodo sin acciones: {node_id}.")
        action_names = [action.get("action") for action in actions]
        if len(action_names) != len(set(action_names)) or any(not name for name in action_names):
            raise ValueError(f"Acciones inválidas en {node_id}.")
        for action in actions:
            next_node = action.get("next")
            if next_node not in nodes and next_node not in terminals:
                raise ValueError(f"Transición inválida en {node_id}: {next_node}.")
    variants = model.get("payoff_variants", {})
    for variant_name, variant in variants.items():
        for terminal_id, changes in variant.get("overrides", {}).items():
            if terminal_id not in terminals:
                raise ValueError(f"Variante {variant_name} modifica un terminal inexistente.")
            if not set(changes) <= set(players):
                raise ValueError(f"Variante {variant_name} contiene jugadores inválidos.")
            if any(not isinstance(value, (int, float)) for value in changes.values()):
                raise ValueError(f"Variante {variant_name} contiene payoffs no numéricos.")


def terminal_payoffs(model, variant_name):
    payoffs = {
        terminal_id: dict(terminal["payoffs"])
        for terminal_id, terminal in model["terminal_nodes"].items()
    }
    variant = model.get("payoff_variants", {}).get(variant_name, {})
    for terminal_id, changes in variant.get("overrides", {}).items():
        payoffs[terminal_id].update(changes)
    return payoffs


def backward_induction(model, payoffs):
    nodes = model["nodes"]
    terminals = model["terminal_nodes"]

    def visit(node_id, path):
        if node_id in path:
            raise ValueError(f"Ciclo detectado en {node_id}.")
        if node_id in terminals:
            return {
                "payoffs": dict(payoffs[node_id]),
                "outcomes": [(1.0, [])],
                "decisions": {},
            }
        node = nodes[node_id]
        next_path = path + [node_id]
        if "chance" in node:
            expected = {player: 0.0 for player in model["players"]}
            outcomes = []
            decisions = {}
            for action in node["chance"]:
                child = visit(action["next"], next_path)
                probability = action["probability"]
                for player in model["players"]:
                    expected[player] += probability * child["payoffs"][player]
                for child_probability, child_path in child["outcomes"]:
                    outcomes.append((
                        probability * child_probability,
                        [{"node": node_id, "action": action["action"]}] + child_path,
                    ))
                decisions.update(child["decisions"])
            return {"payoffs": expected, "outcomes": outcomes, "decisions": decisions}
        player = node["player"]
        options = []
        for action in node["actions"]:
            child = visit(action["next"], next_path)
            options.append({"action": action["action"], "next": action["next"], "child": child})
        chosen = max(options, key=lambda option: option["child"]["payoffs"][player])
        decisions = dict(chosen["child"]["decisions"])
        decisions[node_id] = {
            "player": player,
            "chosen_action": chosen["action"],
            "alternatives": [
                {
                    "action": option["action"],
                    "payoffs": option["child"]["payoffs"],
                    "is_chosen": option is chosen,
                }
                for option in options
            ],
        }
        outcomes = [
            (probability, [{"node": node_id, "action": chosen["action"]}] + child_path)
            for probability, child_path in chosen["child"]["outcomes"]
        ]
        return {"payoffs": chosen["child"]["payoffs"], "outcomes": outcomes, "decisions": decisions}

    result = visit(model["root"], [])
    return {
        "expected_payoffs": result["payoffs"],
        "equilibrium_paths": [
            {"probability": round(probability, 6), "path": path}
            for probability, path in result["outcomes"]
        ],
        "decisions": result["decisions"],
        "concept": "backward induction; perfect information; pure actions; chance nodes use expected payoffs",
    }


def decision_nodes(model, player):
    return [
        node_id for node_id, node in model["nodes"].items()
        if node.get("player") == player
    ]


def strategy_space(model, player):
    nodes = decision_nodes(model, player)
    if not nodes:
        return [{}]
    action_options = [
        [action["action"] for action in model["nodes"][node_id]["actions"]]
        for node_id in nodes
    ]
    return [
        dict(zip(nodes, values))
        for values in itertools.product(*action_options)
    ]


def evaluate_profile(model, profile, payoffs):
    nodes = model["nodes"]
    terminals = model["terminal_nodes"]

    def visit(node_id, path):
        if node_id in path:
            raise ValueError(f"Ciclo detectado en {node_id}.")
        if node_id in terminals:
            return dict(payoffs[node_id])
        node = nodes[node_id]
        next_path = path + [node_id]
        if "chance" in node:
            result = {player: 0.0 for player in model["players"]}
            for action in node["chance"]:
                child = visit(action["next"], next_path)
                for player in model["players"]:
                    result[player] += action["probability"] * child[player]
            return result
        player = node["player"]
        strategy = profile[player]
        if node_id not in strategy:
            raise ValueError(f"Estrategia incompleta para {player} en {node_id}.")
        action_name = strategy[node_id]
        action = next((item for item in node["actions"] if item["action"] == action_name), None)
        if action is None:
            raise ValueError(f"Acción inválida para {player} en {node_id}: {action_name}.")
        return visit(action["next"], next_path)

    return visit(model["root"], [])


def all_profiles(model):
    spaces = [strategy_space(model, player) for player in model["players"]]
    for combination in itertools.product(*spaces):
        yield dict(zip(model["players"], combination))


def pure_equilibria(model, payoffs):
    profiles = list(all_profiles(model))
    evaluated = [(profile, evaluate_profile(model, profile, payoffs)) for profile in profiles]
    equilibria = []
    for profile, profile_payoffs in evaluated:
        deviation_checks = []
        is_equilibrium = True
        for player in model["players"]:
            best_gain = 0.0
            best_alternative = None
            for alternative in strategy_space(model, player):
                if alternative == profile[player]:
                    continue
                candidate = copy.deepcopy(profile)
                candidate[player] = alternative
                candidate_payoffs = evaluate_profile(model, candidate, payoffs)
                gain = candidate_payoffs[player] - profile_payoffs[player]
                if gain > best_gain + EPSILON:
                    best_gain = gain
                    best_alternative = {
                        "strategy": alternative,
                        "payoffs": candidate_payoffs,
                    }
            if best_alternative is not None:
                is_equilibrium = False
            deviation_checks.append({
                "player": player,
                "best_unilateral_gain": round(best_gain, 6),
                "best_alternative": best_alternative,
            })
        if is_equilibrium:
            equilibria.append({
                "profile": profile,
                "payoffs": profile_payoffs,
                "unilateral_deviation_check": deviation_checks,
            })
    return equilibria, len(profiles)


def coalition_deviations(model, payoffs, equilibria):
    results = []
    coalitions = model.get("coalitions", [])
    for coalition in coalitions:
        if not coalition or not set(coalition) <= set(model["players"]):
            raise ValueError(f"Coalición inválida: {coalition}.")
        for equilibrium in equilibria:
            baseline_profile = equilibrium["profile"]
            baseline_payoffs = equilibrium["payoffs"]
            spaces = [strategy_space(model, player) for player in coalition]
            best = None
            pareto_count = 0
            evaluated = 0
            for combination in itertools.product(*spaces):
                candidate = copy.deepcopy(baseline_profile)
                for player, strategy in zip(coalition, combination):
                    candidate[player] = strategy
                if candidate == baseline_profile:
                    continue
                candidate_payoffs = evaluate_profile(model, candidate, payoffs)
                evaluated += 1
                gains = {
                    player: candidate_payoffs[player] - baseline_payoffs[player]
                    for player in coalition
                }
                pareto_improving = all(gain >= -EPSILON for gain in gains.values()) and any(
                    gain > EPSILON for gain in gains.values()
                )
                if pareto_improving:
                    pareto_count += 1
                sum_gain = sum(gains.values())
                if sum_gain > EPSILON and (best is None or sum_gain > best["sum_gain"] + EPSILON):
                    best = {
                        "profile": candidate,
                        "payoffs": candidate_payoffs,
                        "gains": gains,
                        "sum_gain": round(sum_gain, 6),
                        "pareto_improving": pareto_improving,
                    }
            results.append({
                "coalition": coalition,
                "baseline_payoffs": baseline_payoffs,
                "profiles_evaluated": evaluated,
                "pareto_improving_deviation_count": pareto_count,
                "best_deviation": best,
            })
    return results


def sensitivity_summary(model, evaluations):
    signatures = []
    variant_summaries = []
    for evaluation in evaluations:
        backward = evaluation["backward_induction"]
        equilibrium_payoffs = sorted(
            tuple(round(equilibrium["payoffs"][player], 6) for player in model["players"])
            for equilibrium in evaluation["pure_equilibria"]
        )
        signature = {
            "backward_payoffs": backward["expected_payoffs"],
            "equilibrium_count": len(evaluation["pure_equilibria"]),
            "equilibrium_payoffs": equilibrium_payoffs,
        }
        signatures.append(json.dumps(signature, sort_keys=True, ensure_ascii=False))
        variant_summaries.append({"variant": evaluation["variant"], **signature})
    return {
        "assumption_sensitive": len(set(signatures)) > 1,
        "method": "Comparación de backward induction y equilibrios puros entre configuraciones de payoff; no se preselecciona un equilibrio favorable.",
        "variants": variant_summaries,
        "configured_analyses": model.get("sensitivity_analyses", []),
    }


def evaluate_extensive_model(model):
    validate_model(model)
    variants = model.get("payoff_variants") or {"base": {}}
    evaluations = []
    for variant_name, variant in variants.items():
        payoffs = terminal_payoffs(model, variant_name)
        backward = backward_induction(model, payoffs)
        equilibria, profile_count = pure_equilibria(model, payoffs)
        evaluations.append({
            "variant": variant_name,
            "description": variant.get("description", ""),
            "adversarial_level": variant.get("adversarial_level", ""),
            "backward_induction": backward,
            "pure_equilibria": equilibria,
            "profiles_evaluated": profile_count,
            "coalition_deviations": coalition_deviations(model, payoffs, equilibria),
        })
    return {
        "evaluations": evaluations,
        "sensitivity_analysis": sensitivity_summary(model, evaluations),
    }
