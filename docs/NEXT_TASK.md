# Proposed Phase 4 · Evidence-backed cloud catalog

**Status: proposed. Implementation requires explicit human approval.** Start from the accepted Phase 3 revision on
`development-v2`. Review the [workload model](REQUIREMENTS.md#phase-3-workload-model),
[Phase 3 findings](PHASE_03_REVIEW.md), and [Phase 2 findings](PHASE_02_REVIEW.md).

## Objective

Create a traceable catalog of comparable AWS, Azure, and Google Cloud alternatives for the
structured workload. Record which capacity, regional, pricing, and security claims have
evidence and which remain unknown.

| Area | Proposed acceptance criteria |
| --- | --- |
| Comparable alternatives | Identify a specific SKU and service scope for each provider, with region, OS or purchase assumptions where applicable, and a documented comparison basis. |
| Evidence and provenance | Cite primary sources with URLs, observation dates, region and SKU scope, units, and assumptions. Record unavailable evidence explicitly. Retain the illustrative catalog as a labeled fixture. |
| Capacity fields | Populate vCPU, RAM, and usable storage evidence only when comparable for the option and its declared configuration. Exercise satisfied, unmet, and unavailable states through the Phase 3 workflow. |
| Pricing and controls | Record sourced price components and the scope of named controls where available. Keep estimates, quotes, and missing values distinguishable. Verify any security claim at the service and region scope supported by the source. Track evidence for capacity, budget inputs, and certification separately so a verified capacity result cannot imply budget or certification compliance. |
| Validation and repeatability | Validate catalog schema, unique IDs, statuses, units, and required provenance without network calls at evaluation time. Add tests for malformed and missing evidence. Record a reproducible catalog revision. |
| Review and verification | Compare the same technical workload across all three alternatives and explain changes from the illustrative rankings. Document that the existing presets share a workload and vary budget, certification, or preferences. Run the full suite and document limitations. Use public documentation and free local resources. |

Runtime and outbound traffic remain usage inputs for a later cost model. A dynamic estimator,
changes to selection or presentation of provisional winners, MCDA normalization, authentication,
and Terraform deployment require separately approved scope. Keep independent review findings on browser
and visual verification, workload-note confidentiality, and future CI coverage visible in planning.
