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


def unique(values):
    return list(dict.fromkeys(values))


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
    limitations = unique(
        historical.get("limitations", [])
        + games.get("limitations", [])
        + experiments.get("limitations", [])
        + anc.get("limitations", [])
    )
    errors = unique(
        historical.get("errors", [])
        + games.get("errors", [])
        + experiments.get("errors", [])
        + anc.get("errors", [])
        + pipeline_errors
    )

    lines = [
        "# Informe sintético SPEC-003",
        "",
        "> ADVERTENCIA: esta capa contiene datasets, replays, modelos de juego y evaluaciones ANC sintéticos. Los snapshots EMP y las fuentes documentales se publican por separado; ningún resultado de esta capa es evidencia empírica o causal.",
        "",
        "## Resumen estructural",
        "",
        f"- Estado: `{structural.get('status')}`.",
        f"- Casos indexados: {structural.get('cases_indexed')}.",
        f"- Casos preparados: {structural.get('cases_prepared', 0)}.",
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
        f"- Equilibrios calculados: {games.get('equilibria')} (no comparables entre tipos de modelo).",
        "",
        "| Caso | Tipo | Evaluaciones | Equilibrios | Reforma + controles | Sensible a supuestos | Calibración |",
        "|---|---|---:|---:|---|---|---|",
    ])
    for case in games.get("cases", []):
        reform = case.get("reform_controls_equilibrium")
        reform_text = "N/A" if reform is None else ("sí" if reform else "no")
        lines.append(
            f"| {case['case_id']} | {case.get('model_type', 'normal_form')} | {case['evaluations']} | {case['equilibria']} | "
            f"{reform_text} | {'sí' if case.get('assumption_sensitive') else 'no'} | {case.get('calibration_status', 'synthetic_not_calibrated')} |"
        )

    lines.extend([
        "",
        "## Experimentos sintéticos",
        "",
        "| Experimento | Estado | Resumen de métricas |",
        "|---|---|---|",
    ])
    for experiment in experiments.get("experiments", []):
        lines.append(f"| {experiment['id']} | {experiment['status']} | {experiment_summary(experiment['id'], experiment['metrics'])} |")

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

    lines.extend([
        "",
        "## Evidencia externa a esta capa sintética",
        "",
        "- [Snapshots empíricos descriptivos](empirical/report.md): evidencia EMP separada, sin calibración de payoffs.",
        "- [Registro documental histórico](historical/documentary-report.md): fuentes DOC/HIS/LEG; replays no ejecutados.",
        "- [Catálogo reproducible de datasets](datasets/report.md).",
        "",
    ])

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
        "python3 -B harness/SPEC-003/scripts/run_research.py",
        "# Capa sintética solamente:",
        "python3 -B harness/SPEC-003/scripts/run_synthetic.py",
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
        "related_evidence": {
            "empirical_descriptive": "reports/empirical/summary.json",
            "documentary": "reports/historical/documentary-summary.json",
            "dataset_catalog": "reports/datasets/catalog.json",
        },
        "limitations": limitations,
        "errors": errors,
    }
    write_json(REPORTS_ROOT / "synthetic-results.json", aggregated)
    print(f"Informe sintético: {output}")
    print(f"Limitaciones: {len(limitations)}; errores: {len(errors)}.")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
