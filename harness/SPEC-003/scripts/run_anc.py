#!/usr/bin/env python3
import copy
import json
import re
import sys
from pathlib import Path

from fiscal_engine import build_fiscal_markdown, evaluate_fiscal_architecture

SCRIPT_DIR = Path(__file__).resolve().parent
HARNESS_ROOT = SCRIPT_DIR.parent
REPO_ROOT = HARNESS_ROOT.parent.parent
INPUT_PATH = REPO_ROOT / "anc" / "inputs" / "propuesta-anc.md"
REPORTS_DIR = HARNESS_ROOT / "reports" / "anc"


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def load_proposal(path):
    text = path.read_text(encoding="utf-8")
    match = re.search(r"```json\s*(\{.*?\})\s*```", text, re.DOTALL)
    if match:
        proposal = json.loads(match.group(1))
    else:
        try:
            proposal = json.loads(text)
        except json.JSONDecodeError:
            model_path = path.with_name(f"{path.stem}.model.json")
            if not model_path.is_file():
                raise ValueError(
                    f"El documento {path.name} no contiene JSON ni el modelo lateral {model_path.name}."
                )
            proposal = json.loads(model_path.read_text(encoding="utf-8"))
            proposal["model_path"] = model_path.name
    if not isinstance(proposal, dict):
        raise ValueError("La propuesta debe ser un objeto JSON.")
    proposal.setdefault("source_document", path.name)
    required = {"document_id", "organisms", "rules", "dependencies", "modifications"}
    missing = required - proposal.keys()
    if missing:
        raise ValueError(f"Faltan campos en la propuesta: {sorted(missing)}")
    organism_ids = {organism["id"] for organism in proposal["organisms"]}
    rule_ids = [rule["id"] for rule in proposal["rules"]]
    if len(rule_ids) != len(set(rule_ids)):
        raise ValueError("Los identificadores de reglas deben ser únicos.")
    for rule in proposal["rules"]:
        if rule.get("organism") not in organism_ids:
            raise ValueError(f"La regla {rule['id']} referencia un organismo inexistente.")
    proposal.setdefault("incentives", [])
    proposal.setdefault("synthetic", True)
    return proposal


def extract_source_blocks(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    blocks = {}
    section = ""
    index = 0
    while index < len(lines):
        line = lines[index]
        if line.startswith("## "):
            section = line[3:].strip()
        match = re.match(r"^Artículo\s+([A-Z]|\d+)\.\s+(.+)$", line)
        if not match:
            index += 1
            continue
        article_id = match.group(1)
        block_lines = [line]
        end = index + 1
        while end < len(lines):
            next_line = lines[end]
            if not next_line.strip() or next_line.startswith("## ") or re.match(r"^Artículo\s+(?:[A-Z]|\d+)\.", next_line):
                break
            block_lines.append(next_line)
            end += 1
        title = match.group(2).split(". ", 1)[0].rstrip(".")
        blocks[article_id] = {
            "id": article_id,
            "title": title,
            "text": "\n".join(block_lines).strip(),
            "section": section,
            "line": index + 1,
        }
        index = end
    return blocks


def apply_modifications(proposal):
    rules = copy.deepcopy(proposal["rules"])
    rules_by_id = {rule["id"]: rule for rule in rules}
    applied = []
    for modification in proposal.get("modifications", []):
        rule = rules_by_id.get(modification.get("rule_id"))
        if rule is None:
            raise ValueError(f"Modificación referencia una regla inexistente: {modification.get('rule_id')}")
        rule["ambiguity"] = round(max(0.0, rule.get("ambiguity", 0) - modification.get("ambiguity_reduction", 0)), 4)
        reduction = modification.get("single_point_of_failure_reduction", 0)
        rule["single_point_of_failure_reduction"] = rule.get("single_point_of_failure_reduction", 0) + reduction
        if rule["single_point_of_failure_reduction"] >= 1:
            rule["single_point_of_failure"] = False
        rule["memory_improvement"] = rule.get("memory_improvement", 0) + modification.get("memory_improvement", 0)
        applied.append(modification["id"])
    return rules, applied


def find_cycles(graph):
    cycles = set()

    def visit(node, path):
        if node in path:
            cycle = path[path.index(node):]
            cycles.add(tuple(sorted(cycle)))
            return
        for next_node in graph.get(node, []):
            visit(next_node, path + [node])

    for node in graph:
        visit(node, [])
    return [list(cycle) for cycle in sorted(cycles)]


def build_failures(rules, dependencies, incentives, organism_ids):
    failures = []
    graph = {organism_id: [] for organism_id in organism_ids}
    for dependency in dependencies:
        graph[dependency["from"]].append(dependency["to"])
    cycles = find_cycles(graph)

    for rule in rules:
        if rule.get("ambiguity", 0) >= 0.5:
            failures.append({
                "id": f"ambigua_{rule['id']}",
                "type": "regla_ambigua",
                "severity": round(rule["ambiguity"], 4),
                "causal_chain": [f"regla_ambigua:{rule['id']}", "concentracion_de_competencias", "control_eludible", "riesgo_de_captura"],
                "evidence": [rule["id"]],
                "improvement_vector": "precisar competencia, alcance y responsabilidad",
            })
        if rule.get("single_point_of_failure"):
            failures.append({
                "id": f"punto_unico_{rule['id']}",
                "type": "punto_unico_de_fallo",
                "severity": 1 - rule.get("single_point_of_failure_reduction", 0),
                "causal_chain": [f"dependencia_unica:{rule['id']}", "punto_unico_de_fallo", "perdida_de_memoria", "captura_no_detectada"],
                "evidence": [rule["id"]],
                "improvement_vector": "separar administración y custodia; copias independientes",
            })
        if rule.get("memory_required") and rule.get("memory_improvement", 0) < 0.5 and rule.get("organism") != "memoria":
            failures.append({
                "id": f"memoria_{rule['id']}",
                "type": "memoria_insuficiente",
                "severity": round(0.5 - rule.get("memory_improvement", 0), 4),
                "causal_chain": [f"memoria_insuficiente:{rule['id']}", "matriz_de_payoffs_desactualizada", "decision_con_informacion_obsoleta", "captura_no_detectada"],
                "evidence": [rule["id"]],
                "improvement_vector": "garantizar memoria, copias y actualización de payoffs",
            })

    for cycle in cycles:
        failures.append({
            "id": f"circular_{'_'.join(cycle)}",
            "type": "dependencia_circular",
            "severity": 1.0,
            "causal_chain": [f"dependencia_circular:{' <-> '.join(cycle)}", "control_reciproco_sin_salida", "bloqueo_de_fiscalizacion"],
            "evidence": cycle,
            "improvement_vector": "establecer autoridad independiente de revisión",
        })

    for incentive in incentives:
        if incentive.get("capture_payoff", 0) > incentive.get("detection_cost", 0):
            failures.append({
                "id": f"incentivo_{incentive['actor']}_{incentive['rule_id']}",
                "type": "incentivo_cruzado",
                "severity": round(incentive["capture_payoff"] - incentive["detection_cost"], 4),
                "causal_chain": [f"incentivo_cruzado:{incentive['actor']}:{incentive['rule_id']}", "payoff_de_captura_superior_al_costo_de_deteccion", "coalicion_de_captura"],
                "evidence": [incentive["rule_id"], incentive["actor"]],
                "improvement_vector": "alinear incentivos y aumentar el costo de detección",
            })
    return failures, cycles


def compute_metrics(rules, failures, incentives):
    total = len(rules)
    ambiguity_count = sum(rule.get("ambiguity", 0) >= 0.5 for rule in rules)
    single_points = sum(bool(rule.get("single_point_of_failure")) for rule in rules)
    circular_count = sum(failure["type"] == "dependencia_circular" for failure in failures)
    cross_incentives = sum(failure["type"] == "incentivo_cruzado" for failure in failures)
    memory_gaps = sum(failure["type"] == "memoria_insuficiente" for failure in failures)
    controlled = [rule for rule in rules if rule.get("competency") in {"control", "revision", "auditoria", "evaluacion_fiscal"}]
    detection_coverage = round(sum(1 - rule.get("ambiguity", 0) for rule in controlled) / total, 4) if total else 0
    memory_integrity = round(1 - memory_gaps / total, 4) if total else 0
    ambiguity_factor = sum(rule.get("ambiguity", 0) for rule in rules) / total if total else 0
    incentive_factor = max(
        [incentive.get("capture_payoff", 0) - incentive.get("detection_cost", 0) for incentive in incentives] or [0]
    )
    capture_risk = min(
        1,
        0.35 * ambiguity_factor
        + 0.25 * (single_points / total if total else 0)
        + 0.20 * (1 if circular_count else 0)
        + 0.10 * max(0, incentive_factor)
        + 0.10 * (memory_gaps / total if total else 0),
    )
    return {
        "rules_total": total,
        "ambiguity_count": ambiguity_count,
        "single_points_of_failure": single_points,
        "circular_dependencies": circular_count,
        "cross_incentives": cross_incentives,
        "memory_gaps": memory_gaps,
        "detection_coverage": detection_coverage,
        "control_coverage": round(len(controlled) / total, 4) if total else 0,
        "memory_integrity": memory_integrity,
        "capture_risk_score": round(capture_risk, 4),
        "failures_count": len(failures),
    }


def simulate_sequence(metrics):
    risk = metrics["capture_risk_score"]
    contained = metrics["detection_coverage"] >= 0.6 and metrics["memory_integrity"] >= 0.6 and metrics["circular_dependencies"] == 0
    return [
        {"step": 1, "event": "concentracion_de_competencias", "capture_progress": round(risk * 0.25, 4), "contained": False},
        {"step": 2, "event": "control_eludible", "capture_progress": round(risk * 0.50, 4), "contained": False},
        {"step": 3, "event": "ataque_a_memoria", "capture_progress": round(risk * 0.75, 4), "contained": False},
        {"step": 4, "event": "deteccion_y_contencion", "capture_progress": risk, "contained": contained},
    ]


def build_vectors(failures):
    vectors = {}
    for failure in failures:
        vector = failure["improvement_vector"]
        vectors.setdefault(vector, {"vector": vector, "addresses": [], "expected_effect": "reducir el riesgo de captura asociado a la falla"})
        vectors[vector]["addresses"].append(failure["id"])
    return list(vectors.values())


def natural_label(value):
    labels = {
        "concentracion_de_competencias": "concentración de competencias",
        "control_eludible": "control eludible",
        "riesgo_de_captura": "riesgo de captura",
        "matriz_de_payoffs_desactualizada": "matriz de payoffs desactualizada",
        "decision_con_informacion_obsoleta": "decisión con información obsoleta",
        "captura_no_detectada": "captura no detectada",
        "punto_unico_de_fallo": "punto único de fallo",
        "perdida_de_memoria": "pérdida de memoria",
        "payoff_de_captura_superior_al_costo_de_deteccion": "payoff de captura superior al costo de detección",
        "coalicion_de_captura": "coalición de captura",
        "control_reciproco_sin_salida": "control recíproco sin salida",
        "bloqueo_de_fiscalizacion": "bloqueo de fiscalización",
        "ataque_a_memoria": "ataque a la memoria institucional",
        "deteccion_y_contencion": "detección y contención",
    }
    return labels.get(value, value.replace("_", " "))


def build_recommendations(proposal, rules, failures):
    rules_by_id = {rule["id"]: rule for rule in rules}
    organism_ids = {organism["id"] for organism in proposal["organisms"]}
    independent_reviewer = "Corte Constitucional" if "corte" in organism_ids else "un organismo independiente existente"
    finding_labels = {
        "regla_ambigua": "Regla ambigua",
        "memoria_insuficiente": "Memoria institucional insuficiente",
        "punto_unico_de_fallo": "Dependencia única",
        "dependencia_circular": "Dependencia circular",
        "incentivo_cruzado": "Incentivo a la captura",
    }
    actor_labels = {
        "mayoria": "la mayoría",
        "ejecutivo": "el Ejecutivo",
        "coalicion": "la coalición",
        "proveedor": "el proveedor",
    }
    recommendations = []
    for failure in failures:
        failure_type = failure["type"]
        evidence = failure["evidence"]
        rule_id = evidence[0] if evidence and evidence[0] in rules_by_id else None
        rule = rules_by_id.get(rule_id)
        source = rule.get("source") if rule else None
        narrative = (rule or {}).get("narrative", {}).get(failure_type, {})
        natural_mechanism = " → ".join(natural_label(item) for item in failure["causal_chain"][1:])
        natural_effect = natural_label(failure["causal_chain"][-1])
        if failure_type == "dependencia_circular":
            article = " / ".join(evidence) + " (dependencias)"
            finding = "Dependencia circular entre instituciones"
            problem = f"Las instituciones {', '.join(evidence)} se necesitan mutuamente para controlarse."
            mechanism = natural_mechanism
            effects = natural_effect
            correction = f"Elimine una de las dependencias recíprocas y asigne la revisión a {independent_reviewer} para recuperar una salida independiente."
            json_field = "dependencies[]"
        else:
            if rule is None:
                rule_id = evidence[0] if evidence else "desconocida"
                article = rule_id
            else:
                if source:
                    article = f"Artículo {source['id']}. {source['title']}"
                else:
                    article = f"{rule['id']} — {rule.get('name', rule['id'])}"
            actor = evidence[1] if failure_type == "incentivo_cruzado" and len(evidence) > 1 else None
            actor_label = actor_labels.get(actor, actor) if actor else None
            actor_phrase = f"de {actor_label}".replace("de el ", "del ") if actor_label else ""
            if actor_phrase:
                article = f"{article} — incentivo {actor_phrase}"
            finding = narrative.get("finding", finding_labels.get(failure_type, failure_type))
            problem = narrative.get("problem")
            mechanism = narrative.get("mechanism", natural_mechanism)
            effects = narrative.get("effects", natural_effect)
            correction = narrative.get("correction")
            if failure_type == "incentivo_cruzado":
                json_field = f"incentives[actor={actor},rule_id={rule_id}].detection_cost"
                if not correction:
                    correction = f"Revise el artículo {rule_id} y el incentivo {actor_phrase}: fortalezca la detección independiente para que el beneficio de captura no supere el costo de ser detectado."
            elif failure_type == "regla_ambigua":
                json_field = f"rules[{rule_id}].ambiguity / modifications[rule_id={rule_id}].ambiguity_reduction"
                if not correction:
                    correction = f"Revise el artículo {rule_id}: precise competencia, alcance y responsabilidad para eliminar la ambigüedad."
            elif failure_type == "punto_unico_de_fallo":
                reduction = rule.get("single_point_of_failure_reduction", 0) if rule else 0
                json_field = f"rules[{rule_id}].single_point_of_failure / modifications[rule_id={rule_id}].single_point_of_failure_reduction"
                if not correction:
                    correction = f"Revise el artículo {rule_id}: separe administración y custodia e implemente copias independientes. El ajuste actual de {reduction} solo reduce la severidad; para eliminar el punto único se necesita una alternativa operativa real."
            elif failure_type == "memoria_insuficiente":
                json_field = f"modifications[rule_id={rule_id}].memory_improvement"
                if not correction:
                    correction = f"Revise el artículo {rule_id}: agregue trazabilidad versionada y copias de evidencia para cerrar la brecha de memoria."
            else:
                json_field = "revisar el modelo de la propuesta"
                if not correction:
                    correction = failure["improvement_vector"]
            if not problem:
                problem = f"El artículo {rule_id} presenta una debilidad de tipo {finding_labels.get(failure_type, failure_type)}."
        recommendations.append({
            "failure_id": failure["id"],
            "finding": finding,
            "article": article,
            "problem": problem,
            "mechanism": mechanism,
            "effects": effects,
            "correction": correction,
            "json_field": json_field,
            "source": source,
            "source_text": source["text"] if source else "",
            "source_location": f"{source['section']}, línea {source['line']}" if source else "",
            "improvement_vector": failure["improvement_vector"],
        })
    return recommendations


def build_markdown(report):
    metrics = report["metrics"]
    metric_labels = {
        "rules_total": "Reglas evaluadas",
        "ambiguity_count": "Reglas ambiguas",
        "single_points_of_failure": "Puntos únicos de fallo",
        "circular_dependencies": "Dependencias circulares",
        "cross_incentives": "Incentivos cruzados",
        "memory_gaps": "Brechas de memoria",
        "detection_coverage": "Cobertura de detección",
        "control_coverage": "Cobertura de control",
        "memory_integrity": "Integridad de la memoria",
        "capture_risk_score": "Riesgo de captura en el modelo",
        "failures_count": "Fallas detectadas",
    }
    status_labels = {
        "failures_detected": "Fallas detectadas",
        "no_failures_detected": "Sin fallas detectadas",
    }
    recommendations = report.get("recommendations", [])
    lines = [
        "# Informe de seguridad ANC",
        "",
        f"- Documento: `{report['document_id']}`.",
        f"- Input: `{report.get('input', {}).get('source_document', 'propuesta-anc.md')}`.",
        f"- Evaluación fiscal ANC-ARQ-004: [informe sintético](fiscal-report.md); validación formal SPEC-004 {'completada' if report['fiscal_assessment']['formal_spec004_executed'] else 'pendiente'}.",
        f"- Tipo de insumo: {'sintético' if report['synthetic'] else 'documento de revisión'}.",
        f"- Estado: {status_labels.get(report['status'], report['status'])}.",
        "",
        "> Informe orientado a lectura jurídica. El detalle técnico se conserva en `security-report.json`.",
        "",
        "## Métricas",
        "",
        "| Indicador | Valor |",
        "|---|---:|",
    ]
    for key, value in metrics.items():
        lines.append(f"| {metric_labels.get(key, key)} | {value} |")
    lines.extend([
        "",
        "## Recomendaciones para ingeniería constitucional",
        "",
        "| Hallazgo | Artículo/regla ANC | Problema | Mecanismo causal | Efectos no deseados | Corrección sugerida |",
        "|---|---|---|---|---|---|",
    ])
    for recommendation in recommendations:
        lines.append(
            f"| {recommendation['finding']} | {recommendation['article']} | {recommendation['problem']} | "
            f"{recommendation['mechanism']} | {recommendation['effects']} | {recommendation['correction']} |"
        )
    source_recommendations = [recommendation for recommendation in recommendations if recommendation.get("source_text")]
    if source_recommendations:
        lines.extend([
            "",
            "## Texto exacto del input asociado a los hallazgos",
            "",
            "| Hallazgo | Ubicación en el input | Texto exacto del bloque |",
            "|---|---|---|",
        ])
        for recommendation in source_recommendations:
            exact_text = recommendation["source_text"].replace("|", "\\|").replace("\n", " ")
            lines.append(f"| {recommendation['finding']} | {recommendation['source_location']} | {exact_text} |")
    lines.extend([
        "",
        "## Vectores de mejora",
        "",
        "| Vector | Hallazgos abordados | Efecto esperado |",
        "|---|---|---|",
    ])
    for vector in report["improvement_vectors"]:
        addresses = [
            recommendation["finding"]
            for recommendation in recommendations
            if recommendation["failure_id"] in vector["addresses"]
        ]
        lines.append(f"| {vector['vector']} | {', '.join(addresses)} | {vector['expected_effect']} |")
    lines.extend([
        "",
        "## Secuencia de estrés",
        "",
        "| Paso | Evento | Avance de captura | Contenida |",
        "|---:|---|---:|---|",
    ])
    for event in report["sequence"]:
        lines.append(f"| {event['step']} | {natural_label(event['event'])} | {event['capture_progress']} | {'sí' if event['contained'] else 'no'} |")
    lines.extend(["", "## Limitaciones", ""])
    lines.extend(f"- {limitation}" for limitation in report["limitations"])
    lines.append("")
    return "\n".join(lines)


def main():
    errors = []
    try:
        proposal = load_proposal(INPUT_PATH)
        source_blocks = extract_source_blocks(INPUT_PATH)
        for rule in proposal["rules"]:
            source = source_blocks.get(rule["id"])
            if source:
                rule["source"] = source
        rules, applied_modifications = apply_modifications(proposal)
        organism_ids = {organism["id"] for organism in proposal["organisms"]}
        failures, cycles = build_failures(rules, proposal["dependencies"], proposal["incentives"], organism_ids)
        metrics = compute_metrics(rules, failures, proposal["incentives"])
        vectors = build_vectors(failures)
        recommendations = build_recommendations(proposal, rules, failures)
        fiscal_assessment = evaluate_fiscal_architecture(proposal)
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
        errors.append(f"{type(error).__name__}: {error}")
        write_json(REPORTS_DIR / "summary.json", {"synthetic": True, "not_empirical": True, "errors": errors, "limitations": []})
        print(errors[0], file=sys.stderr)
        return 1

    report = {
        "document_id": proposal["document_id"],
        "synthetic": proposal["synthetic"],
        "not_empirical": True,
        "status": "failures_detected" if failures else "no_failures_detected",
        "input": {
            "source_document": proposal.get("source_document", INPUT_PATH.name),
            "model": proposal.get("model_path", "bloque JSON embebido"),
            "organisms": len(proposal["organisms"]),
            "rules": len(rules),
            "dependencies": len(proposal["dependencies"]),
            "modifications_applied": applied_modifications,
            "incentives": len(proposal["incentives"]),
        },
        "metrics": metrics,
        "sequence": simulate_sequence(metrics),
        "failures": failures,
        "improvement_vectors": vectors,
        "recommendations": recommendations,
        "fiscal_assessment": fiscal_assessment,
        "limitations": [
            "Evaluación basada en un documento sintético; no constituye evidencia empírica de captura real.",
            "El modelo secuencial es una aproximación defensiva y no modela operaciones de Estados reales.",
            "Los vectores de mejora son exploraciones, no recomendaciones jurídicas definitivas.",
            *proposal.get("model_assumptions", []),
        ],
    }
    write_json(REPORTS_DIR / "security-report.json", report)
    (REPORTS_DIR / "security-report.md").write_text(build_markdown(report), encoding="utf-8")
    write_json(REPORTS_DIR / "fiscal-report.json", fiscal_assessment)
    (REPORTS_DIR / "fiscal-report.md").write_text(build_fiscal_markdown(fiscal_assessment), encoding="utf-8")
    summary = {
        "document_id": proposal["document_id"],
        "synthetic": True,
        "not_empirical": True,
        "status": report["status"],
        "metrics": metrics,
        "failures_count": len(failures),
        "improvement_vectors_count": len(vectors),
        "recommendations_count": len(recommendations),
        "fiscal_status": fiscal_assessment["status"],
        "fiscal_criteria_passed_synthetic": fiscal_assessment.get("summary", {}).get("criteria_passed_synthetic", 0),
        "fiscal_scenarios_executed": fiscal_assessment.get("summary", {}).get("scenarios_total", 0),
        "fiscal_scenarios_passed_synthetic": fiscal_assessment.get("summary", {}).get("scenarios_passed_synthetic", 0),
        "fiscal_formal_spec004_executed": fiscal_assessment["formal_spec004_executed"],
        "limitations": report["limitations"] + fiscal_assessment.get("limitations", []),
        "errors": errors,
    }
    write_json(REPORTS_DIR / "summary.json", summary)
    print(f"ANC: {len(failures)} fallas; {len(vectors)} vectores; riesgo de captura={metrics['capture_risk_score']}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
