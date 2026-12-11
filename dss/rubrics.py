"""Workload-scoped evidence requirements for non-cost criteria."""

from fractions import Fraction

from dss.workload import UNIT_BYTES, Workload


RUBRICS = {
    "security": {
        "least_privilege": "Named administrators use role-based access without standing owner permissions.",
        "disk_encryption": "Boot and data disks are encrypted at rest in the evaluated configuration.",
        "network_restriction": "Administrative ingress is default-deny and only the documented operator sources can connect.",
        "audit_export": "An administrative role change and an access denial both reach the configured audit destination.",
    },
    "scalability": {
        "resize": "A documented upgrade in the same region can at least double vCPU and RAM.",
        "replication": "A second instance of the same size can run in parallel in the target region.",
        "traffic_distribution": "A documented routing method can distribute the same workload across both instances.",
        "scale_rehearsal": "A two-instance rehearsal serves 1.5 times the one-instance load under the same latency and error limits.",
    },
    "performance": {
        "sustained_cpu": "After burst credits are exhausted, sustained capacity reaches 80% of the requested vCPU count.",
        "response_latency": "The reference workload has a p95 response latency of 200 ms or less.",
        "request_throughput": "The reference workload handles at least 50 successful requests per second per requested vCPU with at most 1% errors.",
        "storage_latency": "The reference workload's persistent data disk has p95 read latency of 20 ms or less.",
    },
    "ease": {
        "deployment": "An operator completes a repeatable, documented Linux setup without provider support.",
        "monitoring": "An operator diagnoses a seeded service fault using the documented logs and metrics.",
        "patching": "An operator completes documented patching and restarts the service within 15 minutes.",
        "recovery": "An operator restores the service and its test data from the documented recovery workflow within 60 minutes.",
    },
}


def workload_scope(workload: Workload) -> str:
    """Identify technical requirements without persisting workload notes."""
    storage = Fraction(str(workload.storage_capacity))
    traffic = Fraction(str(workload.outbound_traffic))

    return (
        f"v1:{workload.min_vcpu}vcpu:{Fraction(str(workload.min_ram_gib))}GiB:"
        f"{storage * UNIT_BYTES[workload.storage_unit]}B:"
        f"{traffic * UNIT_BYTES[workload.traffic_unit]}B:"
        f"{Fraction(str(workload.monthly_runtime))}h"
    )


def evaluate_rubric(alternative: dict, key: str, workload: Workload) -> dict:
    observations = alternative.get("criterion_evidence", {}).get(key, {})
    scope = {
        "sku": alternative.get("sku"),
        "region": alternative.get("region"),
        "workload": workload_scope(workload),
    }
    checks = []
    for name, description in RUBRICS[key].items():
        matching = [item for item in observations.get(name, ()) if item["scope"] == scope]
        values = {item["met"] for item in matching}
        state = "conflicting" if len(values) > 1 else "unknown" if not values else "met" if True in values else "unmet"
        checks.append({
            "description": description,
            "state": state,
            "observations": matching,
        })
    states = {check["state"] for check in checks}
    if "conflicting" in states:
        return {"status": "conflicting", "rating": None, "notes": "Scoped observations disagree.", "checks": checks}
    if "unknown" in states:
        return {"status": "unknown", "rating": None, "notes": "Required scoped observations are missing.", "checks": checks}
    rating = 1 + sum(check["state"] == "met" for check in checks)
    return {"status": "verified", "rating": Fraction(rating), "notes": "1 plus the number of met checks.", "checks": checks}
