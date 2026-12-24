# ANC

Arquitectura constitucional para Colombia: diseño y evaluación mediante Asamblea Constituyente.

## Para agentes

Lee primero `AGENTS.md` y `docs/architecture.md`. La estructura está pensada para continuidad entre agentes y para desplegar skills como acciones o tareas.

## Contenido

- [SPEC-003](specs/SPEC-003/specification.md): especificación normativa y harness de casos.
- [SPEC-004](specs/SPEC-004/specification.md): validación fiscal, escenarios FIS/REC, snapshots EMP y matriz C1–C5.
- [SPEC-005](specs/SPEC-005/specification.md): gobierno del modelado de juegos, contratos Haskell/OGE y matriz de escenarios; estado `proposed`, G0 bloqueado.
- [ANC — Input, Process y Outcome](anc/README.md): input único v0.4 con articulado y modelo JSON embebido; integración ANC-ARQ-004 y evaluación de seguridad soberana y fiscal sintética.
- [Harness SPEC-003](harness/SPEC-003/README.md): manifiesto, casos, scripts y reportes.
- [Harness SPEC-004](harness/SPEC-004/README.md): datasets EMP, fuentes DOC/LEG, motor FIS/REC y certificado.
- [Harness SPEC-005](harness/SPEC-005/README.md): contratos, matriz de escenarios, inventario de fixtures y reporte de gobierno.
- [Requisitos](requirements/README.md): correcciones versionadas del SPEC-002.
- [Skills](skills/README.md): catálogo de acciones para agentes.

## Verificación integrada

Desde la raíz del repositorio:

```bash
python3 -B harness/SPEC-003/scripts/validate_harness.py --report harness/SPEC-003/reports/validation-latest.json
python3 -B harness/SPEC-003/scripts/run_research.py
python3 -B -m unittest discover -s tests -v
```

`run_research.py` orquesta SPEC-003, SPEC-004, el gobierno SPEC-005 y la regeneración de reportes. Se detiene cuando una etapa falla para evitar que etapas posteriores publiquen resultados derivados de artefactos incompletos o antiguos.
