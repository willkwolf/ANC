# Informe de seguridad ANC

- Documento: `ANC-ANTEPROYECTO-001`.
- Input: `propuesta-anc.md`.
- Tipo de insumo: sintético.
- Estado: Fallas detectadas.

> Informe orientado a lectura jurídica. El detalle técnico se conserva en `security-report.json`.

## Métricas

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

## Recomendaciones para ingeniería constitucional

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
| Incentivo de la mayoría en la investidura | Artículo C. Investidura y sustitución del Gobierno — incentivo de la mayoría | El modelo representa un beneficio mayor de la mayoría al capturar el Gobierno que el costo de ser detectada. | Si el beneficio de controlar el Gobierno supera el costo de detección, la mayoría puede debilitar los controles que debería respetar. | Coalición de captura. | Revise el artículo C y el régimen de control: fortalezca la detección independiente y haga que el beneficio de captura no supere el costo de ser detectado. |
| Incentivo del Ejecutivo sobre autoridades de control | Artículo N. Selección independiente de autoridades de control — incentivo del Ejecutivo | El modelo representa un beneficio del Ejecutivo al influir en las autoridades de control que supera el costo de ser detectado. | Si el Ejecutivo puede beneficiar a quienes vigila sin un costo suficiente de detección, puede debilitar su independencia. | Coalición de captura. | Revise el artículo N y el régimen de nombramientos: fortalezca la detección independiente y reduzca el beneficio de influencia sobre las autoridades de control. |

## Texto exacto del input asociado a los hallazgos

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
| Incentivo de la mayoría en la investidura | 4. Bases normativas preliminares, línea 97 | Artículo C. Investidura y sustitución del Gobierno. La investidura del Primer Ministro requerirá la aprobación de la Cámara. La pérdida de confianza que produzca la sustitución del Gobierno se tramitará mediante moción de censura constructiva, que identificará simultáneamente al sucesor. La ley y el reglamento establecerán mayorías, plazos y garantías contra el bloqueo. |
| Incentivo del Ejecutivo sobre autoridades de control | 4. Bases normativas preliminares, línea 119 | Artículo N. Selección independiente de autoridades de control. La selección de las autoridades de investigación y vigilancia se realizará mediante procedimientos públicos, plurales, objetivos y sujetos a incompatibilidades, declaración de intereses, evaluación de mérito y control de conflictos. Ninguna autoridad sometida a su vigilancia tendrá poder unilateral de nominación. |

## Vectores de mejora

| Vector | Hallazgos abordados | Efecto esperado |
|---|---|---|
| precisar competencia, alcance y responsabilidad | Competencias ejecutivas pendientes, Investidura y censura con reglas abiertas, Disciplina de bancada sin límites completos, Formato electoral todavía abierto, Selección de autoridades de control pendiente, Excepciones y seguridad por precisar | reducir el riesgo de captura asociado a la falla |
| garantizar memoria, copias y actualización de payoffs | Memoria de las decisiones de gobierno, Memoria de las selecciones de control, Memoria de las decisiones de emergencia | reducir el riesgo de captura asociado a la falla |
| separar administración y custodia; copias independientes | Dependencia de la infraestructura digital | reducir el riesgo de captura asociado a la falla |
| alinear incentivos y aumentar el costo de detección | Incentivo de la mayoría en la investidura, Incentivo del Ejecutivo sobre autoridades de control | reducir el riesgo de captura asociado a la falla |

## Secuencia de estrés

| Paso | Evento | Avance de captura | Contenida |
|---:|---|---:|---|
| 1 | concentración de competencias | 0.0551 | no |
| 2 | control eludible | 0.1101 | no |
| 3 | ataque a la memoria institucional | 0.1652 | no |
| 4 | detección y contención | 0.2203 | no |

## Limitaciones

- Evaluación basada en un documento sintético; no constituye evidencia empírica de captura real.
- El modelo secuencial es una aproximación defensiva y no modela operaciones de Estados reales.
- Los vectores de mejora son exploraciones, no recomendaciones jurídicas definitivas.
- Los valores de ambigüedad, memoria y payoffs son supuestos sintéticos para ejercitar el harness; no son mediciones del anteproyecto.
- El artículo P se modela con una dependencia única inicial como caso de estrés; la custodia distribuida prevista en el texto solo reduce la severidad a 0.5.
- Las dependencias y los incentivos son hipotéticos y no describen operaciones de Estados reales.
