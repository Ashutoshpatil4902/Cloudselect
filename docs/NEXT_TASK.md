# Proposed Phase 3 · Structured workload model

**Status: proposed. Implementation requires explicit human approval.** Start from the published
Phase 2 integration on `development-v2`. Review the [approved requirements](REQUIREMENTS.md)
and [Phase 2 findings](PHASE_02_REVIEW.md) before setting the final Phase 3 scope.

## Objective

Replace the free-text-only workload description with validated inputs that represent a common
workload across AWS, Azure, and Google Cloud. Keep notes optional. Make units and assumptions
explicit so the inputs can support reproducible eligibility checks and workload-based cost
estimation once matching catalog evidence is available.

| Area | Proposed acceptance criteria |
| --- | --- |
| Workload definition | Define a reusable Python workload representation with minimum vCPU and RAM (GiB), storage capacity with a documented unit, estimated monthly outbound traffic in a documented unit, and expected monthly runtime in hours. Document which fields are required and which may be unset. |
| Validation | Reject missing required values, non-finite quantities, invalid units, and out-of-range values. Document when zero is valid, including zero outbound traffic. Align browser and server validation and keep the server authoritative. |
| Requirements workflow | Render structured fields with units, show the effective inputs in results, and preserve them when editing or reloading a preset. Keep workload notes out of generated URLs. |
| Scenario compatibility | Give each of the three existing presets explicit, documented workload values. Preserve current Phase 2 outcomes for the equivalent baseline unless a separately approved, documented eligibility rule changes them. |
| Model integration | Pass the same validated workload to each alternative evaluation. Demonstrate that changing a supported requirement can change workload fit when comparable evidence exists. Surface missing catalog evidence explicitly. |
| Evidence and cost boundary | Define the inputs and units needed for a later itemized cost model. Identify illustrative catalog values and missing evidence explicitly. Use documented sources for new factual provider inputs. Source-backed cost calculations and changes to MCDA normalization require approved scope. |
| Verification | Add workload parsing, boundary, preset, and route tests. Run the full suite and local browser or HTTP checks and record their limits. Keep infrastructure cost at zero. |

Keep Phase 2 follow-ups visible during planning. Full browser verification and CI trigger coverage
remain open. Exact weight normalization belongs in a separately approved MCDA phase. Terraform
deployment, authentication, and cloud provisioning are outside this proposed phase.
