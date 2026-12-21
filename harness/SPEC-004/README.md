# Harness SPEC-004

Validación reproducible de la propuesta fiscal ANC y de los escenarios adversariales FIS-01 a FIS-08.

## Ejecución

Desde la raíz del repositorio:

```bash
python3 -B harness/SPEC-004/scripts/fetch_datasets.py
python3 -B harness/SPEC-004/scripts/run_spec004.py
python3 -B harness/SPEC-003/scripts/run_research.py
```

El descargador es opcional: los snapshots ya versionados se usan si no hay red. `run_spec004.py` requiere los reportes ANC de SPEC-003 y genera el certificado, los hallazgos, las trazas, los gates, los meta-tests, la matriz `acceptance-matrix.json` y los reports en `reports/`. `run_research.py` regenera también los informes consolidados de SPEC-003.

## Límites

- Los payoffs y escenarios MX/FIS/REC son sintéticos; `PASS_SYNTHETIC` no certifica desempeño institucional real.
- Los datasets EMP son descriptivos y no alimentan calibración causal automática.
- G6 permanece `BLOCKED` hasta demostrar recuperación de la arquitectura real.
- G7 permanece `BLOCKED` hasta revisión jurídica especializada.
- No se calcula una puntuación universal de resiliencia.
- La matriz C1–C5 distingue el estado sintético del estado formal `PENDING`.

La especificación completa está en `specs/SPEC-004/specification.md`.
