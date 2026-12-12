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

## D-004 · Share input rules and retain weighted scoring

- **What.** Require finite numbers, positive budgets when provided, weights in 0–100, and a 100% total within an inclusive 0.01 percentage-point tolerance. Validate certifications against the choices rendered by the form. Use the resolved base weights in sensitivity analysis.
- **Why.** Invalid inputs previously produced recommendations or bypassed the budget comparison. Browser and server checks disagreed near the weight total boundary.
- **Why this approach.** Export the total and tolerance from Python to the form, keep Flask authoritative, and retain decimal inputs and the existing weighted-sum formula. Blank budgets still mean no cap.
- **Status.** Implemented and verified locally in Phase 2.

## D-005 · Carry editable workload notes in request bodies

- **What.** Submit the known fields back to the requirements route with a POST edit form. Ignore workload notes in GET query strings. Default debug off and leave the signing key unset unless configured.
- **Why.** Edit URLs put workload text in history and potentially in access logs. The prototype has no session-dependent feature that needs a default signing key.
- **Why this approach.** Preserve editing, including when all alternatives are excluded, with the existing rendered form and no new server-side state or session dependency.
- **Status.** Implemented and verified locally in Phase 2.

## D-006 · Restrict CI to free standard public runners

- **What.** Add a single read-only, time-limited test job on `ubuntu-24.04`, guarded by a public-repository check. The job uses neither artifacts nor caches.
- **Why.** CloudSelect was verified as public. GitHub lists standard hosted runners as free for public repositories. A private-repository guard prevents using a private compute allowance if visibility changes. [GitHub billing and usage](https://docs.github.com/en/actions/concepts/billing-and-usage)
- **Why this approach.** Test development pushes and pull requests with existing infrastructure and no deployment or paid services.
- **Status.** Implemented and linted locally. GitHub returned 403 when checking Actions policy, so repository-level execution policy is unverified.

## D-007 · Integrate the reviewed Phase 2 commits by fast-forward

- **What.** Advance `development-v2` to the independently reviewed Phase 2 commit and record the review in a documentation commit.
- **Why.** The user approved the reviewed revision for `development-v2` only. The fetched branch history supported a fast-forward.
- **Why this approach.** A fast-forward preserves the reviewed commits and keeps the accepted application and test content identical to the reviewed SHA.
- **Status.** Accepted. Exact normalization by the actual weight total belongs in a future MCDA review. POST bodies reduce URL exposure but can still be recorded by the browser or infrastructure. Review future CI triggers as branch conventions evolve. [Independent findings](PHASE_02_REVIEW.md)

## D-008 · Share a typed workload and explicit estimation units

- **What.** Use an immutable `Workload` with common form bounds, GB or GiB storage and outbound traffic, optional notes, and a 730-hour planning default within a 744-hour maximum.
- **Why.** Workload descriptions could not previously drive capacity checks. Explicit units and runtime avoid conflating the planning month with actual calendar duration.
- **Why this approach.** A typed parser feeds all alternatives and renders the same bounds in the UI. POST editing reuses the established privacy behavior without introducing persistent state.
- **Status.** Implemented on the Phase 3 review branch. [Full workload rules](REQUIREMENTS.md#phase-3-workload-model)

## D-009 · Keep unknown capacity provisional

- **What.** Compare required vCPU, RAM, and usable storage against comparable sourced values. Exclude known failures. Rank confirmed-fit candidates before provisional candidates, then use the existing weighted scores within each group.
- **Why.** Unsourced catalog descriptions cannot prove capacity eligibility. The original illustrative comparisons still serve as regression cases.
- **Why this approach.** A three-state capacity result retains the baseline rankings while separating modeled and verified evidence. No new provider specifications were added to the catalog.
- **Status.** Implemented on the Phase 3 review branch. Evidence-backed data is proposed for Phase 4.

## D-010 · Preserve Phase 3 evidence boundaries during integration

- **What.** Integrate the reviewed workload commit unchanged and keep capacity, budget, and certification evidence separate in the Phase 4 acceptance criteria.
- **Why.** Capacity fit alone cannot establish that an option satisfies a real-world budget or compliance requirement. The existing catalog remains illustrative.
- **Why this approach.** A fast-forward retains the reviewed code and avoids changing pricing, preset workloads, or provisional ranking behavior during integration.
- **Status.** Accepted on `development-v2`. Review provisional winner semantics during future MCDA work. [Independent review](PHASE_03_REVIEW.md)

## D-011 · Store and validate separate evidence categories offline

- **What.** Use a versioned JSON snapshot with provider-scoped provenance for configuration, capacity, pricing components, and certification references. Preserve the illustrative CSV independently.
- **Why.** A stable snapshot makes evaluations reproducible. Nominal capacity evidence cannot establish a full price or deployment compliance.
- **Why this approach.** A standard-library validator rejects ambiguous or invalid records without adding a network dependency. Unknown budget or certification evidence makes an otherwise viable candidate provisional. The ranking continues to use the documented fixture scores until an approved rubric change.
- **Status.** Implemented on the Phase 4 review branch. Schema v1 stores observed component prices and an explicitly unavailable monthly total.

## D-012 · Preserve baseline SKUs and document configuration limits

- **What.** Compare all three existing VM SKUs against the Phase 3 baseline in Western Europe using 128 GiB persistent data disks.
- **Why.** Retaining the SKUs exposes differences due to evidence handling without also replacing the alternatives. The Azure E10 128 GiB tier supplies a common nominal disk capacity.
- **Why this approach.** Document burst and shared-core behavior, unverified live availability, the Azure v1 lifecycle, and excluded price components. Use only scoped public rates actually observed.
- **Status.** Implemented on the Phase 4 review branch. [Evidence coverage](REQUIREMENTS.md#phase-4-evidence-backed-catalog)

## D-013 · Integrate Phase 4 as an intermediate evidence milestone

- **What.** Fast-forward the reviewed Phase 4 revision unchanged and carry evidence limits into the Phase 5 criteria.
- **Why.** The catalog supports traceable nominal capacity comparisons, while required billing rates, deployment certification, and source reproduction remain incomplete.
- **Why this approach.** A documentation-only follow-up preserves the reviewed implementation and makes the incomplete-cost boundary explicit. Required rates remain unknown until sourced, and a partial subtotal cannot confirm budget eligibility.
- **Status.** Conditionally accepted on `development-v2`. Phase 5 requires separate implementation approval. [Independent review](PHASE_04_REVIEW.md)

## D-014 · Pair the capacity catalog with dated regional pricing

- **What.** Store rates and billing rules in a separate offline pricing snapshot matched to catalog revision, provider, SKU, region, OS, and purchasing model.
- **Why.** Compute, persistent storage, and network prices have different metering scopes. Missing a matching observation cannot justify importing a price from a different region.
- **Why this approach.** A separate snapshot retains the accepted capacity and certification evidence and permits independent rate revisions. Keeping B2s and its legacy ID preserves the agreed comparison set while a possible successor is reviewed.
- **Status.** Implemented on the Phase 5 review branch. [Regional evidence](REQUIREMENTS.md#phase-5-workload-based-cost-estimation)

## D-015 · Keep partial subtotals separate from scoped monthly estimates

- **What.** Calculate decimal line items, round sums once to cents, and expose separate complete totals and partial subtotals. Allow a non-negative partial lower bound to disqualify an over-budget option. Require a complete estimate to confirm budget fit.
- **Why.** Unknown disk rates or missing billable counts can materially change affordability. A known-charge subtotal can still establish a failure when it already exceeds the cap.
- **Why this approach.** Component-level evidence and assumptions make the calculation reproducible while keeping capacity, cost, and certification findings independent.
- **Status.** Implemented on the Phase 5 review branch. Estimated amounts retain explicit scope and exclusions.

## D-016 · Integrate Phase 5 while preserving evidence and scoring boundaries

- **What.** Fast-forward the reviewed Phase 5 revision unchanged and carry its unresolved evidence and illustrative ratings into the Phase 6 proposal.
- **Why.** The independent arithmetic review supports the scoped costing implementation. The review did not reproduce numerical provider rates from external sources, and the comparison still has incomplete charges and illustrative scores.
- **Why this approach.** A documentation-only follow-up preserves the reviewed code and the boundary between a complete estimate, a partial subtotal, and a recommendation. Refining acceptance criteria records the work authorized for planning without changing decision behavior.
- **Status.** Conditionally accepted on `development-v2`. Phase 6 requires separate implementation approval. [Independent review](PHASE_05_REVIEW.md)

## D-017 · Use exact weighted evidence and explicit outcome states

- **What.** Normalize the actual accepted weight total, evaluate evidence for each criterion,
  and rank only supported eligible candidates. Exact ties share a rank. The historical CSV is
  read only when illustrative mode is selected.
- **Why.** A provisional candidate or a difference caused solely by display rounding cannot
  support a unique recommendation.
- **Why this approach.** Fractions retain the accepted input values through scoring.
  Whole-rubric completeness avoids imputing unknown ratings, and the contribution display
  reconciles with the total.
- **Status.** Implemented for independent review. [Decision method](PHASE_06_MCDA_METHOD.md)

## D-018 · Price Ireland gp3 using the reviewed direct EC2 scope

- **What.** Apply the current Ireland single-AZ gp3 price to retained boot and data
  storage. Keep the Azure and AWS egress caveats visible.
- **Why.** The current regional row resolves both AWS capacity rates. Azure's unknown
  billable operations still prevent a complete scoped estimate.
- **Why this approach.** The source row identifies the exact rate and region. The volume API
  and direct EBS worked examples support the GiB conversion without extrapolating from a
  different region. No comparison SKU was substituted.
- **Status.** Implemented in pricing revision `2026-12-11.2`. [Pricing evidence](PHASE_06_PRICING_EVIDENCE.md)

## D-019 · Integrate reviewed Phase 6 and retain the accepted scoring model

- **What.** Preserve the reviewed implementation and document the independent review and Phase 7 proposal.
- **Why.** The review supported conditional acceptance. Candidate-set effects, non-cost rubric evidence, and several forms of verification remain open.
- **Why this approach.** A fast-forward preserves the reviewed SHA. Phase 7 can compare cost utilities against the accepted min-max baseline and document which alternatives are unranked, subject to approval.
- **Status.** Phase 6 integrated into `development-v2`. Phase 7 remains proposed. [Independent review](PHASE_06_REVIEW.md) · [Proposed criteria](NEXT_TASK.md)

## D-020 · Solve exact one-way stability intervals

- **What.** Rescale the remaining weights proportionally, solve affine intersections,
  and evaluate 0% and 100% as separate points where evidence requirements may change.
- **Why.** A coarse sweep can miss rank changes, exact ties and discontinuities when
  evidence becomes required.
- **Why this approach.** Exact rational intervals cover every feasible value in one
  dimension and use the accepted eligibility and evidence rules. Inspecting all rank changes
  also captures disagreements among lower-ranked candidates.
- **Status.** Implemented for Phase 7 review. [Sensitivity method](PHASE_07_SENSITIVITY.md)

## D-021 · Isolate candidate-set, utility and allowance effects

- **What.** Evaluate leaving out comparable candidates, compare a fixed-anchor utility,
  and vary only the documented remaining egress allowance.
- **Why.** Changing a comparison set and changing a bill are distinct causes of a rating
  shift. Both can occur while evidence in another criterion remains unavailable.
- **Why this approach.** Independently labeled comparisons preserve the accepted default
  baseline and make evidence limits and cost assumptions traceable.
- **Status.** Implemented for Phase 7 review. [Comparisons](PHASE_07_SENSITIVITY.md#candidate-set-dependence)

## D-022 · Integrate reviewed Phase 7 and define the reproducibility handoff

- **What.** Preserve the reviewed implementation and record its conditional acceptance and Phase 8 acceptance criteria.
- **Why.** The one-way sensitivity method and scenario outcomes are supported within their documented scope. Repeatable records, academic traceability and broader usability evidence are open.
- **Why this approach.** A fast-forward retains the exact reviewed SHA. A documentation-only follow-up makes the review limits and deferred scope traceable without changing model behavior.
- **Status.** Phase 7 integrated into `development-v2`. Phase 8 remains proposed. [Independent review](PHASE_07_REVIEW.md) · [Proposed criteria](NEXT_TASK.md)

## D-023 · Use an exact, allowlisted evaluation export

- **What.** Offer deterministic versioned JSON derived from validated decision inputs and an explicit result projection.
- **Why.** Reviewers need stable numbers, scope and evidence without private free-text inputs.
- **Why this approach.** A POST download with explicit integer, decimal and rational encodings preserves the existing engine and privacy boundaries. An offline source digest records model identity without introducing a time or commit self-reference.
- **Status.** Implemented for independent review. [Export format](PHASE_08_EXPORT.md)

## D-024 · Reproduce academic artifacts locally

- **What.** Replay historical scenario revisions and generate tables and figures from model output. Record an independent local latency rehearsal.
- **Why.** A claim should trace to a dated snapshot, a test or a recorded measurement.
- **Why this approach.** The artifact script preserves the distinction between historical regression, provider catalog calculations, synthetic fixtures, and measurements from the local machine.
- **Status.** Implemented for independent review. [Evaluation evidence](PHASE_08_EVIDENCE.md)

## D-025 · Integrate reviewed Phase 8 and define final verification

- **What.** Preserve the reviewed implementation and document its conditional acceptance and Phase 9 criteria.
- **Why.** The current export and evidence artifacts support reproducibility. Full result verification, usability and official appendix traceability still need evidence.
- **Why this approach.** A fast-forward retains the exact reviewed SHA. A documentation-only follow-up makes deferred checks traceable and preserves the reviewed behavior.
- **Status.** Phase 8 integrated into `development-v2`. Phase 9 remains proposed. [Independent review](PHASE_08_REVIEW.md) · [Proposed criteria](NEXT_TASK.md)

## D-026 · Separate export consistency, replay and page binding

- **What.** Preserve v1 bytes and add nested checks plus replay against known local revisions. Compare the page's full decision digest before serving an attachment.
- **Why.** Shape checks and an input digest alone cannot detect altered output or a revision change between display and download.
- **Why this approach.** Internal consistency uses the published formulas. Independent replay reads pinned source and snapshot bytes. The browser flow compares the full result without storing workload notes. A stale evaluation can be recalculated explicitly.
- **Status.** Implemented for independent review. [Export rules](PHASE_08_EXPORT.md#validation-and-independent-replay)

## D-027 · Freeze the planned feature scope after Phase 9

- **What.** Preserve the reviewed implementation and limit future proposals to separately reviewable fixes, verification improvements and documentation corrections.
- **Why.** The remaining gates concern official academic traceability, evidence review, accessibility and presentation readiness.
- **Why this approach.** A fast-forward retains the exact reviewed SHA. The documentation-only follow-up records the freeze and leaves release-candidate approval separate.
- **Status.** Feature freeze active on `development-v2`. [Independent review](PHASE_09_REVIEW.md) · [Academic handoff checklist](NEXT_TASK.md)

## D-028 · Preserve a private development backup and review main integration separately

- **What.** Preserve complete history and tracked records privately while packaging a conventional standalone runtime. Leave tracked development records in Git until separate approval.
- **Why.** Runtime independence, scientific reproducibility and academic disclosure have distinct requirements.
- **Why this approach.** A verified Git bundle preserves ancestry and attribution. A filtered source ZIP excludes agent tooling. A draft main PR exposes the exact comparison for review without modifying main.
- **Status.** Feature freeze active. [Internal-record proposal](INTERNAL_RECORDS_PROPOSAL.md)

## Post-merge documentation review branch

**What.** Base the follow-up on the published PR #2 merge and advance the
existing handover review branch with a documentation-only commit.

**Why.** The corrections need review while the software feature freeze,
maintained heads, and existing development history remain intact.

**Why this approach.** A fast-forward to the merged baseline preserves the old
handover tip and keeps the remote branch count at 12. The review branch
temporarily carries a unique documentation commit. After approval, retain
that commit in the maintained history before considering branch deletion.
[Branch audit](REPOSITORY_HANDOVER.md#post-merge-branch-audit)
