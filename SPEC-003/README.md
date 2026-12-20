# SPEC-003 Test Harness

Programa de pruebas adversariales de la arquitectura constitucional, en versión `0.1.0`.

## Estado

El harness está en fase de diseño. Los casos HT, ST y MX están registrados, pero su ejecución y la de los experimentos EXP-01 a EXP-05 están pendientes. El campo `observed_evidence` permanece en `not_executed` hasta que exista evidencia real.

## Archivos

- `harness.json`: datos de entrada, supuestos, secuencias de eventos, resultados esperados, evidencia observada y criterios de aprobación.
- `validate_harness.py`: validación estructural del harness y del registro de correcciones del SPEC-002.

## Verificación

```bash
python3 SPEC-003/validate_harness.py
```

La validación comprueba la estructura, la unicidad de identificadores y la separación entre formato electoral opcional y disciplina partidista obligatoria. No ejecuta simulaciones constitucionales ni genera evidencia de ejecución.

## Campos de cada caso

- `input`: contexto y condiciones iniciales.
- `assumptions`: supuestos del ejercicio.
- `events`: secuencia versionada de eventos adversariales.
- `expected_results`: resultados que deben observarse.
- `observed_evidence`: estado y registros de evidencia obtenida.
- `approval_criteria`: condiciones de aprobación del diseño.
- `requirements`: requisitos constitucionales u operativos relacionados.
