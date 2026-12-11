# Proposed Phase 8 · Evaluation reproducibility and academic evidence handoff

**Status.** Proposed. Implementation requires explicit human approval.

Start from the integrated Phase 7 revision. Preserve default Phase 6 scoring,
Phase 7 interval semantics and the existing alternatives.
[Phase 7 method](PHASE_07_SENSITIVITY.md) · [Independent review](PHASE_07_REVIEW.md)

| Area | Proposed acceptance criteria |
| --- | --- |
| Deterministic exports | Define and version a machine-readable evaluation record. Repeating an evaluation with the same versioned inputs produces identical canonical output. Document field ordering and exact numeric encoding. Test repeatability and export compatibility. |
| Exact evaluation record | Record normalized weights, exact scores and contributions, ranks and ties, sensitivity intervals with open or closed ends, and decision explanations with satisfied, unresolved or failed rules. Include workload schema and input identifiers, catalog and pricing version identifiers, scope and source references. Preserve unknown evidence explicitly. |
| Privacy | Exclude private workload notes from exports by default, including derived metadata that could reproduce the notes. Verify exclusion with test data. |
| Local evidence pilot | Rehearse one non-cost protocol on existing local infrastructure at zero cost. Record commands, versions, hardware and conditions, raw units, repeatability and uncertainty. Clearly label local measurements, synthetic tests and real-provider evidence and record applicability limits. |
| Scenario reproduction | Reproduce accepted Phase 6 and Phase 7 scenarios from named revisions and snapshots. Record which changes are attributable to inputs, cost assumptions or the candidate set. Trace score, exclusion and recommendation results to their artifacts. |
| Academic tables and figures | Generate reproducible tables and figures with units, scenarios, source revisions, assumptions and evidence scope. Identify illustrative and provisional results and explain one-way sensitivity and unresolved evidence. |
| Usability and accessibility | Verify representative results at desktop and mobile widths. Test keyboard navigation, continuous focus order, disclosures and screen-reader reading order where available. Record environment, outcomes and unavailable checks. |
| Final examination demonstration | Prepare a timed local demonstration with a reproducible startup, version check, representative confirmed and unranked outcomes, an exact tie or transition, export inspection, and an offline fallback. Identify synthetic demonstrations explicitly. |
| Requirements traceability | Create a requirements-to-evidence matrix aligned with the approved Appendix A and Appendix B. Map each requirement to implementation, test, scenario or report artifact, and verification status. Obtain the approved appendix revisions before claiming alignment and record gaps explicitly. |

Use free public documentation and local tooling. Optional Terraform configuration generation
remains deferred and requires separate approval. Deployment and provisioning are out of scope.
Substantial rubric redesign, provenance scoring changes and SKU substitutions require separate approval.
