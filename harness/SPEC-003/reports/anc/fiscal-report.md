# Evaluación fiscal ANC-ARQ-004 — capa sintética

- Adenda: `ANC-ARQ-004` versión `0.4`.
- Estado: `PARTIAL`.
- Validación formal SPEC-004: pendiente.

> PASS_SYNTHETIC indica que el modelo declara los controles requeridos; no demuestra operación jurídica, resistencia real ni superación de SPEC-004.

## Criterios de aceptación

| ID | Criterio | Estado sintético | Controles parciales | Controles faltantes |
|---|---|---|---|---|
| C1 | Consistencia fiscal | PARTIAL | classification_audit | ninguno |
| C2 | Consistencia institucional | PASS_SYNTHETIC | ninguno | ninguno |
| C3 | Consistencia social | PARTIAL | distributive_impact | ninguno |
| C4 | Consistencia territorial | PARTIAL | territorial_correspondence, territorial_transition | ninguno |
| C5 | Resistencia adversarial | PARTIAL | classification_audit, protected_funding, territorial_transition, maintenance_protection | formal_adversarial_validation |

## Escenarios adversariales FIS

| ID | Estado sintético | Punto de fallo | Salvaguarda requerida |
|---|---|---|---|
| FIS-01 | PASS_SYNTHETIC | Una excepción mal delimitada puede prolongarse o desplazar ajustes a capacidades esenciales. | Excepción temporal, motivada, evaluada y con trayectoria de retorno. |
| FIS-02 | PASS_SYNTHETIC | Una mayoría puede crear obligaciones sin identificar responsabilidad ni financiación. | Evaluación fiscal pública y trazabilidad de la obligación. |
| FIS-03 | PARTIAL | La auditoría de reclasificación está parcial en el modelo. | Definiciones verificables, auditoría y corrección de clasificación. |
| FIS-04 | PARTIAL | El diagnóstico externo y la coordinación de respuesta están parciales. | Diagnóstico de exposición y mecanismos de respuesta. |
| FIS-05 | PASS_SYNTHETIC | El procedimiento de arbitraje necesita validación operativa. | Arbitraje del Jefe de Gobierno y responsabilidad política explícita. |
| FIS-06 | PARTIAL | Financiación y períodos escalonados están parciales. | Selección plural, financiación protegida, incompatibilidades y publicidad. |
| FIS-07 | PARTIAL | La correspondencia y la transición jurídica están parciales. | Correspondencia verificable entre competencias, recursos y capacidades. |
| FIS-08 | PARTIAL | La protección del mantenimiento está parcial. | Costo de ciclo de vida y protección presupuestaria del mantenimiento. |

## Limitaciones

- La evaluación deriva de controles declarados en el modelo; no verifica su operación jurídica ni institucional.
- PASS_SYNTHETIC no significa superación de SPEC-004 ni evidencia empírica de resistencia.
- La revisión de concordancias, del Acto Legislativo 03 de 2024 y de leyes orgánicas queda pendiente.
- No se ejecutaron microdatos, backtesting fiscal ni validación adversarial formal.
