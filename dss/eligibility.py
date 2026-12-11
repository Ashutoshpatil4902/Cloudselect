from __future__ import annotations

from dss.validation import parse_number
from dss.workload import Workload


def evaluate_capacity(alternative: dict, workload: Workload) -> list[dict]:
    """Use only capacity fields accompanied by a source and evidence status."""
    source = str(alternative.get("capacity_source") or "").strip()
    evidence = alternative.get("capacity_evidence_status")
    comparable = bool(source) and evidence in {"verified", "illustrative"}
    checks = []
    for field, required, unit in (
        ("capacity_vcpu", workload.min_vcpu, "vCPU"),
        ("capacity_ram_gib", workload.min_ram_gib, "GiB RAM"),
        ("capacity_storage_gib", workload.storage_gib, "GiB storage"),
    ):
        available = None
        if comparable:
            try:
                value = parse_number(alternative.get(field, ""), unit)
            except ValueError:
                pass
            else:
                if value > 0 and (field != "capacity_vcpu" or value.is_integer()):
                    available = value

        status = "unknown" if available is None else "met" if available >= required else "unmet"
        checks.append({
            "status": status,
            "required": required,
            "available": available,
            "unit": unit,
            "evidence": evidence if available is not None else None,
            "source": source if available is not None else None,
        })
    return checks


def evaluate_eligibility(
    alternative: dict,
    max_budget: float | None,
    required_certification: str | None,
    workload: Workload | None = None,
) -> dict:
    failures = []

    if max_budget is not None and alternative["monthly_cost_usd"] > max_budget:
        failures.append(
            f"Monthly estimate ${alternative['monthly_cost_usd']:.2f} exceeds the "
            f"maximum budget of ${max_budget:.2f}."
        )

    required = (required_certification or "").strip()
    if required and required not in alternative["certifications"]:
        listed = ", ".join(alternative["certifications"]) or "none recorded"
        failures.append(
            f"Required security condition '{required}' is not in the documented "
            f"certifications ({listed})."
        )

    checks = evaluate_capacity(alternative, workload) if workload is not None else []
    for check in checks:
        if check["status"] == "unmet":
            context = " (illustrative evidence)" if check["evidence"] == "illustrative" else ""
            failures.append(
                f"Requires {check['required']:g} {check['unit']},"
                f" but evidence lists {check['available']:g}{context}."
            )

    confirmed = all(check["status"] == "met" and check["evidence"] == "verified" for check in checks)
    return {
        "eligible": False if failures else True if confirmed else None,
        "capacity_checks": checks,
        "failures": failures,
    }
