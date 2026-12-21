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
│   └── SPEC-003/
│       └── specification.md
├── requirements/
│   ├── README.md
│   └── SPEC-002/
│       └── corrections.json
├── anc/
│   ├── README.md
│   └── inputs/
│       ├── propuesta-anc.md
│       └── propuesta-anc.model.json
├── harness/
│   └── SPEC-003/
│       ├── README.md
│       ├── manifest.json
│       ├── cases/
│       │   ├── historical/
│       │   ├── adversarial/
│       │   └── composite/
│       ├── data/
│       │   ├── inputs/
│       │   │   ├── catalog.json
│       │   │   ├── synthetic/
│       │   │   ├── empirical/
│       │   │   └── historical/
│       │   └── evidence/
│       ├── game/
│       │   ├── registry.json
│       │   └── models/
│       ├── scripts/
│       │   ├── validate_harness.py
│       │   ├── run_case.py
│       │   ├── run_all.py
│       │   ├── build_report.py
│       │   ├── generate_synthetic.py
│       │   ├── run_historical.py
│       │   ├── run_games.py
│       │   ├── run_experiments.py
│       │   ├── run_anc.py
│       │   ├── run_synthetic.py
│       │   ├── run_research.py
│       │   ├── fetch_empirical.py
│       │   ├── build_dataset_catalog.py
│       │   ├── run_empirical.py
│       │   ├── run_historical_documents.py
│       │   ├── extensive_engine.py
│       │   └── build_synthetic_report.py
│       └── reports/
│           └── anc/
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
- `harness/`: indexa y contiene los casos, datos, scripts, modelos y reportes; `data/inputs/catalog.json` es el catálogo canónico de evidencia.
- `.github/workflows/`: ejecuta el pipeline en CI, publica reportes desde Actions en ramas `vibe/**` y en `main` mediante `publish-main.yml`, registrando `publish-info.json`.
- `skills/`: describe acciones repetibles que un agente puede seguir como tarea.
- `tests/`: protege la estructura y las reglas críticas.

## Flujo de datos

1. La especificación define objetivo, amenazas, casos y criterios de aprobación.
2. El manifiesto indexa cada caso con id, ruta, categoría y estado.
3. Cada caso contiene entrada, supuestos, eventos, resultados esperados, evidencia y criterios.
4. Los scripts validan estructura y preparan casos.
5. La evidencia real se guarda en `data/evidence/` y se refleja en `observed_evidence`.
6. `run_synthetic.py` ejecuta fixtures, replays sintéticos, modelos normales/extensivos y experimentos sintéticos; sus resultados se consolidan en `reports/synthetic-report.md`.
7. `build_dataset_catalog.py` valida el catálogo, hashes, filas, variables y campos sensibles; `run_empirical.py` calcula solo métricas descriptivas EMP con denominadores explícitos.
8. `run_historical_documents.py` indexa fuentes DOC/HIS/LEG y mantiene los replays HT en cero.
9. `run_anc.py` lee la propuesta y su modelo lateral de `anc/inputs/`, aplica modificaciones y genera fallas, cadenas causales, vectores de mejora, recomendaciones por artículo, texto exacto de la fuente y una secuencia de estrés en `reports/anc/`.
10. `run_research.py` orquesta todas las capas y genera `research-report.md` y `research-results.json` sin mezclar evidencia EMP con SYN.
11. Las correcciones de requisitos se registran en `requirements/` y se vinculan a casos o experimentos.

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
7. Ejecutar `run_research.py` y los tests; si se necesita diagnosticar una capa, usar sus runners individuales.
8. Revisar diff y entregar según la sesión.

## Brechas conocidas

- SPEC-002 sin línea base versionada.
- Sin calibración empírica de payoffs ni motor empírico de simulación constitucional; los modelos sintéticos normales y extensivos están disponibles.
- EXP-01 a EXP-05 como experimentos formales con microdatos pendientes; sus versiones sintéticas están ejecutadas.
- Tres snapshots EMP descriptivos están versionados; no constituyen experimentos causales ni estimaciones nacionales.
- Cinco fuentes documentales indexadas; los replays HT permanecen sin ejecutar.
- MX-05 es abstracto y no atribuye interferencia a Estados ni sustituye un dataset de narrative flooding.
- La evaluación ANC es un modelo secuencial sintético; no modela operaciones de Estados reales ni demuestra captura real.
- Limitaciones y errores sintéticos documentados en `reports/synthetic-report.md`.
