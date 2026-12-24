# SPEC-004 — Certificado de ejecución y hallazgos

- Estado: `PARTIAL`.
- Versión del harness: `0.2.0`.
- Fecha de ejecución: `2026-12-24T02:26:59.412912+00:00`.

> La ejecución sintética no certifica una arquitectura constitucional ni sustituye evidencia empírica, histórica o jurídica.

## 1. Certificado de ejecución

| Contador | Valor |
|---|---:|
| cases_indexed | 13 |
| cases_prepared | 13 |
| cases_executed | 13 |
| cases_passed | 8 |
| cases_failed | 5 |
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
| C1 — Consistencia fiscal | PASS_SYNTHETIC | PENDING | Gasto corriente permanente, conservación/mantenimiento, inversión bruta, formación de capital neto y obligaciones contingentes se evalúan por separado. | FIS-03: PASS_SYNTHETIC; FIS-08: PASS_SYNTHETIC |
| C2 — Consistencia institucional | PASS_SYNTHETIC | PENDING | Hacienda administra finanzas; Planeación formula estrategia; el Gobierno arbitra y responde políticamente; la autoridad fiscal independiente evalúa sin formular presupuesto. | FIS-05: PASS_SYNTHETIC |
| C3 — Consistencia social | PASS_SYNTHETIC | PENDING | Capacidades habilitantes y derechos se protegen con evaluación distributiva, territorial e intergeneracional; las excepciones tienen límites y retorno. | FIS-01: PASS_SYNTHETIC |
| C4 — Consistencia territorial | PASS_SYNTHETIC | PENDING | Competencias, recursos, capacidades de ejecución y estabilización territorial se relacionan sin desconocer el régimen constitucional vigente. | FIS-07: PASS_SYNTHETIC |
| C5 — Resistencia adversarial | PARTIAL | PENDING | FIS-01 a FIS-08 registran escenario, secuencia, vulnerabilidad, consecuencia, salvaguardia y evidencia; la superación formal sigue pendiente. | FIS-01: PASS_SYNTHETIC; FIS-02: PASS_SYNTHETIC; FIS-03: PASS_SYNTHETIC; FIS-04: PASS_SYNTHETIC; FIS-05: PASS_SYNTHETIC; FIS-06: PASS_SYNTHETIC; FIS-07: PASS_SYNTHETIC; FIS-08: PASS_SYNTHETIC |

## 4. Hallazgos ejecutivos

| ID | Vector | Severidad | Evidencia | Observación | Corrección |
|---|---|---|---|---|---|
| ambigua_343 | GOV | MODERATE | MOD | El artículo 343 exige evaluación independiente, pero el modelo todavía necesita precisar acceso a información y conservación de metodología. | Revise el artículo 343: defina acceso a información, metodología pública y expedientes de evaluación. |
| ambigua_346 | GOV | MODERATE | MOD | El artículo 346 distingue categorías, pero la auditoría de reclasificación entre funcionamiento e inversión queda parcial. | Revise el artículo 346: defina definiciones contables verificables, auditoría y corrección de reclasificaciones. |
| ambigua_347 | GOV | MODERATE | MOD | El artículo 347 exige identificación de costos y fuentes, pero el seguimiento de obligaciones creadas por otras ramas requiere procedimiento. | Revise el artículo 347: establezca un registro público de obligaciones, responsables y fuentes de financiación. |
| ambigua_356 | GOV | MODERATE | MOD | El artículo 356 exige correspondencia entre competencias y recursos, pero la transición y los costos de operación requieren revisión jurídica y técnica. | Revise el artículo 356: vincule transferencia de competencias, recursos, capacidades y evaluación de costos. |
| ambigua_357 | GOV | MODERATE | MOD | El artículo 357 propone estabilización, pero la referencia al Acto Legislativo 03 de 2024 y los porcentajes requieren verificación jurídica. | Revise el artículo 357: verifique concordancias, transición y criterios objetivos antes de consolidar el texto. |
| ambigua_S | GOV | MODERATE | MOD | El artículo S formula las tres reglas, pero la auditoría de capital neto y la duración de excepciones necesitan controles operativos. | Revise el artículo S: implemente auditoría de capital neto, evaluación de excepciones y senda de retorno. |
| ambigua_T | GOV | MODERATE | MOD | El artículo T asigna competencias y arbitraje, pero los mecanismos de resolución de discrepancias requieren procedimiento y trazabilidad. | Revise el artículo T: defina arbitraje, publicación de discrepancias y límites de competencia. |
| incentivo_mayoria_C | PAR | MODERATE | SYN | El modelo representa un beneficio mayor de la mayoría al capturar el Gobierno que el costo de ser detectada. | Revise el artículo C y el régimen de control: fortalezca la detección independiente y haga que el beneficio de captura no supere el costo de ser detectado. |
| incentivo_ejecutivo_N | CTRL | MODERATE | SYN | El modelo representa un beneficio del Ejecutivo al influir en las autoridades de control que supera el costo de ser detectado. | Revise el artículo N y el régimen de nombramientos: fortalezca la detección independiente y reduzca el beneficio de influencia sobre las autoridades de control. |
| incentivo_mayoria_346 | GOV | MODERATE | SYN | El artículo 346 presenta una debilidad de tipo Incentivo a la captura. | Revise el artículo 346 y el incentivo de la mayoría: fortalezca la detección independiente para que el beneficio de captura no supere el costo de ser detectado. |
| incentivo_ejecutivo_U | GOV | MODERATE | SYN | El artículo U presenta una debilidad de tipo Incentivo a la captura. | Revise el artículo U y el incentivo del Ejecutivo: fortalezca la detección independiente para que el beneficio de captura no supere el costo de ser detectado. |
| incentivo_coalicion_357 | GOV | MODERATE | SYN | El artículo 357 presenta una debilidad de tipo Incentivo a la captura. | Revise el artículo 357 y el incentivo de la coalición: fortalezca la detección independiente para que el beneficio de captura no supere el costo de ser detectado. |
| fiscal_C5 | FISC | MODERATE | MOD | Los controles normativos están desarrollados, pero la detección de captura y la validación adversarial formal no están demostradas; G6 y G7 continúan bloqueados. | Ejecución formal FIS-01 a FIS-08 con evidencia reproducible. |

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
| LEG-ACT-003-2024 | official_full_text_verified_concordance_review_pending | La verificación documental no equivale a concepto jurídico especializado ni resuelve la constitucionalidad de la arquitectura propuesta.; La implementación de la transición depende de la expedición y trámite de la ley orgánica de competencias. |
| LEG-CON-001 | consolidated_full_text_reviewed_relevant_concordances_pending_legal_opinion | La revisión documental de concordancias no sustituye un concepto jurídico integral sobre la reforma propuesta, la jurisprudencia aplicable y las disposiciones transitorias.; La revisión final debe confirmar vigencia y concordancias antes de publicación. |
| DOC-BANREP-FISCAL | methodology_page_reviewed | Las series son informativas y requieren conciliar metodología de caja y fuentes del Ministerio de Hacienda. |
| DOC-DANE-PIB | source_located | No se versionó una serie DANE porque no se verificó una descarga tabular reproducible en esta investigación. |
| DOC-VDEM-016 | methodology_reviewed_download_not_versioned | La descarga oficial requiere un formulario con datos de contacto; no se proporcionaron datos personales.; No se incorporó un snapshot V-Dem; el índice electoral no mide captura institucional. |
| DOC-OWID-VDEM | source_located_csv_access_blocked | La descarga CSV directa devolvió 403; no se eludió el control de acceso.; OWID documenta imputaciones y agregaciones; no equivale a datos crudos de V-Dem. |
| DOC-WB-API | documentation_reviewed | La disponibilidad y las definiciones de los indicadores dependen del Banco Mundial y de sus fuentes. |
| DOC-SECOP-META | metadata_reviewed_aggregate_only | La muestra de 500 contratos no es aleatoria y no permite inferencia nacional. |
| LEG-LOOT-1454-2011 | official_text_located_relevant_principles_reviewed_concordance_pending | La revisión de disposiciones relevantes no sustituye un concepto jurídico sobre el diseño institucional propuesto, las competencias específicas ni la jurisprudencia aplicable. |
| LEG-DEC-1640-2012 | official_text_located_relevant_provisions_reviewed_concordance_pending | Debe verificarse la compilación y vigencia de estas disposiciones en el Decreto 1076 de 2015 y su concordancia con las normas posteriores y el régimen territorial. |
| LEG-LEY-99-1993 | official_text_located_relevant_functions_reviewed_concordance_pending | Debe revisarse el texto consolidado, sus modificaciones y la distribución vigente de competencias del SINA. |
| LEG-T622-2016 | official_judgment_reviewed_relevant_orders_concordance_pending | El precedente no establece automáticamente una autoridad idéntica para todas las cuencas; deben examinarse sus órdenes, contexto, alcance y jurisprudencia posterior. |
| LEG-SU047-2026 | official_judgment_reviewed_relevant_paragraphs_concordance_pending | La decisión aborda un contexto tributario específico; su aplicación a la gobernanza de cuencas exige análisis completo de la ratio decidendi y jurisprudencia relacionada. |
| LEG-LEY-2111-2021 | consolidated_text_reviewed_relevant_article_333_concordance_pending | La verificación del texto no constituye evaluación integral de política criminal, proporcionalidad, reformas posteriores ni aplicación jurisprudencial. |
| LEG-C367-2022 | official_judgment_reviewed_relevant_holding_concordance_pending | La sentencia examinó los cargos analizados y no resuelve por sí sola la proporcionalidad de una nueva política criminal ambiental. |
| LEG-C294-2021 | official_judgment_reviewed_relevant_holding_concordance_pending | La referencia se incorpora para evitar que la categoría de máxima gravedad se formule como prisión perpetua; la política criminal propuesta requiere revisión especializada. |
| LEG-API-1977 | treaty_text_reviewed_article_35_and_55_concordance_pending | La aplicabilidad depende del ámbito material y temporal del Protocolo y del tipo de conflicto; no debe extrapolarse automáticamente a daños ambientales en tiempo de paz. |
| LEG-ROME-STATUTE-1998 | treaty_text_reviewed_specific_environmental_war_crime_elements_pending_full_review | La norma se refiere a ataques en el contexto de conflicto armado internacional y no convierte todo ecocidio o daño ambiental grave en crimen de guerra. |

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
- Validación experimental con datasets reales.

## 9. Requisitos correctivos

| Hallazgo | Requisitos | Pruebas pendientes |
|---|---|---|
| ambigua_343 | Revise el artículo 343: defina acceso a información, metodología pública y expedientes de evaluación. | REC-01, META-15 |
| ambigua_346 | Revise el artículo 346: defina definiciones contables verificables, auditoría y corrección de reclasificaciones. | REC-01, META-15 |
| ambigua_347 | Revise el artículo 347: establezca un registro público de obligaciones, responsables y fuentes de financiación. | REC-01, META-15 |
| ambigua_356 | Revise el artículo 356: vincule transferencia de competencias, recursos, capacidades y evaluación de costos. | REC-01, META-15 |
| ambigua_357 | Revise el artículo 357: verifique concordancias, transición y criterios objetivos antes de consolidar el texto. | REC-01, META-15 |
| ambigua_S | Revise el artículo S: implemente auditoría de capital neto, evaluación de excepciones y senda de retorno. | REC-01, META-15 |
| ambigua_T | Revise el artículo T: defina arbitraje, publicación de discrepancias y límites de competencia. | REC-01, META-15 |
| incentivo_mayoria_C | Revise el artículo C y el régimen de control: fortalezca la detección independiente y haga que el beneficio de captura no supere el costo de ser detectado. | REC-01, META-15 |
| incentivo_ejecutivo_N | Revise el artículo N y el régimen de nombramientos: fortalezca la detección independiente y reduzca el beneficio de influencia sobre las autoridades de control. | REC-01, META-15 |
| incentivo_mayoria_346 | Revise el artículo 346 y el incentivo de la mayoría: fortalezca la detección independiente para que el beneficio de captura no supere el costo de ser detectado. | REC-01, META-15 |
| incentivo_ejecutivo_U | Revise el artículo U y el incentivo del Ejecutivo: fortalezca la detección independiente para que el beneficio de captura no supere el costo de ser detectado. | REC-01, META-15 |
| incentivo_coalicion_357 | Revise el artículo 357 y el incentivo de la coalición: fortalezca la detección independiente para que el beneficio de captura no supere el costo de ser detectado. | REC-01, META-15 |
| fiscal_C5 | Ejecución formal FIS-01 a FIS-08 con evidencia reproducible. | FIS-01, FIS-02, FIS-03, FIS-04, FIS-05, FIS-06, FIS-07, FIS-08 |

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
| FIS-03 | synthetic | PASS_SYNTHETIC | Controles fiscales declarados en el modelo; no validación jurídica ni comprobación experimental. |
| FIS-04 | synthetic | PASS_SYNTHETIC | Controles fiscales declarados en el modelo; no validación jurídica ni comprobación experimental. |
| FIS-05 | synthetic | PASS_SYNTHETIC | Controles fiscales declarados en el modelo; no validación jurídica ni comprobación experimental. |
| FIS-06 | synthetic | PASS_SYNTHETIC | Controles fiscales declarados en el modelo; no validación jurídica ni comprobación experimental. |
| FIS-07 | synthetic | PASS_SYNTHETIC | Controles fiscales declarados en el modelo; no validación jurídica ni comprobación experimental. |
| FIS-08 | synthetic | PASS_SYNTHETIC | Controles fiscales declarados en el modelo; no validación jurídica ni comprobación experimental. |
| REC-01 | independent | PASS_SYNTHETIC | Autoridad independiente y custodia distribuida declaradas como supuestos sintéticos. |
| REC-01 | compromised | FAIL_SYNTHETIC | Variante adversarial con recuperación dependiente de la autoridad investigada. |

## 11. Salida legible por máquina

- Archivo: `harness/SPEC-004/reports/machine-output.json`.
- Hallazgos activos: 13; rechazados: 6.
- No se calcula una puntuación universal de resiliencia.

## 12. Limitaciones por capa

- **SYN:** Scenarios and payoffs are synthetic; no empirical institutional performance is claimed.
- **EMP:** Las series son contexto macro y fiscal descriptivo; no calibran payoffs ni demuestran causalidad.; La cobertura de deuda, ingresos y gastos es parcial y depende del indicador y país.; Las definiciones y actualizaciones pertenecen al Banco Mundial y a sus fuentes nacionales.; Muestra acotada y no aleatoria; no permite estimar totales nacionales ni inferencias causales.; La agregación no reconstruye redes de beneficiarios ni conflictos de interés.; Los valores faltantes se excluyen del promedio y se contabilizan por separado.; Se consultaron fuentes oficiales de Minhacienda, Banco de la República, DANE, V-Dem, OWID y Banco Mundial.; La descarga directa de XLSX del MFMP 2026 fue bloqueada por Radware; no se eludió el control ni se versionó ese archivo.; OWID/V-Dem no se incorporó como snapshot porque la descarga CSV devolvió 403 y el formulario oficial requiere datos de contacto; se deja como limitación documentada.
- **DOC_LEG:** Full legal review and some official downloads remain pending.
- **INF:** Inferences are hypotheses and are not observations.
