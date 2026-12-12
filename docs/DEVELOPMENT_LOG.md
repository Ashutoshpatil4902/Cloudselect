# Development log

## Phase 1 · Repository audit

Reviewed upstream `main` at `5aa74509c4a465067482fe4c769349b557f1a714`, ran the complete 19-test suite, started Flask, and checked live HTTP behavior and model edge cases. The baseline was approved. [Audit](PHASE_01_REPOSITORY_AUDIT.md)

## Phase 1.5 · Agent workflow and project documentation

Created `development-v2` from the exact audited commit in a separate local checkout. The remote already contained `main` and `improve-ui-and-fixes`. It had no `development-v2` branch at inspection. The earlier uncommitted authentication work was preserved in its original checkout.

Added repository instructions, a reusable workflow skill, and a shared record of scope, decisions, test results, AI assistance, and the next proposed task. The source and test suite remain at their upstream versions. Phase 2 and GitHub publication await separate human approval. [Design decisions](DESIGN_DECISIONS.md) · [Test results](TEST_RESULTS.md) · [Next task](NEXT_TASK.md)

## Phase 2 · Baseline hardening

The user approved Phase 2. Created the local `phase-2/baseline-hardening` branch from the verified
`development-v2` commit `630fd4a6796e5a10fdf2e9508bc45d429a7cc509`. Aligned validation rules,
moved edit data to POST bodies, defaulted the debugger off, and removed the signing-key fallback.
The sensitivity calculation now uses the same resolved base weights as the main decision when
individual fields are omitted. The decision formulas, catalog, and preset outcomes are unchanged.

Added regression coverage and a public-only standard GitHub Actions test job. All 60 tests,
loopback HTTP checks, DOM checks, and workflow linting passed. GitHub Actions execution was
outside local verification. Publication and merging await review. [Test results](TEST_RESULTS.md)

### Phase 2 publication review

The user approved publishing only the dedicated Phase 2 branch after verification. The complete
suite and all 41 Phase 2 regression cases passed. A comparison against the archived base commit
matched the complete default and preset decision and sensitivity outputs. The reviewed diff
is limited to hardening, tests, guarded CI, and documentation. Independent ChatGPT GEUE review
and separate merge approval are pending.

### Phase 2 integration

The ChatGPT GEUE Decision Support System project recommended accepting the published Phase 2
commit. The user approved integrating it into `development-v2` only. The fetched branch matched
the reviewed SHA and was two commits ahead with no divergence. Integrated by fast-forward and
reran the full suite on Python 3.9.6 and 3.12. The next task is the proposed structured workload
model, pending approval. [Independent review](PHASE_02_REVIEW.md) · [Phase 3 proposal](NEXT_TASK.md)

## Phase 3 · Structured workload model

The user approved Phase 3 from `development-v2` at
`024f38594a9a12842c52db8fdccf3318a6438d2d`. The branch adds typed workload input, shared
validation, POST editing, and capacity evidence checks. Presets now carry explicit baseline
workloads. Their prior exclusions, ranks, scores, and sensitivity results are preserved.
The bundled catalog remains illustrative and its capacity is unavailable to the model.
Synthetic fixtures exercise confirmed and disproved capacity fit.

Extended the public-only CI workflow to the Phase 3 branch. The handoff awaits independent review.
[Workload rules](REQUIREMENTS.md#phase-3-workload-model) · [Verification](TEST_RESULTS.md) · [Phase 4 proposal](NEXT_TASK.md)

### Phase 3 integration

The ChatGPT GEUE Decision Support System project recommended accepting
`d11e35dc7eea9f052b0ae74b5c638435d107614d`. The user approved integration into
`development-v2`. The fetched branch matched the reviewed SHA and was one commit ahead
with no divergence. The integration used a fast-forward followed by documentation updates.
Both local suites passed, and the reviewed hosted run was confirmed.
[Independent review](PHASE_03_REVIEW.md) · [Phase 4 proposal](NEXT_TASK.md)

## Phase 4 · Evidence-backed catalog

The user approved Phase 4 from `development-v2` at
`6f107f73bab024c589848c7cd16ff3b9c9be0f7c`. Official provider sources were accessed
December 11, 2026. Added the offline versioned snapshot and schema validation, checked the
public Azure retail meter responses, and kept the illustrative CSV intact for regression and
score inputs. The app now uses the sourced catalog, with explicit unknown budget and
certification gates and source links on the provider page. No dynamic estimator or MCDA
formula change was introduced. Independent review is pending.
[Comparison](REQUIREMENTS.md#phase-4-evidence-backed-catalog) · [Tests](TEST_RESULTS.md)

### Phase 4 integration

The ChatGPT GEUE Decision Support System project recommended conditional acceptance of
`8cfd8b329d4a330cd0f1f755d4e5bcbd08ce0608` as an intermediate milestone. The user authorized
integration into `development-v2` only. The fetched reviewed branch was one commit ahead with
no divergence. Integrated by fast-forward and reran both local test suites. Recorded the
review and refined the proposed Phase 5 price coverage and budget-gate criteria.
[Independent review](PHASE_04_REVIEW.md) · [Phase 5 proposal](NEXT_TASK.md)

## Phase 5 · Dynamic workload-based cost estimation

The user approved Phase 5 from `development-v2` at
`c304136f40932c22e3deabbbc61d4b11f429ac96`. Added the offline regional pricing snapshot,
decimal cost calculator, and Flask breakdown. Reproduced Azure compute and disk meters and
checked Google Cloud Belgium rates and AWS Ireland compute and transfer in official sources.
AWS gp3 remains unpriced for Ireland. Azure Standard SSD operations remain unquantified.
Google Cloud has a complete baseline estimate within the defined scope.

Added price matching, arithmetic, tier, retention, missingness, budget, and Flask regressions.
The original catalog, illustrative fixture, MCDA scoring and ranking files remain unchanged.
Independent review is pending. [Evidence](REQUIREMENTS.md#phase-5-workload-based-cost-estimation) · [Tests](TEST_RESULTS.md)

### Phase 5 integration

The ChatGPT GEUE Decision Support System project recommended conditional acceptance of
`dff328f3abbddcebd5d0e6e106cdecd42d814077` as an intermediate milestone. The user authorized
integration into `development-v2` only. The fetched reviewed branch was one commit ahead
with no divergence. Integrated by fast-forward and reran both local test suites. Recorded
the evidence limits and refined the proposed MCDA and eligibility acceptance criteria.
[Independent review](PHASE_05_REVIEW.md) · [Phase 6 proposal](NEXT_TASK.md)

## Phase 6 · Evidence-aware MCDA and eligibility

The user approved Phase 6 on `phase-6/evidence-aware-mcda` from integrated revision
`598f9a4a8bd975108c88fe83afb2c64d59fc52d7`. The branch uses exact weight and score
arithmetic, comparative cost utility, workload-scoped evidence rubrics, and independent
eligibility and recommendation decisions. The original fixture remains in the historical
regression mode. The Ireland gp3 evidence completes the AWS estimate within scope. The three
preset budgets exclude all alternatives when the new rate is applied. Local automated,
HTTP and DOM accessibility evidence was recorded for independent review.
[Method and comparison](PHASE_06_MCDA_METHOD.md) · [Verification](TEST_RESULTS.md)

### Phase 6 integration

The user approved integrating the independently reviewed
`a72a20a13f46812509337f669705ba27d9b475a1` into `development-v2`. The branch advanced
by fast-forward from `598f9a4a8bd975108c88fe83afb2c64d59fc52d7`, preserving the reviewed
implementation. Both local Python environments passed all 196 tests. The follow-up
commit records the conditional acceptance, open evidence and verification gaps, and
proposed Phase 7 criteria.
[Independent review](PHASE_06_REVIEW.md) · [Verification](TEST_RESULTS.md#phase-6-integration-verification)

## Phase 7 · Sensitivity analysis and explanations

Implemented on `phase-7/sensitivity-explanations` from integrated Phase 6 revision
`0add5593625718a2df34bd75fd8d3267a85b588a`. The branch adds exact sensitivity and
explanations, fixed-anchor and candidate-set comparisons, a source-bounded egress
allowance study, and three workload scenarios while preserving the original presets.
The accepted scoring formulas, rubrics, catalog records, pricing observations and
SKU set remain the baseline. Independent review is pending.
[Method](PHASE_07_SENSITIVITY.md) · [Scenarios](PHASE_07_SCENARIOS.md) · [Verification](TEST_RESULTS.md)

### Phase 7 integration

The user approved integrating the independently reviewed
`62a33d5545825fd1b36f4459f5d8cc5da0906702` into `development-v2`. The branch advanced
by fast-forward from `0add5593625718a2df34bd75fd8d3267a85b588a`, preserving the reviewed
implementation. Both local Python environments passed all 213 tests. The follow-up
commit records the conditional acceptance, remaining verification and evidence gaps,
and proposed Phase 8 criteria.
[Independent review](PHASE_07_REVIEW.md) · [Verification](TEST_RESULTS.md#phase-7-integration-verification)

## Phase 8 · Evaluation reproducibility and academic evidence

Implemented on `phase-8/reproducibility-evidence` from integrated Phase 7 revision
`9e64b9ac67051de1e5c7b9465c86072c8107b914`. The branch exports canonical notes-free
decision records, reproduces the accepted scenarios, generates report artifacts,
and records the zero-cost local measurement pilot. The accepted engine, sensitivity
method, pricing data and alternatives remain in use. The examination script and
requirements matrix list open accessibility and appendix evidence. Independent review
is pending.
[Export](PHASE_08_EXPORT.md) · [Evidence](PHASE_08_EVIDENCE.md) · [Demo](PHASE_08_DEMO.md)

### Phase 8 integration

The user approved integrating the independently reviewed
`7e3fe743550966ba87095e15a409dc965247993b` into `development-v2`. The branch advanced
by fast-forward from `9e64b9ac67051de1e5c7b9465c86072c8107b914`, preserving the reviewed
implementation. Both local Python environments passed all 221 tests. The follow-up
commit records conditional acceptance, open verification and evidence, and proposed
Phase 9 acceptance criteria.
[Independent review](PHASE_08_REVIEW.md) · [Verification](TEST_RESULTS.md#phase-8-integration-verification)

## Phase 9 · Final verification and academic readiness

Implemented on `phase-9/final-verification` from integrated Phase 8 revision
`65fcbbe200153f246744c60927d5389cde884c6f`. The branch validates nested v1 records,
replays available trusted software and inputs, guards page downloads against
evaluation changes, and records the historic checksums and pooled local latency.
The accepted scoring, sensitivity and historical evidence files are preserved.
The readiness report separates verified checks from pending academic handoff gates.
[Verification](PHASE_09_VERIFICATION.md) · [Submission material](PHASE_09_SUBMISSION.md)

### Phase 9 integration and feature freeze

The user approved integrating the independently reviewed
`756a0f9a331d7b5a75da34bb64dc97e55f9edf56` into `development-v2`.
The branch advanced by fast-forward, preserving the reviewed implementation.
Both local environments passed all 252 tests and dependency checks. The
documentation-only follow-up records conditional acceptance, freezes the planned
feature scope and tracks the remaining academic handoff gates.
[Independent review](PHASE_09_REVIEW.md) · [Academic handoff checklist](NEXT_TASK.md)

### Standalone repository handover

Prepared the team and contributor records, branch and privacy audit, GitHub
metadata proposal, release checklist and installation guide on a separate
documentation topic branch. The archive smoke test passed from a clean
extraction. No application changes were introduced under the feature freeze.
[Repository handover](REPOSITORY_HANDOVER.md) · [Verification](TEST_RESULTS.md#standalone-handover-verification)

### Final technical handover

Integrated independently reviewed `bfcef6166ba0fb62bf6c1c362924e9f0182da3a9`
unchanged into `development-v2`. Added installation, user and maintenance
documentation, complete attribution boundaries, and a separately reviewable
internal-record proposal. The planned software implementation is complete
under conditional acceptance and the feature freeze remains active.
Main integration is a draft handoff awaiting independent and human review.
[Handover review](STANDALONE_HANDOVER_REVIEW.md) · [Release plan](RELEASE_V2.0.0.md)

## Post-merge verification and documentation review

The repository owner merged [PR #2](https://github.com/Ashutoshpatil4902/Cloudselect/pull/2) at `8c85e95bb08994cb5af1b0a713b187c022b46660`.
The exact tree matches the reviewed `development-v2` revision `ba3159f42b4a7c716b3c3169128ba4279fd47849`.
A default-branch clone and a standalone ZIP independently passed all 252
tests and loopback checks. The review branch updates clone instructions,
historical CI links, and the technical closeout records. [Test evidence](TEST_RESULTS.md#post-merge-verification)

The feature freeze remains active. Synchronizing the maintained branches,
deleting topic pointers, changing metadata, removing tracked files, and
tagging each remain approval-gated. [Branch audit](REPOSITORY_HANDOVER.md#post-merge-branch-audit)
