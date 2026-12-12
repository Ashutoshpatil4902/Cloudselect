"""Summarize the Phase 8 sequential local pilot from the retained raw samples."""

import csv
import json
import math
import statistics
from collections import defaultdict
from pathlib import Path

from dss.data import ROOT


def summarize(directory):
    manifest = json.loads((directory / "summary.json").read_text(encoding="utf-8"))
    by_window = defaultdict(list)
    with (directory / "requests.csv").open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            by_window[int(row["window"])].append(row)

    def latency_summary(samples):
        values = sorted(int(row["latency_ns"]) for row in samples if row["status"] == "200")
        lag = sorted(int(row["late_ns"]) for row in samples)
        return {
            "successful": len(values), "errors": len(samples) - len(values),
            "median_ms": statistics.median(values) / 1e6,
            "p95_ms": nearest_rank(values, 0.95) / 1e6,
            "min_ms": min(values) / 1e6, "max_ms": max(values) / 1e6,
            "lag_median_ms": statistics.median(lag) / 1e6,
            "lag_p95_ms": nearest_rank(lag, 0.95) / 1e6,
            "lag_max_ms": max(lag) / 1e6,
        }

    pooled = latency_summary([sample for samples in by_window.values() for sample in samples])
    windows = []
    for entry in manifest["windows"]:
        number = entry["window"]
        effective_seconds = max(manifest["planned_window_seconds"], entry["elapsed_seconds"])
        stats = latency_summary(by_window[number])
        windows.append({"window": number, **stats, "effective_seconds": effective_seconds,
                        "successful_per_second": stats["successful"] / effective_seconds})
    pooled["successful_per_second"] = pooled["successful"] / sum(window["effective_seconds"] for window in windows)
    variability = {}
    for key in ("median_ms", "p95_ms", "lag_p95_ms", "successful_per_second"):
        values = [entry[key] for entry in windows]
        variability[key] = {"minimum": min(values), "maximum": max(values),
                            "sample_standard_deviation": statistics.stdev(values)}
    return {"classification": "local measurement only", "pooled": pooled, "windows": windows,
            "between_window_variability": variability}


def nearest_rank(values, probability):
    return values[math.ceil(probability * len(values)) - 1]


if __name__ == "__main__":
    print(json.dumps(summarize(ROOT / "docs/evidence/phase8/local-pilot"), sort_keys=True, indent=2))
