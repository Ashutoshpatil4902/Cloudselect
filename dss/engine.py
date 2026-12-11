from __future__ import annotations

from dss.costing import estimate_monthly_cost
from dss.data import CERTIFICATION_OPTIONS, CRITERIA, DEFAULT_WEIGHTS
from dss.eligibility import evaluate_eligibility
from dss.ranking import rank_results
from dss.pricing import load_priced_alternatives
from dss.scoring import normalise_weights, score_alternative
from dss.validation import parse_number
from dss.workload import DEFAULT_WORKLOAD_FORM, parse_workload


def parse_inputs(form: dict) -> dict:
    weights = {}
    for key, label in CRITERIA:
        raw = form.get(f"weight_{key}", DEFAULT_WEIGHTS[key])
        weights[key] = parse_number(raw, f"{label} weight")

    budget_raw = str(form.get("max_budget", "")).strip()
    max_budget = parse_number(budget_raw, "Maximum budget") if budget_raw else None
    if max_budget is not None and max_budget <= 0:
        raise ValueError("Maximum budget must be greater than 0, or left blank.")

    required = str(form.get("required_certification", "")).strip()
    if required not in CERTIFICATION_OPTIONS:
        raise ValueError("Choose a supported certification or select None.")
    scenario = str(form.get("scenario", "custom")).strip() or "custom"
    # Legacy engine callers can omit the entire structured workload.
    workload_fields = form
    if not DEFAULT_WORKLOAD_FORM.keys() & form.keys():
        workload_fields = {**DEFAULT_WORKLOAD_FORM, **form}
    return {
        "weights": weights,
        "max_budget": max_budget,
        "required_certification": required or None,
        "scenario": scenario,
        "workload": parse_workload(workload_fields),
    }


def run_decision(form: dict, alternatives: list[dict] | None = None) -> dict:
    inputs = parse_inputs(form)
    weight_fractions = normalise_weights(inputs["weights"])
    rows = alternatives if alternatives is not None else load_priced_alternatives()

    results = []
    for alternative in rows:
        cost = estimate_monthly_cost(inputs["workload"], alternative)
        eligibility = evaluate_eligibility(
            alternative,
            inputs["max_budget"],
            inputs["required_certification"],
            inputs["workload"],
            cost,
        )
        scored = score_alternative(alternative, weight_fractions)
        results.append(
            {
                **alternative,
                "eligible": eligibility["eligible"],
                "cost_estimate": cost,
                "failures": eligibility["failures"],
                "capacity_checks": eligibility["capacity_checks"],
                "unknown_constraints": eligibility["unknown_constraints"],
                "provisional": eligibility["eligible"] is None or bool(alternative.get("catalog_version")),
                "total": scored["total"] if eligibility["eligible"] is not False else None,
                "contributions": scored["contributions"],
            }
        )

    ranked = rank_results(results)
    winner = next((item for item in ranked if item["eligible"] is not False), None)
    return {
        "inputs": inputs,
        "weight_fractions": weight_fractions,
        "results": ranked,
        "winner": winner,
        "assumptions": [
            "All 1-5 ratings are suitability scores: higher always means a better fit.",
            "Weights are treated as percentages and converted to fractions (30% = 0.30).",
            "Documented failures are excluded. Missing evidence leaves the relevant requirement unresolved.",
            "Monthly costs are scoped estimates. Missing inputs stay unknown and known charges cannot confirm affordability.",
            "Scores still use illustrative rubric values. Sourced capacity and component prices are shown separately.",
            "The ranking supports a human decision; it is not a universally best provider.",
        ],
    }
