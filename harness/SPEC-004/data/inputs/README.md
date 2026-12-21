# Datos y evidencia de SPEC-004

`data/inputs/empirical/manifest.json` indexa snapshots EMP reales y descriptivos con URL, consulta, fecha, transformación, filas, variables, SHA-256 y limitaciones. `data/inputs/sources/source-register.json` registra fuentes DOC/LEG y las brechas de verificación.

## Capas

- **SYN/MOD:** fixtures, modelos, escenarios MX/FIS y recuperación sintética; no son evidencia histórica o empírica.
- **EMP:** snapshots Banco Mundial y SECOP con uso `DESCRIPTIVE_ONLY`; no calibran payoffs ni demuestran causalidad.
- **DOC/HIS/LEG:** fuentes y registro documental; los snippets no equivalen a revisión jurídica completa.
- **INF:** inferencias etiquetadas y separadas de observaciones.

## Curaduría y límites

- Banco Mundial: cinco indicadores, nueve países, 2000–2024; missing conservado, sin imputación.
- SECOP: muestra ordenada de 500 contratos de enero de 2024, agregada por mes/modalidad/departamento; se excluyeron proveedores, documentos, cuentas, nombres e identificadores.
- MFMP 2026: la página oficial fue localizada, pero la descarga XLSX fue bloqueada por Radware; no se eludió el control.
- V-Dem/OWID: la descarga oficial requiere formulario y la CSV directa devolvió 403; no se versionó snapshot.
- La revisión jurídica de los artículos 356, 357 y del Acto Legislativo 03 de 2024 sigue pendiente.

La refrescación con `fetch_datasets.py` requiere red y puede cambiar hashes. CI usa los snapshots versionados y no ejecuta descargas.
