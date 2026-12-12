"""Rehearse request latency measurement against a local, single-process Flask API."""

import argparse
import csv
import json
import math
import os
import platform
import statistics
import time
from http.client import HTTPConnection
from importlib.metadata import version
from pathlib import Path
from urllib.parse import urlencode

from dss.scenarios import WORKLOAD_SCENARIOS


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--port", type=int, default=5088)
    parser.add_argument("--seconds", type=int, default=30)
    parser.add_argument("--rate", type=int, default=50)
    parser.add_argument("--repeats", type=int, default=3)
    args = parser.parse_args()
    if min(args.seconds, args.rate, args.repeats) < 1:
        parser.error("Use positive duration, rate and repetitions.")
    body = urlencode({key: value for key, value in WORKLOAD_SCENARIOS["D"]["form"].items()
                      if key not in {"scenario", "workload_notes"}})
    target = "/evaluation/export"
    headers = {"Content-Type": "application/x-www-form-urlencoded"}
    client = HTTPConnection("127.0.0.1", args.port, timeout=5)

    def request():
        started = time.perf_counter_ns()
        try:
            client.request("POST", target, body, headers)
            response = client.getresponse()
            size = len(response.read())
            status = response.status
        except (OSError, TimeoutError):
            client.close()
            status, size = 0, 0
        return status, size, time.perf_counter_ns() - started

    for _ in range(20):
        if request()[0] != 200:
            raise RuntimeError("Warm-up did not receive a successful evaluation export.")
    args.output.mkdir(parents=True, exist_ok=True)
    windows = []
    with (args.output / "requests.csv").open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(("window", "request", "status", "response_bytes", "latency_ns", "late_ns"))
        for window in range(1, args.repeats + 1):
            start = time.perf_counter_ns()
            values = []
            late = []
            errors = 0
            for index in range(args.seconds * args.rate):
                target_time = start + index * 1_000_000_000 // args.rate
                delay = target_time - time.perf_counter_ns()
                if delay > 0:
                    time.sleep(delay / 1e9)
                lag = max(0, time.perf_counter_ns() - target_time)
                status, size, elapsed = request()
                writer.writerow((window, index + 1, status, size, elapsed, lag))
                if status == 200:
                    values.append(elapsed / 1e6)
                else:
                    errors += 1
                late.append(lag / 1e6)
            values.sort()
            elapsed_seconds = (time.perf_counter_ns() - start) / 1e9
            windows.append({"window": window, "successful": len(values), "errors": errors,
                            "elapsed_seconds": elapsed_seconds,
                            "successful_per_second": len(values) / max(args.seconds, elapsed_seconds),
                            "median_ms": statistics.median(values) if values else None,
                            "p95_ms": values[math.ceil(0.95 * len(values)) - 1] if values else None,
                            "max_start_lag_ms": max(late)})
    client.close()
    report = {
        "classification": "local measurement only", "endpoint": target,
        "workload": {key: value for key, value in WORKLOAD_SCENARIOS["D"]["form"].items()
                     if key != "workload_notes"},
        "system": platform.system(), "os_version": platform.mac_ver()[0] or platform.release(),
        "machine": platform.machine(), "logical_cpu_count": os.cpu_count(),
        "python": platform.python_version(), "flask": version("Flask"), "werkzeug": version("Werkzeug"),
        "planned_window_seconds": args.seconds, "offered_per_second": args.rate,
        "warmup_requests": 20, "timer": "time.perf_counter_ns", "windows": windows,
    }
    (args.output / "summary.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n",
                                              encoding="utf-8")
    print(json.dumps(windows))


if __name__ == "__main__":
    main()
