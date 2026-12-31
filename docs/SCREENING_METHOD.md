# How to interpret a screening recommendation

**Review candidate, 31 December 2026.** The [48 checks](SCREENING_CHECKS.csv) map the [draft snapshot](../data/judgement.v1.json) to 37 official URLs. The snapshot dates identify the original observations. The technical review records qualifications alongside them. All team decisions remain pending. A documentation point expresses a proposed interpretation of a source. It cannot certify a deployment or establish comparative performance.

## From requirements to two decisions

Flask validates one workload, then loads local catalog and USD pricing snapshots. The engine converts storage units, estimates scoped monthly charges and checks mandatory constraints. Both outputs use the same normalized weights, wᵢ = inputᵢ / sum(inputs), and S = Σ wᵢ rᵢ. Rank uses exact fractions before rounding. Equal totals share a competition rank. Display precision can hide differences.

1. The [strict decision](PHASE_06_MCDA_METHOD.md) requires verified constraints and evidence for each positive weight. A known failure excludes. An unknown requirement or missing rating leaves a provisional candidate. Only complete comparable costs supply the strict relative cost rating. A known subtotal above budget still proves failure.
2. Screening starts from those failures. It requires verified sufficient CPU, RAM and data storage plus a calculable screening cost. Missing capacity leaves an option unresolved and unranked. A known failure takes precedence. The assumed Azure charge can exclude an option over budget. Deployment certification remains an explicit condition. A screen leader has no claim over unresolved options.
3. For each non-cost dimension use 1 plus the number of draft points across four checks. This assumes equal value within each criterion, additive trade-offs and no interaction. A missing bandwidth publication earns no documentation point. Actual bandwidth remains unknown. No retirement notice found on a specification page is weak support for the draft lifecycle point. Recheck before selection.
4. Calculate screening cost utility as max(1, 5 × cheapest feasible cost / option cost). A doubled cost earns 2.5. This keeps small relative differences small and preserves the 1–5 scale, but truncates differences above five times the minimum and depends on the cheapest included option. A cheaper, less completely priced configuration can benefit unfairly. All amounts are scoped USD planning estimates. Optional managed services, actual traffic, discounts and operational charges can change an invoice.
5. The screening JSON records both allowance cases when applicable, criterion checks and sources, exact scores, leaders, close contenders and one-way intervals. The embedded evidence record carries the effective inputs, normalized weights, snapshot identities and strict result. Recompute from these inputs with trusted matching files. Digests detect mismatches but do not authenticate the author.

## Assumptions under review

| Proposal | Reason and potential bias | Countercheck |
| --- | --- | --- |
| 10 Azure billable operations/s while running | A small-workload placeholder where operations are missing. No measured basis. Multiply hours by 3,600 and 10, divide by 10,000 and apply the USD rate. The uncapped approximation can penalize Azure. Actual transactions depend on I/O size, hourly caps and workload. | At 0, 10 and 50/s, D costs 12.48, 13.63 and 18.24 for Azure. Azure leads at zero. E costs 47.04, 52.30 and 73.32. The last exceeds 65. Supply monthly counts when known. |
| Sustained share ≥80% of requested vCPU | Reuses the strict reference tolerance for a 20% shortfall. No service-level validation. Favors higher baseline shares. AWS and Azure supply 0.4 equivalent, Google 1. Bursts depend on credits or scheduling. | E switches to Google at 40%. At 80% and 100% Azure leads narrowly. D stays AWS across these thresholds. |
| Published ≥1 Gbps | A coarse publication threshold. Burst and maximum values favor well-documented products. No workload peak test. | Withhold this point for everyone. E's Azure lead increases to about 0.20. D stays close. |
| ≥3,000 baseline IOPS | Chosen after observing AWS and Google specifications. Favors both over Azure. A per-volume figure differs from a shared per-instance figure. | Withhold only this point for all. E becomes 4.00 / 4.21 / 4.01 in AWS / Azure / Google order. Validate actual block size, queue depth and VM limits. |
| Strictly less than 0.10 from first | Shortlist heuristic, 2.5% of the four-point span. Symmetric, no statistical confidence interpretation. | A 0.01 margin would miss D's 0.0121 gap but retain E's 0.0058 gap. Exact ties remain ties. |
| Default USD 65 | Illustrates choice among three estimates, with no surveyed budget. A low cap favors lower scoped costs. | At 40 all fail. At 55 only AWS remains screened. At 65 all enter with full allowances. |

Review the [source matrix](SCREENING_CHECKS.csv) before voting. Default encryption depends on account, disk and key scope. Default firewall rules may be overridden at launch. Available memory and used memory differ, and an agent guide alone cannot rule out other routes. Check guest coverage. Managed backups, scaling, load balancing, patching and console access can require permissions, extra resources and fees. [Azure B-series v1 retirement](https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/lifecycle/retirements-and-capacity-restrictions) is announced for 15 November 2028. Review a replacement separately. No SKU or point changes were made.

## Reproduced results

Each cell gives monthly screening USD followed by score. The Azure strict subtotals for default, D and E are 55.74, 12.48 and 47.04 respectively. They cannot establish affordability.

| Case | AWS | Azure | Google | Interpretation |
| --- | --- | --- | --- | --- |
| Default | 52.14 / 4.50 | 61.00 / 4.13 | 61.86 / 4.36 | AWS leads. Strict provisional. |
| D | 12.22 / 4.55 | 13.63 / 4.39 | 14.29 / 4.54 | Shortlist AWS and Google. Strict provisional. |
| E | 42.70 / 4.20 | 52.30 / 4.21 | 48.78 / 4.21 | Azure 4.2123327 vs Google 4.2065191. All three are close. Verify PCI DSS before selection. Strict provisional. |
| A–C | Excluded | Excluded | Excluded | Budget failure in both models. |
| F | Excluded | Excluded | Excluded | Capacity failure in both models. |

Exhausting allowances moves default, D and E to Google. In D, AWS rises to 14.32 while Google stays 14.29. E's approximately 0.0058 advantage for Azure has no decisive practical meaning. Reversing one static answer at a time changes the leader set in 14/45 D, 15/45 E and 11/45 default trials. These are perturbations, not probabilities. The other three checks depend on requested CPU.

Moving only cost weight, redistribute remaining weights proportionally, equally if their original sum is zero. D switches Google to AWS at 10003/20353, E Azure to AWS at 523/3243, with exact ties at each boundary. In D, 100% cost selects AWS, security Azure, scalability AWS and Google jointly, performance Google, and ease Azure and Google jointly. D at 100% cost also confirms AWS among strict ranked options. One-way changes do not establish joint robustness. Validate preferences, prices, eligibility and operations with decision-makers before acting.
