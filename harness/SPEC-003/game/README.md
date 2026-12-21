# Modelos de juego sintéticos

Esta carpeta contiene modelos normal-forma de dos jugadores para ST-01 a ST-08 y MX-01 a MX-04.

## Advertencia

Los payoffs, acciones y perfiles son ilustrativos y sintéticos. No estiman preferencias reales, no prueban legitimidad constitucional y no deben interpretarse como evidencia empírica.

## Archivos

- `registry.json`: índice canónico de modelos.
- `models/<CASE-ID>.json`: funciones de pago baseline y reforma, acciones y perfiles de estrategia puros, mixtos y de control.

## Ejecución

```bash
python3 -B harness/SPEC-003/scripts/run_games.py
```

Los resultados se guardan en `reports/games/` y se consolidan en `reports/synthetic-report.md`. SPEC-004 consume estos modelos como contexto SYN y no sobrescribe los archivos versionados de `models/MX-*.json`; su certificado está en `harness/SPEC-004/reports/report.md`.
