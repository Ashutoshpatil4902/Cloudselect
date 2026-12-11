"""Separate candidate-set and bounded billing comparisons."""

from copy import deepcopy
from fractions import Fraction

from dss.engine import run_decision
from dss.mcda import comparable_costs, cost_ratings
from dss.sensitivity import decision_snapshot


def fixed_anchor_ratings(costs: dict) -> dict:
    """Comparison-only utility with fixed USD 0 and USD 100 endpoints."""
    if len(costs) < 2:
        return {}
    return {key: 5 - 4 * min(Fraction(total) / 100, 1) for key, total in costs.items()}


def candidate_set_study(decision: dict) -> list[dict]:
    results = decision["results"]
    comparable = comparable_costs(results)
    if len(comparable) < 2:
        return []
    variants = [None, *sorted(comparable)]
    output = []
    baseline = {key: entry["rating"] for key, entry in cost_ratings(results).items()}
    for removed in variants:
        subset = [item for item in results if item["id"] != removed]
        amounts = comparable_costs(subset)
        relative = {key: entry["rating"] for key, entry in cost_ratings(subset).items()}
        fixed = fixed_anchor_ratings(amounts)
        output.append({
            "removed": next((item["name"] for item in results if item["id"] == removed), None),
            "anchors": (min(amounts.values()), max(amounts.values())) if relative else None,
            "ratings": [
                {"name": item["name"], "amount": amounts[item["id"]], "relative": relative.get(item["id"]),
                 "fixed": fixed.get(item["id"]), "changed": relative.get(item["id"]) != baseline[item["id"]]}
                for item in subset if item["id"] in amounts
            ],
            "relative_outcome": decision_snapshot(subset, decision["weight_fractions"], relative)["label"],
            "fixed_outcome": decision_snapshot(subset, decision["weight_fractions"], fixed)["label"],
        })
    return output


def allowance_study(form: dict, alternatives: list[dict], baseline: dict) -> list[dict]:
    """Compare documented full remaining allowances with exhausted allowances.

    Paid tiers, other cost assumptions and evidence are held fixed. This is a
    bound on the allowance effect within the modeled tier state, not invoices.
    """
    if not baseline["inputs"]["workload"].outbound_traffic:
        return []
    eligible = [
        item for item in alternatives
        if item.get("pricing_profile")
        and Fraction(item["pricing_profile"]["egress"]["allowance"]) > 0
        and item["pricing_profile"]["egress"]["allowance_source"]
    ]
    if not eligible:
        return []
    exhausted = deepcopy(alternatives)
    affected = {item["id"]: item["pricing_profile"]["egress"]["allowance_source"] for item in eligible}
    for item in exhausted:
        if item["id"] in affected:
            item["pricing_profile"]["egress"]["allowance"] = "0"
    changed = run_decision(form, exhausted)
    return [
        {"label": label, "decision": decision, "sources": affected}
        for label, decision in (("Published allowance fully available", baseline),
                                ("Published allowance fully used elsewhere", changed))
    ]
