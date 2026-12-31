# CloudSelect V2.0 requirements

## Screening validation addendum

Require verified sufficient vCPU, RAM and storage to screen. Keep unknown separate from insufficient. Enforce exact whole counts. Preserve strict evaluation/1 and offer separate screening/1 with reproducible inputs, software and dataset fingerprints, draft status, sources, USD assumptions, rankings and sensitivity. Reject stale downloads and altered records. See [acceptance tests](../tests/test_screening_validation.py) and [method](SCREENING_METHOD.md).

## Approved proposal requirements

These are the proposal requirements supplied for Phase 1.5. They describe the target system. Implementation remains subject to each phase's approval.

| ID | Requirement | Baseline and acceptance evidence |
| --- | --- | --- |
| DSS-01 | Capture structured workload requirements with explicit units. | Phase 3 accepts structured requirements. Synthetic fixtures demonstrate that increased capacity requirements can exclude a candidate with comparable evidence. |
| DSS-02 | Compare three comparable alternatives from AWS, Azure, and Google Cloud. | Three illustrative VM rows exist. Establish comparability for the same workload and document regional and service scope. |
| DSS-03 | Evaluate cost, security, scalability, performance, and user-friendliness. | The prototype labels user-friendliness as ease of management. Define a repeatable rubric and evidence for each criterion. |
| DSS-04 | Support configurable weights and weighted scoring. | The prototype provides sliders and weighted sums. Verify valid weight totals and trace scores to individual contributions. |
| DSS-05 | Apply mandatory eligibility constraints. | Budget and one certification label are supported. Verify exclusion reasons and that a failed mandatory constraint prevents recommendation. |
| DSS-06 | Estimate cost based on workload. | The baseline reads flat estimates from CSV. Demonstrate itemized, source-backed calculations with consistent units and explicit missing values. |
| DSS-07 | Show transparent rankings and explanations. | The baseline displays ranking, contributions, exclusions, and assumptions. Preserve these explanations and document ranking and tie policy. |
| DSS-08 | Provide three realistic evaluation scenarios. | Existing cost, security, and growth presets use illustrative data. Validate their workload assumptions and expected outcomes against documented evidence. |
| DSS-09 | Include functional testing and sensitivity analysis. | Upstream has 19 passing tests and a four-point cost-weight sweep. Verify end-to-end decisions and explain the sensitivity analysis assumptions. |
| DSS-10 | Optionally generate Terraform configuration without deployment. | No generator exists. Any approved optional implementation must produce configuration only, with local verification and no cloud provisioning. |

Evidence must be reproducible. Identify illustrative fixtures as such and record source, date, scope, units, and assumptions for real-world inputs. Infrastructure cost must remain zero.

## Proposed enhancements

- **Phase 2 hardening.** Approved and implemented within the existing scope for validation, workload-note privacy, startup configuration, regression coverage, and zero-cost CI. [Independent review](PHASE_02_REVIEW.md)
- **Phase 3 workload model.** Independently reviewed and integrated into `development-v2`. [Model and boundaries](#phase-3-workload-model) · [Independent review](PHASE_03_REVIEW.md)
- **Phase 4 evidence-backed catalog.** Conditionally accepted as an intermediate milestone and integrated into `development-v2`. [Evidence coverage and comparison](#phase-4-evidence-backed-catalog) · [Independent review](PHASE_04_REVIEW.md)
- **Phase 5 dynamic costing.** Conditionally accepted as an intermediate milestone and integrated into `development-v2`. [Evidence, formulas, and limits](#phase-5-workload-based-cost-estimation) · [Independent review](PHASE_05_REVIEW.md)
- **Phase 6 evidence-aware scoring.** Conditionally accepted as an intermediate milestone and integrated into `development-v2`. [Method](#phase-6-evidence-aware-scoring) · [Independent review](PHASE_06_REVIEW.md)
- **Phase 7 sensitivity and explanations.** Conditionally accepted as an intermediate milestone and integrated into `development-v2`. Exact one-way intervals cover five criteria. Candidate-set and allowance effects are identified separately from the accepted result. Three new scenarios use documented workload and budget assumptions. [Sensitivity](PHASE_07_SENSITIVITY.md) · [Scenarios](PHASE_07_SCENARIOS.md) · [Evidence methodology](PHASE_07_EVIDENCE_METHOD.md) · [Independent review](PHASE_07_REVIEW.md)
- **Phase 8 reproducibility.** Conditionally accepted as an intermediate milestone and integrated into `development-v2`. Canonical exports, scenario reproduction, academic artifacts, a local pilot and traceability are provided. Appendix alignment and broader usability remain open. [Evidence](PHASE_08_EVIDENCE.md) · [Traceability](PHASE_08_TRACEABILITY.md) · [Independent review](PHASE_08_REVIEW.md)
- **Phase 9 final verification.** Conditionally accepted and integrated into `development-v2`. The planned feature scope is frozen. v1 checks, replay, artifact integrity and local usability checks are recorded. Official appendix alignment and presentation readiness remain open. [Verification](PHASE_09_VERIFICATION.md) · [Academic source material](PHASE_09_SUBMISSION.md) · [Independent review](PHASE_09_REVIEW.md)
- **Later candidates.** Add immutable evaluation exports, catalog snapshots, explicit rank margins and uncertainty analysis, and saved comparisons or authentication if approved. Details and scope remain open. [Phase 1 audit](PHASE_01_REPOSITORY_AUDIT.md)

The planned technical implementation is complete under documented conditional acceptance.
Official academic compliance, target-machine verification, and release authorization
remain open. [User guide](USER_GUIDE.md) · [Maintenance guide](MAINTENANCE_GUIDE.md)

## Phase 3 workload model

| Field | Required for submission | Accepted values | Initial and preset default |
| --- | --- | --- | --- |
| Minimum vCPU | Yes | Whole number, 1–1,024 | 2 |
| Minimum RAM | Yes | 0.25–16,384 GiB | 4 GiB |
| Storage capacity | Yes, including unit | 1–1,000,000 GB or GiB | 100 GB |
| Estimated monthly outbound traffic | Yes, including unit | 0–10,000,000 GB or GiB | 200 GB |
| Monthly runtime | Yes | 1–744 hours | 730 hours |
| Workload notes | No | Optional text in the POST body | Empty in a new form. Each preset has contextual text. |

The ranges are application guardrails independent of provider limits. Decimal values are accepted for
quantities other than vCPU. Browser controls and the server use the same bounds and unit
choices. Flask rejects non-finite quantities, missing fields, and unsupported units. The initial
form, a GET without workload quantities, and legacy engine calls that omit every structured
field use the baseline defaults. A partially supplied workload must include all required fields.

GB uses 1,000,000,000 bytes and GiB uses 1,073,741,824 bytes. Storage is converted to GiB for
comparison. The 730-hour default is a planning convention for an always-on workload. A
calendar month can have 672, 696, 720, or 744 hours before any local-time adjustments. Set
runtime to expected operating hours. Traffic and runtime are usage inputs for later costing.
They do not change the fixed catalog prices or imply an outbound network throughput limit.

Each preset explicitly carries the same baseline resource assumptions so that differences in
the preset results continue to reflect the existing budget, certification, and preference inputs.
Preset C describes growth as a decision scenario without claiming measured demand or changing
the common starting workload.

### Capacity evidence and results

Flask passes the allowlisted form fields to the parser, which constructs one immutable
`Workload` for all alternatives in that decision. Results render the effective values, and
Edit requirements submits those fields in a POST body. Workload notes can still be present
in request bodies, rendered HTML, or telemetry.

The engine accepts optional `capacity_vcpu`, `capacity_ram_gib`, and `capacity_storage_gib`
fields alongside `capacity_source` and `capacity_evidence_status` (`verified` or
`illustrative`). Capacity must describe comparable vCPU, RAM, or usable storage for the
alternative. Missing, malformed, or unsourced values produce **Evidence unavailable**.
Comparable values can satisfy or fail a requirement. Sample-only evidence is labeled
illustrative and cannot confirm eligibility. Known failures exclude the row in the model.
Candidates that pass the existing gates and all three verified capacity checks rank ahead
of provisional candidates. Verified capacity applies only to workload fit. Budget and certification
claims require separate evidence. Scores within each group use the existing weighted formula.

The bundled CSV contains no structured, sourced capacity evidence. Its descriptions and
illustrative values are preserved. Its rankings are provisional and unsuitable as verified
provider recommendations. Only synthetic tests populate the capacity fields in Phase 3.

## Phase 4 evidence-backed catalog

The [offline snapshot](../data/catalog.v1.json) records schema version 1 and catalog revision
`2026-12-11.1`. Its separate configuration, capacity, pricing, and certification records
retain official source URLs, dates accessed, scope, units, and limitations. Validation checks
shape, supported schema version, IDs, allowed units and statuses, dates, source provenance,
and finite values. An unavailable measurement uses a null value. Application evaluation
opens bundled files only. The [Phase 3 illustrative CSV fixture](../data/cloud_alternatives.csv)
is unchanged and supplies the existing illustrative score rubric.

### Common workload and evidence coverage

The reference configuration is one on-demand, shared-tenancy x86-64 Linux VM without an
extra image license. The workload calls for two nominal vCPUs, 4 GiB RAM, 100 decimal GB of
raw data storage (about 93.13 GiB), 730 runtime hours, and 200 decimal GB of public outbound
traffic for the estimation month. Each configuration uses a documented 128 GiB persistent
data disk, with the boot disk separate. This compares nominal specifications and configured
block capacity. Usable filesystem space, sustained CPU equivalence, live stock, and account
quota were outside verification. USD retail components exclude taxes, credits, discounts,
and account terms. The egress destination and tier require a separate pricing decision.

| Candidate and region | Sourced configured capacity | Price observations and limitations |
| --- | --- | --- |
| AWS `t3.medium` · Ireland `eu-west-1` | 2 vCPU, 4 GiB, 128 GiB gp3. AWS documents a 20% baseline per vCPU. [T3](https://aws.amazon.com/ec2/instance-types/t3/) · [gp3](https://docs.aws.amazon.com/ebs/latest/userguide/general-purpose.html) | Ireland compute, storage and egress rates unavailable in this snapshot. T3 page sample prices apply to Northern Virginia. |
| Azure `Standard_B2s` · West Europe `westeurope` | 2 vCPU, 4 GiB, 128 GiB Standard SSD E10 LRS. B-series v1 has capacity limitations and an announced retirement on November 15, 2028. [Bv1 sizes](https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/general-purpose/bv1-series) · [Disk tiers](https://learn.microsoft.com/en-us/azure/virtual-machines/disks-types) · [Lifecycle](https://learn.microsoft.com/azure/virtual-machines/migration/sizes/previous-gen-series-capacity-limitations) | Public non-Windows compute meter 0.048 USD/hour and E10 LRS Disk meter 9.60 USD/disk-month, observed December 11, 2026. Meter IDs and exact query URLs are in the snapshot. Egress and comparable totals are unavailable. [Retail Prices API](https://learn.microsoft.com/en-us/rest/api/cost-management/retail-prices/azure-retail-prices) |
| Google Cloud `e2-medium` · Belgium `europe-west1` | 2 nominal shared-core vCPU, 4 GiB, 128 GiB zonal balanced Persistent Disk. The sustained allocation is one aggregate vCPU. [E2](https://docs.cloud.google.com/compute/docs/general-purpose-machines) · [Regions](https://docs.cloud.google.com/compute/docs/regions-zones) · [Disk types](https://docs.cloud.google.com/compute/docs/disks/regional-persistent-disk) | Belgium compute, storage and egress rates unavailable in this snapshot. Google uses binary GiB for these capacity and billing units. [Units and pricing](https://cloud.google.com/compute/disks-image-pricing) |

The two observed rates cover 2 of 9 component slots. The remaining seven are explicitly
unavailable. The app combines none of these components into a monthly total. It treats budget
fit as unknown when a budget is specified. ISO 27001, SOC 2, and PCI DSS references describe
provider programs. Their applicability to a particular deployment remains unknown for every
candidate. Sourced capacity can establish a capacity pass or failure while budget and security
remain independent. [AWS scope directory](https://aws.amazon.com/compliance/services-in-scope/) ·
[Azure offerings](https://learn.microsoft.com/en-us/azure/compliance/offerings) ·
[Google Cloud offerings](https://cloud.google.com/security/compliance/offerings)

### Comparison with the illustrative fixture

Every sourced candidate meets the same baseline **nominal** capacity requirements. Increasing
the vCPU minimum to three excludes all three. At the baseline, the fixture has unknown
capacity, illustrative monthly totals, and sample certification labels. The evidence-backed
evaluation has documented nominal capacity, unknown monthly totals, and no deployment
certification determination. Its score values are inherited from the fixture and remain provisional.

| Scenario | Fixture result | Evidence-backed result |
| --- | --- | --- |
| Default, USD 40 cap | AWS leads at 4.35. All three pass the sample budget gate. | AWS leads provisionally at 4.35. Budget fit is unknown for all three. |
| A, USD 32 cap | GCP leads at 4.45. Azure is excluded under its sample price. | GCP leads provisionally at 4.45. Azure stays provisional because its monthly price is unresolved. |
| B, PCI DSS and USD 50 cap | AWS leads at 4.40. The fixture excludes GCP because its sample labels omit PCI DSS. | AWS leads provisionally at 4.40. GCP stays provisional. GCP leads at 40% and 50% cost weights, where the fixture kept AWS first because GCP was excluded. |
| C, growth priorities | AWS leads at 4.40. | AWS leads provisionally at 4.40. Technical workload quantities are unchanged. |

An evidence-backed catalog is one input to the DSS. The published rankings still use an
illustrative rubric and cannot establish the cheapest option, sustained performance, or compliance.

## Phase 5 workload-based cost estimation

The [pricing snapshot](../data/pricing.v1.json) uses schema v1 and revision `2026-12-11.1`,
paired with [capacity catalog `2026-12-11.1`](../data/catalog.v1.json). Each price is scoped
to provider, region, SKU, shared-tenancy on-demand Linux x86-64, USD, and a documented
billing unit. Sources were accessed on December 11, 2026. The snapshot records meter/SKU
identifiers and effective dates where the source exposes them. The estimator loads both
snapshots offline and refuses to substitute rates across mismatched scope or catalog revisions.

### Regional price coverage

| Alternative | Compute | Persistent data and boot disks | Internet egress to Europe |
| --- | --- | --- | --- |
| AWS `t3.medium` · Ireland `eu-west-1` | USD 0.0456/hour, shared Linux On Demand, matched to AWS Price List row `47NTBKB4KMUU98P8`, effective December 1, 2026. [Compute offer file](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonEC2/current/eu-west-1/index.csv) | Single-AZ gp3, binary GiB-month capacity pricing. A current Ireland capacity rate could not be confirmed from the regional price list or price page. A historical regional example and prices from other regions are excluded. [EBS pricing](https://aws.amazon.com/ebs/pricing/) | Public internet from Ireland. Assume the entire 100-unit pooled allowance is unused. Paid tier endpoints after the allowance are 10,240, 51,200, 153,600, and 511,900 billing units, with rates USD 0.090, 0.085, 0.070, and 0.050 per unit. The offer labels the unit GB and uses binary tier sizes. The model interprets that GB as GiB. [Ireland transfer offer](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AWSDataTransfer/current/eu-west-1/index.csv) · [Allowance and contact threshold](https://aws.amazon.com/ec2/pricing/on-demand/) |
| Azure `Standard_B2s` · West Europe `westeurope` | USD 0.048/hour. Reproduced the B2s non-Windows primary consumption meter. | Reproduced E10 LRS at USD 9.60/disk-month and obtained E1/E2/E3/E4/E6 amounts of USD 0.30/0.60/1.20/2.40/4.80 for 4/8/16/32/64 GiB. Billable operations remain unknown. The observed operations meter is USD 0.002 per 10,000 but the workload does not specify the count or hourly distribution used by the cap. [Retail Prices API](https://learn.microsoft.com/en-us/rest/api/cost-management/retail-prices/azure-retail-prices) · [Disk billing](https://learn.microsoft.com/en-us/azure/virtual-machines/disks-understand-billing) | Microsoft Premium Global Network, Europe origin. Assume the first 100 decimal GB are available. Paid tier increments are 10,000, 40,000, 100,000, and up to the 500 TB total contact threshold in GB. Rates are USD 0.087, 0.083, 0.070, and 0.050 per GB. [Azure bandwidth](https://azure.microsoft.com/en-us/pricing/details/bandwidth/) |
| Google Cloud `e2-medium` · Belgium `europe-west1` | USD 0.03685773/hour from the Belgium E2 shared-core On Demand table. [General-purpose VM pricing](https://cloud.google.com/products/compute/pricing/general-purpose#e2_shared-core_machine_types) | Belgium zonal balanced Persistent Disk at USD 0.10/GiB-month for both disks. [Disk pricing](https://cloud.google.com/compute/disks-image-pricing) | Premium Tier, Belgium origin to Europe. No free North American egress allowance is applied. Cumulative tiers end at 1,024 and 10,240 GiB, then continue at the final rate. Rates are USD 0.12, 0.11, and 0.08 per GiB. [Network pricing](https://cloud.google.com/vpc/network-pricing#internet_data_transfer_rates) · [Free usage scope](https://cloud.google.com/free/docs/free-cloud-features) |

Ten of the twelve core provider/component combinations have matched regional prices. AWS boot
and data share the missing gp3 rate. Azure has all four core rates, but the additional required
disk operations quantity is missing. Google Cloud is complete within the documented scope.
Google's public tables expose the observed rates without a separate effective date. Microsoft
documents the next-generation `Standard_B2ls_v2` at 2 vCPU and 4 GiB. It is a replacement
candidate given B-series v1 retirement. Any substitution requires regional availability and
price verification and separate approval for the SKU and score mapping.
[Azure Bsv2 specifications](https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/general-purpose/bsv2-series)

### Calculation and budget rules

- **Compute.** Billable runtime hours × hourly rate. The default 730 hours describes the estimation workload, independent of actual month length. The model takes total billable hours and does not infer a pattern of starts or per-start minimum charges.
- **Disks.** Convert GB or GiB using bytes, round requested capacity up to whole GiB, and apply the product minimum or smallest priced tier that fits. The data disk can vary within the catalog's documented 128 GiB comparison configuration. The boot disk is separately provisioned at 32 GiB. Each is retained for one full billing month, including when the VM is stopped. Capacity rates multiply GiB-month, and Azure disk-tier prices multiply disk-month.
- **Egress.** Convert to the documented billing units, apply the modeled unused allowance, then price the remaining traffic by its marginal tier. Traffic beyond a quote threshold is explicitly unpriced. The scenarios assume an otherwise unused allowance and no account traffic occupying paid tiers.
- **Scope.** AWS T3 Standard mode is assumed to avoid Unlimited surplus CPU-credit charges. Baseline disk performance and a public IPv6 topology are assumed. Public IPv4, NAT, load balancers, CDN, snapshots, extra replicas, extra disk performance, licenses, taxes, support, discounts, credits and account fees are excluded from this specific estimate. In-scope Azure Standard SSD operations keep Azure incomplete when the quantity is unknown.
- **Budget.** Amounts are calculated with decimal arithmetic before rounding totals and subtotals once to cents (half up). Complete scoped estimates may evaluate the cap, including equality. A partial subtotal can prove the cap is exceeded under the documented scope. At or below the cap it leaves budget fit unknown. Missing required prices are never zero. A zero-use egress component is explicitly shown as no usage. Certification and capacity are evaluated separately.

For the baseline of 730 hours, 100 GB data storage, a 32 GiB boot disk, and 200 GB of
internet egress, the model yields an AWS **USD 52.14 complete scoped estimate**, an Azure
**USD 55.74 partial subtotal**, and a Google Cloud **USD 61.86 complete scoped estimate**.
The earlier default cap of USD 40 excluded all three. The form now starts at USD 65. These amounts are
workload estimates. Actual invoices depend on metered use, allocation, account terms,
deployment topology, and charges outside this scope. The MCDA weights, illustrative scores,
and provisional selection rules are unchanged.

## Phase 6 evidence-aware scoring

The user approved Phase 6 for the dedicated review branch. The five approved criteria,
configurable weights, hard rules and structured workload are retained. The live model
requires sufficient comparable evidence for each positive weight, checks known failures
before recommending, and makes unresolved evidence visible. Historical settings remain
available in the illustrative regression mode. The independent review recommends conditional
acceptance and identifies open evidence and verification gaps. Phase 7 requires separate
implementation approval.

[Rubrics, arithmetic, examples and scenario comparison](PHASE_06_MCDA_METHOD.md) · [Pricing evidence](PHASE_06_PRICING_EVIDENCE.md)
