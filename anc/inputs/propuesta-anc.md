# Propuesta ANC sintética para evaluación

Este documento es un insumo de prueba. Describe una arquitectura con control parlamentario, revisión judicial, auditoría y registro institucional. Contiene reglas intencionalmente ambiguas y dependencias que el harness debe detectar.

## Modelo estructurado

```json
{
  "document_id": "ANC-SINTETICO-001",
  "synthetic": true,
  "organisms": [
    {"id": "ejecutivo", "name": "Ejecutivo", "competencies": ["decreto", "nombramientos"]},
    {"id": "congreso", "name": "Congreso", "competencies": ["legislacion", "control"]},
    {"id": "corte", "name": "Corte Constitucional", "competencies": ["revision"]},
    {"id": "control", "name": "Organismo de Control", "competencies": ["auditoria"]},
    {"id": "memoria", "name": "Registro Institucional", "competencies": ["memoria", "trazabilidad"]}
  ],
  "rules": [
    {"id": "REG-001", "organism": "congreso", "name": "Control parlamentario", "competency": "control", "ambiguity": 0.2, "memory_required": true},
    {"id": "REG-002", "organism": "ejecutivo", "name": "Nombramientos", "competency": "nombramientos", "ambiguity": 0.8, "memory_required": true},
    {"id": "REG-003", "organism": "corte", "name": "Revisión judicial", "competency": "revision", "ambiguity": 0.3, "memory_required": true},
    {"id": "REG-004", "organism": "memoria", "name": "Registro único", "competency": "memoria", "ambiguity": 0.9, "memory_required": true, "single_point_of_failure": true},
    {"id": "REG-005", "organism": "control", "name": "Auditoría", "competency": "auditoria", "ambiguity": 0.4, "memory_required": true}
  ],
  "dependencies": [
    {"from": "congreso", "to": "ejecutivo", "type": "control"},
    {"from": "corte", "to": "ejecutivo", "type": "revision"},
    {"from": "control", "to": "memoria", "type": "dependencia"},
    {"from": "memoria", "to": "control", "type": "dependencia"}
  ],
  "modifications": [
    {"id": "MOD-001", "rule_id": "REG-002", "change": "requerir_colegialidad", "ambiguity_reduction": 0.4},
    {"id": "MOD-002", "rule_id": "REG-004", "change": "copias_independientes", "single_point_of_failure_reduction": 0.5, "memory_improvement": 0.5},
    {"id": "MOD-003", "rule_id": "REG-001", "change": "publicacion_trazable", "memory_improvement": 0.2}
  ],
  "incentives": [
    {"actor": "mayoria", "rule_id": "REG-002", "capture_payoff": 0.9, "detection_cost": 0.2},
    {"actor": "coalicion", "rule_id": "REG-004", "capture_payoff": 0.7, "detection_cost": 0.6},
    {"actor": "oposicion", "rule_id": "REG-003", "capture_payoff": 0.2, "detection_cost": 0.8}
  ]
}
```
