#!/usr/bin/env python3
import json
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
HARNESS_ROOT = SCRIPT_DIR.parent
INPUT_PATH = HARNESS_ROOT / "data" / "inputs" / "historical" / "source-register.json"
REPORTS_DIR = HARNESS_ROOT / "reports" / "historical"
REQUIRED_FIELDS = {
    "case_id",
    "event",
    "period",
    "observation",
    "evidence_class",
    "verification_status",
    "source_refs",
    "replay_status",
    "limitations",
}
EVIDENCE_CLASSES = {"SYN", "DOC", "HIS", "EMP", "MOD", "LEG", "INF"}


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    try:
        register = json.loads(INPUT_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        print(f"Error de lectura del registro histórico: {error}", file=sys.stderr)
        return 1
    errors = []
    events = []
    identifiers = set()
    for index, event in enumerate(register.get("events", [])):
        case_id = event.get("case_id", f"indice_{index}")
        missing = REQUIRED_FIELDS - event.keys()
        if missing:
            errors.append(f"{case_id}: faltan campos {sorted(missing)}.")
        if case_id in identifiers:
            errors.append(f"{case_id}: caso duplicado en el registro documental.")
        identifiers.add(case_id)
        if event.get("evidence_class") not in EVIDENCE_CLASSES:
            errors.append(f"{case_id}: clase de evidencia inválida.")
        if event.get("replay_status") != "not_executed":
            errors.append(f"{case_id}: el registro documental no puede marcar un replay como ejecutado.")
        if not event.get("source_refs"):
            errors.append(f"{case_id}: faltan fuentes.")
        if not event.get("limitations"):
            errors.append(f"{case_id}: faltan limitaciones.")
        events.append(event)
    verification_counts = {}
    for event in events:
        status = event.get("verification_status", "unknown")
        verification_counts[status] = verification_counts.get(status, 0) + 1
    summary = {
        "status": "SOURCE_REGISTER_ONLY" if not errors else "INVALID",
        "documents_indexed": len(events),
        "cases_executed": 0,
        "replays_executed": 0,
        "verification_counts": verification_counts,
        "events": events,
        "errors": errors,
        "notice": "Este registro no ejecuta replays históricos ni demuestra contrafactuales. Los casos HT permanecen not_executed hasta tener evidencia de ejecución completa.",
    }
    write_json(REPORTS_DIR / "documentary-summary.json", summary)
    lines = [
        "# Registro documental histórico SPEC-003",
        "",
        "> ADVERTENCIA: registro de fuentes, no replay histórico ni validación causal o jurídica.",
        "",
        f"- Documentos indexados: **{len(events)}**.",
        f"- Replays ejecutados: **0**.",
        "",
        "| Caso | Evento | Verificación | Replay | Limitaciones principales |",
        "|---|---|---|---|---|",
    ]
    for event in events:
        limitations = "; ".join(event.get("limitations", []))
        lines.append(
            f"| {event.get('case_id')} | {event.get('event')} | {event.get('verification_status')} | "
            f"{event.get('replay_status')} | {limitations.replace('|', '\\|')} |"
        )
    lines.extend(["", "## Fuentes", ""])
    for event in events:
        lines.append(f"### {event.get('case_id')} — {event.get('event')}")
        lines.append("")
        lines.append(event.get("observation", ""))
        lines.append("")
        for source in event.get("source_refs", []):
            lines.append(f"- [{source.get('title')}]({source.get('url')}) — {source.get('publisher')}")
        lines.append("")
    lines.extend(["## Errores", ""])
    lines.extend(f"- {error}" for error in errors) if errors else lines.append("- Ninguno.")
    lines.extend([
        "",
        "## Reproducción",
        "",
        "```bash",
        "python3 -B harness/SPEC-003/scripts/run_historical_documents.py",
        "```",
        "",
    ])
    (REPORTS_DIR / "documentary-report.md").write_text("\n".join(lines), encoding="utf-8")
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    print(f"Registro documental: {len(events)} eventos; replays ejecutados=0.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
