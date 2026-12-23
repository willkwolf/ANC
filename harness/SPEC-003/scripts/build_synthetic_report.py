#!/usr/bin/env python3
import json
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
HARNESS_ROOT = SCRIPT_DIR.parent
REPORTS_ROOT = HARNESS_ROOT / "reports"


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def optional_json(path):
    try:
        return load_json(path)
    except (OSError, json.JSONDecodeError):
        return {}


def unique(values):
    return list(dict.fromkeys(values))


def cell(value):
    return str(value).replace("|", "\\|").replace("\n", " ")


ANC_METRIC_LABELS = {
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
ANC_STATUS_LABELS = {
    "failures_detected": "Fallas detectadas",
    "no_failures_detected": "Sin fallas detectadas",
}


def experiment_summary(experiment_id, metrics):
    if experiment_id == "EXP-01":
        return f"ENP promedio={metrics.get('average_effective_number_of_parties')}; duración promedio de coalición={metrics.get('average_coalition_duration_years')} años."
    if experiment_id == "EXP-02":
        return f"Cobertura documental={metrics.get('documentary_reconstruction_coverage')}; participación del actor principal={metrics.get('top_actor_share_of_total_weight')}."
    if experiment_id == "EXP-03":
        return f"Deuda máxima={metrics.get('max_debt_to_gdp')}% del PIB; años de choque={metrics.get('shock_years')}."
    if experiment_id == "EXP-04":
        return f"Transiciones inválidas={metrics.get('invalid_transition_count')}; estados sin salida={metrics.get('states_without_exit')}."
    if experiment_id == "EXP-05":
        return f"Detección promedio={metrics.get('average_detection_time')}; recuperación promedio={metrics.get('average_recovery_time')}; integridad de evidencia={metrics.get('average_evidence_integrity')}."
    return "Sin resumen disponible."


def main():
    try:
        structural = load_json(REPORTS_ROOT / "validation-latest.json")
        historical = load_json(REPORTS_ROOT / "historical" / "summary.json")
        games = load_json(REPORTS_ROOT / "games" / "summary.json")
        experiments = load_json(REPORTS_ROOT / "experiments" / "summary.json")
        anc = load_json(REPORTS_ROOT / "anc" / "summary.json")
    except (OSError, json.JSONDecodeError) as error:
        print(f"Error de lectura: {error}", file=sys.stderr)
        return 1

    pipeline_errors_path = REPORTS_ROOT / "synthetic" / "pipeline-errors.json"
    pipeline_errors = load_json(pipeline_errors_path) if pipeline_errors_path.exists() else []
    anc_detail_path = REPORTS_ROOT / "anc" / "security-report.json"
    try:
        anc_detail = load_json(anc_detail_path) if anc_detail_path.exists() and not anc.get("errors") else {}
    except (OSError, json.JSONDecodeError) as error:
        print(f"Error de lectura del detalle ANC: {error}", file=sys.stderr)
        return 1
    fiscal_detail_path = REPORTS_ROOT / "anc" / "fiscal-report.json"
    try:
        fiscal_detail = load_json(fiscal_detail_path) if fiscal_detail_path.exists() and not anc.get("errors") else {}
    except (OSError, json.JSONDecodeError) as error:
        print(f"Error de lectura del detalle fiscal: {error}", file=sys.stderr)
        return 1
    spec004_root = HARNESS_ROOT.parent / "SPEC-004"
    spec004 = optional_json(spec004_root / "reports" / "summary.json")
    spec004_limitations = [
        limitation
        for group in spec004.get("limitations_by_layer", {}).values()
        for limitation in group
    ]
    limitations = unique(
        historical.get("limitations", [])
        + games.get("limitations", [])
        + experiments.get("limitations", [])
        + anc.get("limitations", [])
        + spec004_limitations
    )
    errors = unique(
        historical.get("errors", [])
        + games.get("errors", [])
        + experiments.get("errors", [])
        + anc.get("errors", [])
        + spec004.get("errors", [])
        + pipeline_errors
    )

    lines = [
        "# Informe sintético SPEC-003",
        "",
        "> ADVERTENCIA: los datasets, replays, modelos de juego y evaluaciones ANC de SPEC-003 son sintéticos. SPEC-004 incorpora snapshots EMP descriptivos y escenarios SYN; ningún resultado demuestra causalidad, calibración empírica o validación jurídica.",
        "",
        "## Resumen estructural",
        "",
        f"- Estado: `{structural.get('status')}`.",
        f"- Casos indexados: {structural.get('cases_indexed')}.",
        f"- Casos ejecutados: {structural.get('cases_executed')}.",
        f"- Experimentos empíricos pendientes: {len(structural.get('experiments_pending', []))}.",
        "",
        "## Replays históricos sintéticos",
        "",
        "| Caso | Estado | Brechas sintéticas |",
        "|---|---|---|",
    ]
    for case in historical.get("cases", []):
        lines.append(f"| {case['case_id']} | {case['status']} | {'; '.join(case['gaps']) or 'ninguno'} |")

    lines.extend([
        "",
        "## Modelos de juego sintéticos",
        "",
        f"- Casos: {games.get('cases_executed')}.",
        f"- Evaluaciones: {games.get('evaluations')}.",
        f"- Equilibrios de perfiles proporcionados: {games.get('equilibria')}.",
        "",
        "| Caso | Evaluaciones | Equilibrios | Reforma + controles es equilibrio |",
        "|---|---:|---:|---|",
    ])
    for case in games.get("cases", []):
        lines.append(f"| {case['case_id']} | {case['evaluations']} | {case['equilibria']} | {'sí' if case['reform_controls_equilibrium'] else 'no'} |")

    lines.extend([
        "",
        "## Experimentos y verificación — capa sintética",
        "",
        f"- Ejecuciones sintéticas: {experiments.get('synthetic_experiments_executed', 0)}.",
        f"- Datasets de experimentos reproducidos: {experiments.get('datasets_reproduced', 0)}.",
        f"- Modelos formalmente verificados: {experiments.get('formal_models_verified', 0)}.",
        f"- Experimentos empíricos completados: {experiments.get('empirical_experiments_completed', 0)}.",
        f"- Pruebas operativas superadas: {experiments.get('operational_tests_passed', 0)}.",
        f"- Revisiones jurídicas firmadas: {experiments.get('legal_reviews_signed', 0)}.",
        "",
        "| Experimento | Clase | Tipo | Estado de validación | Estado de ejecución | Resumen de métricas |",
        "|---|---|---|---|---|---|",
    ])
    for experiment in experiments.get("experiments", []):
        lines.append(
            f"| {experiment['id']} | {experiment.get('evidence_class', 'UNKNOWN')} | "
            f"{experiment.get('evidence_type', 'unknown')} | {experiment.get('validation_state', 'UNKNOWN')} | "
            f"{experiment['status']} | {experiment_summary(experiment['id'], experiment['metrics'])} |"
        )

    lines.extend([
        "",
        "## Evaluación de seguridad ANC",
        "",
        "> Resultados sintéticos orientados a lectura jurídica; no prueban captura real.",
        "",
        f"- Estado: {ANC_STATUS_LABELS.get(anc.get('status'), anc.get('status'))}.",
        f"- Fallas detectadas: {anc.get('failures_count', 0)}.",
        f"- Vectores de mejora: {anc.get('improvement_vectors_count', 0)}.",
        "",
        "[Informe ANC detallado](anc/security-report.md).",
        "",
    ])
    anc_metrics = anc.get("metrics", {})
    if anc_metrics:
        lines.extend(["| Indicador | Valor |", "|---|---:|"])
        for key, value in anc_metrics.items():
            lines.append(f"| {ANC_METRIC_LABELS.get(key, key)} | {value} |")
    if anc_detail.get("recommendations"):
        lines.extend([
            "",
            "### Recomendaciones para ingeniería constitucional",
            "",
            "| Hallazgo | Artículo/regla ANC | Problema | Mecanismo causal | Efectos no deseados | Corrección sugerida |",
            "|---|---|---|---|---|---|",
        ])
        for recommendation in anc_detail["recommendations"]:
            lines.append(
                f"| {recommendation['finding']} | {recommendation['article']} | {recommendation['problem']} | "
                f"{recommendation['mechanism']} | {recommendation['effects']} | {recommendation['correction']} |"
            )
        source_recommendations = [recommendation for recommendation in anc_detail["recommendations"] if recommendation.get("source_text")]
        if source_recommendations:
            lines.extend([
                "",
                "#### Texto exacto del input asociado a los hallazgos",
                "",
                "| Hallazgo | Ubicación en el input | Texto exacto del bloque |",
                "|---|---|---|",
            ])
            for recommendation in source_recommendations:
                exact_text = recommendation["source_text"].replace("|", "\\|").replace("\n", " ")
                lines.append(f"| {recommendation['finding']} | {recommendation['source_location']} | {exact_text} |")

    if fiscal_detail.get("criteria"):
        lines.extend([
            "",
            "## Evaluación fiscal ANC-ARQ-004 — capa sintética",
            "",
            "> Esta evaluación distingue controles declarados de validación formal. No equivale a SPEC-004 ni demuestra resistencia real.",
            "",
            f"- Estado: `{fiscal_detail.get('status')}`; validación formal SPEC-004: {'completada' if fiscal_detail.get('formal_spec004_executed') else 'pendiente'}.",
            "",
            "| Criterio | Estado sintético | Controles parciales | Controles faltantes |",
            "|---|---|---|---|",
        ])
        for item in fiscal_detail["criteria"]:
            lines.append(
                f"| {item['id']} — {cell(item['name'])} | {item['status']} | "
                f"{cell(', '.join(item['partial_controls']) or 'ninguno')} | {cell(', '.join(item['missing_controls']) or 'ninguno')} |"
            )
        lines.extend([
            "",
            "| Escenario | Estado sintético | Vulnerabilidad | Salvaguarda |",
            "|---|---|---|---|",
        ])
        for item in fiscal_detail.get("scenarios", []):
            lines.append(f"| {item['id']} | {item['status']} | {cell(item['vulnerability'])} | {cell(item['safeguard'])} |")
        lines.extend(["", "[Informe fiscal detallado](anc/fiscal-report.md).", ""])

    if spec004:
        lines.extend([
            "",
            "## Validación SPEC-004 — evidencia y escenarios",
            "",
            f"- Estado: `{spec004.get('status')}`; meta-tests: {spec004.get('meta_tests_passed', 0)}/{spec004.get('meta_tests_total', 0)}.",
            "- Los snapshots EMP son descriptivos; los escenarios SYN no calibran payoffs ni demuestran causalidad.",
            "- [Informe SPEC-004](../../SPEC-004/reports/report.md) y [salida máquina](../../SPEC-004/reports/machine-output.json).",
            "",
            "| Gate | Estado | Salida |",
            "|---|---|---|",
        ])
        for gate in spec004.get("gates", []):
            lines.append(f"| {gate['gate']} | {gate['status']} | {cell(gate.get('output', ''))} |")
        lines.extend([
            "",
            "| Criterio | Estado sintético | Estado formal | Distinción operativa |",
            "|---|---|---|---|",
        ])
        for item in spec004.get("acceptance_matrix", []):
            lines.append(f"| {item['id']} — {cell(item['name'])} | {item['synthetic_status']} | {item['formal_status']} | {cell(item['operational_distinction'])} |")
        lines.append("")

    lines.extend(["", "## Limitaciones acumuladas", ""])
    lines.extend(f"- {limitation}" for limitation in limitations)
    lines.extend(["", "## Errores de ejecución", ""])
    if errors:
        lines.extend(f"- {error}" for error in errors)
    else:
        lines.append("No se registraron errores de ejecución.")

    lines.extend([
        "",
        "## Reproducción",
        "",
        "```bash",
        "python3 -B harness/SPEC-003/scripts/run_synthetic.py",
        "python3 -B harness/SPEC-003/scripts/run_research.py",
        "python3 -B -m unittest discover -s tests -v",
        "```",
        "",
    ])

    output = REPORTS_ROOT / "synthetic-report.md"
    output.write_text("\n".join(lines), encoding="utf-8")
    aggregated = {
        "synthetic": True,
        "not_empirical": True,
        "structural": structural,
        "historical": historical,
        "games": games,
        "experiments": experiments,
        "anc": anc,
        "anc_report": anc_detail,
        "fiscal_report": fiscal_detail,
        "spec004": spec004,
        "limitations": limitations,
        "errors": errors,
    }
    write_json(REPORTS_ROOT / "synthetic-results.json", aggregated)
    print(f"Informe sintético: {output}")
    print(f"Limitaciones: {len(limitations)}; errores: {len(errors)}.")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
