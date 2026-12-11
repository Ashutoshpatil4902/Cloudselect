# Proposed Phase 6 · MCDA and eligibility improvements

**Status: proposed. Implementation requires explicit human approval.** Start from the accepted
Phase 5 revision after independent review and any authorized integration.
[Cost evidence and assumptions](REQUIREMENTS.md#phase-5-workload-based-cost-estimation)

## Objective

Review how the DSS turns sourced estimates, capacity and certification evidence into
eligibility decisions and explainable rankings. Preserve the published baseline and document
any changes in behavior with representative scenarios.

| Area | Proposed acceptance criteria |
| --- | --- |
| Weight normalization | Evaluate dividing by the actual accepted weight total. Define rounding and tie behavior, validate boundaries, and verify that displayed contributions reconcile with the score. |
| Evidence-aware criteria | Propose transparent, reproducible rating rubrics. Use complete scoped costs where appropriate and define how missing rates affect cost scoring. Keep illustrative ratings visibly distinct from evidence-backed ratings. |
| Eligibility and provisional winners | Document the effect of unmet or unknown hard rules on ranking, winners, and sensitivity. Explain when provisional options can be shown and what an unresolved budget or certification gate means. Preserve the Phase 5 rule for incomplete cost. |
| Reproducible scenarios | Compare the audited cases and additional evidence-complete, incomplete, tied, and excluded cases. Record expected changes and expand tests for score and sensitivity behavior. |
| Catalog dependencies | Review legacy scoring identifiers and whether the retiring Azure SKU should be replaced. Obtain separate approval for any change to alternatives. Treat Azure disk operations and the missing current AWS disk rate as open evidence items. |
| Verification | Run the full suite and review the table, explanations, and provisional states in a browser. Document evidence and visual verification limits. |

No changes to normalization or provisional-winner semantics were made in Phase 5. No paid
APIs, authentication changes, infrastructure provisioning, or Terraform deployment are in scope.
