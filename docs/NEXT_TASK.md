# Proposed Phase 6 · MCDA and eligibility improvements

**Status: proposed. Implementation requires explicit human approval.** Start from the conditionally
accepted Phase 5 revision on `development-v2`.
[Phase 5 findings](PHASE_05_REVIEW.md) · [Cost scope](REQUIREMENTS.md#phase-5-workload-based-cost-estimation)

## Objective

Use comparable evidence to score alternatives and distinguish recommendations supported by
the decision criteria from provisional candidates. Preserve the reviewed baseline as a regression
reference and explain expected changes in scenario results.

| Area | Proposed acceptance criteria |
| --- | --- |
| Evidence-aware cost scoring | Derive cost ratings from comparable, complete scoped estimates for the same workload, billing period, currency, and cost components. Document and test the cost utility function, its anchors, and how equal costs are handled. Partial subtotals may exclude an over-budget candidate under the Phase 5 rule. They cannot establish affordability or serve as comparable cost scores. |
| Five scoring rubrics | Define observable inputs, evidence requirements, rating anchors, and worked examples for cost, security, scalability, performance, and user-friendliness. Distinguish workload scope and certification from security scoring, and nominal CPU counts from measured or documented sustained performance. |
| Unknown evidence | Represent unverified criteria explicitly. Do not assign fabricated ratings, silently substitute legacy values, or present incomplete scores as directly comparable. Define how missing evidence affects scoring, ordering, and sensitivity. Test complete, partial, missing, and conflicting evidence. |
| Exact normalization | Divide each accepted weight by the actual accepted total. Verify that accepted totals on either side of 100% normalize to exactly one under the chosen numeric representation. Preserve the acceptance boundary unless a separate change is approved. |
| Ties and rounding | Document calculation precision, when values are rounded, how exact ties or displayed near-ties are shown, and deterministic display ordering. Test boundary ties and explain any rounding difference between displayed contributions and total. |
| Eligibility and recommendations | Separate confirmed recommendations from provisional candidates and excluded alternatives. Require the documented hard rules and scoring evidence for confirmation. Show unresolved requirements, known failures, and the absence of an eligible recommendation in results and sensitivity analysis. |
| Legacy fixture dependency | Remove or reduce the evidence catalog's dependency on illustrative ratings and fixture identifiers. Keep historical fixtures available for regression tests and visibly label any remaining illustrative mode. Obtain separate approval for a change to the comparison set, including replacing Azure B2s. |
| Pricing and reproducibility | Resolve outstanding evidence where feasible, including AWS Ireland gp3 rates, Azure Standard SSD operations, the AWS billing-unit interpretation, and provider egress allowance conditions. Reproduce relevant rates from official sources and preserve dated, scoped source extracts where practical. Keep unresolved prices explicit. |
| Representative scenarios | Document realistic common workloads and expected outcomes for a confirmed recommendation, mixed confirmed and provisional options, close scores or ties, and no eligible alternative. Compare each with the Phase 5 baseline and explain changes. |
| Verification | Add focused model and UI regressions, run the full suite, and verify result states and explanations in available browsers. Record runtime and visual verification limits. |

No paid APIs, authentication changes, infrastructure provisioning, or Terraform deployment are in scope.
