# SPEC-004 Test Harness

Harness versión `0.1.0` para **Reliability, Evidence & Adversarial Validation**.

## Propósito

Evalúa borradores constitucionales sin convertirlos en una certificación de seguridad. El pipeline separa evidencia documental, histórica, empírica, sintética, modelada, legal e inferencial; distingue opciones de diseño legítimas de defectos; y conserva la trazabilidad desde el artículo hasta la prueba de regresión.

## Estructura

- `specs/SPEC-004/specification.md`: especificación normativa completa.
- `harness/SPEC-004/scripts/spec004_engine.py`: validaciones, clasificación, grafo de dependencias y meta-pruebas.
- `harness/SPEC-004/scripts/spec004_reporting.py`: vectores, métricas, gates y reporte humano.
- `harness/SPEC-004/scripts/run_spec004.py`: orquestación y escritura de artefactos.
- `harness/SPEC-004/reports/`: certificado, hallazgos, meta-pruebas, trazabilidad, JSON y reporte Markdown.

## Ejecución

Desde la raíz del repositorio, después de preparar los reportes SPEC-003:

```bash
python3 -B harness/SPEC-004/scripts/run_spec004.py
python3 -B -m unittest discover -s tests -v
```

## Salidas

- `execution-certificate.json`: hashes, versiones, fecha de ejecución y contadores.
- `findings.json`: hallazgos activos y rechazados con su esquema.
- `meta-tests.json`: resultados META-01 a META-17.
- `traceability.json`: cadena INPUT → cláusula → requisito → vector → prueba → evidencia → hallazgo → corrección → regresión.
- `machine-output.json`: Representación máquina completa.
- `report.md`: once secciones requeridas más anexo de cláusulas exactas.

## Estado y límites

El harness puede ejecutar sus meta-pruebas y producir hallazgos provisionales. La evaluación del proyecto queda **PARTIAL** mientras G4, G5 y G6 estén bloqueados: faltan datasets empíricos reproducibles, escenarios compostos y recuperación independiente. Ningún resultado sintético se presenta como evidencia histórica o empírica, y ninguna afirmación legal se presenta como verificada sin revisión especializada.
