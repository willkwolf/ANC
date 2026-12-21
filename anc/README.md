# ANC — Input, Process y Outcome

## Macro proceso

- **Input:** anteproyecto de arquitectura constitucional y su modelo estructurado sintético.
- **Process:** el harness somete la propuesta a estrés de seguridad soberana mediante un modelo secuencial de agentes, memoria y trazabilidad.
- **Outcome:** informe de seguridad con fallas, cadenas causales, vectores de mejora y recomendaciones que vinculan cada mecanismo con los artículos o reglas del input.

## Formato de entrada

- `anc/inputs/propuesta-anc.md` contiene el anteproyecto narrativo y los artículos A–R.
- `anc/inputs/propuesta-anc.model.json` contiene el modelo legible por máquina con `document_id`, `organisms`, `rules`, `dependencies`, `modifications` e `incentives`.
- El loader también admite un bloque `json` embebido en el Markdown o un archivo JSON puro.
- Los valores numéricos del modelo lateral son supuestos sintéticos; no son mediciones ni conclusiones jurídicas del anteproyecto.

## Ejecución

```bash
python3 -B harness/SPEC-003/scripts/run_anc.py
```

Los resultados se guardan en `harness/SPEC-003/reports/anc/` (`security-report.json`, `security-report.md` y `summary.json`) y se consolidan en `harness/SPEC-003/reports/synthetic-report.md`.

## Interpretación

El informe distingue **Input** (documento, modelo y modificaciones), **Process** (detección de ambigüedad, puntos únicos, dependencias circulares, incentivos y memoria) y **Outcome** (métricas, fallas, cadenas causales y recomendaciones). La tabla de recomendaciones usa las columnas `Hallazgo`, `Artículo/regla ANC`, `Problema`, `Mecanismo causal`, `Efectos no deseados` y `Corrección sugerida`, e indica el campo JSON que debe modificarse cuando es posible. Las cadenas causales son hipótesis del modelo sintético, no evidencia de captura real.
