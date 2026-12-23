# SPEC-003 Test Harness

Harness versión `0.7.0`, en fase de diseño.

## Estado

- 17 casos indexados: 5 históricos, 8 adversariales y 4 compuestos.
- Ningún caso tiene evidencia empírica de ejecución.
- `EXP-01` a `EXP-05` están pendientes como experimentos empíricos; sus versiones sintéticas están ejecutadas.
- Hay datasets sintéticos y 12 modelos de juego sintéticos disponibles.
- La evaluación ANC secuencial está disponible en `scripts/run_anc.py`; lee el único input canónico v0.4 (`anc/inputs/propuesta-anc.md`) y extrae su modelo JSON embebido. Genera `reports/anc/security-report.*` y `reports/anc/fiscal-report.*`, con cinco criterios y ocho escenarios FIS sintéticos.
- `run_case.py` solo valida y prepara el caso; no contiene un motor empírico de simulación constitucional.
- `run_research.py` orquesta SPEC-003, SPEC-004 y la regeneración de informes consolidados. Se detiene ante el primer fallo y no ejecuta generadores dependientes si una etapa previa falla.

## Estructura

- `manifest.json`: índice canónico de casos, experimentos y scripts.
- `cases/`: un JSON por caso, organizado por tipo.
- `data/inputs/`: documentación y datos de entrada; `data/inputs/synthetic/` contiene datasets sintéticos.
- `game/`: modelos de juego sintéticos y registro canónico.
- `data/evidence/`: evidencia observada cuando exista.
- `scripts/`: validador, runner, evaluación ANC y pipeline de reportes.
- `reports/`: reportes generados por los scripts, incluidos `reports/anc/` y `publish-info.json` con trazabilidad del workflow de publicación.

## Verificación integrada

Desde la raíz del repositorio:

```bash
python3 -B harness/SPEC-003/scripts/validate_harness.py --report harness/SPEC-003/reports/validation-latest.json
python3 -B harness/SPEC-003/scripts/run_research.py
python3 -B -m unittest discover -s tests -v
```

## Ejecución por componente

Para diagnóstico aislado, también están disponibles:

```bash
python3 -B harness/SPEC-003/scripts/run_all.py
python3 -B harness/SPEC-003/scripts/run_anc.py
python3 -B harness/SPEC-003/scripts/run_synthetic.py
python3 -B harness/SPEC-004/scripts/run_spec004.py
```

El pipeline guarda el informe completo en `reports/research-report.md` y los reportes de casos en `reports/cases/`. `run_anc.py` genera el informe de seguridad ANC y el informe fiscal sintético en `reports/anc/`; `run_synthetic.py` lo ejecuta y consolida sus métricas, fallas, cadenas causales, criterios C1–C5 y escenarios FIS en `reports/synthetic-report.md`, junto con resultados sintéticos, limitaciones y errores. `run_research.py` añade SPEC-004 y enlaza su certificado, snapshots EMP descriptivos y fuentes DOC/LEG en `../SPEC-004/reports/`. Los resultados FIS y `PASS_SYNTHETIC` no equivalen a validación formal SPEC-004.

La validación comprueba estructura, índice, estados y corrección `PAR-PARTY-001`. No ejecuta simulaciones empíricas ni genera evidencia empírica. `run_synthetic.py` ejecuta datasets y modelos sintéticos y documenta sus limitaciones.
