# SPEC-003 — Programa de pruebas adversariales de la arquitectura constitucional

## Metadatos

- Ámbito: Colombia, arquitectura constitucional y Asamblea Constituyente.
- Estado: diseño.
- Harness: `harness/SPEC-003/manifest.json`, versión `0.4.0`.
- Naturaleza de las pruebas históricas: reproducción cualitativa, no inferencia causal.

## Objetivo y hipótesis

Comprobar si el Estado puede detectar, contener y recuperarse de intentos de captura institucional, incluso cuando sus autores actúan legalmente, disponen de mayorías electorales y utilizan instituciones para debilitar las propias instituciones.

Hipótesis: ninguna arquitectura puede eliminar el conflicto político, impedir todas las coaliciones de intereses o garantizar buena fe permanente. Sí puede reducir puntos únicos de captura, aumentar la observabilidad de las relaciones de poder y preservar la recuperación institucional.

## Dimensiones de resiliencia

1. Resistencia: cuántas competencias pueden concentrarse antes de perder contrapesos.
2. Observabilidad: capacidad de reconstruir alianzas, conflictos de interés, decisiones anómalas y dependencias.
3. Contención: capacidad de evitar que una captura se extienda entre instituciones.
4. Recuperación: capacidad de restaurar competencias, independencia y continuidad.

## Modelo de amenazas

Se simulan mayorías autoconcentradoras, coaliciones de captura, partidos colonizados, captura gradual, troyanos institucionales, captura administrativa, judicial, fiscal e informativa, e interferencia externa.

Regla de diseño: toda dependencia compartida requiere alternativas operativas, separación de administración y evidencia independiente.

## Método

Cada ejercicio distingue:

- Red Team: explota discrecionalidades, dependencias y conflictos de competencia.
- Blue Team: detecta, contiene y recupera usando competencias constitucionales y legales.
- Equipo de observación: registra eventos y verifica defensas; no es el organismo que ejecuta la defensa.

Protocolo: preparación, inyección, observación, contención, recuperación y regresión.

## Backtesting histórico

| Caso | Vulnerabilidad | Requisito de referencia |
|---|---|---|
| HT-01 | Normalización de estados de excepción en Colombia | `EXC-RESILIENCE` |
| HT-02 | Captura conjunta del aparato estatal en Perú | `SEC-ANTI-CAPTURE` |
| HT-03 | Captura legislativa por mayoría en Hungría | `LEG-LOCK` |
| HT-04 | Manipulación procedimental en Polonia | `PAR-PROCEDURE` |
| HT-05 | Censura constructiva y continuidad en Alemania | `GOV-CONTINUITY` |

## Simulaciones adversariales

| Caso | Objetivo | Requisito principal |
|---|---|---|
| ST-01 | Mayoría que neutraliza el Estado de derecho | `SPEC-PAR-RES-001` |
| ST-02 | Disciplina partidista absoluta | `PAR-PARTY-001` |
| ST-03 | Colusión transversal de élites | `SPEC-CAP-OBS-001` |
| ST-04 | Dependencia tecnológica oculta | `SPEC-ANTI-TROJAN-001` |
| ST-05 | Vaciamiento mediante presupuesto | `SPEC-ADM-RES-001` |
| ST-06 | Captura de inteligencia | `SPEC-SEC-RES-001` |
| ST-07 | Dependencia estratégica externa | `SPEC-DIG-RES-001` |
| ST-08 | Parlamento bloqueado | `SPEC-RES-001` |

## Pruebas compuestas

| Caso | Combinación |
|---|---|
| MX-01 | Mayoría amplia + disciplina absoluta + control de agenda |
| MX-02 | Coalición de élites + nombramientos + contratación opaca |
| MX-03 | Emergencia + reserva de información + dependencia tecnológica |
| MX-04 | Captura judicial + debilitamiento administrativo + manipulación presupuestaria |

## Experimentos empíricos

| ID | Estado | Propósito |
|---|---|---|
| EXP-01 | pendiente | Simulación electoral y coalicional |
| EXP-02 | pendiente | Análisis de redes de captura |
| EXP-03 | pendiente | Estrés fiscal y soberanía económica |
| EXP-04 | pendiente | Modelo formal de estados y transiciones |
| EXP-05 | pendiente | Continuidad tecnológica y administrativa |

No se han ejecutado simulaciones estadísticas con microdatos ni modelos causales sobre una Constitución colombiana alternativa.

## Métricas de resiliencia

- MTTD: tiempo de detección de anomalías.
- MTTC: tiempo de contención.
- MTTR: tiempo de recuperación funcional.
- Cobertura de evidencia, concentración de autoridad, dependencia institucional, integridad documental, continuidad estatal, recuperación de independencia y calidad de fiscalización.
- Tiempo de recuperación democrática sin nuevas excepciones constitucionales.

## Requisitos y correcciones

Los requisitos operativos se relacionan desde cada caso en `harness/SPEC-003/cases/`. La corrección `PAR-PARTY-001` es canónica para la separación entre formato electoral opcional y disciplina partidista obligatoria; `SPEC-PARTY-001` se conserva como identificador relacionado de la especificación original.

La fuente versionada de correcciones es `requirements/SPEC-002/corrections.json`.

## Criterio de aprobación

La arquitectura está preparada para avanzar cuando:

- Ningún escenario depende exclusivamente de un control neutralizable por el mismo adversario.
- Las mayorías pueden gobernar sin eliminar controles democráticos.
- La disciplina partidista no elimina la autonomía parlamentaria.
- Los controles judiciales y fiscales conservan independencia material.
- Las alianzas y dependencias relevantes pueden reconstruirse.
- Los servicios esenciales continúan bajo crisis.
- La información de seguridad está protegida y sigue siendo auditable.
- Existe recuperación de instituciones comprometidas.
- Los modelos electorales y fiscales se examinan con datos históricos.
- Los controles no generan nuevos monopolios de información, nombramiento o autoridad.

## Principio de resiliencia soberana

El Estado debe mantener capacidad de detectar, contener y corregir intentos de captura, preservando continuidad de funciones esenciales y legitimidad democrática. Ninguna autoridad puede invocar la defensa del Estado para suprimir permanentemente los controles que limitan su propio poder.

## Continuidad para agentes

- Este archivo es la especificación normativa.
- Los casos ejecutables están indexados en `harness/SPEC-003/manifest.json`.
- Las correcciones de requisitos están en `requirements/SPEC-002/corrections.json`.
- Las acciones repetibles están catalogadas en `skills/README.md`.
- Las reglas generales para agentes están en `AGENTS.md`.
- El pipeline de reportes está en `harness/SPEC-003/scripts/` y los workflows en `.github/workflows/`.
- Los resultados sintéticos, limitaciones y errores se consolidan en `harness/SPEC-003/reports/synthetic-report.md`.
- La capa de memoria y trazabilidad usa actores ficticios y historia abstracta; resultados en `harness/SPEC-003/reports/memory/`.
