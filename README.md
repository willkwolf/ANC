# ANC

Arquitectura constitucional para Colombia: diseño y evaluación mediante Asamblea Constituyente.

## Para agentes

Lee primero `AGENTS.md` y `docs/architecture.md`. La estructura está pensada para continuidad entre agentes y para desplegar skills como acciones o tareas.

## Contenido

- [SPEC-003](specs/SPEC-003/specification.md): especificación normativa y harness de casos.
- [SPEC-004](specs/SPEC-004/specification.md): validación fiscal, escenarios FIS/REC, snapshots EMP y matriz C1–C5.
- [ANC — Input, Process y Outcome](anc/README.md): input único v0.3 con articulado y modelo JSON embebido; integración ANC-ARQ-004 y evaluación de seguridad soberana y fiscal sintética.
- [Harness SPEC-003](harness/SPEC-003/README.md): manifiesto, casos, scripts y reportes.
- [Harness SPEC-004](harness/SPEC-004/README.md): datasets EMP, fuentes DOC/LEG, motor FIS/REC y certificado.
- [Documento de debate ANC v0.3](harness/SPEC-003/reports/debate-brief.md): síntesis `PARTIAL` de escenarios, lentes de decisión, valores en juego y preguntas para mesas especializadas.
- [Requisitos](requirements/README.md): correcciones versionadas del SPEC-002.
- [Skills](skills/README.md): catálogo de acciones para agentes.

## Verificación

```bash
python3 -B harness/SPEC-003/scripts/run_all.py
python3 -B harness/SPEC-003/scripts/build_report.py
python3 -B harness/SPEC-003/scripts/run_synthetic.py
python3 -B harness/SPEC-003/scripts/run_research.py
python3 -B harness/SPEC-004/scripts/run_spec004.py
python3 -B -m unittest discover -s tests -v
```
