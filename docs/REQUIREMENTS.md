# CloudSelect V2.0 requirements

## Approved proposal requirements

These are the proposal requirements supplied for Phase 1.5. They describe the target system. Implementation remains subject to each phase's approval.

| ID | Requirement | Baseline and acceptance evidence |
| --- | --- | --- |
| DSS-01 | Capture structured workload requirements with explicit units. | Today the workload is free text. Demonstrate that changing a structured workload field changes relevant estimates or eligibility. |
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
- **Phase 3 proposal.** Add a structured workload model and explicit units before expanding cost and catalog behavior. [Proposed acceptance criteria](NEXT_TASK.md)
- **Later candidates.** Add immutable evaluation exports, catalog snapshots, explicit rank margins and uncertainty analysis, and saved comparisons or authentication if approved. Details and scope remain open. [Phase 1 audit](PHASE_01_REPOSITORY_AUDIT.md)
