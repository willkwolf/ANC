# Arquitectura del repositorio

## Propósito

La estructura separa la especificación normativa, los requisitos, la implementación del harness y las skills. Esto permite que un agente nuevo continúe sin reconstruir contexto desde cero.

## Árbol de referencia

```text
.
├── .github/
│   └── workflows/
│       ├── ci.yml
│       ├── publish-report.yml
│       └── publish-main.yml
├── AGENTS.md
├── README.md
├── specs/
│   ├── SPEC-002/
│   │   └── specification.md
│   ├── SPEC-003/
│   │   └── specification.md
│   ├── SPEC-004/
│   │   └── specification.md
│   └── SPEC-005/
│       └── specification.md
├── requirements/
│   ├── README.md
│   └── SPEC-002/
│       └── corrections.json
├── anc/
│   ├── README.md
│   └── inputs/
│       └── propuesta-anc.md
├── harness/
│   ├── SPEC-003/
│   │   ├── README.md
│   │   ├── manifest.json
│   │   ├── cases/
│   │   │   ├── historical/
│   │   │   ├── adversarial/
│   │   │   └── composite/
│   │   ├── data/
│   │   │   ├── inputs/
│   │   │   │   └── synthetic/
│   │   │   └── evidence/
│   │   ├── game/
│   │   │   ├── registry.json
│   │   │   └── models/
│   │   ├── scripts/
│   │   │   ├── validate_harness.py
│   │   │   ├── run_case.py
│   │   │   ├── run_all.py
│   │   │   ├── build_report.py
│   │   │   ├── generate_synthetic.py
│   │   │   ├── run_historical.py
│   │   │   ├── run_games.py
│   │   │   ├── run_experiments.py
│   │   │   ├── run_anc.py
│   │   │   ├── fiscal_engine.py
│   │   │   ├── run_synthetic.py
│   │   │   ├── run_research.py
│   │   │   └── build_synthetic_report.py
│   │   └── reports/
│   │       └── anc/
│   ├── SPEC-004/
│       ├── manifest.json
│       ├── data/inputs/
│       ├── scripts/
│       │   ├── fetch_datasets.py
│       │   ├── spec004_engine.py
│       │   └── run_spec004.py
│       └── reports/
│   └── SPEC-005/
│       ├── manifest.json
│       ├── contracts/
│       ├── docs/
│       ├── scripts/
│       └── reports/
├── skills/
│   ├── README.md
│   └── <skill-id>/
│       └── SKILL.md
├── tests/
└── docs/
    └── architecture.md
```

## Responsabilidades

- `specs/`: describe qué debe cumplir la arquitectura y qué está pendiente.
- `requirements/`: registra requisitos y correcciones versionadas.
- `anc/`: documenta el macro proceso Input → Process → Outcome y contiene la propuesta de arquitectura que se evalúa.
- `harness/`: indexa y contiene los casos, datos, scripts y reportes de SPEC-003, SPEC-004 y el gobierno SPEC-005.
- `.github/workflows/`: ejecuta el pipeline en CI, publica reportes desde Actions en ramas `vibe/**` y en `main` mediante `publish-main.yml`, registrando `publish-info.json`.
- Los runners integrales detienen la secuencia en el primer fallo, registran la etapa fallida y no generan reportes posteriores a partir de artefactos potencialmente obsoletos.
- `skills/`: describe acciones repetibles que un agente puede seguir como tarea.
- `tests/`: protege la estructura y las reglas críticas.

## Flujo de datos

1. La especificación define objetivo, amenazas, casos y criterios de aprobación.
2. El manifiesto indexa cada caso con id, ruta, categoría y estado.
3. Cada caso contiene entrada, supuestos, eventos, resultados esperados, evidencia y criterios.
4. Los scripts validan estructura y preparan casos.
5. La evidencia real se guarda en `data/evidence/` y se refleja en `observed_evidence`.
6. Los datasets y modelos sintéticos se ejecutan por separado y sus resultados, limitaciones y errores se consolidan en `reports/synthetic-report.md`; SPEC-004 añade snapshots EMP descriptivos y escenarios SYN/FIS/REC sin afirmaciones causales.
7. `run_anc.py` lee el único input `anc/inputs/propuesta-anc.md`, extrae el modelo JSON embebido y aplica modificaciones y genera fallas, cadenas causales, recomendaciones con texto exacto y una secuencia de estrés. `fiscal_engine.py` evalúa los cinco criterios y ocho escenarios FIS como capa sintética en `reports/anc/fiscal-report.*`; `run_spec004.py` genera el certificado, la matriz C1–C5 y los bloqueos G6/G7 sin marcar validación formal.
8. Las correcciones de requisitos se registran en `requirements/` y se vinculan a casos o experimentos.
9. `run_spec005.py` valida el contrato mínimo, la matriz de 17 escenarios y los 12 fixtures legados; genera un reporte `proposed` con G0 bloqueado y no declara implementación OGE/Haskell.

## Contrato de un caso

Campos obligatorios:

- `id`, `title`, `category`, `objective`.
- `input.context` e `input.initial_conditions`.
- `assumptions`, `events`, `expected_results`.
- `observed_evidence` con `status` y `records`.
- `approval_criteria` y `requirements`.

Estados de evidencia:

- `not_executed`: no hay ejecución; `records` debe estar vacío.
- `partial`: hay registros parciales.
- `complete`: hay registros completos.

## Invariantes del manifiesto

- Cada caso tiene id único y ruta única.
- Todo JSON en `cases/` está indexado en el manifiesto.
- El id, categoría y estado del archivo coinciden con el índice.
- Los directorios `historical`, `adversarial` y `composite` corresponden a HT, ST y MX.

## Skills

Cada skill tiene un `SKILL.md` con nombre, descripción, cuándo usarla, pasos, entradas, salidas y validaciones. `skills/README.md` es el catálogo canónico. Las skills son archivos del repositorio; un agente debe leerlas cuando la tarea coincida, no asumir que se cargan automáticamente.

## Continuidad para un agente nuevo

1. Leer `AGENTS.md` y este documento.
2. Si la tarea pasa por una propuesta ANC, leer `anc/README.md` y el informe de `reports/anc/`; luego leer el manifiesto y el registro de correcciones.
3. Revisar el estado de Git y la rama.
4. Identificar la fuente canónica de la tarea.
5. Ejecutar el validador antes de cambiar.
6. Hacer el cambio mínimo y actualizar índice, documentación o evidencia cuando corresponda.
7. Ejecutar el pipeline integral (`run_research.py`) y los tests.
8. Revisar diff y entregar según la sesión.

## Brechas conocidas

- SPEC-002 sin línea base versionada.
- Sin motor empírico de simulación constitucional; el motor sintético está disponible.
- EXP-01 a EXP-05 como experimentos empíricos pendientes; sus versiones sintéticas están ejecutadas.
- Sin evidencia empírica de ejecución de casos HT, ST o MX.
- La propuesta canónica está en v0.4 e integra ANC-ARQ-004 0.4 y el bloque de pluralismo territorial y comunes hidrográficos. SPEC-004 está ejecutado como capa sintética `PARTIAL`, con recuperación real, validación formal y revisión jurídica de concordancias pendientes.
- La evaluación ANC es un modelo secuencial sintético; no modela operaciones de Estados reales ni demuestra captura real.
- Limitaciones y errores sintéticos documentados en `reports/synthetic-report.md`.
- SPEC-005 está `proposed`: G0 requiere resolución MIT/AGPL y no hay integración Haskell/OGE; los 12 JSON actuales son fixtures legados sintéticos.


## Invariante del input ANC

`anc/inputs/` debe contener exactamente un archivo fuente: `propuesta-anc.md`. El articulado y el modelo JSON se versionan juntos dentro del mismo Markdown; las versiones anteriores se recuperan desde el historial Git. Los scripts deben rechazar dependencias a modelos laterales.
