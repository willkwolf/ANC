# Registro documental histórico SPEC-003

> ADVERTENCIA: registro de fuentes, no replay histórico ni validación causal o jurídica.

- Documentos indexados: **5**.
- Replays ejecutados: **0**.

| Caso | Evento | Verificación | Replay | Limitaciones principales |
|---|---|---|---|---|
| HT-01 | Marco constitucional colombiano de estados de excepción | secondary_source_checked | not_executed | Fuente secundaria de texto constitucional; requiere contraste con el texto oficial consolidado.; No identifica por sí sola una secuencia histórica completa ni prueba que una reforma habría evitado un evento. |
| HT-02 | Autogolpe peruano de 1992 | source_located_full_text_pending | not_executed | La descarga directa falló; no se presenta como fuente primaria plenamente verificada.; No se infieren mecanismos causales ni responsabilidades individuales a partir del snippet. |
| HT-03 | Reforma constitucional húngara de 2011 | source_located_full_text_pending | not_executed | Las fuentes quedaron localizadas pero no se verificó el texto completo.; No se presenta la reforma como prueba automática de captura. |
| HT-04 | Reformas judiciales polacas y estado de derecho | search_snippet_only | not_executed | Solo se dispone de snippets de búsqueda; no se validan afirmaciones específicas del informe.; Requiere lectura primaria y revisión jurídica antes de usarlo como evidencia. |
| HT-05 | Voto de censura constructivo en Alemania | official_source_checked | not_executed | La fuente describe el mecanismo; no demuestra por sí sola salud democrática ni eficacia de una arquitectura alternativa.; No se ejecutó un replay contrafactual. |

## Fuentes

### HT-01 — Marco constitucional colombiano de estados de excepción

El texto consultado contiene disposiciones sobre estados de excepción y límites a medidas extraordinarias; no se evalúa un caso concreto ni su contrafactual.

- [Colombia 1991 (rev. 2015) Constitution](https://www.constituteproject.org/constitution/Colombia_2015) — Constituute Project / Oxford University Press

### HT-02 — Autogolpe peruano de 1992

Se localizó una referencia institucional a un autogolpe el 5 de abril de 1992; el texto primario completo quedó pendiente de verificación en esta ejecución.

- [CIDH, Informe anual 1997, capítulo Perú 11.166](https://www.cidh.oas.org/annualrep/97eng/Peru11166.htm) — Comisión Interamericana de Derechos Humanos / OEA

### HT-03 — Reforma constitucional húngara de 2011

Se localizaron documentos del Parlamento Europeo y de la Comisión de Venecia sobre la adopción de la Ley Fundamental; el texto completo no fue validado en esta ejecución.

- [Estudio del Parlamento Europeo sobre la nueva Constitución húngara](http://www.europarl.europa.eu/sides/getDoc.do?pubRef=-//EP//NONSGML+COMPARL+PE-502.280+01+DOC+PDF+V0//EN) — Parlamento Europeo
- [CDL-AD(2011)016, Opinión sobre la nueva Constitución de Hungría](https://www.venice.coe.int/webforms/documents/default.aspx?pdffile=CDL-AD(2011)016-e) — Comisión de Venecia / Consejo de Europa

### HT-04 — Reformas judiciales polacas y estado de derecho

EUR-Lex identifica el capítulo país del Informe de Estado de Derecho de 2020; el acceso al texto completo fue incompleto en esta ejecución.

- [2020 Rule of Law Report, country chapter on Poland, SWD(2020) 320](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:52020SC0320) — Comisión Europea / EUR-Lex

### HT-05 — Voto de censura constructivo en Alemania

El Bundestag explica que el canciller no puede ser removido por una simple moción y que se requiere una mayoría para elegir a un sucesor, conforme al artículo 67.

- [Die Bundesregierung / Konstruktives Misstrauensvotum](https://www.bundestag.de/parlament/grundgesetz/gg-serie-08-bundesregierung-634548) — Deutscher Bundestag

## Errores

- Ninguno.

## Reproducción

```bash
python3 -B harness/SPEC-003/scripts/run_historical_documents.py
```
