# SPEC-003 Test Harness

Harness versión `0.7.0`, en fase de diseño.

## Estado

- 18 casos indexados: 5 históricos, 8 adversariales y 5 compuestos.
- Ningún caso HT/ST/MX tiene evidencia empírica de ejecución completa.
- `EXP-01` a `EXP-05` están pendientes como experimentos formales con microdatos; sus versiones sintéticas están ejecutadas.
- Hay datasets sintéticos, 13 modelos de juego sintéticos y tres snapshots empíricos descriptivos versionados (SECOP, V-Dem/OWID y Banco Mundial).
- El registro documental indexa cinco eventos; no ejecuta replays históricos.
- La evaluación ANC secuencial está disponible en `scripts/run_anc.py`; lee `anc/inputs/propuesta-anc.md` y su modelo `anc/inputs/propuesta-anc.model.json`, y genera `reports/anc/`.
- `run_case.py` solo valida y prepara el caso; no contiene un motor empírico de simulación constitucional.

## Estructura

- `manifest.json`: índice canónico de casos, experimentos y scripts.
- `cases/`: un JSON por caso, organizado por tipo.
- `data/inputs/catalog.json`: catálogo canónico de evidencia y consumidores.
- `data/inputs/synthetic/`: fixtures sintéticos.
- `data/inputs/empirical/`: snapshots reales, hashes, consultas y limitaciones; su uso es descriptivo.
- `data/inputs/historical/`: registro de fuentes; no ejecuta replays.
- `game/`: modelos normales y extensivos sintéticos, incluida la variante abstracta de interferencia informativa MX-05.
- `data/evidence/`: evidencia observada cuando exista.
- `scripts/`: validador, runner, evaluación ANC y pipeline de reportes.
- `reports/`: reportes generados por los scripts, incluidos `reports/anc/` y `publish-info.json` con trazabilidad del workflow de publicación.

## Comandos

Desde la raíz del repositorio:

```bash
python3 -B harness/SPEC-003/scripts/run_research.py
python3 -B -m unittest discover -s tests -v

# Opcional: refresca snapshots reales; requiere red y puede cambiar hashes
python3 -B harness/SPEC-003/scripts/fetch_empirical.py
```

El orquestador `run_research.py` guarda el informe completo en `reports/research-report.md`, el certificado agregado en `research-results.json` y los reportes de casos en `reports/cases/`. `run_anc.py` genera el informe de seguridad ANC en `reports/anc/`; `run_synthetic.py` ejecuta exclusivamente la capa sintética y la consolida en `reports/synthetic-report.md`.

La validación comprueba estructura, índice, estados y corrección `PAR-PARTY-001`. `build_dataset_catalog.py` valida hashes, filas, variables y campos sensibles de SECOP. `run_empirical.py` calcula únicamente métricas descriptivas con denominadores explícitos; `run_historical_documents.py` mantiene los replays en cero. La refrescación de snapshots es opcional y requiere red.
