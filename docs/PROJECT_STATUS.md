# CloudSelect project status

## Screening validation candidate

PRs #5 and #6 merged through `24baa1876d2a293bc8386b509841c7b2aea65c6d`. The [targeted review](SCREENING_METHOD.md) preserves strict semantics, historical evidence and draft answers. Feature freeze remains active. Independent review, owner integration and team judgement approval are pending. Earlier milestones below describe their respective revisions.

| Item | Status |
| --- | --- |
| Repository | [Ashutoshpatil4902/Cloudselect](https://github.com/Ashutoshpatil4902/Cloudselect) |
| Approved Phase 1 baseline | [`5aa74509c4a465067482fe4c769349b557f1a714`](https://github.com/Ashutoshpatil4902/Cloudselect/commit/5aa74509c4a465067482fe4c769349b557f1a714) |
| Phase 1 | Approved. Flask started successfully and all 19 upstream tests passed. |
| Phase 1.5 | Completed and published on `development-v2` at `630fd4a6796e5a10fdf2e9508bc45d429a7cc509`. |
| Phase 2 | Independently reviewed, accepted, and integrated into `development-v2`. [Review](PHASE_02_REVIEW.md) |
| Phase 3 | Independently reviewed, accepted, and integrated into `development-v2`. [Review](PHASE_03_REVIEW.md) |
| Phase 4 | Conditionally accepted as an intermediate milestone and integrated into `development-v2`. [Independent review](PHASE_04_REVIEW.md) |
| Phase 5 | Conditionally accepted as an intermediate milestone and integrated into `development-v2`. [Independent review](PHASE_05_REVIEW.md) |
| Phase 6 | Conditionally accepted as an intermediate milestone and integrated into `development-v2`. [Independent review](PHASE_06_REVIEW.md) |
| Phase 7 | Conditionally accepted as an intermediate milestone and integrated into `development-v2`. [Independent review](PHASE_07_REVIEW.md) |
| Phase 8 | Conditionally accepted as an intermediate milestone and integrated into `development-v2`. [Independent review](PHASE_08_REVIEW.md) |
| Phase 9 | Conditionally accepted as the final planned software milestone and integrated into `development-v2`. [Independent review](PHASE_09_REVIEW.md) |
| Feature freeze | Active. Targeted fixes, verification improvements and documentation corrections remain separately reviewable. [Academic handoff checklist](NEXT_TASK.md) |
| Standalone handover | Reviewed packaging and software integrated into the default branch by the repository owner in [PR #2](https://github.com/Ashutoshpatil4902/Cloudselect/pull/2). Planned application work remains frozen. [Handover review](STANDALONE_HANDOVER_REVIEW.md) |
| Published software | [Merged main revision](https://github.com/Ashutoshpatil4902/Cloudselect/commit/5c6eb7aeb268df83ce2a1c053bc75c2a5707e59e) has the same tree as the [reviewed development revision](https://github.com/Ashutoshpatil4902/Cloudselect/commit/3e2be1baa46208189ce3fb35dd68a386511eec79). All 252 tests passed from a default-branch clone and the standalone ZIP. [Post-merge verification](TEST_RESULTS.md#post-merge-verification) |
| Repository closeout | The remote retains `main` and `development-v2`. The internal tooling cleanup is ready for independent review on `development-v2`. [Private development records](INTERNAL_RECORDS_PROPOSAL.md) |
| Infrastructure | Local development only. No cloud resources provisioned. |

The approved baseline is a Flask/Jinja prototype with an independent Python decision engine and three illustrative VM alternatives. It already supports weighted scoring, budget and certification gates, preset scenarios, and explanations. The audit identified non-finite numeric inputs, workload notes in an edit URL, and an illustrative catalog without workload-based pricing. The earlier authentication patch is separate from this branch.

Phase 2 enforces finite numeric input, valid ranges, and supported certifications. Edit forms carry
workload notes in POST bodies. Debug is off by default and the Flask signing key is unset unless
explicitly configured. The catalog and preset outcomes are unchanged. The full suite passed on
Python 3.9.6 and 3.12. The hosted public-repository CI workflow passed for the independently reviewed commit. Full browser verification remains open.
[Verification details](TEST_RESULTS.md)

Phase 3 adds typed, validated workload inputs and explicit capacity evidence. The bundled
catalog remains illustrative, so results display provisional rankings. Default and preset
scores, exclusions, and sensitivity outcomes match Phase 2.
[Model and boundaries](REQUIREMENTS.md#phase-3-workload-model) · [Verification](TEST_RESULTS.md)

Phase 4 documents nominal capacity for three Western Europe configurations and two
observed Azure retail component rates. Comparable monthly prices and deployment certification
remain unresolved, and the 1–5 scores remain illustrative.
[Evidence coverage and comparison](REQUIREMENTS.md#phase-4-evidence-backed-catalog) · [Verification](TEST_RESULTS.md)

Phase 5 separates complete scoped estimates from partial subtotals. The baseline yields
USD 61.86 for Google Cloud under the documented scope. AWS and Azure remain incomplete.
Azure B2s stays in the comparison set pending a separate SKU decision.
[Priced scope](REQUIREMENTS.md#phase-5-workload-based-cost-estimation) · [Verification](TEST_RESULTS.md)

Phase 6 removed illustrative ratings from the live evaluation. AWS and Google Cloud now
have comparable scoped baseline estimates. Azure disk operations remain unquantified, and
none of the available records supports an overall ranking for the default weights.
[Pricing evidence](PHASE_06_PRICING_EVIDENCE.md) · [Verification](TEST_RESULTS.md)

Phase 7 adds exact one-way sensitivity for all five criteria, separate cost comparisons,
and three distinct modeled workloads. No non-cost observations qualifying for live scoring
were added. Browser keyboard and semantic checks passed in the in-app browser. Full
visual, cross-browser and screen-reader verification remain open.
[Scenario results](PHASE_07_SCENARIOS.md) · [Evidence plan](PHASE_07_EVIDENCE_METHOD.md)

Phase 8 adds deterministic exports, reproducible academic artifacts, a local latency
pilot, and an examination script. The appendix requirements
were later found in the course guidelines. Browser rendering and assistive checks remain open.
[Export format](PHASE_08_EXPORT.md) · [Traceability](PHASE_08_TRACEABILITY.md)

Phase 9 strengthens v1 validation and recomputation, checks display-to-download revision
consistency, and verifies the historical artifact checksums. Official appendix
reconciliation, screen-reader and cross-browser checks, and rehearsal on the actual
presentation setup remain open.
[Academic source material](PHASE_09_SUBMISSION.md)

## Maintenance records

Use the [maintenance guide](MAINTENANCE_GUIDE.md) for local setup, regression
testing, and release verification. The [development log](DEVELOPMENT_LOG.md),
[design decisions](DESIGN_DECISIONS.md), and [test results](TEST_RESULTS.md)
record the work and evidence.
