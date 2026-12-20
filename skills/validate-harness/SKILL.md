---
name: validate-harness
description: "Valida la estructura del harness SPEC-003 y el registro de correcciones."
---

# Validate harness

## Cuándo usarla

Antes de entregar cambios en casos, manifiesto, requisitos o scripts.

## Pasos

1. Lee `AGENTS.md` y `docs/architecture.md`.
2. Ejecuta desde la raíz:

   ```bash
   python3 -B harness/SPEC-003/scripts/validate_harness.py --report harness/SPEC-003/reports/validation-latest.json
   ```

3. Si hay errores, corrige la fuente canónica y repite la validación.
4. Revisa que el reporte refleje el estado real de ejecución.

## Salidas

- Reporte JSON en `harness/SPEC-003/reports/validation-latest.json`.
- Resultado de estructura válido o lista de errores.

## Reglas

La validación estructural no equivale a ejecución de simulaciones ni a evidencia empírica.
