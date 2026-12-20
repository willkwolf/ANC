---
name: run-experiment
description: "Prepara o ejecuta los experimentos empíricos EXP-01 a EXP-05."
---

# Run experiment

## Cuándo usarla

Para trabajar EXP-01, EXP-02, EXP-03, EXP-04 o EXP-05.

## Pasos

1. Lee el experimento en `harness/SPEC-003/manifest.json`.
2. Verifica datos, fuentes, licencia y criterios de medición.
3. Si los datos no están disponibles, conserva `pending` y documenta la brecha.
4. Si están disponibles, registra dataset, comando, supuestos y salida en `data/evidence/`.
5. Actualiza el estado del experimento y genera reporte.
6. Ejecuta validador y tests.

## Salidas

- Dataset y evidencia versionados cuando existan.
- Resultado o brecha documentada.
- Estado del experimento actualizado.

## Reglas

No afirmar inferencia causal sin diseño y datos suficientes; las correlaciones son indicios, no pruebas automáticas de responsabilidad.
