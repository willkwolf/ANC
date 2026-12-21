# Informe sintético SPEC-003

> ADVERTENCIA: todos los datasets, replays, modelos de juego y evaluaciones ANC de esta versión son sintéticos. Los resultados demuestran ejecución del pipeline, no evidencia empírica ni causal.

## Resumen estructural

- Estado: `valid`.
- Casos indexados: 17.
- Casos ejecutados: 0.
- Experimentos empíricos pendientes: 5.

## Replays históricos sintéticos

| Caso | Estado | Brechas sintéticas |
|---|---|---|
| HT-01 | synthetic_replayed | caducidad_de_facultades: presente=False, evidencia=True |
| HT-02 | synthetic_replayed | continuidad_parlamentaria: presente=False, evidencia=True; auditoria_presupuestaria: presente=False, evidencia=False |
| HT-03 | synthetic_replayed | deliberacion_reforzada: presente=False, evidencia=True |
| HT-04 | synthetic_replayed | salvaguardas_procedimentales: presente=False, evidencia=True; control_de_agenda: presente=False, evidencia=True |
| HT-05 | synthetic_replayed | acuerdo_de_alternativa: presente=False, evidencia=True; resolucion_fragmentacion: presente=False, evidencia=False |

## Modelos de juego sintéticos

- Casos: 12.
- Evaluaciones: 72.
- Equilibrios de perfiles proporcionados: 12.

| Caso | Evaluaciones | Equilibrios | Reforma + controles es equilibrio |
|---|---:|---:|---|
| ST-01 | 6 | 1 | sí |
| ST-02 | 6 | 1 | sí |
| ST-03 | 6 | 1 | sí |
| ST-04 | 6 | 1 | sí |
| ST-05 | 6 | 1 | sí |
| ST-06 | 6 | 1 | sí |
| ST-07 | 6 | 1 | sí |
| ST-08 | 6 | 1 | sí |
| MX-01 | 6 | 1 | sí |
| MX-02 | 6 | 1 | sí |
| MX-03 | 6 | 1 | sí |
| MX-04 | 6 | 1 | sí |

## Experimentos sintéticos

| Experimento | Estado | Resumen de métricas |
|---|---|---|
| EXP-01 | synthetic_executed | ENP promedio=4.0052; duración promedio de coalición=3.6667 años. |
| EXP-02 | synthetic_executed | Cobertura documental=0.8889; participación del actor principal=0.4462. |
| EXP-03 | synthetic_executed | Deuda máxima=75.431% del PIB; años de choque=[2008, 2009, 2010, 2020, 2021, 2022, 2023]. |
| EXP-04 | synthetic_executed | Transiciones inválidas=1; estados sin salida=['opaque_emergency']. |
| EXP-05 | synthetic_executed | Detección promedio=2.0; recuperación promedio=8.6667; integridad de evidencia=0.91. |

## Evaluación de seguridad ANC

> Entrada y resultados ANC sintéticos; las cadenas causales son hipotéticas y no prueban captura real.

- Estado: `failures_detected`.
- Fallas detectadas: 12.
- Vectores de mejora: 4.

[Informe ANC detallado](anc/security-report.md).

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

### Fallas y cadenas causales

| Falla | Tipo | Severidad | Cadena causal |
|---|---|---:|---|
| ambigua_A | regla_ambigua | 0.6 | regla_ambigua:A → concentracion_de_competencias → control_eludible → riesgo_de_captura |
| ambigua_C | regla_ambigua | 0.6 | regla_ambigua:C → concentracion_de_competencias → control_eludible → riesgo_de_captura |
| memoria_C | memoria_insuficiente | 0.5 | memoria_insuficiente:C → matriz_de_payoffs_desactualizada → decision_con_informacion_obsoleta → captura_no_detectada |
| ambigua_F | regla_ambigua | 0.6 | regla_ambigua:F → concentracion_de_competencias → control_eludible → riesgo_de_captura |
| ambigua_G | regla_ambigua | 0.8 | regla_ambigua:G → concentracion_de_competencias → control_eludible → riesgo_de_captura |
| ambigua_N | regla_ambigua | 0.6 | regla_ambigua:N → concentracion_de_competencias → control_eludible → riesgo_de_captura |
| memoria_N | memoria_insuficiente | 0.5 | memoria_insuficiente:N → matriz_de_payoffs_desactualizada → decision_con_informacion_obsoleta → captura_no_detectada |
| punto_unico_P | punto_unico_de_fallo | 0.5 | dependencia_unica:P → punto_unico_de_fallo → perdida_de_memoria → captura_no_detectada |
| ambigua_Q | regla_ambigua | 0.6 | regla_ambigua:Q → concentracion_de_competencias → control_eludible → riesgo_de_captura |
| memoria_Q | memoria_insuficiente | 0.5 | memoria_insuficiente:Q → matriz_de_payoffs_desactualizada → decision_con_informacion_obsoleta → captura_no_detectada |
| incentivo_mayoria_C | incentivo_cruzado | 0.4 | incentivo_cruzado:mayoria:C → payoff_de_captura_superior_al_costo_de_deteccion → coalicion_de_captura |
| incentivo_ejecutivo_N | incentivo_cruzado | 0.4 | incentivo_cruzado:ejecutivo:N → payoff_de_captura_superior_al_costo_de_deteccion → coalicion_de_captura |

### Recomendaciones sobre el input ANC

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

## Limitaciones acumuladas

- Las brechas son casos sintéticos deliberados para probar detectores, no hallazgos históricos.
- Resultados de modelos sintéticos de dos jugadores; no son evidencia empírica ni prueba de legitimidad constitucional.
- Asignaciones de escaños sintéticas; no evalúan reglas electorales reales ni magnitude de circunscripción.
- La duración de coaliciones es simplificada y no modela negociación real.
- Red sintética; centralidad y concentración no declaran corrupción ni captura.
- No hay verificación jurídica de identidades, contratos o beneficiarios finales.
- Series macro sintéticas; no constituyen pronóstico ni evaluación de política fiscal real.
- La recuperación se define con una regla simplificada de deuda y margen fiscal.
- Modelo formal sintético; la transición opaque_emergency es un caso negativo deliberado.
- No demuestra completitud de la arquitectura constitucional real.
- Tiempos y escenarios sintéticos; no miden infraestructura estatal real.
- No hay telemetría ni pruebas de carga; los resultados son ilustrativos.
- Evaluación basada en un documento sintético; no constituye evidencia empírica de captura real.
- El modelo secuencial es una aproximación defensiva y no modela operaciones de Estados reales.
- Los vectores de mejora son exploraciones, no recomendaciones jurídicas definitivas.
- Los valores de ambigüedad, memoria y payoffs son supuestos sintéticos para ejercitar el harness; no son mediciones del anteproyecto.
- El artículo P se modela con un punto único inicial como caso de estrés; MOD-P-01 representa la custodia distribuida prevista en el texto y solo reduce la severidad a 0.5.
- Las dependencias y los incentivos son hipotéticos y no describen operaciones de Estados reales.

## Errores de ejecución

No se registraron errores de ejecución.

## Reproducción

```bash
python3 -B harness/SPEC-003/scripts/run_synthetic.py
python3 -B -m unittest discover -s tests -v
```
