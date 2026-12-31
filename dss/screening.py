"""Screening recommendation from documented team judgement.

This layer sits beside the strict evidence decision and never changes it. It
rates non-cost criteria from public documentation, assumes a disk operations
rate for Azure, and treats a requested certification as a condition to verify.
"""

from __future__ import annotations

import json
from decimal import Decimal
from fractions import Fraction
from pathlib import Path

from dss.catalog import check_date, check_fields, check_source, check_text, require, unique_object
from dss.costing import usd
from dss.data import CRITERIA, ROOT
from dss.mcda import format_hundredths, hundredths
from dss.sensitivity import analyze_weights

JUDGEMENT_FILE = ROOT / "data" / "judgement.v1.json"
CLOSE_CALL = Fraction(1, 10)
SUSTAINED_SHARE = Fraction(4, 5)  # The threshold already used by the strict sustained_cpu rubric.
OPERATIONS_UNIT = Decimal(10_000)

CHECKS = {
    "security": {
        "least_privilege": "The VM can use cloud permissions without stored long-term keys.",
        "disk_encryption": "Boot and data disks are encrypted at rest without any setup.",
        "network_restriction": "The default network rules block SSH from the internet.",
        "audit_export": "Administrative activity is logged without any setup.",
    },
    "scalability": {
        "resize": "The same family offers at least double the vCPU and RAM.",
        "replication": "A managed service can add and remove identical VMs.",
        "traffic_distribution": "Managed load balancing works with that VM group.",
        "size_lifecycle": "No retirement has been announced for this VM size.",
    },
    "performance": {
        "sustained_cpu": "Documented sustained CPU reaches 80% of the requested vCPU count.",
        "cpu_burst": "The VM can burst above its sustained CPU level.",
        "network_bandwidth": "The provider publishes at least 1 Gbps for this size.",
        "disk_iops": "The data disk has a documented baseline of at least 3,000 IOPS.",
    },
    "ease": {
        "browser_access": "An operator can open an SSH session from the web console.",
        "monitoring": "Memory use is reported without installing an agent.",
        "patching": "The provider offers a managed patching service.",
        "recovery": "Disk or VM backups can run on a schedule.",
    },
}


def load_judgement(providers: dict[str, str], path: Path = JUDGEMENT_FILE, *, content: bytes | None = None) -> dict:
    """Load ratings for the given alternative ids and check every source."""
    data = json.loads(path.read_bytes() if content is None else content, object_pairs_hook=unique_object)
    check_fields(data, "judgement", {"schema_version", "judgement_version", "status", "azure_operations", "alternatives"})
    require(data["schema_version"] == 1, "judgement.schema_version", "unsupported schema version")
    check_date(data["judgement_version"].rpartition(".")[0], "judgement.judgement_version")
    check_text(data["status"], "judgement.status")
    operations = data["azure_operations"]
    check_fields(operations, "judgement.azure_operations", {"average_iops", "rationale"})
    require(type(operations["average_iops"]) is int and operations["average_iops"] >= 0,
            "judgement.azure_operations.average_iops", "expected a non-negative whole number")
    for identifier, entry in data["alternatives"].items():
        slot = f"judgement.{identifier}"
        require(identifier in providers, slot, "unknown alternative")
        check_fields(entry, slot, {"sustained_vcpu", "checks"})
        require(Fraction(entry["sustained_vcpu"]) > 0, f"{slot}.sustained_vcpu", "expected a positive quantity")
        check_fields(entry["checks"], f"{slot}.checks", set(CHECKS))
        for criterion, checks in CHECKS.items():
            check_fields(entry["checks"][criterion], f"{slot}.{criterion}", set(checks))
            for name, check in entry["checks"][criterion].items():
                where = f"{slot}.{criterion}.{name}"
                check_fields(check, where, {"met", "finding", "source"})
                # sustained_cpu depends on the workload, so it is computed instead of recorded.
                expected = check["met"] is None if name == "sustained_cpu" else type(check["met"]) is bool
                require(expected, f"{where}.met", "unexpected value")
                check_text(check["finding"], f"{where}.finding")
                check_source(check["source"], providers[identifier], f"{where}.source")
    return data


def screening_cost(item: dict, workload, average_iops: int) -> tuple[Decimal | None, Decimal | None]:
    """Return the monthly cost and any assumed operations charge included in it."""
    estimate = item["cost_estimate"]
    if estimate is None:
        return None, None
    if estimate.complete:
        return estimate.total, None
    unknown = [line for line in estimate.lines if line.amount is None]
    if any(line.rate is None or line.rate_unit != "USD/10,000 operations" for line in unknown):
        return None, None
    operations = Decimal(str(workload.monthly_runtime)) * 3600 * average_iops
    charge = sum((operations / OPERATIONS_UNIT * line.rate for line in unknown), Decimal(0))
    known = sum((line.amount for line in estimate.lines if line.amount is not None), Decimal(0))
    return usd(known + charge), usd(charge)


def rate_checks(entry: dict, workload) -> dict[str, list[dict]]:
    rated = {}
    for criterion, checks in CHECKS.items():
        rated[criterion] = []
        for name, description in checks.items():
            check = entry["checks"][criterion][name]
            met = check["met"]
            if name == "sustained_cpu":
                met = Fraction(entry["sustained_vcpu"]) >= SUSTAINED_SHARE * workload.min_vcpu
            # A documentation point is distinct from measured capability.
            finding_status = "documented" if met else "not_met"
            if name == "network_bandwidth" and not met:
                finding_status = "unpublished"
            if name == "monitoring":
                finding_status = "verify_guest_metrics"
            if name == "size_lifecycle" and met:
                finding_status = "no_notice_found"
            rated[criterion].append({**check, "name": name, "description": description,
                                     "met": met, "finding_status": finding_status})
    return rated


def winner_ranges(ranges: list[dict]) -> list[dict]:
    """Join neighbouring ranges that share the same first place."""
    joined = []
    for row in ranges:
        if joined and joined[-1]["label"] == row["label"]:
            joined[-1]["upper"] = row["upper"]
            joined[-1]["closed_end"] = row["closed_end"]
        else:
            joined.append({key: row[key] for key in ("lower", "upper", "closed_start", "closed_end", "label")})
    return joined


def screen(decision: dict, judgement: dict, *, average_iops: int | None = None) -> dict | None:
    """Rank feasible alternatives, or return None when any alternative has no judgement."""
    if any(item["id"] not in judgement["alternatives"] for item in decision["results"]):
        return None
    inputs, weights = decision["inputs"], decision["weight_fractions"]
    workload, cap = inputs["workload"], inputs["max_budget"]
    if average_iops is None:
        average_iops = judgement["azure_operations"]["average_iops"]

    rows = []
    for item in decision["results"]:
        cost, assumed = screening_cost(item, workload, average_iops)
        failures = list(item["failures"])
        if not failures and cost is not None and cap is not None and cost > Decimal(str(cap)):
            failures.append(f"Estimate of ${cost:.2f} with assumed disk operations exceeds the ${cap:.2f} budget.")
        # A known failure takes precedence over any missing evidence.
        checks = {c["unit"]: c for c in item.get("capacity_checks", [])}
        unresolved = []
        for unit in ("vCPU", "GiB RAM", "GiB storage"):
            check = checks.get(unit)
            if (not check or check.get("status") not in {"met", "unmet"} or check.get("available") is None
                    or check.get("evidence") != "verified"):
                unresolved.append(f"Missing verified capacity evidence for {unit}.")
            elif check["status"] == "unmet" and not failures:
                failures.append(f"Insufficient verified capacity for {unit}.")
        if cost is None and not failures:
            unresolved.append("The monthly screening cost cannot be estimated.")
        eligible = False if failures else None if unresolved else True
        rows.append({"id": item["id"], "name": item["name"], "cost": cost, "assumed_operations": assumed,
                     "failures": failures, "eligible": eligible, "unresolved": unresolved,
                     "status": "excluded" if failures else "unresolved" if unresolved else "screened",
                     "checks": rate_checks(judgement["alternatives"][item["id"]], workload)})

    feasible = [row for row in rows if row["eligible"]]
    lowest = min((row["cost"] for row in feasible), default=None)
    for row in rows:
        ratings = {key: Fraction(1 + sum(check["met"] for check in checks)) for key, checks in row["checks"].items()}
        # Proportional cost utility: twice the lowest price earns half the rating.
        ratings["cost"] = max(Fraction(1), 5 * Fraction(lowest) / Fraction(row["cost"])) if row["eligible"] else None
        row["contributions"] = [
            {"key": key, "label": label, "rating": ratings[key],
             "rating_display": format_hundredths(hundredths(ratings[key])) if ratings[key] is not None else None}
            for key, label in CRITERIA
        ]
        row["total"] = sum((weights[key] * ratings[key] for key, _ in CRITERIA), Fraction(0)) if row["eligible"] else None
        row["total_display"] = format_hundredths(hundredths(row["total"])) if row["eligible"] else None

    rows.sort(key=lambda row: (not row["eligible"], -(row["total"] or 0), row["id"]))
    for row in rows:
        row["rank"] = 1 + sum(other["total"] > row["total"] for other in feasible) if row["eligible"] else None
    leaders = [row for row in feasible if row["rank"] == 1]
    close = [row for row in rows if row["eligible"] and row["rank"] != 1 and leaders[0]["total"] - row["total"] < CLOSE_CALL]
    pending = [row for row in rows if row["eligible"] is None]
    if not leaders:
        outcome = "unresolved" if pending else "excluded"
    else:
        outcome = "tie" if len(leaders) > 1 else "close" if close else "clear"
    gap = rows[0]["total"] - rows[1]["total"] if len(feasible) > 1 else None
    warnings = [
        {"name": row["name"], "finding": check["finding"], "url": check["source"]["url"]}
        for row in leaders + close for check in row["checks"]["scalability"]
        if check["name"] == "size_lifecycle" and not check["met"]
    ]
    result = {"results": rows, "gap": gap, "pending_ids": [row["id"] for row in pending],
              "lifecycle_warnings": warnings, "weight_fractions": weights, "outcome": outcome,
              "winner": leaders[0] if len(leaders) == 1 else None, "leaders": leaders, "close": close,
              "certification": inputs["required_certification"], "average_iops": average_iops,
              "version": judgement["judgement_version"], "status": judgement["status"]}
    result["sensitivity"] = [
        {**dimension, "ranges": winner_ranges(dimension["ranges"])} for dimension in analyze_weights(result)
    ]
    return result
