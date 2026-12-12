from __future__ import annotations

from decimal import Decimal

from dss.costing import CostEstimate
from dss.validation import parse_number
from dss.workload import Workload


def evaluate_capacity(alternative: dict, workload: Workload) -> list[dict]:
    """Use only capacity fields accompanied by a source and evidence status."""
    sourced = alternative.get("normalized_capacity")
    checks = []
    for name, field, required, unit in (
        ("vcpu", "capacity_vcpu", workload.min_vcpu, "vCPU"),
        ("ram", "capacity_ram_gib", workload.min_ram_gib, "GiB RAM"),
        ("storage", "capacity_storage_gib", workload.storage_gib, "GiB storage"),
    ):
        if sourced is not None:
            measurement = sourced[name]
            available = measurement["value"]
            evidence = measurement["status"]
            source = measurement["source"]
        else:
            available = None
            source = str(alternative.get("capacity_source") or "").strip()
            evidence = alternative.get("capacity_evidence_status")
            if source and evidence in {"verified", "illustrative"}:
                try:
                    value = parse_number(alternative.get(field, ""), unit)
                except ValueError:
                    pass
                else:
                    if value > 0 and (name != "vcpu" or value.is_integer()):
                        available = value

        status = "unknown" if available is None else "met" if available >= required else "unmet"
        checks.append({
            "status": status,
            "required": required,
            "available": available,
            "unit": unit,
            "evidence": evidence if available is not None else None,
            "source": source,
        })
    return checks


def evaluate_eligibility(
    alternative: dict,
    max_budget: float | None,
    required_certification: str | None,
    workload: Workload | None = None,
    cost: CostEstimate | None = None,
    *,
    allow_illustrative: bool = True,
) -> dict:
    failures = []
    unknowns = []
    budget_status = "Not required"
    if max_budget is not None:
        budget_status = "Within cap"
        cap = Decimal(str(max_budget))
        if cost is not None:
            if cost.total is not None:
                if cost.total > cap:
                    budget_status = "Exceeds cap"
                    failures.append(f"Scoped monthly estimate ${cost.total:.2f} exceeds the maximum budget of ${cap:.2f}.")
            elif cost.partial_subtotal is not None and cost.partial_subtotal > cap:
                budget_status = "Exceeds cap"
                failures.append(
                    f"Known monthly charges alone exceed the budget under this scope "
                    f"(${cost.partial_subtotal:.2f} against ${cap:.2f}). The estimate is incomplete."
                )
            else:
                budget_status = "Unknown"
                unknowns.append("Budget fit is unknown because required monthly charges remain unavailable.")
        else:
            monthly_cost = alternative.get("monthly_cost_usd") if allow_illustrative else None
            if monthly_cost is None:
                budget_status = "Unknown"
                unknowns.append("Budget fit is unknown because no comparable monthly price is available.")
            elif Decimal(str(monthly_cost)) > cap:
                budget_status = "Exceeds cap"
                failures.append(
                    f"Monthly estimate ${monthly_cost:.2f} exceeds the maximum budget of ${cap:.2f}."
                )

    required = (required_certification or "").strip()
    if required and (not allow_illustrative or alternative.get("certification", {}).get("status") == "unavailable"):
        unknowns.append(f"Evidence of deployment compliance with {required} is unavailable.")
    elif required and required not in alternative["certifications"]:
        listed = ", ".join(alternative["certifications"]) or "none recorded"
        failures.append(
            f"Required security condition '{required}' is not in the documented "
            f"certifications ({listed})."
        )

    checks = evaluate_capacity(alternative, workload) if workload is not None else []
    for check in checks:
        if check["status"] == "unmet" and (allow_illustrative or check["evidence"] == "verified"):
            context = " (illustrative evidence)" if check["evidence"] == "illustrative" else ""
            failures.append(
                f"Requires {check['required']:g} {check['unit']},"
                f" but evidence lists {check['available']:g}{context}."
            )

    confirmed = not unknowns and all(
        check["status"] == "met" and check["evidence"] == "verified" for check in checks
    )
    return {
        "eligible": False if failures else True if confirmed else None,
        "capacity_checks": checks,
        "budget_status": budget_status,
        "failures": failures,
        "unknown_constraints": unknowns,
    }
