# Phase 7 sensitivity and explanations

Phase 7 retains the Phase 6 evidence checks, default weights, cost utility, exact aggregation,
and ranking. It works with capacity catalog `2026-12-11.1` and pricing snapshot
`2026-12-11.2`. Sensitivity results are conditional on that evidence, workload and scope.
[Accepted Phase 6 model](PHASE_06_MCDA_METHOD.md)

## Exact one-way intervals

Let `w` be the accepted normalized weights. For any selected criterion `k` and
`x ∈ [0,1]`, set `w′ₖ = x`. For every other criterion, set
`w′ᵢ = (1−x) wᵢ / (1−wₖ)`. If `wₖ = 1`, give each of the other four criteria
`(1−x)/4`. All values and intersections use rational arithmetic. The sum is exactly
one, including the endpoints. The five UI disclosures each cover the full 0–100% interval
for a single criterion. Other input values and hard rules are held fixed.

For candidates with eligible, complete evidence throughout the open interval,
each score is affine in `x` and equals `S(0) + x[S(1)−S(0)]`. The intersection of
two distinct lines `a + bx` and `c + dx` is exactly `(c−a)/(b−d)`. Coincident
lines tie throughout the applicable interval. The engine classifies every in-range
intersection, both endpoints and each open interval between them. The midpoint
of an open interval identifies its ordering because no line can cross inside it.
Adjacent cells with the same ranks, eligibility states and provisional scoring blockers
are joined. Brackets include a boundary and parentheses exclude it. There is no
sampled grid in the live sensitivity view. The old four-point cost sweep is retained
for historical regression tests and cannot establish an exact switch point.

In a synthetic example with only cost and security weighted, candidate A has ratings
(5, 2) and B (2, 4). At exactly 40% cost they tie, below 40% B leads, and above 40% A
leads. A candidate with unavailable performance evidence may be confirmed at 0%
performance and become provisional immediately when that weight is positive. Known
hard-rule failures still exclude it. Ordered scores that round to the same hundredth
retain their exact order and display exact scores alongside rounded scores. An
unranked candidate is outside the ranking, and its relative merit remains unknown.

## Candidate-set dependence

The comparison reports all candidates and the removal of each complete, comparable
candidate in turn. Workload, rates, hard requirements and non-cost observations stay
fixed. The Phase 6 min-max rating ranges from 5 at the cheapest estimate to 1 at the
highest, or gives every candidate 3 if all comparable estimates are equal. One complete
candidate cannot establish comparative utility. The analysis reports the new anchors,
ratings that changed without a change in the underlying estimate, and the resulting
best ranked set or unsupported outcome.

The comparison-only utility `5 − 4 min(c/100, 1)` uses fixed anchors of USD 0 and
USD 100 per scoped month. These anchors are illustrative design choices to show the
effect of a common scale. This comparison retains the requirement for at least two
comparable complete estimates. It does not change the default and is not calibrated to
the user's budget or to market prices. Costs at or over USD 100 all rate 1.

Synthetic example with equal cost and security weights, and security ratings of
3, 4 and 1 for A, B and C respectively:

| Comparable scoped costs | Min-max ratings for A, B, C | Fixed-anchor ratings for A, B, C | Best ranked, min-max / fixed |
| --- | --- | --- | --- |
| A USD 50.00, B USD 50.01, C USD 100.00 | 5, 4.9992, 1 | 3, 2.9996, 1 | B / B |
| A USD 50.00, B USD 50.01 | 5, 1 | 3, 2.9996 | A / B |
| A and B each USD 50.00, equal non-cost evidence | 3, 3 | 3, 3 | A and B / A and B |

## Bounded allowance comparison

The billing comparison runs the published full unused allowance and a zero-remaining
allowance after eligible account usage elsewhere. The snapshot links the published
AWS and Azure allowances. Belgium Google Cloud remains unchanged under the stored
scope. Hold paid tier occupancy, workloads, rates and all non-egress assumptions fixed.
This pair bounds the effect of this one allowance assumption under those conditions.
It is not a bound for all account configurations or a probability estimate. AWS's
binary interpretation of billed GB remains an explicit assumption. No unknown disk
operations, certification claims or missing prices are replaced. Results show budget
status, cost utility and recommendation status for both endpoints.
[Pricing snapshot](../data/pricing.v1.json) · [Phase 6 price assumptions](PHASE_06_PRICING_EVIDENCE.md)

For scenario D, AWS goes from USD 12.22 to USD 14.32 and Google Cloud remains USD 14.29.
AWS and Google Cloud trade min-max ratings 5 and 1. Azure stays incomplete and the
default weights still leave every candidate unranked. A regression with the same workload
and an illustrative USD 13 cap demonstrates an AWS budget transition from within cap to
exceeds cap. PCI DSS reconciliation remains independent in that regression.

## Interpretation for the academic report

Report the selected dimension, exact interval closure, workload and evidence version
with every result. An unchanged unsupported outcome across a sweep establishes no
performance or recommendation stability. Fixed-anchor utility is a model comparison
with stated choices. The report should separate its effect from the effects of adding
a candidate or varying a billing assumption.
[Scenario assumptions and outcomes](PHASE_07_SCENARIOS.md) · [Evidence collection](PHASE_07_EVIDENCE_METHOD.md)
