# Proposed Phase 5 · Dynamic workload-based cost estimation

**Status: proposed. Implementation requires explicit human approval.** Start from the accepted
Phase 4 catalog revision after independent review and any authorized integration.
[Catalog evidence and comparison](REQUIREMENTS.md#phase-4-evidence-backed-catalog)

## Objective

Use the structured workload and dated, scoped provider rates to compute auditable monthly
USD estimates. Expose which required charges are known and how missing evidence affects
budget fit.

| Area | Proposed acceptance criteria |
| --- | --- |
| Billing inputs and evidence | Obtain comparable regional compute, persistent disk, and public internet egress rates from official sources. Declare the outbound destination, network tier, included allowances, storage tier, currency, rate effective dates when available, and boot-disk assumptions. Preserve source and scope for every rate. |
| Transparent calculation | Calculate compute from expected hours, storage from the provider's billable size or tier and applicable retention interval, and egress from converted traffic units and documented tiers. Use decimal money arithmetic and show each applied rate, unit, quantity, and rounding rule. |
| Incomplete evidence | Show available line items and any explicitly partial subtotal. A missing required rate must never be treated as free or pass a budget gate. A complete comparable estimate may evaluate budget fit. Capacity and certification evidence remain separate. |
| Reproducibility | Record catalog revision, billing assumptions, input workload, and output breakdown. Use offline snapshots and distinguish estimates from quotes or invoices. |
| Regression coverage | Verify representative manual calculations, zero egress, storage boundaries and conversions, partial evidence, budgets at equality, visibility in Flask, and changes caused by different runtime and traffic. Run the full suite and local verification. |

Provisional winner semantics and weight normalization belong to separately approved MCDA work.
No paid APIs, cloud provisioning, authentication changes, or Terraform deployment are in scope.
