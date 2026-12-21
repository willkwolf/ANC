# Informe de investigación SPEC-003

## Resumen

- Estado estructural: `valid`.
- Casos indexados: 18.
- Casos preparados: 18.
- Casos ejecutados: 0.
- Casos pasados / fallidos / bloqueados: 0 / 0 / 0.
- Experimentos pendientes: 5.
- Datasets empíricos descriptivos ejecutados: 3.
- Experimentos formales con microdatos completados: 0.
- Replays históricos documentales ejecutados: 0.

> Este informe separa estructura, modelos sintéticos, snapshots empíricos descriptivos y fuentes documentales. Ninguna capa certifica por sí sola la ausencia de captura o demuestra causalidad.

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
| MX-05 | composite_stress | Evaluar si la arquitectura permite detectar y trazar una interferencia informativa hipotética sin atribuir culpabilidad a países o ideologías. | not_executed | SPEC-CAP-OBS-001, SPEC-DIG-RES-001, SPEC-RES-001 |

## Experimentos empíricos

| Experimento | Estado | Datos | Resultado |
|---|---|---|---|
| EXP-01 | pending | Resultados legislativos colombianos de 2002, 2006, 2010, 2014, 2018 y 2022. | No ejecutado como experimento formal con microdatos; la capa sintética se reporta por separado. |
| EXP-02 | pending | Nombramientos, contratación, financiación política, beneficiarios finales accesibles legalmente y conflictos de interés. | No ejecutado como experimento formal con microdatos; la capa sintética se reporta por separado. |
| EXP-03 | pending | Series de deuda, ingresos tributarios, tasas de interés, crecimiento, inflación, tipo de cambio, inversión pública y composición del gasto. | No ejecutado como experimento formal con microdatos; la capa sintética se reporta por separado. |
| EXP-04 | pending | Competencias representadas como máquina de estados. | No ejecutado como experimento formal con microdatos; la capa sintética se reporta por separado. |
| EXP-05 | pending | Pérdida de proveedores, registros inaccesibles, credenciales comprometidas, interrupción de servicios y cambios masivos de funcionarios. | No ejecutado como experimento formal con microdatos; la capa sintética se reporta por separado. |

## Evidencia empírica descriptiva (capa separada)

> Los snapshots EMP son reales pero descriptivos; no son experimentos causales ni calibran los payoffs.

| Dataset | Filas | Métricas | Métricas no calculables | Estado |
|---|---:|---:|---:|---|
| EMP-SECOP-001 | 13 | 3 | 0 | DESCRIPTIVE_EXECUTED |
| EMP-VDEM-001 | 305 | 3 | 0 | DESCRIPTIVE_EXECUTED |
| EMP-WB-001 | 648 | 6 | 0 | DESCRIPTIVE_EXECUTED |

[Informe empírico descriptivo](empirical/report.md).

## Fuentes documentales y modelos sintéticos

- Documentos históricos indexados: 5; replays ejecutados: 0.
- Catálogo de datasets: `VALID`.
- [Registro documental](historical/documentary-report.md).
- [Catálogo reproducible](datasets/report.md).
- [Informe sintético y modelos de juego](synthetic-report.md).


## Reproducción

```bash
python3 -B harness/SPEC-003/scripts/run_research.py
# Opcional: refresca snapshots reales y requiere red; puede cambiar hashes:
python3 -B harness/SPEC-003/scripts/fetch_empirical.py
python3 -B -m unittest discover -s tests -v
```
