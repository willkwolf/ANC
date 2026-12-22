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

## Escenarios

- MX-01 a MX-04, con variantes A/B/C y sensibilidad.
- FIS-01 a FIS-08 para los criterios C1 a C5 y los escenarios adversariales ANC-ARQ-004.
- REC-01 con recuperación independiente y recuperación comprometada.

Cada ejecución registra caso, variante, supuestos, estado, salida, evidencia y límites. Los contadores distinguen casos indexados, preparados, ejecutados, superados, fallidos, bloqueados, omitidos e invalidados. No se permite afirmar ejecución total con contadores contradictorios.

## Gates

| Gate | Condición |
|---|---|
| G0 | Entradas y referencias válidas. |
| G1 | Requisitos normalizados y trazables. |
| G2 | Ausencia de dependencias circulares no resueltas. |
| G3 | Inventario completo de escenarios y supuestos. |
| G4 | Evidencia EMP descriptiva validada; no implica experimento causal. |
| G5 | Ejecución sintética completada; no certifica el mundo real. |
| G6 | Recuperación de la arquitectura real demostrada; permanece bloqueado si solo hay modelos sintéticos. |
| G7 | Revisión jurídica especializada completada. |
| G8 | Reports consistentes y meta-tests superados. |

## Salidas

- `execution-certificate.json`, `summary.json`, `findings.json`, `scenarios.json`.
- `acceptance-matrix.json` con C1–C5, distinción operativa y estado formal `PENDING`.
- `evidence-register.json`, `traceability.json`, `meta-tests.json`.
- `machine-output.json` y `report.md`.

## Aceptación

El estado global puede ser `VALID` solo cuando todos los gates relevantes estén superados. Con G6 o G7 bloqueados, el resultado debe ser `PARTIAL`, conservando explícitamente las limitaciones. Los hallazgos sin resolver no se ocultan y cada requisito correctivo conserva su cadena de trazabilidad y sus pruebas de regresión.
