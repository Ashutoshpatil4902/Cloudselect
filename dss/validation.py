"""Finite decimal input shared by the decision and workload models."""

import re
from math import isfinite


DECIMAL_INPUT = re.compile(r"-?(?:[0-9]+(?:\.[0-9]+)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?")


def parse_number(raw, field_label: str) -> float:
    text = str(raw).strip()
    if not text:
        raise ValueError(f"{field_label} is empty. Enter a number.")
    try:
        value = float(text)
    except ValueError:
        raise ValueError(f"{field_label} must be a number, not '{text}'.") from None
    if not isfinite(value):
        raise ValueError(f"{field_label} must be a finite number.")
    if not DECIMAL_INPUT.fullmatch(text):
        raise ValueError(f"{field_label} must be a number, not '{text}'.")
    return value
