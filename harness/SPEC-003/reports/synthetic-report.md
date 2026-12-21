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
- Fallas detectadas: 9.
- Vectores de mejora: 5.

[Informe ANC detallado](anc/security-report.md).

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

### Fallas y cadenas causales

| Falla | Tipo | Severidad | Cadena causal |
|---|---|---:|---|
| memoria_REG-001 | memoria_insuficiente | 0.3 | memoria_insuficiente:REG-001 → matriz_de_payoffs_desactualizada → decision_con_informacion_obsoleta → captura_no_detectada |
| memoria_REG-002 | memoria_insuficiente | 0.5 | memoria_insuficiente:REG-002 → matriz_de_payoffs_desactualizada → decision_con_informacion_obsoleta → captura_no_detectada |
| memoria_REG-003 | memoria_insuficiente | 0.5 | memoria_insuficiente:REG-003 → matriz_de_payoffs_desactualizada → decision_con_informacion_obsoleta → captura_no_detectada |
| ambigua_REG-004 | regla_ambigua | 0.9 | regla_ambigua:REG-004 → concentracion_de_competencias → control_eludible → riesgo_de_captura |
| punto_unico_REG-004 | punto_unico_de_fallo | 0.5 | dependencia_unica:REG-004 → punto_unico_de_fallo → perdida_de_memoria → captura_no_detectada |
| memoria_REG-005 | memoria_insuficiente | 0.5 | memoria_insuficiente:REG-005 → matriz_de_payoffs_desactualizada → decision_con_informacion_obsoleta → captura_no_detectada |
| circular_control_memoria | dependencia_circular | 1.0 | dependencia_circular:control <-> memoria → control_reciproco_sin_salida → bloqueo_de_fiscalizacion |
| incentivo_mayoria_REG-002 | incentivo_cruzado | 0.7 | incentivo_cruzado:mayoria:REG-002 → payoff_de_captura_superior_al_costo_de_deteccion → coalicion_de_captura |
| incentivo_coalicion_REG-004 | incentivo_cruzado | 0.1 | incentivo_cruzado:coalicion:REG-004 → payoff_de_captura_superior_al_costo_de_deteccion → coalicion_de_captura |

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

## Errores de ejecución

No se registraron errores de ejecución.

## Reproducción

```bash
python3 -B harness/SPEC-003/scripts/run_synthetic.py
python3 -B -m unittest discover -s tests -v
```
