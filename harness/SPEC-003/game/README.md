# Modelos de juego sintéticos

Esta carpeta contiene modelos normal-forma de dos jugadores para ST-01 a ST-08 y modelos extensivos para MX-01 a MX-05.

## Advertencia

Los payoffs, acciones, coaliciones y perfiles son ilustrativos y sintéticos. No estiman preferencias reales, no prueban legitimidad constitucional y no deben interpretarse como evidencia empírica. Los datasets EMP referenciados son contexto descriptivo y no calibran los payoffs. MX-05 usa un actor externo abstracto y no atribuye interferencia a ningún Estado.

## Archivos

- `registry.json`: índice canónico de modelos.
- `models/<CASE-ID>.json`: modelos normales o extensivos, variantes A/B/C, sensibilidad y, cuando aplica, coaliciones y nodo de azar.
- `../scripts/extensive_engine.py`: backward induction, equilibrios puros, desviaciones unilaterales/coalición y análisis de sensibilidad.

## Ejecución

```bash
python3 -B harness/SPEC-003/scripts/run_games.py
```

Los resultados se guardan en `reports/games/` y se consolidan en `reports/synthetic-report.md`. El número de equilibrios no es una puntuación de resiliencia y no es comparable entre tipos de modelo.
