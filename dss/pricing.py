"""Load offline regional price observations and match them to the capacity catalog."""

from __future__ import annotations

import json
from decimal import Decimal, InvalidOperation
from pathlib import Path

from dss.catalog import (
    SOURCE_DOMAINS, check_date, check_fields, check_source, check_text, load_catalog,
    load_evidence_alternatives, require, unique_object,
)
from dss.data import ROOT
from dss.workload import UNIT_BYTES

PRICING_FILE = ROOT / "data" / "pricing.v1.json"
IDENTITY_FIELDS = ("id", "provider", "sku", "region")


def decimal_value(value, path: str) -> Decimal:
    require(isinstance(value, str), path, "expected a decimal string")
    try:
        number = Decimal(value)
    except InvalidOperation as error:
        raise ValueError(f"{path}: invalid decimal") from error
    require(number.is_finite() and 0 <= number <= 10**12, path, "expected a finite non-negative decimal")
    return number


def validate_rate(rate, provider: str, unit: str, path: str) -> None:
    check_fields(rate, path, {"rate", "unit", "source", "limitations"})
    require(rate["unit"] == unit, f"{path}.unit", f"expected {unit}")
    if rate["rate"] is not None:
        decimal_value(rate["rate"], f"{path}.rate")
    check_source(rate["source"], provider, f"{path}.source")
    check_text(rate["limitations"], f"{path}.limitations")


def validate_profile(profile: dict, path: str) -> None:
    check_fields(profile, path, set(IDENTITY_FIELDS) | {"compute", "disk", "egress", "additional", "conditions"})
    for key in (*IDENTITY_FIELDS, "conditions"):
        check_text(profile[key], f"{path}.{key}")
    provider = profile["provider"]
    require(provider in SOURCE_DOMAINS, f"{path}.provider", "unsupported provider")
    validate_rate(profile["compute"], provider, "USD/hour", f"{path}.compute")

    disk = profile["disk"]
    check_fields(disk, f"{path}.disk", {"product", "minimum_gib", "capacity_rate", "tiers"})
    check_text(disk["product"], f"{path}.disk.product")
    require(type(disk["minimum_gib"]) is int and disk["minimum_gib"] > 0,
            f"{path}.disk.minimum_gib", "expected a positive whole GiB minimum")
    require(isinstance(disk["tiers"], list), f"{path}.disk.tiers", "expected a list")
    if disk["capacity_rate"] is not None:
        require(not disk["tiers"], f"{path}.disk", "choose a capacity rate or a tier schedule")
        validate_rate(disk["capacity_rate"], provider, "USD/GiB-month", f"{path}.disk.capacity_rate")
    else:
        require(bool(disk["tiers"]), f"{path}.disk.tiers", "expected provisioned-disk tiers")
        previous = disk["minimum_gib"] - 1
        for index, tier in enumerate(disk["tiers"]):
            tier_path = f"{path}.disk.tiers[{index}]"
            check_fields(tier, tier_path, {"max_gib", "price"})
            limit = tier["max_gib"]
            require(type(limit) is int and limit > previous, f"{tier_path}.max_gib", "expected an increasing limit")
            validate_rate(tier["price"], provider, "USD/disk-month", f"{tier_path}.price")
            previous = limit

    egress = profile["egress"]
    check_fields(egress, f"{path}.egress", {"route", "unit", "allowance", "allowance_source", "tiers", "limitations"})
    check_text(egress["route"], f"{path}.egress.route")
    check_text(egress["limitations"], f"{path}.egress.limitations")
    require(isinstance(egress["unit"], str) and egress["unit"] in UNIT_BYTES, f"{path}.egress.unit", "unsupported unit")
    decimal_value(egress["allowance"], f"{path}.egress.allowance")
    check_source(egress["allowance_source"], provider, f"{path}.egress.allowance_source")
    require(isinstance(egress["tiers"], list) and bool(egress["tiers"]), f"{path}.egress.tiers", "expected paid tiers")
    previous = Decimal(0)
    for index, tier in enumerate(egress["tiers"]):
        tier_path = f"{path}.egress.tiers[{index}]"
        check_fields(tier, tier_path, {"up_to", "price"})
        if tier["up_to"] is None:
            require(index == len(egress["tiers"]) - 1, tier_path, "only the final tier may be unlimited")
        else:
            limit = decimal_value(tier["up_to"], f"{tier_path}.up_to")
            require(limit > previous, tier_path, "expected an increasing tier boundary")
            previous = limit
        validate_rate(tier["price"], provider, f"USD/{egress['unit']}", f"{tier_path}.price")

    require(isinstance(profile["additional"], list), f"{path}.additional", "expected additional line items")
    for item in profile["additional"]:
        check_fields(item, f"{path}.additional", {"name", "price"})
        check_text(item["name"], f"{path}.additional.name")
        validate_rate(item["price"], provider, "USD/10,000 operations", f"{path}.additional.price")


def load_pricing(path: Path = PRICING_FILE, *, content: bytes | None = None) -> dict:
    snapshot = path.read_bytes() if content is None else content
    book = json.loads(snapshot.decode("utf-8"), object_pairs_hook=unique_object)
    check_fields(book, "pricing", {"schema_version", "pricing_version", "capacity_catalog_version",
                                   "operating_system", "purchase_model", "scope", "profiles"})
    require(type(book["schema_version"]) is int and book["schema_version"] == 1,
            "pricing.schema_version", "unsupported schema version")
    for name in ("pricing_version", "capacity_catalog_version", "operating_system", "purchase_model"):
        check_text(book[name], f"pricing.{name}")
    version_date, _, revision = book["pricing_version"].rpartition(".")
    check_date(version_date, "pricing.pricing_version")
    require(revision.isascii() and revision.isdigit() and int(revision) > 0,
            "pricing.pricing_version", "expected a positive revision")
    scope = book["scope"]
    check_fields(scope, "pricing.scope", {"boot_gib", "retention_months", "destination", "exclusions"})
    require(type(scope["boot_gib"]) is int and scope["boot_gib"] > 0, "pricing.scope.boot_gib", "expected a positive whole GiB size")
    retention = decimal_value(scope["retention_months"], "pricing.scope.retention_months")
    require(0 < retention <= 1, "pricing.scope.retention_months", "expected a fraction of one billing month")
    check_text(scope["destination"], "pricing.scope.destination")
    require(isinstance(scope["exclusions"], list) and bool(scope["exclusions"]), "pricing.scope.exclusions", "expected exclusions")
    for value in scope["exclusions"]:
        check_text(value, "pricing.scope.exclusions")
    require(isinstance(book["profiles"], list), "pricing.profiles", "expected a list")
    seen = set()
    for i, profile in enumerate(book["profiles"]):
        path = f"pricing.profiles[{i}]"
        validate_profile(profile, path)
        require(profile["id"] not in seen, f"{path}.id", "duplicate pricing profile")
        seen.add(profile["id"])
    return book


def load_priced_alternatives(catalog: dict | None = None, book: dict | None = None) -> list[dict]:
    catalog = load_catalog() if catalog is None else catalog
    book = load_pricing() if book is None else book
    matched_catalog = (
        book["capacity_catalog_version"] == catalog["catalog_version"]
        and all(book[key] == catalog["comparison"][key] for key in ("operating_system", "purchase_model"))
    )
    profiles = {tuple(row[key] for key in IDENTITY_FIELDS): row for row in book["profiles"]} if matched_catalog else {}
    alternatives = load_evidence_alternatives(catalog)
    for row in alternatives:
        row["pricing_profile"] = profiles.get(tuple(row[key] for key in IDENTITY_FIELDS))
        row["pricing_scope"] = book["scope"]
        row["pricing_version"] = book["pricing_version"]
    return alternatives
