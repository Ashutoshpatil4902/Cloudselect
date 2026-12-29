import re
from copy import deepcopy
from decimal import Decimal
from fractions import Fraction

import pytest

from app import app
from dss.catalog import load_catalog
from dss.engine import run_decision
from dss.export import canonical_json, evaluation_record
from dss.scenarios import ALL_SCENARIOS
from dss.screening import CHECKS, load_judgement, screen
from dss.workload import DEFAULT_WORKLOAD_FORM
from test_mcda import FORM, synthetic

PROVIDERS = {item["id"]: item["provider"] for item in load_catalog()["alternatives"]}
JUDGEMENT = load_judgement(PROVIDERS)


def run(form, **options):
    return screen(run_decision(form), JUDGEMENT, **options)


def by_id(result):
    return {row["id"]: row for row in result["results"]}


def test_judgement_covers_every_alternative_and_check():
    assert set(JUDGEMENT["alternatives"]) == set(PROVIDERS)
    for entry in JUDGEMENT["alternatives"].values():
        assert {key: set(value) for key, value in entry["checks"].items()} == {k: set(v) for k, v in CHECKS.items()}


def test_operations_charge_is_hand_checkable_and_only_applies_to_azure():
    rows = by_id(run(ALL_SCENARIOS["D"]["form"]))
    # 160 h x 3600 s x 10 per second = 5.76 million operations, at USD 0.002 per 10,000.
    assert rows["azure_b2s"]["assumed_operations"] == Decimal("1.15")
    assert rows["azure_b2s"]["cost"] == Decimal("13.63")
    assert rows["aws_t3_medium"]["assumed_operations"] is None
    assert rows["aws_t3_medium"]["cost"] == Decimal("12.22")


def test_score_matches_an_independent_calculation():
    rows = by_id(run(ALL_SCENARIOS["D"]["form"]))
    google = Fraction(1, 2) * 5 * Fraction("12.22") / Fraction("14.29") + Fraction(4, 10) + Fraction(5, 20) + Fraction(5, 10) + Fraction(5, 4)
    assert rows["gcp_e2_medium"]["total"] == google
    assert rows["aws_t3_medium"]["total"] == Fraction("4.55")


def test_sustained_cpu_check_follows_the_requested_vcpu():
    def met(form):
        return {key: row["checks"]["performance"][0]["met"] for key, row in by_id(run(form)).items()}
    assert met(ALL_SCENARIOS["D"]["form"]) == {"aws_t3_medium": False, "azure_b2s": False, "gcp_e2_medium": True}
    assert not any(met(ALL_SCENARIOS["E"]["form"]).values())


def test_hard_rules_still_exclude_and_assumed_operations_can_break_the_budget():
    growth = run(ALL_SCENARIOS["F"]["form"])
    assert growth["outcome"] == "excluded" and growth["winner"] is None and not growth["leaders"]
    form = {**ALL_SCENARIOS["D"]["form"], "max_budget": "13"}
    azure = by_id(run(form))["azure_b2s"]
    assert not azure["eligible"] and "assumed disk operations" in azure["failures"][0]
    assert by_id(run(form, average_iops=0))["azure_b2s"]["eligible"]


@pytest.mark.parametrize("key", ALL_SCENARIOS)
def test_screening_leaves_the_strict_decision_and_export_unchanged(key):
    decision = run_decision(ALL_SCENARIOS[key]["form"])
    before = canonical_json(evaluation_record(decision))
    screen(decision, JUDGEMENT)
    assert canonical_json(evaluation_record(decision)) == before


def test_close_call_and_sensitivity_agree_with_the_winner():
    result = run(ALL_SCENARIOS["D"]["form"])
    assert result["outcome"] == "close"
    for dimension in result["sensitivity"]:
        cell = next(row for row in dimension["ranges"] if row["lower"] <= dimension["baseline"] <= row["upper"])
        assert cell["label"] == result["winner"]["name"]
        labels = [row["label"] for row in dimension["ranges"]]
        assert all(left != right for left, right in zip(labels, labels[1:]))


def test_unknown_alternatives_are_not_screened():
    assert screen(run_decision(FORM, [synthetic("a", "0.01")]), JUDGEMENT) is None


def test_ratings_require_an_official_source(tmp_path):
    import json
    data = deepcopy(JUDGEMENT)
    data["alternatives"]["azure_b2s"]["checks"]["ease"]["patching"]["source"]["url"] = "https://example.com"
    path = tmp_path / "judgement.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(ValueError, match="official provider HTTPS URL"):
        load_judgement(PROVIDERS, path)


def test_pages_label_judgement_and_certification_condition():
    with app.test_client() as client:
        payment = client.get("/scenario/E").data
        assert b"Screening recommendation" in payment and b"team judgement" in payment
        assert b"Confirm PCI DSS for your own deployment" in payment and b"No defensible recommendation" in payment
        default = client.post("/results", data={**DEFAULT_WORKLOAD_FORM, "max_budget": ""}).data
        assert b"Screening recommendation" in default


def test_scenarios_page_title_is_plain_and_presets_are_in_the_page():
    with app.test_client() as client:
        page = client.get("/evaluation").data.decode()
    assert re.search(r"<title>(.*?)</title>", page, re.S).group(1) == "Scenarios | CloudSelect"
    assert "Earlier scenarios A–C" in page.split("</title>")[1]


@pytest.mark.parametrize("key", ["D", "E"])
def test_feasible_scenarios_get_a_recommendation_on_the_page(key):
    result = run(ALL_SCENARIOS[key]["form"])
    assert result["winner"] and all(row["eligible"] and row["total"] is not None for row in result["results"])
    with app.test_client() as client:
        page = client.get(f"/scenario/{key}").data.decode()
    assert f'<h2 id="screening-title">{result["winner"]["name"]}</h2>' in page


@pytest.mark.parametrize("change", [{"monthly_runtime": "729"}, {"outbound_traffic": "201"}, {"storage_unit": "GiB"}])
def test_ratings_apply_to_any_workload_size_and_unit(change):
    result = run({**DEFAULT_WORKLOAD_FORM, "max_budget": "", **change})
    assert result["winner"] and all(row["total"] is not None for row in result["results"])


def test_supplied_disk_operations_replace_the_assumption():
    form = {**ALL_SCENARIOS["D"]["form"], "monthly_disk_operations": "5760000"}
    azure = by_id(run(form))["azure_b2s"]
    assert azure["assumed_operations"] is None and azure["cost"] == Decimal("13.63")
    with app.test_client() as client:
        assert b"You left disk operations blank" not in client.post("/results", data=form).data
        assert b"You left disk operations blank" in client.get("/scenario/D").data


def test_retirement_notice_follows_azure_only_when_it_is_shortlisted():
    assert [item["name"] for item in run(ALL_SCENARIOS["E"]["form"])["lifecycle_warnings"]] == ["Azure Virtual Machine B2s"]
    assert run(ALL_SCENARIOS["D"]["form"])["lifecycle_warnings"] == []


def test_used_traffic_allowance_is_shown_beside_the_screening():
    with app.test_client() as client:
        page = client.get("/scenario/D").data.decode()
    section = page.split("What if the free traffic allowance is already used?")[1].split("</section>")[0]
    assert "USD 14.32" in section and "<strong>Google Compute Engine e2-medium</strong> is first" in section


def test_default_form_has_feasible_options():
    with app.test_client() as client:
        assert re.search(r'name="max_budget"[^>]*value="65"', client.get("/").data.decode())
    assert run({**DEFAULT_WORKLOAD_FORM, "max_budget": "65"})["winner"]
