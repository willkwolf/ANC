# Informe sintético SPEC-003

> ADVERTENCIA: los datasets, replays, modelos de juego y evaluaciones ANC de SPEC-003 son sintéticos. SPEC-004 incorpora snapshots EMP descriptivos y escenarios SYN; ningún resultado demuestra causalidad, calibración empírica o validación jurídica.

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
- Fallas detectadas: 31.
- Vectores de mejora: 4.

[Informe ANC detallado](anc/security-report.md).

| Indicador | Valor |
|---|---:|
| Reglas evaluadas | 31 |
| Reglas ambiguas | 13 |
| Puntos únicos de fallo | 1 |
| Dependencias circulares | 0 |
| Incentivos cruzados | 5 |
| Brechas de memoria | 12 |
| Cobertura de detección | 0.1935 |
| Cobertura de control | 0.3226 |
| Integridad de la memoria | 0.6129 |
| Riesgo de captura en el modelo | 0.2403 |
| Fallas detectadas | 31 |

### Recomendaciones para ingeniería constitucional

| Hallazgo | Artículo/regla ANC | Problema | Mecanismo causal | Efectos no deseados | Corrección sugerida |
|---|---|---|---|---|---|
| Competencias ejecutivas pendientes | Artículo A. Separación de funciones ejecutivas | El artículo A separa las jefaturas, pero deja abierto el método de elección del Presidente y el alcance de sus facultades. | Si las competencias no están delimitadas, el Ejecutivo puede concentrar funciones y el control parlamentario puede volverse eludible. | Riesgo de captura institucional. | Revise el artículo A: defina las facultades del Presidente, los límites de la Jefatura de Gobierno y la relación entre ambas, sin presentar el método de elección como una decisión cerrada. |
| Investidura y censura con reglas abiertas | Artículo C. Investidura y sustitución del Gobierno | El artículo C establece la censura constructiva, pero deja abiertas las mayorías, los plazos y las garantías contra el bloqueo. | Si las reglas de investidura y sustitución no están delimitadas, una mayoría puede usar el procedimiento para concentrar el Gobierno o bloquear la alternancia. | Control parlamentario eludible y riesgo de captura. | Revise el artículo C: defina mayorías, plazos, candidato sucesor y límites a las mociones repetidas. |
| Memoria de las decisiones de gobierno | Artículo C. Investidura y sustitución del Gobierno | El artículo C requiere decisiones de investidura y sustitución, pero no desarrolla la trazabilidad de esas decisiones. | Si no queda registro de las decisiones y sus fundamentos, las autoridades pueden actuar con información desactualizada. | Captura no detectada. | Revise el artículo C: agregue expedientes versionados de investidura, censura y sustitución, con responsables, fundamentos y resultados. |
| Disciplina de bancada sin límites completos | Artículo F. Disciplina de bancadas con garantías | El artículo F protege la disciplina de bancada, pero las sanciones todavía están pendientes de definición. | Si la disciplina no está tipificada y limitada, puede convertir el control político o el disenso legítimo en infracción. | Pérdida de fiscalización y riesgo de captura. | Revise el artículo F: defina sanciones previas, tipificadas, proporcionales, recurribles y compatibles con el debido proceso y los asuntos de conciencia. |
| Formato electoral todavía abierto | Artículo G. Neutralidad constitucional del formato de listas | El artículo G deja abiertos el formato de listas y los métodos de selección de candidaturas. | Si el formato electoral se confunde con la disciplina de Gobierno, la reforma puede alterar la representación sin resolver la responsabilidad de las coaliciones. | Riesgo de captura y de una representación incapaz de controlar al Gobierno. | Revise el artículo G: mantenga la neutralidad del formato, defina principios de pluralismo, democracia interna y transparencia, y deje la modalidad electoral para evaluación legislativa. |
| Selección de autoridades de control pendiente | Artículo N. Selección independiente de autoridades de control | El artículo N exige selección independiente, pero el método para la Fiscal y la Procuraduría todavía está abierto. | Si la nominación depende de quien será investigado, el control de conflictos puede volverse eludible. | Captura de autoridades de control y riesgo de captura. | Revise el artículo N: defina convocatoria pública, evaluación plural, declaraciones de intereses y control de conflictos, sin copiar mecánicamente un procedimiento para ambas instituciones. |
| Memoria de las selecciones de control | Artículo N. Selección independiente de autoridades de control | El artículo N no desarrolla la trazabilidad de las convocatorias, evaluaciones y decisiones de selección. | Si no queda registro de las decisiones y sus fundamentos, las autoridades pueden actuar con información desactualizada. | Captura no detectada. | Revise el artículo N: agregue expedientes versionados de las convocatorias, evaluaciones y decisiones, con responsables y motivos. |
| Dependencia de la infraestructura digital | Artículo P. Interoperabilidad y soberanía digital | El artículo P exige interoperabilidad y soberanía digital, pero el modelo de estrés todavía identifica una dependencia única de la plataforma. | Si un administrador central controla credenciales o registros, puede alterar la evidencia o suspender el acceso de los controles. | Pérdida de memoria institucional y captura no detectada. | Revise el artículo P: implemente custodia distribuida, copias independientes, portabilidad y administración separada. El ajuste actual de 0.5 solo reduce la severidad; para eliminar el punto único se requiere una alternativa operativa real. |
| Excepciones y seguridad por precisar | Artículo Q. Control de excepciones y seguridad | El artículo Q controla las excepciones, pero los protocolos de auditoría y terminación todavía necesitan precisión. | Si la reserva de seguridad impide reconstruir decisiones y recursos, el control puede volverse eludible. | Riesgo de normalización de poderes extraordinarios. | Revise el artículo Q: defina causal, duración, terminación y auditoría de recursos, preservando la protección de fuentes y métodos. |
| Memoria de las decisiones de emergencia | Artículo Q. Control de excepciones y seguridad | El artículo Q no desarrolla la trazabilidad de las medidas excepcionales y de los recursos utilizados. | Si no queda registro de las decisiones y sus fundamentos, las autoridades pueden actuar con información desactualizada. | Captura no detectada. | Revise el artículo Q: agregue expedientes versionados de las medidas excepcionales, con causal, duración, responsables y resultados. |
| Memoria institucional insuficiente | Artículo 339. Planeación estratégica y horizontes de desarrollo | El artículo 339 presenta una debilidad de tipo Memoria institucional insuficiente. | matriz de payoffs desactualizada → decisión con información obsoleta → captura no detectada | captura no detectada | Revise el artículo 339: agregue trazabilidad versionada y copias de evidencia para cerrar la brecha de memoria. |
| Evaluación de resultados con acceso y memoria pendientes | Artículo 343. Evaluación independiente de resultados | El artículo 343 exige evaluación independiente, pero el modelo todavía necesita precisar acceso a información y conservación de metodología. | Si la evaluación no conserva evidencia y acceso oportuno, sus conceptos pueden ser difíciles de contrastar. | Riesgo de evaluación no verificable. | Revise el artículo 343: defina acceso a información, metodología pública y expedientes de evaluación. |
| Memoria institucional insuficiente | Artículo 343. Evaluación independiente de resultados | El artículo 343 presenta una debilidad de tipo Memoria institucional insuficiente. | matriz de payoffs desactualizada → decisión con información obsoleta → captura no detectada | captura no detectada | Revise el artículo 343: agregue trazabilidad versionada y copias de evidencia para cerrar la brecha de memoria. |
| Clasificación presupuestaria susceptible de manipulación | Artículo 346. Presupuesto y consistencia fiscal | El artículo 346 distingue categorías, pero la auditoría de reclasificación entre funcionamiento e inversión queda parcial. | Si la clasificación no es auditable, una mayoría puede presentar gasto corriente como inversión y eludir la regla de oro. | Manipulación presupuestaria y debilitamiento de la regla fiscal. | Revise el artículo 346: defina definiciones contables verificables, auditoría y corrección de reclasificaciones. |
| Memoria institucional insuficiente | Artículo 346. Presupuesto y consistencia fiscal | El artículo 346 presenta una debilidad de tipo Memoria institucional insuficiente. | matriz de payoffs desactualizada → decisión con información obsoleta → captura no detectada | captura no detectada | Revise el artículo 346: agregue trazabilidad versionada y copias de evidencia para cerrar la brecha de memoria. |
| Obligaciones fiscales sin seguimiento completo | Artículo 347. Correspondencia entre obligaciones y recursos | El artículo 347 exige identificación de costos y fuentes, pero el seguimiento de obligaciones creadas por otras ramas requiere procedimiento. | Si las obligaciones no se registran de forma reconstruible, la responsabilidad política puede diluirse. | Obligaciones no atribuidas y riesgos fiscales no visibles. | Revise el artículo 347: establezca un registro público de obligaciones, responsables y fuentes de financiación. |
| Memoria institucional insuficiente | Artículo 347. Correspondencia entre obligaciones y recursos | El artículo 347 presenta una debilidad de tipo Memoria institucional insuficiente. | matriz de payoffs desactualizada → decisión con información obsoleta → captura no detectada | captura no detectada | Revise el artículo 347: agregue trazabilidad versionada y copias de evidencia para cerrar la brecha de memoria. |
| Correspondencia territorial pendiente de validación | Artículo 356. Correspondencia entre competencias territoriales y financiación | El artículo 356 exige correspondencia entre competencias y recursos, pero la transición y los costos de operación requieren revisión jurídica y técnica. | Si las transferencias no incluyen capacidades y costos de ciclo de vida, los territorios pueden recibir obligaciones sin capacidad de ejecución. | Descentralización no efectiva y continuidad de servicios en riesgo. | Revise el artículo 356: vincule transferencia de competencias, recursos, capacidades y evaluación de costos. |
| Memoria institucional insuficiente | Artículo 356. Correspondencia entre competencias territoriales y financiación | El artículo 356 presenta una debilidad de tipo Memoria institucional insuficiente. | matriz de payoffs desactualizada → decisión con información obsoleta → captura no detectada | captura no detectada | Revise el artículo 356: agregue trazabilidad versionada y copias de evidencia para cerrar la brecha de memoria. |
| Transición de participaciones sin verificación suficiente | Artículo 357. Sistema General de Participaciones | El artículo 357 propone estabilización, pero la referencia al Acto Legislativo 03 de 2024 y los porcentajes requieren verificación jurídica. | Si la transición no respeta mandatos vigentes, los mecanismos de suavización pueden producir subordinación o pérdida de recursos. | Conflicto territorial y discontinuidad de servicios. | Revise el artículo 357: verifique concordancias, transición y criterios objetivos antes de consolidar el texto. |
| Memoria institucional insuficiente | Artículo 357. Sistema General de Participaciones | El artículo 357 presenta una debilidad de tipo Memoria institucional insuficiente. | matriz de payoffs desactualizada → decisión con información obsoleta → captura no detectada | captura no detectada | Revise el artículo 357: agregue trazabilidad versionada y copias de evidencia para cerrar la brecha de memoria. |
| Regla fiscal con controles de clasificación y excepción parciales | Artículo S. Regla fiscal estructural, contracíclica y de inversión neta | El artículo S formula las tres reglas, pero la auditoría de capital neto y la duración de excepciones necesitan controles operativos. | Si las categorías o excepciones no se auditan, el marco puede volverse procíclico o permanente. | Riesgo de manipulación fiscal y pérdida de capacidades. | Revise el artículo S: implemente auditoría de capital neto, evaluación de excepciones y senda de retorno. |
| Memoria institucional insuficiente | Artículo S. Regla fiscal estructural, contracíclica y de inversión neta | El artículo S presenta una debilidad de tipo Memoria institucional insuficiente. | matriz de payoffs desactualizada → decisión con información obsoleta → captura no detectada | captura no detectada | Revise el artículo S: agregue trazabilidad versionada y copias de evidencia para cerrar la brecha de memoria. |
| Coordinación entre Hacienda y Planeación por precisar | Artículo T. Planeación económica y responsabilidad fiscal del Gobierno | El artículo T asigna competencias y arbitraje, pero los mecanismos de resolución de discrepancias requieren procedimiento y trazabilidad. | Si el Consejo no deja constancia de discrepancias, el arbitraje puede convertirse en veto informal. | Conflicto institucional sin responsabilidad identificable. | Revise el artículo T: defina arbitraje, publicación de discrepancias y límites de competencia. |
| Memoria institucional insuficiente | Artículo T. Planeación económica y responsabilidad fiscal del Gobierno | El artículo T presenta una debilidad de tipo Memoria institucional insuficiente. | matriz de payoffs desactualizada → decisión con información obsoleta → captura no detectada | captura no detectada | Revise el artículo T: agregue trazabilidad versionada y copias de evidencia para cerrar la brecha de memoria. |
| Memoria institucional insuficiente | Artículo U. Independencia de la evaluación fiscal | El artículo U presenta una debilidad de tipo Memoria institucional insuficiente. | matriz de payoffs desactualizada → decisión con información obsoleta → captura no detectada | captura no detectada | Revise el artículo U: agregue trazabilidad versionada y copias de evidencia para cerrar la brecha de memoria. |
| Incentivo de la mayoría en la investidura | Artículo C. Investidura y sustitución del Gobierno — incentivo de la mayoría | El modelo representa un beneficio mayor de la mayoría al capturar el Gobierno que el costo de ser detectada. | Si el beneficio de controlar el Gobierno supera el costo de detección, la mayoría puede debilitar los controles que debería respetar. | Coalición de captura. | Revise el artículo C y el régimen de control: fortalezca la detección independiente y haga que el beneficio de captura no supere el costo de ser detectado. |
| Incentivo del Ejecutivo sobre autoridades de control | Artículo N. Selección independiente de autoridades de control — incentivo del Ejecutivo | El modelo representa un beneficio del Ejecutivo al influir en las autoridades de control que supera el costo de ser detectado. | Si el Ejecutivo puede beneficiar a quienes vigila sin un costo suficiente de detección, puede debilitar su independencia. | Coalición de captura. | Revise el artículo N y el régimen de nombramientos: fortalezca la detección independiente y reduzca el beneficio de influencia sobre las autoridades de control. |
| Incentivo a la captura | Artículo 346. Presupuesto y consistencia fiscal — incentivo de la mayoría | El artículo 346 presenta una debilidad de tipo Incentivo a la captura. | payoff de captura superior al costo de detección → coalición de captura | coalición de captura | Revise el artículo 346 y el incentivo de la mayoría: fortalezca la detección independiente para que el beneficio de captura no supere el costo de ser detectado. |
| Incentivo a la captura | Artículo U. Independencia de la evaluación fiscal — incentivo del Ejecutivo | El artículo U presenta una debilidad de tipo Incentivo a la captura. | payoff de captura superior al costo de detección → coalición de captura | coalición de captura | Revise el artículo U y el incentivo del Ejecutivo: fortalezca la detección independiente para que el beneficio de captura no supere el costo de ser detectado. |
| Incentivo a la captura | Artículo 357. Sistema General de Participaciones — incentivo de la coalición | El artículo 357 presenta una debilidad de tipo Incentivo a la captura. | payoff de captura superior al costo de detección → coalición de captura | coalición de captura | Revise el artículo 357 y el incentivo de la coalición: fortalezca la detección independiente para que el beneficio de captura no supere el costo de ser detectado. |

#### Texto exacto del input asociado a los hallazgos

| Hallazgo | Ubicación en el input | Texto exacto del bloque |
|---|---|---|
| Competencias ejecutivas pendientes | 4. Bases normativas preliminares, línea 93 | Artículo A. Separación de funciones ejecutivas. La organización del Ejecutivo distinguirá la Jefatura de Estado de la dirección política del Gobierno. La Constitución determinará las competencias, límites, responsabilidades y relaciones entre ambas autoridades, preservando la continuidad institucional y la responsabilidad democrática. |
| Investidura y censura con reglas abiertas | 4. Bases normativas preliminares, línea 97 | Artículo C. Investidura y sustitución del Gobierno. La investidura del Primer Ministro requerirá la aprobación de la Cámara. La pérdida de confianza que produzca la sustitución del Gobierno se tramitará mediante moción de censura constructiva, que identificará simultáneamente al sucesor. La ley y el reglamento establecerán mayorías, plazos y garantías contra el bloqueo. |
| Memoria de las decisiones de gobierno | 4. Bases normativas preliminares, línea 97 | Artículo C. Investidura y sustitución del Gobierno. La investidura del Primer Ministro requerirá la aprobación de la Cámara. La pérdida de confianza que produzca la sustitución del Gobierno se tramitará mediante moción de censura constructiva, que identificará simultáneamente al sucesor. La ley y el reglamento establecerán mayorías, plazos y garantías contra el bloqueo. |
| Disciplina de bancada sin límites completos | 4. Bases normativas preliminares, línea 103 | Artículo F. Disciplina de bancadas con garantías. La disciplina de bancada se ejercerá conforme a decisiones democráticas, previamente definidas y públicas. Su alcance será diferenciado según la materia y no podrá anular las funciones de control político, las garantías de representación ni los asuntos de conciencia. Las sanciones respetarán tipicidad, proporcionalidad, defensa e impugnación. |
| Formato electoral todavía abierto | 4. Bases normativas preliminares, línea 105 | Artículo G. Neutralidad constitucional del formato de listas. La Constitución garantizará pluralismo, democracia interna, transparencia y responsabilidad de los partidos. La modalidad de listas y mecanismos de selección de candidaturas será definida por el legislador dentro de esos principios, previa evaluación de sus efectos sobre representación, competencia y gobernabilidad. |
| Selección de autoridades de control pendiente | 4. Bases normativas preliminares, línea 119 | Artículo N. Selección independiente de autoridades de control. La selección de las autoridades de investigación y vigilancia se realizará mediante procedimientos públicos, plurales, objetivos y sujetos a incompatibilidades, declaración de intereses, evaluación de mérito y control de conflictos. Ninguna autoridad sometida a su vigilancia tendrá poder unilateral de nominación. |
| Memoria de las selecciones de control | 4. Bases normativas preliminares, línea 119 | Artículo N. Selección independiente de autoridades de control. La selección de las autoridades de investigación y vigilancia se realizará mediante procedimientos públicos, plurales, objetivos y sujetos a incompatibilidades, declaración de intereses, evaluación de mérito y control de conflictos. Ninguna autoridad sometida a su vigilancia tendrá poder unilateral de nominación. |
| Dependencia de la infraestructura digital | 4. Bases normativas preliminares, línea 123 | Artículo P. Interoperabilidad y soberanía digital. Los sistemas públicos interoperarán mediante estándares documentados, control de acceso, portabilidad, continuidad y auditoría. Ningún proveedor o administrador de infraestructura podrá adquirir atribuciones públicas por el control técnico de plataformas o registros. |
| Excepciones y seguridad por precisar | 4. Bases normativas preliminares, línea 125 | Artículo Q. Control de excepciones y seguridad. Los estados de excepción deberán identificar causal, ámbito, duración, medidas, controles y condiciones de terminación. Las competencias extraordinarias no se extenderán a materias no habilitadas. La información de seguridad legalmente reservada será auditable por autoridades competentes bajo protocolos de protección. |
| Memoria de las decisiones de emergencia | 4. Bases normativas preliminares, línea 125 | Artículo Q. Control de excepciones y seguridad. Los estados de excepción deberán identificar causal, ámbito, duración, medidas, controles y condiciones de terminación. Las competencias extraordinarias no se extenderán a materias no habilitadas. La información de seguridad legalmente reservada será auditable por autoridades competentes bajo protocolos de protección. |
| Memoria institucional insuficiente | 12. Integración ANC-ARQ-004 — arquitectura fiscal y capacidades nacionales, línea 250 | Artículo 339. Planeación estratégica y horizontes de desarrollo. El Plan Nacional de Desarrollo articulará los objetivos del Gobierno con compromisos de desarrollo humano, transformación económica, equilibrio territorial, sostenibilidad ambiental y responsabilidad fiscal. El sistema incorporará horizontes anual, plurianual, estratégico e intergeneracional. La estrategia será indicativa y revisable; toda modificación sustancial expondrá costos, financiación, activos comprometidos y consecuencias para las capacidades nacionales, sin convertirla en obligación inmodificable para gobiernos sucesivos. |
| Evaluación de resultados con acceso y memoria pendientes | 12. Integración ANC-ARQ-004 — arquitectura fiscal y capacidades nacionales, línea 252 | Artículo 343. Evaluación independiente de resultados. La evaluación de políticas, inversiones y resultados institucionales contará con independencia técnica, acceso oportuno a la información y metodología pública. Distinguirá resultados fiscales, sociales, productivos, ambientales y territoriales. Ninguna autoridad ejecutora monopolizará la evaluación definitiva de sus propios resultados; la ley regulará su relación con los órganos de control y considerará costos de ciclo de vida y efectos no previstos. |
| Memoria institucional insuficiente | 12. Integración ANC-ARQ-004 — arquitectura fiscal y capacidades nacionales, línea 252 | Artículo 343. Evaluación independiente de resultados. La evaluación de políticas, inversiones y resultados institucionales contará con independencia técnica, acceso oportuno a la información y metodología pública. Distinguirá resultados fiscales, sociales, productivos, ambientales y territoriales. Ninguna autoridad ejecutora monopolizará la evaluación definitiva de sus propios resultados; la ley regulará su relación con los órganos de control y considerará costos de ciclo de vida y efectos no previstos. |
| Clasificación presupuestaria susceptible de manipulación | 12. Integración ANC-ARQ-004 — arquitectura fiscal y capacidades nacionales, línea 254 | Artículo 346. Presupuesto y consistencia fiscal. El Presupuesto General de la Nación será consistente con las obligaciones constitucionales, el marco fiscal, la estrategia de desarrollo y la capacidad efectiva de financiación. Toda obligación permanente identificará costo recurrente, fuente estructural, operación, riesgos y obligaciones existentes. El presupuesto distinguirá funcionamiento, conservación y reposición de activos, inversión bruta, formación de capital neto, servicio de la deuda y obligaciones contingentes; la clasificación no podrá convertir artificialmente gasto recurrente en inversión. |
| Memoria institucional insuficiente | 12. Integración ANC-ARQ-004 — arquitectura fiscal y capacidades nacionales, línea 254 | Artículo 346. Presupuesto y consistencia fiscal. El Presupuesto General de la Nación será consistente con las obligaciones constitucionales, el marco fiscal, la estrategia de desarrollo y la capacidad efectiva de financiación. Toda obligación permanente identificará costo recurrente, fuente estructural, operación, riesgos y obligaciones existentes. El presupuesto distinguirá funcionamiento, conservación y reposición de activos, inversión bruta, formación de capital neto, servicio de la deuda y obligaciones contingentes; la clasificación no podrá convertir artificialmente gasto recurrente en inversión. |
| Obligaciones fiscales sin seguimiento completo | 12. Integración ANC-ARQ-004 — arquitectura fiscal y capacidades nacionales, línea 256 | Artículo 347. Correspondencia entre obligaciones y recursos. El proyecto de presupuesto expondrá la totalidad de obligaciones, fuentes de financiación, supuestos macro y riesgos. Ninguna nueva obligación permanente se establecerá sin identificar costo recurrente y fuente estructural, salvo excepciones constitucionales extraordinarias. Las iniciativas que generen obligaciones fiscales acompañarán evaluación pública de impacto y consecuencias distributivas; la evaluación no sustituirá la deliberación del Congreso ni la independencia de las ramas. |
| Memoria institucional insuficiente | 12. Integración ANC-ARQ-004 — arquitectura fiscal y capacidades nacionales, línea 256 | Artículo 347. Correspondencia entre obligaciones y recursos. El proyecto de presupuesto expondrá la totalidad de obligaciones, fuentes de financiación, supuestos macro y riesgos. Ninguna nueva obligación permanente se establecerá sin identificar costo recurrente y fuente estructural, salvo excepciones constitucionales extraordinarias. Las iniciativas que generen obligaciones fiscales acompañarán evaluación pública de impacto y consecuencias distributivas; la evaluación no sustituirá la deliberación del Congreso ni la independencia de las ramas. |
| Correspondencia territorial pendiente de validación | 12. Integración ANC-ARQ-004 — arquitectura fiscal y capacidades nacionales, línea 260 | Artículo 356. Correspondencia entre competencias territoriales y financiación. La descentralización deberá acompañarse de recursos, capacidades administrativas y coordinación necesarios para su ejercicio. La asignación considerará competencias transferidas, brechas, necesidades de servicios, capacidades y costos de operación. Ninguna entidad recibirá obligaciones adicionales sin recursos y responsabilidades, ni la Nación transferirá recursos sin competencias, resultados y rendición de cuentas; la evaluación incluirá operación, mantenimiento, reposición y fortalecimiento. |
| Memoria institucional insuficiente | 12. Integración ANC-ARQ-004 — arquitectura fiscal y capacidades nacionales, línea 260 | Artículo 356. Correspondencia entre competencias territoriales y financiación. La descentralización deberá acompañarse de recursos, capacidades administrativas y coordinación necesarios para su ejercicio. La asignación considerará competencias transferidas, brechas, necesidades de servicios, capacidades y costos de operación. Ninguna entidad recibirá obligaciones adicionales sin recursos y responsabilidades, ni la Nación transferirá recursos sin competencias, resultados y rendición de cuentas; la evaluación incluirá operación, mantenimiento, reposición y fortalecimiento. |
| Transición de participaciones sin verificación suficiente | 12. Integración ANC-ARQ-004 — arquitectura fiscal y capacidades nacionales, línea 262 | Artículo 357. Sistema General de Participaciones. El Sistema General de Participaciones garantizará financiación progresiva de competencias y continuidad de servicios esenciales, con criterios de equidad, población, brechas, costos, capacidades y resultados. La transición deberá armonizarse con la transferencia efectiva de competencias y los mandatos constitucionales vigentes. Los mecanismos de estabilización suavizarán choques transitorios sin subordinación política o fiscal discrecional; la referencia al Acto Legislativo 03 de 2024 y sus porcentajes deberá verificarse jurídicamente antes de cualquier consolidación. |
| Memoria institucional insuficiente | 12. Integración ANC-ARQ-004 — arquitectura fiscal y capacidades nacionales, línea 262 | Artículo 357. Sistema General de Participaciones. El Sistema General de Participaciones garantizará financiación progresiva de competencias y continuidad de servicios esenciales, con criterios de equidad, población, brechas, costos, capacidades y resultados. La transición deberá armonizarse con la transferencia efectiva de competencias y los mandatos constitucionales vigentes. Los mecanismos de estabilización suavizarán choques transitorios sin subordinación política o fiscal discrecional; la referencia al Acto Legislativo 03 de 2024 y sus porcentajes deberá verificarse jurídicamente antes de cualquier consolidación. |
| Regla fiscal con controles de clasificación y excepción parciales | 12. Integración ANC-ARQ-004 — arquitectura fiscal y capacidades nacionales, línea 266 | Artículo S. Regla fiscal estructural, contracíclica y de inversión neta. La política fiscal se regirá por un marco estructural, plurianual, transparente y contracíclico que considere producto, ingresos permanentes y extraordinarios, deuda, servicio, contingentes, inversión y riesgos externos. Los gastos corrientes permanentes requerirán fuentes estructurales, sin exigir equilibrio anual ni impedir estabilización durante recesiones con trayectoria verificable de corrección. El endeudamiento podrá financiar formación de capital y operaciones extraordinarias autorizadas cuando la contribución intergeneracional sea demostrable y se evalúen sostenibilidad, productividad, ciclo de vida, mantenimiento, riesgos y capacidad de ejecución. La inversión neta distingue formación de nuevos activos de depreciación; la clasificación como inversión no justificará por sí sola endeudamiento. La conservación de activos esenciales tendrá protección presupuestaria específica, sujeta a evaluación y sin recortes automáticos. Las excepciones identificarán causal, alcance, duración, autoridad, control independiente, publicidad y retorno al marco ordinario; la ley fijará parámetros sin porcentajes invariables de déficit o deuda. |
| Memoria institucional insuficiente | 12. Integración ANC-ARQ-004 — arquitectura fiscal y capacidades nacionales, línea 266 | Artículo S. Regla fiscal estructural, contracíclica y de inversión neta. La política fiscal se regirá por un marco estructural, plurianual, transparente y contracíclico que considere producto, ingresos permanentes y extraordinarios, deuda, servicio, contingentes, inversión y riesgos externos. Los gastos corrientes permanentes requerirán fuentes estructurales, sin exigir equilibrio anual ni impedir estabilización durante recesiones con trayectoria verificable de corrección. El endeudamiento podrá financiar formación de capital y operaciones extraordinarias autorizadas cuando la contribución intergeneracional sea demostrable y se evalúen sostenibilidad, productividad, ciclo de vida, mantenimiento, riesgos y capacidad de ejecución. La inversión neta distingue formación de nuevos activos de depreciación; la clasificación como inversión no justificará por sí sola endeudamiento. La conservación de activos esenciales tendrá protección presupuestaria específica, sujeta a evaluación y sin recortes automáticos. Las excepciones identificarán causal, alcance, duración, autoridad, control independiente, publicidad y retorno al marco ordinario; la ley fijará parámetros sin porcentajes invariables de déficit o deuda. |
| Coordinación entre Hacienda y Planeación por precisar | 12. Integración ANC-ARQ-004 — arquitectura fiscal y capacidades nacionales, línea 268 | Artículo T. Planeación económica y responsabilidad fiscal del Gobierno. El Gobierno contará con planeación estratégica de transformación productiva, inversión, desarrollo territorial, productividad, innovación y conservación de capacidades. Hacienda será responsable de política fiscal, ingresos, endeudamiento, tesorería, presupuesto y riesgos; Planeación Económica de estrategia, inversión, coordinación de desarrollo y seguimiento de capacidades. El Jefe de Gobierno garantizará consistencia y responderá políticamente, sin que ninguna autoridad sustituya a la otra o ejerza veto unilateral. El Consejo de Estrategia Económica y Fiscal, presidido por el Jefe de Gobierno, coordinará estrategia y marco fiscal, identificará conflictos y riesgos, formulará recomendaciones y publicará decisiones y discrepancias sin sustituir competencias presupuestarias, legislativas o de control. |
| Memoria institucional insuficiente | 12. Integración ANC-ARQ-004 — arquitectura fiscal y capacidades nacionales, línea 268 | Artículo T. Planeación económica y responsabilidad fiscal del Gobierno. El Gobierno contará con planeación estratégica de transformación productiva, inversión, desarrollo territorial, productividad, innovación y conservación de capacidades. Hacienda será responsable de política fiscal, ingresos, endeudamiento, tesorería, presupuesto y riesgos; Planeación Económica de estrategia, inversión, coordinación de desarrollo y seguimiento de capacidades. El Jefe de Gobierno garantizará consistencia y responderá políticamente, sin que ninguna autoridad sustituya a la otra o ejerza veto unilateral. El Consejo de Estrategia Económica y Fiscal, presidido por el Jefe de Gobierno, coordinará estrategia y marco fiscal, identificará conflictos y riesgos, formulará recomendaciones y publicará decisiones y discrepancias sin sustituir competencias presupuestarias, legislativas o de control. |
| Memoria institucional insuficiente | 12. Integración ANC-ARQ-004 — arquitectura fiscal y capacidades nacionales, línea 270 | Artículo U. Independencia de la evaluación fiscal. La evaluación independiente de reglas fiscales y sostenibilidad contará con autonomía administrativa, presupuestaria y técnica, acceso oportuno a información y conceptos públicos motivados. Evaluará proyecciones, cumplimiento del marco, excepciones, deuda, contingentes y correspondencia entre gasto corriente, inversión y conservación. No formulará ni ejecutará el presupuesto ni sustituirá responsabilidad política. La ley establecerá selección plural, períodos escalonados, incompatibilidades, financiación suficiente, acceso a información y garantías contra captura; la designación no dependerá exclusivamente de la autoridad que formula el presupuesto. |
| Incentivo de la mayoría en la investidura | 4. Bases normativas preliminares, línea 97 | Artículo C. Investidura y sustitución del Gobierno. La investidura del Primer Ministro requerirá la aprobación de la Cámara. La pérdida de confianza que produzca la sustitución del Gobierno se tramitará mediante moción de censura constructiva, que identificará simultáneamente al sucesor. La ley y el reglamento establecerán mayorías, plazos y garantías contra el bloqueo. |
| Incentivo del Ejecutivo sobre autoridades de control | 4. Bases normativas preliminares, línea 119 | Artículo N. Selección independiente de autoridades de control. La selección de las autoridades de investigación y vigilancia se realizará mediante procedimientos públicos, plurales, objetivos y sujetos a incompatibilidades, declaración de intereses, evaluación de mérito y control de conflictos. Ninguna autoridad sometida a su vigilancia tendrá poder unilateral de nominación. |
| Incentivo a la captura | 12. Integración ANC-ARQ-004 — arquitectura fiscal y capacidades nacionales, línea 254 | Artículo 346. Presupuesto y consistencia fiscal. El Presupuesto General de la Nación será consistente con las obligaciones constitucionales, el marco fiscal, la estrategia de desarrollo y la capacidad efectiva de financiación. Toda obligación permanente identificará costo recurrente, fuente estructural, operación, riesgos y obligaciones existentes. El presupuesto distinguirá funcionamiento, conservación y reposición de activos, inversión bruta, formación de capital neto, servicio de la deuda y obligaciones contingentes; la clasificación no podrá convertir artificialmente gasto recurrente en inversión. |
| Incentivo a la captura | 12. Integración ANC-ARQ-004 — arquitectura fiscal y capacidades nacionales, línea 270 | Artículo U. Independencia de la evaluación fiscal. La evaluación independiente de reglas fiscales y sostenibilidad contará con autonomía administrativa, presupuestaria y técnica, acceso oportuno a información y conceptos públicos motivados. Evaluará proyecciones, cumplimiento del marco, excepciones, deuda, contingentes y correspondencia entre gasto corriente, inversión y conservación. No formulará ni ejecutará el presupuesto ni sustituirá responsabilidad política. La ley establecerá selección plural, períodos escalonados, incompatibilidades, financiación suficiente, acceso a información y garantías contra captura; la designación no dependerá exclusivamente de la autoridad que formula el presupuesto. |
| Incentivo a la captura | 12. Integración ANC-ARQ-004 — arquitectura fiscal y capacidades nacionales, línea 262 | Artículo 357. Sistema General de Participaciones. El Sistema General de Participaciones garantizará financiación progresiva de competencias y continuidad de servicios esenciales, con criterios de equidad, población, brechas, costos, capacidades y resultados. La transición deberá armonizarse con la transferencia efectiva de competencias y los mandatos constitucionales vigentes. Los mecanismos de estabilización suavizarán choques transitorios sin subordinación política o fiscal discrecional; la referencia al Acto Legislativo 03 de 2024 y sus porcentajes deberá verificarse jurídicamente antes de cualquier consolidación. |

## Evaluación fiscal ANC-ARQ-004 — capa sintética

> Esta evaluación distingue controles declarados de validación formal. No equivale a SPEC-004 ni demuestra resistencia real.

- Estado: `PARTIAL`; validación formal SPEC-004: pendiente.

| Criterio | Estado sintético | Controles parciales | Controles faltantes |
|---|---|---|---|
| C1 — Consistencia fiscal | PARTIAL | classification_audit | ninguno |
| C2 — Consistencia institucional | PASS_SYNTHETIC | ninguno | ninguno |
| C3 — Consistencia social | PARTIAL | distributive_impact | ninguno |
| C4 — Consistencia territorial | PARTIAL | territorial_correspondence, territorial_transition | ninguno |
| C5 — Resistencia adversarial | PARTIAL | classification_audit, protected_funding, territorial_transition, maintenance_protection | formal_adversarial_validation |

| Escenario | Estado sintético | Vulnerabilidad | Salvaguarda |
|---|---|---|---|
| FIS-01 | PASS_SYNTHETIC | Una excepción mal delimitada puede prolongarse o desplazar ajustes a capacidades esenciales. | Excepción temporal, motivada, evaluada y con trayectoria de retorno. |
| FIS-02 | PASS_SYNTHETIC | Una mayoría puede crear obligaciones sin identificar responsabilidad ni financiación. | Evaluación fiscal pública y trazabilidad de la obligación. |
| FIS-03 | PARTIAL | La auditoría de reclasificación está parcial en el modelo. | Definiciones verificables, auditoría y corrección de clasificación. |
| FIS-04 | PARTIAL | El diagnóstico externo y la coordinación de respuesta están parciales. | Diagnóstico de exposición y mecanismos de respuesta. |
| FIS-05 | PASS_SYNTHETIC | El procedimiento de arbitraje necesita validación operativa. | Arbitraje del Jefe de Gobierno y responsabilidad política explícita. |
| FIS-06 | PARTIAL | Financiación y períodos escalonados están parciales. | Selección plural, financiación protegida, incompatibilidades y publicidad. |
| FIS-07 | PARTIAL | La correspondencia y la transición jurídica están parciales. | Correspondencia verificable entre competencias, recursos y capacidades. |
| FIS-08 | PARTIAL | La protección del mantenimiento está parcial. | Costo de ciclo de vida y protección presupuestaria del mantenimiento. |

[Informe fiscal detallado](anc/fiscal-report.md).


## Validación SPEC-004 — evidencia y escenarios

- Estado: `PARTIAL`; meta-tests: 18/18.
- Los snapshots EMP son descriptivos; los escenarios SYN no calibran payoffs ni demuestran causalidad.
- [Informe SPEC-004](../../SPEC-004/reports/report.md) y [salida máquina](../../SPEC-004/reports/machine-output.json).

| Gate | Estado | Salida |
|---|---|---|
| G0 | PASS | Mapa de documentos, hashes y versiones. |
| G1 | PASS | Requisitos clasificados con trazabilidad de fuente. |
| G2 | PASS | Ciclos: 0. |
| G3 | PASS | Inventario de escenarios MX, FIS y REC. |
| G4 | PASS | Registro EMP reproducible y descriptivo; validación causal y con microdatos pendiente. |
| G5 | PASS | 30 ejecuciones sintéticas de escenarios con supuestos y registros. |
| G6 | BLOCKED | REC-01 de recuperación sintética ejecutado; la recuperación independiente de la arquitectura real no está demostrada. |
| G7 | BLOCKED | Revisión jurídica especializada pendiente; no se afirma validación jurídica. |
| G8 | PASS | Reportes humano y máquina generados con hallazgos consistentes. |

| Criterio | Estado sintético | Estado formal | Distinción operativa |
|---|---|---|---|
| C1 — Consistencia fiscal | PARTIAL | PENDING | Gasto corriente permanente, conservación/mantenimiento, inversión bruta, formación de capital neto y obligaciones contingentes se evalúan por separado. |
| C2 — Consistencia institucional | PASS_SYNTHETIC | PENDING | Hacienda administra finanzas; Planeación formula estrategia; el Gobierno arbitra y responde políticamente; la autoridad fiscal independiente evalúa sin formular presupuesto. |
| C3 — Consistencia social | PARTIAL | PENDING | Capacidades habilitantes y derechos se protegen con evaluación distributiva, territorial e intergeneracional; las excepciones tienen límites y retorno. |
| C4 — Consistencia territorial | PARTIAL | PENDING | Competencias, recursos, capacidades de ejecución y estabilización territorial se relacionan sin desconocer el régimen constitucional vigente. |
| C5 — Resistencia adversarial | PARTIAL | PENDING | FIS-01 a FIS-08 registran escenario, secuencia, vulnerabilidad, consecuencia, salvaguardia y evidencia; la superación formal sigue pendiente. |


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
- La integración ANC-ARQ-004 es normativa preliminar y requiere revisión jurídica de concordancias y transición territorial.
- Los controles fiscales y escenarios FIS son supuestos sintéticos; PASS_SYNTHETIC no certifica operación real ni superación formal de SPEC-004.
- La evaluación deriva de controles declarados en el modelo; no verifica su operación jurídica ni institucional.
- PASS_SYNTHETIC no significa superación de SPEC-004 ni evidencia empírica de resistencia.
- La revisión de concordancias, del Acto Legislativo 03 de 2024 y de leyes orgánicas queda pendiente.
- No se ejecutaron microdatos, backtesting fiscal ni validación adversarial formal.
- Scenarios and payoffs are synthetic; no empirical institutional performance is claimed.
- Las series son contexto macro y fiscal descriptivo; no calibran payoffs ni demuestran causalidad.
- La cobertura de deuda, ingresos y gastos es parcial y depende del indicador y país.
- Las definiciones y actualizaciones pertenecen al Banco Mundial y a sus fuentes nacionales.
- Muestra acotada y no aleatoria; no permite estimar totales nacionales ni inferencias causales.
- La agregación no reconstruye redes de beneficiarios ni conflictos de interés.
- Los valores faltantes se excluyen del promedio y se contabilizan por separado.
- Se consultaron fuentes oficiales de Minhacienda, Banco de la República, DANE, V-Dem, OWID y Banco Mundial.
- La descarga directa de XLSX del MFMP 2026 fue bloqueada por Radware; no se eludió el control ni se versionó ese archivo.
- OWID/V-Dem no se incorporó como snapshot porque la descarga CSV devolvió 403 y el formulario oficial requiere datos de contacto; se deja como limitación documentada.
- Full legal review and some official downloads remain pending.
- Inferences are hypotheses and are not observations.

## Errores de ejecución

No se registraron errores de ejecución.

## Reproducción

```bash
python3 -B harness/SPEC-003/scripts/run_synthetic.py
python3 -B harness/SPEC-003/scripts/run_research.py
python3 -B -m unittest discover -s tests -v
```
