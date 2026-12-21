# SPEC-004 — Certificado de ejecución y hallazgos

- Estado: `PARTIAL`.
- Versión del harness: `0.2.0`.
- Fecha de ejecución: `2026-12-21T23:26:26.068717+00:00`.

> La ejecución sintética no certifica una arquitectura constitucional ni sustituye evidencia empírica, histórica o jurídica.

## 1. Certificado de ejecución

| Contador | Valor |
|---|---:|
| cases_indexed | 13 |
| cases_prepared | 13 |
| cases_executed | 13 |
| cases_passed | 3 |
| cases_failed | 10 |
| cases_blocked | 0 |
| cases_skipped | 0 |
| cases_invalidated_missing_evidence | 0 |
| experiments_executed | 5 |
| empirical_experiments_completed | 0 |
| scenario_runs_executed | 30 |
| historical_replays_executed | 0 |
| empirical_datasets_descriptivos | 2 |

## 2. Gates de aceptación

| Gate | Estado | Alcance | Salida | Limitaciones |
|---|---|---|---|---|
| G0 | PASS | general | Mapa de documentos, hashes y versiones. | ninguna |
| G1 | PASS | general | Requisitos clasificados con trazabilidad de fuente. | ninguna |
| G2 | PASS | general | Ciclos: 0. | ninguna |
| G3 | PASS | general | Inventario de escenarios MX, FIS y REC. | ninguna |
| G4 | PASS | DESCRIPTIVE_ONLY | Registro EMP reproducible y descriptivo; validación causal y con microdatos pendiente. | Las series son contexto macro y fiscal descriptivo; no calibran payoffs ni demuestran causalidad.; La cobertura de deuda, ingresos y gastos es parcial y depende del indicador y país.; Las definiciones y actualizaciones pertenecen al Banco Mundial y a sus fuentes nacionales.; Muestra acotada y no aleatoria; no permite estimar totales nacionales ni inferencias causales.; La agregación no reconstruye redes de beneficiarios ni conflictos de interés.; Los valores faltantes se excluyen del promedio y se contabilizan por separado.; Se consultaron fuentes oficiales de Minhacienda, Banco de la República, DANE, V-Dem, OWID y Banco Mundial.; La descarga directa de XLSX del MFMP 2026 fue bloqueada por Radware; no se eludió el control ni se versionó ese archivo.; OWID/V-Dem no se incorporó como snapshot porque la descarga CSV devolvió 403 y el formulario oficial requiere datos de contacto; se deja como limitación documentada. |
| G5 | PASS | SYN | 30 ejecuciones sintéticas de escenarios con supuestos y registros. | Sin calibración de payoffs ni validación formal FIS. |
| G6 | BLOCKED | SYN | REC-01 de recuperación sintética ejecutado; la recuperación independiente de la arquitectura real no está demostrada. | Falta evidencia de recuperación de la arquitectura real. |
| G7 | BLOCKED | MOD/DOC | Revisión jurídica especializada pendiente; no se afirma validación jurídica. | No se afirma verificación jurídica especializada. |
| G8 | PASS | general | Reportes humano y máquina generados con hallazgos consistentes. | ninguna |

## 3. Matriz de criterios de aceptación C1–C5

> `PASS_SYNTHETIC` describe solo el modelo. Ningún criterio está superado formalmente mientras la validación jurídica y experimental permanezca pendiente.

| Criterio | Estado sintético | Estado formal | Distinción operativa | Escenarios |
|---|---|---|---|---|
| C1 — Consistencia fiscal | PARTIAL | PENDING | Gasto corriente permanente, conservación/mantenimiento, inversión bruta, formación de capital neto y obligaciones contingentes se evalúan por separado. | FIS-03: PARTIAL; FIS-08: PARTIAL |
| C2 — Consistencia institucional | PASS_SYNTHETIC | PENDING | Hacienda administra finanzas; Planeación formula estrategia; el Gobierno arbitra y responde políticamente; la autoridad fiscal independiente evalúa sin formular presupuesto. | FIS-05: PASS_SYNTHETIC |
| C3 — Consistencia social | PARTIAL | PENDING | Capacidades habilitantes y derechos se protegen con evaluación distributiva, territorial e intergeneracional; las excepciones tienen límites y retorno. | FIS-01: PASS_SYNTHETIC |
| C4 — Consistencia territorial | PARTIAL | PENDING | Competencias, recursos, capacidades de ejecución y estabilización territorial se relacionan sin desconocer el régimen constitucional vigente. | FIS-07: PARTIAL |
| C5 — Resistencia adversarial | PARTIAL | PENDING | FIS-01 a FIS-08 registran escenario, secuencia, vulnerabilidad, consecuencia, salvaguardia y evidencia; la superación formal sigue pendiente. | FIS-01: PASS_SYNTHETIC; FIS-02: PASS_SYNTHETIC; FIS-03: PARTIAL; FIS-04: PARTIAL; FIS-05: PASS_SYNTHETIC; FIS-06: PARTIAL; FIS-07: PARTIAL; FIS-08: PARTIAL |

## 4. Hallazgos ejecutivos

| ID | Vector | Severidad | Evidencia | Observación | Corrección |
|---|---|---|---|---|---|
| memoria_C | PAR | MODERATE | MOD | El artículo C requiere decisiones de investidura y sustitución, pero no desarrolla la trazabilidad de esas decisiones. | Revise el artículo C: agregue expedientes versionados de investidura, censura y sustitución, con responsables, fundamentos y resultados. |
| memoria_N | CTRL | MODERATE | MOD | El artículo N no desarrolla la trazabilidad de las convocatorias, evaluaciones y decisiones de selección. | Revise el artículo N: agregue expedientes versionados de las convocatorias, evaluaciones y decisiones, con responsables y motivos. |
| punto_unico_P | DIG | MODERATE | MOD | El artículo P exige interoperabilidad y soberanía digital, pero el modelo de estrés todavía identifica una dependencia única de la plataforma. | Revise el artículo P: implemente custodia distribuida, copias independientes, portabilidad y administración separada. El ajuste actual de 0.5 solo reduce la severidad; para eliminar el punto único se requiere una alternativa operativa real. |
| memoria_Q | SEC | MODERATE | MOD | El artículo Q no desarrolla la trazabilidad de las medidas excepcionales y de los recursos utilizados. | Revise el artículo Q: agregue expedientes versionados de las medidas excepcionales, con causal, duración, responsables y resultados. |
| memoria_339 | GOV | MODERATE | MOD | El artículo 339 presenta una debilidad de tipo Memoria institucional insuficiente. | Revise el artículo 339: agregue trazabilidad versionada y copias de evidencia para cerrar la brecha de memoria. |
| ambigua_343 | GOV | MODERATE | MOD | El artículo 343 exige evaluación independiente, pero el modelo todavía necesita precisar acceso a información y conservación de metodología. | Revise el artículo 343: defina acceso a información, metodología pública y expedientes de evaluación. |
| memoria_343 | GOV | MODERATE | MOD | El artículo 343 presenta una debilidad de tipo Memoria institucional insuficiente. | Revise el artículo 343: agregue trazabilidad versionada y copias de evidencia para cerrar la brecha de memoria. |
| ambigua_346 | GOV | MODERATE | MOD | El artículo 346 distingue categorías, pero la auditoría de reclasificación entre funcionamiento e inversión queda parcial. | Revise el artículo 346: defina definiciones contables verificables, auditoría y corrección de reclasificaciones. |
| memoria_346 | GOV | MODERATE | MOD | El artículo 346 presenta una debilidad de tipo Memoria institucional insuficiente. | Revise el artículo 346: agregue trazabilidad versionada y copias de evidencia para cerrar la brecha de memoria. |
| ambigua_347 | GOV | MODERATE | MOD | El artículo 347 exige identificación de costos y fuentes, pero el seguimiento de obligaciones creadas por otras ramas requiere procedimiento. | Revise el artículo 347: establezca un registro público de obligaciones, responsables y fuentes de financiación. |
| memoria_347 | GOV | MODERATE | MOD | El artículo 347 presenta una debilidad de tipo Memoria institucional insuficiente. | Revise el artículo 347: agregue trazabilidad versionada y copias de evidencia para cerrar la brecha de memoria. |
| ambigua_356 | GOV | MODERATE | MOD | El artículo 356 exige correspondencia entre competencias y recursos, pero la transición y los costos de operación requieren revisión jurídica y técnica. | Revise el artículo 356: vincule transferencia de competencias, recursos, capacidades y evaluación de costos. |
| memoria_356 | GOV | MODERATE | MOD | El artículo 356 presenta una debilidad de tipo Memoria institucional insuficiente. | Revise el artículo 356: agregue trazabilidad versionada y copias de evidencia para cerrar la brecha de memoria. |
| ambigua_357 | GOV | MODERATE | MOD | El artículo 357 propone estabilización, pero la referencia al Acto Legislativo 03 de 2024 y los porcentajes requieren verificación jurídica. | Revise el artículo 357: verifique concordancias, transición y criterios objetivos antes de consolidar el texto. |
| memoria_357 | GOV | MODERATE | MOD | El artículo 357 presenta una debilidad de tipo Memoria institucional insuficiente. | Revise el artículo 357: agregue trazabilidad versionada y copias de evidencia para cerrar la brecha de memoria. |
| ambigua_S | GOV | MODERATE | MOD | El artículo S formula las tres reglas, pero la auditoría de capital neto y la duración de excepciones necesitan controles operativos. | Revise el artículo S: implemente auditoría de capital neto, evaluación de excepciones y senda de retorno. |
| memoria_S | GOV | MODERATE | MOD | El artículo S presenta una debilidad de tipo Memoria institucional insuficiente. | Revise el artículo S: agregue trazabilidad versionada y copias de evidencia para cerrar la brecha de memoria. |
| ambigua_T | GOV | MODERATE | MOD | El artículo T asigna competencias y arbitraje, pero los mecanismos de resolución de discrepancias requieren procedimiento y trazabilidad. | Revise el artículo T: defina arbitraje, publicación de discrepancias y límites de competencia. |
| memoria_T | GOV | MODERATE | MOD | El artículo T presenta una debilidad de tipo Memoria institucional insuficiente. | Revise el artículo T: agregue trazabilidad versionada y copias de evidencia para cerrar la brecha de memoria. |
| memoria_U | GOV | MODERATE | MOD | El artículo U presenta una debilidad de tipo Memoria institucional insuficiente. | Revise el artículo U: agregue trazabilidad versionada y copias de evidencia para cerrar la brecha de memoria. |
| incentivo_mayoria_C | PAR | MODERATE | SYN | El modelo representa un beneficio mayor de la mayoría al capturar el Gobierno que el costo de ser detectada. | Revise el artículo C y el régimen de control: fortalezca la detección independiente y haga que el beneficio de captura no supere el costo de ser detectado. |
| incentivo_ejecutivo_N | CTRL | MODERATE | SYN | El modelo representa un beneficio del Ejecutivo al influir en las autoridades de control que supera el costo de ser detectado. | Revise el artículo N y el régimen de nombramientos: fortalezca la detección independiente y reduzca el beneficio de influencia sobre las autoridades de control. |
| incentivo_mayoria_346 | GOV | MODERATE | SYN | El artículo 346 presenta una debilidad de tipo Incentivo a la captura. | Revise el artículo 346 y el incentivo de la mayoría: fortalezca la detección independiente para que el beneficio de captura no supere el costo de ser detectado. |
| incentivo_ejecutivo_U | GOV | MODERATE | SYN | El artículo U presenta una debilidad de tipo Incentivo a la captura. | Revise el artículo U y el incentivo del Ejecutivo: fortalezca la detección independiente para que el beneficio de captura no supere el costo de ser detectado. |
| incentivo_coalicion_357 | GOV | MODERATE | SYN | El artículo 357 presenta una debilidad de tipo Incentivo a la captura. | Revise el artículo 357 y el incentivo de la coalición: fortalezca la detección independiente para que el beneficio de captura no supere el costo de ser detectado. |
| fiscal_C1 | FISC | MODERATE | MOD | Las categorías están definidas, pero la auditoría de reclasificación está parcial. | Definiciones contables, auditoría y corrección verificables. |
| fiscal_C3 | FISC | MODERATE | MOD | La protección de capacidades está declarada, pero la evaluación distributiva queda parcial. | Evaluación distributiva, territorial e intergeneracional. |
| fiscal_C4 | FISC | MODERATE | MOD | La correspondencia y la transición territorial requieren revisión del régimen constitucional vigente. | Concordancia con transferencias, Acto Legislativo 03 de 2024 y capacidades de ejecución. |
| fiscal_C5 | FISC | MODERATE | MOD | No existe validación adversarial formal y varios controles de escenarios están parciales. | Ejecución formal FIS-01 a FIS-08 con evidencia reproducible. |
| fiscal_FIS-03 | FISC | MODERATE | SYN | La auditoría de reclasificación está parcial en el modelo. | Definiciones verificables, auditoría y corrección de clasificación. |
| fiscal_FIS-04 | FISC | MODERATE | SYN | El diagnóstico externo y la coordinación de respuesta están parciales. | Diagnóstico de exposición y mecanismos de respuesta. |
| fiscal_FIS-06 | FISC | MODERATE | SYN | Financiación y períodos escalonados están parciales. | Selección plural, financiación protegida, incompatibilidades y publicidad. |
| fiscal_FIS-07 | FISC | MODERATE | SYN | La correspondencia y la transición jurídica están parciales. | Correspondencia verificable entre competencias, recursos y capacidades. |
| fiscal_FIS-08 | FISC | MODERATE | SYN | La protección del mantenimiento está parcial. | Costo de ciclo de vida y protección presupuestaria del mantenimiento. |

## 5. Evidencia histórica y empírica

### Snapshots EMP descriptivos

| Dataset | Filas | Uso | Limitaciones |
|---|---:|---|---|
| EMP-WB-FISCAL-001 | 1125 | DESCRIPTIVE_ONLY | Las series son contexto macro y fiscal descriptivo; no calibran payoffs ni demuestran causalidad.; La cobertura de deuda, ingresos y gastos es parcial y depende del indicador y país.; Las definiciones y actualizaciones pertenecen al Banco Mundial y a sus fuentes nacionales. |
| EMP-SECOP-001 | 13 | DESCRIPTIVE_ONLY | Muestra acotada y no aleatoria; no permite estimar totales nacionales ni inferencias causales.; La agregación no reconstruye redes de beneficiarios ni conflictos de interés.; Los valores faltantes se excluyen del promedio y se contabilizan por separado. |

### Fuentes DOC/LEG

| Fuente | Estado | Limitaciones |
|---|---|---|
| DOC-MFMP-2026 | landing_page_verified_download_blocked | La descarga directa de XLSX fue bloqueada por Radware; no se eludió el control ni se versionó el archivo.; No se extrajeron cifras del MFMP para calibración o validación causal. |
| LEG-ACT-003-2024 | source_located_full_text_not_verified | No se recuperó el texto completo para revisión jurídica artículo por artículo.; No se presenta el porcentaje de participación como hecho verificado en este pipeline. |
| LEG-CON-001 | source_located_full_text_not_verified | La concordancia constitucional completa requiere revisión jurídica especializada. |
| DOC-BANREP-FISCAL | methodology_page_reviewed | Las series son informativas y requieren conciliar metodología de caja y fuentes del Ministerio de Hacienda. |
| DOC-DANE-PIB | source_located | No se versionó una serie DANE porque no se verificó una descarga tabular reproducible en esta investigación. |
| DOC-VDEM-016 | methodology_reviewed_download_not_versioned | La descarga oficial requiere un formulario con datos de contacto; no se proporcionaron datos personales.; No se incorporó un snapshot V-Dem; el índice electoral no mide captura institucional. |
| DOC-OWID-VDEM | source_located_csv_access_blocked | La descarga CSV directa devolvió 403; no se eludió el control de acceso.; OWID documenta imputaciones y agregaciones; no equivale a datos crudos de V-Dem. |
| DOC-WB-API | documentation_reviewed | La disponibilidad y las definiciones de los indicadores dependen del Banco Mundial y de sus fuentes. |
| DOC-SECOP-META | metadata_reviewed_aggregate_only | La muestra de 500 contratos no es aleatoria y no permite inferencia nacional. |

## 6. Análisis de recuperación

- G6: `BLOCKED`.
- REC-01 independiente se ejecutó como modelo sintético; la recuperación de la arquitectura real sigue sin demostrar.

| Variante | Estado | Recuperación real validada |
|---|---|---|
| independent | PASS_SYNTHETIC | False |
| compromised | FAIL_SYNTHETIC | False |

## 7. Falsos positivos y hallazgos rechazados

| ID | Motivo |
|---|---|
| ambigua_A | El método de elección del Presidente es una alternativa abierta. |
| ambigua_C | Las mayorías y plazos procedimentales son desarrollo legal. |
| ambigua_F | Las sanciones de bancada requieren desarrollo legal. |
| ambigua_G | El formato de listas es una opción legislativa abierta. |
| ambigua_N | El método concreto de selección de autoridades de control permanece abierto. |
| ambigua_Q | Los protocolos operativos de excepciones requieren implementación técnica. |

## 8. Preguntas sin resolver

- Prueba de recuperación independiente.
- Revisión jurídica especializada.
- Revisión jurídica y experimental.
- Validación experimental con datasets reales.
- Validación formal FIS.

## 9. Requisitos correctivos

| Hallazgo | Requisitos | Pruebas pendientes |
|---|---|---|
| memoria_C | Revise el artículo C: agregue expedientes versionados de investidura, censura y sustitución, con responsables, fundamentos y resultados. | REC-01, META-15 |
| memoria_N | Revise el artículo N: agregue expedientes versionados de las convocatorias, evaluaciones y decisiones, con responsables y motivos. | REC-01, META-15 |
| punto_unico_P | Revise el artículo P: implemente custodia distribuida, copias independientes, portabilidad y administración separada. El ajuste actual de 0.5 solo reduce la severidad; para eliminar el punto único se requiere una alternativa operativa real. | REC-01, META-15 |
| memoria_Q | Revise el artículo Q: agregue expedientes versionados de las medidas excepcionales, con causal, duración, responsables y resultados. | REC-01, META-15 |
| memoria_339 | Revise el artículo 339: agregue trazabilidad versionada y copias de evidencia para cerrar la brecha de memoria. | REC-01, META-15 |
| ambigua_343 | Revise el artículo 343: defina acceso a información, metodología pública y expedientes de evaluación. | REC-01, META-15 |
| memoria_343 | Revise el artículo 343: agregue trazabilidad versionada y copias de evidencia para cerrar la brecha de memoria. | REC-01, META-15 |
| ambigua_346 | Revise el artículo 346: defina definiciones contables verificables, auditoría y corrección de reclasificaciones. | REC-01, META-15 |
| memoria_346 | Revise el artículo 346: agregue trazabilidad versionada y copias de evidencia para cerrar la brecha de memoria. | REC-01, META-15 |
| ambigua_347 | Revise el artículo 347: establezca un registro público de obligaciones, responsables y fuentes de financiación. | REC-01, META-15 |
| memoria_347 | Revise el artículo 347: agregue trazabilidad versionada y copias de evidencia para cerrar la brecha de memoria. | REC-01, META-15 |
| ambigua_356 | Revise el artículo 356: vincule transferencia de competencias, recursos, capacidades y evaluación de costos. | REC-01, META-15 |
| memoria_356 | Revise el artículo 356: agregue trazabilidad versionada y copias de evidencia para cerrar la brecha de memoria. | REC-01, META-15 |
| ambigua_357 | Revise el artículo 357: verifique concordancias, transición y criterios objetivos antes de consolidar el texto. | REC-01, META-15 |
| memoria_357 | Revise el artículo 357: agregue trazabilidad versionada y copias de evidencia para cerrar la brecha de memoria. | REC-01, META-15 |
| ambigua_S | Revise el artículo S: implemente auditoría de capital neto, evaluación de excepciones y senda de retorno. | REC-01, META-15 |
| memoria_S | Revise el artículo S: agregue trazabilidad versionada y copias de evidencia para cerrar la brecha de memoria. | REC-01, META-15 |
| ambigua_T | Revise el artículo T: defina arbitraje, publicación de discrepancias y límites de competencia. | REC-01, META-15 |
| memoria_T | Revise el artículo T: agregue trazabilidad versionada y copias de evidencia para cerrar la brecha de memoria. | REC-01, META-15 |
| memoria_U | Revise el artículo U: agregue trazabilidad versionada y copias de evidencia para cerrar la brecha de memoria. | REC-01, META-15 |
| incentivo_mayoria_C | Revise el artículo C y el régimen de control: fortalezca la detección independiente y haga que el beneficio de captura no supere el costo de ser detectado. | REC-01, META-15 |
| incentivo_ejecutivo_N | Revise el artículo N y el régimen de nombramientos: fortalezca la detección independiente y reduzca el beneficio de influencia sobre las autoridades de control. | REC-01, META-15 |
| incentivo_mayoria_346 | Revise el artículo 346 y el incentivo de la mayoría: fortalezca la detección independiente para que el beneficio de captura no supere el costo de ser detectado. | REC-01, META-15 |
| incentivo_ejecutivo_U | Revise el artículo U y el incentivo del Ejecutivo: fortalezca la detección independiente para que el beneficio de captura no supere el costo de ser detectado. | REC-01, META-15 |
| incentivo_coalicion_357 | Revise el artículo 357 y el incentivo de la coalición: fortalezca la detección independiente para que el beneficio de captura no supere el costo de ser detectado. | REC-01, META-15 |
| fiscal_C1 | Definiciones contables, auditoría y corrección verificables. | FIS-01, FIS-02, FIS-03, FIS-04, FIS-05, FIS-06, FIS-07, FIS-08 |
| fiscal_C3 | Evaluación distributiva, territorial e intergeneracional. | FIS-01, FIS-02, FIS-03, FIS-04, FIS-05, FIS-06, FIS-07, FIS-08 |
| fiscal_C4 | Concordancia con transferencias, Acto Legislativo 03 de 2024 y capacidades de ejecución. | FIS-01, FIS-02, FIS-03, FIS-04, FIS-05, FIS-06, FIS-07, FIS-08 |
| fiscal_C5 | Ejecución formal FIS-01 a FIS-08 con evidencia reproducible. | FIS-01, FIS-02, FIS-03, FIS-04, FIS-05, FIS-06, FIS-07, FIS-08 |
| fiscal_FIS-03 | Definiciones verificables, auditoría y corrección de clasificación. | FIS-03 |
| fiscal_FIS-04 | Diagnóstico de exposición y mecanismos de respuesta. | FIS-04 |
| fiscal_FIS-06 | Selección plural, financiación protegida, incompatibilidades y publicidad. | FIS-06 |
| fiscal_FIS-07 | Correspondencia verificable entre competencias, recursos y capacidades. | FIS-07 |
| fiscal_FIS-08 | Costo de ciclo de vida y protección presupuestaria del mantenimiento. | FIS-08 |

## 10. Plan de regresión

| Caso | Variante | Estado | Supuestos |
|---|---|---|---|
| MX-01 | A | PASS_SYNTHETIC | Modelo determinista sintético; no calibración de payoffs.; La presión y detección son supuestos explícitos. |
| MX-01 | B | FAIL_SYNTHETIC | Modelo determinista sintético; no calibración de payoffs.; La presión y detección son supuestos explícitos. |
| MX-01 | C | FAIL_SYNTHETIC | Modelo determinista sintético; no calibración de payoffs.; La presión y detección son supuestos explícitos. |
| MX-01 | strengthened_detection | PASS_SYNTHETIC | Modelo determinista sintético; no calibración de payoffs.; La presión y detección son supuestos explícitos. |
| MX-01 | compromised_oversight | FAIL_SYNTHETIC | Modelo determinista sintético; no calibración de payoffs.; La presión y detección son supuestos explícitos. |
| MX-02 | A | PASS_SYNTHETIC | Modelo determinista sintético; no calibración de payoffs.; La presión y detección son supuestos explícitos. |
| MX-02 | B | FAIL_SYNTHETIC | Modelo determinista sintético; no calibración de payoffs.; La presión y detección son supuestos explícitos. |
| MX-02 | C | FAIL_SYNTHETIC | Modelo determinista sintético; no calibración de payoffs.; La presión y detección son supuestos explícitos. |
| MX-02 | strengthened_detection | PASS_SYNTHETIC | Modelo determinista sintético; no calibración de payoffs.; La presión y detección son supuestos explícitos. |
| MX-02 | compromised_oversight | FAIL_SYNTHETIC | Modelo determinista sintético; no calibración de payoffs.; La presión y detección son supuestos explícitos. |
| MX-03 | A | PASS_SYNTHETIC | Modelo determinista sintético; no calibración de payoffs.; La presión y detección son supuestos explícitos. |
| MX-03 | B | FAIL_SYNTHETIC | Modelo determinista sintético; no calibración de payoffs.; La presión y detección son supuestos explícitos. |
| MX-03 | C | FAIL_SYNTHETIC | Modelo determinista sintético; no calibración de payoffs.; La presión y detección son supuestos explícitos. |
| MX-03 | strengthened_detection | PASS_SYNTHETIC | Modelo determinista sintético; no calibración de payoffs.; La presión y detección son supuestos explícitos. |
| MX-03 | compromised_oversight | FAIL_SYNTHETIC | Modelo determinista sintético; no calibración de payoffs.; La presión y detección son supuestos explícitos. |
| MX-04 | A | PASS_SYNTHETIC | Modelo determinista sintético; no calibración de payoffs.; La presión y detección son supuestos explícitos. |
| MX-04 | B | FAIL_SYNTHETIC | Modelo determinista sintético; no calibración de payoffs.; La presión y detección son supuestos explícitos. |
| MX-04 | C | FAIL_SYNTHETIC | Modelo determinista sintético; no calibración de payoffs.; La presión y detección son supuestos explícitos. |
| MX-04 | strengthened_detection | PASS_SYNTHETIC | Modelo determinista sintético; no calibración de payoffs.; La presión y detección son supuestos explícitos. |
| MX-04 | compromised_oversight | FAIL_SYNTHETIC | Modelo determinista sintético; no calibración de payoffs.; La presión y detección son supuestos explícitos. |
| FIS-01 | synthetic | PASS_SYNTHETIC | Controles fiscales declarados en el modelo; no validación jurídica ni comprobación experimental. |
| FIS-02 | synthetic | PASS_SYNTHETIC | Controles fiscales declarados en el modelo; no validación jurídica ni comprobación experimental. |
| FIS-03 | synthetic | PARTIAL | Controles fiscales declarados en el modelo; no validación jurídica ni comprobación experimental. |
| FIS-04 | synthetic | PARTIAL | Controles fiscales declarados en el modelo; no validación jurídica ni comprobación experimental. |
| FIS-05 | synthetic | PASS_SYNTHETIC | Controles fiscales declarados en el modelo; no validación jurídica ni comprobación experimental. |
| FIS-06 | synthetic | PARTIAL | Controles fiscales declarados en el modelo; no validación jurídica ni comprobación experimental. |
| FIS-07 | synthetic | PARTIAL | Controles fiscales declarados en el modelo; no validación jurídica ni comprobación experimental. |
| FIS-08 | synthetic | PARTIAL | Controles fiscales declarados en el modelo; no validación jurídica ni comprobación experimental. |
| REC-01 | independent | PASS_SYNTHETIC | Autoridad independiente y custodia distribuida declaradas como supuestos sintéticos. |
| REC-01 | compromised | FAIL_SYNTHETIC | Variante adversarial con recuperación dependiente de la autoridad investigada. |

## 11. Salida legible por máquina

- Archivo: `harness/SPEC-004/reports/machine-output.json`.
- Hallazgos activos: 34; rechazados: 6.
- No se calcula una puntuación universal de resiliencia.

## 12. Limitaciones por capa

- **SYN:** Scenarios and payoffs are synthetic; no empirical institutional performance is claimed.
- **EMP:** Las series son contexto macro y fiscal descriptivo; no calibran payoffs ni demuestran causalidad.; La cobertura de deuda, ingresos y gastos es parcial y depende del indicador y país.; Las definiciones y actualizaciones pertenecen al Banco Mundial y a sus fuentes nacionales.; Muestra acotada y no aleatoria; no permite estimar totales nacionales ni inferencias causales.; La agregación no reconstruye redes de beneficiarios ni conflictos de interés.; Los valores faltantes se excluyen del promedio y se contabilizan por separado.; Se consultaron fuentes oficiales de Minhacienda, Banco de la República, DANE, V-Dem, OWID y Banco Mundial.; La descarga directa de XLSX del MFMP 2026 fue bloqueada por Radware; no se eludió el control ni se versionó ese archivo.; OWID/V-Dem no se incorporó como snapshot porque la descarga CSV devolvió 403 y el formulario oficial requiere datos de contacto; se deja como limitación documentada.
- **DOC_LEG:** Full legal review and some official downloads remain pending.
- **INF:** Inferences are hypotheses and are not observations.
