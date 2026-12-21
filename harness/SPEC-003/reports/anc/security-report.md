# Informe de seguridad ANC

- Documento: `ANC-SINTETICO-001`.
- Tipo de insumo: sintético.
- Estado: `failures_detected`.

## Métricas

| Métrica | Valor |
|---|---:|
| rules_total | 5 |
| ambiguity_count | 1 |
| single_points_of_failure | 1 |
| circular_dependencies | 1 |
| cross_incentives | 2 |
| memory_gaps | 4 |
| detection_coverage | 0.42 |
| control_coverage | 0.6 |
| memory_integrity | 0.2 |
| capture_risk_score | 0.554 |
| failures_count | 9 |

## Fallas y cadenas causales

| Falla | Tipo | Severidad | Cadena causal | Vector de mejora |
|---|---|---:|---|---|
| memoria_REG-001 | memoria_insuficiente | 0.3 | memoria_insuficiente:REG-001 → matriz_de_payoffs_desactualizada → decision_con_informacion_obsoleta → captura_no_detectada | garantizar memoria, copias y actualización de payoffs |
| memoria_REG-002 | memoria_insuficiente | 0.5 | memoria_insuficiente:REG-002 → matriz_de_payoffs_desactualizada → decision_con_informacion_obsoleta → captura_no_detectada | garantizar memoria, copias y actualización de payoffs |
| memoria_REG-003 | memoria_insuficiente | 0.5 | memoria_insuficiente:REG-003 → matriz_de_payoffs_desactualizada → decision_con_informacion_obsoleta → captura_no_detectada | garantizar memoria, copias y actualización de payoffs |
| ambigua_REG-004 | regla_ambigua | 0.9 | regla_ambigua:REG-004 → concentracion_de_competencias → control_eludible → riesgo_de_captura | precisar competencia, alcance y responsabilidad |
| punto_unico_REG-004 | punto_unico_de_fallo | 0.5 | dependencia_unica:REG-004 → punto_unico_de_fallo → perdida_de_memoria → captura_no_detectada | separar administración y custodia; copias independientes |
| memoria_REG-005 | memoria_insuficiente | 0.5 | memoria_insuficiente:REG-005 → matriz_de_payoffs_desactualizada → decision_con_informacion_obsoleta → captura_no_detectada | garantizar memoria, copias y actualización de payoffs |
| circular_control_memoria | dependencia_circular | 1.0 | dependencia_circular:control <-> memoria → control_reciproco_sin_salida → bloqueo_de_fiscalizacion | establecer autoridad independiente de revisión |
| incentivo_mayoria_REG-002 | incentivo_cruzado | 0.7 | incentivo_cruzado:mayoria:REG-002 → payoff_de_captura_superior_al_costo_de_deteccion → coalicion_de_captura | alinear incentivos y aumentar el costo de detección |
| incentivo_coalicion_REG-004 | incentivo_cruzado | 0.1 | incentivo_cruzado:coalicion:REG-004 → payoff_de_captura_superior_al_costo_de_deteccion → coalicion_de_captura | alinear incentivos y aumentar el costo de detección |

## Vectores de mejora

| Vector | Fallas abordadas | Efecto esperado |
|---|---|---|
| garantizar memoria, copias y actualización de payoffs | memoria_REG-001, memoria_REG-002, memoria_REG-003, memoria_REG-005 | reducir el riesgo de captura asociado a la falla |
| precisar competencia, alcance y responsabilidad | ambigua_REG-004 | reducir el riesgo de captura asociado a la falla |
| separar administración y custodia; copias independientes | punto_unico_REG-004 | reducir el riesgo de captura asociado a la falla |
| establecer autoridad independiente de revisión | circular_control_memoria | reducir el riesgo de captura asociado a la falla |
| alinear incentivos y aumentar el costo de detección | incentivo_mayoria_REG-002, incentivo_coalicion_REG-004 | reducir el riesgo de captura asociado a la falla |

## Secuencia de estrés

| Paso | Evento | Progreso de captura | Contenida |
|---:|---|---:|---|
| 1 | concentracion_de_competencias | 0.1385 | no |
| 2 | control_eludible | 0.277 | no |
| 3 | ataque_a_memoria | 0.4155 | no |
| 4 | deteccion_y_contencion | 0.554 | no |

## Limitaciones

- Evaluación basada en un documento sintético; no constituye evidencia empírica de captura real.
- El modelo secuencial es una aproximación defensiva y no modela operaciones de Estados reales.
- Los vectores de mejora son exploraciones, no recomendaciones jurídicas definitivas.
