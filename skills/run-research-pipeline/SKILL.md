---
name: run-research-pipeline
description: "Ejecuta los pipelines estructural, sintético y SPEC-004, incluida la evaluación ANC y los snapshots EMP descriptivos."
---

# Run research pipeline

## Cuándo usarla

Para validar el harness, preparar todos los casos, ejecutar la evaluación ANC sintética y SPEC-004, generar reportes y comprobar la investigación disponible.

## Pasos

1. Lee `AGENTS.md` y `docs/architecture.md`.
2. Ejecuta desde la raíz:

   ```bash
   python3 -B harness/SPEC-003/scripts/validate_harness.py --report harness/SPEC-003/reports/validation-latest.json
   python3 -B harness/SPEC-003/scripts/run_all.py
   python3 -B harness/SPEC-003/scripts/build_report.py
   python3 -B harness/SPEC-003/scripts/run_anc.py
   python3 -B harness/SPEC-003/scripts/run_synthetic.py
   python3 -B harness/SPEC-003/scripts/run_research.py
   python3 -B harness/SPEC-004/scripts/run_spec004.py
   python3 -B -m unittest discover -s tests -v
   ```

3. Revisa `harness/SPEC-003/reports/research-report.md`, `harness/SPEC-003/reports/anc/security-report.md`, `harness/SPEC-003/reports/anc/fiscal-report.md`, `harness/SPEC-003/reports/synthetic-report.md` y `harness/SPEC-004/reports/report.md`, incluyendo fallas, cadenas causales, recomendaciones por artículo, criterios C1–C5, escenarios FIS, snapshots EMP descriptivos, bloqueos G6/G7, limitaciones y errores.
4. Para publicar en remoto, haz push en una rama `vibe/**` con cambios en scripts, casos, manifiesto, requisitos, datasets o tests. El workflow `publish-report.yml` ejecuta `run_research.py` y commitea los reportes de SPEC-003 y SPEC-004; si existe un PR abierto, no commitea y utiliza los artefactos de CI. En `main`, `publish-main.yml` ejecuta el pipeline integral y commitea solo los reportes modificados, sin force-push.

## Salidas

- `validation-latest.json`.
- Reportes JSON de los casos en `reports/cases/`.
- Informe Markdown en `reports/research-report.md`.
- Informe de seguridad ANC en `reports/anc/security-report.md`, resultados JSON y recomendaciones vinculadas a los artículos del input.
- Evaluación fiscal sintética en `reports/anc/fiscal-report.md` y `fiscal-report.json`: cinco criterios, ocho escenarios FIS y validación formal SPEC-004 pendiente.
- Resultados sintéticos, evaluación ANC consolidada, limitaciones y errores en `reports/synthetic-report.md`.
- Certificado, matriz C1–C5, hallazgos, trazas, gates y meta-tests en `harness/SPEC-004/reports/`.
- Resultado de tests.
- `publish-info.json` cuando el workflow de publicación commitea en remoto.

## Reglas

No presentar experimentos pendientes como ejecutados ni inventar resultados empíricos.
No presentar resultados sintéticos como evidencia empírica.
No presentar las cadenas causales ANC como pruebas de captura real; son salidas del modelo sintético.
No presentar los resultados FIS o `PASS_SYNTHETIC` como superación formal de SPEC-004 ni como validación jurídica o empírica.
