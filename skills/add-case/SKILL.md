---
name: add-case
description: "Agrega un caso HT, ST o MX al harness SPEC-003."
---

# Add case

## Cuándo usarla

Para incorporar un nuevo caso de backtesting, simulación adversarial o estrés compuesto.

## Pasos

1. Lee `specs/SPEC-003/specification.md` y el caso relacionado.
2. Elige el directorio según el prefijo: HT en `historical`, ST en `adversarial`, MX en `composite`.
3. Crea `<ID>.json` con todos los campos del contrato de caso.
4. Agrega la entrada al manifiesto con id, ruta, categoría y estado.
5. Actualiza el índice de la especificación si el catálogo cambia.
6. Ejecuta validador y tests.

## Salidas

- Caso JSON versionado.
- Manifiesto actualizado.
- Especificación actualizada cuando corresponda.

## Reglas

No dejar casos JSON sin indexar ni estados divergentes entre caso y manifiesto.
