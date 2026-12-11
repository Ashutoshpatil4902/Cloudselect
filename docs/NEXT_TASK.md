# Proposed Phase 7 · Sensitivity analysis and explanations

**Status.** Proposed. Implementation requires explicit human approval after Phase 6 review.

Start from the reviewed integration revision when it is available. Preserve the five
approved criteria, actual-total weight normalization, pricing scope, and separate
hard-rule and scoring evidence states. [Phase 6 decision model](PHASE_06_MCDA_METHOD.md)

| Area | Proposed acceptance criteria |
| --- | --- |
| Sensitivity design | Generalize the existing cost-only sweep to any criterion. Specify the feasible weight interval, exact proportional renormalization and zero-remainder policy. Provide reproducible grids or exact switch points with tests for boundary changes. |
| Outcome stability | Identify stable recommendation sets, exact ties and transitions between confirmed, provisional and excluded outcomes. Report the perturbed assumptions and the exact range tested. Show when the current evidence is insufficient to evaluate stability. |
| Cost and evidence uncertainty | Keep partial fees, billing allowances and unresolved gates explicit. Test documented bounded alternatives for price assumptions only when sources support them. Report how comparable cost anchors change with the candidate set. |
| Explanations | Connect each outcome to hard gates, available evidence and the material criterion contributions. Show what evidence would make an unranked candidate comparable. Explain normalized weights, exact ties, and rounded near-ties. |
| Evaluation | Exercise representative confirmed, mixed, tied and all-excluded cases. Separate synthetic tests from live catalog results. Compare outcomes with accepted Phase 6 and repeat HTTP, browser and keyboard/accessibility checks where available. |
| Evidence follow-up | Specify common benchmark/application protocols for the non-cost rubrics. Review Azure SSD operation counts and AWS egress unit and allowance assumptions when obtainable from free sources. A change to the comparison SKUs requires separate approval. |
| Reproducibility | Record method, input and snapshot versions, tests, limitations and human review status. Keep standard public-only CI. |

Use free public documentation and local tooling. Infrastructure provisioning, paid services,
authentication changes and deployment are outside the proposal.
