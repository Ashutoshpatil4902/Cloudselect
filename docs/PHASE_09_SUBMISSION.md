# Academic submission source material

## Candidate handoff checklist

- [x] Preserve the historical exhibits. Keep screening records separately versioned.
- [x] Compare [both methods and results](SCREENING_METHOD.md) and [local verification](TEST_RESULTS.md).
- [ ] Obtain human decisions on the [draft checks](SCREENING_CHECKS.csv), assumptions and appropriate disclosures.
- [ ] Obtain independent technical review and owner approval before integration.
- [ ] After acceptance, refresh Appendix B and C, confirm references, rehearse D, E and F offline on the presentation machine and leave time for questions.

The following material records the earlier strict evaluation phase.

> Update, 29 December 2026: The course guidelines (Group Project Guidelines, 14 October 2026) contain Appendices A, B and C. Statements below that they are unavailable are out of date.

This document provides material for the report and presentation. Official
university compliance awaits the approved Appendix A and B source documents.
The current ten-requirement matrix is a repository-only crosswalk.
[Traceability matrix](PHASE_08_TRACEABILITY.md) · [Verification disposition](PHASE_09_VERIFICATION.md)

| Report or presentation section | Claim and supporting artifact |
| --- | --- |
| Architecture | Flask receives a structured workload and delegates evaluation to the evidence catalog, the price estimator, eligibility checks and the ranking model. The JSON export uses the same decision and sensitivity engine. [Architecture and export](PHASE_08_EXPORT.md) |
| Five-criterion model | Compare cost, security, scalability, performance and ease of management. Normalize each supplied weight as `wᵢ / Σw`. Rank exact sums `Σ(ŵᵢ × rᵢ)` only when eligibility and all positively weighted ratings are supported. [Model and rubrics](PHASE_06_MCDA_METHOD.md) |
| Hard gates and evidence | A documented failure excludes the candidate. Unresolved mandatory gates or missing positive-weight ratings keep it provisional. Distinguish capacity, affordability and deployment certification. Exact ties share competition rank. [Eligibility and scoring](PHASE_06_MCDA_METHOD.md#eligibility-outcomes-and-sensitivity) |
| Scoped prices | Rates link to snapshot source observations. Explain retained storage, runtime and transfer allowances, and explicitly show partial subtotals. Azure SSD operations and AWS egress units remain unresolved. [Pricing evidence](PHASE_06_PRICING_EVIDENCE.md) · [Components](evidence/phase8/cost-components.csv) |
| Scenarios A–F | A–C reproduce the accepted all-excluded cases. D and E are provisional under their assumed weights and constraints. F exceeds catalog capacity. Workload sizing, weights and budgets are stakeholder modeling assumptions. [Historical and current outputs](evidence/phase8/historical-comparison.json) · [Scenario assumptions](PHASE_07_SCENARIOS.md) |
| Sensitivity and candidate set | For a selected normalized weight `x`, redistribute other weights by `(1−x)wᵢ/(1−wₖ)` or split equally when their sum is zero. Exact affine intersections mark rank changes. Relative cost anchors depend on the comparison set. This one-way analysis does not measure simultaneous weight changes. [Sensitivity](PHASE_07_SENSITIVITY.md) · [Candidate-set data](evidence/phase8/candidate-sets.json) |
| Export reproducibility | File fingerprints identify inputs, code and snapshots. Nested checks establish internal consistency. Replay establishes agreement with available trusted local software and data. Neither authenticates the producer or provider price claims. [Export format](PHASE_08_EXPORT.md) |
| Local evidence | Use the pooled latency results as an example of a local protocol rehearsal. Keep synthetic tie and confirmation records labeled. No complete five-criterion real-provider recommendation is supported by current evidence. [Local statistics](evidence/phase9/latency-statistics.json) · [Synthetic switch](evidence/phase8/synthetic-switch.svg) |

## Presentation handoff

The six-minute runbook was walked through on the available local system. It
verified startup without debug, installed dependencies, scoped scenario D,
unresolved scenario E, the synthetic tie at 50%, the JSON download and offline
recomputation, and the saved fallback files. The actual presentation computer
and group timing were unavailable.

- Prepare the reviewed release checkout and a local Python environment on the
  presentation computer. Record the SHA, test run and version identifiers.
- Run a timed six-minute group rehearsal using the same display and controls as
  the examination. Confirm browser downloads, keyboard navigation and readable
  long tables with the chosen zoom and screen size.
- Keep the A–F exports, two labeled synthetic files, three SVGs, summary CSVs and
  checksum manifest on the presentation computer. Rehearse switching to them
  offline if Flask or the browser is unavailable.
- Obtain the approved Appendix A and B revisions. Verify the crosswalk and
  applicable submission requirements before declaring official handoff.

[Timed demo](PHASE_08_DEMO.md) · [Phase 8 artifacts](evidence/phase8/)
