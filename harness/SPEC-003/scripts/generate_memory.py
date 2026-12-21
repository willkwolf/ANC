#!/usr/bin/env python3
import json
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
HARNESS_ROOT = SCRIPT_DIR.parent
ROOT = HARNESS_ROOT / "data" / "inputs" / "synthetic" / "memory"


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def change(change_id, timestamp, actor, source, evidence_id, narrative_volume, matrix_version):
    return {
        "change_id": change_id,
        "timestamp": timestamp,
        "actor": actor,
        "source": source,
        "evidence_id": evidence_id,
        "narrative_volume": narrative_volume,
        "payoff_matrix_version": matrix_version,
    }


def scenario(identifier, description, changes, detections, memory_intact, memory_total, updates_required, updates_successful, payoffs, actors):
    return {
        "id": identifier,
        "synthetic": True,
        "not_empirical": True,
        "description": description,
        "actors": actors,
        "changes": changes,
        "detections": detections,
        "memory_records_intact": memory_intact,
        "memory_records_total": memory_total,
        "payoff_updates_required": updates_required,
        "payoff_updates_successful": updates_successful,
        "payoffs": payoffs,
        "limitations": ["Escenario sintético defensivo; no representa a Estados ni operaciones reales."],
    }


def main():
    actors = [
        {
            "id": "actor_externo_A",
            "type": "fictional_geopolitical_actor",
            "capabilities": {"narrative_pressure": 0.8, "memory_attack": 0.7, "influence_reach": 0.6},
        },
        {
            "id": "actor_externo_B",
            "type": "fictional_geopolitical_actor",
            "capabilities": {"narrative_pressure": 0.6, "memory_attack": 0.5, "influence_reach": 0.4},
        },
        {
            "id": "actor_externo_C",
            "type": "fictional_geopolitical_actor",
            "capabilities": {"narrative_pressure": 0.4, "memory_attack": 0.3, "influence_reach": 0.3},
        },
    ]
    write_json(ROOT / "actors.json", {
        "synthetic": True,
        "not_empirical": True,
        "actors": actors,
        "limitations": ["Actores ficticios abstractos; no representan Estados reales ni capacidades operativas."],
    })

    state_actor = [{"id": "estado_ficticio", "role": "instancia_estatal"}]
    scenarios = [
        scenario(
            "memoria_intacta",
            "Memoria completa, trazabilidad y actualización de payoffs.",
            [
                change("c01", 1, "estado_ficticio", "registro_01", "ev_01", 1, 1),
                change("c02", 2, "estado_ficticio", "registro_02", "ev_02", 1, 1),
                change("c03", 3, "estado_ficticio", "registro_03", "ev_03", 2, 2),
                change("c04", 4, "estado_ficticio", "registro_04", "ev_04", 1, 2),
                change("c05", 5, "estado_ficticio", "registro_05", "ev_05", 1, 2),
                change("c06", 6, "estado_ficticio", "registro_06", "ev_06", 1, 2),
            ],
            [{"change_id": f"c{index:02d}", "timestamp": index + 1} for index in range(1, 7)],
            10,
            10,
            4,
            4,
            {"optimal": 10, "with_memory": 10, "without_memory": 6},
            state_actor,
        ),
        scenario(
            "memoria_degradada",
            "Memoria parcial con brechas de evidencia y actualización lenta.",
            [
                change("c01", 1, "estado_ficticio", "registro_01", "ev_01", 2, 1),
                change("c02", 2, "estado_ficticio", "registro_02", "ev_02", 2, 1),
                change("c03", 3, "estado_ficticio", "registro_03", "", 4, 2),
                change("c04", 4, "estado_ficticio", "registro_04", "ev_04", 3, 2),
                change("c05", 5, "estado_ficticio", "", "", 5, 2),
                change("c06", 6, "estado_ficticio", "registro_06", "ev_06", 2, 2),
            ],
            [{"change_id": "c01", "timestamp": 3}, {"change_id": "c02", "timestamp": 4}, {"change_id": "c04", "timestamp": 6}],
            6,
            10,
            4,
            2,
            {"optimal": 10, "with_memory": 9, "without_memory": 5},
            state_actor,
        ),
        scenario(
            "narrative_flooding",
            "Volumen narrativo alto que reduce la trazabilidad y retrasa la detección.",
            [
                change("c01", 1, "actor_externo_A", "fuente_A", "ev_A1", 20, 1),
                change("c02", 2, "actor_externo_A", "fuente_A", "", 35, 1),
                change("c03", 3, "actor_externo_B", "fuente_B", "ev_B1", 30, 2),
                change("c04", 4, "actor_externo_B", "", "", 40, 2),
                change("c05", 5, "actor_externo_C", "fuente_C", "ev_C1", 25, 2),
                change("c06", 6, "actor_externo_C", "fuente_C", "", 45, 2),
                change("c07", 7, "actor_externo_A", "fuente_A", "ev_A2", 50, 2),
                change("c08", 8, "actor_externo_B", "fuente_B", "", 55, 2),
            ],
            [{"change_id": "c01", "timestamp": 5}],
            4,
            10,
            4,
            1,
            {"optimal": 10, "with_memory": 8, "without_memory": 3},
            state_actor,
        ),
        scenario(
            "memoria_cero",
            "Sin memoria institucional: los agentes no pueden actualizar la matriz de payoffs.",
            [
                change("c01", 1, "estado_ficticio", "", "", 1, 1),
                change("c02", 2, "estado_ficticio", "", "", 1, 1),
                change("c03", 3, "estado_ficticio", "", "", 2, 2),
                change("c04", 4, "estado_ficticio", "", "", 2, 2),
            ],
            [],
            0,
            10,
            4,
            0,
            {"optimal": 10, "with_memory": 7, "without_memory": 2},
            state_actor,
        ),
    ]
    write_json(ROOT / "scenarios.json", {"synthetic": True, "not_empirical": True, "scenarios": scenarios})

    national = [
        {"event_id": "nac_01", "context": "nacional_sintetico", "event_type": "reforma_institucional", "memory_impact": "alta", "trace_requirement": "actor,fecha,fuente,evidencia"},
        {"event_id": "nac_02", "context": "nacional_sintetico", "event_type": "crisis_presupuestaria", "memory_impact": "media", "trace_requirement": "actor,fecha,fuente,evidencia"},
        {"event_id": "nac_03", "context": "nacional_sintetico", "event_type": "cambio_de_gobernanza", "memory_impact": "alta", "trace_requirement": "actor,fecha,fuente,evidencia"},
    ]
    international = [
        {"event_id": "int_01", "context": "internacional_sintetico", "event_type": "shock_externo", "memory_impact": "media", "trace_requirement": "actor,fecha,fuente,evidencia"},
        {"event_id": "int_02", "context": "internacional_sintetico", "event_type": "presion_narrativa", "memory_impact": "alta", "trace_requirement": "actor,fecha,fuente,evidencia"},
        {"event_id": "int_03", "context": "internacional_sintetico", "event_type": "interrupcion_proveedor", "memory_impact": "alta", "trace_requirement": "actor,fecha,fuente,evidencia"},
    ]
    write_json(ROOT / "history" / "national_synthetic.json", {"synthetic": True, "not_empirical": True, "events": national})
    write_json(ROOT / "history" / "international_synthetic.json", {"synthetic": True, "not_empirical": True, "events": international})
    print(f"Datasets de memoria sintética generados en {ROOT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
