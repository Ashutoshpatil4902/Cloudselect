# Next task · Review Phase 2 baseline hardening

**Status: publication approved. Independent ChatGPT GEUE review is next.** Review the Phase 2 diff against
`development-v2` at `630fd4a6796e5a10fdf2e9508bc45d429a7cc509`, the acceptance criteria
below, and the [verification results](TEST_RESULTS.md). Record independent findings and obtain
separate approval before merging into `development-v2` or `main`.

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

The next proposed development phase is structured workloads and evidence-backed catalog data,
including a repeatable, itemized cost model. That phase requires separate approval. Authentication,
Terraform generation, and cloud deployment remain outside the approved Phase 2 scope.
