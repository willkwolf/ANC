# ANC — Input, Process y Outcome

## Macro proceso

- **Input:** documento con la propuesta de una Asamblea Constituyente, reglas, organismos, dependencias, modificaciones e incentivos.
- **Process:** el harness somete la propuesta a estrés de seguridad soberana mediante un modelo secuencial de agentes, memoria y trazabilidad.
- **Outcome:** informe de seguridad con fallas, vectores de mejora y cadenas causales que relacionan reglas ambiguas, incentivos cruzados, dependencias circulares y pérdida de memoria con riesgo de captura.

## Formato de entrada

El documento puede incluir narración libre y un bloque `json` con la estructura `document_id`, `organisms`, `rules`, `dependencies`, `modifications` e `incentives`.

## Ejecución

```bash
python3 -B harness/SPEC-003/scripts/run_anc.py
```

Los resultados se guardan en `harness/SPEC-003/reports/anc/` (`security-report.json`, `security-report.md` y `summary.json`) y se consolidan en `harness/SPEC-003/reports/synthetic-report.md`.

## Interpretación

El informe distingue **Input** (propuesta y modificaciones), **Process** (detección de ambigüedad, puntos únicos, dependencias circulares, incentivos y memoria) y **Outcome** (métricas, fallas, cadenas causales y vectores de mejora). La entrada actual es sintética: las cadenas causales son hipótesis del modelo, no evidencia de captura real.
