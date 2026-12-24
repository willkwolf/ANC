# AGENTS.md

## Propósito
Este repositorio reúne la arquitectura constitucional de Colombia, sus requisitos y los harness de pruebas adversariales SPEC-003 y SPEC-004. Todo agente que trabaje aquí debe leer este archivo y `docs/architecture.md` antes de modificar contenido.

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
| `specs/SPEC-005/` | Gobierno del framework Haskell de juegos institucionales basado en Open Game Engine |
| `requirements/` | Registro versionado de requisitos y correcciones |
| `anc/` | Propuestas de arquitectura ANC, formato Input y guía del macro proceso |
| `harness/SPEC-003/` | Manifiesto, casos, datos, scripts y reportes del harness SPEC-003 |
| `harness/SPEC-004/` | Escenarios FIS/REC, snapshots EMP, fuentes DOC/LEG y certificado SPEC-004 |
| `specs/SPEC-004/` | Especificación normativa y criterios de aceptación de SPEC-004 |
| `.github/workflows/` | CI y publicación de reportes mediante GitHub Actions |
| `skills/` | Acciones repetibles catalogadas para agentes |
| `tests/` | Pruebas automatizadas del harness |
| `docs/` | Arquitectura y reglas de continuidad |

## Fuentes de verdad

- SPEC-003 normativo: `specs/SPEC-003/specification.md`.
- SPEC-004 normativo: `specs/SPEC-004/specification.md`; certificado y matriz C1–C5 en `harness/SPEC-004/reports/`.
- SPEC-005 normativo: `specs/SPEC-005/specification.md`; gobierna la selección de familias de juegos, el uso de Open Game Engine, los adaptadores y los gates de validación. Estado propuesto; no equivale a implementación.
- Snapshots EMP y registro DOC/LEG: `harness/SPEC-004/data/inputs/`.
- Propuesta ANC canónica: único input `anc/inputs/propuesta-anc.md` (versión 0.4, integra ANC-ARQ-004 0.4, correcciones SPEC-004 y revisión de pluralismo territorial y comunes hidrográficos); contiene articulado y modelo JSON embebido. Las versiones anteriores se conservan en el historial Git, no como archivos paralelos. Formato y macro proceso en `anc/README.md`.
- Índice de casos: `harness/SPEC-003/manifest.json`.
- Corrección SPEC-002: `requirements/SPEC-002/corrections.json`.
- Evidencia de ejecución: `harness/SPEC-003/data/evidence/` y `observed_evidence` de cada caso.
- Evaluación ANC sintética: `harness/SPEC-003/reports/anc/security-report.md` y `security-report.json`; evaluación fiscal C1–C5 y FIS-01–FIS-08 en `fiscal-report.md` y `fiscal-report.json`.
- Catálogo de skills: `skills/README.md`.

## Estado conocido

- SPEC-003 está en diseño, harness `0.7.0`.
- Hay 17 casos indexados en SPEC-003 y ninguno tiene evidencia empírica de ejecución.
- SPEC-004 está ejecutado como capa sintética con 18 meta-tests; estado global `PARTIAL` porque G6 (recuperación real) y G7 (revisión jurídica) permanecen bloqueados.
- SPEC-004 versiona dos snapshots EMP descriptivos (Banco Mundial y SECOP agregado), sin calibración causal ni datos personales de proveedores.
- El pipeline sintético incluye la evaluación ANC secuencial de `anc/inputs/propuesta-anc.md`; sus resultados están en `reports/anc/` y se consolidan en `reports/synthetic-report.md`.
- La propuesta canónica es `0.4`; integra ANC-ARQ-004 0.4 y el bloque de pluralismo territorial y comunes hidrográficos. El reporte fiscal sigue siendo sintético `PARTIAL`, con validación formal SPEC-004, recuperación real y revisión jurídica pendientes.
- `EXP-01` a `EXP-05` están pendientes como experimentos empíricos; sus versiones sintéticas están ejecutadas.
- La línea base del SPEC-002 no está disponible; solo existe la corrección `SPEC-002-CORR-001` / `PAR-PARTY-001`.
- No hay motor empírico de simulación constitucional; el motor sintético de juegos y experimentos está disponible.
- El motor actual `harness/SPEC-003/scripts/run_games.py` es un evaluador sintético Python de perfiles en juegos normales de dos jugadores. No es la implementación Haskell requerida por SPEC-005. Open Game Engine es una dependencia de referencia aún no integrada; no afirmar cobertura o validación sin evidencias.
- El orquestador integral `run_research.py` ejecuta SPEC-003, SPEC-004 y regenera los reportes consolidados. Se detiene ante la primera etapa fallida para no continuar con artefactos incompletos o antiguos.

## Comandos

Desde la raíz del repositorio, el flujo de verificación canónico es:

```bash
python3 -B harness/SPEC-003/scripts/validate_harness.py --report harness/SPEC-003/reports/validation-latest.json
python3 -B harness/SPEC-003/scripts/run_research.py
python3 -B -m unittest discover -s tests -v
```

Para diagnóstico aislado pueden ejecutarse `run_all.py`, `run_anc.py`, `run_synthetic.py` o `run_spec004.py` según el componente investigado. No encadenar comandos de diagnóstico después de un fallo esperando que los reportes generados sigan siendo válidos.

La publicación automática se ejecuta en ramas `vibe/**` cuando cambian scripts, casos, manifiesto, requisitos, datasets o tests. El workflow `publish-report.yml` ejecuta `run_research.py`, commitea los reportes de `harness/SPEC-003/reports/` y `harness/SPEC-004/reports/` y deja `publish-info.json` con el ID del run y el SHA de origen para trazabilidad; los cambios que solo tocan reportes no lo disparan de nuevo. CI ignora cambios que solo modifican esos directorios de reportes para evitar runs recursivos. Si existe un PR abierto para la rama, el workflow de publicación no commitea y utiliza los artefactos de CI. En `main`, `publish-main.yml` ejecuta el pipeline integral en push o `workflow_dispatch`, sube artefactos y commitea solo los reportes modificados, incluido `publish-info.json`; los commits que solo tocan reportes no disparan otro pipeline y no se usa force-push.

## Reglas de continuidad

- No inventar contenido de la línea base del SPEC-002.
- No presentar resultados sintéticos como empíricos; documentar limitaciones y errores en `reports/synthetic-report.md`.
- No presentar las cadenas causales ANC como pruebas de captura real; son hipótesis generadas por el modelo sintético.
- No presentar `PASS_SYNTHETIC` o los escenarios FIS como superación formal de SPEC-004; la validación jurídica y empírica sigue pendiente.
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

## Invariante de fuente ANC

- `anc/inputs/` contiene exactamente `propuesta-anc.md`; no crear modelos laterales ni copias versionadas de propuestas dentro de esa carpeta.
- Cambiar articulado y modelo en una misma revisión del input; el historial Git es el mecanismo de versionado.
- No elevar `PASS_SYNTHETIC` a validación jurídica, empírica o formal.
