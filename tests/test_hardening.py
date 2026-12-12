import runpy
from html.parser import HTMLParser

import pytest
from flask import Flask

from app import app
from dss.data import DEFAULT_WEIGHTS, load_illustrative_alternatives
from dss.engine import run_decision
from dss.scenarios import SCENARIOS, sensitivity_table
from dss.scoring import normalise_weights
from dss.workload import DEFAULT_WORKLOAD_FORM


@pytest.fixture
def client():
    return app.test_client()


@pytest.mark.parametrize("route_method", ["get", "post"])
@pytest.mark.parametrize("field", ["max_budget", "weight_cost"])
@pytest.mark.parametrize("value", ["nan", "inf", "-Infinity", "1e999"])
def test_non_finite_request_numbers_are_rejected(client, route_method, field, value):
    submit = getattr(client, route_method)
    params = {"query_string" if route_method == "get" else "data": {**DEFAULT_WORKLOAD_FORM, field: value}}
    response = submit("/results", **params)
    assert response.status_code == 400
    assert b"must be a finite number" in response.data


@pytest.mark.parametrize(
    ("fields", "message"),
    [
        ({"max_budget": "0"}, b"Maximum budget must be greater than 0"),
        ({"max_budget": "-0.01"}, b"Maximum budget must be greater than 0"),
        ({"max_budget": "2_0"}, b"Maximum budget must be a number"),
        ({"weight_cost": "-1", "weight_security": "56"}, b"weight must be between 0 and 100%"),
        ({"weight_cost": "100.005"}, b"weight must be between 0 and 100%"),
        ({"weight_cost": ""}, b"Estimated cost weight is empty"),
        ({"weight_cost": "30.011"}, b"Weights must sum to 100%"),
        ({"required_certification": "Unsupported"}, b"Choose a supported certification"),
    ],
)
def test_invalid_ranges_and_certification(client, fields, message):
    response = client.post("/results", data={**DEFAULT_WORKLOAD_FORM, **fields})
    assert response.status_code == 400
    assert message in response.data


@pytest.mark.parametrize("weight", ["29.99", "30.01"])
def test_weight_tolerance_endpoints_are_accepted(client, weight):
    response = client.post("/results", data={**DEFAULT_WORKLOAD_FORM, "weight_cost": weight, "max_budget": ""})
    assert response.status_code == 200
    assert b"No cap" in response.data


def test_weight_bounds_are_accepted_with_unavailable_budget_evidence(client):
    form = {f"weight_{key}": 0 for key in DEFAULT_WEIGHTS}
    form.update(DEFAULT_WORKLOAD_FORM)
    form.update(weight_cost=100, max_budget="80", required_certification="SOC 2")
    response = client.post("/results", data=form)
    assert response.status_code == 200
    assert b"Google Compute Engine e2-medium" in response.data
    assert b"Budget fit is unknown" in response.data
    assert b"No alternative meets your hard rules" not in response.data


@pytest.mark.parametrize("value", [float("nan"), float("inf"), float("-inf")])
def test_direct_scoring_validation_rejects_non_finite_weights(value):
    with pytest.raises(ValueError, match="between 0 and 100"):
        normalise_weights({**DEFAULT_WEIGHTS, "cost": value})


@pytest.mark.parametrize(
    ("key", "winner", "score", "sweep"),
    [
        ("A", "gcp_e2_medium", 4.45, ["aws_t3_medium"] + ["gcp_e2_medium"] * 3),
        ("B", "aws_t3_medium", 4.40, ["aws_t3_medium"] * 4),
        ("C", "aws_t3_medium", 4.40, ["aws_t3_medium"] * 2 + ["gcp_e2_medium"] * 2),
    ],
)
def test_preset_recommendations_and_sensitivity_are_preserved(key, winner, score, sweep):
    form = SCENARIOS[key]["form"]
    alternatives = load_illustrative_alternatives()
    result = run_decision(form, alternatives, mode="illustrative")["winner"]
    assert (result["id"], result["total"]) == (winner, score)
    assert [row["top_id"] for row in sensitivity_table(form, alternatives, mode="illustrative")] == sweep


def test_sensitivity_uses_default_weights_for_partial_submissions():
    full_form = {f"weight_{key}": value for key, value in DEFAULT_WEIGHTS.items()}
    assert sensitivity_table(full_form) == sensitivity_table({"weight_cost": "30"})


class EditFormParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_edit_form = False
        self.form_attributes = {}
        self.fields = {}
        self.urls = []
        self.edit_buttons = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        self.urls.extend(value for key, value in attrs if key in {"href", "action", "formaction"})
        if tag == "form" and attributes.get("id") == "edit-requirements":
            self.form_attributes = attributes
            self.in_edit_form = True
        if tag == "input" and self.in_edit_form:
            self.fields[attributes["name"]] = attributes["value"]
        if tag == "button" and attributes.get("form") == "edit-requirements":
            self.edit_buttons.append(attributes)

    def handle_endtag(self, tag):
        if tag == "form":
            self.in_edit_form = False


@pytest.mark.parametrize(("budget", "button_count"), [("80", 1), ("5", 2)])
def test_edit_requirements_preserves_inputs_without_notes_in_urls(client, budget, button_count):
    notes = 'private-note-marker & "quoted"\nline two'
    response = client.post("/results", data={**DEFAULT_WORKLOAD_FORM, "min_vcpu": "3" if button_count == 2 else "2",
                                          "workload_notes": notes, "max_budget": budget})
    assert response.status_code == 200
    parsed = EditFormParser()
    parsed.feed(response.get_data(as_text=True))
    assert all("private-note-marker" not in url for url in parsed.urls)
    assert parsed.form_attributes["method"] == "post"
    assert parsed.form_attributes["action"] == "/"
    assert len(parsed.edit_buttons) == button_count
    assert parsed.fields["workload_notes"] == notes
    assert parsed.fields["max_budget"] == budget
    expected_workload = {**DEFAULT_WORKLOAD_FORM, "min_vcpu": "3" if button_count == 2 else "2"}
    assert all(parsed.fields[name] == value for name, value in expected_workload.items())
    edited = client.post(parsed.form_attributes["action"], data=parsed.fields)
    assert edited.status_code == 200
    assert b'private-note-marker &amp; &#34;quoted&#34;\nline two' in edited.data


@pytest.mark.parametrize("path", ["/", "/results"])
def test_workload_notes_are_ignored_in_get_queries(client, path):
    response = client.get(path, query_string={"workload_notes": "private-note-marker"})
    assert response.status_code == 200
    assert b"private-note-marker" not in response.data


@pytest.mark.parametrize(("debug_env", "expected"), [(None, False), ("1", True)])
def test_startup_debug_requires_opt_in(monkeypatch, debug_env, expected):
    options = {}
    monkeypatch.delenv("FLASK_DEBUG", raising=False)
    monkeypatch.delenv("CLOUDSELECT_SECRET_KEY", raising=False)
    monkeypatch.delenv("HOST", raising=False)
    if debug_env is not None:
        monkeypatch.setenv("FLASK_DEBUG", debug_env)
    monkeypatch.setattr(Flask, "run", lambda self, **kwargs: options.update(kwargs))
    config = runpy.run_module("app", run_name="__main__")["app"].config
    assert options["debug"] is expected
    assert options["host"] == "127.0.0.1"
    assert config["SECRET_KEY"] is None


def test_explicit_secret_configuration_is_supported(monkeypatch):
    monkeypatch.setenv("CLOUDSELECT_SECRET_KEY", "synthetic-test-secret")
    assert runpy.run_module("app")["app"].secret_key == "synthetic-test-secret"
