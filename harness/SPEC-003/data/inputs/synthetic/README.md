# Datasets sintéticos

Esta carpeta contiene datos deterministas generados por `scripts/generate_synthetic.py`.

## Advertencia

Todos los archivos son sintéticos y están marcados con `synthetic: true` o equivalencia en CSV. No son evidencia empírica, no representan a personas u organizaciones reales y no permiten inferencia causal.

## Contenido

- `exp-01/`: escaños y coaliciones electorales sintéticas.
- `exp-02/`: entidades y relaciones de red sintéticas.
- `exp-03/`: series macroeconómicas sintéticas.
- `exp-04/`: máquina de estados y secuencias, incluido un caso negativo deliberado.
- `exp-05/`: escenarios sintéticos de continuidad.
- `historical/`: replays cualitativos sintéticos para HT-01 a HT-05.
- `memory/`: escenarios de memoria, historia abstracta y actores ficticios.

## Regeneración

```bash
python3 -B harness/SPEC-003/scripts/generate_synthetic.py
```

Las limitaciones de cada dataset se recogen en `reports/synthetic-report.md`.

Los CSV se regeneran con saltos de línea LF para mantener diffs consistentes.
