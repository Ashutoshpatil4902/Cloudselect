"""Sensitivity proofs use synthetic supported ratings and the unchanged live catalog."""

from decimal import Decimal
from fractions import Fraction

import pytest

from app import app
from dss.cost_sensitivity import allowance_study, candidate_set_study
from dss.costing import CostEstimate
from dss.data import CRITERIA
from dss.engine import run_decision
from dss.pricing import load_priced_alternatives
from dss.scenarios import SCENARIOS, WORKLOAD_SCENARIOS, run_all_scenarios
from dss.sensitivity import analyze_dimension, analyze_weights, decision_snapshot, redistribute
from dss.workload import DEFAULT_WORKLOAD_FORM

KEYS = [key for key, _ in CRITERIA]


def weights(**values):
    return {key: Fraction(values.get(key, 0)) for key in KEYS}


def supported(identifier, ratings, eligible=True, amount=None):
    return {
        "id": identifier, "name": f"Synthetic {identifier}", "eligible": eligible,
        "contributions": [{"key": key, "rating": rating} for key, rating in zip(KEYS, ratings)],
        "cost_estimate": CostEstimate((), None, Decimal(amount), "test", "test", "Europe", (), "Synthetic")
        if amount is not None else None,
        "capacity_checks": [{"status": "met", "evidence": "verified"}],
    }


@pytest.mark.parametrize("selected", KEYS)
def test_all_criteria_and_exact_proportional_redistribution(selected):
    base = weights(cost="0.4", security="0.3", scalability="0.2", performance="0.1")
    changed = redistribute(base, selected, Fraction(1, 3))
    assert changed[selected] == Fraction(1, 3)
    assert sum(changed.values()) == 1
    for other in set(KEYS) - {selected}:
        assert changed[other] == base[other] / (1 - base[selected]) * Fraction(2, 3)


def test_zero_remainder_and_invalid_weights():
    actual = redistribute(weights(cost=1), "cost", Fraction(1, 3))
    assert actual == weights(cost="1/3", security="1/6", scalability="1/6", performance="1/6", ease="1/6")
    assert redistribute(weights(cost=1), "cost", Fraction(1)) == weights(cost=1)
    with pytest.raises(ValueError):
        redistribute(weights(cost=1), "cost", Fraction(4, 3))
    with pytest.raises(ValueError):
        redistribute(weights(cost=1), "unknown", Fraction(1, 3))


def test_exact_switch_and_open_closed_stability_intervals():
    results = [supported("a", [5, 2, 4, 4, 4]), supported("b", [2, 4, 4, 4, 4])]
    decision = {"results": results, "weight_fractions": weights(cost="1/2", security="1/2")}
    dimension = analyze_dimension(decision, "cost")
    assert dimension["switch_points"] == [Fraction(2, 5)]
    before, exact, after = dimension["ranges"]
    assert (before["lower"], before["upper"], before["closed_start"], before["closed_end"]) == (0, Fraction(2, 5), True, False)
    assert exact["lower"] == exact["upper"] == Fraction(2, 5)
    assert exact["label"] == "Exact tie: Synthetic a, Synthetic b"
    assert (after["lower"], after["upper"], after["closed_start"], after["closed_end"]) == (Fraction(2, 5), 1, False, True)
    assert [row["results"][0]["id"] for row in (before, after)] == ["b", "a"]
    assert decision_snapshot(results, weights(cost="399999/1000000", security="600001/1000000"))["top"][0]["id"] == "b"


def test_exact_lower_rank_crossing_is_retained_and_permanent_tie_is_one_range():
    results = [supported("a", [5, 5, 5, 5, 5]), supported("b", [4, 2, 2, 2, 2]),
               supported("c", [2, 4, 4, 4, 4])]
    decision = {"results": results, "weight_fractions": weights(cost="1/2", security="1/2")}
    analysis = analyze_dimension(decision, "cost")
    assert analysis["switch_points"] == [Fraction(1, 2)]
    assert {row["label"] for row in analysis["ranges"]} == {"Synthetic a"}
    assert [item["rank"] for item in analysis["ranges"][1]["results"]] == [1, 2, 2]
    tied = [{"id": name, **{k: v for k, v in results[0].items() if k != "id"}} for name in ("b", "a")]
    permanent = analyze_dimension({**decision, "results": tied}, "cost")
    assert len(permanent["ranges"]) == 1 and permanent["ranges"][0]["outcome"] == "tie"


def test_activation_of_unknown_weight_changes_confirmation_but_not_hard_failures():
    results = [supported("a", [None, 4, 4, 4, 4]), supported("b", [None] * 5, eligible=False)]
    decision = {"results": results, "weight_fractions": weights(security=1)}
    analysis = analyze_dimension(decision, "cost")
    endpoint, positive = analysis["ranges"]
    assert endpoint["lower"] == endpoint["upper"] == 0
    assert endpoint["outcome"] == "confirmed"
    assert positive["outcome"] == "provisional"
    assert positive["results"][0]["missing"] == ("cost",)
    assert positive["results"][1]["status"] == "excluded"
    assert all(row["outcome"] == "excluded"
               for detail in analyze_weights({**decision, "results": results[1:]}) for row in detail["ranges"])


def test_diagnostics_do_not_change_phase_six_decisions():
    alternatives = load_priced_alternatives()
    for spec in (*SCENARIOS.values(), *WORKLOAD_SCENARIOS.values()):
        baseline = run_decision(spec["form"], alternatives)
        expected = decision_snapshot(baseline["results"], baseline["weight_fractions"])
        assert [(a["id"], a["rank"], a["status"]) for a in baseline["results"]] == [
            (a["id"], a["rank"], a["status"]) for a in expected["results"]
        ]
        assert [row["label"] for row in analyze_weights(baseline)] == [dict(CRITERIA)[key] for key in KEYS]


def test_candidate_set_outlier_changes_anchor_and_relative_rating_only():
    rows = [supported("near-a", [None, 3, 4, 4, 4], amount="50.00"),
            supported("near-b", [None, 4, 4, 4, 4], amount="50.01"),
            supported("outlier", [None, 1, 4, 4, 4], amount="100.00")]
    reports = candidate_set_study({"results": rows, "weight_fractions": weights(cost="1/2", security="1/2")})
    full, _, _, without = reports
    assert full["anchors"] == (Decimal("50"), Decimal("100"))
    assert without["anchors"] == (Decimal("50"), Decimal("50.01"))
    assert full["ratings"][1]["relative"] == Fraction(6249, 1250)
    assert without["ratings"][1]["relative"] == 1 and without["ratings"][1]["changed"]
    assert without["ratings"][1]["fixed"] == full["ratings"][1]["fixed"]
    assert full["relative_outcome"] == "Synthetic near-b"
    assert without["relative_outcome"] == "Synthetic near-a"
    assert full["fixed_outcome"] == without["fixed_outcome"] == "Synthetic near-b"


def test_candidate_set_equal_cost_and_single_comparable_left():
    rows = [supported(key, [None, 4, 4, 4, 4], amount="50") for key in ("a", "b")]
    full, without_a, without_b = candidate_set_study({"results": rows, "weight_fractions": weights(cost=1)})
    assert [item["relative"] for item in full["ratings"]] == [3, 3]
    assert full["relative_outcome"] == "Exact tie: Synthetic a, Synthetic b"
    assert all(item["anchors"] is None and item["ratings"][0]["relative"] is None
               for item in (without_a, without_b))


def test_allowance_bound_crosses_budget_and_changes_cost_rating_without_imputation():
    form = {**WORKLOAD_SCENARIOS["D"]["form"], "max_budget": "13", "required_certification": "PCI DSS"}
    alternatives = load_priced_alternatives()
    default = run_decision(form, alternatives)
    low, high = allowance_study(form, alternatives, default)
    low = {item["id"]: item for item in low["decision"]["results"]}
    high = {item["id"]: item for item in high["decision"]["results"]}
    aws, azure, gcp = "aws_t3_medium", "azure_b2s", "gcp_e2_medium"
    assert (low[aws]["budget_status"], high[aws]["budget_status"]) == ("Within cap", "Exceeds cap")
    assert (low[aws]["contributions"][0]["rating"], high[aws]["contributions"][0]["rating"]) == (5, 1)
    assert high[azure]["cost_estimate"].total is None
    assert high[azure]["budget_status"] == "Exceeds cap"
    assert high[gcp]["cost_estimate"] == low[gcp]["cost_estimate"]
    assert high[aws]["unknown_constraints"] == low[aws]["unknown_constraints"]
    assert alternatives[0]["pricing_profile"]["egress"]["allowance"] == "100"
    zero = {**form, "outbound_traffic": 0}
    assert allowance_study(zero, alternatives, run_decision(zero, alternatives)) == []


def test_new_realistic_scenarios_keep_unresolved_evidence_and_distinct_inputs():
    scenarios = run_all_scenarios(WORKLOAD_SCENARIOS)
    quantities = {tuple(item["form"][key] for key in DEFAULT_WORKLOAD_FORM) for item in scenarios}
    assert len(quantities) == 3
    assert [item["decision"]["outcome"] for item in scenarios] == ["provisional", "provisional", "excluded"]
    assert all(row["rank"] is None for item in scenarios for row in item["decision"]["results"])
    assert all(any("PCI DSS" in reason for reason in row["unknown_constraints"])
               for row in scenarios[1]["decision"]["results"])


def test_live_ui_shows_all_dimensions_and_evidence_limits():
    with app.test_client() as client:
        evaluation = client.get("/evaluation")
        assert "Earlier scenarios A–C".encode() in evaluation.data
        report = client.get("/scenario/E")
        assert report.status_code == 200 and b"No defensible recommendation" in report.data
        assert report.data.count(b"stability ranges</caption>") == 5
        assert b"Insufficient evidence to assess ranking stability" in report.data
        assert b"Published allowance fully used elsewhere" in report.data
        assert b"Budget fit is unknown" in report.data
        assert b"deployment compliance with PCI DSS is unavailable" in report.data
        assert b"min-max rating changed with the comparison set" in report.data
        assert b"No alternative meets your hard rules" in client.get("/scenario/F").data


def test_allowance_bound_can_change_a_cost_only_supported_recommendation():
    form = {**WORKLOAD_SCENARIOS["D"]["form"]}
    form.update({f"weight_{key}": 100 if key == "cost" else 0 for key in KEYS})
    alternatives = load_priced_alternatives()
    baseline = run_decision(form, alternatives)
    low, high = allowance_study(form, alternatives, baseline)
    assert low["decision"]["winner"]["id"] == "aws_t3_medium"
    assert high["decision"]["winner"]["id"] == "gcp_e2_medium"
