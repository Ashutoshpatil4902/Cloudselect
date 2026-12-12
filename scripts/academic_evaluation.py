"""Reproduce CloudSelect scenarios and write review-ready tables and figures."""

from __future__ import annotations

import argparse
import csv
import json
import subprocess
import sys
import tempfile
from copy import deepcopy
from dataclasses import replace
from decimal import Decimal
from pathlib import Path

from dss.cost_sensitivity import allowance_study, candidate_set_study
from dss.data import ROOT
from dss.engine import run_decision
from dss.export import canonical_json, evaluation_record, software_revision
from dss.pricing import load_priced_alternatives
from dss.rubrics import RUBRICS, workload_scope
from dss.scenarios import ALL_SCENARIOS, WORKLOAD_SCENARIOS
from dss.workload import parse_workload

# Original evaluation identifiers paired with the current archive commits.
BASES = (
    ("a72a20a13f46812509337f669705ba27d9b475a1", "c0aa51cbec49779337c3d8849c0e459bf29d62ac"),
    ("62a33d5545825fd1b36f4459f5d8cc5da0906702", "10122289307232678b8bdd88dd77f2cad806bbdd"),
)
HISTORICAL_RUN = """
import json
from dss.engine import run_decision
from dss.scenarios import SCENARIOS
try:
    from dss.scenarios import ALL_SCENARIOS as SCENARIOS
except ImportError:
    pass
from scripts.academic_evaluation import comparable_result
print(json.dumps({key: comparable_result(run_decision(spec["form"])) for key, spec in SCENARIOS.items()}))
"""


def comparable_result(decision):
    return {"outcome": decision["outcome"],
            "weights": {key: str(value) for key, value in decision["weight_fractions"].items()},
            "rows": [
        {
            "id": item["id"], "status": item["status"], "rank": item["rank"], "score": str(item["total"]),
            "total": str(item["cost_estimate"].total), "partial": str(item["cost_estimate"].partial_subtotal),
            "criteria": [str(entry["rating"]) for entry in item["contributions"]],
            "failures": item["failures"], "unresolved": item["unknown_constraints"],
        }
        for item in decision["results"]
    ]}


def historical_results():
    historical = {}
    for revision, archive_commit in BASES:
        with tempfile.TemporaryDirectory() as directory:
            tar = subprocess.check_output(["git", "archive", archive_commit], cwd=ROOT, timeout=20)
            subprocess.run(["tar", "-xf", "-"], cwd=directory, input=tar, check=True, timeout=20)
            # Copy the projection only. Imports resolve to the archived decision model.
            program = HISTORICAL_RUN.replace("from scripts.academic_evaluation import comparable_result",
                                             comparable_result_source())
            data = subprocess.check_output([sys.executable, "-c", program], cwd=directory, timeout=20)
        historical[revision] = json.loads(data)
    return historical


def comparable_result_source():
    from inspect import getsource
    return getsource(comparable_result)


def synthetic_demo():
    """Create functional evidence for an exact tie and a one-point preference change."""
    form = {**WORKLOAD_SCENARIOS["D"]["form"]}
    form.update(weight_cost="50", weight_security="50", weight_scalability="0",
                weight_performance="0", weight_ease="0", max_budget="100")
    prototype = load_priced_alternatives()[-1]
    scope = workload_scope(parse_workload(form))
    source = {"url": "https://example.invalid/synthetic", "accessed_on": "2026-12-11",
              "scope": "Synthetic functional fixture. No provider measurement."}
    alternatives = []
    for identifier, count, rate in (("demo-a", 0, "0.01"), ("demo-b", 4, "0.02")):
        row = deepcopy(prototype)
        row.update(id=identifier, name=f"Synthetic {identifier[-1].upper()}", provider="Synthetic",
                   region="Fixture", sku="Fixture", catalog_version="synthetic-demo-1",
                   pricing_version="synthetic-demo-1")
        row["pricing_profile"]["compute"].update(rate=rate, source=source)
        row["criterion_evidence"] = {"security": {
            name: [{"met": index < count, "source": source,
                    "scope": {"sku": "Fixture", "region": "Fixture", "workload": scope}}]
            for index, name in enumerate(RUBRICS["security"])
        }}
        alternatives.append(row)
    tied = run_decision(form, alternatives)
    confirmed = run_decision({**form, "weight_cost": "51", "weight_security": "49"}, alternatives)
    return tied, confirmed


def write_csv(path, header, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def build_artifacts(output: Path, *, history=None, figures=False):
    output.mkdir(parents=True, exist_ok=True)
    priced = load_priced_alternatives()
    decisions = {key: run_decision(spec["form"], priced) for key, spec in ALL_SCENARIOS.items()}
    comparisons = {key: comparable_result(decision) for key, decision in decisions.items()}
    if history is not None:
        for scenarios in history.values():
            assert all(comparisons[key] == expected for key, expected in scenarios.items()), "Historical result changed"
        (output / "historical-comparison.json").write_bytes(
            canonical_json({"accepted": history, "current": comparisons}))
    tied, confirmed = synthetic_demo()
    records = {key: evaluation_record(decision) for key, decision in decisions.items()}
    records.update({"synthetic-tie": evaluation_record(tied, synthetic=True),
                    "synthetic-confirmed": evaluation_record(confirmed, synthetic=True)})
    for key, record in records.items():
        (output / f"{key}.json").write_bytes(canonical_json(record))
    catalog = records["D"]["snapshots"]["catalog"]["version"]
    pricing = records["D"]["snapshots"]["pricing"]["version"]
    context = [software_revision(), catalog, pricing, "See evaluation JSON for scope and exclusions"]
    prefix = ("software_sha256", "catalog", "pricing", "scope_reference")
    write_csv(output / "requirements.csv",
              (*prefix, "scenario", "vcpu", "ram_gib", "disk_quantity", "disk_unit",
               "egress_quantity", "egress_unit", "runtime_hours", "budget_usd", "certification", "weights_percent"),
              ([*context, key, *(record["inputs"]["workload"][field] for field in
                 ("min_vcpu", "min_ram_gib", "storage_capacity", "storage_unit", "outbound_traffic", "traffic_unit",
                  "monthly_runtime")), record["inputs"]["max_budget_usd"], record["inputs"]["required_certification"],
                canonical_json(record["inputs"]["original_weights_percent"]).decode().strip()]
               for key, record in records.items() if not key.startswith("synthetic")))
    write_csv(output / "cost-components.csv",
              (*prefix, "scenario", "provider", "sku", "region", "component", "quantity", "unit",
               "rate", "rate_unit", "amount_usd", "evidence_status", "source", "accessed_on", "assumptions"),
              ([*context, key, item["provider"], item["sku"], item["region"], line["component"], line["quantity"],
                line["quantity_unit"], line["rate"], line["rate_unit"], line["amount"], line["status"],
                (line["source"] or {}).get("url"), (line["source"] or {}).get("accessed_on"), line["assumptions"]]
               for key in decisions for item in records[key]["alternatives"] for line in item["monthly_cost"]["lines"]))
    write_csv(output / "outcomes.csv",
              (*prefix, "scenario", "provider", "total_usd", "partial_usd", "budget_status", "status",
               "rank", "outcome", "criterion_statuses", "cost_utility_and_anchors"),
              ([*context, key, item["provider"], item["monthly_cost"]["total"], item["monthly_cost"]["partial_subtotal"],
                item["budget_status"], item["status"], item["rank"], records[key]["outcome"],
                ", ".join(entry["status"] for entry in item["criteria"]), item["criteria"][0]["notes"]]
               for key in decisions for item in records[key]["alternatives"]))
    write_csv(output / "stability.csv",
              (*prefix, "scenario", "evidence_kind", "criterion", "lower_fraction", "upper_fraction",
               "lower_included", "upper_included", "outcome", "recommendation"),
              ([context[0], record["snapshots"]["catalog"]["version"], record["snapshots"]["pricing"]["version"],
                context[-1], key, record["evidence_kind"], dimension["key"], str(row["lower"]), str(row["upper"]),
                row["closed_start"], row["closed_end"], row["outcome"], row["label"]]
               for key, record in records.items() for dimension in record["sensitivity"] for row in dimension["ranges"]))
    studies = {key: candidate_set_study(decision) for key, decision in decisions.items()}
    billing = []
    for key, spec in ALL_SCENARIOS.items():
        for variant in allowance_study(spec["form"], priced, decisions[key]):
            for item in variant["decision"]["results"]:
                cost = item["cost_estimate"]
                billing.append([key, variant["label"], item["provider"], cost.total, cost.partial_subtotal,
                                item["budget_status"], item["contributions"][0]["rating"], item["status"]])
    write_csv(output / "allowance.csv",
              (*prefix, "scenario", "allowance_case", "provider", "total_usd", "partial_usd",
               "budget_status", "cost_rating", "status"), ([*context, *row] for row in billing))
    first, second = tied["results"]
    near_and_outlier = [
        {**base, "id": identifier, "name": label,
         "cost_estimate": replace(base["cost_estimate"], total=Decimal(amount))}
        for base, identifier, label, amount in ((first, "a", "Synthetic A", "50.00"),
            (second, "b", "Synthetic B", "50.01"), (first, "c", "Synthetic outlier", "100.00"))
    ]
    (output / "candidate-sets.json").write_bytes(canonical_json({
        "software_sha256": context[0], "catalog": catalog, "pricing": pricing,
        "scope": context[-1], "provider_catalog_evaluation": studies,
        "synthetic_functional": {
            "tie_fixture": candidate_set_study(tied),
            "near_prices_and_outlier": candidate_set_study({**tied, "results": near_and_outlier}),
        },
    }))
    if figures:
        from scripts.academic_figures import plot_figures
        plot_figures(output, records, billing, context)
    return comparisons


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--historical", action="store_true", help="Compare against both accepted Git commits.")
    parser.add_argument("--figures", action="store_true", help="Generate SVG figures using matplotlib.")
    args = parser.parse_args()
    build_artifacts(args.output, history=historical_results() if args.historical else None, figures=args.figures)


if __name__ == "__main__":
    main()
