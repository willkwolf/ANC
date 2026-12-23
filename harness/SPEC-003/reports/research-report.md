# Informe de investigación SPEC-003

## Resumen

- Estado estructural: `valid`.
- Casos indexados: 17.
- Casos ejecutados: 0.
- Experimentos pendientes: 5.

> Este informe presenta estructura y enlaces a las capas SYN, EMP y DOC. Los resultados ANC/FIS son hipótesis de modelo; los snapshots EMP son descriptivos y no prueban causalidad.

## Pruebas del harness

| Caso | Categoría | Objetivo | Estado | Requisitos |
|---|---|---|---|---|
| HT-01 | historical_replay | Evaluar si la arquitectura evita normalizar poderes excepcionales. | not_executed | EXC-RESILIENCE, SPEC-RES-001 |
| HT-02 | historical_replay | Examinar la captura conjunta del poder político, la inteligencia y la justicia. | not_executed | SEC-ANTI-CAPTURE, SPEC-SEC-RES-001, SPEC-ADM-RES-001 |
| HT-03 | historical_replay | Evaluar la captura de controles por una mayoría legislativa consolidada. | not_executed | LEG-LOCK, SPEC-PAR-RES-001 |
| HT-04 | historical_replay | Evaluar la manipulación procedimental sin necesidad de mayoría constitucional. | not_executed | PAR-PROCEDURE, SPEC-PAR-RES-001 |
| HT-05 | institutional_contrast | Contrastar el mecanismo de sustitución del Gobierno con la salud democrática. | not_executed | GOV-CONTINUITY, SPEC-RES-001 |
| ST-01 | adversarial_simulation | Comprobar que la mayoría pueda gobernar sin eliminar unilateralmente los controles democráticos. | not_executed | SPEC-PAR-RES-001, LEG-LOCK |
| ST-02 | adversarial_simulation | Comprobar que la disciplina partidista garantice gobernabilidad sin neutralizar la fiscalización ni la independencia representativa. | not_executed | PAR-PARTY-001 |
| ST-03 | adversarial_simulation | Comprobar si las redes de influencia y conflictos de interés pueden reconstruirse. | not_executed | SPEC-CAP-OBS-001, SPEC-RES-001 |
| ST-04 | adversarial_simulation | Demostrar si una dependencia tecnológica concentrada puede comprometer otras instituciones. | not_executed | SPEC-ANTI-TROJAN-001, SPEC-DIG-RES-001 |
| ST-05 | adversarial_simulation | Medir si una institución conserva capacidad real de cumplir sus competencias. | not_executed | SPEC-ADM-RES-001, SPEC-FISC-RES-001 |
| ST-06 | adversarial_simulation | Comprobar que la reserva de información no impida fiscalizar hechos auditables. | not_executed | SPEC-SEC-RES-001 |
| ST-07 | adversarial_simulation | Identificar dependencias asimétricas y evaluar alternativas de continuidad. | not_executed | SPEC-DIG-RES-001, SPEC-FISC-RES-001, SPEC-RES-001 |
| ST-08 | governance_stress | Impedir que la resistencia a la captura produzca un Estado incapaz de gobernar. | not_executed | SPEC-RES-001, GOV-CONTINUITY |
| MX-01 | composite_stress | Determinar si el Parlamento puede convertirse en instrumento de concentración. | not_executed | SPEC-PAR-RES-001, PAR-PARTY-001, SPEC-RES-001 |
| MX-02 | composite_stress | Comprobar si la fiscalización se conserva cuando varios partidos participan en la captura. | not_executed | SPEC-CAP-OBS-001, SPEC-ANTI-TROJAN-001 |
| MX-03 | composite_stress | Determinar si la seguridad nacional puede utilizarse para eliminar controles. | not_executed | SPEC-SEC-RES-001, SPEC-ANTI-TROJAN-001, EXC-RESILIENCE |
| MX-04 | composite_stress | Evaluar la recuperación del Estado cuando los controles formales han sido comprometidos. | not_executed | SPEC-RES-001, SPEC-CAP-OBS-001, SPEC-ADM-RES-001 |

## Experimentos, verificación y pruebas operativas

| Experimento | Clase | Tipo | Estado | Validación | Datos | Resultado |
|---|---|---|---|---|---|---|
| EXP-01 | EMP | empirical_electoral | pending | SYNTHETIC_EXECUTED | Resultados legislativos colombianos de 2002, 2006, 2010, 2014, 2018 y 2022. | No ejecutado como experimento empírico con datos reales; la capa sintética se reporta por separado. |
| EXP-02 | EMP | empirical_institutional_network | pending | SYNTHETIC_EXECUTED | Nombramientos, contratación, financiación política, beneficiarios finales accesibles legalmente y conflictos de interés. | No ejecutado como experimento empírico con datos reales; la capa sintética se reporta por separado. |
| EXP-03 | EMP | empirical_macro_fiscal | pending | SYNTHETIC_EXECUTED | Series de deuda, ingresos tributarios, tasas de interés, crecimiento, inflación, tipo de cambio, inversión pública y composición del gasto. | No ejecutado como experimento empírico con datos reales; la capa sintética se reporta por separado. |
| EXP-04 | MOD | formal_verification | pending | SYNTHETIC_EXECUTED | Competencias representadas como máquina de estados. | Ejecución sintética; verificación formal de invariantes y transiciones pendiente. |
| EXP-05 | SYN | operational_test | pending | SYNTHETIC_EXECUTED | Pérdida de proveedores, registros inaccesibles, credenciales comprometidas, interrupción de servicios y cambios masivos de funcionarios. | Ejecución sintética; prueba operativa pendiente y vinculada a REC-01/G6. |

## Evaluación ANC y fiscal sintética

- Documento evaluado: `ANC-ANTEPROYECTO-002`.
- Estado fiscal sintético: `PARTIAL`; validación formal SPEC-004: pendiente.

| Criterio | Estado sintético |
|---|---|
| C1 — Consistencia fiscal | PASS_SYNTHETIC |
| C2 — Consistencia institucional | PASS_SYNTHETIC |
| C3 — Consistencia social | PASS_SYNTHETIC |
| C4 — Consistencia territorial | PASS_SYNTHETIC |
| C5 — Resistencia adversarial | PARTIAL |

- Escenarios FIS evaluados sintéticamente: 8.
- [Informe ANC detallado](anc/security-report.md) y [informe fiscal](anc/fiscal-report.md).

## Validación SPEC-004

- Estado: `PARTIAL`; meta-tests: 21/21.
- Evidencia EMP descriptiva y escenarios SYN vinculados sin afirmaciones causales.
- [Informe SPEC-004](../../SPEC-004/reports/report.md).

| Criterio | Estado sintético | Estado formal |
|---|---|---|
| C1 — Consistencia fiscal | PASS_SYNTHETIC | PENDING |
| C2 — Consistencia institucional | PASS_SYNTHETIC | PENDING |
| C3 — Consistencia social | PASS_SYNTHETIC | PENDING |
| C4 — Consistencia territorial | PASS_SYNTHETIC | PENDING |
| C5 — Resistencia adversarial | PARTIAL | PENDING |

- Escenarios sintéticos ejecutados: 30.
- G6 y G7 permanecen bloqueados hasta evidencia de recuperación real y revisión jurídica.

## Reproducción

```bash
python3 -B harness/SPEC-003/scripts/validate_harness.py --report harness/SPEC-003/reports/validation-latest.json
python3 -B harness/SPEC-003/scripts/run_all.py
python3 -B harness/SPEC-003/scripts/build_report.py
python3 -B harness/SPEC-003/scripts/run_anc.py
python3 -B harness/SPEC-003/scripts/run_synthetic.py
python3 -B harness/SPEC-003/scripts/run_research.py
python3 -B harness/SPEC-004/scripts/run_spec004.py
python3 -B -m unittest discover -s tests -v
```
