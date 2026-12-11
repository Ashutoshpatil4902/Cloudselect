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
