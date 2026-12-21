---
name: run-research-pipeline
description: "Ejecuta el pipeline estructural de SPEC-003 y genera el informe Markdown."
---

# Run research pipeline

## Cuándo usarla

Para validar el harness, preparar todos los casos, generar reportes y comprobar la investigación disponible.

## Pasos

1. Lee `AGENTS.md` y `docs/architecture.md`.
2. Ejecuta desde la raíz:

   ```bash
   python3 -B harness/SPEC-003/scripts/validate_harness.py --report harness/SPEC-003/reports/validation-latest.json
   python3 -B harness/SPEC-003/scripts/run_all.py
   python3 -B harness/SPEC-003/scripts/build_report.py
   python3 -B harness/SPEC-003/scripts/run_synthetic.py
   python3 -B -m unittest discover -s tests -v
   ```

3. Revisa `harness/SPEC-003/reports/research-report.md` y `harness/SPEC-003/reports/synthetic-report.md`, incluyendo limitaciones y errores.
4. Para publicar en remoto, haz push en una rama `vibe/**` con cambios en scripts, casos, manifiesto, requisitos o tests. El workflow `publish-report.yml` generará y commiteará los reportes automáticamente; si existe un PR abierto, no commitea y utiliza los artefactos de CI. En `main`, `publish-main.yml` ejecuta el pipeline y commitea solo los reportes modificados, sin force-push.

## Salidas

- `validation-latest.json`.
- Reportes JSON de los casos en `reports/cases/`.
- Informe Markdown en `reports/research-report.md`.
- Resultados sintéticos, limitaciones y errores en `reports/synthetic-report.md`.
- Escenarios de memoria y trazabilidad en `reports/memory/`.
- Resultado de tests.
- `publish-info.json` cuando el workflow de publicación commitea en remoto.

## Reglas

No presentar experimentos pendientes como ejecutados ni inventar resultados empíricos.
No presentar resultados sintéticos como evidencia empírica.
No modelar capacidades operativas de Estados reales; usar actores ficticios y escenarios defensivos abstractos.
