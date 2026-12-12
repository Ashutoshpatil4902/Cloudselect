import json

import pytest

from app import app
from dss.catalog import load_catalog, load_evidence_alternatives
from dss.data import NOTE_FIELDS, SCORE_FIELDS, load_illustrative_alternatives
from dss.engine import run_decision
from dss.scenarios import SCENARIOS, sensitivity_table
from dss.workload import DEFAULT_WORKLOAD_FORM


def write_catalog(tmp_path, catalog):
    path = tmp_path / "catalog.json"
    path.write_text(json.dumps(catalog), encoding="utf-8")
    return path


@pytest.mark.parametrize(
    ("path", "value", "message"),
    [
        (("schema_version",), 2, "unsupported schema version"),
        (("schema_version",), True, "unsupported schema version"),
        (("catalog_version",), "2026-02-31.1", "expected an ISO date"),
        (("catalog_version",), "2026-12-11.0", "expected a positive revision"),
        (("alternatives", 1, "id"), "aws_t3_medium", "duplicate alternative identifier"),
        (("alternatives", 0, "provider"), "Unknown", "unsupported provider"),
        (("alternatives", 0, "region_source", "url"), "https://docs.aws.amazon.com.example.org", "official provider"),
        (("alternatives", 0, "region_source", "url"), "https://user@docs.aws.amazon.com", "official provider"),
        (("alternatives", 0, "region_source", "accessed_on"), "2026-14-11", "expected an ISO date"),
        (("alternatives", 0, "region_source", "scope"), "", "expected non-empty text"),
        (("alternatives", 0, "capacity", "vcpu", "value"), 1.5, "expected a whole number"),
        (("alternatives", 0, "capacity", "vcpu", "value"), True, "finite non-negative quantity"),
        (("alternatives", 0, "capacity", "ram", "value"), float("nan"), "finite non-negative quantity"),
        (("alternatives", 0, "capacity", "ram", "value"), float("inf"), "finite non-negative quantity"),
        (("alternatives", 0, "capacity", "storage", "unit"), "MB", "unsupported unit"),
        (("alternatives", 0, "capacity", "storage", "source"), None, "requires provenance"),
        (("alternatives", 0, "capacity", "storage", "status"), "unavailable", "must have a null value"),
        (("alternatives", 1, "pricing", "components", "compute", "unit"), "EUR/hour", "unsupported unit"),
        (("alternatives", 1, "pricing", "components", "compute", "source"), None, "requires provenance"),
        (("alternatives", 0, "pricing", "monthly_total", "value"), 0, "unavailable monthly total"),
        (("alternatives", 0, "certification", "status"), "verified", "does not verify deployment-level compliance"),
    ],
)
def test_invalid_catalog_rejected(tmp_path, path, value, message):
    catalog = load_catalog()
    parent = catalog
    for segment in path[:-1]:
        parent = parent[segment]
    parent[path[-1]] = value
    with pytest.raises(ValueError, match=message):
        load_catalog(write_catalog(tmp_path, catalog))


def test_duplicate_json_keys_are_rejected(tmp_path):
    path = tmp_path / "catalog.json"
    path.write_text('{"schema_version": 1, "schema_version": 1}', encoding="utf-8")
    with pytest.raises(ValueError, match="duplicate JSON key"):
        load_catalog(path)


def test_loader_can_read_an_offline_snapshot(tmp_path, monkeypatch):
    catalog = load_catalog()
    path = write_catalog(tmp_path, catalog)
    monkeypatch.chdir(tmp_path)
    assert load_catalog(path) == catalog
    assert len({alternative["id"] for alternative in catalog["alternatives"]}) == 3


def test_catalog_normalizes_decimal_capacity_for_binary_comparison(tmp_path):
    catalog = load_catalog()
    entry = catalog["alternatives"][0]["capacity"]["storage"]
    entry.update(value=107.3741824, unit="GB")
    rows = load_evidence_alternatives(load_catalog(write_catalog(tmp_path, catalog)))
    assert rows[0]["normalized_capacity"]["storage"]["value"] == pytest.approx(100)
    form = {**DEFAULT_WORKLOAD_FORM, "storage_capacity": "100", "storage_unit": "GiB"}
    assert run_decision(form, rows[:1])["results"][0]["capacity_checks"][2]["status"] == "met"


def test_unsupported_capacity_is_explicitly_unknown(tmp_path):
    catalog = load_catalog()
    entry = catalog["alternatives"][0]["capacity"]["ram"]
    entry.update(status="unavailable", value=None, source=None)
    rows = load_evidence_alternatives(load_catalog(write_catalog(tmp_path, catalog)))
    result = run_decision(DEFAULT_WORKLOAD_FORM, rows[:1])
    assert result["winner"] is None
    assert result["results"][0]["eligible"] is None
    assert result["results"][0]["capacity_checks"][1]["status"] == "unknown"


def test_capacity_does_not_verify_budget_or_certification():
    results = run_decision({**DEFAULT_WORKLOAD_FORM, "max_budget": "40", "required_certification": "PCI DSS"}, load_evidence_alternatives())["results"]
    assert {row["eligible"] for row in results} == {None}
    assert all(row["status"] == "provisional" and row["monthly_cost_usd"] is None for row in results)
    assert all({check["status"] for check in row["capacity_checks"]} == {"met"} for row in results)
    assert all(len(row["unknown_constraints"]) == 2 for row in results)
    assert not any(row["certifications"] for row in results)


def test_capacity_fit_alone_does_not_confirm_a_recommendation():
    result = run_decision(DEFAULT_WORKLOAD_FORM)
    assert result["winner"] is None
    assert result["outcome"] == "provisional"
    assert all(row["eligible"] is True and row["total"] is None for row in result["results"])
    assert all("cost_score" not in row for row in result["results"])


def test_confirmed_capacity_failure_overrides_unresolved_constraints():
    decision = run_decision({**DEFAULT_WORKLOAD_FORM, "min_vcpu": "3", "max_budget": "40"}, load_evidence_alternatives())
    assert decision["winner"] is None
    assert all(row["eligible"] is False and row["unknown_constraints"] for row in decision["results"])


def test_fixture_budget_equality_keeps_its_original_behavior():
    form = {**DEFAULT_WORKLOAD_FORM, "max_budget": "27.10", "required_certification": "SOC 2"}
    result = run_decision(form, load_illustrative_alternatives(), mode="illustrative")
    assert result["winner"]["id"] == "gcp_e2_medium"
    assert result["winner"]["monthly_cost_usd"] == 27.1
    assert result["winner"]["unknown_constraints"] == []


def test_baseline_and_scenarios_compare_evidence_against_fixture():
    fixture = load_illustrative_alternatives()
    fixture_by_id = {row["id"]: row for row in fixture}
    # Reconstruct the accepted Phase 4 illustrative scoring overlay only in this test.
    phase4 = [
        {**row, **{key: fixture_by_id[row["id"]][key] for key in (*SCORE_FIELDS.values(), *NOTE_FIELDS.values())}}
        for row in load_evidence_alternatives()
    ]
    baseline = {**DEFAULT_WORKLOAD_FORM, "max_budget": "40"}
    assert run_decision(baseline, fixture, mode="illustrative")["winner"]["id"] == run_decision(baseline, phase4, mode="illustrative")["winner"]["id"]
    for key, formerly_excluded in [("A", "azure_b2s"), ("B", "gcp_e2_medium")]:
        form = SCENARIOS[key]["form"]
        old = next(row for row in run_decision(form, fixture, mode="illustrative")["results"] if row["id"] == formerly_excluded)
        new = next(row for row in run_decision(form, phase4, mode="illustrative")["results"] if row["id"] == formerly_excluded)
        assert old["eligible"] is False
        assert new["eligible"] is None and new["unknown_constraints"]
    security = SCENARIOS["B"]["form"]
    assert sensitivity_table(security, fixture, mode="illustrative")[-1]["top_id"] == "aws_t3_medium"
    assert sensitivity_table(security, phase4, mode="illustrative")[-1]["top_id"] == "gcp_e2_medium"


def test_provider_page_renders_provenance_without_claiming_compliance():
    with app.test_client() as client:
        response = client.get("/compare")
    assert response.status_code == 200
    assert b"2026-12-11.1" in response.data
    assert b"prices.azure.com/api/retail/prices" in response.data
    assert b"0.048 USD/hour" in response.data
    assert b"Monthly total unavailable" in response.data
    assert b"deployment evidence unavailable" in response.data
