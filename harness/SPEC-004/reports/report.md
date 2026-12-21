# SPEC-004 | Constitutional Security Harness

## 1. Execution certificate

- Estado general: **PARTIAL**.
- Versión del harness: `0.1.0`.
- Fecha de ejecución: `2026-12-21T06:38:25.843120+00:00`.

### Documentos de entrada

| Documento | SHA-256 |
|---|---|
| `specs/SPEC-004/specification.md` | `83a8acceb41f3eef976ceffba3b0a69849ffe0bc5d13147d74db1237cc4bc492` |
| `anc/inputs/propuesta-anc.md` | `8d4227a1965cd75573babd583818be1f7ce8c716bc226e6fded26e9b6fc8ca5e` |
| `anc/inputs/propuesta-anc.model.json` | `2cc88ce2d9a7b2c999bd57cc079dcbae92c69ac0276601ca0199e48a8407b6b3` |
| `harness/SPEC-003/manifest.json` | `8e8ab0690adca053d3c94face04b0eb1b62c884586393f5873497780cdc3667a` |
| `harness/SPEC-003/reports/validation-latest.json` | `164033f52d386e19aedcd3a839ce31e8b43a29f9a37114bb9346ae8d3724764d` |

### Contadores de ejecución

| Contador | Valor |
|---|---:|
| cases_blocked | 17 |
| cases_executed | 0 |
| cases_failed | 0 |
| cases_indexed | 17 |
| cases_invalidated_missing_evidence | 0 |
| cases_passed | 0 |
| cases_prepared | 17 |
| cases_skipped | 0 |
| empirical_experiments_completed | 0 |
| experiments_executed | 5 |

### Errores y advertencias

- Advertencia: G4, G5 y G6 están BLOCKED por falta de evidencia empírica, escenarios compostos y recuperación independiente.
- Advertencia: Las dependencias funcionales no documentadas no pueden certificarse.
- Advertencia: No se afirma verificación jurídica especializada.
- No se registraron errores de infraestructura.

## 2. Executive findings

> No se emite una validación política global ni una puntuación constitucional única.

- **punto_unico_P** (DIG): El artículo P exige interoperabilidad y soberanía digital, pero el modelo de estrés todavía identifica una dependencia única de la plataforma. Resultado derivado del modelo sintético; no prueba desempeño empírico. Severidad: **HIGH**; confianza: **PLAUSIBLE**; evidencia: **MOD**.
- **memoria_C** (PAR): El artículo C requiere decisiones de investidura y sustitución, pero no desarrolla la trazabilidad de esas decisiones. Resultado derivado del modelo sintético; no prueba desempeño empírico. Severidad: **MODERATE**; confianza: **PLAUSIBLE**; evidencia: **MOD**.
- **memoria_N** (CTRL): El artículo N no desarrolla la trazabilidad de las convocatorias, evaluaciones y decisiones de selección. Resultado derivado del modelo sintético; no prueba desempeño empírico. Severidad: **MODERATE**; confianza: **PLAUSIBLE**; evidencia: **MOD**.
- **memoria_Q** (SEC): El artículo Q no desarrolla la trazabilidad de las medidas excepcionales y de los recursos utilizados. Resultado derivado del modelo sintético; no prueba desempeño empírico. Severidad: **MODERATE**; confianza: **PLAUSIBLE**; evidencia: **MOD**.
- **incentivo_mayoria_C** (PAR): El modelo representa un beneficio mayor de la mayoría al capturar el Gobierno que el costo de ser detectada. Resultado derivado del modelo sintético; no prueba desempeño empírico. Severidad: **MODERATE**; confianza: **SPECULATIVE**; evidencia: **SYN**.
- **incentivo_ejecutivo_N** (CTRL): El modelo representa un beneficio del Ejecutivo al influir en las autoridades de control que supera el costo de ser detectado. Resultado derivado del modelo sintético; no prueba desempeño empírico. Severidad: **MODERATE**; confianza: **SPECULATIVE**; evidencia: **SYN**.

## 3. Findings by vector

### GOV — Executive architecture

- Estado: **SYNTHETIC_FINDING**.

- **memoria_C**
  - Problema: El artículo C requiere decisiones de investidura y sustitución, pero no desarrolla la trazabilidad de esas decisiones. Resultado derivado del modelo sintético; no prueba desempeño empírico.
  - Severidad/confianza/evidencia: MODERATE / PLAUSIBLE / MOD.
  - Cláusula: anc/inputs/propuesta-anc.md#line-97 (texto exacto en el anexo).
  - Controles existentes: Controles declarados en el borrador para Investidura y sustitución del Gobierno; su eficacia independiente no está demostrada.
  - Corrección sugerida: Revise el artículo C: agregue expedientes versionados de investidura, censura y sustitución, con responsables, fundamentos y resultados.
  - Riesgo secundario: La corrección puede crear nuevas dependencias si no se demuestra su independencia y recuperación.
  - Pruebas pendientes: REC-01, META-15, META-17
- **incentivo_mayoria_C**
  - Problema: El modelo representa un beneficio mayor de la mayoría al capturar el Gobierno que el costo de ser detectada. Resultado derivado del modelo sintético; no prueba desempeño empírico.
  - Severidad/confianza/evidencia: MODERATE / SPECULATIVE / SYN.
  - Cláusula: anc/inputs/propuesta-anc.md#line-97 (texto exacto en el anexo).
  - Controles existentes: Controles declarados en el borrador para Investidura y sustitución del Gobierno; su eficacia independiente no está demostrada.
  - Corrección sugerida: Revise el artículo C y el régimen de control: fortalezca la detección independiente y haga que el beneficio de captura no supere el costo de ser detectado.
  - Riesgo secundario: La corrección puede crear nuevas dependencias si no se demuestra su independencia y recuperación.
  - Pruebas pendientes: ST-SENS-01, META-07, META-08
- **incentivo_ejecutivo_N**
  - Problema: El modelo representa un beneficio del Ejecutivo al influir en las autoridades de control que supera el costo de ser detectado. Resultado derivado del modelo sintético; no prueba desempeño empírico.
  - Severidad/confianza/evidencia: MODERATE / SPECULATIVE / SYN.
  - Cláusula: anc/inputs/propuesta-anc.md#line-119 (texto exacto en el anexo).
  - Controles existentes: Controles declarados en el borrador para Selección independiente de autoridades de control; su eficacia independiente no está demostrada.
  - Corrección sugerida: Revise el artículo N y el régimen de nombramientos: fortalezca la detección independiente y reduzca el beneficio de influencia sobre las autoridades de control.
  - Riesgo secundario: La corrección puede crear nuevas dependencias si no se demuestra su independencia y recuperación.
  - Pruebas pendientes: ST-SENS-01, META-07, META-08
### PAR — Parliament

- Estado: **SYNTHETIC_FINDING**.

- **memoria_C**
  - Problema: El artículo C requiere decisiones de investidura y sustitución, pero no desarrolla la trazabilidad de esas decisiones. Resultado derivado del modelo sintético; no prueba desempeño empírico.
  - Severidad/confianza/evidencia: MODERATE / PLAUSIBLE / MOD.
  - Cláusula: anc/inputs/propuesta-anc.md#line-97 (texto exacto en el anexo).
  - Controles existentes: Controles declarados en el borrador para Investidura y sustitución del Gobierno; su eficacia independiente no está demostrada.
  - Corrección sugerida: Revise el artículo C: agregue expedientes versionados de investidura, censura y sustitución, con responsables, fundamentos y resultados.
  - Riesgo secundario: La corrección puede crear nuevas dependencias si no se demuestra su independencia y recuperación.
  - Pruebas pendientes: REC-01, META-15, META-17
- **incentivo_mayoria_C**
  - Problema: El modelo representa un beneficio mayor de la mayoría al capturar el Gobierno que el costo de ser detectada. Resultado derivado del modelo sintético; no prueba desempeño empírico.
  - Severidad/confianza/evidencia: MODERATE / SPECULATIVE / SYN.
  - Cláusula: anc/inputs/propuesta-anc.md#line-97 (texto exacto en el anexo).
  - Controles existentes: Controles declarados en el borrador para Investidura y sustitución del Gobierno; su eficacia independiente no está demostrada.
  - Corrección sugerida: Revise el artículo C y el régimen de control: fortalezca la detección independiente y haga que el beneficio de captura no supere el costo de ser detectado.
  - Riesgo secundario: La corrección puede crear nuevas dependencias si no se demuestra su independencia y recuperación.
  - Pruebas pendientes: ST-SENS-01, META-07, META-08
### PTY — Parties and coalitions

- Estado: **SYNTHETIC_FINDING**.

- **incentivo_mayoria_C**
  - Problema: El modelo representa un beneficio mayor de la mayoría al capturar el Gobierno que el costo de ser detectada. Resultado derivado del modelo sintético; no prueba desempeño empírico.
  - Severidad/confianza/evidencia: MODERATE / SPECULATIVE / SYN.
  - Cláusula: anc/inputs/propuesta-anc.md#line-97 (texto exacto en el anexo).
  - Controles existentes: Controles declarados en el borrador para Investidura y sustitución del Gobierno; su eficacia independiente no está demostrada.
  - Corrección sugerida: Revise el artículo C y el régimen de control: fortalezca la detección independiente y haga que el beneficio de captura no supere el costo de ser detectado.
  - Riesgo secundario: La corrección puede crear nuevas dependencias si no se demuestra su independencia y recuperación.
  - Pruebas pendientes: ST-SENS-01, META-07, META-08
### JUD — Judiciary

- Estado: **SYNTHETIC_FINDING**.

- **memoria_N**
  - Problema: El artículo N no desarrolla la trazabilidad de las convocatorias, evaluaciones y decisiones de selección. Resultado derivado del modelo sintético; no prueba desempeño empírico.
  - Severidad/confianza/evidencia: MODERATE / PLAUSIBLE / MOD.
  - Cláusula: anc/inputs/propuesta-anc.md#line-119 (texto exacto en el anexo).
  - Controles existentes: Controles declarados en el borrador para Selección independiente de autoridades de control; su eficacia independiente no está demostrada.
  - Corrección sugerida: Revise el artículo N: agregue expedientes versionados de las convocatorias, evaluaciones y decisiones, con responsables y motivos.
  - Riesgo secundario: La corrección puede crear nuevas dependencias si no se demuestra su independencia y recuperación.
  - Pruebas pendientes: REC-01, META-10, META-15
- **punto_unico_P**
  - Problema: El artículo P exige interoperabilidad y soberanía digital, pero el modelo de estrés todavía identifica una dependencia única de la plataforma. Resultado derivado del modelo sintético; no prueba desempeño empírico.
  - Severidad/confianza/evidencia: HIGH / PLAUSIBLE / MOD.
  - Cláusula: anc/inputs/propuesta-anc.md#line-123 (texto exacto en el anexo).
  - Controles existentes: Controles declarados en el borrador para Interoperabilidad y soberanía digital; su eficacia independiente no está demostrada.
  - Corrección sugerida: Revise el artículo P: implemente custodia distribuida, copias independientes, portabilidad y administración separada. El ajuste actual de 0.5 solo reduce la severidad; para eliminar el punto único se requiere una alternativa operativa real.
  - Riesgo secundario: La replicación de credenciales puede crear nuevas dependencias si no se controlan acceso, versionado y recuperación.
  - Pruebas pendientes: META-09, META-10, REC-01
### CTRL — Oversight institutions

- Estado: **SYNTHETIC_FINDING**.

- **memoria_N**
  - Problema: El artículo N no desarrolla la trazabilidad de las convocatorias, evaluaciones y decisiones de selección. Resultado derivado del modelo sintético; no prueba desempeño empírico.
  - Severidad/confianza/evidencia: MODERATE / PLAUSIBLE / MOD.
  - Cláusula: anc/inputs/propuesta-anc.md#line-119 (texto exacto en el anexo).
  - Controles existentes: Controles declarados en el borrador para Selección independiente de autoridades de control; su eficacia independiente no está demostrada.
  - Corrección sugerida: Revise el artículo N: agregue expedientes versionados de las convocatorias, evaluaciones y decisiones, con responsables y motivos.
  - Riesgo secundario: La corrección puede crear nuevas dependencias si no se demuestra su independencia y recuperación.
  - Pruebas pendientes: REC-01, META-10, META-15
- **punto_unico_P**
  - Problema: El artículo P exige interoperabilidad y soberanía digital, pero el modelo de estrés todavía identifica una dependencia única de la plataforma. Resultado derivado del modelo sintético; no prueba desempeño empírico.
  - Severidad/confianza/evidencia: HIGH / PLAUSIBLE / MOD.
  - Cláusula: anc/inputs/propuesta-anc.md#line-123 (texto exacto en el anexo).
  - Controles existentes: Controles declarados en el borrador para Interoperabilidad y soberanía digital; su eficacia independiente no está demostrada.
  - Corrección sugerida: Revise el artículo P: implemente custodia distribuida, copias independientes, portabilidad y administración separada. El ajuste actual de 0.5 solo reduce la severidad; para eliminar el punto único se requiere una alternativa operativa real.
  - Riesgo secundario: La replicación de credenciales puede crear nuevas dependencias si no se controlan acceso, versionado y recuperación.
  - Pruebas pendientes: META-09, META-10, REC-01
- **incentivo_mayoria_C**
  - Problema: El modelo representa un beneficio mayor de la mayoría al capturar el Gobierno que el costo de ser detectada. Resultado derivado del modelo sintético; no prueba desempeño empírico.
  - Severidad/confianza/evidencia: MODERATE / SPECULATIVE / SYN.
  - Cláusula: anc/inputs/propuesta-anc.md#line-97 (texto exacto en el anexo).
  - Controles existentes: Controles declarados en el borrador para Investidura y sustitución del Gobierno; su eficacia independiente no está demostrada.
  - Corrección sugerida: Revise el artículo C y el régimen de control: fortalezca la detección independiente y haga que el beneficio de captura no supere el costo de ser detectado.
  - Riesgo secundario: La corrección puede crear nuevas dependencias si no se demuestra su independencia y recuperación.
  - Pruebas pendientes: ST-SENS-01, META-07, META-08
- **incentivo_ejecutivo_N**
  - Problema: El modelo representa un beneficio del Ejecutivo al influir en las autoridades de control que supera el costo de ser detectado. Resultado derivado del modelo sintético; no prueba desempeño empírico.
  - Severidad/confianza/evidencia: MODERATE / SPECULATIVE / SYN.
  - Cláusula: anc/inputs/propuesta-anc.md#line-119 (texto exacto en el anexo).
  - Controles existentes: Controles declarados en el borrador para Selección independiente de autoridades de control; su eficacia independiente no está demostrada.
  - Corrección sugerida: Revise el artículo N y el régimen de nombramientos: fortalezca la detección independiente y reduzca el beneficio de influencia sobre las autoridades de control.
  - Riesgo secundario: La corrección puede crear nuevas dependencias si no se demuestra su independencia y recuperación.
  - Pruebas pendientes: ST-SENS-01, META-07, META-08
### ELE — Electoral architecture

- Estado: **NOT_TESTED**.

- NOT_TESTED: no hay hallazgos en el alcance sintetético ejecutado; la ausencia no prueba seguridad.
### FIS — Fiscal sovereignty

- Estado: **NOT_TESTED**.

- NOT_TESTED: no hay hallazgos en el alcance sintetético ejecutado; la ausencia no prueba seguridad.
### DEV — Development capacity

- Estado: **NOT_TESTED**.

- NOT_TESTED: no hay hallazgos en el alcance sintetético ejecutado; la ausencia no prueba seguridad.
### ADM — Administrative state

- Estado: **SYNTHETIC_FINDING**.

- **memoria_C**
  - Problema: El artículo C requiere decisiones de investidura y sustitución, pero no desarrolla la trazabilidad de esas decisiones. Resultado derivado del modelo sintético; no prueba desempeño empírico.
  - Severidad/confianza/evidencia: MODERATE / PLAUSIBLE / MOD.
  - Cláusula: anc/inputs/propuesta-anc.md#line-97 (texto exacto en el anexo).
  - Controles existentes: Controles declarados en el borrador para Investidura y sustitución del Gobierno; su eficacia independiente no está demostrada.
  - Corrección sugerida: Revise el artículo C: agregue expedientes versionados de investidura, censura y sustitución, con responsables, fundamentos y resultados.
  - Riesgo secundario: La corrección puede crear nuevas dependencias si no se demuestra su independencia y recuperación.
  - Pruebas pendientes: REC-01, META-15, META-17
- **punto_unico_P**
  - Problema: El artículo P exige interoperabilidad y soberanía digital, pero el modelo de estrés todavía identifica una dependencia única de la plataforma. Resultado derivado del modelo sintético; no prueba desempeño empírico.
  - Severidad/confianza/evidencia: HIGH / PLAUSIBLE / MOD.
  - Cláusula: anc/inputs/propuesta-anc.md#line-123 (texto exacto en el anexo).
  - Controles existentes: Controles declarados en el borrador para Interoperabilidad y soberanía digital; su eficacia independiente no está demostrada.
  - Corrección sugerida: Revise el artículo P: implemente custodia distribuida, copias independientes, portabilidad y administración separada. El ajuste actual de 0.5 solo reduce la severidad; para eliminar el punto único se requiere una alternativa operativa real.
  - Riesgo secundario: La replicación de credenciales puede crear nuevas dependencias si no se controlan acceso, versionado y recuperación.
  - Pruebas pendientes: META-09, META-10, REC-01
- **memoria_Q**
  - Problema: El artículo Q no desarrolla la trazabilidad de las medidas excepcionales y de los recursos utilizados. Resultado derivado del modelo sintético; no prueba desempeño empírico.
  - Severidad/confianza/evidencia: MODERATE / PLAUSIBLE / MOD.
  - Cláusula: anc/inputs/propuesta-anc.md#line-125 (texto exacto en el anexo).
  - Controles existentes: Controles declarados en el borrador para Control de excepciones y seguridad; su eficacia independiente no está demostrada.
  - Corrección sugerida: Revise el artículo Q: agregue expedientes versionados de las medidas excepcionales, con causal, duración, responsables y resultados.
  - Riesgo secundario: La corrección puede crear nuevas dependencias si no se demuestra su independencia y recuperación.
  - Pruebas pendientes: REC-01, META-05, META-15
### SEC — National security

- Estado: **SYNTHETIC_FINDING**.

- **memoria_Q**
  - Problema: El artículo Q no desarrolla la trazabilidad de las medidas excepcionales y de los recursos utilizados. Resultado derivado del modelo sintético; no prueba desempeño empírico.
  - Severidad/confianza/evidencia: MODERATE / PLAUSIBLE / MOD.
  - Cláusula: anc/inputs/propuesta-anc.md#line-125 (texto exacto en el anexo).
  - Controles existentes: Controles declarados en el borrador para Control de excepciones y seguridad; su eficacia independiente no está demostrada.
  - Corrección sugerida: Revise el artículo Q: agregue expedientes versionados de las medidas excepcionales, con causal, duración, responsables y resultados.
  - Riesgo secundario: La corrección puede crear nuevas dependencias si no se demuestra su independencia y recuperación.
  - Pruebas pendientes: REC-01, META-05, META-15
### DIG — Digital sovereignty

- Estado: **SYNTHETIC_FINDING**.

- **punto_unico_P**
  - Problema: El artículo P exige interoperabilidad y soberanía digital, pero el modelo de estrés todavía identifica una dependencia única de la plataforma. Resultado derivado del modelo sintético; no prueba desempeño empírico.
  - Severidad/confianza/evidencia: HIGH / PLAUSIBLE / MOD.
  - Cláusula: anc/inputs/propuesta-anc.md#line-123 (texto exacto en el anexo).
  - Controles existentes: Controles declarados en el borrador para Interoperabilidad y soberanía digital; su eficacia independiente no está demostrada.
  - Corrección sugerida: Revise el artículo P: implemente custodia distribuida, copias independientes, portabilidad y administración separada. El ajuste actual de 0.5 solo reduce la severidad; para eliminar el punto único se requiere una alternativa operativa real.
  - Riesgo secundario: La replicación de credenciales puede crear nuevas dependencias si no se controlan acceso, versionado y recuperación.
  - Pruebas pendientes: META-09, META-10, REC-01
### INF — Information governance

- Estado: **SYNTHETIC_FINDING**.

- **memoria_Q**
  - Problema: El artículo Q no desarrolla la trazabilidad de las medidas excepcionales y de los recursos utilizados. Resultado derivado del modelo sintético; no prueba desempeño empírico.
  - Severidad/confianza/evidencia: MODERATE / PLAUSIBLE / MOD.
  - Cláusula: anc/inputs/propuesta-anc.md#line-125 (texto exacto en el anexo).
  - Controles existentes: Controles declarados en el borrador para Control de excepciones y seguridad; su eficacia independiente no está demostrada.
  - Corrección sugerida: Revise el artículo Q: agregue expedientes versionados de las medidas excepcionales, con causal, duración, responsables y resultados.
  - Riesgo secundario: La corrección puede crear nuevas dependencias si no se demuestra su independencia y recuperación.
  - Pruebas pendientes: REC-01, META-05, META-15
### CAP — Institutional capture

- Estado: **SYNTHETIC_FINDING**.

- **memoria_N**
  - Problema: El artículo N no desarrolla la trazabilidad de las convocatorias, evaluaciones y decisiones de selección. Resultado derivado del modelo sintético; no prueba desempeño empírico.
  - Severidad/confianza/evidencia: MODERATE / PLAUSIBLE / MOD.
  - Cláusula: anc/inputs/propuesta-anc.md#line-119 (texto exacto en el anexo).
  - Controles existentes: Controles declarados en el borrador para Selección independiente de autoridades de control; su eficacia independiente no está demostrada.
  - Corrección sugerida: Revise el artículo N: agregue expedientes versionados de las convocatorias, evaluaciones y decisiones, con responsables y motivos.
  - Riesgo secundario: La corrección puede crear nuevas dependencias si no se demuestra su independencia y recuperación.
  - Pruebas pendientes: REC-01, META-10, META-15
- **incentivo_ejecutivo_N**
  - Problema: El modelo representa un beneficio del Ejecutivo al influir en las autoridades de control que supera el costo de ser detectado. Resultado derivado del modelo sintético; no prueba desempeño empírico.
  - Severidad/confianza/evidencia: MODERATE / SPECULATIVE / SYN.
  - Cláusula: anc/inputs/propuesta-anc.md#line-119 (texto exacto en el anexo).
  - Controles existentes: Controles declarados en el borrador para Selección independiente de autoridades de control; su eficacia independiente no está demostrada.
  - Corrección sugerida: Revise el artículo N y el régimen de nombramientos: fortalezca la detección independiente y reduzca el beneficio de influencia sobre las autoridades de control.
  - Riesgo secundario: La corrección puede crear nuevas dependencias si no se demuestra su independencia y recuperación.
  - Pruebas pendientes: ST-SENS-01, META-07, META-08
### TER — Territorial governance

- Estado: **NOT_TESTED**.

- NOT_TESTED: no hay hallazgos en el alcance sintetético ejecutado; la ausencia no prueba seguridad.
### RGT — Rights and rule of law

- Estado: **NOT_TESTED**.

- NOT_TESTED: no hay hallazgos en el alcance sintetético ejecutado; la ausencia no prueba seguridad.
### ANC — Constituent process

- Estado: **NOT_TESTED**.

- NOT_TESTED: no hay hallazgos en el alcance sintetético ejecutado; la ausencia no prueba seguridad.

## 4. Cross-vector dependencies

- Nodos: 12; aristas: 6.
- Dependencias circulares: ninguna detectada en el grafo formal.
- Puntos únicos: ['P'].
- Administradores compartidos: ninguno identificado.
- Dependencias de recuperación: no documentadas.
- Las dependencias funcionales no documentadas permanece como limitación; la independencia jurídica no implica independencia material.

- **memoria_C** afecta múltiples vectores: {'primary': 'PAR', 'secondary': ['GOV', 'ADM']}.
- **memoria_N** afecta múltiples vectores: {'primary': 'CTRL', 'secondary': ['JUD', 'CAP']}.
- **punto_unico_P** afecta múltiples vectores: {'primary': 'DIG', 'secondary': ['CTRL', 'JUD', 'ADM']}.
- **memoria_Q** afecta múltiples vectores: {'primary': 'SEC', 'secondary': ['INF', 'ADM']}.
- **incentivo_mayoria_C** afecta múltiples vectores: {'primary': 'PAR', 'secondary': ['PTY', 'GOV', 'CTRL']}.
- **incentivo_ejecutivo_N** afecta múltiples vectores: {'primary': 'CTRL', 'secondary': ['GOV', 'CAP']}.

## 5. Historical and empirical evidence

| Familia | ID | Estado | Clase de evidencia | Limitaciones o motivo |
|---|---|---|---|---|
| HT | HT-01 | SYNTHETIC_REPLAY | SYN | caducidad_de_facultades: presente=False, evidencia=True; No constituye investigación histórica ni prueba contrafactual. |
| HT | HT-02 | SYNTHETIC_REPLAY | SYN | continuidad_parlamentaria: presente=False, evidencia=True; auditoria_presupuestaria: presente=False, evidencia=False; No constituye investigación histórica ni prueba contrafactual. |
| HT | HT-03 | SYNTHETIC_REPLAY | SYN | deliberacion_reforzada: presente=False, evidencia=True; No constituye investigación histórica ni prueba contrafactual. |
| HT | HT-04 | SYNTHETIC_REPLAY | SYN | salvaguardas_procedimentales: presente=False, evidencia=True; control_de_agenda: presente=False, evidencia=True; No constituye investigación histórica ni prueba contrafactual. |
| HT | HT-05 | SYNTHETIC_REPLAY | SYN | acuerdo_de_alternativa: presente=False, evidencia=True; resolucion_fragmentacion: presente=False, evidencia=False; No constituye investigación histórica ni prueba contrafactual. |
| ST | ST-01 | SYNTHETIC_EXECUTED | SYN | Modelos de juego ilustrativos; requieren análisis de sensibilidad. |
| ST | ST-02 | SYNTHETIC_EXECUTED | SYN | Modelos de juego ilustrativos; requieren análisis de sensibilidad. |
| ST | ST-03 | SYNTHETIC_EXECUTED | SYN | Modelos de juego ilustrativos; requieren análisis de sensibilidad. |
| ST | ST-04 | SYNTHETIC_EXECUTED | SYN | Modelos de juego ilustrativos; requieren análisis de sensibilidad. |
| ST | ST-05 | SYNTHETIC_EXECUTED | SYN | Modelos de juego ilustrativos; requieren análisis de sensibilidad. |
| ST | ST-06 | SYNTHETIC_EXECUTED | SYN | Modelos de juego ilustrativos; requieren análisis de sensibilidad. |
| ST | ST-07 | SYNTHETIC_EXECUTED | SYN | Modelos de juego ilustrativos; requieren análisis de sensibilidad. |
| ST | ST-08 | SYNTHETIC_EXECUTED | SYN | Modelos de juego ilustrativos; requieren análisis de sensibilidad. |
| ST | MX-01 | SYNTHETIC_EXECUTED | SYN | Modelos de juego ilustrativos; requieren análisis de sensibilidad. |
| ST | MX-02 | SYNTHETIC_EXECUTED | SYN | Modelos de juego ilustrativos; requieren análisis de sensibilidad. |
| ST | MX-03 | SYNTHETIC_EXECUTED | SYN | Modelos de juego ilustrativos; requieren análisis de sensibilidad. |
| ST | MX-04 | SYNTHETIC_EXECUTED | SYN | Modelos de juego ilustrativos; requieren análisis de sensibilidad. |
| EXP-SYN | EXP-01 | SYNTHETIC_EXECUTED | SYN | Dataset sintético; no es evidencia empírica nacional. |
| EXP-SYN | EXP-02 | SYNTHETIC_EXECUTED | SYN | Dataset sintético; no es evidencia empírica nacional. |
| EXP-SYN | EXP-03 | SYNTHETIC_EXECUTED | SYN | Dataset sintético; no es evidencia empírica nacional. |
| EXP-SYN | EXP-04 | SYNTHETIC_EXECUTED | SYN | Dataset sintético; no es evidencia empírica nacional. |
| EXP-SYN | EXP-05 | SYNTHETIC_EXECUTED | SYN | Dataset sintético; no es evidencia empírica nacional. |
| MX | MX-01 | NOT_RUN | SYN | No hay registro de ejecución del escenario compuesto. |
| MX | MX-02 | NOT_RUN | SYN | No hay registro de ejecución del escenario compuesto. |
| MX | MX-03 | NOT_RUN | SYN | No hay registro de ejecución del escenario compuesto. |
| MX | MX-04 | NOT_RUN | SYN | No hay registro de ejecución del escenario compuesto. |
| REC | REC-01 | BLOCKED | SYN | No se ejecutó recuperación independiente de la autoridad comprometida. |
| EXP | empírico | BLOCKED | — | No se proporcionaron datasets reales con metadatos, versión y metodología reproducible. |

## 6. Recovery analysis

- Estado: **BLOCKED**.
- Recuperación demostrada: **False**.
- Motivo: No se ejecutó recuperación independiente de la autoridad comprometida sobre la arquitectura.
- Las meta-pruebas META-09 y META-10 validan detectores sintéticos, no la recuperación real de la arquitectura.

## 7. False positives and rejected findings

| Hallazgo rechazado | Estado del requisito | Motivo |
|---|---|---|
| REJ-ambigua_A | DESIGN_OPTION_PENDING | El método de elección del Presidente es una alternativa abierta; no se clasifica como defecto sin evidencia de indeterminación de competencias. |
| REJ-ambigua_C | STATUTORY_DELEGATION | Las mayorías y plazos procedimentales son desarrollo legal; la competencia de investidura está asignada. |
| REJ-ambigua_F | STATUTORY_DELEGATION | Las sanciones de bancada requieren desarrollo legal; no se presume un defecto constitucional. |
| REJ-ambigua_G | DESIGN_OPTION_PENDING | La elección entre listas abiertas, cerradas o mixtas es una decisión legislativa legítima. |
| REJ-ambigua_N | DESIGN_OPTION_PENDING | El método concreto de selección de autoridades de control permanece abierto y requiere evidencia comparativa. |
| REJ-ambigua_Q | TECHNICAL_IMPLEMENTATION | Los protocolos operativos de excepciones no son, por sí solos, ambigüedad constitucional bloqueante. |

## 8. Unresolved questions

- Revisión jurídica especializada.
- Validación empírica con datasets reales.
- Prueba de recuperación independiente de la autoridad comprometida.
- Completar validación empírica con datasets reales y metadatos reproducibles.
- Ejecutar escenarios compostos MX y niveles A/B/C con registros de ejecución.
- Realizar revisión jurídica especializada antes de afirmar compatibilidad legal.

## 9. Corrective requirements

### memoria_C

- Debilidad: El artículo C requiere decisiones de investidura y sustitución, pero no desarrolla la trazabilidad de esas decisiones. Resultado derivado del modelo sintético; no prueba desempeño empírico.
- Mecanismo: Si no queda registro de las decisiones y sus fundamentos, las autoridades pueden actuar con información desactualizada.
- Autoridad responsable: Cámara de Representantes y revisión judicial existente
- Nivel legal: Estatutario y operativo
- Corrección mínima: Revise el artículo C: agregue expedientes versionados de investidura, censura y sustitución, con responsables, fundamentos y resultados.
- Riesgo secundario: La corrección puede crear nuevas dependencias si no se demuestra su independencia y recuperación.
- Evidencia y pruebas: REC-01, META-15, META-17
- Si la autoridad correctora está comprometida: Activar revisión, custodia y recuperación independiente ya previstas; no concentrar la recuperación en la autoridad investigada.
- Anti-monopolio: Examinar nombramientos, presupuesto, información, uso político, dependencia administrativa, recurso y recuperación independiente del control propuesto.

### memoria_N

- Debilidad: El artículo N no desarrolla la trazabilidad de las convocatorias, evaluaciones y decisiones de selección. Resultado derivado del modelo sintético; no prueba desempeño empírico.
- Mecanismo: Si no queda registro de las decisiones y sus fundamentos, las autoridades pueden actuar con información desactualizada.
- Autoridad responsable: Corte Constitucional y órganos de control con acceso independiente
- Nivel legal: Constitucional con desarrollo legal
- Corrección mínima: Revise el artículo N: agregue expedientes versionados de las convocatorias, evaluaciones y decisiones, con responsables y motivos.
- Riesgo secundario: La corrección puede crear nuevas dependencias si no se demuestra su independencia y recuperación.
- Evidencia y pruebas: REC-01, META-10, META-15
- Si la autoridad correctora está comprometida: Activar revisión, custodia y recuperación independiente ya previstas; no concentrar la recuperación en la autoridad investigada.
- Anti-monopolio: Examinar nombramientos, presupuesto, información, uso político, dependencia administrativa, recurso y recuperación independiente del control propuesto.

### punto_unico_P

- Debilidad: El artículo P exige interoperabilidad y soberanía digital, pero el modelo de estrés todavía identifica una dependencia única de la plataforma. Resultado derivado del modelo sintético; no prueba desempeño empírico.
- Mecanismo: Si un administrador central controla credenciales o registros, puede alterar la evidencia o suspender el acceso de los controles.
- Autoridad responsable: Custodios independientes y autoridad de revisión existente
- Nivel legal: Constitucional con implementación técnica
- Corrección mínima: Revise el artículo P: implemente custodia distribuida, copias independientes, portabilidad y administración separada. El ajuste actual de 0.5 solo reduce la severidad; para eliminar el punto único se requiere una alternativa operativa real.
- Riesgo secundario: La replicación de credenciales puede crear nuevas dependencias si no se controlan acceso, versionado y recuperación.
- Evidencia y pruebas: META-09, META-10, REC-01
- Si la autoridad correctora está comprometida: Activar revisión, custodia y recuperación independiente ya previstas; no concentrar la recuperación en la autoridad investigada.
- Anti-monopolio: Examinar nombramientos, presupuesto, información, uso político, dependencia administrativa, recurso y recuperación independiente del control propuesto.

### memoria_Q

- Debilidad: El artículo Q no desarrolla la trazabilidad de las medidas excepcionales y de los recursos utilizados. Resultado derivado del modelo sintético; no prueba desempeño empírico.
- Mecanismo: Si no queda registro de las decisiones y sus fundamentos, las autoridades pueden actuar con información desactualizada.
- Autoridad responsable: Autoridades competentes y revisión judicial existente
- Nivel legal: Estatutario y operativo
- Corrección mínima: Revise el artículo Q: agregue expedientes versionados de las medidas excepcionales, con causal, duración, responsables y resultados.
- Riesgo secundario: La corrección puede crear nuevas dependencias si no se demuestra su independencia y recuperación.
- Evidencia y pruebas: REC-01, META-05, META-15
- Si la autoridad correctora está comprometida: Activar revisión, custodia y recuperación independiente ya previstas; no concentrar la recuperación en la autoridad investigada.
- Anti-monopolio: Examinar nombramientos, presupuesto, información, uso político, dependencia administrativa, recurso y recuperación independiente del control propuesto.

### incentivo_mayoria_C

- Debilidad: El modelo representa un beneficio mayor de la mayoría al capturar el Gobierno que el costo de ser detectada. Resultado derivado del modelo sintético; no prueba desempeño empírico.
- Mecanismo: Si el beneficio de controlar el Gobierno supera el costo de detección, la mayoría puede debilitar los controles que debería respetar.
- Autoridad responsable: Cámara de Representantes y revisión judicial existente
- Nivel legal: Constitucional con desarrollo legal
- Corrección mínima: Revise el artículo C y el régimen de control: fortalezca la detección independiente y haga que el beneficio de captura no supere el costo de ser detectado.
- Riesgo secundario: La corrección puede crear nuevas dependencias si no se demuestra su independencia y recuperación.
- Evidencia y pruebas: ST-SENS-01, META-07, META-08
- Si la autoridad correctora está comprometida: Activar revisión, custodia y recuperación independiente ya previstas; no concentrar la recuperación en la autoridad investigada.
- Anti-monopolio: Examinar nombramientos, presupuesto, información, uso político, dependencia administrativa, recurso y recuperación independiente del control propuesto.

### incentivo_ejecutivo_N

- Debilidad: El modelo representa un beneficio del Ejecutivo al influir en las autoridades de control que supera el costo de ser detectado. Resultado derivado del modelo sintético; no prueba desempeño empírico.
- Mecanismo: Si el Ejecutivo puede beneficiar a quienes vigila sin un costo suficiente de detección, puede debilitar su independencia.
- Autoridad responsable: Corte Constitucional y órganos de control con acceso independiente
- Nivel legal: Constitucional con desarrollo legal
- Corrección mínima: Revise el artículo N y el régimen de nombramientos: fortalezca la detección independiente y reduzca el beneficio de influencia sobre las autoridades de control.
- Riesgo secundario: La corrección puede crear nuevas dependencias si no se demuestra su independencia y recuperación.
- Evidencia y pruebas: ST-SENS-01, META-07, META-08
- Si la autoridad correctora está comprometida: Activar revisión, custodia y recuperación independiente ya previstas; no concentrar la recuperación en la autoridad investigada.
- Anti-monopolio: Examinar nombramientos, presupuesto, información, uso político, dependencia administrativa, recurso y recuperación independiente del control propuesto.


## 10. Regression plan

| Prueba | Familia | Estado | Propósito |
|---|---|---|---|
| REC-01 | ARCHITECTURE_REGRESSION | NOT_RUN | Verificar la corrección de memoria_Q y detectar regresiones. |
| META-15 | HARNESS_META_TEST | PASS | Comportamiento verificado con fixture sintético. |
| META-17 | HARNESS_META_TEST | PASS | Comportamiento verificado con fixture sintético. |
| META-10 | HARNESS_META_TEST | PASS | Comportamiento verificado con fixture sintético. |
| META-09 | HARNESS_META_TEST | PASS | Comportamiento verificado con fixture sintético. |
| META-05 | HARNESS_META_TEST | PASS | Comportamiento verificado con fixture sintético. |
| ST-SENS-01 | ARCHITECTURE_REGRESSION | NOT_RUN | Verificar la corrección de incentivo_ejecutivo_N y detectar regresiones. |
| META-07 | HARNESS_META_TEST | PASS | Comportamiento verificado con fixture sintético. |
| META-08 | HARNESS_META_TEST | PASS | Comportamiento verificado con fixture sintético. |
| META-01 | HARNESS_META_TEST | PASS | Comportamiento verificado con fixture sintético. |
| META-02 | HARNESS_META_TEST | PASS | Comportamiento verificado con fixture sintético. |
| META-03 | HARNESS_META_TEST | PASS | Comportamiento verificado con fixture sintético. |
| META-04 | HARNESS_META_TEST | PASS | Comportamiento verificado con fixture sintético. |
| META-06 | HARNESS_META_TEST | PASS | Comportamiento verificado con fixture sintético. |
| META-11 | HARNESS_META_TEST | PASS | Comportamiento verificado con fixture sintético. |
| META-12 | HARNESS_META_TEST | PASS | Comportamiento verificado con fixture sintético. |
| META-13 | HARNESS_META_TEST | PASS | Comportamiento verificado con fixture sintético. |
| META-14 | HARNESS_META_TEST | PASS | Comportamiento verificado con fixture sintético. |
| META-16 | HARNESS_META_TEST | PASS | Comportamiento verificado con fixture sintético. |

## 11. Machine-readable output

- Archivo: `harness/SPEC-004/reports/machine-output.json`.
- Hallazgos activos: 6; rechazados: 6.
- El JSON y este informe se validan por consistencia de identificadores y contadores.
- Los resultados sintéticos no constituyen evidencia empírica ni certificación de seguridad.


## Anexo — Cláusulas exactas del input

### memoria_C

Artículo C. Investidura y sustitución del Gobierno. La investidura del Primer Ministro requerirá la aprobación de la Cámara. La pérdida de confianza que produzca la sustitución del Gobierno se tramitará mediante moción de censura constructiva, que identificará simultáneamente al sucesor. La ley y el reglamento establecerán mayorías, plazos y garantías contra el bloqueo.

### memoria_N

Artículo N. Selección independiente de autoridades de control. La selección de las autoridades de investigación y vigilancia se realizará mediante procedimientos públicos, plurales, objetivos y sujetos a incompatibilidades, declaración de intereses, evaluación de mérito y control de conflictos. Ninguna autoridad sometida a su vigilancia tendrá poder unilateral de nominación.

### punto_unico_P

Artículo P. Interoperabilidad y soberanía digital. Los sistemas públicos interoperarán mediante estándares documentados, control de acceso, portabilidad, continuidad y auditoría. Ningún proveedor o administrador de infraestructura podrá adquirir atribuciones públicas por el control técnico de plataformas o registros.

### memoria_Q

Artículo Q. Control de excepciones y seguridad. Los estados de excepción deberán identificar causal, ámbito, duración, medidas, controles y condiciones de terminación. Las competencias extraordinarias no se extenderán a materias no habilitadas. La información de seguridad legalmente reservada será auditable por autoridades competentes bajo protocolos de protección.

### incentivo_mayoria_C

Artículo C. Investidura y sustitución del Gobierno. La investidura del Primer Ministro requerirá la aprobación de la Cámara. La pérdida de confianza que produzca la sustitución del Gobierno se tramitará mediante moción de censura constructiva, que identificará simultáneamente al sucesor. La ley y el reglamento establecerán mayorías, plazos y garantías contra el bloqueo.

### incentivo_ejecutivo_N

Artículo N. Selección independiente de autoridades de control. La selección de las autoridades de investigación y vigilancia se realizará mediante procedimientos públicos, plurales, objetivos y sujetos a incompatibilidades, declaración de intereses, evaluación de mérito y control de conflictos. Ninguna autoridad sometida a su vigilancia tendrá poder unilateral de nominación.
