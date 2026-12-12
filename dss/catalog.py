"""Load and validate the versioned provider evidence snapshot without network access."""

from __future__ import annotations

import json
import re
from datetime import date
from math import isfinite
from pathlib import Path
from typing import AbstractSet
from urllib.parse import urlsplit

from dss.data import CERTIFICATION_OPTIONS, ROOT
from dss.rubrics import RUBRICS
from dss.workload import UNIT_BYTES

CATALOG_FILE = ROOT / "data" / "catalog.v1.json"
SOURCE_DOMAINS = {
    "Amazon Web Services": ("aws.amazon.com", "pricing.us-east-1.amazonaws.com"),
    "Microsoft Azure": ("learn.microsoft.com", "azure.microsoft.com", "prices.azure.com"),
    "Google Cloud": ("cloud.google.com",),
}
COMPARISON_FIELDS = {"operating_system", "purchase_model", "regional_basis", "storage", "workload", "pricing"}
CAPACITY_UNITS = {"vcpu": {"vCPU"}, "ram": set(UNIT_BYTES), "storage": set(UNIT_BYTES)}
PRICE_UNITS = {
    "compute": {"USD/hour"},
    "storage": {"USD/GB-month", "USD/GiB-month", "USD/disk-month"},
    "egress": {"USD/GB", "USD/GiB"},
}


def require(condition: bool, path: str, message: str) -> None:
    if not condition:
        raise ValueError(f"{path}: {message}")


def check_fields(value, path: str, required: AbstractSet[str], optional: AbstractSet[str] = frozenset()) -> None:
    require(isinstance(value, dict), path, "expected an object")
    require(required <= value.keys() <= required | optional, path, "missing or unexpected fields")


def check_text(value, path: str) -> None:
    require(isinstance(value, str) and bool(value.strip()), path, "expected non-empty text")


def check_date(value, path: str) -> None:
    check_text(value, path)
    try:
        valid = date.fromisoformat(value).isoformat() == value
    except ValueError:
        valid = False
    require(valid, path, "expected an ISO date (YYYY-MM-DD)")


def check_source(value, provider: str, path: str) -> None:
    check_fields(value, path, {"url", "accessed_on", "scope"})
    check_text(value["url"], f"{path}.url")
    check_text(value["scope"], f"{path}.scope")
    check_date(value["accessed_on"], f"{path}.accessed_on")
    try:
        url = urlsplit(value["url"])
    except ValueError as error:
        raise ValueError(f"{path}.url: invalid URL") from error
    host = url.hostname or ""
    official = any(host == domain or host.endswith("." + domain) for domain in SOURCE_DOMAINS[provider])
    require(url.scheme == "https" and url.netloc == host and official, f"{path}.url",
            "expected an official provider HTTPS URL")


def check_measurement(value, provider: str, path: str, units: set[str], known_status: str, *,
                      positive: bool = False, integer: bool = False, extra: AbstractSet[str] = frozenset()) -> None:
    check_fields(value, path, {"status", "value", "unit", "source", "limitations"} | extra)
    require(value["status"] in (known_status, "unavailable"), f"{path}.status", "invalid evidence status")
    require(isinstance(value["unit"], str) and value["unit"] in units, f"{path}.unit", "unsupported unit")
    check_text(value["limitations"], f"{path}.limitations")
    if value["source"] is not None:
        check_source(value["source"], provider, f"{path}.source")
    if value["status"] == "unavailable":
        require(value["value"] is None, f"{path}.value", "unavailable evidence must have a null value")
        return

    number = value["value"]
    require(type(number) in (int, float) and 0 <= number <= 10**12 and isfinite(number),
            f"{path}.value", "expected a finite non-negative quantity within the schema bounds")
    require(not positive or number > 0, f"{path}.value", "expected a positive quantity")
    require(not integer or number == int(number), f"{path}.value", "expected a whole number")
    require(value["source"] is not None, f"{path}.source", "known evidence requires provenance")


def check_alternative(value, path: str) -> None:
    identity = {"id", "provider", "name", "sku", "region", "limitations"}
    check_fields(value, path, identity | {"region_source", "capacity", "pricing", "certification"},
                 {"lifecycle_source", "memory_unit_source", "criterion_evidence"})
    for field in sorted(identity):
        check_text(value[field], f"{path}.{field}")
    require(bool(re.fullmatch(r"[a-z0-9][a-z0-9_-]*", value["id"])), f"{path}.id", "invalid identifier")
    provider = value["provider"]
    require(provider in SOURCE_DOMAINS, f"{path}.provider", "unsupported provider")
    for field in ("region_source", "lifecycle_source", "memory_unit_source"):
        if field in value:
            check_source(value[field], provider, f"{path}.{field}")

    if "criterion_evidence" in value:
        rubric = value["criterion_evidence"]
        check_fields(rubric, f"{path}.criterion_evidence", set(), set(RUBRICS))
        for criterion, evidence in rubric.items():
            check_fields(evidence, f"{path}.criterion_evidence.{criterion}", set(), set(RUBRICS[criterion]))
            for name, observations in evidence.items():
                observation_path = f"{path}.criterion_evidence.{criterion}.{name}"
                require(isinstance(observations, list) and bool(observations), observation_path, "expected observations")
                for index, observation in enumerate(observations):
                    slot = f"{observation_path}[{index}]"
                    check_fields(observation, slot, {"met", "scope", "source"})
                    require(type(observation["met"]) is bool, f"{slot}.met", "expected a boolean")
                    scope = observation["scope"]
                    check_fields(scope, f"{slot}.scope", {"sku", "region", "workload"})
                    for key in ("sku", "region", "workload"):
                        check_text(scope[key], f"{slot}.scope.{key}")
                    check_source(observation["source"], provider, f"{slot}.source")

    capacity = value["capacity"]
    check_fields(capacity, f"{path}.capacity", set(CAPACITY_UNITS))
    for field, units in CAPACITY_UNITS.items():
        check_measurement(capacity[field], provider, f"{path}.capacity.{field}", units, "verified",
                          positive=True, integer=field == "vcpu")

    pricing = value["pricing"]
    check_fields(pricing, f"{path}.pricing", {"currency", "monthly_total", "components"})
    require(pricing["currency"] == "USD", f"{path}.pricing.currency", "expected USD")
    monthly = pricing["monthly_total"]
    check_fields(monthly, f"{path}.pricing.monthly_total", {"status", "value", "limitations"})
    require(monthly["status"] == "unavailable" and monthly["value"] is None, f"{path}.pricing.monthly_total",
            "schema v1 supports component evidence only, with an unavailable monthly total")
    check_text(monthly["limitations"], f"{path}.pricing.monthly_total.limitations")
    components = pricing["components"]
    check_fields(components, f"{path}.pricing.components", set(PRICE_UNITS))
    for field, units in PRICE_UNITS.items():
        component = components[field]
        check_measurement(component, provider, f"{path}.pricing.components.{field}", units, "observed", extra={"product"})
        check_text(component["product"], f"{path}.pricing.components.{field}.product")

    certification = value["certification"]
    check_fields(certification, f"{path}.certification", {"status", "programs", "references", "limitations"})
    require(certification["status"] == "unavailable", f"{path}.certification.status",
            "schema v1 does not verify deployment-level compliance")
    require(certification["programs"] == list(CERTIFICATION_OPTIONS[1:]), f"{path}.certification.programs",
            "expected the supported programs under review")
    check_text(certification["limitations"], f"{path}.certification.limitations")
    require(isinstance(certification["references"], list), f"{path}.certification.references", "expected a list")
    for index, reference in enumerate(certification["references"]):
        check_source(reference, provider, f"{path}.certification.references[{index}]")


def unique_object(pairs: list[tuple]) -> dict:
    result = {}
    for key, value in pairs:
        require(key not in result, key, "duplicate JSON key")
        result[key] = value
    return result


def load_catalog(path: Path = CATALOG_FILE, *, content: bytes | None = None) -> dict:
    snapshot = path.read_bytes() if content is None else content
    catalog = json.loads(snapshot.decode("utf-8"), object_pairs_hook=unique_object)
    check_fields(catalog, "catalog", {"schema_version", "catalog_version", "comparison", "alternatives"})
    require(type(catalog["schema_version"]) is int and catalog["schema_version"] == 1,
            "catalog.schema_version", "unsupported schema version")
    check_text(catalog["catalog_version"], "catalog.catalog_version")
    version_date, _, revision = catalog["catalog_version"].rpartition(".")
    check_date(version_date, "catalog.catalog_version")
    require(bool(re.fullmatch(r"[1-9][0-9]*", revision)), "catalog.catalog_version", "expected a positive revision")
    check_fields(catalog["comparison"], "catalog.comparison", COMPARISON_FIELDS)
    for field, value in catalog["comparison"].items():
        check_text(value, f"catalog.comparison.{field}")
    alternatives = catalog["alternatives"]
    require(isinstance(alternatives, list) and bool(alternatives), "catalog.alternatives", "expected a non-empty list")
    seen = set()
    for index, alternative in enumerate(alternatives):
        path = f"catalog.alternatives[{index}]"
        check_alternative(alternative, path)
        require(alternative["id"] not in seen, f"{path}.id", "duplicate alternative identifier")
        seen.add(alternative["id"])
    return catalog


def load_evidence_alternatives(catalog: dict | None = None) -> list[dict]:
    """Adapt sourced configuration evidence for decision evaluation."""
    if catalog is None:
        catalog = load_catalog()
    alternatives = []
    for row in catalog["alternatives"]:
        capacity = row["capacity"]
        normalized_capacity = {}
        for name, spec in capacity.items():
            value = spec["value"]
            if value is not None and name in {"ram", "storage"}:
                value = value * UNIT_BYTES[spec["unit"]] / UNIT_BYTES["GiB"]
            normalized_capacity[name] = {**spec, "value": value}
        alternatives.append({
            **row,
            "catalog_version": catalog["catalog_version"],
            "normalized_capacity": normalized_capacity,
            "monthly_cost_usd": None,
            "certifications": [],
        })
    return alternatives
