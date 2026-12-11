"""Structured, validated requirements used by every alternative."""

from dataclasses import dataclass
from typing import Literal, Mapping

from dss.validation import parse_number


CapacityUnit = Literal["GB", "GiB"]
UNIT_BYTES = {"GB": 10**9, "GiB": 2**30}
ESTIMATION_MONTH_HOURS = 730


@dataclass(frozen=True)
class WorkloadField:
    name: str
    label: str
    minimum: float
    maximum: float
    default: str
    step: str = "any"
    unit: str = ""
    unit_field: str = ""


WORKLOAD_FIELDS = (
    WorkloadField("min_vcpu", "Minimum vCPU", 1, 1024, "2", step="1"),
    WorkloadField("min_ram_gib", "Minimum RAM", 0.25, 16_384, "4", unit="GiB"),
    WorkloadField("storage_capacity", "Storage capacity", 1, 1_000_000, "100", unit_field="storage_unit"),
    WorkloadField("outbound_traffic", "Monthly outbound traffic", 0, 10_000_000, "200", unit_field="traffic_unit"),
    WorkloadField("monthly_runtime", "Monthly runtime", 1, 744, str(ESTIMATION_MONTH_HOURS), unit="hours"),
)
DEFAULT_WORKLOAD_FORM = {
    **{field.name: field.default for field in WORKLOAD_FIELDS},
    **{field.unit_field: "GB" for field in WORKLOAD_FIELDS if field.unit_field},
}


@dataclass(frozen=True)
class Workload:
    min_vcpu: int
    min_ram_gib: float
    storage_capacity: float
    storage_unit: CapacityUnit
    outbound_traffic: float
    traffic_unit: CapacityUnit
    monthly_runtime: float
    notes: str = ""

    @property
    def storage_gib(self) -> float:
        return self.storage_capacity * UNIT_BYTES[self.storage_unit] / UNIT_BYTES["GiB"]


def parse_workload(form: Mapping[str, object]) -> Workload:
    quantities = {}
    units = {}
    for field in WORKLOAD_FIELDS:
        value = parse_number(form.get(field.name, ""), field.label)
        if not field.minimum <= value <= field.maximum:
            raise ValueError(f"{field.label} must be between {field.minimum:g} and {field.maximum:g}.")
        if field.step == "1" and not value.is_integer():
            raise ValueError(f"{field.label} must be a whole number.")
        quantities[field.name] = int(value) if field.step == "1" else value
        if field.unit_field:
            unit = form.get(field.unit_field, "")
            if not isinstance(unit, str) or unit not in UNIT_BYTES:
                raise ValueError(f"Choose GB or GiB for {field.label.lower()}.")
            units[field.unit_field] = unit

    return Workload(
        min_vcpu=quantities["min_vcpu"],
        min_ram_gib=quantities["min_ram_gib"],
        storage_capacity=quantities["storage_capacity"],
        storage_unit=units["storage_unit"],
        outbound_traffic=quantities["outbound_traffic"],
        traffic_unit=units["traffic_unit"],
        monthly_runtime=quantities["monthly_runtime"],
        notes=str(form.get("workload_notes", "")).strip(),
    )
