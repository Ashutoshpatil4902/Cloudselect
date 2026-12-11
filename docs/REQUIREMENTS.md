# CloudSelect V2.0 requirements

## Approved proposal requirements

These are the proposal requirements supplied for Phase 1.5. They describe the target system. Implementation remains subject to each phase's approval.

| ID | Requirement | Baseline and acceptance evidence |
| --- | --- | --- |
| DSS-01 | Capture structured workload requirements with explicit units. | Phase 3 accepts structured requirements. Synthetic fixtures demonstrate that increased capacity requirements can exclude a candidate with comparable evidence. |
| DSS-02 | Compare three comparable alternatives from AWS, Azure, and Google Cloud. | Three illustrative VM rows exist. Establish comparability for the same workload and document regional and service scope. |
| DSS-03 | Evaluate cost, security, scalability, performance, and user-friendliness. | The prototype labels user-friendliness as ease of management. Define a repeatable rubric and evidence for each criterion. |
| DSS-04 | Support configurable weights and weighted scoring. | The prototype provides sliders and weighted sums. Verify valid weight totals and trace scores to individual contributions. |
| DSS-05 | Apply mandatory eligibility constraints. | Budget and one certification label are supported. Verify exclusion reasons and that a failed mandatory constraint prevents recommendation. |
| DSS-06 | Estimate cost based on workload. | The baseline reads flat estimates from CSV. Demonstrate itemized, source-backed calculations with consistent units and explicit missing values. |
| DSS-07 | Show transparent rankings and explanations. | The baseline displays ranking, contributions, exclusions, and assumptions. Preserve these explanations and document ranking and tie policy. |
| DSS-08 | Provide three realistic evaluation scenarios. | Existing cost, security, and growth presets use illustrative data. Validate their workload assumptions and expected outcomes against documented evidence. |
| DSS-09 | Include functional testing and sensitivity analysis. | Upstream has 19 passing tests and a four-point cost-weight sweep. Verify end-to-end decisions and explain the sensitivity analysis assumptions. |
| DSS-10 | Optionally generate Terraform configuration without deployment. | No generator exists. Any approved optional implementation must produce configuration only, with local verification and no cloud provisioning. |

Evidence must be reproducible. Identify illustrative fixtures as such and record source, date, scope, units, and assumptions for real-world inputs. Infrastructure cost must remain zero.

## Proposed enhancements

- **Phase 2 hardening.** Approved and implemented within the existing scope for validation, workload-note privacy, startup configuration, regression coverage, and zero-cost CI. [Independent review](PHASE_02_REVIEW.md)
- **Phase 3 workload model.** Independently reviewed and integrated into `development-v2`. [Model and boundaries](#phase-3-workload-model) · [Independent review](PHASE_03_REVIEW.md)
- **Phase 4 proposal.** Establish evidence-backed catalog data for comparable alternatives. [Proposed acceptance criteria](NEXT_TASK.md)
- **Later candidates.** Add immutable evaluation exports, catalog snapshots, explicit rank margins and uncertainty analysis, and saved comparisons or authentication if approved. Details and scope remain open. [Phase 1 audit](PHASE_01_REPOSITORY_AUDIT.md)

## Phase 3 workload model

| Field | Required for submission | Accepted values | Initial and preset default |
| --- | --- | --- | --- |
| Minimum vCPU | Yes | Whole number, 1–1,024 | 2 |
| Minimum RAM | Yes | 0.25–16,384 GiB | 4 GiB |
| Storage capacity | Yes, including unit | 1–1,000,000 GB or GiB | 100 GB |
| Estimated monthly outbound traffic | Yes, including unit | 0–10,000,000 GB or GiB | 200 GB |
| Monthly runtime | Yes | 1–744 hours | 730 hours |
| Workload notes | No | Optional text in the POST body | Empty in a new form. Each preset has contextual text. |

The ranges are application guardrails independent of provider limits. Decimal values are accepted for
quantities other than vCPU. Browser controls and the server use the same bounds and unit
choices. Flask rejects non-finite quantities, missing fields, and unsupported units. The initial
form, a GET without workload quantities, and legacy engine calls that omit every structured
field use the baseline defaults. A partially supplied workload must include all required fields.

GB uses 1,000,000,000 bytes and GiB uses 1,073,741,824 bytes. Storage is converted to GiB for
comparison. The 730-hour default is a planning convention for an always-on workload. A
calendar month can have 672, 696, 720, or 744 hours before any local-time adjustments. Set
runtime to expected operating hours. Traffic and runtime are usage inputs for later costing.
They do not change the fixed catalog prices or imply an outbound network throughput limit.

Each preset explicitly carries the same baseline resource assumptions so that differences in
the preset results continue to reflect the existing budget, certification, and preference inputs.
Preset C describes growth as a decision scenario without claiming measured demand or changing
the common starting workload.

### Capacity evidence and results

Flask passes the allowlisted form fields to the parser, which constructs one immutable
`Workload` for all alternatives in that decision. Results render the effective values, and
Edit requirements submits those fields in a POST body. Workload notes can still be present
in request bodies, rendered HTML, or telemetry.

The engine accepts optional `capacity_vcpu`, `capacity_ram_gib`, and `capacity_storage_gib`
fields alongside `capacity_source` and `capacity_evidence_status` (`verified` or
`illustrative`). Capacity must describe comparable vCPU, RAM, or usable storage for the
alternative. Missing, malformed, or unsourced values produce **Evidence unavailable**.
Comparable values can satisfy or fail a requirement. Sample-only evidence is labeled
illustrative and cannot confirm eligibility. Known failures exclude the row in the model.
Candidates that pass the existing gates and all three verified capacity checks rank ahead
of provisional candidates. Verified capacity applies only to workload fit. Budget and certification
claims require separate evidence. Scores within each group use the existing weighted formula.

The bundled CSV contains no structured, sourced capacity evidence. Its descriptions and
illustrative values are preserved. Its rankings are provisional and unsuitable as verified
provider recommendations. Only synthetic tests populate the capacity fields in Phase 3.
