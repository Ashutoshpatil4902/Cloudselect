from __future__ import annotations

import os

from flask import Flask, Response, redirect, render_template, request, url_for

from dss.catalog import load_catalog, load_evidence_alternatives
from dss.data import CERTIFICATION_OPTIONS, CRITERIA, DEFAULT_WEIGHTS
from dss.engine import run_decision
from dss.export import canonical_json, digest, evaluation_record, matches_digest, snapshot_files
from dss.scenarios import ALL_SCENARIOS, SCENARIOS, WORKLOAD_SCENARIOS, run_all_scenarios
from dss.cost_sensitivity import allowance_study, candidate_set_study
from dss.pricing import load_priced_alternatives
from dss.screening import load_judgement, screen
from dss.screening_export import screening_bundle
from dss.scoring import WEIGHT_TOTAL, WEIGHT_TOTAL_TOLERANCE
from dss.workload import DEFAULT_WORKLOAD_FORM, ESTIMATION_MONTH_HOURS, UNIT_BYTES, WORKLOAD_FIELDS


app = Flask(__name__)
app.secret_key = os.environ.get("CLOUDSELECT_SECRET_KEY") or None


def form_from_request() -> dict:
    is_post = request.method == "POST"
    fields = request.form if is_post else request.args
    form = {
        "max_budget": fields.get("max_budget", "" if is_post else "65"),
        "required_certification": fields.get("required_certification", ""),
        "workload_notes": fields.get("workload_notes", "") if is_post else "",
        "scenario": fields.get("scenario", "custom"),
    }
    has_workload = is_post or any(key in fields for key in DEFAULT_WORKLOAD_FORM)
    for key, default in DEFAULT_WORKLOAD_FORM.items():
        form[key] = fields.get(key, "") if has_workload else default
    for key, _ in CRITERIA:
        form[f"weight_{key}"] = fields.get(f"weight_{key}", str(DEFAULT_WEIGHTS[key]))
    return form


@app.context_processor
def inject_globals():
    return {
        "criteria": CRITERIA,
        "workload_fields": WORKLOAD_FIELDS,
        "workload_units": UNIT_BYTES.keys(),
        "estimation_month_hours": ESTIMATION_MONTH_HOURS,
        "default_weights": DEFAULT_WEIGHTS,
        "certification_options": CERTIFICATION_OPTIONS,
        "weight_total": WEIGHT_TOTAL,
        "weight_total_tolerance": WEIGHT_TOTAL_TOLERANCE,
        "active_page": request.endpoint,
    }


def render_requirements(form: dict, error: str | None = None, status: int = 200):
    return (
        render_template("index.html", form=form, scenarios=ALL_SCENARIOS, error=error),
        status,
    )


@app.route("/", methods=["GET", "POST"])
def home():
    return render_requirements(form_from_request())


@app.route("/compare")
def compare():
    catalog = load_catalog()
    return render_template("compare.html", catalog=catalog, alternatives=load_evidence_alternatives(catalog))


@app.route("/results", methods=["GET", "POST"])
def results():
    form = form_from_request()
    try:
        catalog, book, fingerprints = snapshot_files()
        alternatives = load_priced_alternatives(catalog, book)
        decision = run_decision(form, alternatives)
    except ValueError as error:
        # Re-render the form with the user's input intact instead of losing it.
        return render_requirements(form, error=str(error), status=400)
    return render_results(form, alternatives, decision, fingerprints, catalog)


@app.post("/evaluation/export")
def export_evaluation():
    return download_record("evaluation")


@app.post("/screening/export")
def export_screening():
    return download_record("screening")


def download_record(kind):
    form = form_from_request()
    form.pop("workload_notes")
    form.pop("scenario")
    try:
        catalog, book, fingerprints = snapshot_files()
        alternatives = load_priced_alternatives(catalog, book)
        decision = run_decision(form, alternatives)
        record = evaluation_record(decision, fingerprints=fingerprints)
        if kind == "screening":
            _, _, record = screening_bundle(catalog, decision, record, allowance_study(form, alternatives, decision))
            if record is None:
                raise ValueError("No matching screening judgments.")
        content = canonical_json(record)
    except ValueError:
        return Response("Invalid evaluation inputs. Check the workload and weights.", status=400,
                        mimetype="text/plain", headers={"Cache-Control": "no-store"})
    expected = request.form.get(f"{kind}_digest")
    if (kind == "screening" or expected is not None) and not matches_digest(expected or "", content):
        return render_template("export_conflict.html", form=form), 409, {"Cache-Control": "no-store"}
    return Response(content, mimetype="application/json", headers={
        "Content-Disposition": f'attachment; filename="cloudselect-{kind}-v1.json"',
        "Cache-Control": "no-store",
        "X-Content-Type-Options": "nosniff",
    })


@app.route("/scenario/<key>")
def scenario(key: str):
    spec = ALL_SCENARIOS.get(key.upper())
    if not spec:
        return redirect(url_for("evaluation"))
    catalog, book, fingerprints = snapshot_files()
    alternatives = load_priced_alternatives(catalog, book)
    form = spec["form"]
    return render_results(form, alternatives, run_decision(form, alternatives), fingerprints, catalog, spec)


def screening_for(decision: dict) -> dict | None:
    catalog = load_catalog()
    judgement = load_judgement({item["id"]: item["provider"] for item in catalog["alternatives"]})
    return screen(decision, judgement)


def render_results(form, alternatives, decision, fingerprints, catalog, scenario_meta=None):
    record = evaluation_record(decision, fingerprints=fingerprints)
    allowances = allowance_study(form, alternatives, decision)
    current, exhausted, companion = screening_bundle(catalog, decision, record, allowances)
    return render_template(
        "results.html", form=form, decision=decision, scenario_meta=scenario_meta,
        sensitivity=record["sensitivity"], evaluation_digest=digest(canonical_json(record)),
        screening=current, screening_exhausted=exhausted,
        screening_digest=digest(canonical_json(companion)) if companion else None,
        candidate_sets=candidate_set_study(decision),
        allowances=allowances,
    )


@app.route("/evaluation")
def evaluation():
    scenarios = [{**item, "screening": screening_for(item["decision"])} for item in run_all_scenarios(WORKLOAD_SCENARIOS)]
    return render_template("evaluation.html", scenarios=scenarios, historical=run_all_scenarios(SCENARIOS))


@app.errorhandler(404)
def not_found(_error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(
        host=os.environ.get("HOST", "127.0.0.1"),
        port=int(os.environ.get("PORT", "5000")),
        debug=os.environ.get("FLASK_DEBUG", "0") == "1",
    )
