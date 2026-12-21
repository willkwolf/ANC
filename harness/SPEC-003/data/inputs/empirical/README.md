# Snapshots empíricos descriptivos

| Dataset | Archivo | Uso permitido | Limitación principal |
|---|---|---|---|
| `EMP-SECOP-001` | `secop/contracts_monthly.csv` | Describir una muestra agregada de 500 contratos de enero de 2024 | Muestra no aleatoria; no estima totales nacionales ni redes de beneficiarios |
| `EMP-VDEM-001` | `vdem/electoral_democracy.csv` | Describir país-año del índice electoral OWID/V-Dem | No mide captura ni corrupción; OWID documenta imputaciones |
| `EMP-WB-001` | `world_bank/macro_indicators.csv` | Describir series macro y su cobertura missing | No mide resiliencia institucional; missing no se imputa |

`manifest.json` contiene URL, consulta, fecha de obtención, transformación, filas y SHA-256 de cada snapshot. `build_dataset_catalog.py` comprueba que los archivos versionados coincidan con ese manifest y que SECOP no contenga campos sensibles.

Para refrescar, requiere red y puede cambiar los datos:

```bash
python3 -B harness/SPEC-003/scripts/fetch_empirical.py
python3 -B harness/SPEC-003/scripts/run_research.py
```

Para validar sin red:

```bash
python3 -B harness/SPEC-003/scripts/build_dataset_catalog.py
python3 -B harness/SPEC-003/scripts/run_empirical.py
```

Los resultados son `DESCRIPTIVE_EXECUTED`; `experimentos_formales_completados` permanece en cero hasta ejecutar los EXP-01 a EXP-05 con microdatos y metodología reproducible.
