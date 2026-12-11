# Proposed Phase 7 · Sensitivity analysis and explanations

**Status.** Proposed. Implementation requires explicit human approval.

Start from the integrated Phase 6 revision. Preserve the five approved criteria,
actual-total weight normalization, pricing scope, and separate hard-rule and scoring
evidence states. [Phase 6 decision model](PHASE_06_MCDA_METHOD.md) · [Independent review](PHASE_06_REVIEW.md)

| Area | Proposed acceptance criteria |
| --- | --- |
| Five-criterion sensitivity | Allow each of cost, security, scalability, performance and ease of management to vary across its feasible weight interval. Rescale the other weights exactly and document what happens when their base total is zero. Report exact switch points or the limits of any discretized grid. |
| Outcome stability | Report ranges of weights where the recommendation set is stable, the exact ties at transition points, and changes among confirmed, provisional and excluded outcomes. Test transitions when a previously zero weight becomes positive and evidence is missing. Identify insufficient evidence explicitly. |
| Candidate-set cost sensitivity | Hold workload and rates fixed while adding or removing comparable alternatives. Report the resulting anchor, utility and recommendation changes. Include nearly equal estimates and an outlier. Compare min-max with a documented, less extreme or fixed-anchor utility on the same cases. Retain the accepted utility for default scoring unless a change is separately approved. |
| Cost uncertainty | Keep partial fees, billing allowances and unresolved gates explicit. Test bounded price assumptions only when supported by sources. Report how those assumptions affect budget fit, cost anchors and recommendation stability. |
| Explanations | Name the best ranked candidate or tied set and identify unranked alternatives with the requirements or evidence that prevent a comparison. Trace the outcome to hard gates and criterion contributions. Explain normalized weights, exact ties and displayed near-ties. |
| Non-cost evidence | Propose a zero-cost strategy using official documentation, freely available independent benchmark reports and reproducible local observations where feasible. Record workload, configuration, units, collection method, date, repeatability and applicability. Document comparable protocols and assess a provenance schema for independent and locally produced evidence. Keep unverified provider behavior unknown. |
| Academic justification | Justify each reference-workload threshold using academic or primary evidence, explaining relevance and limitations. Identify thresholds that remain provisional and define comparable observation protocols with workload, environment, run duration, and acceptance conditions. Substantial rubric redesign requires separate approval. |
| Workload scenarios | Propose three distinct and realistic workloads with documented CPU, RAM, disk, traffic, runtime and mandatory constraints. Justify budget caps with dated scoped estimates or explicit stakeholder assumptions. Include realistic evidence gaps and explain differences from the Phase 6 presets. |
| Evaluation | Label real-provider evaluations and keep synthetic confirmed, mixed, tied and all-excluded tests distinct. Compare outcomes with accepted Phase 6. Run the full suite and HTTP verification, and attempt browser, keyboard and assistive-technology checks where available. |
| Reproducibility | Record method, input and snapshot versions, tests, limitations and human review status. Keep standard public-only CI. Continue Azure disk-operation and AWS egress billing evidence checks where freely reproducible. |

Use free public documentation and local tooling. Infrastructure provisioning, paid services,
authentication changes and deployment are outside the proposal. Substantial rubric redesign
and alternative SKU replacement require separate approval.
