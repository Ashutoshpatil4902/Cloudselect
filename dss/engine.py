from __future__ import annotations

from dss.costing import estimate_monthly_cost
from dss.data import CERTIFICATION_OPTIONS, CRITERIA, DEFAULT_WEIGHTS, load_illustrative_alternatives
from dss.eligibility import evaluate_eligibility
from dss.mcda import cost_ratings, score_evidence
from dss.ranking import rank_evidence, rank_results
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


def run_decision(form: dict, alternatives: list[dict] | None = None, *, mode: str = "evidence") -> dict:
    if mode not in {"evidence", "illustrative"}:
        raise ValueError("Unsupported decision mode.")
    inputs = parse_inputs(form)
    weights = normalise_weights(inputs["weights"])
    if alternatives is None:
        alternatives = load_illustrative_alternatives() if mode == "illustrative" else load_priced_alternatives()

    results = []
    for alternative in alternatives:
        cost = estimate_monthly_cost(inputs["workload"], alternative)
        eligibility = evaluate_eligibility(
            alternative, inputs["max_budget"], inputs["required_certification"], inputs["workload"], cost,
            allow_illustrative=mode == "illustrative",
        )
        results.append({**alternative, **eligibility, "cost_estimate": cost})

    if mode == "illustrative":
        for item in results:
            scored = score_alternative(item, {key: float(weight) for key, weight in weights.items()})
            item.update(scored)
            if item["eligible"] is False:
                item["total"] = None
            item["provisional"] = True
        ranked = rank_results(results)
        top = next((item for item in ranked if item["eligible"] is not False), None)
        return {
            "inputs": inputs, "weight_fractions": weights, "results": ranked, "mode": mode,
            "outcome": "illustrative" if top else "excluded", "winner": top, "recommendations": [],
        }

    costs = cost_ratings(results)
    for item in results:
        item.update(score_evidence(item, weights, inputs["workload"], costs))
        if item["eligible"] is False:
            item["status"] = "excluded"
        elif item["eligible"] is True and item["total"] is not None:
            item["status"] = "confirmed"
        else:
            item["status"] = "provisional"
            item["provisional_reasons"] = [
                *item["unknown_constraints"],
                *(["Capacity evidence is incomplete."] if any(
                    check["status"] != "met" or check["evidence"] != "verified" for check in item["capacity_checks"]
                ) else []),
                *(["One or more positively weighted criteria lack sufficient evidence."] if item["total"] is None else []),
            ]
        if item["status"] != "confirmed":
            # Keep criterion-level facts, but do not expose a decision score for unranked rows.
            item["total"] = item["total_display"] = None

    ranked = rank_evidence(results)
    recommendations = [item for item in ranked if item["rank"] == 1]
    if len(recommendations) == 1:
        outcome = "confirmed"
    elif recommendations:
        outcome = "tie"
    elif any(item["status"] == "provisional" for item in ranked):
        outcome = "provisional"
    else:
        outcome = "excluded"
    return {
        "inputs": inputs,
        "weight_fractions": weights,
        "results": ranked,
        "mode": mode,
        "outcome": outcome,
        "winner": recommendations[0] if outcome == "confirmed" else None,
        "recommendations": recommendations,
        "assumptions": [
            "Accepted weights are divided by their actual total. Exact fractions are used for ranking.",
            "Only confirmed eligibility and evidence for every positively weighted criterion support a ranked recommendation.",
            "A single complete cost estimate cannot establish comparative cost utility. Partial costs cannot confirm affordability.",
            "Criterion contributions are displayed to two decimals. For ranked rows, fractional hundredths are distributed so the displayed contributions add to the displayed total.",
        ],
    }
