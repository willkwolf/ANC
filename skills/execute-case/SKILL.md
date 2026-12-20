---
name: execute-case
description: "Prepara un caso SPEC-003, ejecuta cuando exista backend y registra evidencia real."
---

# Execute case

## Cuándo usarla

Para trabajar un caso HT, ST o MX indexado en `harness/SPEC-003/manifest.json`.

## Pasos

1. Lee el caso y sus datos de entrada.
2. Verifica si existe un motor de simulación y datos suficientes.
3. Si no existe backend, usa:

   ```bash
   python3 -B harness/SPEC-003/scripts/run_case.py <CASE-ID> --output harness/SPEC-003/reports/<CASE-ID>-preparation.json
   ```

   y conserva `not_executed`.
4. Si existe backend, documenta comando, datos y salida en `data/evidence/`.
5. Actualiza `observed_evidence` y el estado correspondiente en el manifiesto.
6. Ejecuta validador y tests.

## Salidas

- Reporte de preparación o ejecución.
- Evidencia versionada cuando exista.
- Caso y manifiesto sincronizados.

## Reglas

No crear evidencia para casos no ejecutados ni presentar correlaciones como culpabilidad automática.
