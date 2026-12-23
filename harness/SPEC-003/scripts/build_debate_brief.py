#!/usr/bin/env python3
import json
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
HARNESS_ROOT = SCRIPT_DIR.parent
REPO_ROOT = HARNESS_ROOT.parent.parent
REPORTS_ROOT = HARNESS_ROOT / "reports"
OUTPUT = REPORTS_ROOT / "debate-brief.md"


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def cell(value):
    return str(value).replace("|", "\\|").replace("\n", " ")


def table(headers, rows):
    lines = ["| " + " | ".join(headers) + " |", "|" + "|".join(["---"] * len(headers)) + "|"]
    for row in rows:
        lines.append("| " + " | ".join(cell(item) for item in row) + " |")
    return lines


def main():
    security = load_json(REPORTS_ROOT / "anc" / "security-report.json")
    fiscal = load_json(REPORTS_ROOT / "anc" / "fiscal-report.json")
    historical = load_json(REPORTS_ROOT / "historical" / "summary.json")
    experiments = load_json(REPORTS_ROOT / "experiments" / "summary.json")
    spec004 = load_json(REPO_ROOT / "harness" / "SPEC-004" / "reports" / "summary.json")
    metrics = security["metrics"]
    counters = spec004["counters"]
    criteria = {item["id"]: item["status"] for item in fiscal["criteria"]}
    c1_c4_status = "/".join(dict.fromkeys(criteria[item] for item in ["C1", "C2", "C3", "C4"]))

    lines = [
        "# ANC v0.3 — Documento de debate político y técnico",
        "",
        f"- Estado de la evidencia: `{spec004['status']}`.",
        f"- Documento modelo: `{security['document_id']}`; propuesta v0.3.",
        f"- Alcance: síntesis de capas SYN, HIS, EMP y MOD; no es concepto jurídico ni validación operativa.",
        "",
        "> Este documento ordena el debate. No convierte simulaciones en hechos históricos, no declara captura real, no certifica constitucionalidad y no demuestra recuperación institucional.",
        "",
        "## 1. Qué sí podemos sostener con el pipeline parcial",
        "",
        *table(
            ["Capa", "Insumo disponible", "Uso legítimo", "Límite obligatorio"],
            [
                ["SYN", f"{counters['scenario_runs_executed']} ejecuciones de escenarios y {experiments['synthetic_experiments_executed']} experimentos sintéticos", "Formular hipótesis, detectar inconsistencias y comparar salvaguardas", "No calibra incentivos ni demuestra comportamiento real"],
                ["HIS", f"{historical['cases_executed']} reproducciones históricas modeladas sintéticamente", "Explorar patrones y preparar preguntas para investigación histórica", "Las brechas son casos deliberados, no hallazgos históricos"],
                ["EMP", f"{counters['empirical_datasets_descriptivos']} conjuntos de datos descriptivos versionados", "Contexto reproducible y control de procedencia", "No hay conjuntos de datos de EXP reproducidos ni inferencia causal"],
                ["MOD / decisión", "Modelos formales y lentes cualitativas de teoría de juegos y decisión", "Hacer explícitos supuestos, incentivos y tensiones", "No miden comportamientos psicológicos ni sociales de los ciudadanos"],
            ],
        ),
        "",
        "Los contadores de SPEC-004 son la fuente de esta lectura: "
        f"{counters['synthetic_experiments_executed']} ejecuciones sintéticas, {counters['datasets_reproduced']} conjuntos de datos de EXP reproducidos, "
        f"{counters['formal_models_verified']} modelos formalmente verificados, {counters['empirical_experiments_completed']} experimentos empíricos completados, "
        f"{counters['operational_tests_passed']} pruebas operativas y {counters['legal_reviews_signed']} revisiones jurídicas firmadas.",
        "",
        "## 2. Hallazgos menos triviales y consistentes",
        "",
        f"- El modelo marca **{metrics['ambiguity_count']} de {metrics['rules_total']} reglas** como ambiguas. No son necesariamente defectos: algunas son decisiones de diseño que necesitan un responsable y una regla de desarrollo.",
        f"- Se identifican **{metrics['cross_incentives']} incentivos cruzados**. La hipótesis es que un beneficio de captura puede superar el costo de detección en ciertos escenarios; no es una medición de captura real.",
        f"- En lo fiscal, C1–C4 tienen estado `{c1_c4_status}` y C5 tiene `{criteria['C5']}`. La diferencia importante es que C5 requiere validación adversarial independiente y detección de captura, no solo más simulaciones.",
        f"- Se ejecutaron {historical['cases_executed']} reproducciones históricas sintéticas con brechas deliberadas. Sirven para preguntar si el modelo contempla patrones como normalización de excepciones, captura procedimental o fragmentación; no para afirmar que esos eventos ocurrieron así.",
        "- La independencia no debe confundirse con aislamiento: la autoridad de evaluación necesita información, pero no debe convertirse en autoridad presupuestaria con veto democrático.",
        "- La transparencia no debe confundirse con exposición ilimitada: los expedientes versionados permiten auditoría, pero la seguridad y la protección de datos exigen protocolos específicos.",
        "- La disciplina fiscal no debe confundirse con austeridad automática: las excepciones necesitan causa, duración, evaluación distributiva y senda de retorno.",
        "- Una transferencia territorial no es solo transferencia de dinero: también requiere competencia, recursos, capacidad de ejecución y una transición compatible con el régimen vigente.",
        f"- La memoria institucional es un control, no un trámite documental. El valor `memory_integrity={metrics['memory_integrity']}` del modelo es un supuesto de trabajo, no una medición de archivos reales.",
        "",
        "## 3. Lentes de teoría de juegos y decisión para formular preguntas",
        "",
        "> Estas lentes son hipótesis conceptuales. No son resultados empíricos del pipeline, medidas de psicología individual o colectiva, ni consensos empíricos.",
        "",
        *table(
            ["Lente", "Hipótesis que puede explorarse", "Escenario de referencia", "Pregunta para el debate"],
            [
                ["Principal–agente", "La relación entre quien delega y quien ejecuta puede generar dependencia o captura", "FIS-06, MX-02", "¿Cómo nombrar, financiar y auditar al auditor sin crear dependencia?"],
                ["Acción colectiva", "El beneficio concentrado de capturar puede superar el beneficio difuso de vigilar", "MX-02, FIS-02", "¿Cómo organizar la vigilancia ciudadana con evidencia accesible y protección para quienes participan?"],
                ["Racionalidad limitada", "Reglas excesivamente complejas pueden producir errores; reglas simples pueden volverse rígidas", "FIS-01, artículo S", "¿Qué simplicidad es auditable sin eliminar la capacidad de respuesta a choques?"],
                ["Pensamiento de grupo", "La homogeneidad de los órganos de control puede reducir disenso y detección de errores", "MX-01, FIS-05", "¿Cómo garantizar disenso, revisión externa y deliberación real?"],
                ["Teoría de prospecto", "Las pérdidas visibles pueden pesar más que el mantenimiento diferido o los costos futuros", "FIS-08", "¿Cómo evitar que la inversión visible desplace mantenimiento y costos intergeneracionales?"],
                ["Diseño de mecanismos", "El acceso a información puede mejorar la evaluación sin otorgar veto sobre el presupuesto", "Artículos 343 y U", "¿Qué información necesita el evaluador y qué límite democrático debe conservar?"],
            ],
        ),
        "",
        "### Referencias conceptuales, no evidencia empírica",
        "",
        "- Herbert Simon: racionalidad limitada y toma de decisiones bajo restricciones de información y capacidad.",
        "- Daniel Kahneman y Amos Tversky: teoría del prospecto y asimetría de pérdidas y ganancias.",
        "- Irving Janis: pensamiento de grupo y riesgo de autocensura en equipos homogéneos.",
        "- Mancur Olson: acción colectiva y diferencia entre beneficios concentrados y difusos.",
        "- Literatura de principal–agente y diseño de mecanismos: independencia, información e incentivos.",
        "",
        "## 4. Valores y principios en juego",
        "",
        *table(
            ["Valor o principio", "Tensión que el modelo hace visible", "Pregunta política para las mesas", "Evidencia que no debe darse por sentada"],
            [
                ["Soberanía popular y alternancia", "Investidura y censura pueden facilitar concentración o bloqueo", "¿Cómo garantizar alternancia sin parálisis institucional?", "Mayorías, plazos y reglas de sustitución todavía requieren definición"],
                ["Separación de poderes y control recíproco", "Evaluación independiente puede derivar en veto o en irrelevancia", "¿Qué puede evaluar la autoridad sin convertirla en poder presupuestario?", "Competencias y arbitraje necesitan revisión jurídica y operativa"],
                ["Estado de derecho y debido proceso", "La disciplina de bancada y las excepciones pueden usar el procedimiento para eludir control", "¿Qué garantías impiden captura procedimental?", "Tipicidad, proporcionalidad, defensa e impugnación deben precisarse"],
                ["Independencia de los órganos de control", "Nombramiento y financiación pueden crear dependencia", "¿Quién controla al controlador sin capturarlo?", "Detección independiente de captura no está demostrada"],
                ["Sostenibilidad fiscal y equidad intergeneracional", "Deuda, inversión neta, excepción y mantenimiento compiten entre sí", "¿Cómo proteger servicios esenciales y generaciones futuras?", "Clasificación contable, costo de ciclo de vida y retorno de excepciones requieren verificación"],
                ["Derechos, capacidades y justicia distributiva", "Los ajustes pueden trasladar costos a capacidades esenciales o territorios", "¿Quién evalúa la incidencia y el retorno de las excepciones?", "Evaluación distributiva, territorial e intergeneracional pendiente"],
                ["Autonomía territorial y equidad", "Transferir competencia sin recursos o capacidad puede vaciar la autonomía", "¿Cómo evitar obligaciones sin financiación ni ejecución?", "Concordancia con el Acto Legislativo 03 de 2024 y ley orgánica pendiente"],
                ["Transparencia, memoria y rendición de cuentas", "La trazabilidad puede chocar con seguridad, privacidad o fuentes reservadas", "¿Cómo auditar sin exponer información protegida?", "Protocolos de acceso, protección y corrección aún deben definirse"],
                ["Pluralismo y deliberación", "La mayoría o la cohesión de un grupo puede silenciar disenso", "¿Cómo hacer que el disenso sea parte del control?", "No hay medición empírica de deliberación ni de pensamiento de grupo"],
            ],
        ),
        "",
        "## 5. El quid duro que queda para las mesas de trabajo",
        "",
        *table(
            ["Mesa", "Pregunta que no debe resolver el pipeline", "Producto requerido"],
            [
                ["Jurídica", "¿La arquitectura es viable frente a la Constitución, el procedimiento constituyente, la sustitución constitucional y la transición del SGP?", "Matriz artículo por artículo y concepto escrito y firmado por especialistas, con riesgos y límites de cierre"],
                ["Modelo y operaciones", "¿Los controles resisten ataques independientes y la arquitectura puede recuperarse con dominios reales separados?", "Protocolo FIS ejecutado por un equipo rojo independiente, EXP-04 formal, experimentos empíricos EXP-01–03 y REC-01/EXP-05 operativo"],
                ["Ciudadanía, QA y BA", "¿Qué evidencia necesita el soberano para entender, contradecir y corregir las decisiones?", "Criterios de aceptación públicos, trazabilidad comprensible, revisión participativa y canal de corrección"],
                ["Política", "¿Qué valores tienen prioridad cuando se tensionan estabilidad, independencia, transparencia y equidad?", "Deliberación explícita de compromisos; el pipeline no debe decidir por la ciudadanía"],
            ],
        ),
        "",
        "## 6. Límites de lectura y siguiente paso",
        "",
        "- No se debe concluir captura real, corrupción, constitucionalidad, recuperación real o calibración causal a partir de este documento.",
        "- No se calcula una puntuación universal de resiliencia ni de legitimidad.",
        "- El siguiente producto útil no es cerrar controles por afirmaciones, sino llevar preguntas, supuestos y evidencia requerida a cada mesa.",
        "- El estado global permanece `PARTIAL`; este documento mejora la forma del debate sin cambiar la evidencia subyacente.",
        "",
        "## Fuentes de trazabilidad",
        "",
        "- `harness/SPEC-003/reports/synthetic-report.md`.",
        "- `harness/SPEC-003/reports/historical/summary.json`.",
        "- `harness/SPEC-003/reports/anc/security-report.json` y `fiscal-report.json`.",
        "- `harness/SPEC-004/reports/summary.json` y `report.md`.",
        "",
    ]
    OUTPUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"Documento de debate: {OUTPUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
