# Phase 7 workload scenarios

The three new evaluation cases compare the same catalog configurations for each
assumed workload. Sizing and budgets are stakeholder planning assumptions. No production
trace or stakeholder survey was collected. The 730-hour convention represents a
billable comparison month, and all disks remain allocated for the month under the
pricing scope. Preference weights are cost, security, scalability, performance and
ease of management in that order. [Forms and scenarios](../dss/scenarios.py)

| Scenario | Minimum vCPU / GiB RAM | Data disk / public outbound | Runtime | Hard rules | Weights |
| --- | --- | --- | --- | --- | --- |
| D. Startup development environment | 1 / 2 | 25 GB / 25 GB monthly | 160 h (20 working days × 8 h) | USD 20 scoped cap | 50/10/5/10/25 |
| E. Payment operations service | 2 / 4 | 80 GB / 100 GB monthly | 730 h | USD 65 scoped cap and deployment PCI DSS evidence | 15/50/5/20/10 |
| F. Growing public web application | 4 / 8 | 150 GB / 600 GB monthly | 730 h | USD 110 scoped cap and minimum stated capacity | 10/15/35/35/5 |

D assumes a development API with little traffic and time to stop the VM outside work.
The USD 20 planning cap leaves room above the complete USD 12.22 and USD 14.29
modeled estimates. E assumes an always-on API and a scoped VM allowance of USD 65,
above the complete USD 42.70 and USD 48.78 estimates. Compliance work is outside
the VM cost model. F uses a stakeholder ceiling of USD 110 for a single VM. Capacity
is the limiting requirement and the partial prices cannot validate the budget. The
budget explanations use estimates for context and do not imply that actual bills or
workload volume were measured.

| Current scope, published allowance available | AWS | Azure | Google Cloud | Outcome at scenario weights |
| --- | --- | --- | --- | --- |
| D | USD 12.22 scoped | USD 12.48 partial | USD 14.29 scoped | All provisional. Non-cost evidence is missing, and Azure budget fit is unresolved. |
| E | USD 42.70 scoped | USD 47.04 partial | USD 48.78 scoped | All provisional. PCI DSS evidence and non-cost observations are missing. |
| F | USD 77.40 partial | USD 80.94 partial | USD 97.16 partial | All excluded on verified nominal capacity. No priced configuration is substituted. |

Accepted Phase 6 presets A/B/C all used 2 vCPU, 4 GiB RAM, 100 GB storage, 200
GB outbound and 730 h. A had a USD 32 cap and B/C had USD 50 caps. B required PCI DSS.
All three excluded all providers at their baseline budgets. D lowers compute time
and quantities, E remains always-on with a smaller data and traffic profile and
retains mandatory PCI DSS, and F increases nominal capacity beyond the compared SKUs.
The historical presets and their results remain available.

Synthetic test observations demonstrate confirmed, tied, mixed and all-excluded
outcomes and exact sensitivity transitions. They are separate from these live
catalog evaluations. A calculation at 100% cost can rank a candidate when its required
hard rules and cost evidence suffice, even if the scenario's own weights cannot.
[Tests](../tests/test_sensitivity.py) · [Sensitivity method and results](PHASE_07_SENSITIVITY.md)
