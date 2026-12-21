# Skills del repositorio

Las skills son acciones repetibles versionadas como archivos. Un agente debe leer `AGENTS.md` y el `SKILL.md` correspondiente cuando la tarea coincida; no debe asumir que las skills se cargan automáticamente.

| Skill | Ruta | Cuándo usarla |
|---|---|---|
| `validate-harness` | `validate-harness/SKILL.md` | Validar estructura, índice, estados y correcciones |
| `execute-case` | `execute-case/SKILL.md` | Preparar o ejecutar un caso y registrar evidencia |
| `add-case` | `add-case/SKILL.md` | Agregar un caso HT, ST o MX |
| `register-correction` | `register-correction/SKILL.md` | Registrar una corrección al SPEC-002 |
| `run-experiment` | `run-experiment/SKILL.md` | Preparar o ejecutar EXP-01 a EXP-05 |
| `run-research-pipeline` | `run-research-pipeline/SKILL.md` | Ejecutar el pipeline integral; separar SYN, EMP y fuentes documentales; generar informes con limitaciones |

## Reglas

- Leer `AGENTS.md` y `docs/architecture.md` antes de seguir una skill.
- No inventar datos, ejecución o evidencia.
- Al agregar una skill, agregarla a este catálogo con propósito, entradas y salidas.
- Después de cada skill, ejecutar las validaciones aplicables.
