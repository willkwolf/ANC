# Evidencia empírica descriptiva SPEC-003

> ADVERTENCIA: estos snapshots son descriptivos y tienen muestras o filtros limitados. No demuestran captura, causalidad, resiliencia nacional ni validez jurídica.

- Datasets descriptivos ejecutados: **3**.
- Experimentos formales completados: **0**.

| Dataset | Filas | Métricas | Estado |
|---|---:|---:|---|
| EMP-SECOP-001 | 13 | 3 | DESCRIPTIVE_EXECUTED |
| EMP-VDEM-001 | 305 | 3 | DESCRIPTIVE_EXECUTED |
| EMP-WB-001 | 648 | 6 | DESCRIPTIVE_EXECUTED |

## EMP-SECOP-001

- Procedencia: https://www.datos.gov.co/Estad-sticas-Nacionales/SECOP-II-Contratos-Electr-nicos/jbjy-vk9h
- Hash: `9b610f93c8a14ae3018f71e4e1527d80544ac1706e104b1ec7f9a8b00d406e4b`

| Métrica | Valor | Numerador | Denominador | Población |
|---|---:|---:|---:|---|
| contract_value_coverage | 1.0 | 500 | 500 | Contratos de la muestra acotada, agregados por mes, modalidad y departamento; no población nacional. |
| direct_award_share_in_sample | 0.134 | 67 | 500 | Contratos de la muestra acotada, agregados por mes, modalidad y departamento; no población nacional. |
| average_contract_value_cop_per_valued_contract | 158523398.588 | 79261699294.0 | 500 | Contratos de la muestra acotada, agregados por mes, modalidad y departamento; no población nacional. |

Limitaciones:
- Muestra acotada y no aleatoria; no permite estimar totales nacionales ni inferencias causales.
- La agregación no reconstruye redes de beneficiarios ni conflictos de interés.
- Los valores faltantes se excluyen del promedio y se contabilizan por separado.

## EMP-VDEM-001

- Procedencia: https://ourworldindata.org/grapher/electoral-democracy-index
- Hash: `69febbff6694442a638024caede5a26e6eda081b1efe5849a8fad6d2817d90c8`

| Métrica | Valor | Numerador | Denominador | Población |
|---|---:|---:|---:|---|
| index_coverage | 1.0 | 305 | 305 | Celdas país-año del snapshot filtrado por OWID/V-Dem. |
| expected_country_year_cell_coverage | 0.9967320261437909 | 305 | 306 | Celdas país-año del snapshot filtrado por OWID/V-Dem. |
| mean_electoral_democracy_index | 0.6371901639344262 | 194.343 | 305 | Celdas país-año del snapshot filtrado por OWID/V-Dem. |

Limitaciones:
- El índice electoral no mide captura institucional ni corrupción.
- OWID documenta imputaciones y agregaciones; no equivale a una descarga cruda de V-Dem.
- No comparar valores absolutos entre versiones sin revisar la nota metodológica de la fuente.

## EMP-WB-001

- Procedencia: https://data.worldbank.org/
- Hash: `d5b5b62a540190a72a09a1dec27588977d256a5e6342c0e043fbef1e33951042`

| Métrica | Valor | Numerador | Denominador | Población |
|---|---:|---:|---:|---|
| FP.CPI.TOTL.ZG_nonmissing_coverage | 1.0 | 216 | 216 | Serie FP.CPI.TOTL.ZG (Inflation, consumer prices (annual %)) para los países del snapshot. |
| FP.CPI.TOTL.ZG_mean_nonmissing | 3.9364711805555554 | 850.277775 | 216 | Serie FP.CPI.TOTL.ZG (Inflation, consumer prices (annual %)) para los países del snapshot. |
| GC.DOD.TOTL.GD.ZS_nonmissing_coverage | 0.48148148148148145 | 104 | 216 | Serie GC.DOD.TOTL.GD.ZS (Central government debt, total (% of GDP)) para los países del snapshot. |
| GC.DOD.TOTL.GD.ZS_mean_nonmissing | 56.74884805769231 | 5901.880198 | 104 | Serie GC.DOD.TOTL.GD.ZS (Central government debt, total (% of GDP)) para los países del snapshot. |
| NY.GDP.MKTP.KD.ZG_nonmissing_coverage | 1.0 | 216 | 216 | Serie NY.GDP.MKTP.KD.ZG (GDP growth (annual %)) para los países del snapshot. |
| NY.GDP.MKTP.KD.ZG_mean_nonmissing | 3.659664125 | 790.487451 | 216 | Serie NY.GDP.MKTP.KD.ZG (GDP growth (annual %)) para los países del snapshot. |

Limitaciones:
- Las series no representan por sí solas capacidad fiscal o continuidad institucional.
- Los valores faltantes no se imputan; la cobertura debe revisarse por indicador y país.
- Las definiciones de los indicadores pertenecen al Banco Mundial y no a esta arquitectura.

## Errores

- Ninguno.

## Reproducción local sin red

```bash
python3 -B harness/SPEC-003/scripts/build_dataset_catalog.py
python3 -B harness/SPEC-003/scripts/run_empirical.py
```

La refrescación opcional de snapshots requiere red y está en `scripts/fetch_empirical.py`.
