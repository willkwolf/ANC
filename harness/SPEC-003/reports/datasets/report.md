# Catálogo reproducible de datasets SPEC-003

- Estado: **VALID**.
- Datasets indexados: 12.
- Los snapshots `EMP` son descriptivos; los fixtures `SYN` no son evidencia empírica.
- La refrescación opcional requiere red; la validación usa los archivos versionados.

| Dataset | Clase | Filas | SHA-256 | Consumidores | Limitaciones |
|---|---|---:|---|---|---|
| SYN-EXP-01 | SYN | 36 | `None…` | EXP-01 | Asignaciones electorales sintéticas; no representan resultados colombianos reales. |
| SYN-EXP-02 | SYN | 84 | `None…` | EXP-02 | Red sintética; las alertas no declaran corrupción ni captura. |
| SYN-EXP-03 | SYN | 26 | `None…` | EXP-03 | Series macro sintéticas; no constituyen pronóstico ni evidencia fiscal real. |
| SYN-EXP-04 | SYN | 2 | `None…` | EXP-04 | Máquina de estados formal con un caso negativo deliberado. |
| SYN-EXP-05 | SYN | 1 | `None…` | EXP-05, REC-01 | Escenarios sintéticos de continuidad; no miden infraestructura estatal real. |
| SYN-HIST-001 | SYN | N/A | `6547814518077f26…` | HT-01, HT-02, HT-03, HT-04, HT-05 | Replays cualitativos sintéticos; no son investigación histórica. |
| EMP-SECOP-001 | EMP | 13 | `9b610f93c8a14ae3…` | EXP-02, game-context | Muestra acotada no aleatoria de contratos; no estime totales nacionales ni redes de beneficiarios. |
| EMP-VDEM-001 | EMP | 305 | `69febbff6694442a…` | EXP-01, game-context | Índice electoral procesado por OWID desde V-Dem; no mide captura ni corrupción. |
| EMP-WB-001 | EMP | 648 | `d5b5b62a540190a7…` | EXP-03, game-context | Indicadores macro descriptivos con missing no imputado; no miden resiliencia constitucional. |
| HIS-SOURCE-001 | DOC | N/A | `e17c9e4ba1f27017…` | HT-01, HT-02, HT-03, HT-04, HT-05 | Registro de fuentes y brechas; no ejecuta replays ni verifica por sí solo afirmaciones jurídicas. |
| SYN-GAME-001 | SYN | 15 | `None…` | ST-01, ST-02, ST-03, ST-04, ST-05, ST-06, ST-07, ST-08, MX-01, MX-02, MX-03, MX-04, MX-05 | Modelos sintéticos con payoffs no calibrados; los equilibrios no son evidencia empírica ni puntuaciones de resiliencia. |
| DOC-ANC-001 | DOC | N/A | `8d4227a1965cd755…` | ANC, run_anc.py | Documento de entrada para evaluación sintética; no constituye validación jurídica ni prueba de captura. |

## Errores

- Ninguno.

## Reproducción

```bash
python3 -B harness/SPEC-003/scripts/build_dataset_catalog.py
# Opcional, requiere red y puede cambiar los snapshots:
python3 -B harness/SPEC-003/scripts/fetch_empirical.py
```
