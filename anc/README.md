# ANC — Input, Process y Outcome

## Macro proceso

- **Input único:** `anc/inputs/propuesta-anc.md`, con articulado y modelo estructurado JSON embebido y versionado en Git.
- **Process:** el harness somete la propuesta a estrés de seguridad soberana mediante un modelo secuencial de agentes, memoria y trazabilidad.
- **Outcome:** informe de seguridad con fallas, cadenas causales, vectores de mejora y recomendaciones que vinculan cada mecanismo con los artículos o reglas del input.

## Formato de entrada

- `anc/inputs/propuesta-anc.md` es el único input y contiene la versión canónica 0.4: articulado, concordancia jurídica y modelo JSON embebido.
- El historial de Git conserva las versiones anteriores; no se mantienen copias paralelas dentro de `anc/inputs/`.
- El bloque JSON contiene `document_id`, `organisms`, `rules`, `dependencies`, `modifications`, `incentives` y `fiscal_architecture`.
- El loader exige el bloque JSON embebido y rechaza modelos laterales para evitar divergencia entre fuentes.
- Los valores numéricos del modelo embebido son supuestos sintéticos; no son mediciones ni conclusiones jurídicas del anteproyecto.
- Cada regla puede incluir `narrative` con la interpretación natural del problema, el mecanismo, los efectos y la corrección para ingeniería constitucional.
- El loader extrae los bloques `Artículo A–R`, artículos numerados y `Artículo S–V` del Markdown y conserva su texto exacto, sección y línea para reconstruir cada hallazgo hasta la fuente del input.

## Versionado del input único

La única fuente de entrada es `anc/inputs/propuesta-anc.md`, versión 0.4. Cada cambio del articulado y del modelo se realiza en el mismo archivo y se conserva en el historial Git. La versión 0.4 integra pluralismo territorial, subsidiariedad y gobernanza cooperativa de comunes hidrográficos, sin crear entidades territoriales automáticas ni alterar títulos o límites. No crear archivos JSON laterales ni snapshots de propuestas dentro de `anc/inputs/`.

## Ejecución

```bash
python3 -B harness/SPEC-003/scripts/run_anc.py
python3 -B harness/SPEC-004/scripts/run_spec004.py
python3 -B harness/SPEC-003/scripts/run_research.py
```

Los resultados se guardan en `harness/SPEC-003/reports/anc/` (`security-report.json`, `security-report.md`, `fiscal-report.json`, `fiscal-report.md` y `summary.json`) y se consolidan en `harness/SPEC-003/reports/synthetic-report.md`.

## Interpretación

El informe distingue **Input** (documento, modelo y modificaciones), **Process** (detección de ambigüedad, puntos únicos, dependencias circulares, incentivos y memoria) y **Outcome** (métricas, fallas, cadenas causales y recomendaciones). La tabla de recomendaciones usa lenguaje natural y las columnas `Hallazgo`, `Artículo/regla ANC`, `Problema`, `Mecanismo causal`, `Efectos no deseados` y `Corrección sugerida`. Los campos JSON y los identificadores técnicos se conservan solamente en `security-report.json` para procesamiento; no se muestran en el informe legible. El informe incluye además una tabla de texto exacto del input con la sección, la línea y el bloque original asociado a cada hallazgo. Las cadenas causales son hipótesis del modelo sintético, no evidencia de captura real.

## Evaluación fiscal integrada

El bloque `fiscal_architecture` del modelo embebido define cinco criterios C1–C5, controles con estados `defined`, `partial` o `missing`, y ocho escenarios FIS-01 a FIS-08. `fiscal_engine.py` calcula estados `PASS_SYNTHETIC`, `PARTIAL` o `FAIL_SYNTHETIC` a partir de esos controles. `PASS_SYNTHETIC` no certifica operación jurídica ni resistencia real: `formal_spec004_executed` permanece en `false` como señal de que la validación formal sigue pendiente; el harness SPEC-004 sí ejecuta la capa sintética y publica su certificado en `harness/SPEC-004/reports/`.
