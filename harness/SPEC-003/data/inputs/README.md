# Datos de entrada

Esta carpeta contiene los datasets, parámetros y fuentes usados por los casos y experimentos. `catalog.json` es el índice canónico de datasets, variables, consumidores, limitaciones y clases de evidencia.

## Estado actual

- Los casos históricos tienen reproducciones cualitativas sintéticas documentadas en `specs/SPEC-003/specification.md` y un registro documental separado en `historical/`.
- Las fuentes empíricas están indexadas en `catalog.json` y sus snapshots en `empirical/manifest.json`.
- `EXP-01` a `EXP-05` están pendientes como experimentos formales con microdatos; no hay resultados causales empíricos versionados.

## Capas

- `synthetic/`: fixtures SYN y replays sintéticos; no son observación histórica ni evidencia empírica.
- `empirical/`: snapshots EMP reales y descriptivos, con manifest, hashes, consultas y transformaciones. No calibran payoffs ni demuestran causalidad.
- `historical/`: registro DOC/HIS/LEG de fuentes; no ejecuta replays ni valida contrafactuales.

La validación local no requiere red. `fetch_empirical.py` es una refrescación opcional que puede cambiar los snapshots y sus hashes; después deben regenerarse el catálogo y todos los reportes con `run_research.py`.

No versionar datos personales de proveedores, documentos, cuentas bancarias o identificadores de contratos de SECOP. Los snapshots SECOP versionados están agregados y excluyen esos campos.

Cuando se agregue un dataset, documente origen, fecha de corte, licencia o restricciones de uso, campos y relación con los casos que lo consumen.
