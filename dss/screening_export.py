"""Reproducible screening companion. The embedded strict record stays v1."""
from __future__ import annotations

import json
from decimal import Decimal

from dss.catalog import unique_object
from dss.cost_sensitivity import allowance_study
from dss.engine import run_decision
from dss.export import canonical_json, digest, evaluation_record, snapshot_files
from dss.export_validation import input_form, validate_inputs
from dss.pricing import load_priced_alternatives
from dss.screening import CLOSE_CALL, JUDGEMENT_FILE, SUSTAINED_SHARE, load_judgement, screen

SCHEMA = "cloudselect.screening/1"


def outcome_record(result):
    if result is None:
        return None
    # Keep one copy of each scored row. Selection references stable identifiers.
    return {
        "outcome": result["outcome"],
        "winner_id": result["winner"]["id"] if result["winner"] else None,
        "leader_ids": [row["id"] for row in result["leaders"]],
        "close_ids": [row["id"] for row in result["close"]],
        "gap": result["gap"],
        "lifecycle_warnings": result["lifecycle_warnings"],
        "alternatives": result["results"],
        "sensitivity": result["sensitivity"],
    }


def screening_bundle(catalog, decision, evidence, allowances):
    """Use one judgment snapshot for rendering, both allowance cases and hashing."""
    raw = JUDGEMENT_FILE.read_bytes()
    providers = {row["id"]: row["provider"] for row in catalog["alternatives"]}
    judgement = load_judgement(providers, content=raw)
    current = screen(decision, judgement)
    if current is None:
        return None, None, None
    exhausted = screen(allowances[1]["decision"], judgement) if allowances else None
    workload = decision["inputs"]["workload"]
    supplied = workload.monthly_disk_operations
    assumed = (Decimal(str(workload.monthly_runtime)) * 3600 * current["average_iops"]
               if supplied is None else None)
    record = {
        "schema": SCHEMA,
        "method": {
            "version": "documentation-weighted-sum/1",
            "currency": "USD",
            "scope": "Scoped estimates, not invoices. Certification requires deployment verification.",
            "cost": "max(1, 5 * lowest feasible cost / candidate cost)",
            "other": "1 + count of satisfied documentation checks",
            "score": "Sum of exact normalized weights times ratings. Competition ranks before rounding.",
            "close_gap_exclusive": CLOSE_CALL,
            "sustained_cpu_share": SUSTAINED_SHARE,
        },
        "judgement": {"version": current["version"], "file_sha256": digest(raw),
                      "approval_status": current["status"]},
        "azure_operations": {**judgement["azure_operations"], "supplied_monthly": supplied,
                             "assumed_monthly": assumed},
        "traffic": {"baseline": "Full published allowance available",
                    "comparison": "Allowance exhausted" if allowances else None,
                    "sources": allowances[0]["sources"] if allowances else {}},
        "evidence": evidence,
        "screening": outcome_record(current),
        "exhausted": outcome_record(exhausted),
    }
    return current, exhausted, record


def replay_screening(content: bytes) -> dict:
    """Trust only validated workload inputs. Check every other field by exact replay."""
    try:
        record = json.loads(content, object_pairs_hook=unique_object)
        if record["schema"] != SCHEMA:
            raise ValueError("Unsupported screening schema.")
        inputs = record["evidence"]["inputs"]
        validate_inputs(inputs)
        form = input_form(inputs)
    except (ValueError, KeyError, TypeError, ArithmeticError, RecursionError) as exc:
        raise ValueError("Invalid screening record or inputs.") from exc
    catalog, book, fingerprints = snapshot_files()
    alternatives = load_priced_alternatives(catalog, book)
    decision = run_decision(form, alternatives)
    strict = evaluation_record(decision, fingerprints=fingerprints)
    _, _, expected = screening_bundle(catalog, decision, strict, allowance_study(form, alternatives, decision))
    if expected is None or canonical_json(expected) != content:
        raise ValueError("Screening mismatch. Check canonical bytes, results, software and snapshot versions.")
    return record
