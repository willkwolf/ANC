# AGENTS.md

## Propósito

Este repositorio reúne la arquitectura constitucional de Colombia, sus requisitos y el harness de pruebas adversariales del SPEC-003. Todo agente que trabaje aquí debe leer este archivo y `docs/architecture.md` antes de modificar contenido.

## Inicio rápido

1. Identifica si la tarea toca especificación, requisito, caso, evidencia o skill.
2. Revisa `git status` y la rama actual.
3. Lee la fuente canónica indicada en `docs/architecture.md`.
4. Si la tarea coincide con una skill, lee su `SKILL.md` desde `skills/`.
5. Ejecuta las validaciones antes de entregar.

## Estructura canónica

| Ruta | Responsable |
|---|---|
| `specs/` | Especificaciones normativas y estado de líneas base |
| `requirements/` | Registro versionado de requisitos y correcciones |
| `anc/` | Propuestas de arquitectura ANC, formato Input y guía del macro proceso |
| `harness/SPEC-003/` | Manifiesto, casos, datos, scripts y reportes del harness |
| `harness/SPEC-004/` | Motor de seguridad constitucional, meta-pruebas, trazabilidad y reportes SPEC-004 |
| `.github/workflows/` | CI y publicación de reportes mediante GitHub Actions |
| `skills/` | Acciones repetibles catalogadas para agentes |
| `tests/` | Pruebas automatizadas del harness |
| `docs/` | Arquitectura y reglas de continuidad |

## Fuentes de verdad

- SPEC-003 normativo: `specs/SPEC-003/specification.md`.
- SPEC-004 normativo: `specs/SPEC-004/specification.md`; ejecución y reportes en `harness/SPEC-004/reports/`.
- Propuesta ANC de entrada: `anc/inputs/propuesta-anc.md` y modelo sintético `anc/inputs/propuesta-anc.model.json`; formato y macro proceso en `anc/README.md`.
- Índice de casos: `harness/SPEC-003/manifest.json`.
- Corrección SPEC-002: `requirements/SPEC-002/corrections.json`.
- Evidencia de ejecución: `harness/SPEC-003/data/evidence/` y `observed_evidence` de cada caso.
- Evaluación ANC sintética: `harness/SPEC-003/reports/anc/security-report.md` y `security-report.json`.
- Catálogo de skills: `skills/README.md`.

## Estado conocido

- SPEC-003 está en diseño, harness `0.6.0`.
- SPEC-004 está implementado como harness `0.1.0`; las 17 meta-pruebas pasan, pero la evaluación del proyecto es `PARTIAL` porque G4, G5 y G6 están bloqueados por evidencia empírica, escenarios compostos y recuperación independiente.
- Hay 17 casos indexados y ninguno tiene evidencia empírica de ejecución.
- El pipeline sintético incluye la evaluación ANC secuencial de `anc/inputs/propuesta-anc.md`; sus resultados están en `reports/anc/` y se consolidan en `reports/synthetic-report.md`.
- `EXP-01` a `EXP-05` están pendientes como experimentos empíricos; sus versiones sintéticas están ejecutadas.
- La línea base del SPEC-002 no está disponible; solo existe la corrección `SPEC-002-CORR-001` / `PAR-PARTY-001`.
- No hay motor empírico de simulación constitucional; el motor sintético de juegos y experimentos está disponible.
- El pipeline estructural genera `harness/SPEC-003/reports/research-report.md`; el pipeline sintético genera `reports/synthetic-report.md` con limitaciones y errores.

## Comandos

Desde la raíz del repositorio:

```bash
python3 -B harness/SPEC-003/scripts/validate_harness.py --report harness/SPEC-003/reports/validation-latest.json
python3 -B harness/SPEC-003/scripts/run_all.py
python3 -B harness/SPEC-003/scripts/build_report.py
python3 -B harness/SPEC-003/scripts/run_anc.py
python3 -B harness/SPEC-003/scripts/run_synthetic.py
python3 -B harness/SPEC-004/scripts/run_spec004.py
python3 -B -m unittest discover -s tests -v
```

La publicación automática se ejecuta en ramas `vibe/**` cuando cambian scripts, casos, manifiesto, requisitos, `specs/SPEC-004/` o tests. Los workflows ejecutan SPEC-003 y SPEC-004, publican los reportes de `harness/SPEC-003/reports/` y `harness/SPEC-004/reports/`, y dejan `publish-info.json` en SPEC-003 con el ID del run y el SHA de origen para trazabilidad; los cambios que solo tocan reportes no disparan de nuevo. CI ignora cambios que solo modifican esos directorios de reportes para evitar runs recursivos. Si existe un PR abierto para la rama, el workflow de publicación no commitea y utiliza los artefactos de CI. En `main`, `publish-main.yml` ejecuta el pipeline en push o `workflow_dispatch`, sube artefactos y commitea solo los reportes modificados, incluido `publish-info.json`; los commits que solo tocan reportes no disparan otro pipeline y no se usa force-push.

## Reglas de continuidad

- No inventar contenido de la línea base del SPEC-002.
- No presentar resultados sintéticos como empíricos; documentar limitaciones y errores en `reports/synthetic-report.md`.
- No presentar las cadenas causales ANC como pruebas de captura real; son hipótesis generadas por el modelo sintético.
- No marcar un caso como ejecutado sin registros en `observed_evidence` y, cuando corresponda, en `data/evidence/`.
- Mantener sincronizados el id, categoría, ruta y estado entre `manifest.json` y cada caso.
- Al agregar un caso, indexarlo en el manifiesto y actualizar la especificación si cambia el catálogo.
- Al agregar una skill, catalogarla en `skills/README.md` con propósito, entradas y salidas.
- No editar manualmente reportes generados; regenerarlos con los scripts.
- Mantener JSON válido y las pruebas en verde.

## Flujo de cambio

1. Leer la documentación relacionada.
2. Hacer el cambio mínimo y coherente con la estructura.
3. Ejecutar validador, runner cuando corresponda y tests.
4. Revisar `git diff` y `git status`.
5. Commit y entrega según las autorizaciones de la sesión.
