"""One-way exact sensitivity for the Phase 6 evidence decision."""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations

from dss.data import CRITERIA
from dss.ranking import rank_evidence

ZERO = Fraction(0)
ONE = Fraction(1)


def redistribute(weights: dict, selected: str, weight: Fraction) -> dict:
    """Set one normalized weight and distribute the remainder exactly."""
    if selected not in weights or not ZERO <= weight <= ONE:
        raise ValueError("Select a criterion and a normalized weight from 0 to 1.")
    others = {key: value for key, value in weights.items() if key != selected}
    total = sum(others.values())
    if not total:
        others = dict.fromkeys(others, ONE)
        total = len(others)
    return {
        **{key: value / total * (ONE - weight) for key, value in others.items()},
        selected: weight,
    }


def decision_snapshot(results: list[dict], weights: dict, costs: dict | None = None) -> dict:
    """Evaluate the same hard gates and evidenced scores at an exact weight vector.

    An optional cost map is used only for a separately identified comparison.
    """
    evaluated = []
    for item in results:
        ratings = {entry["key"]: entry["rating"] for entry in item["contributions"]}
        if costs is not None:
            ratings["cost"] = costs.get(item["id"])
        active = {key: rating for key, rating in ratings.items() if weights[key]}
        missing = tuple(key for key, rating in active.items() if rating is None)
        status = "provisional"
        total = None
        if item["eligible"] is False:
            status = "excluded"
        elif item["eligible"] is True and not missing:
            status = "confirmed"
            total = sum((weights[key] * rating for key, rating in active.items()), ZERO)
        evaluated.append({
            "id": item["id"], "name": item["name"], "status": status, "total": total,
            "missing": missing,
        })

    ranked = rank_evidence(evaluated)
    top = [item for item in ranked if item["rank"] == 1]
    if len(top) > 1:
        outcome = "tie"
        label = "Exact tie: " + ", ".join(item["name"] for item in top)
    elif top:
        outcome = "confirmed"
        label = top[0]["name"]
    elif any(item["status"] == "provisional" for item in ranked):
        outcome = "provisional"
        label = "Insufficient evidence to assess ranking stability"
    else:
        outcome = "excluded"
        label = "No eligible alternative"
    return {"results": ranked, "top": top, "outcome": outcome, "label": label}


def signature(snapshot: dict) -> tuple:
    """An outcome is stable when each candidate retains its status and rank."""
    return tuple((item["id"], item["status"], item["rank"], item["missing"] if item["status"] == "provisional" else ())
                 for item in snapshot["results"])


def analyze_dimension(decision: dict, selected: str) -> dict:
    weights = decision["weight_fractions"]

    def evaluate(weight):
        return decision_snapshot(decision["results"], redistribute(weights, selected, weight))

    # Only candidates with all interior active evidence can cross inside (0, 1).
    # Scores are affine there; at either endpoint the active criteria may change.
    middle = evaluate(Fraction(1, 2))
    zero = {item["id"]: item["total"] for item in evaluate(ZERO)["results"]}
    one = {item["id"]: item["total"] for item in evaluate(ONE)["results"]}
    interior = [item["id"] for item in middle["results"] if item["rank"] is not None]
    points = {ZERO, ONE}
    for left, right in combinations(interior, 2):
        intercept = zero[left] - zero[right]
        delta = one[left] - one[right] - intercept
        if delta:
            root = -intercept / delta
            if ZERO < root < ONE:
                points.add(root)

    bounds = sorted(points)
    cells = []
    for index, boundary in enumerate(bounds):
        cells.append({"lower": boundary, "upper": boundary, "closed_start": True,
                      "closed_end": True, **evaluate(boundary)})
        if index + 1 < len(bounds):
            right = bounds[index + 1]
            cells.append({"lower": boundary, "upper": right, "closed_start": False,
                          "closed_end": False, **evaluate((boundary + right) / 2)})

    ranges = []
    for cell in cells:
        if ranges and signature(ranges[-1]) == signature(cell):
            ranges[-1]["upper"] = cell["upper"]
            ranges[-1]["closed_end"] = cell["closed_end"]
        else:
            ranges.append(cell)
    # Scores are sampled internally to infer order; expose only facts valid across the range.
    for cell in ranges:
        for item in cell["results"]:
            item.pop("total")
        cell.pop("top")
    return {"label": dict(CRITERIA)[selected], "key": selected,
            "baseline": weights[selected], "ranges": ranges, "switch_points": bounds[1:-1]}


def analyze_weights(decision: dict) -> list[dict]:
    return [analyze_dimension(decision, key) for key, _ in CRITERIA]
