# SPEC-004 — Validación constitucional fiscal y adversarial

## Propósito

Especifica la ejecución reproducible de la propuesta ANC-ANTEPROYECTO-002 y del bloque ANC-ARQ-004. SPEC-004 no certifica constitucionalidad, no mide resiliencia mediante una puntuación universal y no convierte snapshots empíricos en experimentos causales.

## Entradas

- `anc/inputs/propuesta-anc.md` y el bloque JSON embebido en `anc/inputs/propuesta-anc.md`.
- `harness/SPEC-003/reports/anc/security-report.json`.
- `harness/SPEC-003/reports/anc/fiscal-report.json`.
- `harness/SPEC-003/manifest.json` y sus reportes de validación, juegos, histórico y experimentos.
- `harness/SPEC-004/data/inputs/empirical/manifest.json` y snapshots versionados.
- `harness/SPEC-004/data/inputs/sources/source-register.json`.
- `harness/SPEC-003/reports/experiments/summary.json` y el registro de experimentos de SPEC-003.
- `harness/SPEC-004/data/inputs/protocols/`: contrato común de evidencia, protocolo FIS, arquitectura de referencia REC y matriz jurídica.

## Capas de evidencia

| Capa | Uso permitido |
|---|---|
| SYN | Escenarios, payoffs y modelos deterministas sintéticos. |
| DOC | Fuentes documentales localizadas y su estado de verificación. |
| HIS | Reconstrucción histórica; no equivale a replay causal. |
| EMP | Descriptive statistics y trazabilidad de snapshots; no calibración automática. |
| MOD | Modelos y supuestos explícitos. |
| LEG | Texto normativo sujeto a revisión jurídica especializada. |
| INF | Inferencias y hipótesis, separadas de observaciones. |

## Estados de validación

Los estados `SYNTHETIC_EXECUTED`, `DATASET_REPRODUCED`, `FORMAL_VERIFIED`, `OPERATIONAL_TEST_PASSED` y `LEGAL_REVIEW_SIGNED` son independientes. Una ejecución sintética no eleva una clase EMP, MOD, LEG o INF. El contrato común exige fuente, hash, transformación, método, supuestos, límites, resultado, revisor y aprobación antes de cualquier promoción.

## Escenarios

- MX-01 a MX-04, con variantes A/B/C y sensibilidad.
- FIS-01 a FIS-08 para los criterios C1 a C5 y los escenarios adversariales ANC-ARQ-004. El protocolo versionado añade actor, activos, capacidades, precondiciones, secuencia, salvaguardas, resultado esperado, criterio de fallo y evidencia requerida; FIS-COMP-01 queda pendiente de ejecución independiente.
- REC-01 con recuperación independiente y recuperación comprometida sintéticas. EXP-05 se vincula a la prueba operativa de la arquitectura de referencia, sin duplicar evidencia.

Cada ejecución registra caso, variante, supuestos, estado, salida, evidencia y límites. Los contadores distinguen casos indexados, preparados, ejecutados, superados, fallidos, bloqueados, omitidos e invalidados, y separan ejecuciones sintéticas, datasets de EXP reproducidos y snapshots EMP descriptivos, modelos formalmente verificados, experimentos empíricos completados, pruebas operativas y revisiones jurídicas firmadas. El contador ambiguo `experiments_executed` no se admite. No se permite afirmar ejecución total con contadores contradictorios.

## Gates

| Gate | Condición |
|---|---|
| G0 | Entradas, referencias canónicas, documentación y contratos válidos; el modelo lateral retirado no puede ser referenciado. |
| G1 | Requisitos normalizados y trazables. |
| G2 | Ausencia de dependencias circulares no resueltas. |
| G3 | Inventario completo de escenarios y supuestos. |
| G4 | Evidencia EMP descriptiva validada; no implica experimento causal. |
| G5 | Ejecución sintética completada; no certifica el mundo real. |
| G6 | Recuperación operativa demostrada con tres dominios independientes, RTO/RPO, hashes y testigo; permanece bloqueado si solo hay modelos sintéticos. |
| G7 | Concepto jurídico escrito y firmado por especialistas; una matriz o revisión automática no lo sustituye. |
| G8 | Reports consistentes y meta-tests superados. |

## Salidas

- `execution-certificate.json`, `summary.json`, `findings.json`, `scenarios.json`.
- `acceptance-matrix.json` con C1–C5, distinción operativa y estado formal `PENDING`.
- `evidence-register.json`, `traceability.json`, `meta-tests.json`.
- `machine-output.json` y `report.md`.

## Aceptación

El estado global puede ser `VALID` solo cuando todos los gates relevantes estén superados y C5, EXP-01–05 tengan la evidencia de su clase correspondiente. Con C5, G6 o G7 pendientes, el resultado debe ser `PARTIAL`, conservando explícitamente las limitaciones. Los hallazgos sin resolver no se ocultan y cada requisito correctivo conserva su cadena de trazabilidad y sus pruebas de regresión.
