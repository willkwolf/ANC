# ANC

Arquitectura constitucional para Colombia: diseño y evaluación mediante Asamblea Constituyente.

## Para agentes

Lee primero `AGENTS.md` y `docs/architecture.md`. La estructura está pensada para continuidad entre agentes y para desplegar skills como acciones o tareas.

## Contenido

- [SPEC-003](specs/SPEC-003/specification.md): especificación normativa.
- [ANC — Input, Process y Outcome](anc/README.md): propuesta canónica v0.2, integración ANC-ARQ-004 y evaluación de seguridad soberana y fiscal sintética.
- [Harness SPEC-003](harness/SPEC-003/README.md): manifiesto, casos, scripts y reportes.
- [Requisitos](requirements/README.md): correcciones versionadas del SPEC-002.
- [Skills](skills/README.md): catálogo de acciones para agentes.

## Verificación

```bash
python3 -B harness/SPEC-003/scripts/run_all.py
python3 -B harness/SPEC-003/scripts/build_report.py
python3 -B harness/SPEC-003/scripts/run_synthetic.py
python3 -B -m unittest discover -s tests -v
```
