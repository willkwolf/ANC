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
| `harness/SPEC-003/data/inputs/catalog.json` | Catálogo canónico de evidencia, hashes y consumidores |
| `.github/workflows/` | CI y publicación de reportes mediante GitHub Actions |
| `skills/` | Acciones repetibles catalogadas para agentes |
| `tests/` | Pruebas automatizadas del harness |
| `docs/` | Arquitectura y reglas de continuidad |

## Fuentes de verdad

- SPEC-003 normativo: `specs/SPEC-003/specification.md`.
- Propuesta ANC de entrada: `anc/inputs/propuesta-anc.md` y modelo sintético `anc/inputs/propuesta-anc.model.json`; formato y macro proceso en `anc/README.md`.
- Índice de casos: `harness/SPEC-003/manifest.json`.
- Corrección SPEC-002: `requirements/SPEC-002/corrections.json`.
- Evidencia de ejecución: `harness/SPEC-003/data/evidence/` y `observed_evidence` de cada caso.
- Evaluación ANC sintética: `harness/SPEC-003/reports/anc/security-report.md` y `security-report.json`.
- Catálogo de datasets: `harness/SPEC-003/data/inputs/catalog.json` y `reports/datasets/catalog.json`.
- Snapshots empíricos descriptivos: `data/inputs/empirical/manifest.json` y `reports/empirical/`; no calibran juegos ni demuestran causalidad.
- Registro documental: `data/inputs/historical/source-register.json` y `reports/historical/documentary-report.md`; replays en cero.
- Orquestador integral: `harness/SPEC-003/scripts/run_research.py`; resultado agregado en `reports/research-results.json`.
- Catálogo de skills: `skills/README.md`.

## Estado conocido

- SPEC-003 está en diseño, harness `0.7.0`.
- Hay 18 casos indexados y ninguno tiene evidencia empírica de ejecución completa.
- El pipeline sintético incluye la evaluación ANC secuencial de `anc/inputs/propuesta-anc.md`; sus resultados están en `reports/anc/` y se consolidan en `reports/synthetic-report.md`.
- `EXP-01` a `EXP-05` están pendientes como experimentos formales con microdatos; sus versiones sintéticas están ejecutadas.
- La línea base del SPEC-002 no está disponible; solo existe la corrección `SPEC-002-CORR-001` / `PAR-PARTY-001`.
- El motor sintético incluye modelos normales y extensivos; no hay calibración empírica de payoffs ni motor empírico de simulación constitucional.
- Tres snapshots EMP están versionados y ejecutados como descriptivos; los experimentos formales con microdatos siguen en cero.
- El registro documental tiene cinco eventos y cero replays ejecutados.
- `run_research.py` genera `reports/research-report.md` y `reports/research-results.json`; `run_synthetic.py` genera la capa sintética con limitaciones y errores.

## Comandos

Desde la raíz del repositorio:

```bash
python3 -B harness/SPEC-003/scripts/run_research.py
python3 -B -m unittest discover -s tests -v

# Capas individuales, si se necesita diagnóstico
python3 -B harness/SPEC-003/scripts/run_synthetic.py
python3 -B harness/SPEC-003/scripts/build_dataset_catalog.py
python3 -B harness/SPEC-003/scripts/run_empirical.py
python3 -B harness/SPEC-003/scripts/run_historical_documents.py
```

La publicación automática se ejecuta en ramas `vibe/**` cuando cambian scripts, casos, manifiesto, datasets, modelos, documentación, requisitos o tests. El workflow commitea los reportes en `harness/SPEC-003/reports/` y deja `publish-info.json` con el ID del run y el SHA de origen para trazabilidad; los cambios que solo tocan reportes no lo disparan de nuevo. CI ignora cambios que solo modifican `harness/SPEC-003/reports/` para evitar runs recursivos. Si existe un PR abierto para la rama, el workflow de publicación no commitea y utiliza los artefactos de CI. En `main`, `publish-main.yml` ejecuta el pipeline en push o `workflow_dispatch`, sube artefactos y commitea solo los reportes modificados, incluido `publish-info.json`; los commits que solo tocan reportes no disparan otro pipeline y no se usa force-push.

## Reglas de continuidad

- No inventar contenido de la línea base del SPEC-002.
- No presentar resultados sintéticos como empíricos; documentar limitaciones y errores en `reports/synthetic-report.md`.
- Mantener separadas las capas SYN, EMP y DOC/HIS/LEG en `research-results.json`; los snapshots EMP son descriptivos y no calibran payoffs.
- No refrescar snapshots en CI: `fetch_empirical.py` es opcional, requiere red y puede cambiar hashes.
- No versionar datos personales de proveedores, documentos, cuentas o identificadores de contratos de SECOP.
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
