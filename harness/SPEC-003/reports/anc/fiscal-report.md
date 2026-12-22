# Evaluación fiscal ANC-ARQ-004 — capa sintética

- Adenda: `ANC-ARQ-004` versión `0.4`.
- Estado: `PARTIAL`.
- Validación formal SPEC-004: pendiente.

> PASS_SYNTHETIC indica que el modelo declara los controles requeridos; no demuestra operación jurídica, resistencia real ni superación de SPEC-004.

## Criterios de aceptación

| ID | Criterio | Estado sintético | Controles parciales | Controles faltantes |
|---|---|---|---|---|
| C1 | Consistencia fiscal | PASS_SYNTHETIC | ninguno | ninguno |
| C2 | Consistencia institucional | PASS_SYNTHETIC | ninguno | ninguno |
| C3 | Consistencia social | PASS_SYNTHETIC | ninguno | ninguno |
| C4 | Consistencia territorial | PASS_SYNTHETIC | ninguno | ninguno |
| C5 | Resistencia adversarial | PARTIAL | independent_capture_detection | formal_adversarial_validation |

## Escenarios adversariales FIS

| ID | Estado sintético | Punto de fallo | Salvaguarda requerida |
|---|---|---|---|
| FIS-01 | PASS_SYNTHETIC | Una excepción mal delimitada puede prolongarse o desplazar ajustes a capacidades esenciales. | Excepción temporal, motivada, evaluada y con trayectoria de retorno. |
| FIS-02 | PASS_SYNTHETIC | Una mayoría puede crear obligaciones sin identificar responsabilidad ni financiación. | Evaluación fiscal pública y trazabilidad de la obligación. |
| FIS-03 | PASS_SYNTHETIC | La clasificación puede manipularse si el registro de activos, la depreciación y la auditoría no son independientes o no dejan rastro de corrección. | Catálogo homogéneo, conciliación presupuesto-contabilidad-estadísticas, registro de activos, auditoría independiente, rectificación publicada y determinación de responsabilidades. |
| FIS-04 | PASS_SYNTHETIC | Un choque externo puede combinar depreciación, deuda en moneda extranjera, concentración de importaciones y presión sobre precios e ingresos. | Registro de exposición, pruebas de estrés y plan coordinado de Hacienda y Planeación con responsables, costos, duración e indicadores; respeto a la autonomía del Banco de la República. |
| FIS-05 | PASS_SYNTHETIC | El procedimiento de arbitraje necesita validación operativa. | Arbitraje del Jefe de Gobierno y responsabilidad política explícita. |
| FIS-06 | PASS_SYNTHETIC | Una mayoría puede reducir recursos o sustituir simultáneamente integrantes de la autoridad fiscal y comprometer su independencia. | Selección pública plural, períodos no renovables y escalonados, financiación identificable y protegida contra represalias, incompatibilidades, publicidad y auditoría de recursos. |
| FIS-07 | PASS_SYNTHETIC | Una transferencia nominal puede no corresponder al costo del servicio ni a la capacidad administrativa, técnica y operativa de la entidad receptora. | Matriz previa de competencias, costo, fuente, capacidad, cronograma, fortalecimiento, gradualidad diferenciada y evaluación; transferencia gradual, simultánea y equivalente conforme a los artículos 356 y 357. |
| FIS-08 | PASS_SYNTHETIC | Los proyectos nuevos pueden desplazar mantenimiento y generar deterioro, costos futuros o interrupción de servicios. | Costo de ciclo de vida, registro del estado de activos, mantenimiento preventivo programado, evaluación del mantenimiento diferido y justificación pública de cualquier postergación. |

## Limitaciones

- La evaluación deriva de controles declarados en el modelo; no verifica su operación jurídica ni institucional.
- PASS_SYNTHETIC no significa superación de SPEC-004 ni evidencia empírica de resistencia.
- La revisión de concordancias, del Acto Legislativo 03 de 2024 y de leyes orgánicas queda pendiente.
- No se ejecutaron microdatos, backtesting fiscal ni validación adversarial formal.
