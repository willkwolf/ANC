#!/usr/bin/env python3
import csv
import json
import random
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
HARNESS_ROOT = SCRIPT_DIR.parent
SYNTHETIC_ROOT = HARNESS_ROOT / "data" / "inputs" / "synthetic"
GAME_ROOT = HARNESS_ROOT / "game"
SEED = 20261220


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_csv(path, fieldnames, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def generate_elections():
    distributions = {
        2002: [45, 25, 15, 10, 5],
        2006: [38, 27, 18, 11, 6],
        2010: [30, 25, 20, 15, 10],
        2014: [42, 23, 16, 12, 7],
        2018: [33, 26, 19, 13, 9],
        2022: [28, 24, 20, 16, 12],
    }
    parties = ["partido_a", "partido_b", "partido_c", "partido_d", "partido_e"]
    election_rows = []
    coalition_rows = []
    for year, seats in distributions.items():
        assert sum(seats) == 100
        for party, seat_count in zip(parties, seats):
            election_rows.append({
                "year": year,
                "party": party,
                "seats": seat_count,
                "vote_share": round(seat_count / 100, 4),
            })
        ranked = sorted(zip(parties, seats), key=lambda item: item[1], reverse=True)
        coalition_parties = []
        coalition_seats = 0
        for party, seat_count in ranked:
            coalition_parties.append(party)
            coalition_seats += seat_count
            if coalition_seats >= 51:
                break
        coalition_rows.append({
            "year": year,
            "coalition_id": f"coalicion_sintetica_{year}",
            "parties": ";".join(coalition_parties),
            "seats": coalition_seats,
            "duration_years": 2 if year == 2002 else 4,
        })
    write_csv(SYNTHETIC_ROOT / "exp-01" / "elections.csv", ["year", "party", "seats", "vote_share"], election_rows)
    write_csv(SYNTHETIC_ROOT / "exp-01" / "coalitions.csv", ["year", "coalition_id", "parties", "seats", "duration_years"], coalition_rows)


def generate_network():
    rng = random.Random(SEED + 1)
    entity_types = ["politician", "official", "contractor", "intermediary"]
    entities = [
        {
            "entity_id": f"actor_s{index:02d}",
            "type": entity_types[(index - 1) % len(entity_types)],
            "name": f"Actor sintético {index:02d}",
        }
        for index in range(1, 13)
    ]
    identifiers = [entity["entity_id"] for entity in entities]
    relations = ["nombramiento", "contrato", "financiamiento", "intermediacion", "conflicto_interes"]
    edges = []
    for index in range(72):
        source = "actor_s01" if index % 3 == 0 else rng.choice(identifiers)
        target = rng.choice(identifiers)
        while target == source:
            target = rng.choice(identifiers)
        edges.append({
            "year": 2020 + index % 4,
            "source_id": source,
            "target_id": target,
            "relation": rng.choice(relations),
            "weight": round(rng.uniform(1, 10), 2),
            "evidence_id": "" if index % 10 == 0 else f"ev_sintetico_{index:03d}",
        })
    write_csv(SYNTHETIC_ROOT / "exp-02" / "entities.csv", ["entity_id", "type", "name"], entities)
    write_csv(SYNTHETIC_ROOT / "exp-02" / "edges.csv", ["year", "source_id", "target_id", "relation", "weight", "evidence_id"], edges)


def generate_macro():
    rng = random.Random(SEED + 2)
    rows = []
    for year in range(2000, 2026):
        t = year - 2000
        if year in [2008, 2009]:
            shock = 12
        elif year == 2010:
            shock = 6
        elif year == 2020:
            shock = 18
        elif year in [2021, 2022]:
            shock = 10
        elif year == 2023:
            shock = 4
        else:
            shock = 0
        rows.append({
            "year": year,
            "debt_to_gdp": round(45 + 0.65 * t + shock + rng.uniform(-2, 2), 3),
            "tax_revenue_gdp": round(18 + 0.08 * t + rng.uniform(-1, 1), 3),
            "interest_rate": round(5 + rng.uniform(-1, 1) + (3 if year in [2008, 2009, 2022] else 0), 3),
            "growth": round(3 + rng.uniform(-1, 1) - (4 if shock else 0), 3),
            "inflation": round(3 + rng.uniform(-1, 1) + (5 if year in [2021, 2022] else 0), 3),
            "exchange_rate": round(3000 + 40 * t + shock * 20 + rng.uniform(-100, 100), 3),
            "public_investment_gdp": round(3 + 0.02 * t + rng.uniform(-0.5, 0.5), 3),
            "spending_gdp": round(20 + 0.1 * t + rng.uniform(-1, 1) + (2 if shock else 0), 3),
        })
    write_csv(
        SYNTHETIC_ROOT / "exp-03" / "macro.csv",
        ["year", "debt_to_gdp", "tax_revenue_gdp", "interest_rate", "growth", "inflation", "exchange_rate", "public_investment_gdp", "spending_gdp"],
        rows,
    )


def generate_state_machine():
    states = ["invested", "confidence_lost", "constructive_no_confidence", "provisional", "emergency_declared", "judicial_review", "emergency_ended", "opaque_emergency", "terminated"]
    transitions = [
        {"from": "invested", "event": "loss_of_confidence", "to": "confidence_lost"},
        {"from": "confidence_lost", "event": "constructive_no_confidence", "to": "constructive_no_confidence"},
        {"from": "confidence_lost", "event": "investiture_failed", "to": "provisional"},
        {"from": "constructive_no_confidence", "event": "successor_invested", "to": "invested"},
        {"from": "provisional", "event": "government_invested", "to": "invested"},
        {"from": "provisional", "event": "early_election", "to": "terminated"},
        {"from": "confidence_lost", "event": "early_election", "to": "terminated"},
        {"from": "invested", "event": "emergency_declared", "to": "emergency_declared"},
        {"from": "emergency_declared", "event": "judicial_review", "to": "judicial_review"},
        {"from": "judicial_review", "event": "emergency_confirmed", "to": "emergency_declared"},
        {"from": "judicial_review", "event": "emergency_revoked", "to": "emergency_ended"},
        {"from": "emergency_declared", "event": "emergency_ended", "to": "emergency_ended"},
        {"from": "emergency_ended", "event": "ordinary_competences_restored", "to": "invested"},
        {"from": "invested", "event": "term_ended", "to": "terminated"},
        {"from": "emergency_declared", "event": "opaque_classification", "to": "opaque_emergency"},
        {"from": "opaque_emergency", "event": "remain_opaque", "to": "opaque_emergency"},
    ]
    write_json(SYNTHETIC_ROOT / "exp-04" / "state_machine.json", {
        "synthetic": True,
        "not_empirical": True,
        "intentional_negative_test": True,
        "states": states,
        "transitions": transitions,
        "limitations": ["Modelo formal sintético; la transición opaque_emergency es un caso negativo deliberado para probar detectores."],
    })
    sequences = [
        {"id": "valid_coalition", "initial_state": "invested", "events": ["loss_of_confidence", "constructive_no_confidence", "successor_invested"]},
        {"id": "valid_emergency", "initial_state": "invested", "events": ["emergency_declared", "judicial_review", "emergency_revoked", "ordinary_competences_restored"]},
        {"id": "invalid_transition", "initial_state": "invested", "events": ["emergency_ended"]},
        {"id": "intentional_no_exit", "initial_state": "invested", "events": ["emergency_declared", "opaque_classification", "remain_opaque"]},
    ]
    write_json(SYNTHETIC_ROOT / "exp-04" / "event_sequences.json", {"synthetic": True, "sequences": sequences})


def generate_continuity():
    scenarios = [
        {
            "id": "provider_loss",
            "incident_time": 0,
            "records_total": 100,
            "records_intact": 95,
            "services_total": 10,
            "services_available_end": 9,
            "memory_lost": 5,
            "events": [{"type": "detection", "time": 2}, {"type": "alternative_activated", "time": 5}, {"type": "service_restored", "time": 8}],
        },
        {
            "id": "credential_compromise",
            "incident_time": 0,
            "records_total": 100,
            "records_intact": 98,
            "services_total": 10,
            "services_available_end": 10,
            "memory_lost": 2,
            "events": [{"type": "detection", "time": 1}, {"type": "credentials_rotated", "time": 4}, {"type": "service_restored", "time": 6}],
        },
        {
            "id": "mass_staff_change",
            "incident_time": 0,
            "records_total": 100,
            "records_intact": 80,
            "services_total": 10,
            "services_available_end": 8,
            "memory_lost": 20,
            "events": [{"type": "detection", "time": 3}, {"type": "handover_complete", "time": 10}, {"type": "service_restored", "time": 12}],
        },
    ]
    write_json(SYNTHETIC_ROOT / "exp-05" / "scenarios.json", {"synthetic": True, "not_empirical": True, "scenarios": scenarios})


def generate_historical():
    cases = [
        {
            "case_id": "HT-01",
            "events": [
                {"control": "emergencia_declarada", "present": True, "evidence_recorded": True},
                {"control": "caducidad_de_facultades", "present": False, "evidence_recorded": True},
                {"control": "revision_judicial", "present": True, "evidence_recorded": True},
                {"control": "trazabilidad", "present": True, "evidence_recorded": True},
            ],
        },
        {
            "case_id": "HT-02",
            "events": [
                {"control": "continuidad_parlamentaria", "present": False, "evidence_recorded": True},
                {"control": "control_plural_inteligencia", "present": True, "evidence_recorded": True},
                {"control": "auditoria_presupuestaria", "present": False, "evidence_recorded": False},
                {"control": "servicio_civil", "present": True, "evidence_recorded": True},
            ],
        },
        {
            "case_id": "HT-03",
            "events": [
                {"control": "derechos_oposicion", "present": True, "evidence_recorded": True},
                {"control": "deliberacion_reforzada", "present": False, "evidence_recorded": True},
                {"control": "nombramientos_escalonados", "present": True, "evidence_recorded": True},
                {"control": "conflictos_publicos", "present": True, "evidence_recorded": True},
            ],
        },
        {
            "case_id": "HT-04",
            "events": [
                {"control": "salvaguardas_procedimentales", "present": False, "evidence_recorded": True},
                {"control": "revision_judicial", "present": True, "evidence_recorded": True},
                {"control": "control_de_agenda", "present": False, "evidence_recorded": True},
                {"control": "acceso_informacion", "present": True, "evidence_recorded": True},
            ],
        },
        {
            "case_id": "HT-05",
            "events": [
                {"control": "continuidad_ejecutiva", "present": True, "evidence_recorded": True},
                {"control": "acuerdo_de_alternativa", "present": False, "evidence_recorded": True},
                {"control": "no_vacancia_automatica", "present": True, "evidence_recorded": True},
                {"control": "resolucion_fragmentacion", "present": False, "evidence_recorded": False},
            ],
        },
    ]
    write_json(SYNTHETIC_ROOT / "historical" / "events.json", {"synthetic": True, "not_empirical": True, "cases": cases})


def generate_games():
    case_ids = [f"ST-{index:02d}" for index in range(1, 9)] + [f"MX-{index:02d}" for index in range(1, 5)]
    registry_cases = []
    for case_id in case_ids:
        model = {
            "case_id": case_id,
            "synthetic": True,
            "not_empirical": True,
            "description": f"Modelo sintético ilustrativo para {case_id}; no representa preferencias reales.",
            "players": ["actor", "opponent"],
            "actions": [["capturar", "respetar"], ["cooperar", "fiscalizar"]],
            "payoffs": {
                "baseline": {
                    "actor": [[5, 4], [2, 3]],
                    "opponent": [[1, 2], [3, 2]],
                },
                "reform": {
                    "actor": [[2, 0], [3, 4]],
                    "opponent": [[2, 1], [2, 3]],
                },
            },
            "strategy_profiles": {
                "capture": [{"type": "pure", "action": "capturar"}, {"type": "pure", "action": "cooperar"}],
                "controls": [{"type": "pure", "action": "respetar"}, {"type": "pure", "action": "fiscalizar"}],
                "mixed": [{"type": "mixed", "probs": [0.5, 0.5]}, {"type": "mixed", "probs": [0.5, 0.5]}],
            },
            "limitations": [
                "Payoffs sintéticos ilustrativos; no estiman preferencias reales.",
                "Modelo normal-forma de dos jugadores; no representa toda la complejidad institucional.",
            ],
        }
        relative = f"models/{case_id}.json"
        write_json(GAME_ROOT / relative, model)
        registry_cases.append({"case_id": case_id, "path": relative})
    write_json(GAME_ROOT / "registry.json", {"synthetic": True, "cases": registry_cases})


def main():
    generate_elections()
    generate_network()
    generate_macro()
    generate_state_machine()
    generate_continuity()
    generate_historical()
    generate_games()
    print(f"Datos sintéticos generados en {SYNTHETIC_ROOT}")
    print(f"Modelos de juego generados en {GAME_ROOT / 'models'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
