"""Acceptance checks for screening gates and independent file replay."""
from fractions import Fraction
from html import unescape
import json
import re

import pytest

from app import app, form_from_request
from dss.engine import run_decision
from dss.export import canonical_json, digest, read_evaluation
from dss.pricing import load_priced_alternatives
from dss.scenarios import ALL_SCENARIOS
from dss.screening import JUDGEMENT_FILE, screen
from dss.screening_export import replay_screening
from dss.workload import parse_workload

D = ALL_SCENARIOS["D"]["form"]
DATA = json.loads(JUDGEMENT_FILE.read_bytes())


def download(client, form):
    page = client.post("/results", data=form)
    assert page.status_code == 200
    html = page.get_data(as_text=True)
    fields = html.split('<form id="export-screening"', 1)[1].split("</form>", 1)[0]
    params = {name: unescape(value) for name, value in re.findall(r'name="([^"]+)" value="([^"]*)"', fields)}
    assert "workload_notes" not in params and "scenario" not in params
    response = client.post("/screening/export", data=params)
    assert response.status_code == 200 and response.cache_control.no_store
    assert params["screening_digest"] == digest(response.data)
    return html, response.data


@pytest.mark.parametrize("key,unit", [("vcpu", "vCPU"), ("ram", "GiB RAM"), ("storage", "GiB storage")])
def test_unresolved_capacity_cannot_win(monkeypatch, key, unit):
    alternatives = load_priced_alternatives()
    aws = next(a for a in alternatives if a["id"] == "aws_t3_medium")
    aws["normalized_capacity"][key].update(value=None, status="unavailable")
    decision = run_decision(D, alternatives)
    assert decision["outcome"] == "provisional"
    result = screen(decision, DATA)
    assert result["winner"]["id"] == "gcp_e2_medium"
    row = next(r for r in result["results"] if r["id"] == aws["id"])
    assert row["eligible"] is None and row["rank"] is row["total"] is None
    assert not row["failures"] and unit in row["unresolved"][0]
    assert all("AWS" not in cell["label"] for dim in result["sensitivity"] for cell in dim["ranges"])
    monkeypatch.setattr("app.load_priced_alternatives", lambda *_: alternatives)
    with app.test_client() as client:
        html, content = download(client, D)
        assert row["unresolved"][0] in html and "Unresolved" in html
        assert json.loads(content)["screening"]["alternatives"][-1]["status"] == "unresolved"
        for item in alternatives:
            item["normalized_capacity"][key].update(value=None, status="unavailable")
        html, content = download(client, D)
        assert "More evidence needed" in html
        assert json.loads(content)["screening"]["outcome"] == "unresolved"


def test_unverified_capacity_and_missing_gate_are_unresolved():
    decision = run_decision(D)
    for row in decision["results"]:
        row["capacity_checks"][0]["evidence"] = "illustrative"
    decision["results"][0]["capacity_checks"] = []
    result = screen(decision, DATA)
    assert result["outcome"] == "unresolved" and not result["leaders"]


@pytest.mark.parametrize("key", [*ALL_SCENARIOS, "default"])
def test_display_export_and_replay(key):
    with app.test_request_context("/"):
        form = form_from_request() if key == "default" else ALL_SCENARIOS[key]["form"]
    with app.test_client() as client:
        page, content = download(client, form)
        strict = client.post("/evaluation/export", data=form)
        record = replay_screening(content)
        assert read_evaluation(strict.data) == record["evidence"]
        assert record["judgement"]["file_sha256"] == digest(JUDGEMENT_FILE.read_bytes())
        assert "Draft" in record["judgement"]["approval_status"]
        result = record["screening"]
        assert len(result["sensitivity"]) == 5
        assert all(len(r["contributions"]) == 5 for r in result["alternatives"])
        if key in "ABCF":
            assert result["outcome"] == "excluded"
            assert all(row["failures"] for row in result["alternatives"])
            assert "No alternative meets your hard rules" in page
            return
        assert record["evidence"]["outcome"] == "provisional"
        winner = result["alternatives"][0]
        assert f'id="screening-title">{winner["name"]}</h2>' in page
        assert f'<strong>{winner["total_display"]}</strong>' in page
        expected = {"D": ["4.55", "4.39", "4.54"], "E": ["4.20", "4.21", "4.21"],
                    "default": ["4.50", "4.13", "4.36"]}
        for row, score in zip(sorted(result["alternatives"], key=lambda r: r["id"]), expected[key]):
            assert row["total_display"] == score
            total = sum(Fraction(c["rating"]) * Fraction(record["evidence"]["inputs"]["normalized_weights"][c["key"]])
                        for c in row["contributions"])
            assert total == Fraction(row["total"])
        if key in ("D", "E"):
            assert result["outcome"] == "close"
            assert record["exhausted"]["winner_id"] == "gcp_e2_medium"
        if key == "E":
            assert result["winner_id"] == "azure_b2s"
            assert "0.0058 points" in page and "Confirm PCI DSS" in page


def test_screening_replay_rejects_tampering_and_stale_display():
    with app.test_client() as client:
        _, content = download(client, dict(D, workload_notes="private-marker", scenario="private-marker"))
        assert b"private-marker" not in content
        assert client.get("/screening/export").status_code == 405
        assert client.post("/screening/export", data=D).status_code == 409
        changed = dict(D, monthly_runtime="159", screening_digest=digest(content))
        assert client.post("/screening/export", data=changed).status_code == 409
        assert client.post("/screening/export", data=dict(D, monthly_runtime="NaN")).status_code == 400
    for path in [("schema",), ("judgement", "file_sha256"), ("screening", "winner_id"),
                 ("exhausted", "outcome"), ("screening", "alternatives", 0, "total"),
                 ("screening", "sensitivity", 0, "ranges"), ("evidence", "inputs", "workload")]:
        obj = node = json.loads(content)
        for key in path[:-1]:
            node = node[key]
        node[path[-1]] = "modified"
        with pytest.raises(ValueError):
            replay_screening(canonical_json(obj))


@pytest.mark.parametrize("count", ["0", "5760000"])
def test_supplied_operations_no_allowance(count):
    with app.test_client() as client:
        _, content = download(client, dict(D, monthly_disk_operations=count, outbound_traffic="0"))
    record = replay_screening(content)
    assert record["azure_operations"]["assumed_monthly"] is None
    assert record["azure_operations"]["supplied_monthly"] == int(count)
    assert record["exhausted"] is None


@pytest.mark.parametrize("field,value", [("min_vcpu", "1.00000000000000001"),
                                         ("monthly_disk_operations", "1000000000000.00001"),
                                         ("monthly_disk_operations", "1e-500")])
def test_no_float_rounding_into_whole_inputs(field, value):
    with pytest.raises(ValueError):
        parse_workload({**D, field: value})


def test_exact_tie_and_weight_boundaries():
    form = {**D, **{k: "0" for k in D if k.startswith("weight_")}, "weight_ease": "100"}
    result = screen(run_decision(form), DATA)
    assert result["outcome"] == "tie" and result["gap"] == 0
    assert [r["rank"] for r in result["results"]] == [1, 1, 3]
    ranges = screen(run_decision(D), DATA)["sensitivity"][0]["ranges"]
    assert ranges[1]["lower"] == ranges[1]["upper"] == Fraction(10003, 20353)
    assert not ranges[0]["closed_end"] and not ranges[2]["closed_start"]


def test_unmet_gate_is_not_lost_if_summary_is_absent():
    decision = run_decision(ALL_SCENARIOS["F"]["form"])
    for row in decision["results"]:
        row["failures"] = []
    result = screen(decision, DATA)
    assert result["outcome"] == "excluded"
    assert all(row["failures"] and not row["eligible"] for row in result["results"])
