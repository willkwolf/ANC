# Informe de seguridad ANC

- Documento: `ANC-ANTEPROYECTO-001`.
- Tipo de insumo: sintético.
- Estado: `failures_detected`.

## Métricas

| Métrica | Valor |
|---|---:|
| rules_total | 18 |
| ambiguity_count | 6 |
| single_points_of_failure | 1 |
| circular_dependencies | 0 |
| cross_incentives | 2 |
| memory_gaps | 3 |
| detection_coverage | 0.2722 |
| control_coverage | 0.4444 |
| memory_integrity | 0.8333 |
| capture_risk_score | 0.2203 |
| failures_count | 12 |

## Fallas y cadenas causales

| Falla | Tipo | Severidad | Cadena causal | Vector de mejora |
|---|---|---:|---|---|
| ambigua_A | regla_ambigua | 0.6 | regla_ambigua:A → concentracion_de_competencias → control_eludible → riesgo_de_captura | precisar competencia, alcance y responsabilidad |
| ambigua_C | regla_ambigua | 0.6 | regla_ambigua:C → concentracion_de_competencias → control_eludible → riesgo_de_captura | precisar competencia, alcance y responsabilidad |
| memoria_C | memoria_insuficiente | 0.5 | memoria_insuficiente:C → matriz_de_payoffs_desactualizada → decision_con_informacion_obsoleta → captura_no_detectada | garantizar memoria, copias y actualización de payoffs |
| ambigua_F | regla_ambigua | 0.6 | regla_ambigua:F → concentracion_de_competencias → control_eludible → riesgo_de_captura | precisar competencia, alcance y responsabilidad |
| ambigua_G | regla_ambigua | 0.8 | regla_ambigua:G → concentracion_de_competencias → control_eludible → riesgo_de_captura | precisar competencia, alcance y responsabilidad |
| ambigua_N | regla_ambigua | 0.6 | regla_ambigua:N → concentracion_de_competencias → control_eludible → riesgo_de_captura | precisar competencia, alcance y responsabilidad |
| memoria_N | memoria_insuficiente | 0.5 | memoria_insuficiente:N → matriz_de_payoffs_desactualizada → decision_con_informacion_obsoleta → captura_no_detectada | garantizar memoria, copias y actualización de payoffs |
| punto_unico_P | punto_unico_de_fallo | 0.5 | dependencia_unica:P → punto_unico_de_fallo → perdida_de_memoria → captura_no_detectada | separar administración y custodia; copias independientes |
| ambigua_Q | regla_ambigua | 0.6 | regla_ambigua:Q → concentracion_de_competencias → control_eludible → riesgo_de_captura | precisar competencia, alcance y responsabilidad |
| memoria_Q | memoria_insuficiente | 0.5 | memoria_insuficiente:Q → matriz_de_payoffs_desactualizada → decision_con_informacion_obsoleta → captura_no_detectada | garantizar memoria, copias y actualización de payoffs |
| incentivo_mayoria_C | incentivo_cruzado | 0.4 | incentivo_cruzado:mayoria:C → payoff_de_captura_superior_al_costo_de_deteccion → coalicion_de_captura | alinear incentivos y aumentar el costo de detección |
| incentivo_ejecutivo_N | incentivo_cruzado | 0.4 | incentivo_cruzado:ejecutivo:N → payoff_de_captura_superior_al_costo_de_deteccion → coalicion_de_captura | alinear incentivos y aumentar el costo de detección |

## Recomendaciones sobre el input ANC

| Hallazgo | Artículo/regla ANC | Problema | Mecanismo causal | Efectos no deseados | Corrección sugerida |
|---|---|---|---|---|---|
| ambigua_A | A — Separación de funciones ejecutivas | Ambigüedad sintética de 0.6 en A. | concentración de competencias → control eludible → riesgo de captura | riesgo de captura | Precisar competencia, alcance y responsabilidad y llevar rules[A].ambiguity por debajo de 0.5; esto elimina la falla. Campo JSON: `rules[A].ambiguity / modifications[rule_id=A].ambiguity_reduction`. |
| ambigua_C | C — Investidura y sustitución del Gobierno | Ambigüedad sintética de 0.6 en C. | concentración de competencias → control eludible → riesgo de captura | riesgo de captura | Precisar competencia, alcance y responsabilidad y llevar rules[C].ambiguity por debajo de 0.5; esto elimina la falla. Campo JSON: `rules[C].ambiguity / modifications[rule_id=C].ambiguity_reduction`. |
| memoria_C | C — Investidura y sustitución del Gobierno | Memoria requerida sin mejora suficiente en C. | matriz de payoffs desactualizada → decisión con información obsoleta → captura no detectada | captura no detectada | Agregar trazabilidad versionada y elevar o crear modifications[rule_id=C].memory_improvement a 0.5 o más; esto elimina la brecha. Campo JSON: `modifications[rule_id=C].memory_improvement`. |
| ambigua_F | F — Disciplina de bancadas con garantías | Ambigüedad sintética de 0.6 en F. | concentración de competencias → control eludible → riesgo de captura | riesgo de captura | Precisar competencia, alcance y responsabilidad y llevar rules[F].ambiguity por debajo de 0.5; esto elimina la falla. Campo JSON: `rules[F].ambiguity / modifications[rule_id=F].ambiguity_reduction`. |
| ambigua_G | G — Neutralidad constitucional del formato de listas | Ambigüedad sintética de 0.8 en G. | concentración de competencias → control eludible → riesgo de captura | riesgo de captura | Precisar competencia, alcance y responsabilidad y llevar rules[G].ambiguity por debajo de 0.5; esto elimina la falla. Campo JSON: `rules[G].ambiguity / modifications[rule_id=G].ambiguity_reduction`. |
| ambigua_N | N — Selección independiente de autoridades de control | Ambigüedad sintética de 0.6 en N. | concentración de competencias → control eludible → riesgo de captura | riesgo de captura | Precisar competencia, alcance y responsabilidad y llevar rules[N].ambiguity por debajo de 0.5; esto elimina la falla. Campo JSON: `rules[N].ambiguity / modifications[rule_id=N].ambiguity_reduction`. |
| memoria_N | N — Selección independiente de autoridades de control | Memoria requerida sin mejora suficiente en N. | matriz de payoffs desactualizada → decisión con información obsoleta → captura no detectada | captura no detectada | Agregar trazabilidad versionada y elevar o crear modifications[rule_id=N].memory_improvement a 0.5 o más; esto elimina la brecha. Campo JSON: `modifications[rule_id=N].memory_improvement`. |
| punto_unico_P | P — Interoperabilidad y soberanía digital | Punto único residual con severidad 0.5 en P. | punto único de fallo → pérdida de memoria → captura no detectada | captura no detectada | Separar administración y custodia, implementar copias independientes y llevar modifications[rule_id=P].single_point_of_failure_reduction a 1.0; el ajuste actual de 0.5 solo reduce la severidad. Campo JSON: `rules[P].single_point_of_failure / modifications[rule_id=P].single_point_of_failure_reduction`. |
| ambigua_Q | Q — Control de excepciones y seguridad | Ambigüedad sintética de 0.6 en Q. | concentración de competencias → control eludible → riesgo de captura | riesgo de captura | Precisar competencia, alcance y responsabilidad y llevar rules[Q].ambiguity por debajo de 0.5; esto elimina la falla. Campo JSON: `rules[Q].ambiguity / modifications[rule_id=Q].ambiguity_reduction`. |
| memoria_Q | Q — Control de excepciones y seguridad | Memoria requerida sin mejora suficiente en Q. | matriz de payoffs desactualizada → decisión con información obsoleta → captura no detectada | captura no detectada | Agregar trazabilidad versionada y elevar o crear modifications[rule_id=Q].memory_improvement a 0.5 o más; esto elimina la brecha. Campo JSON: `modifications[rule_id=Q].memory_improvement`. |
| incentivo_mayoria_C | C — Investidura y sustitución del Gobierno / actor mayoria | Payoff de captura superior al costo de detección para mayoria. | payoff de captura superior al costo de detección → coalición de captura | coalición de captura | Alinear el mecanismo de detección y ajustar justificadamente incentives[actor=mayoria,rule_id=C].detection_cost hasta capture_payoff <= detection_cost; no basta con cambiar el valor. Campo JSON: `incentives[actor=mayoria,rule_id=C].detection_cost`. |
| incentivo_ejecutivo_N | N — Selección independiente de autoridades de control / actor ejecutivo | Payoff de captura superior al costo de detección para ejecutivo. | payoff de captura superior al costo de detección → coalición de captura | coalición de captura | Alinear el mecanismo de detección y ajustar justificadamente incentives[actor=ejecutivo,rule_id=N].detection_cost hasta capture_payoff <= detection_cost; no basta con cambiar el valor. Campo JSON: `incentives[actor=ejecutivo,rule_id=N].detection_cost`. |

## Vectores de mejora

| Vector | Fallas abordadas | Efecto esperado |
|---|---|---|
| precisar competencia, alcance y responsabilidad | ambigua_A, ambigua_C, ambigua_F, ambigua_G, ambigua_N, ambigua_Q | reducir el riesgo de captura asociado a la falla |
| garantizar memoria, copias y actualización de payoffs | memoria_C, memoria_N, memoria_Q | reducir el riesgo de captura asociado a la falla |
| separar administración y custodia; copias independientes | punto_unico_P | reducir el riesgo de captura asociado a la falla |
| alinear incentivos y aumentar el costo de detección | incentivo_mayoria_C, incentivo_ejecutivo_N | reducir el riesgo de captura asociado a la falla |

## Secuencia de estrés

| Paso | Evento | Progreso de captura | Contenida |
|---:|---|---:|---|
| 1 | concentracion_de_competencias | 0.0551 | no |
| 2 | control_eludible | 0.1101 | no |
| 3 | ataque_a_memoria | 0.1652 | no |
| 4 | deteccion_y_contencion | 0.2203 | no |

## Limitaciones

- Evaluación basada en un documento sintético; no constituye evidencia empírica de captura real.
- El modelo secuencial es una aproximación defensiva y no modela operaciones de Estados reales.
- Los vectores de mejora son exploraciones, no recomendaciones jurídicas definitivas.
- Los valores de ambigüedad, memoria y payoffs son supuestos sintéticos para ejercitar el harness; no son mediciones del anteproyecto.
- El artículo P se modela con un punto único inicial como caso de estrés; MOD-P-01 representa la custodia distribuida prevista en el texto y solo reduce la severidad a 0.5.
- Las dependencias y los incentivos son hipotéticos y no describen operaciones de Estados reales.
