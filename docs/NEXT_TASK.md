# Proposed Phase 5 · Dynamic workload-based cost estimation

**Status: proposed. Implementation requires explicit human approval.** Start from the conditionally
accepted Phase 4 revision on `development-v2`. Review the [Phase 4 findings](PHASE_04_REVIEW.md)
and [catalog evidence](REQUIREMENTS.md#phase-4-evidence-backed-catalog).

## Objective

Use the structured workload and comparable regional rates to produce auditable monthly USD
estimates for AWS EC2, Azure Virtual Machines, and Google Compute Engine. Keep the scope of
each estimate visible and make missing evidence explicit in the budget decision.

| Area | Proposed acceptance criteria |
| --- | --- |
| Regional price coverage | Prioritize official rates for **compute, persistent data storage, boot storage, and public internet egress for all three providers**. Match service, SKU, region, OS, purchasing model, storage tier, currency, rate date, and billing unit. Record unverified rates explicitly. Reproduce the Azure retail meter observations and recheck Google Cloud primary sources. |
| Comparable configuration | Assess whether a current-generation Azure SKU should replace B2s before the catalog is finalized. Document the chosen configuration and any approval needed to change alternatives or legacy score identifiers. Keep nominal and sustained CPU evidence distinct. |
| Storage and runtime | Define separate data and boot disk quantities, billable units and tiers, and retention intervals. Document whether disks are retained while a VM is stopped, any provisioned-capacity minimum, and how the estimation month differs from actual billing periods. |
| Traffic and allowances | Declare egress origin, traffic destination, service tier, route, volume unit, and applicable tiers or allowances. Document the scope of any free allowance and apply it only when justified for the assumed account and workload. Show unit conversions and tier boundaries. |
| Other charges and exclusions | State how required or optional boot-image licenses, public IPv4, snapshots, disk operations, provisioned performance, and burst charges are handled where applicable. Identify exclusions such as taxes, credits, negotiated discounts, and account-level fees. Missing evidence for a required component keeps the estimate incomplete. |
| Calculation and budget gate | Show source, rate, billing unit, quantity, decimal calculation, and rounding for each component. A missing required rate must never be treated as zero. Label known line items and any partial subtotal separately. Partial subtotals cannot confirm budget eligibility. Only a complete comparable estimate may evaluate the cap. Keep capacity and certification evidence separate. |
| Reproducibility and presentation | Record catalog revision, billing assumptions, workload input, evidence dates, and the itemized result. Clearly label outputs as scoped estimates. Actual invoices can differ because of usage, account terms, metering, and other charges. Keep evaluation offline. |
| Regression coverage | Verify representative manual totals, zero egress, traffic allowances and tier changes, persistent disk conversion and retention, boot disk charges, out-of-scope charges, missing rates, budget equality, and Flask display. Run the full suite and local verification, and record any browser limits. |

Provisional winner semantics and weight normalization belong to separately approved MCDA work.
No paid APIs, cloud purchases or provisioning, authentication changes, or Terraform deployment are in scope.
