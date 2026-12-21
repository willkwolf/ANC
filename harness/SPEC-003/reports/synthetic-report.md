# Informe sintético SPEC-003

> ADVERTENCIA: todos los datasets, replays y modelos de juego de esta versión son sintéticos. Los resultados demuestran ejecución del pipeline, no evidencia empírica ni causal.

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

## Memoria y trazabilidad sintética

- Escenarios ejecutados: 4.
- Eventos históricos sintéticos: nacionales=3, internacionales=3.
- Actores ficticios: 3.

| Escenario | Cobertura de traza | Integridad de memoria | Actualización de payoffs | Detección prom. | Pérdida de payoff |
|---|---:|---:|---:|---:|---:|
| memoria_intacta | 1.0 | 1.0 | 1.0 | 1.0 | 0 |
| memoria_degradada | 0.6667 | 0.6 | 0.5 | 2.0 | 5 |
| narrative_flooding | 0.5 | 0.4 | 0.25 | 4.0 | 7 |
| memoria_cero | 0.0 | 0.0 | 0.0 | s/d | 8 |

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
- Escenario sintético defensivo; no representa a Estados ni operaciones reales.
- El umbral de memoria y actualización de payoffs es una regla sintética, no una ley institucional.
- Los actores son ficticios; no se modelan capacidades operativas de Estados reales.
- La historia nacional e internacional es sintética y abstracta, no evidencia histórica real.

## Errores de ejecución

No se registraron errores de ejecución.

## Reproducción

```bash
python3 -B harness/SPEC-003/scripts/run_synthetic.py
python3 -B -m unittest discover -s tests -v
```
