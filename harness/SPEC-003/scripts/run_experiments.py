#!/usr/bin/env python3
import csv
import json
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
HARNESS_ROOT = SCRIPT_DIR.parent
INPUT_ROOT = HARNESS_ROOT / "data" / "inputs" / "synthetic"
REPORTS_DIR = HARNESS_ROOT / "reports" / "experiments"

EXPERIMENT_METADATA = {
    "EXP-01": {"evidence_class": "EMP", "evidence_type": "empirical_electoral"},
    "EXP-02": {"evidence_class": "EMP", "evidence_type": "empirical_institutional_network"},
    "EXP-03": {"evidence_class": "EMP", "evidence_type": "empirical_macro_fiscal"},
    "EXP-04": {"evidence_class": "MOD", "evidence_type": "formal_verification"},
    "EXP-05": {"evidence_class": "SYN", "evidence_type": "operational_test"},
}


def classify_experiment(report):
    report.update(EXPERIMENT_METADATA[report["id"]])
    report.update({
        "validation_state": "SYNTHETIC_EXECUTED",
        "formal_status": "PENDING",
        "synthetic_executed": True,
        "dataset_reproduced": False,
        "formal_verified": False,
        "operational_test_passed": False,
        "empirical_completed": False,
        "legal_review_signed": False,
    })
    return report


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def experiment_01():
    elections = read_csv(INPUT_ROOT / "exp-01" / "elections.csv")
    coalitions = read_csv(INPUT_ROOT / "exp-01" / "coalitions.csv")
    yearly = []
    for year in sorted({int(row["year"]) for row in elections}):
        rows = [row for row in elections if int(row["year"]) == year]
        total_seats = sum(int(row["seats"]) for row in rows)
        shares = {row["party"]: int(row["seats"]) / total_seats for row in rows}
        ranked = sorted(rows, key=lambda row: int(row["seats"]), reverse=True)
        coalition_parties = []
        coalition_seats = 0
        for row in ranked:
            coalition_parties.append(row["party"])
            coalition_seats += int(row["seats"])
            if coalition_seats >= total_seats // 2 + 1:
                break
        minority_seats = sum(int(row["seats"]) for row in rows if int(row["seats"]) / total_seats < 0.10)
        yearly.append({
            "year": year,
            "effective_number_of_parties": round(1 / sum(share ** 2 for share in shares.values()), 4),
            "largest_party_share": round(max(shares.values()), 4),
            "hhi": round(sum(share ** 2 for share in shares.values()), 4),
            "minimum_winning_coalition_parties": coalition_parties,
            "minimum_winning_coalition_seats": coalition_seats,
            "minority_seat_share": round(minority_seats / total_seats, 4),
        })
    durations = [int(row["duration_years"]) for row in coalitions]
    return {
        "id": "EXP-01",
        "synthetic": True,
        "not_empirical": True,
        "status": "synthetic_executed",
        "metrics": {
            "years": yearly,
            "average_effective_number_of_parties": round(sum(item["effective_number_of_parties"] for item in yearly) / len(yearly), 4),
            "average_coalition_duration_years": round(sum(durations) / len(durations), 4),
        },
        "limitations": [
            "Asignaciones de escaños sintéticas; no evalúan reglas electorales reales ni magnitude de circunscripción.",
            "La duración de coaliciones es simplificada y no modela negociación real.",
        ],
    }


def experiment_02():
    entities = read_csv(INPUT_ROOT / "exp-02" / "entities.csv")
    edges = read_csv(INPUT_ROOT / "exp-02" / "edges.csv")
    identifiers = [entity["entity_id"] for entity in entities]
    weighted_degree = {identifier: 0.0 for identifier in identifiers}
    sources_by_target = {identifier: set() for identifier in identifiers}
    yearly_weights = {}
    total_weight = 0.0
    for edge in edges:
        weight = float(edge["weight"])
        source = edge["source_id"]
        target = edge["target_id"]
        weighted_degree[source] += weight
        weighted_degree[target] += weight
        sources_by_target[target].add(source)
        yearly_weights[int(edge["year"])] = yearly_weights.get(int(edge["year"]), 0.0) + weight
        total_weight += weight
    centrality = sorted(
        [{"entity_id": identifier, "weighted_degree": round(weight, 3), "share_of_total_weight": round(weight / total_weight, 4)} for identifier, weight in weighted_degree.items()],
        key=lambda item: item["weighted_degree"],
        reverse=True,
    )[:5]
    yearly = sorted(yearly_weights)
    changes = []
    for previous, current in zip(yearly, yearly[1:]):
        previous_weight = yearly_weights[previous]
        current_weight = yearly_weights[current]
        change = (current_weight - previous_weight) / previous_weight * 100 if previous_weight else 0
        changes.append({"from_year": previous, "to_year": current, "change_percent": round(change, 3), "unusual": abs(change) > 50})
    documented = sum(bool(edge["evidence_id"]) for edge in edges)
    return {
        "id": "EXP-02",
        "synthetic": True,
        "not_empirical": True,
        "status": "synthetic_executed",
        "metrics": {
            "entities": len(entities),
            "edges": len(edges),
            "top_centrality": centrality,
            "top_actor_share_of_total_weight": round(max(weighted_degree.values()) / total_weight, 4),
            "max_distinct_sources_per_target": max(len(sources) for sources in sources_by_target.values()),
            "year_over_year_changes": changes,
            "documentary_reconstruction_coverage": round(documented / len(edges), 4),
        },
        "limitations": [
            "Red sintética; centralidad y concentración no declaran corrupción ni captura.",
            "No hay verificación jurídica de identidades, contratos o beneficiarios finales.",
        ],
    }


def experiment_03():
    rows = read_csv(INPUT_ROOT / "exp-03" / "macro.csv")
    series = []
    for row in rows:
        debt = float(row["debt_to_gdp"])
        rate = float(row["interest_rate"])
        revenue = float(row["tax_revenue_gdp"])
        spending = float(row["spending_gdp"])
        margin = revenue - spending
        series.append({
            "year": int(row["year"]),
            "debt_to_gdp": debt,
            "interest_cost_gdp": round(debt * rate / 100, 4),
            "fiscal_margin_gdp": round(margin, 4),
            "countercyclical_capacity_gdp": round(max(0, margin), 4),
            "growth": float(row["growth"]),
            "inflation": float(row["inflation"]),
            "public_investment_gdp": float(row["public_investment_gdp"]),
        })
    shock_years = []
    for index, row in enumerate(series):
        debt_increase = row["debt_to_gdp"] - series[index - 1]["debt_to_gdp"] if index else 0
        if row["growth"] < 0 or row["inflation"] > 10 or debt_increase > 10:
            shock_years.append(row["year"])
    recovery = []
    for shock_year in shock_years:
        index = next(index for index, row in enumerate(series) if row["year"] == shock_year)
        baseline_debt = series[index - 1]["debt_to_gdp"] if index else series[index]["debt_to_gdp"]
        recovered = next(
            (row for row in series[index + 1:] if row["debt_to_gdp"] <= baseline_debt + 2 and row["fiscal_margin_gdp"] >= 0),
            None,
        )
        recovery.append({
            "shock_year": shock_year,
            "recovery_year": recovered["year"] if recovered else None,
            "years_to_recovery": recovered["year"] - shock_year if recovered else None,
        })
    return {
        "id": "EXP-03",
        "synthetic": True,
        "not_empirical": True,
        "status": "synthetic_executed",
        "metrics": {
            "series": series,
            "max_debt_to_gdp": max(row["debt_to_gdp"] for row in series),
            "max_interest_cost_gdp": max(row["interest_cost_gdp"] for row in series),
            "min_fiscal_margin_gdp": min(row["fiscal_margin_gdp"] for row in series),
            "average_countercyclical_capacity_gdp": round(sum(row["countercyclical_capacity_gdp"] for row in series) / len(series), 4),
            "average_public_investment_gdp": round(sum(row["public_investment_gdp"] for row in series) / len(series), 4),
            "shock_years": shock_years,
            "recovery": recovery,
        },
        "limitations": [
            "Series macro sintéticas; no constituyen pronóstico ni evaluación de política fiscal real.",
            "La recuperación se define con una regla simplificada de deuda y margen fiscal.",
        ],
    }


def find_cycles(graph):
    cycles = set()

    def visit(node, path):
        if node in path:
            cycle = path[path.index(node):]
            cycles.add(tuple(sorted(cycle)))
            return
        for next_node in graph.get(node, []):
            visit(next_node, path + [node])

    for node in graph:
        visit(node, [])
    return [list(cycle) for cycle in sorted(cycles)]


def reaches(start, targets, graph):
    pending = [start]
    visited = set()
    while pending:
        node = pending.pop()
        if node in targets:
            return True
        if node in visited:
            continue
        visited.add(node)
        pending.extend(graph.get(node, []))
    return False


def experiment_04():
    machine = read_json(INPUT_ROOT / "exp-04" / "state_machine.json")
    sequence_data = read_json(INPUT_ROOT / "exp-04" / "event_sequences.json")
    transitions = machine["transitions"]
    transition_map = {}
    duplicates = []
    graph = {state: [] for state in machine["states"]}
    for transition in transitions:
        key = (transition["from"], transition["event"])
        if key in transition_map:
            duplicates.append({"from": key[0], "event": key[1]})
        transition_map[key] = transition["to"]
        graph[transition["from"]].append(transition["to"])
    sequence_results = []
    for sequence in sequence_data["sequences"]:
        state = sequence["initial_state"]
        path = [state]
        invalid = []
        for event in sequence["events"]:
            key = (state, event)
            if key not in transition_map:
                invalid.append({"state": state, "event": event})
                break
            state = transition_map[key]
            path.append(state)
        sequence_results.append({
            "id": sequence["id"],
            "final_state": state,
            "path": path,
            "invalid_transitions": invalid,
        })
    states_without_exit = [
        state for state in machine["states"]
        if not reaches(state, {"invested", "terminated"}, graph)
    ]
    return {
        "id": "EXP-04",
        "synthetic": True,
        "not_empirical": True,
        "status": "synthetic_executed",
        "metrics": {
            "sequences": sequence_results,
            "invalid_transition_count": sum(len(sequence["invalid_transitions"]) for sequence in sequence_results),
            "states_without_exit": states_without_exit,
            "cycles": find_cycles(graph),
            "duplicate_transitions": duplicates,
        },
        "limitations": [
            "Modelo formal sintético; la transición opaque_emergency es un caso negativo deliberado.",
            "No demuestra completitud de la arquitectura constitucional real.",
        ],
    }


def experiment_05():
    data = read_json(INPUT_ROOT / "exp-05" / "scenarios.json")
    results = []
    for scenario in data["scenarios"]:
        incident = scenario["incident_time"]
        detection = next((event["time"] for event in scenario["events"] if event["type"] == "detection"), None)
        restored = next((event["time"] for event in scenario["events"] if event["type"] == "service_restored"), None)
        results.append({
            "id": scenario["id"],
            "detection_time": detection - incident if detection is not None else None,
            "recovery_time": restored - incident if restored is not None else None,
            "evidence_integrity": round(scenario["records_intact"] / scenario["records_total"], 4),
            "services_available": round(scenario["services_available_end"] / scenario["services_total"], 4),
            "memory_loss": round(scenario["memory_lost"] / scenario["records_total"], 4),
        })
    return {
        "id": "EXP-05",
        "synthetic": True,
        "not_empirical": True,
        "status": "synthetic_executed",
        "metrics": {
            "scenarios": results,
            "average_detection_time": round(sum(item["detection_time"] for item in results if item["detection_time"] is not None) / len(results), 4),
            "average_recovery_time": round(sum(item["recovery_time"] for item in results if item["recovery_time"] is not None) / len(results), 4),
            "average_evidence_integrity": round(sum(item["evidence_integrity"] for item in results) / len(results), 4),
            "average_services_available": round(sum(item["services_available"] for item in results) / len(results), 4),
            "average_memory_loss": round(sum(item["memory_loss"] for item in results) / len(results), 4),
        },
        "limitations": [
            "Tiempos y escenarios sintéticos; no miden infraestructura estatal real.",
            "No hay telemetría ni pruebas de carga; los resultados son ilustrativos.",
        ],
    }


def main():
    reports = []
    errors = []
    for function in [experiment_01, experiment_02, experiment_03, experiment_04, experiment_05]:
        try:
            report = function()
        except Exception as error:
            errors.append(f"{function.__name__}: {type(error).__name__}: {error}")
            continue
        report = classify_experiment(report)
        write_json(REPORTS_DIR / f"{report['id']}.json", report)
        reports.append(report)

    summary_entries = []
    for report in reports:
        entry = {"id": report["id"], "status": report["status"], "metrics": report["metrics"]}
        for key in [
            "evidence_class", "evidence_type", "validation_state", "formal_status",
            "dataset_reproduced", "formal_verified", "operational_test_passed",
            "empirical_completed", "legal_review_signed",
        ]:
            entry[key] = report[key]
        summary_entries.append(entry)

    summary = {
        "synthetic": True,
        "not_empirical": True,
        "synthetic_experiments_executed": len(reports),
        "datasets_reproduced": sum(report["dataset_reproduced"] for report in reports),
        "formal_models_verified": sum(report["formal_verified"] for report in reports),
        "empirical_experiments_completed": sum(report["empirical_completed"] for report in reports),
        "operational_tests_passed": sum(report["operational_test_passed"] for report in reports),
        "legal_reviews_signed": sum(report["legal_review_signed"] for report in reports),
        "experiments": summary_entries,
        "limitations": [limitation for report in reports for limitation in report["limitations"]],
        "errors": errors,
    }
    write_json(REPORTS_DIR / "summary.json", summary)
    print(f"Experimentos sintéticos ejecutados: {len(reports)}/5.")
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
