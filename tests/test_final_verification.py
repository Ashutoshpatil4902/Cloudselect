import re
from copy import deepcopy
from pathlib import Path

import pytest

from app import app
from dss.engine import run_decision
from dss.export import canonical_json, digest, evaluation_record, read_evaluation
from dss.scenarios import WORKLOAD_SCENARIOS
from scripts.academic_evaluation import synthetic_demo
from scripts.verify_evaluation import verify

ARTIFACTS = Path(__file__).resolve().parents[1] / "docs/evidence/phase8"
FORM = WORKLOAD_SCENARIOS["D"]["form"]


@pytest.mark.parametrize("filename", ["A", "B", "C", "D", "E", "F", "synthetic-tie", "synthetic-confirmed"])
def test_all_published_v1_exports_remain_valid(filename):
    assert read_evaluation((ARTIFACTS / f"{filename}.json").read_bytes())["schema"] == "cloudselect.evaluation/1"


@pytest.mark.parametrize(("path", "replacement"), [
    (("inputs", "workload", "min_vcpu"), True),
    (("inputs", "original_weights_percent", "cost"), "5e1"),
    (("inputs", "normalized_weights", "cost"), "2/4"),
    (("inputs", "normalized_weights", "cost"), "3/4"),
    (("snapshots", "catalog", "file_sha256"), "not-a-hash"),
    (("alternatives", 0, "capacity_checks", 0, "available"), "0"),
    (("alternatives", 0, "capacity_checks", 0, "source", "url"), "https://example.invalid/"),
    (("alternatives", 0, "certification_evidence", "status"), "verified"),
    (("alternatives", 0, "budget_status"), "Unknown"),
    (("alternatives", 0, "monthly_cost", "total"), "10.00"),
    (("alternatives", 0, "monthly_cost", "lines", 0, "quantity"), "0"),
    (("alternatives", 0, "criteria", 0, "contribution"), "2/1"),
    (("alternatives", 0, "criteria", 1, "checks", 0, "state"), "met"),
    (("alternatives", 0, "status"), "confirmed"),
    (("alternatives", 0, "rank"), 1),
    (("sensitivity", 0, "ranges", 0, "closed_start"), False),
    (("sensitivity", 0, "ranges", 0, "lower"), "1/2"),
    (("recommendation_ids",), ["aws_t3_medium"]),
])
def test_malformed_nested_claims_fail_even_with_recomputed_input_digest(path, replacement):
    record = read_evaluation((ARTIFACTS / "D.json").read_bytes())
    node = record
    for part in path[:-1]:
        node = node[part]
    node[path[-1]] = replacement
    record["inputs_sha256"] = digest(canonical_json(record["inputs"]))
    with pytest.raises(ValueError):
        read_evaluation(canonical_json(record))


def test_independent_recomputation_distinguishes_invalid_mismatch_and_unavailable():
    raw = canonical_json(evaluation_record(run_decision(FORM)))
    assert verify(raw, historical=False) == "verified"
    record = read_evaluation(raw)
    record["assumptions"][0] = "A plausible but altered assumption."
    tampered = canonical_json(record)
    assert read_evaluation(tampered)
    assert verify(tampered, historical=False) == "mismatch"
    record["software_sha256"] = "0" * 64
    assert verify(canonical_json(record), historical=False) == "unavailable"
    record["software_sha256"] = "bad"
    assert verify(canonical_json(record), historical=False) == "invalid"


def test_recomputation_detects_synthetic_score_tampering():
    tied, confirmed = synthetic_demo()
    assert verify(canonical_json(evaluation_record(tied, synthetic=True)), historical=False) == "verified"
    record = read_evaluation(canonical_json(evaluation_record(confirmed, synthetic=True)))
    record["alternatives"][0]["score_exact"] = "4/1"
    assert verify(canonical_json(record), historical=False) == "invalid"


def page_digest(page):
    return re.search(rb'name="evaluation_digest" value="([a-f0-9]{64})"', page).group(1).decode()


def test_page_download_matches_exact_displayed_record():
    with app.test_client() as client:
        for form in (FORM, {**FORM, "weight_cost": "100", "weight_security": "0", "weight_performance": "0",
                            "weight_ease": "0", "weight_scalability": "0"}):
            page = client.post("/results", data=form)
            downloaded = client.post("/evaluation/export", data={**form, "evaluation_digest": page_digest(page.data)})
            exported = read_evaluation(downloaded.data)
            assert downloaded.status_code == 200 and digest(downloaded.data) == page_digest(page.data)
            for item in exported["alternatives"]:
                assert item["name"].encode() in page.data
                cost = item["monthly_cost"]
                assert (cost["total"] or cost["partial_subtotal"]).encode() in page.data
                assert len(item["capacity_checks"]) == 3
                if item["score_display"]:
                    assert item["score_display"].encode() in page.data
            for dimension in exported["sensitivity"]:
                assert f"{dimension['label']} stability ranges".encode() in page.data


def test_snapshot_swap_rejects_stale_page_with_recovery_and_no_notes(monkeypatch):
    from app import snapshot_files

    catalog, book, fingerprints = snapshot_files()
    state = [(catalog, book, fingerprints)]
    monkeypatch.setattr("app.snapshot_files", lambda: state[0])
    with app.test_client() as client:
        form = {**FORM, "workload_notes": "private phase nine"}
        page = client.post("/results", data=form)
        next_book = deepcopy(book)
        next_book["pricing_version"] = "2026-12-11.3"
        state[0] = (catalog, next_book, {**fingerprints, "pricing": "0" * 64})
        response = client.post("/evaluation/export", data={**form, "evaluation_digest": page_digest(page.data)})
        assert response.status_code == 409 and b"Recalculate and review" in response.data
        assert b"private phase nine" not in response.data
        assert "Content-Disposition" not in response.headers


def test_valid_v1_accepts_subnormal_traffic_and_zero_weight():
    form = {**FORM, "outbound_traffic": "5e-324", "weight_cost": "50",
            "weight_ease": "25", "weight_security": "15", "weight_performance": "10",
            "weight_scalability": "0"}
    record = read_evaluation(canonical_json(evaluation_record(run_decision(form))))
    assert record["inputs"]["workload"]["outbound_traffic"].endswith("5")
    assert record["inputs"]["normalized_weights"]["scalability"] == "0/1"
