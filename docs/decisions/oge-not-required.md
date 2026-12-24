# Decisión de alcance: OGE no requerido

- Estado: decidido.
- Alcance: repositorio ANC.
- Decisión: OGE no se necesita ahora, ni como requisito futuro o contingente.
- Propósito del repositorio: presentar el informe de gaps y mejorar las recomendaciones del input ANC.
- Implementación actual: motor Python y input canónico `anc/inputs/propuesta-anc.md`.
- SPEC-005: no adoptado; no se integra ni se ejecutan gates OGE/Haskell.
- Dependencias: no se copia, vendoriza, enlaza ni distribuye código OGE.

## Justificación

`anc/README.md` define el flujo Input → Process → Outcome. `harness/SPEC-003/scripts/run_anc.py` genera fallas, vectores de mejora y recomendaciones a partir del input canónico y de sus reglas. No existe una dependencia ejecutable de OGE para producir ese informe.

La decisión no exige resolver la licencia de OGE porque su código no formará parte del repositorio ni del pipeline.
