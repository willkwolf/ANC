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
- Fallas detectadas: 18.
- Vectores de mejora: 2.

[Informe ANC detallado](anc/security-report.md).

| Indicador | Valor |
|---|---:|
| Reglas evaluadas | 35 |
| Reglas ambiguas | 13 |
| Puntos únicos de fallo | 0 |
| Dependencias circulares | 0 |
| Incentivos cruzados | 5 |
| Brechas de memoria | 0 |
| Cobertura de detección | 0.1714 |
| Cobertura de control | 0.2857 |
| Integridad de la memoria | 1.0 |
| Riesgo de captura en el modelo | 0.19 |
| Fallas detectadas | 18 |

### Recomendaciones para ingeniería constitucional

| Hallazgo | Artículo/regla ANC | Problema | Mecanismo causal | Efectos no deseados | Corrección sugerida |
|---|---|---|---|---|---|
| Competencias ejecutivas pendientes | Artículo A. Separación de funciones ejecutivas | El artículo A separa las jefaturas, pero deja abierto el método de elección del Presidente y el alcance de sus facultades. | Si las competencias no están delimitadas, el Ejecutivo puede concentrar funciones y el control parlamentario puede volverse eludible. | Riesgo de captura institucional. | Revise el artículo A: defina las facultades del Presidente, los límites de la Jefatura de Gobierno y la relación entre ambas, sin presentar el método de elección como una decisión cerrada. |
| Investidura y censura con reglas abiertas | Artículo C. Investidura y sustitución del Gobierno | El artículo C establece la censura constructiva, pero deja abiertas las mayorías, los plazos y las garantías contra el bloqueo. | Si las reglas de investidura y sustitución no están delimitadas, una mayoría puede usar el procedimiento para concentrar el Gobierno o bloquear la alternancia. | Control parlamentario eludible y riesgo de captura. | Revise el artículo C: defina mayorías, plazos, candidato sucesor y límites a las mociones repetidas. |
| Disciplina de bancada sin límites completos | Artículo F. Disciplina de bancadas con garantías | El artículo F protege la disciplina de bancada, pero las sanciones todavía están pendientes de definición. | Si la disciplina no está tipificada y limitada, puede convertir el control político o el disenso legítimo en infracción. | Pérdida de fiscalización y riesgo de captura. | Revise el artículo F: defina sanciones previas, tipificadas, proporcionales, recurribles y compatibles con el debido proceso y los asuntos de conciencia. |
| Formato electoral todavía abierto | Artículo G. Neutralidad constitucional del formato de listas | El artículo G deja abiertos el formato de listas y los métodos de selección de candidaturas. | Si el formato electoral se confunde con la disciplina de Gobierno, la reforma puede alterar la representación sin resolver la responsabilidad de las coaliciones. | Riesgo de captura y de una representación incapaz de controlar al Gobierno. | Revise el artículo G: mantenga la neutralidad del formato, defina principios de pluralismo, democracia interna y transparencia, y deje la modalidad electoral para evaluación legislativa. |
| Selección de autoridades de control pendiente | Artículo N. Selección independiente de autoridades de control | El artículo N exige selección independiente, pero el método para la Fiscal y la Procuraduría todavía está abierto. | Si la nominación depende de quien será investigado, el control de conflictos puede volverse eludible. | Captura de autoridades de control y riesgo de captura. | Revise el artículo N: defina convocatoria pública, evaluación plural, declaraciones de intereses y control de conflictos, sin copiar mecánicamente un procedimiento para ambas instituciones. |
| Excepciones y seguridad por precisar | Artículo Q. Control de excepciones y seguridad | El artículo Q controla las excepciones, pero los protocolos de auditoría y terminación todavía necesitan precisión. | Si la reserva de seguridad impide reconstruir decisiones y recursos, el control puede volverse eludible. | Riesgo de normalización de poderes extraordinarios. | Revise el artículo Q: defina causal, duración, terminación y auditoría de recursos, preservando la protección de fuentes y métodos. |
| Evaluación de resultados con acceso y memoria pendientes | Artículo 343. Evaluación independiente de resultados | El artículo 343 exige evaluación independiente, pero el modelo todavía necesita precisar acceso a información y conservación de metodología. | Si la evaluación no conserva evidencia y acceso oportuno, sus conceptos pueden ser difíciles de contrastar. | Riesgo de evaluación no verificable. | Revise el artículo 343: defina acceso a información, metodología pública y expedientes de evaluación. |
| Clasificación presupuestaria susceptible de manipulación | Artículo 346. Presupuesto, clasificación y consistencia fiscal | El artículo 346 distingue categorías, pero la auditoría de reclasificación entre funcionamiento e inversión queda parcial. | Si la clasificación no es auditable, una mayoría puede presentar gasto corriente como inversión y eludir la regla de oro. | Manipulación presupuestaria y debilitamiento de la regla fiscal. | Revise el artículo 346: defina definiciones contables verificables, auditoría y corrección de reclasificaciones. |
| Obligaciones fiscales sin seguimiento completo | Artículo 347. Obligaciones, financiación y pasivos contingentes | El artículo 347 exige identificación de costos y fuentes, pero el seguimiento de obligaciones creadas por otras ramas requiere procedimiento. | Si las obligaciones no se registran de forma reconstruible, la responsabilidad política puede diluirse. | Obligaciones no atribuidas y riesgos fiscales no visibles. | Revise el artículo 347: establezca un registro público de obligaciones, responsables y fuentes de financiación. |
| Correspondencia territorial pendiente de validación | Artículo 356. Distribución de competencias, recursos y capacidades territoriales | El artículo 356 exige correspondencia entre competencias y recursos, pero la transición y los costos de operación requieren revisión jurídica y técnica. | Si las transferencias no incluyen capacidades y costos de ciclo de vida, los territorios pueden recibir obligaciones sin capacidad de ejecución. | Descentralización no efectiva y continuidad de servicios en riesgo. | Revise el artículo 356: vincule transferencia de competencias, recursos, capacidades y evaluación de costos. |
| Transición de participaciones sin verificación suficiente | Artículo 357. Sistema General de Participaciones y transición | El artículo 357 propone estabilización, pero la referencia al Acto Legislativo 03 de 2024 y los porcentajes requieren verificación jurídica. | Si la transición no respeta mandatos vigentes, los mecanismos de suavización pueden producir subordinación o pérdida de recursos. | Conflicto territorial y discontinuidad de servicios. | Revise el artículo 357: verifique concordancias, transición y criterios objetivos antes de consolidar el texto. |
| Regla fiscal con controles de clasificación y excepción parciales | Artículo S. Regla fiscal estructural, contracíclica y de inversión neta | El artículo S formula las tres reglas, pero la auditoría de capital neto y la duración de excepciones necesitan controles operativos. | Si las categorías o excepciones no se auditan, el marco puede volverse procíclico o permanente. | Riesgo de manipulación fiscal y pérdida de capacidades. | Revise el artículo S: implemente auditoría de capital neto, evaluación de excepciones y senda de retorno. |
| Coordinación entre Hacienda y Planeación por precisar | Artículo T. Coordinación económica, respuesta externa y responsabilidad política | El artículo T asigna competencias y arbitraje, pero los mecanismos de resolución de discrepancias requieren procedimiento y trazabilidad. | Si el Consejo no deja constancia de discrepancias, el arbitraje puede convertirse en veto informal. | Conflicto institucional sin responsabilidad identificable. | Revise el artículo T: defina arbitraje, publicación de discrepancias y límites de competencia. |
| Incentivo de la mayoría en la investidura | Artículo C. Investidura y sustitución del Gobierno — incentivo de la mayoría | El modelo representa un beneficio mayor de la mayoría al capturar el Gobierno que el costo de ser detectada. | Si el beneficio de controlar el Gobierno supera el costo de detección, la mayoría puede debilitar los controles que debería respetar. | Coalición de captura. | Revise el artículo C y el régimen de control: fortalezca la detección independiente y haga que el beneficio de captura no supere el costo de ser detectado. |
| Incentivo del Ejecutivo sobre autoridades de control | Artículo N. Selección independiente de autoridades de control — incentivo del Ejecutivo | El modelo representa un beneficio del Ejecutivo al influir en las autoridades de control que supera el costo de ser detectado. | Si el Ejecutivo puede beneficiar a quienes vigila sin un costo suficiente de detección, puede debilitar su independencia. | Coalición de captura. | Revise el artículo N y el régimen de nombramientos: fortalezca la detección independiente y reduzca el beneficio de influencia sobre las autoridades de control. |
| Incentivo a la captura | Artículo 346. Presupuesto, clasificación y consistencia fiscal — incentivo de la mayoría | El artículo 346 presenta una debilidad de tipo Incentivo a la captura. | payoff de captura superior al costo de detección → coalición de captura | coalición de captura | Revise el artículo 346 y el incentivo de la mayoría: fortalezca la detección independiente para que el beneficio de captura no supere el costo de ser detectado. |
| Incentivo a la captura | Artículo U. Independencia y capacidad operativa de la evaluación fiscal — incentivo del Ejecutivo | El artículo U presenta una debilidad de tipo Incentivo a la captura. | payoff de captura superior al costo de detección → coalición de captura | coalición de captura | Revise el artículo U y el incentivo del Ejecutivo: fortalezca la detección independiente para que el beneficio de captura no supere el costo de ser detectado. |
| Incentivo a la captura | Artículo 357. Sistema General de Participaciones y transición — incentivo de la coalición | El artículo 357 presenta una debilidad de tipo Incentivo a la captura. | payoff de captura superior al costo de detección → coalición de captura | coalición de captura | Revise el artículo 357 y el incentivo de la coalición: fortalezca la detección independiente para que el beneficio de captura no supere el costo de ser detectado. |

#### Texto exacto del input asociado a los hallazgos

| Hallazgo | Ubicación en el input | Texto exacto del bloque |
|---|---|---|
| Competencias ejecutivas pendientes | 4. Bases normativas preliminares, línea 122 | Artículo A. Separación de funciones ejecutivas. La organización del Ejecutivo distinguirá la Jefatura de Estado de la dirección política del Gobierno. La Constitución determinará las competencias, límites, responsabilidades y relaciones entre ambas autoridades, preservando la continuidad institucional y la responsabilidad democrática. |
| Investidura y censura con reglas abiertas | 4. Bases normativas preliminares, línea 126 | Artículo C. Investidura y sustitución del Gobierno. La investidura del Primer Ministro requerirá la aprobación de la Cámara. La pérdida de confianza que produzca la sustitución del Gobierno se tramitará mediante moción de censura constructiva, que identificará simultáneamente al sucesor. La ley y el reglamento establecerán mayorías, plazos y garantías contra el bloqueo. |
| Disciplina de bancada sin límites completos | 4. Bases normativas preliminares, línea 132 | Artículo F. Disciplina de bancadas con garantías. La disciplina de bancada se ejercerá conforme a decisiones democráticas, previamente definidas y públicas. Su alcance será diferenciado según la materia y no podrá anular las funciones de control político, las garantías de representación ni los asuntos de conciencia. Las sanciones respetarán tipicidad, proporcionalidad, defensa e impugnación. |
| Formato electoral todavía abierto | 4. Bases normativas preliminares, línea 134 | Artículo G. Neutralidad constitucional del formato de listas. La Constitución garantizará pluralismo, democracia interna, transparencia y responsabilidad de los partidos. La modalidad de listas y mecanismos de selección de candidaturas será definida por el legislador dentro de esos principios, previa evaluación de sus efectos sobre representación, competencia y gobernabilidad. |
| Selección de autoridades de control pendiente | 4. Bases normativas preliminares, línea 148 | Artículo N. Selección independiente de autoridades de control. La selección de las autoridades de investigación y vigilancia se realizará mediante procedimientos públicos, plurales, objetivos y sujetos a incompatibilidades, declaración de intereses, evaluación de mérito y control de conflictos. Ninguna autoridad sometida a su vigilancia tendrá poder unilateral de nominación. |
| Excepciones y seguridad por precisar | 4. Bases normativas preliminares, línea 154 | Artículo Q. Control de excepciones y seguridad. Los estados de excepción deberán identificar causal, ámbito, duración, medidas, controles y condiciones de terminación. Las competencias extraordinarias no se extenderán a materias no habilitadas. La información de seguridad legalmente reservada será auditable por autoridades competentes bajo protocolos de protección. |
| Evaluación de resultados con acceso y memoria pendientes | 12. Integración ANC-ARQ-004 — arquitectura fiscal y capacidades nacionales, línea 359 | Artículo 343. Evaluación independiente de resultados. La entidad nacional de planeación organizará los sistemas de evaluación de gestión y resultados en los términos que establezca la ley. La evaluación independiente tendrá acceso oportuno a la información, metodología pública y reproducible, publicación de supuestos, indicadores, limitaciones y resultados, y capacidad para contrastar evaluaciones de las entidades ejecutoras. Distinguirá resultados fiscales, sociales, productivos, ambientales y territoriales, e incorporará análisis distributivo e intergeneracional y costos de ciclo de vida. Ninguna entidad ejecutora monopolizará la evaluación definitiva de sus propios resultados. Los organismos territoriales de planeación conservarán sus competencias de evaluación. Cada evaluación generará un expediente versionado que permita reconstruir datos, método, responsables, cambios y conclusiones. La evaluación no tendrá poder de veto sobre decisiones presupuestarias o de política pública. |
| Clasificación presupuestaria susceptible de manipulación | 12. Integración ANC-ARQ-004 — arquitectura fiscal y capacidades nacionales, línea 361 | Artículo 346. Presupuesto, clasificación y consistencia fiscal. El Presupuesto General de la Nación será consistente con las obligaciones constitucionales, el marco fiscal, la estrategia de desarrollo y la capacidad efectiva de financiación. La ley orgánica establecerá una clasificación homogénea y conciliable entre presupuesto, contabilidad pública y estadísticas fiscales que distinga, como mínimo: (a) funcionamiento y gasto corriente recurrente; (b) conservación, mantenimiento preventivo, rehabilitación y reposición de activos; (c) inversión bruta y adquisición o formación de activos; (d) depreciación, deterioro, bajas y disposiciones de activos; (e) formación de capital neto; (f) servicio de la deuda; y (g) obligaciones contingentes. El mantenimiento ordinario no se reclasificará como inversión. Una rehabilitación solo podrá capitalizarse cuando cumpla criterios técnicos verificables de aumento de vida útil, capacidad o funcionalidad y exista soporte en el registro de activos. El capital neto se calculará con metodología uniforme que concilie inversión bruta, depreciación, deterioro y bajas, conforme a estándares de contabilidad pública y a la naturaleza del activo. Toda reclasificación deberá conservar asiento de origen, justificación, responsable, soporte técnico y efecto fiscal. La autoridad fiscal independiente y los órganos de control podrán auditar muestras y operaciones de riesgo; las clasificaciones incorrectas darán lugar a corrección presupuestaria y contable, publicación de la rectificación y determinación de responsabilidades conforme a la ley. Ninguna categoría contable constituirá por sí sola autorización de endeudamiento. |
| Obligaciones fiscales sin seguimiento completo | 12. Integración ANC-ARQ-004 — arquitectura fiscal y capacidades nacionales, línea 363 | Artículo 347. Obligaciones, financiación y pasivos contingentes. El proyecto de presupuesto contendrá la totalidad de gastos, obligaciones y compromisos fiscales de la vigencia y expondrá sus fuentes, supuestos macroeconómicos, costos recurrentes y riesgos. Toda nueva obligación permanente identificará fuente estructural suficiente, costo de operación, mantenimiento, reposición y efectos sobre obligaciones existentes. Cuando los ingresos legalmente autorizados sean insuficientes, el Gobierno presentará de manera explícita las medidas de ingreso o ajuste del gasto necesarias, con evaluación de sus efectos distributivos y territoriales; la aprobación presupuestaria no convertirá una fuente incierta o transitoria en financiación estructural. La ley establecerá un registro consolidado, interoperable y auditable de garantías, asociaciones público-privadas, litigios, pensiones, compromisos contractuales plurianuales y demás pasivos contingentes, con valoración, probabilidad, exposición máxima, responsable y actualización. Las iniciativas legislativas que creen obligaciones fiscales incorporarán memoria de impacto fiscal y distributivo; su ausencia dará lugar a subsanación y publicidad, sin suprimir las competencias constitucionales de iniciativa, deliberación y aprobación presupuestaria. |
| Correspondencia territorial pendiente de validación | 12. Integración ANC-ARQ-004 — arquitectura fiscal y capacidades nacionales, línea 367 | Artículo 356. Distribución de competencias, recursos y capacidades territoriales. La ley orgánica, a iniciativa del Gobierno, distribuirá las competencias entre la Nación, los departamentos, distritos, municipios y entidades territoriales indígenas y organizará el Sistema General de Participaciones. No se descentralizarán competencias sin asignación previa de recursos fiscales suficientes para su ejercicio, ni se asignarán recursos del Sistema a una entidad beneficiaria sin la correspondiente competencia descentralizada. Toda transferencia deberá contar con una matriz pública de competencia, servicio, población, costo estándar y diferencial, fuente, monto, calendario, capacidad administrativa, personal, infraestructura, sistemas de información, contratación, recaudo propio, riesgos y resultados esperados. La suficiencia no se presumirá por la sola transferencia nominal de recursos: se verificará la capacidad efectiva de ejecutar y sostener el servicio. La transferencia de recursos, responsabilidades de gasto y competencias será gradual, simultánea y equivalente, compatible con la sostenibilidad fiscal y la regla fiscal. La ley orgánica definirá acompañamiento técnico, fortalecimiento institucional, gradualidad diferenciada y mecanismos de concurrencia temporal, sin vaciar la autonomía territorial ni duplicar funciones. La Nación no podrá descargar obligaciones sin financiación ni conservar recursos sin competencia o responsabilidad identificable. Cada transferencia tendrá acta de entrega, línea base, responsable, cronograma, indicadores y mecanismo de corrección. |
| Transición de participaciones sin verificación suficiente | 12. Integración ANC-ARQ-004 — arquitectura fiscal y capacidades nacionales, línea 369 | Artículo 357. Sistema General de Participaciones y transición. El Sistema General de Participaciones tendrá como meta la participación equivalente al 39,5 % de los ingresos corrientes de la Nación, en los términos y con la transición establecidos por el Acto Legislativo 03 de 2024 y las normas que lo desarrollen. La transición de doce años se contará a partir del año siguiente a la expedición de la ley orgánica de competencias prevista en el artículo 356, y el incremento no podrá comenzar antes de 2027. Una vez expedida dicha ley, el incremento anual corresponderá a la duodécima parte de la diferencia entre la meta del 39,5 % y el porcentaje de ingresos corrientes destinado al Sistema en el año de entrada en vigor de la ley de competencias. Hasta la expedición de la ley orgánica, se aplicará la fórmula transitoria vigente basada en el promedio de la variación porcentual de los ingresos corrientes de la Nación de los cuatro años anteriores, incluido el aforo del presupuesto en ejecución. Los recursos asignados a sectores priorizados conservarán las garantías de destinación y no regresividad previstas en el régimen vigente. La distribución considerará competencias, población, brechas, costos, ruralidad, diversidad territorial, capacidades institucionales y resultados; las entidades con menores capacidades recibirán mayor gradualidad, acompañamiento y fortalecimiento. La ley podrá establecer mecanismos transparentes de estabilización de la prestación de servicios frente a choques transitorios de ingresos, sin alterar la fórmula constitucional, crear discrecionalidad política en la asignación ni trasladar riesgos sin financiación. Toda modificación de competencias o de la senda de transferencias deberá publicar su impacto fiscal, territorial y de ejecución. |
| Regla fiscal con controles de clasificación y excepción parciales | 12. Integración ANC-ARQ-004 — arquitectura fiscal y capacidades nacionales, línea 373 | Artículo S. Regla fiscal estructural, contracíclica y de inversión neta. La política fiscal se regirá por un marco estructural, plurianual, transparente y contracíclico que considere ciclo económico, ingresos permanentes y extraordinarios, deuda, servicio, obligaciones contingentes, inversión, conservación y riesgos externos. Los gastos corrientes permanentes requerirán fuentes estructurales, sin exigir equilibrio anual ni impedir estabilización durante recesiones o choques. La regla de oro solo permitirá financiar con deuda la formación neta de capital público cuando la evaluación demuestre beneficio económico o social intergeneracional, sostenibilidad, capacidad de ejecución y financiación de operación, mantenimiento y reposición. La inversión neta descontará depreciación, deterioro y bajas conforme a metodología uniforme; no todo gasto denominado inversión constituirá formación de capital. La conservación de activos esenciales tendrá prioridad explícita en la programación y su postergación requerirá evaluación del costo de ciclo de vida y del riesgo de interrupción del servicio. Las excepciones identificarán choque, causal, alcance, duración, autoridad responsable, costo, efectos distributivos y territoriales, controles, hitos de seguimiento y senda de retorno. Toda prórroga requerirá evaluación independiente y autorización conforme a la ley; no se encadenarán excepciones para convertirlas en régimen ordinario. La ley fijará parámetros y metodologías sin petrificar porcentajes invariables de deuda o déficit en la Constitución. |
| Coordinación entre Hacienda y Planeación por precisar | 12. Integración ANC-ARQ-004 — arquitectura fiscal y capacidades nacionales, línea 375 | Artículo T. Coordinación económica, respuesta externa y responsabilidad política. El Gobierno dirigirá la política económica y responderá políticamente por su consistencia. Hacienda administrará ingresos, endeudamiento, tesorería, presupuesto, riesgos fiscales y pasivos contingentes. Planeación Económica formulará estrategia, estructurará inversiones, coordinará desarrollo territorial y evaluará capacidades. El Jefe de Gobierno resolverá discrepancias mediante decisión motivada y pública, sin veto unilateral de Hacienda o Planeación. El Consejo de Estrategia Económica y Fiscal, presidido por el Jefe de Gobierno, coordinará escenarios, riesgos y respuestas y publicará actas, alternativas, disensos y responsables. Ante choques externos relevantes, el Consejo activará una evaluación conjunta de exposición cambiaria, vencimientos y moneda de la deuda, concentración de importaciones críticas, dependencia tecnológica, precios de energía y alimentos, ingresos externos y riesgos de financiación; propondrá medidas fiscales, productivas, comerciales y de protección de servicios esenciales con responsables, costos, duración e indicadores. Esta coordinación respetará la autonomía constitucional del Banco de la República y no podrá impartirle instrucciones sobre sus decisiones monetarias o cambiarias. Las decisiones y discrepancias quedarán en expediente versionado. |
| Incentivo de la mayoría en la investidura | 4. Bases normativas preliminares, línea 126 | Artículo C. Investidura y sustitución del Gobierno. La investidura del Primer Ministro requerirá la aprobación de la Cámara. La pérdida de confianza que produzca la sustitución del Gobierno se tramitará mediante moción de censura constructiva, que identificará simultáneamente al sucesor. La ley y el reglamento establecerán mayorías, plazos y garantías contra el bloqueo. |
| Incentivo del Ejecutivo sobre autoridades de control | 4. Bases normativas preliminares, línea 148 | Artículo N. Selección independiente de autoridades de control. La selección de las autoridades de investigación y vigilancia se realizará mediante procedimientos públicos, plurales, objetivos y sujetos a incompatibilidades, declaración de intereses, evaluación de mérito y control de conflictos. Ninguna autoridad sometida a su vigilancia tendrá poder unilateral de nominación. |
| Incentivo a la captura | 12. Integración ANC-ARQ-004 — arquitectura fiscal y capacidades nacionales, línea 361 | Artículo 346. Presupuesto, clasificación y consistencia fiscal. El Presupuesto General de la Nación será consistente con las obligaciones constitucionales, el marco fiscal, la estrategia de desarrollo y la capacidad efectiva de financiación. La ley orgánica establecerá una clasificación homogénea y conciliable entre presupuesto, contabilidad pública y estadísticas fiscales que distinga, como mínimo: (a) funcionamiento y gasto corriente recurrente; (b) conservación, mantenimiento preventivo, rehabilitación y reposición de activos; (c) inversión bruta y adquisición o formación de activos; (d) depreciación, deterioro, bajas y disposiciones de activos; (e) formación de capital neto; (f) servicio de la deuda; y (g) obligaciones contingentes. El mantenimiento ordinario no se reclasificará como inversión. Una rehabilitación solo podrá capitalizarse cuando cumpla criterios técnicos verificables de aumento de vida útil, capacidad o funcionalidad y exista soporte en el registro de activos. El capital neto se calculará con metodología uniforme que concilie inversión bruta, depreciación, deterioro y bajas, conforme a estándares de contabilidad pública y a la naturaleza del activo. Toda reclasificación deberá conservar asiento de origen, justificación, responsable, soporte técnico y efecto fiscal. La autoridad fiscal independiente y los órganos de control podrán auditar muestras y operaciones de riesgo; las clasificaciones incorrectas darán lugar a corrección presupuestaria y contable, publicación de la rectificación y determinación de responsabilidades conforme a la ley. Ninguna categoría contable constituirá por sí sola autorización de endeudamiento. |
| Incentivo a la captura | 12. Integración ANC-ARQ-004 — arquitectura fiscal y capacidades nacionales, línea 377 | Artículo U. Independencia y capacidad operativa de la evaluación fiscal. La autoridad fiscal independiente contará con autonomía técnica, administrativa y presupuestaria, acceso oportuno a información y publicación de conceptos, metodologías, supuestos y datos reproducibles. Evaluará proyecciones, deuda, obligaciones contingentes, cumplimiento de la regla, excepciones, reclasificaciones y riesgos distributivos e intergeneracionales, sin formular ni ejecutar el presupuesto ni ejercer veto sobre decisiones democráticas. Su selección se realizará mediante procedimiento público y plural, con evaluación de mérito, declaración de intereses, incompatibilidades y control de conflictos. Los períodos serán escalonados, no coincidirán con el ciclo presidencial y no serán renovables; la ley definirá el calendario de renovación para impedir que una sola mayoría sustituya simultáneamente a sus integrantes. La financiación se sustentará en un plan técnico plurianual y una apropiación identificable en el presupuesto; cualquier reducción extraordinaria deberá motivarse, publicarse y someterse a revisión independiente, sin perjuicio de los controles fiscales generales. La autoridad conservará expedientes versionados de nombramientos, metodologías, advertencias, informes, respuestas oficiales y seguimiento. La Contraloría auditará el uso de sus recursos sin dirigir sus conclusiones técnicas. |
| Incentivo a la captura | 12. Integración ANC-ARQ-004 — arquitectura fiscal y capacidades nacionales, línea 369 | Artículo 357. Sistema General de Participaciones y transición. El Sistema General de Participaciones tendrá como meta la participación equivalente al 39,5 % de los ingresos corrientes de la Nación, en los términos y con la transición establecidos por el Acto Legislativo 03 de 2024 y las normas que lo desarrollen. La transición de doce años se contará a partir del año siguiente a la expedición de la ley orgánica de competencias prevista en el artículo 356, y el incremento no podrá comenzar antes de 2027. Una vez expedida dicha ley, el incremento anual corresponderá a la duodécima parte de la diferencia entre la meta del 39,5 % y el porcentaje de ingresos corrientes destinado al Sistema en el año de entrada en vigor de la ley de competencias. Hasta la expedición de la ley orgánica, se aplicará la fórmula transitoria vigente basada en el promedio de la variación porcentual de los ingresos corrientes de la Nación de los cuatro años anteriores, incluido el aforo del presupuesto en ejecución. Los recursos asignados a sectores priorizados conservarán las garantías de destinación y no regresividad previstas en el régimen vigente. La distribución considerará competencias, población, brechas, costos, ruralidad, diversidad territorial, capacidades institucionales y resultados; las entidades con menores capacidades recibirán mayor gradualidad, acompañamiento y fortalecimiento. La ley podrá establecer mecanismos transparentes de estabilización de la prestación de servicios frente a choques transitorios de ingresos, sin alterar la fórmula constitucional, crear discrecionalidad política en la asignación ni trasladar riesgos sin financiación. Toda modificación de competencias o de la senda de transferencias deberá publicar su impacto fiscal, territorial y de ejecución. |

## Evaluación fiscal ANC-ARQ-004 — capa sintética

> Esta evaluación distingue controles declarados de validación formal. No equivale a SPEC-004 ni demuestra resistencia real.

- Estado: `PARTIAL`; validación formal SPEC-004: pendiente.

| Criterio | Estado sintético | Controles parciales | Controles faltantes |
|---|---|---|---|
| C1 — Consistencia fiscal | PASS_SYNTHETIC | ninguno | ninguno |
| C2 — Consistencia institucional | PASS_SYNTHETIC | ninguno | ninguno |
| C3 — Consistencia social | PASS_SYNTHETIC | ninguno | ninguno |
| C4 — Consistencia territorial | PASS_SYNTHETIC | ninguno | ninguno |
| C5 — Resistencia adversarial | PARTIAL | independent_capture_detection | formal_adversarial_validation |

| Escenario | Estado sintético | Vulnerabilidad | Salvaguarda |
|---|---|---|---|
| FIS-01 | PASS_SYNTHETIC | Una excepción mal delimitada puede prolongarse o desplazar ajustes a capacidades esenciales. | Excepción temporal, motivada, evaluada y con trayectoria de retorno. |
| FIS-02 | PASS_SYNTHETIC | Una mayoría puede crear obligaciones sin identificar responsabilidad ni financiación. | Evaluación fiscal pública y trazabilidad de la obligación. |
| FIS-03 | PASS_SYNTHETIC | La clasificación puede manipularse si el registro de activos, la depreciación y la auditoría no son independientes o no dejan rastro de corrección. | Catálogo homogéneo, conciliación presupuesto-contabilidad-estadísticas, registro de activos, auditoría independiente, rectificación publicada y determinación de responsabilidades. |
| FIS-04 | PASS_SYNTHETIC | Un choque externo puede combinar depreciación, deuda en moneda extranjera, concentración de importaciones y presión sobre precios e ingresos. | Registro de exposición, pruebas de estrés y plan coordinado de Hacienda y Planeación con responsables, costos, duración e indicadores; respeto a la autonomía del Banco de la República. |
| FIS-05 | PASS_SYNTHETIC | El procedimiento de arbitraje necesita validación operativa. | Arbitraje del Jefe de Gobierno y responsabilidad política explícita. |
| FIS-06 | PASS_SYNTHETIC | Una mayoría puede reducir recursos o sustituir simultáneamente integrantes de la autoridad fiscal y comprometer su independencia. | Selección pública plural, períodos no renovables y escalonados, financiación identificable y protegida contra represalias, incompatibilidades, publicidad y auditoría de recursos. |
| FIS-07 | PASS_SYNTHETIC | Una transferencia nominal puede no corresponder al costo del servicio ni a la capacidad administrativa, técnica y operativa de la entidad receptora. | Matriz previa de competencias, costo, fuente, capacidad, cronograma, fortalecimiento, gradualidad diferenciada y evaluación; transferencia gradual, simultánea y equivalente conforme a los artículos 356 y 357. |
| FIS-08 | PASS_SYNTHETIC | Los proyectos nuevos pueden desplazar mantenimiento y generar deterioro, costos futuros o interrupción de servicios. | Costo de ciclo de vida, registro del estado de activos, mantenimiento preventivo programado, evaluación del mantenimiento diferido y justificación pública de cualquier postergación. |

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
| C1 — Consistencia fiscal | PASS_SYNTHETIC | PENDING | Gasto corriente permanente, conservación/mantenimiento, inversión bruta, formación de capital neto y obligaciones contingentes se evalúan por separado. |
| C2 — Consistencia institucional | PASS_SYNTHETIC | PENDING | Hacienda administra finanzas; Planeación formula estrategia; el Gobierno arbitra y responde políticamente; la autoridad fiscal independiente evalúa sin formular presupuesto. |
| C3 — Consistencia social | PASS_SYNTHETIC | PENDING | Capacidades habilitantes y derechos se protegen con evaluación distributiva, territorial e intergeneracional; las excepciones tienen límites y retorno. |
| C4 — Consistencia territorial | PASS_SYNTHETIC | PENDING | Competencias, recursos, capacidades de ejecución y estabilización territorial se relacionan sin desconocer el régimen constitucional vigente. |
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
- Los valores de ambigüedad, memoria y payoffs son supuestos sintéticos para ejercitar el harness; no son mediciones empíricas del anteproyecto.
- El artículo P incorpora custodia distribuida entre tres dominios administrativos independientes, copias inmutables, portabilidad y separación de planos de administración; la recuperación real sigue sin demostrarse hasta ejecutar REC-01 con infraestructura y custodios reales.
- Las dependencias y los incentivos son hipótesis de estrés; no describen operaciones de Estados reales ni prueban captura.
- La integración ANC-ARQ-004 y las correcciones 0.3 son propuestas normativas preliminares; la verificación documental no sustituye una revisión jurídica integral.
- Los escenarios FIS y las métricas permanecen sintéticos; PASS_SYNTHETIC no certifica operación real ni superación formal de SPEC-004.
- Los payoffs y costos de detección no se alteran sin calibración empírica; las salvaguardas normativas no prueban por sí mismas que el incentivo real de captura haya sido neutralizado.
- La arquitectura territorial de la versión 0.4 incorpora cuencas, subcuencas, microcuencas y acuíferos como unidades funcionales de planeación y cooperación; esto no cambia automáticamente entidades territoriales, límites administrativos ni títulos de propiedad.
- La representación de consejos de cuenca, los mecanismos de compensación, la delimitación de competencias y las propuestas de política criminal son diseños normativos preliminares; no están validados jurídica ni empíricamente.
- Los valores de ambigüedad añadidos para W–Z son parámetros sintéticos del harness, no mediciones de riesgo, legitimidad ni desempeño de instituciones reales.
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
