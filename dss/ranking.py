from __future__ import annotations


def rank_results(results: list[dict]) -> list[dict]:
    candidates = [item for item in results if item["eligible"] is not False]
    ineligible = [item for item in results if item["eligible"] is False]
    candidates.sort(key=lambda item: (item["eligible"] is None, -item["total"], item["name"]))
    for index, item in enumerate(candidates, start=1):
        item["rank"] = index
    for item in ineligible:
        item["rank"] = None
    return candidates + ineligible


def rank_evidence(results: list[dict]) -> list[dict]:
    """Rank complete scores for confirmed eligibility. Keep other rows unranked."""
    ranked = [item for item in results if item["status"] == "confirmed"]
    remaining = [item for item in results if item["status"] != "confirmed"]
    ranked.sort(key=lambda item: (-item["total"], item["id"]))
    remaining.sort(key=lambda item: (item["status"] == "excluded", item["id"]))

    previous = None
    rank = None
    for index, item in enumerate(ranked, start=1):
        if item["total"] != previous:
            rank = index
        item["rank"] = rank
        previous = item["total"]
    for item in remaining:
        item["rank"] = None
    return ranked + remaining
