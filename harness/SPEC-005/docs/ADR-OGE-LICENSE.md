# ADR: dependencia y licencia de Open Game Engine

- Estado: `BLOCKED`.
- Decisión requerida antes de copiar, vendorizar, enlazar o distribuir OGE.
- Revisión upstream inspeccionada por SPEC-005: `d3e933e0f1a39432e78f1eaea89799741268e85d`.

## Hecho documentado

SPEC-005 registra una discrepancia: `open-games-hs.cabal` declara AGPL, mientras `LICENSE` contiene texto MIT. Este ADR no elige una licencia ni infiere el resultado de esa discrepancia.

## Evidencia requerida

1. Aclaración escrita del titular o mantenedor de OGE.
2. Decisión legal documentada para el uso previsto por ANC.
3. Commit upstream inmutable, lockfile y dependencias transitivas.
4. Toolchain GHC/Stack/Cabal fijada y build reproducible en CI.
5. Política de seguridad de cadena de suministro y actualización.

## Consecuencia

G0 permanece `BLOCKED`. G1 y G2 no se ejecutan como evidencia de aceptación; G3 queda `PARTIAL` por la matriz inicial; G4–G6 y G8 permanecen `PENDING`; G7 queda `PARTIAL` porque solo los fixtures legados están etiquetados como sintéticos. No se crea un paquete Haskell que dependa de OGE ni se vendoriza su código mientras esta decisión esté pendiente.

## Responsables

- Aclaración upstream: titular o mantenedor de OGE.
- Decisión jurídica: revisor legal designado por ANC.
- Implementación técnica: mantenedor del framework de juegos, después de G0.
