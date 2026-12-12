"""Functional examples use synthetic observations, never provider recommendations."""

import json
from copy import deepcopy
from dataclasses import replace
from decimal import Decimal
from fractions import Fraction

import pytest

from app import app
from dss.catalog import load_catalog, load_evidence_alternatives
from dss.costing import estimate_monthly_cost
from dss.engine import run_decision
from dss.mcda import cost_ratings
from dss.pricing import load_priced_alternatives
from dss.ranking import rank_evidence
from dss.rubrics import RUBRICS, workload_scope
from dss.scenarios import SCENARIOS, sensitivity_table
from dss.scoring import normalise_weights
from dss.workload import DEFAULT_WORKLOAD_FORM, parse_workload

SOURCE = {
    "url": "https://cloud.google.com/compute",
    "accessed_on": "2026-12-11",
    "scope": "Synthetic test observation. No provider claim.",
}
FORM = {**DEFAULT_WORKLOAD_FORM, "max_budget": "100", "outbound_traffic": "0", "monthly_runtime": "300"}


def synthetic(identifier, rate, checks_met=4, form=FORM):
    row = deepcopy(next(row for row in load_priced_alternatives() if row["provider"] == "Google Cloud"))
    row.update(id=identifier, name=f"Synthetic {identifier}")
    row["pricing_profile"]["compute"].update(rate=rate, source=SOURCE)
    scope = {"sku": row["sku"], "region": row["region"], "workload": workload_scope(parse_workload(form))}
    row["criterion_evidence"] = {
        criterion: {
            check: [{"met": index < checks_met, "source": SOURCE, "scope": scope.copy()}]
            for index, check in enumerate(checks)
        }
        for criterion, checks in RUBRICS.items()
    }
    return row


def criteria(item):
    return {entry["key"]: entry for entry in item["contributions"]}


@pytest.mark.parametrize("cost", ["29.99", "30", "30.01"])
def test_normalized_weights_sum_exactly_to_one_at_both_boundaries(cost):
    weights = normalise_weights(dict(cost=cost, security=25, scalability=20, performance=15, ease=10))
    assert weights["cost"] == Fraction(cost) / (Fraction(cost) + 70)
    assert sum(weights.values()) == 1


@pytest.mark.parametrize("cost", ["29.989999", "30.010001"])
def test_weight_totals_outside_boundary_are_rejected(cost):
    with pytest.raises(ValueError, match="Weights must sum"):
        normalise_weights(dict(cost=cost, security=25, scalability=20, performance=15, ease=10))


def test_cost_utility_anchors_and_midpoint():
    rows = [synthetic("low", "0.01"), synthetic("mid", "0.02"), synthetic("high", "0.03")]
    decision = run_decision(FORM, rows)
    assert decision["outcome"] == "confirmed"
    assert decision["winner"]["id"] == "low"
    assert [criteria(row)["cost"]["rating"] for row in decision["results"]] == [5, 3, 1]
    assert all(row["cost_estimate"].complete for row in decision["results"])


def test_scope_and_verified_capacity_required_for_cost_scores():
    workload = parse_workload(FORM)
    sample = synthetic("a", "0.01")
    cost = estimate_monthly_cost(workload, sample)
    met = [{"status": "met", "evidence": "verified"}]
    a = {"id": "a", "cost_estimate": cost, "capacity_checks": met}
    b = {"id": "b", "cost_estimate": replace(cost, total=Decimal("70.00")), "capacity_checks": met}
    assert cost_ratings([a, b])["a"]["rating"] == 5
    assert cost_ratings([a]) == {}
    assert cost_ratings([a, {**b, "cost_estimate": replace(cost, destination="Different route")}]) == {}
    assert cost_ratings([a, {**b, "capacity_checks": [{"status": "unknown", "evidence": None}]}]) == {}
    assert cost_ratings([a, {**b, "cost_estimate": replace(cost, total=None, partial_subtotal=Decimal(1))}]) == {}


def test_exact_tie_even_when_alternatives_arrive_in_reverse_order():
    decision = run_decision(FORM, [synthetic("z", "0.01"), synthetic("a", "0.01")])
    assert decision["outcome"] == "tie"
    assert decision["winner"] is None
    assert [item["id"] for item in decision["recommendations"]] == ["a", "z"]
    assert {row["rank"] for row in decision["results"]} == {1}
    assert {criteria(row)["cost"]["rating"] for row in decision["results"]} == {3}
    sweep = sensitivity_table(FORM, [synthetic("z", "0.01"), synthetic("a", "0.01")])
    assert all(row["outcome"] == "tie" and row["top_id"] is None for row in sweep)


def test_incomplete_candidate_does_not_get_a_rank_and_conflict_is_explicit():
    provisional = synthetic("provisional", "0.02")
    observed = provisional["criterion_evidence"]["security"]["disk_encryption"][0]
    provisional["criterion_evidence"]["security"]["disk_encryption"].append({**observed, "met": False})
    provisional["criterion_evidence"]["performance"]["sustained_cpu"][0]["scope"]["region"] = "elsewhere"
    decision = run_decision(FORM, [provisional, synthetic("confirmed", "0.01", checks_met=3)])
    assert decision["outcome"] == "confirmed"
    assert decision["winner"]["id"] == "confirmed"
    confirmed, unknown = decision["results"]
    assert criteria(confirmed)["security"]["rating"] == 4
    assert criteria(unknown)["security"]["status"] == "conflicting"
    assert criteria(unknown)["performance"]["status"] == "unknown"
    assert criteria(unknown)["cost"]["rating"] == 1
    assert unknown["status"] == "provisional"
    assert unknown["total"] is unknown["rank"] is None


def test_zero_weight_does_not_require_evidence():
    row = synthetic("one", "0.01")
    del row["criterion_evidence"]["security"]
    form = {**FORM, "weight_cost": 0, "weight_security": 0, "weight_scalability": 100,
            "weight_performance": 0, "weight_ease": 0}
    decision = run_decision(form, [row])
    assert decision["outcome"] == "confirmed"
    assert decision["winner"]["total"] == 5
    assert criteria(decision["winner"])["security"]["display"] == "0.00"
    assert criteria(decision["winner"])["cost"]["status"] == "unknown"
    assert all(item["outcome"] == "provisional" for item in sensitivity_table(form, [row]))


def test_rounding_preserves_display_sum_and_exact_near_tie_order():
    form = {**FORM, "weight_cost": "25.01", "weight_security": "0.01", "weight_scalability": "24.99",
            "weight_performance": "25", "weight_ease": "25"}
    high, low = synthetic("z", "0.01"), synthetic("a", "0.01")
    low["criterion_evidence"]["security"]["disk_encryption"][0]["met"] = False
    rows = run_decision(form, [low, high])["results"]
    assert [(row["id"], row["rank"]) for row in rows] == [("z", 1), ("a", 2)]
    assert rows[0]["total"] > rows[1]["total"]
    assert rows[0]["total_display"] == rows[1]["total_display"]
    for row in rows:
        displayed = sum(Decimal(item["display"]) for item in row["contributions"])
        assert displayed == Decimal(row["total_display"])


def test_ties_use_competition_ranks():
    rows = [{"id": name, "status": "confirmed", "total": total}
            for name, total in [("b", 4), ("a", 4), ("c", 2)]]
    assert [(row["id"], row["rank"]) for row in rank_evidence(rows)] == [("a", 1), ("b", 1), ("c", 3)]


def test_synthetic_evidence_cannot_bypass_missing_certification_or_budget_failure():
    candidates = [synthetic("a", "0.01"), synthetic("b", "0.02")]
    form = {**FORM, "required_certification": "PCI DSS"}
    decision = run_decision(form, candidates)
    assert decision["outcome"] == "provisional" and decision["winner"] is None
    assert all("PCI DSS" in row["unknown_constraints"][0] for row in decision["results"])
    rejected = run_decision({**form, "max_budget": "1"}, candidates)
    assert rejected["outcome"] == "excluded"
    assert all(row["failures"] and row["unknown_constraints"] for row in rejected["results"])


def test_criterion_provenance_schema_roundtrips_and_requires_official_host(tmp_path):
    catalog = load_catalog()
    entry = next(item for item in catalog["alternatives"] if item["provider"] == "Google Cloud")
    entry["criterion_evidence"] = synthetic("sample", "0.01")["criterion_evidence"]
    path = tmp_path / "catalog.json"
    path.write_text(json.dumps(catalog), encoding="utf-8")
    alternatives = load_evidence_alternatives(load_catalog(path))
    assert next(item for item in alternatives if item["id"] == entry["id"])["criterion_evidence"] == entry["criterion_evidence"]
    entry["criterion_evidence"]["security"]["disk_encryption"][0]["source"] = {**SOURCE, "url": "https://example.com"}
    path.write_text(json.dumps(catalog), encoding="utf-8")
    with pytest.raises(ValueError, match="official provider HTTPS URL"):
        load_catalog(path)


@pytest.mark.parametrize("key", SCENARIOS)
def test_actual_presets_never_rank_from_legacy_fixture(key):
    decision = run_decision(SCENARIOS[key]["form"])
    assert decision["outcome"] == "excluded"
    assert decision["winner"] is None
    assert all(row["total"] is row["rank"] is None for row in decision["results"])
    assert all("cost_score" not in row for row in decision["results"])


def test_live_evidence_has_cost_anchors_but_unresolved_criteria_and_certification():
    decision = run_decision({**DEFAULT_WORKLOAD_FORM, "max_budget": "80", "required_certification": "PCI DSS"})
    assert decision["outcome"] == "provisional" and decision["winner"] is None
    ratings = {row["id"]: criteria(row)["cost"]["rating"] for row in decision["results"]}
    assert ratings == {"aws_t3_medium": 5, "azure_b2s": None, "gcp_e2_medium": 1}
    assert all(any("PCI DSS" in reason for reason in row["unknown_constraints"]) for row in decision["results"])
    assert all(row["total"] is row["rank"] is None for row in decision["results"])


@pytest.mark.parametrize(("rates", "heading"), [
    (("0.01", "0.02"), b"Confirmed recommendation"),
    (("0.01", "0.01"), b"Exact tie for first place"),
])
def test_flask_renders_synthetic_supported_outcomes(monkeypatch, rates, heading):
    monkeypatch.setattr("app.load_priced_alternatives", lambda *_: [synthetic("a", rates[0]), synthetic("b", rates[1])])
    with app.test_client() as client:
        response = client.post("/results", data=FORM)
    assert response.status_code == 200 and heading in response.data
    assert b"Criterion evidence" in response.data
    assert b"Synthetic test observation" in response.data


def test_flask_near_tie_shows_exact_order_and_comparison_scope(monkeypatch):
    form = {**FORM, "weight_cost": "25.01", "weight_security": "0.01", "weight_scalability": "24.99",
            "weight_performance": "25", "weight_ease": "25"}
    high, low = synthetic("z", "0.01"), synthetic("a", "0.01")
    low["criterion_evidence"]["security"]["disk_encryption"][0]["met"] = False
    monkeypatch.setattr("app.load_priced_alternatives", lambda *_: [low, high])
    with app.test_client() as client:
        response = client.post("/results", data=form)
    assert response.status_code == 200
    assert b"Best-ranked supported candidate" in response.data
    rows = run_decision(form, [low, high])["results"]
    assert rows[0]["total_display"] == rows[1]["total_display"]
    exact_high, exact_low = (f"Exact {item['total']}".encode() for item in rows)
    assert response.data.find(exact_high) < response.data.find(exact_low)
    assert exact_high in response.data and exact_low in response.data
