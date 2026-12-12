import csv
from pathlib import Path

from dss.export import read_evaluation
from scripts.academic_evaluation import build_artifacts


def test_reproducible_tables_and_records(tmp_path):
    a, b = tmp_path / "first", tmp_path / "second"
    outcomes = build_artifacts(a)
    build_artifacts(b)
    assert {file.name: file.read_bytes() for file in a.iterdir()} == {
        file.name: file.read_bytes() for file in b.iterdir()
    }
    assert {name: result["outcome"] for name, result in outcomes.items()} == {
        "A": "excluded", "B": "excluded", "C": "excluded",
        "D": "provisional", "E": "provisional", "F": "excluded",
    }
    for key in ("synthetic-confirmed", "synthetic-tie"):
        record = read_evaluation((a / f"{key}.json").read_bytes())
        assert record["evidence_kind"] == "synthetic_functional"
    with (a / "allowance.csv").open(newline="") as stream:
        costs = {(row["allowance_case"], row["provider"]): row for row in csv.DictReader(stream)
                 if row["scenario"] == "D"}
    assert costs[("Published allowance fully available", "Amazon Web Services")]["total_usd"] == "12.22"
    assert costs[("Published allowance fully used elsewhere", "Amazon Web Services")]["total_usd"] == "14.32"


def test_checked_in_figures_identify_scope_and_omit_generation_dates():
    root = Path(__file__).resolve().parents[1] / "docs/evidence/phase8"
    for filename, caption in (
        ("scenario-costs.svg", "Hatched bars are partial"),
        ("allowance.svg", "Paid tier occupancy"),
        ("synthetic-switch.svg", "No provider observation"),
    ):
        figure = (root / filename).read_text(encoding="utf-8")
        assert caption in figure and "Model " in figure
        assert "<dc:date>" not in figure
