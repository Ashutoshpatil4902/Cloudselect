# Design decisions

## D-001 · Use the audited commit as the V2 starting point

- **What.** Base `development-v2` on `5aa74509c4a465067482fe4c769349b557f1a714` and perform Phase 1.5 in a separate checkout.
- **Why.** The approved test results and findings apply to that revision. Existing uncommitted authentication work needs to remain intact.
- **Why this approach.** An isolated checkout allows a clean docs-only diff while retaining the upstream history and leaving existing work in place.
- **Status.** Applied locally in Phase 1.5. Publication pending approval.

## D-002 · Store the shared handoff in Git

- **What.** Use Markdown documents at a named Git commit to exchange status, requirements, decisions, verification, and next tasks between Codex and the ChatGPT GEUE Decision Support System project.
- **Why.** Both tools need a durable revision and a clear approval boundary. Chat context and shared links can have different permissions.
- **Why this approach.** Existing GitHub access and Markdown provide revision history and review without a new service, billing dependency, or write automation.
- **Status.** Applied locally in Phase 1.5. End-to-end GitHub handoff is pending publication and access from the receiving ChatGPT project.

## D-003 · Harden the baseline before expanding the model

- **What.** Propose validation, privacy, configuration, regression tests, and zero-cost CI as the next phase.
- **Why.** Invalid numeric inputs and workload notes in URLs are already verified on the baseline. Additional catalog and costing features would build on the same entry points.
- **Why this approach.** A bounded hardening phase addresses verified defects and adds safeguards before broader model changes.
- **Status.** Proposed. [Acceptance criteria](NEXT_TASK.md)
