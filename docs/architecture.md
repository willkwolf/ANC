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
│   └── SPEC-004/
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
│   ├── SPEC-003/
│       ├── README.md
│       ├── manifest.json
│       ├── cases/
│       │   ├── historical/
│       │   ├── adversarial/
│       │   └── composite/
│       ├── data/
│       │   ├── inputs/
│       │   │   └── synthetic/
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
│       │   └── build_synthetic_report.py
│       └── reports/
│           └── anc/
│   └── SPEC-004/
│       ├── README.md
│       ├── manifest.json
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
- `harness/`: indexa y contiene los casos, datos, scripts y reportes.
- `.github/workflows/`: ejecuta el pipeline en CI, publica reportes desde Actions en ramas `vibe/**` y en `main` mediante `publish-main.yml`, registrando `publish-info.json`.
- `skills/`: describe acciones repetibles que un agente puede seguir como tarea.
- `tests/`: protege la estructura y las reglas críticas.

## Flujo de datos

1. La especificación define objetivo, amenazas, casos y criterios de aprobación.
2. El manifiesto indexa cada caso con id, ruta, categoría y estado.
3. Cada caso contiene entrada, supuestos, eventos, resultados esperados, evidencia y criterios.
4. Los scripts validan estructura y preparan casos.
5. La evidencia real se guarda en `data/evidence/` y se refleja en `observed_evidence`.
6. Los datasets y modelos sintéticos se ejecutan por separado y sus resultados, limitaciones y errores se consolidan en `reports/synthetic-report.md`.
7. `run_anc.py` lee la propuesta y su modelo lateral de `anc/inputs/`, aplica modificaciones y genera fallas, cadenas causales, vectores de mejora, recomendaciones por artículo, texto exacto de la fuente y una secuencia de estrés en `reports/anc/`.
8. Las correcciones de requisitos se registran en `requirements/` y se vinculan a casos o experimentos.
9. SPEC-004 ejecuta sus gates G0–G8, meta-pruebas META-01–META-17 y genera certificado, hallazgos, trazabilidad y reportes humano/máquina en `harness/SPEC-004/reports/`; la evaluación del proyecto queda `PARTIAL` mientras falten evidencia empírica, escenarios compostos y recuperación independiente.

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
7. Ejecutar el pipeline (`run_all.py` y `build_report.py`) y los tests.
8. Revisar diff y entregar según la sesión.

## Brechas conocidas

- SPEC-002 sin línea base versionada.
- Sin motor empírico de simulación constitucional; el motor sintético está disponible.
- EXP-01 a EXP-05 como experimentos empíricos pendientes; sus versiones sintéticas están ejecutadas.
- Sin evidencia empírica de ejecución de casos HT, ST o MX.
- La evaluación ANC es un modelo secuencial sintético; no modela operaciones de Estados reales ni demuestra captura real.
- Limitaciones y errores sintéticos documentados en `reports/synthetic-report.md`.
- SPEC-004 tiene meta-pruebas operativas, pero la validación del proyecto es `PARTIAL` porque las compuertas G4, G5 y G6 están en estado `BLOCKED`.
