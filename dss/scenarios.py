from __future__ import annotations

from dss.pricing import load_priced_alternatives
from dss.data import load_illustrative_alternatives
from dss.engine import run_decision
from dss.workload import DEFAULT_WORKLOAD_FORM

SCENARIOS = {
    "A": {
        "label": "A. Cost-sensitive startup",
        "priority": "Cost and budget fit",
        "form": {
            **DEFAULT_WORKLOAD_FORM,
            "scenario": "A",
            "max_budget": "32",
            "required_certification": "",
            "weight_cost": "45",
            "weight_security": "15",
            "weight_scalability": "15",
            "weight_performance": "15",
            "weight_ease": "10",
            "workload_notes": "Early-stage team hosting a small web app with a hard monthly cap.",
        },
    },
    "B": {
        "label": "B. Security-sensitive workload",
        "priority": "Mandatory security needs",
        "form": {
            **DEFAULT_WORKLOAD_FORM,
            "scenario": "B",
            "max_budget": "50",
            "required_certification": "PCI DSS",
            "weight_cost": "15",
            "weight_security": "40",
            "weight_scalability": "15",
            "weight_performance": "15",
            "weight_ease": "15",
            "workload_notes": "Payment-related workload that must show PCI DSS in the recorded controls.",
        },
    },
    "C": {
        "label": "C. Rapidly growing application",
        "priority": "Scalability and performance",
        "form": {
            **DEFAULT_WORKLOAD_FORM,
            "scenario": "C",
            "max_budget": "50",
            "required_certification": "",
            "weight_cost": "10",
            "weight_security": "15",
            "weight_scalability": "35",
            "weight_performance": "30",
            "weight_ease": "10",
            "workload_notes": "Traffic may grow quickly; scalability and performance dominate the weights.",
        },
    },
}


def run_all_scenarios() -> list[dict]:
    output = []
    alternatives = load_priced_alternatives()
    for key, spec in SCENARIOS.items():
        decision = run_decision(spec["form"], alternatives)
        output.append({"key": key, **spec, "decision": decision})
    return output


def sensitivity_table(base_form: dict, alternatives: list[dict] | None = None, *, mode: str = "evidence") -> list[dict]:
    """Vary cost weight and renormalise the remaining weights proportionally."""
    other_keys = ["security", "scalability", "performance", "ease"]
    if alternatives is None:
        alternatives = load_illustrative_alternatives() if mode == "illustrative" else load_priced_alternatives()
    base_decision = run_decision(base_form, alternatives, mode=mode)
    base_weights = base_decision["inputs"]["weights"]
    other_total = sum(base_weights[key] for key in other_keys)
    base_key = outcome_key(base_decision)

    rows = []
    for cost_weight in (20, 30, 40, 50):
        form = dict(base_form)
        form["weight_cost"] = str(cost_weight)
        remaining = 100 - cost_weight
        if other_total <= 0:
            share = remaining / len(other_keys)
            for key in other_keys:
                form[f"weight_{key}"] = str(share)
        else:
            for key in other_keys:
                original = base_weights[key]
                form[f"weight_{key}"] = str(remaining * original / other_total)
        decision = run_decision(form, alternatives, mode=mode)
        winner = decision["winner"]
        top_id = winner["id"] if winner else None
        rows.append(
            {
                "cost_weight": cost_weight,
                "top_id": top_id,
                "top_name": winner["name"] if winner else outcome_label(decision),
                "top_display": winner.get("total_display") if winner else None,
                "outcome": decision["outcome"],
                "top_score": winner["total"] if winner else None,
                "changed_from_base": outcome_key(decision) != base_key,
            }
        )
    return rows


def outcome_key(decision: dict) -> tuple:
    if decision["mode"] == "illustrative":
        names = (decision["winner"]["id"],) if decision["winner"] else ()
    else:
        names = tuple(item["id"] for item in decision["recommendations"])
    return decision["outcome"], names


def outcome_label(decision: dict) -> str:
    if decision["outcome"] == "tie":
        return "Exact tie: " + ", ".join(item["name"] for item in decision["recommendations"])
    if decision["outcome"] == "provisional":
        return "No defensible recommendation"
    return "No eligible alternative"
