# Harness SPEC-004

Validación reproducible de la propuesta fiscal ANC y de los escenarios adversariales FIS-01 a FIS-08.

## Ejecución

Desde la raíz del repositorio:

```bash
python3 -B harness/SPEC-004/scripts/fetch_datasets.py
python3 -B harness/SPEC-004/scripts/run_spec004.py
python3 -B harness/SPEC-003/scripts/run_research.py
```

El descargador es opcional: los snapshots ya versionados se usan si no hay red. `run_spec004.py` requiere los reportes ANC y de experimentos de SPEC-003, el input ANC v0.3 con JSON embebido y los contratos de `data/inputs/protocols/`. Genera el certificado, los hallazgos, las trazas, los gates, los meta-tests, la matriz `acceptance-matrix.json` y los reports en `reports/`. `run_research.py` regenera también los informes consolidados de SPEC-003.

Los contratos versionan el protocolo adversarial FIS, el piloto de detección independiente de captura, la arquitectura de referencia REC-01/EXP-05, la matriz jurídica artículo por artículo y el contrato común de evidencia. Son inputs de trabajo: el protocolo FIS compuesto y el piloto de captura no están ejecutados, la arquitectura REC no es una prueba operativa y la matriz jurídica no contiene un concepto firmado.

## Límites

- Los payoffs y escenarios MX/FIS/REC son sintéticos; `PASS_SYNTHETIC` no certifica desempeño institucional real.
- Los datasets EMP son descriptivos y no alimentan calibración causal automática.
- G6 permanece `BLOCKED` hasta demostrar recuperación de la arquitectura real.
- G7 permanece `BLOCKED` hasta revisión jurídica especializada.
- No se calcula una puntuación universal de resiliencia.
- La matriz C1–C5 distingue el estado sintético del estado formal `PENDING`.
- Los contadores separan `synthetic_experiments_executed`, `datasets_reproduced`, `formal_models_verified`, `empirical_experiments_completed`, `operational_tests_passed` y `legal_reviews_signed`; el antiguo `experiments_executed` se rechaza por ambiguo. `datasets_reproduced` cuenta datasets de EXP reproducidos; `empirical_datasets_descriptivos` cuenta los snapshots descriptivos validados.

La especificación completa está en `specs/SPEC-004/specification.md`.
