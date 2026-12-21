---
name: run-research-pipeline
description: "Ejecuta los pipelines estructural y sintético de SPEC-003, incluida la evaluación ANC, y genera los informes Markdown."
---

# Run research pipeline

## Cuándo usarla

Para validar el harness, preparar todos los casos, ejecutar la evaluación ANC sintética, generar reportes y comprobar la investigación disponible.

## Pasos

1. Lee `AGENTS.md` y `docs/architecture.md`.
2. Ejecuta desde la raíz:

   ```bash
   python3 -B harness/SPEC-003/scripts/validate_harness.py --report harness/SPEC-003/reports/validation-latest.json
   python3 -B harness/SPEC-003/scripts/run_all.py
   python3 -B harness/SPEC-003/scripts/build_report.py
   python3 -B harness/SPEC-003/scripts/run_anc.py
   python3 -B harness/SPEC-003/scripts/run_synthetic.py
   python3 -B -m unittest discover -s tests -v
   ```

3. Revisa `harness/SPEC-003/reports/research-report.md`, `harness/SPEC-003/reports/anc/security-report.md`, `harness/SPEC-003/reports/anc/fiscal-report.md` y `harness/SPEC-003/reports/synthetic-report.md`, incluyendo fallas, cadenas causales, recomendaciones por artículo, criterios C1–C5, escenarios FIS, limitaciones y errores.
4. Para publicar en remoto, haz push en una rama `vibe/**` con cambios en scripts, casos, manifiesto, requisitos o tests. El workflow `publish-report.yml` generará y commiteará los reportes automáticamente; si existe un PR abierto, no commitea y utiliza los artefactos de CI. En `main`, `publish-main.yml` ejecuta el pipeline y commitea solo los reportes modificados, sin force-push.

## Salidas

- `validation-latest.json`.
- Reportes JSON de los casos en `reports/cases/`.
- Informe Markdown en `reports/research-report.md`.
- Informe de seguridad ANC en `reports/anc/security-report.md`, resultados JSON y recomendaciones vinculadas a los artículos del input.
- Evaluación fiscal sintética en `reports/anc/fiscal-report.md` y `fiscal-report.json`: cinco criterios, ocho escenarios FIS y estado formal SPEC-004 no ejecutado.
- Resultados sintéticos, evaluación ANC consolidada, limitaciones y errores en `reports/synthetic-report.md`.
- Resultado de tests.
- `publish-info.json` cuando el workflow de publicación commitea en remoto.

## Reglas

No presentar experimentos pendientes como ejecutados ni inventar resultados empíricos.
No presentar resultados sintéticos como evidencia empírica.
No presentar las cadenas causales ANC como pruebas de captura real; son salidas del modelo sintético.
No presentar los resultados FIS o `PASS_SYNTHETIC` como superación formal de SPEC-004 ni como validación jurídica o empírica.
