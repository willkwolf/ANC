---
name: run-research-pipeline
description: "Ejecuta el pipeline integral de SPEC-003, separando estructura, capa sintética, snapshots EMP descriptivos y fuentes documentales."
---

# Run research pipeline

## Cuándo usarla

Para validar el harness, preparar todos los casos, ejecutar la evaluación ANC sintética, calcular métricas descriptivas de snapshots versionados, indexar fuentes históricas y generar los informes.

## Pasos

1. Lee `AGENTS.md`, `docs/architecture.md` y `data/inputs/catalog.json` desde la raíz del repositorio.
2. Ejecuta:

   ```bash
   python3 -B harness/SPEC-003/scripts/run_research.py
   python3 -B -m unittest discover -s tests -v
   ```

3. Si necesitas diagnosticar una capa, ejecuta por separado `run_synthetic.py`, `build_dataset_catalog.py`, `run_empirical.py` o `run_historical_documents.py`.
4. Revisa `reports/research-report.md`, `reports/research-results.json`, `reports/anc/security-report.md`, `reports/synthetic-report.md`, `reports/empirical/report.md` y `reports/historical/documentary-report.md`, incluyendo limitaciones y errores.
5. No ejecutes `fetch_empirical.py` en CI. Es opcional, requiere red y puede cambiar snapshots y hashes; si se usa, revisa el diff y los metadatos antes de commitear.
6. Para publicar en remoto, haz push en una rama `vibe/**`. El workflow `publish-report.yml` genera y commiteará los reportes automáticamente; si existe un PR abierto, no commitea y utiliza los artefactos de CI. En `main`, `publish-main.yml` ejecuta el pipeline y commitea solo los reportes modificados, sin force-push.

## Salidas

- `validation-latest.json` y reportes JSON de casos en `reports/cases/`.
- Informe Markdown en `reports/research-report.md` y certificado agregado en `reports/research-results.json`.
- Informe de seguridad ANC en `reports/anc/security-report.md`, resultados JSON y recomendaciones vinculadas a los artículos del input.
- Resultados sintéticos, modelos de juego, limitaciones y errores en `reports/synthetic-report.md` y `reports/games/`.
- Catálogo validado en `reports/datasets/` y métricas EMP descriptivas en `reports/empirical/`.
- Registro documental en `reports/historical/documentary-report.md`; replays históricos en cero.
- Resultado de tests y `publish-info.json` cuando el workflow de publicación commitea en remoto.

## Reglas

No presentar experimentos pendientes como ejecutados ni inventar resultados empíricos.
No presentar resultados sintéticos como evidencia empírica.
No mezclar las capas SYN, EMP y DOC/HIS/LEG ni usar snapshots EMP para calibrar payoffs.
No presentar las cadenas causales ANC como pruebas de captura real; son salidas del modelo sintético.
No versionar datos personales de proveedores, documentos, cuentas o identificadores de contratos de SECOP.
