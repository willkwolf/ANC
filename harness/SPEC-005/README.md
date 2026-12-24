# Harness SPEC-005 — Gobierno del modelado de juegos

SPEC-005 define el contrato de arquitectura para modelar juegos institucionales con Open Game Engine (OGE). El estado normativo es `proposed`; este harness no lo marca `implemented`.

## Estado actual

- G0 `BLOCKED`: la discrepancia MIT/AGPL de OGE requiere aclaración del titular/mantenedor y decisión legal documentada.
- No hay paquete Haskell ANC integrado ni dependencia OGE fijada en este harness.
- El entorno no provisiona GHC, Cabal o Stack; por tanto no hay build Haskell que presentar como evidencia.
- Los 12 JSON de `harness/SPEC-003/game/models/` se congelan como fixtures sintéticos legados, no como modelos canónicos.
- La matriz contiene 17 escenarios ST/MX/EXP y es una hipótesis inicial, no certificación de cobertura.

## Artefactos

- `manifest.json`: identidad, estado, dependencia upstream y contratos.
- `contracts/model-contract.schema.json`: campos mínimos de la sección 6 de SPEC-005.
- `contracts/scenario-matrix.json`: familia, complementos, solver y estado de cada escenario.
- `docs/ADR-OGE-LICENSE.md`: bloqueo de licencia y evidencia requerida.
- `scripts/run_spec005.py`: valida contratos e inventarios y genera reportes de gobierno.

## Ejecución

```bash
python3 -B harness/SPEC-005/scripts/run_spec005.py
```

El comando devuelve error solo si los artefactos de gobierno están mal formados. Un resultado válido no equivale a aprobación de SPEC-005: el reporte debe conservar `implementation_ready=false`, G0 bloqueado y el resto de gates pendientes o parciales.

## Regla de migración

No se copia, vendoriza, enlaza ni distribuye código OGE hasta resolver G0. Después se deberá crear un paquete Haskell ANC separado, fijar el commit upstream y toolchain, migrar primero ST-01 y un caso secuencial con información observada, y comparar sus resultados con soluciones analíticas independientes.
