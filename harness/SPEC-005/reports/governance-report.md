# Reporte de gobierno SPEC-005

- Estado normativo: `proposed`.
- Validación de artefactos: `passed`.
- Implementación lista: `false`.

> Este reporte valida contratos e inventarios. No certifica integración OGE, compilación, semántica, parámetros calibrados ni aprobación jurídica.

## Gates

| Gate | Estado | Evidencia | Motivo |
|---|---|---|---|
| G0 | BLOCKED | harness/SPEC-005/docs/ADR-OGE-LICENSE.md | La discrepancia MIT/AGPL de OGE requiere aclaración upstream y decisión legal; no hay dependencia integrada. |
| G1 | PENDING | ninguna | No existe paquete Haskell ANC ni build reproducible; GHC, Cabal y Stack no están provisionados. |
| G2 | PENDING | ninguna | No se ejecutaron casos de referencia Haskell ni property-based tests semánticos. |
| G3 | PARTIAL | harness/SPEC-005/contracts/scenario-matrix.json | La matriz inicial existe, pero las familias y solvers todavía requieren justificación por escenario. |
| G4 | PENDING | ninguna | No hay perfiles, desviaciones y alcances de solver migrados a Haskell. |
| G5 | PENDING | ninguna | No hay análisis de sensibilidad de pagos, priors, costos, horizonte y capacidad de control. |
| G6 | PENDING | ninguna | Falta el acta de revisión de teoría de juegos e instituciones/constitución. |
| G7 | PARTIAL | harness/SPEC-003/game/registry.json | Los fixtures legados están etiquetados sintéticos; no hay calibración empírica de parámetros nuevos. |
| G8 | PENDING | ninguna | No hay ejecución Haskell reproducible con toolchain, dependencias, semilla y hashes de salida. |

## Inventario de fixtures legados

| Caso | Ruta | SHA-256 |
|---|---|---|
| ST-01 | harness/SPEC-003/game/models/ST-01.json | 121e48ae2512ae9ee2a8f242c5fcc56778ca5a37a7caeab7fb8ee23fede39246 |
| ST-02 | harness/SPEC-003/game/models/ST-02.json | d6ad10dd6778e8f0859ea1ae7ec286a822019a24fe0146255505e500fcd7b451 |
| ST-03 | harness/SPEC-003/game/models/ST-03.json | e794a34eb0d6818076cf27c5f007312e1b71692b80d908999ef25fa8ead9dafa |
| ST-04 | harness/SPEC-003/game/models/ST-04.json | e3172c1e22ce8452a61befe12971f1a97455be456529823acb1fab8e5f1ce879 |
| ST-05 | harness/SPEC-003/game/models/ST-05.json | d391a4ababf8e405c9adba4e728ba5f55c591f39117eb07cf569dc16fd6caf60 |
| ST-06 | harness/SPEC-003/game/models/ST-06.json | 9d4f63d6eb8119e4c3be739a77e13975b1d586143267265dadee208c78a1135e |
| ST-07 | harness/SPEC-003/game/models/ST-07.json | 79fea3e6110b1318d2981461a253af2c05774a31bdd8262d498066498f67524a |
| ST-08 | harness/SPEC-003/game/models/ST-08.json | 71614a418b8118ee8828e00d169b667cd82e1531e13d29d294d2477faf7191ef |
| MX-01 | harness/SPEC-003/game/models/MX-01.json | 4b26c806c5ee663673d56e55d923c395acf6bc5781621b29e8e6263ccf395ed1 |
| MX-02 | harness/SPEC-003/game/models/MX-02.json | b3bb481c81864d44d3b33a91bb6d6d68a35de9d8fecf310314e0cb615c2ed41b |
| MX-03 | harness/SPEC-003/game/models/MX-03.json | a0936f349a5091e33c516a41c1c6fc43ce222a1005ce1ea942eb40acc5ce020f |
| MX-04 | harness/SPEC-003/game/models/MX-04.json | 729d397923ba516ee9eabdf6e9b6f3be47ec1c1b2e085a17349488f9d82aed35 |

## Limitaciones

- La validación de artefactos no equivale a aprobación de SPEC-005.
- No se copió, vendorizó, enlazó ni distribuyó código OGE.
- No hay paquete Haskell, build, pruebas semánticas ni resultados OGE.
- Los fixtures Python permanecen como prototipo sintético legado.
