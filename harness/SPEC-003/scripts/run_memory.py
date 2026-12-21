#!/usr/bin/env python3
import json
import sys
from collections import Counter
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
HARNESS_ROOT = SCRIPT_DIR.parent
INPUT_ROOT = HARNESS_ROOT / "data" / "inputs" / "synthetic" / "memory"
REPORTS_DIR = HARNESS_ROOT / "reports" / "memory"


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def unique(values):
    return list(dict.fromkeys(values))


def average(values):
    return round(sum(values) / len(values), 4) if values else None


def main():
    try:
        scenario_data = load_json(INPUT_ROOT / "scenarios.json")
        actor_data = load_json(INPUT_ROOT / "actors.json")
        national = load_json(INPUT_ROOT / "history" / "national_synthetic.json")
        international = load_json(INPUT_ROOT / "history" / "international_synthetic.json")
    except (OSError, json.JSONDecodeError) as error:
        print(f"Error de lectura: {error}", file=sys.stderr)
        return 1

    errors = []
    results = []
    limitations = []
    for scenario in scenario_data.get("scenarios", []):
        scenario_id = scenario.get("id", "sin_id")
        try:
            changes = scenario.get("changes", [])
            total = len(changes)
            traced = [
                change for change in changes
                if all(change.get(field) not in [None, ""] for field in ["timestamp", "actor", "source", "evidence_id"])
            ]
            attributed = [change for change in changes if change.get("actor") and change.get("source")]
            memory_integrity = scenario["memory_records_intact"] / scenario["memory_records_total"] if scenario["memory_records_total"] else 0
            update_success = (
                scenario["payoff_updates_successful"] / scenario["payoff_updates_required"]
                if scenario["payoff_updates_required"] else 0
            )
            changes_by_id = {change["change_id"]: change for change in changes}
            detection_times = []
            for detection in scenario.get("detections", []):
                change = changes_by_id.get(detection.get("change_id"))
                if change is None:
                    errors.append(f"{scenario_id}: detección para cambio inexistente {detection.get('change_id')}.")
                    continue
                detection_times.append(detection["timestamp"] - change["timestamp"])
            trace_coverage = len(traced) / total if total else 0
            if memory_integrity >= 0.8 and update_success >= 0.8:
                actual_payoff = scenario["payoffs"]["with_memory"]
            else:
                actual_payoff = scenario["payoffs"]["without_memory"]
            metrics = {
                "changes_total": total,
                "trace_coverage": round(trace_coverage, 4),
                "attribution_coverage": round(len(attributed) / total, 4) if total else 0,
                "memory_integrity": round(memory_integrity, 4),
                "payoff_update_success": round(update_success, 4),
                "average_detection_time": average(detection_times),
                "undetected_changes": total - len(detection_times),
                "narrative_volume_total": sum(change.get("narrative_volume", 0) for change in changes),
                "trace_dilution": round(1 - trace_coverage, 4),
                "actual_payoff": actual_payoff,
                "payoff_loss": round(scenario["payoffs"]["optimal"] - actual_payoff, 4),
            }
        except (KeyError, TypeError, ValueError, ZeroDivisionError) as error:
            errors.append(f"{scenario_id}: {type(error).__name__}: {error}")
            continue

        report = {
            "id": scenario_id,
            "synthetic": True,
            "not_empirical": True,
            "status": "synthetic_executed",
            "metrics": metrics,
            "limitations": scenario.get("limitations", []) + [
                "El umbral de memoria y actualización de payoffs es una regla sintética, no una ley institucional."
            ],
        }
        write_json(REPORTS_DIR / f"{scenario_id}.json", report)
        results.append({"id": scenario_id, "status": report["status"], "metrics": metrics})
        limitations.extend(report["limitations"])

    history_summary = {
        "national_events": len(national.get("events", [])),
        "international_events": len(international.get("events", [])),
        "memory_impact_counts": dict(Counter(
            event.get("memory_impact", "sin_dato")
            for event in national.get("events", []) + international.get("events", [])
        )),
    }
    actor_summary = {
        "fictional_actor_count": len(actor_data.get("actors", [])),
        "max_narrative_pressure": max(
            (actor.get("capabilities", {}).get("narrative_pressure", 0) for actor in actor_data.get("actors", [])),
            default=0,
        ),
        "max_memory_attack": max(
            (actor.get("capabilities", {}).get("memory_attack", 0) for actor in actor_data.get("actors", [])),
            default=0,
        ),
    }
    summary = {
        "synthetic": True,
        "not_empirical": True,
        "scenarios_executed": len(results),
        "scenarios": results,
        "history": history_summary,
        "fictional_actors": actor_summary,
        "limitations": unique(limitations + [
            "Los actores son ficticios; no se modelan capacidades operativas de Estados reales.",
            "La historia nacional e internacional es sintética y abstracta, no evidencia histórica real.",
        ]),
        "errors": errors,
    }
    write_json(REPORTS_DIR / "summary.json", summary)
    print(f"Escenarios de memoria sintética ejecutados: {len(results)}/{len(scenario_data.get('scenarios', []))}.")
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
