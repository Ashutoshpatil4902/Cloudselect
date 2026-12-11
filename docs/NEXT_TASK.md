# Next proposed task · Phase 2 baseline hardening

**Status: proposed. Human approval is required before implementation.** Start from the approved Phase 1 baseline plus the Phase 1.5 documentation commit after publication is authorized.

| Work item | Proposed acceptance criteria |
| --- | --- |
| Finite numeric inputs | Reject NaN and positive or negative infinity for budget and weights with a clear validation response. |
| Budget and weight ranges | Preserve blank budget as no cap. Require a positive finite budget when present. Define weight bounds of 0–100 and one documented rule for the 100% total. Test valid boundary values and invalid totals. |
| Certification values | Accept only the documented choices or no requirement. Surface unknown choices as validation errors. |
| Browser and server parity | Use the same supported ranges, precision, and total policy in the UI and backend. Keep the server authoritative for direct requests. |
| Workload note privacy | Preserve the edit workflow without placing workload note text in generated URLs. Verify the form and edit behavior with synthetic notes. |
| Debug and configuration | Default debug off, keep debug opt-in for local development, and remove the known fallback for deployed secret configuration. Document safe startup behavior and verify it locally. |
| Regression tests | Cover the audit findings and preserve preset results and valid evaluation behavior. Run the full test suite and a local HTTP smoke test. |
| Proposed CI | Review repository settings and applicable free allowances before enabling GitHub Actions. If zero-cost execution is confirmed and approved, use a small Linux job to install dependencies and run pytest on relevant development pushes and pull requests. Avoid paid runners and services. Keep local verification if zero-cost execution cannot be confirmed. |

Workload-based costing, catalog replacements, authentication, Terraform generation, and cloud deployment belong to separately approved scope. Phase 2 ends with an evidence-backed handoff for human review.
