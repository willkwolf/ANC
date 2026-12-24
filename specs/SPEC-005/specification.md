# SPEC-005 — Gobierno del framework de modelado de juegos institucionales

## 1. Estado y autoridad

- ID: SPEC-005
- Versión: 0.1.0
- Estado: **propuesto; no implementado**
- Responsable funcional: Gobierno del modelo institucional ANC.
- Responsable técnico: mantenedor del framework de juegos.
- Ámbito: todos los escenarios HT, ST, MX y EXP de SPEC-003, los escenarios FIS/REC de SPEC-004 cuando representen decisiones estratégicas y cualquier análisis estratégico incorporado a la propuesta ANC.
- Dependencia de referencia: [CyberCat-Institute/open-game-engine](https://github.com/CyberCat-Institute/open-game-engine), revisión upstream inspeccionada `d3e933e0f1a39432e78f1eaea89799741268e85d` (rama `master`).
- Lenguaje canónico del motor: Haskell.
- Python: auxiliar para ingesta, limpieza, calibración, análisis estadístico, orquestación y presentación; no puede sustituir silenciosamente la semántica estratégica del motor.

Este documento establece una decisión de gobierno y un contrato de arquitectura. No afirma que el motor esté integrado, compilado, validado o desplegado.

## 2. Decisión normativa

1. **MUST** utilizar Open Game Engine (OGE) como núcleo composicional Haskell para modelar juegos que puedan expresarse correctamente como open games.
2. **MUST NOT** tratar OGE como un solver universal ni atribuirle capacidades que no estén implementadas y probadas en la revisión fijada.
3. **MUST** modelar explícitamente actores, acciones, observaciones, información privada, orden temporal, estados, funciones de utilidad, naturaleza, estrategias, supuestos y concepto de solución.
4. **MUST** seleccionar una familia de juego y un concepto de solución apropiados para cada pregunta institucional. Un modelo no puede reducirse a una matriz bimatriz por conveniencia computacional si con ello pierde secuencia, información, coaliciones o dinámica relevante.
5. **MUST** separar modelo conceptual, parámetros, implementación ejecutable, estrategia evaluada, diagnóstico, interpretación y evidencia.
6. **MUST** permitir resultados adversos para la reforma. No se aceptan matrices de pagos diseñadas para garantizar el resultado político deseado.
7. **MUST** etiquetar como sintéticos los parámetros no calibrados. Los resultados sintéticos no son evidencia empírica, causal, jurídica ni una predicción.
8. **MUST** conservar trazabilidad entre cada juego, el escenario SPEC-003/004, requisitos constitucionales, fuentes, parámetros, código, versión de OGE y reportes.
9. **MUST** documentar toda extensión o solver externo, su dominio de validez, sus supuestos, su licencia y pruebas de conformidad.
10. **MUST NOT** permitir que scripts Python produzcan conclusiones estratégicas distintas de las del modelo Haskell canónico sin declarar un modelo alternativo y justificarlo.

## 3. Justificación y alcance de OGE

OGE implementa teoría de juegos composicional: representa interacciones como componentes que se conectan mediante interfaces de información y utilidad. Sus tipos y operaciones de composición permiten ensamblar decisiones simultáneas y secuenciales, incorporar movimientos de la naturaleza e información bayesiana, y reutilizar componentes parametrizados. El repositorio contiene ejemplos de juegos simultáneos, secuenciales, subastas, juegos bayesianos y modelos Markov/stateful.

OGE es apropiado como núcleo para la construcción modular de juegos institucionales. Sin embargo, el tutorial upstream declara que el foco histórico del motor son los juegos bayesianos, que no es un sistema optimizado para rendimiento y que las capacidades de juegos repetidos estaban en desarrollo. El repositorio contiene ejemplos stateful/Markov y de horizonte finito, pero esto no equivale a certificar un solver general de juegos repetidos de horizonte infinito.

La documentación upstream también describe el análisis como evaluación de estrategias suministradas y comprobación de desviaciones rentables. Por tanto, comprobar que un perfil suministrado satisface el criterio implementado **no equivale** a enumerar todos los equilibrios ni a resolver automáticamente cualquier juego. Cada informe debe declarar qué estrategia se evaluó, qué desviaciones contempla el motor y qué concepto de equilibrio se comprobó.

OGE no debe considerarse, sin extensiones probadas, un solver especializado de:
- juegos cooperativos y valores de coalición (core, Shapley, nucleolus);
- formación endógena y estabilidad de coaliciones;
- juegos de redes y centralidad estratégica;
- dinámica evolutiva y replicator dynamics;
- negociación con axiomas o soluciones de bargaining;
- juegos epistemológicos de orden superior;
- mecanismos con restricciones institucionales complejas y pruebas de compatibilidad de incentivos;
- equilibrio perfecto en subjuegos, secuencial, perfecto bayesiano u otros refinamientos, salvo que la implementación concreta los calcule y verifique.

Estas familias pueden componerse parcialmente en OGE cuando la semántica encaje, pero sus conceptos de solución especializados deben implementarse como módulos Haskell complementarios o integrarse mediante adaptadores auditables. El uso de una composición Open Game no prueba por sí mismo la validez de un refinamiento.

## 4. Arquitectura de referencia

### 4.1 Capas

1. **Dominio institucional (Haskell):** actores, competencias, recursos, observabilidad, acciones, estados, eventos, información, restricciones constitucionales y relaciones.
2. **Modelo estratégico (Haskell + OGE):** componentes atómicos, composición, decisiones, naturaleza, información, funciones de utilidad, transiciones y estrategias.
3. **Solución y análisis (Haskell):** evaluación de perfiles, desviaciones, conceptos de equilibrio admitidos y adaptadores especializados.
4. **Interoperabilidad (JSON versionado):** manifiestos, parámetros, metadatos, resultados, diagnósticos y procedencia. El contrato debe ser versionado y validado con esquema.
5. **Auxiliares Python:** adquisición y limpieza de datos, análisis exploratorio, estimación de parámetros, pruebas estadísticas, ejecución por lotes, visualización y generación de reportes. Python no redefine silenciosamente las reglas de decisión.
6. **Gobierno y evidencia:** revisión teórica, revisión de dominio institucional, revisión de implementación, calibración, sensibilidad, reproducibilidad y aprobación.

### 4.2 Fuente canónica

- La definición ejecutable de cada juego y su semántica estratégica viven en Haskell.
- El manifiesto interoperable declara identidad, versión, familia, actores, fuentes, supuestos, parámetros, motor, concepto de solución y estado de validación.
- Los resultados son artefactos generados; no se editan manualmente.
- Cada ejecución registra commit del modelo, revisión de OGE, versión de GHC/Stack, dependencias, semilla aleatoria cuando aplique, configuración y hash de inputs.
- Los JSON actuales de `harness/SPEC-003/game/models/` son fixtures legados/sintéticos hasta que se migren y validen. No son la fuente canónica de nuevos juegos.

### 4.3 Dependencia upstream y licencia

La revisión upstream inspeccionada es `d3e933e0f1a39432e78f1eaea89799741268e85d`. La adopción deberá fijar un commit inmutable, nunca depender de `master` flotante. Antes de integrar se debe verificar compilación reproducible, compatibilidad con toolchain mantenida, dependencias transitivas, seguridad de cadena de suministro y política de actualización.

Existe una discrepancia que bloquea la adopción hasta resolverla: `open-games-hs.cabal` declara licencia AGPL, mientras el archivo `LICENSE` contiene texto de licencia MIT. El proyecto ANC **MUST** obtener aclaración del titular/mantenedor y registrar una decisión legal documentada antes de copiar, vendorizar, enlazar o distribuir el código. No inferir la licencia aplicable solo a partir de uno de esos archivos.

## 5. Catálogo de familias y política de selección

| Familia / lente | Uso ANC | Tratamiento requerido |
|---|---|---|
| Normal-forma / Nash | Interacción simultánea con acciones discretas | OGE puede componer el juego; comprobar estrategia y desviaciones. Añadir solver de enumeración cuando se requiera conjunto completo de equilibrios. |
| Extensivo / secuencial | Captura gradual, agenda, nombramientos, emergencia | OGE como composición secuencial; documentar información observada y estrategias contingentes. Refinamientos requieren solver y pruebas específicos. |
| Bayesiano / información incompleta | Tipos privados, intención oculta, capacidad desconocida | OGE Bayesian; documentar tipos, prior, señales, información y actualización. |
| Naturaleza / estocástico | Choques, detección, eventos externos | OGE para distribuciones explícitas; registrar soporte, probabilidades y sensibilidad. |
| Stateful / Markov | Continuidad, crisis, transiciones y recuperación | OGE stateful/Markov como prototipo; declarar horizonte, estados, transición y descuento. No presumir soporte general de horizonte infinito. |
| Repetido | Reputación, castigo, cooperación intertemporal | Requiere verificación de horizonte y solución. Los ejemplos finitos no autorizan generalizar a juegos infinitos. |
| Principal–agente / mecanismo | Delegación, supervisión, incentivos de funcionarios | Composición OGE más módulo de restricciones, incentivos y pruebas de compatibilidad. |
| Cooperativo / coaliciones | Colusión, acuerdos, reparto de beneficios | Módulo Haskell específico para función característica, core/estabilidad y negociación. OGE no sustituye esos conceptos. |
| Redes / captura | Nombramientos, contratación, dependencias y alianzas | Modelo de grafo y módulo de juegos de redes; especificar formación de enlaces, información y externalidades. |
| Evolutivo / conductual | Aprendizaje, reciprocidad, adaptación y normas | Módulo dinámico separado; especificar población, regla de actualización, estabilidad y evidencia conductual. |
| Negociación / veto | Bloqueo, formación de mayorías y compromisos | Extensivo/coalicional más solución de negociación y agenda; no equiparar bloqueo con captura. |
| Epistémico / señalización | Opacidad, creencias y conocimiento de segundo orden | Representación de tipos, señales y creencias; declarar qué orden de creencias se modela y qué queda fuera. |

La familia elegida debe responder a la pregunta institucional, no a la facilidad del motor. Se permite modelar un mismo escenario con más de una familia para análisis complementario.

## 6. Contrato mínimo de cada modelo

Todo juego registrado MUST incluir:

- Identidad: `game_id`, versión, escenario(s), responsable y estado.
- Pregunta: hipótesis falsable, decisión institucional que informa y resultados que podrían refutar la hipótesis.
- Ontología: jugadores/coaliciones/naturaleza, competencias, recursos, tipos y relaciones.
- Temporalidad: simultáneo/secuencial/repetido/estado; horizonte y condición terminal.
- Información: qué observa cada actor, qué desconoce, señales, priors y supuestos de conocimiento común.
- Estrategias: conjuntos de acciones y estrategias contingentes completas, no solo acciones aisladas.
- Preferencias: utilidad por actor, dimensiones y justificación; distribución o intervalos cuando no haya estimación.
- Reglas: transiciones, restricciones, orden de movimientos, observabilidad y mecanismos de cumplimiento.
- Solución: concepto exacto, solver, alcance, tolerancias, desviaciones y limitaciones.
- Parámetros: unidades, rango, fuente, fecha, método de estimación y etiqueta `empirical`, `elicited` o `synthetic`.
- Validación: pruebas analíticas, invariantes, sensibilidad, revisión experta y contraste empírico cuando exista.
- Reproducibilidad: versión de OGE, commit, toolchain, dependencias, semilla, inputs y hash.

Un modelo sin especificación de información, estrategia, pagos y concepto de solución no puede marcarse como ejecutable validado.

## 7. Reglas de modelado institucional

1. Los jugadores representan actores con capacidad estratégica real; no agrupar instituciones heterogéneas sin justificarlo.
2. Las preferencias no se reducen a “capturar” o “respetar” salvo que esas acciones sean una abstracción defendida y validada.
3. Diferenciar utilidad política, institucional, fiscal, económica, reputacional y de bienestar cuando cambien las decisiones.
4. Distinguir reglas formales de capacidades efectivas, cumplimiento, observabilidad y costo de desviación.
5. Modelar coaliciones, actores de veto, intermediarios y terceros cuando sean causalmente relevantes.
6. Incorporar acciones legales pero estratégicamente abusivas; no asumir que ilegalidad equivale a captura ni que legalidad equivale a legitimidad.
7. Evitar pagos ordinales presentados como cardinales o comparables entre actores sin una justificación.
8. Incluir escenarios de statu quo, reforma fallida, captura de controles, efectos de segundo orden y recuperación.
9. Documentar equilibrios múltiples, dependencia de trayectoria, sensibilidad y resultados no deseados.
10. No inferir probabilidad de ocurrencia a partir de un equilibrio. Equilibrio es una propiedad del modelo y sus supuestos, no un pronóstico.

## 8. Requisitos de implementación

### 8.1 Haskell y OGE

- Crear paquete ANC separado que dependa de una revisión fijada de OGE; evitar modificar upstream directamente.
- Mantener módulos de dominio ANC fuera del namespace upstream.
- Usar tipos algebraicos para actores, información, acciones, estados, pagos, parámetros y familias.
- Validar distribuciones, dimensiones, identificadores, estrategias y parámetros en límites de entrada.
- Evitar `Double` sin política numérica; documentar tolerancias y usar tipos/unidades donde corresponda.
- Probar cada constructor y operador de composición utilizado.
- Encapsular cualquier uso de `unsafeCoerce` heredado del upstream detrás de límites probados; documentar riesgo y no propagarlo a modelos de dominio.
- Generar salidas estructuradas y diagnósticos legibles, sin depender exclusivamente de texto en consola.
- No confundir diagnósticos de desviación de un perfil con enumeración de equilibrios.

### 8.2 Python auxiliar

Python puede:
- preparar datos y convertirlos a un esquema de entrada validado;
- estimar distribuciones y parámetros con notebooks/scripts reproducibles;
- ejecutar barridos de sensibilidad y Monte Carlo;
- comparar resultados entre solvers y producir visualizaciones;
- consolidar reportes y evidencias.

Python no puede:
- alterar pagos, acciones o reglas durante la ejecución sin crear una nueva versión del modelo;
- reemplazar el solver Haskell y publicar resultados como si fueran del OGE;
- ocultar fallos, descartar equilibrios o seleccionar resultados favorables sin registrar el criterio;
- marcar evidencia sintética como empírica.

## 9. Validación y puertas de aprobación

| Gate | Criterio obligatorio | Evidencia |
|---|---|---|
| G0 — Licencia y dependencia | Discrepancia MIT/AGPL resuelta; commit upstream y toolchain fijados | ADR legal/técnico y lockfile |
| G1 — Build reproducible | Build limpio en CI desde entorno documentado | Log y artefacto de build |
| G2 — Conformidad semántica | Casos de referencia con soluciones analíticas conocidas | Tests unitarios y property-based |
| G3 — Familias | Cada escenario asignado a familia y concepto de solución justificado | Matriz escenario–modelo–solver |
| G4 — Estrategias y soluciones | Perfil, desviaciones y alcance del solver explícitos; equilibrios completos cuando se afirme completitud | Reportes estructurados |
| G5 — Sensibilidad | Variación de pagos, priors, costos, horizonte y capacidad de control | Análisis de robustez |
| G6 — Validez institucional | Revisión por teoría de juegos y especialistas de instituciones/constitucional | Acta de revisión y objeciones |
| G7 — Evidencia | Parámetros calibrados o claramente etiquetados como sintéticos/elicited | Registro de fuentes y métodos |
| G8 — Reproducibilidad | Misma entrada y versión producen resultados reproducibles dentro de tolerancias declaradas | Manifiesto de ejecución y hashes |

No se puede aprobar un gate por el solo hecho de compilar. La compilación es G1 y no sustituye G2–G8.

## 10. Plan de migración

1. **Inventario:** congelar los 12 JSON actuales como fixtures sintéticos legados y documentar sus supuestos.
2. **Integración técnica:** resolver G0; crear paquete Haskell ANC; compilar OGE fijado; añadir smoke tests y ejemplos de referencia.
3. **Vertical slice:** migrar primero un juego simultáneo de referencia y uno secuencial con información observada; comparar resultados con solución analítica independiente.
4. **Escenarios prioritarios:** migrar ST-01 (secuencial/extensivo), ST-02 (principal–agente y votación), ST-03/MX-02 (coaliciones/redes), ST-05 (negociación presupuestaria), ST-06 (información incompleta), ST-08 (veto/negociación) y MX-03 (dinámica/estados).
5. **Extensiones:** implementar módulos de coaliciones, redes, evolución y negociación solo cuando la matriz de cobertura identifique una necesidad y se defina su concepto de solución.
6. **Retiro gradual:** dejar `run_games.py` como comparador legado/auxiliar y retirarlo como fuente de resultados oficiales una vez que los modelos migrados superen gates.
7. **Gobierno continuo:** revisión de cambios de supuestos, pagos, estrategias, solver, OGE y parámetros mediante PR y versionado.

## 11. Matriz de cobertura inicial de escenarios

| Escenario | Familia primaria | Complementos mínimos | Estado |
|---|---|---|---|
| ST-01 | Extensivo/secuencial | veto, compromiso, repetición | Por modelar |
| ST-02 | Principal–agente / votación | señalización, coaliciones | Por modelar |
| ST-03 | Coaliciones / redes | bayesiano, detección | Por modelar |
| ST-04 | Negociación dinámica | contratos incompletos, red | Por modelar |
| ST-05 | Negociación presupuestaria | principal–agente, bienes comunes | Por modelar |
| ST-06 | Bayesiano / señalización | supervisión, riesgo moral | Por modelar |
| ST-07 | Negociación asimétrica | red, repetición | Por modelar |
| ST-08 | Negociación / veto | agenda, extensivo | Por modelar |
| MX-01 | Extensivo compuesto | coalición, disciplina, agenda | Por modelar |
| MX-02 | Coaliciones / redes | bayesiano, principal–agente | Por modelar |
| MX-03 | Extensivo estocástico / stateful | señalización, control de emergencia | Por modelar |
| MX-04 | Dinámico de recuperación | coaliciones, confianza, aprendizaje | Por modelar |
| EXP-01 | Votación / formación de coaliciones | datos electorales | Por diseñar |
| EXP-02 | Redes / coaliciones | datos de contratación y nombramientos | Por diseñar |
| EXP-03 | Juegos fiscales y negociación | modelo macrofiscal independiente | Por diseñar |
| EXP-04 | Máquina de estados / competencias | verificación formal | Por diseñar |
| EXP-05 | Juegos de resiliencia operativa | Markov, contratos, redes | Por diseñar |

La matriz es una hipótesis inicial de asignación, no certificación de cobertura del motor. Debe revisarse al formalizar cada caso.

## 12. Fuentes técnicas de referencia

- OGE upstream: https://github.com/CyberCat-Institute/open-game-engine
- Tutorial: https://github.com/CyberCat-Institute/open-game-engine/blob/master/Tutorial/TUTORIAL.md
- Arquitectura de contratos: https://github.com/CyberCat-Institute/open-game-engine/blob/master/Architecture.md
- Compositional game theory: https://arxiv.org/abs/1603.04641
- Bayesian open games: https://arxiv.org/abs/1910.03656

## 13. Criterio de cumplimiento global

SPEC-005 solo puede pasar a `implemented` cuando exista un paquete Haskell integrado, con OGE fijado y licencia resuelta, escenarios migrados, cobertura de familias justificada, pruebas semánticas y reportes reproducibles. Hasta entonces, el motor Python actual permanece como prototipo sintético legado y SPEC-005 conserva estado `proposed`.
