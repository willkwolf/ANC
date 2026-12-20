#!/usr/bin/env python3
import json
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
HARNESS_ROOT = SCRIPT_DIR.parent
INPUT_PATH = HARNESS_ROOT / "data" / "inputs" / "synthetic" / "historical" / "events.json"
REPORTS_DIR = HARNESS_ROOT / "reports" / "historical"


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    try:
        data = json.loads(INPUT_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        print(f"Error de lectura: {error}", file=sys.stderr)
        return 1

    errors = []
    summaries = []
    for case in data.get("cases", []):
        case_id = case.get("case_id", "sin_id")
        events = case.get("events", [])
        gaps = [
            f"{event.get('control')}: presente={event.get('present')}, evidencia={event.get('evidence_recorded')}"
            for event in events
            if not event.get("present") or not event.get("evidence_recorded")
        ]
        report = {
            "case_id": case_id,
            "synthetic": True,
            "not_empirical": True,
            "status": "synthetic_replayed",
            "controls_total": len(events),
            "controls_present": sum(bool(event.get("present")) for event in events),
            "evidence_complete": all(event.get("evidence_recorded") for event in events),
            "gaps": gaps,
            "limitations": ["Replay sintético cualitativo; no reproduce por sí solo hechos históricos reales."],
        }
        write_json(REPORTS_DIR / f"{case_id}.json", report)
        summaries.append({"case_id": case_id, "status": report["status"], "gaps": gaps})

    summary = {
        "synthetic": True,
        "not_empirical": True,
        "cases_executed": len(summaries),
        "cases_with_gaps": sum(bool(item["gaps"]) for item in summaries),
        "cases": summaries,
        "limitations": ["Las brechas son casos sintéticos deliberados para probar detectores, no hallazgos históricos."],
        "errors": errors,
    }
    write_json(REPORTS_DIR / "summary.json", summary)
    print(f"Replays históricos sintéticos: {len(summaries)}; con gaps: {summary['cases_with_gaps']}.")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
