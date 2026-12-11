from __future__ import annotations

from math import isfinite

from dss.data import CRITERIA, NOTE_FIELDS, SCORE_FIELDS


WEIGHT_TOTAL = 100
WEIGHT_TOTAL_TOLERANCE = 0.01


def normalise_weights(weights: dict[str, float]) -> dict[str, float]:
    values = {}
    total = 0.0
    for key, label in CRITERIA:
        value = float(weights[key])
        if not isfinite(value) or not 0 <= value <= WEIGHT_TOTAL:
            raise ValueError(f"{label} weight must be between 0 and {WEIGHT_TOTAL}%.")
        values[key] = value
        total += value

    if not WEIGHT_TOTAL - WEIGHT_TOTAL_TOLERANCE <= total <= WEIGHT_TOTAL + WEIGHT_TOTAL_TOLERANCE:
        raise ValueError(f"Weights must sum to 100%. Received {total:.2f}%.")
    return {key: value / WEIGHT_TOTAL for key, value in values.items()}


def score_alternative(alternative: dict, weight_fractions: dict[str, float]) -> dict:
    contributions = []
    total = 0.0
    for key, label in CRITERIA:
        rating = int(alternative[SCORE_FIELDS[key]])
        if rating < 1 or rating > 5:
            raise ValueError(f"{label} rating must be between 1 and 5.")
        contribution = weight_fractions[key] * rating
        total += contribution
        contributions.append(
            {
                "key": key,
                "label": label,
                "weight_percent": round(weight_fractions[key] * 100, 2),
                "rating": rating,
                "contribution": round(contribution, 4),
                "notes": alternative[NOTE_FIELDS[key]],
            }
        )
    return {
        "total": round(total, 4),
        "contributions": contributions,
    }
