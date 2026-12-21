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

> Resultados sintéticos orientados a lectura jurídica; no prueban captura real.

- Estado: Fallas detectadas.
- Fallas detectadas: 12.
- Vectores de mejora: 4.

[Informe ANC detallado](anc/security-report.md).

| Indicador | Valor |
|---|---:|
| Reglas evaluadas | 18 |
| Reglas ambiguas | 6 |
| Puntos únicos de fallo | 1 |
| Dependencias circulares | 0 |
| Incentivos cruzados | 2 |
| Brechas de memoria | 3 |
| Cobertura de detección | 0.2722 |
| Cobertura de control | 0.4444 |
| Integridad de la memoria | 0.8333 |
| Riesgo de captura en el modelo | 0.2203 |
| Fallas detectadas | 12 |

### Recomendaciones para ingeniería constitucional

| Hallazgo | Artículo/regla ANC | Problema | Mecanismo causal | Efectos no deseados | Corrección sugerida |
|---|---|---|---|---|---|
| Competencias ejecutivas pendientes | A — Separación de funciones ejecutivas | El artículo A separa las jefaturas, pero deja abierto el método de elección del Presidente y el alcance de sus facultades. | Si las competencias no están delimitadas, el Ejecutivo puede concentrar funciones y el control parlamentario puede volverse eludible. | Riesgo de captura institucional. | Revise el artículo A: defina las facultades del Presidente, los límites de la Jefatura de Gobierno y la relación entre ambas, sin presentar el método de elección como una decisión cerrada. |
| Investidura y censura con reglas abiertas | C — Investidura y sustitución del Gobierno | El artículo C establece la censura constructiva, pero deja abiertas las mayorías, los plazos y las garantías contra el bloqueo. | Si las reglas de investidura y sustitución no están delimitadas, una mayoría puede usar el procedimiento para concentrar el Gobierno o bloquear la alternancia. | Control parlamentario eludible y riesgo de captura. | Revise el artículo C: defina mayorías, plazos, candidato sucesor y límites a las mociones repetidas. |
| Memoria de las decisiones de gobierno | C — Investidura y sustitución del Gobierno | El artículo C requiere decisiones de investidura y sustitución, pero no desarrolla la trazabilidad de esas decisiones. | Si no queda registro de las decisiones y sus fundamentos, las autoridades pueden actuar con información desactualizada. | Captura no detectada. | Revise el artículo C: agregue expedientes versionados de investidura, censura y sustitución, con responsables, fundamentos y resultados. |
| Disciplina de bancada sin límites completos | F — Disciplina de bancadas con garantías | El artículo F protege la disciplina de bancada, pero las sanciones todavía están pendientes de definición. | Si la disciplina no está tipificada y limitada, puede convertir el control político o el disenso legítimo en infracción. | Pérdida de fiscalización y riesgo de captura. | Revise el artículo F: defina sanciones previas, tipificadas, proporcionales, recurribles y compatibles con el debido proceso y los asuntos de conciencia. |
| Formato electoral todavía abierto | G — Neutralidad constitucional del formato de listas | El artículo G deja abiertos el formato de listas y los métodos de selección de candidaturas. | Si el formato electoral se confunde con la disciplina de Gobierno, la reforma puede alterar la representación sin resolver la responsabilidad de las coaliciones. | Riesgo de captura y de una representación incapaz de controlar al Gobierno. | Revise el artículo G: mantenga la neutralidad del formato, defina principios de pluralismo, democracia interna y transparencia, y deje la modalidad electoral para evaluación legislativa. |
| Selección de autoridades de control pendiente | N — Selección independiente de autoridades de control | El artículo N exige selección independiente, pero el método para la Fiscal y la Procuraduría todavía está abierto. | Si la nominación depende de quien será investigado, el control de conflictos puede volverse eludible. | Captura de autoridades de control y riesgo de captura. | Revise el artículo N: defina convocatoria pública, evaluación plural, declaraciones de intereses y control de conflictos, sin copiar mecánicamente un procedimiento para ambas instituciones. |
| Memoria de las selecciones de control | N — Selección independiente de autoridades de control | El artículo N no desarrolla la trazabilidad de las convocatorias, evaluaciones y decisiones de selección. | Si no queda registro de las decisiones y sus fundamentos, las autoridades pueden actuar con información desactualizada. | Captura no detectada. | Revise el artículo N: agregue expedientes versionados de las convocatorias, evaluaciones y decisiones, con responsables y motivos. |
| Dependencia de la infraestructura digital | P — Interoperabilidad y soberanía digital | El artículo P exige interoperabilidad y soberanía digital, pero el modelo de estrés todavía identifica una dependencia única de la plataforma. | Si un administrador central controla credenciales o registros, puede alterar la evidencia o suspender el acceso de los controles. | Pérdida de memoria institucional y captura no detectada. | Revise el artículo P: implemente custodia distribuida, copias independientes, portabilidad y administración separada. El ajuste actual de 0.5 solo reduce la severidad; para eliminar el punto único se requiere una alternativa operativa real. |
| Excepciones y seguridad por precisar | Q — Control de excepciones y seguridad | El artículo Q controla las excepciones, pero los protocolos de auditoría y terminación todavía necesitan precisión. | Si la reserva de seguridad impide reconstruir decisiones y recursos, el control puede volverse eludible. | Riesgo de normalización de poderes extraordinarios. | Revise el artículo Q: defina causal, duración, terminación y auditoría de recursos, preservando la protección de fuentes y métodos. |
| Memoria de las decisiones de emergencia | Q — Control de excepciones y seguridad | El artículo Q no desarrolla la trazabilidad de las medidas excepcionales y de los recursos utilizados. | Si no queda registro de las decisiones y sus fundamentos, las autoridades pueden actuar con información desactualizada. | Captura no detectada. | Revise el artículo Q: agregue expedientes versionados de las medidas excepcionales, con causal, duración, responsables y resultados. |
| Incentivo de la mayoría en la investidura | C — Investidura y sustitución del Gobierno — incentivo de la mayoría | El modelo representa un beneficio mayor de la mayoría al capturar el Gobierno que el costo de ser detectada. | Si el beneficio de controlar el Gobierno supera el costo de detección, la mayoría puede debilitar los controles que debería respetar. | Coalición de captura. | Revise el artículo C y el régimen de control: fortalezca la detección independiente y haga que el beneficio de captura no supere el costo de ser detectado. |
| Incentivo del Ejecutivo sobre autoridades de control | N — Selección independiente de autoridades de control — incentivo del Ejecutivo | El modelo representa un beneficio del Ejecutivo al influir en las autoridades de control que supera el costo de ser detectado. | Si el Ejecutivo puede beneficiar a quienes vigila sin un costo suficiente de detección, puede debilitar su independencia. | Coalición de captura. | Revise el artículo N y el régimen de nombramientos: fortalezca la detección independiente y reduzca el beneficio de influencia sobre las autoridades de control. |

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
- El artículo P se modela con una dependencia única inicial como caso de estrés; la custodia distribuida prevista en el texto solo reduce la severidad a 0.5.
- Las dependencias y los incentivos son hipotéticos y no describen operaciones de Estados reales.

## Errores de ejecución

No se registraron errores de ejecución.

## Reproducción

```bash
python3 -B harness/SPEC-003/scripts/run_synthetic.py
python3 -B -m unittest discover -s tests -v
```
