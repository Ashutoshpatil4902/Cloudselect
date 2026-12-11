# Phase 6 decision model

## Inputs, arithmetic, and display

The default engine mode is `evidence`. The catalog adapter does not read the CSV. The
historical CSV and fixed bills are still available through the explicitly named Python
`illustrative` mode for regression tests. Flask uses the evidence mode.

Each accepted weight must be finite and in [0, 100]. Flask parses browser numbers as
binary64 values. The shortest round-trip decimal spelling of each accepted value becomes
an exact rational. The accepted sum is [99.99, 100.01] inclusive, and every weight is
divided by that exact sum. A submission of 30.01, 25, 20, 15, and 10 therefore gives a
cost fraction of 3001/10001 and a normalized sum of exactly one. The browser provides
immediate feedback and the server applies the authoritative validation.

A full score is the sum of exact normalized weights times exact 1–5 utility ratings. A
zero-weight criterion contributes zero even if its rating is unknown. A positive weight
with missing or conflicting evidence blocks the overall score. Known facts and individual
contributions remain visible. Exact scores determine order. Exact ties share a competition
rank (1, 1, 3) and alternatives with equal scores appear by identifier. A first-place tie
shows the whole group. It has no unique winner. Different exact scores can share the
same displayed score.

Weights, ratings and score displays use two decimals with half-up rounding. For ranked
totals, the display floors individual contributions to hundredths and distributes the remaining
hundredths to the largest fractional remainders, breaking equal remainders by criterion
order. Those contributions add to the displayed total. For example, 1.234 and 2.344
display as 1.24 and 2.34 in a ranked score of 3.58. Unranked rows show any known contributions
rounded individually.

## Evidence and rubrics

Cost uses the same workload and comparison scope for each provider, with the same versioned
capacity and pricing snapshots, USD monthly units, destination, boot size, storage
retention, and explicit exclusions.
All required components must be priced and the capacity requirements must be verified.
At least two such alternatives are required in one scope. When costs differ, the lowest
estimate rates 5 and the highest rates 1. Each intermediate estimate `c` rates
`1 + 4 × (highest − c) / (highest − lowest)`. All equal rates receive 3. For example,
complete bills of $40, $50 and $60 give 5, 3 and 1. The published estimate rounded to
cents supplies the input. A lone comparable estimate or an incomplete estimate has
unknown utility. A comparable estimate may anchor utility even if its alternative is
later excluded on budget or certification. A cost rating describes relative price
preference within this set.

Each other rubric has four yes/no checks. Every check requires a dated, attributable
observation for the same SKU, region, and technical workload. An observation can
support either outcome. All four checks must be resolved to assign `1 + checks met`,
so 1 means no checks met and 5 means all four met. A missing matching observation is
unknown. Matching observations that disagree mark the criterion conflicting even if
other checks are missing. Configuration and benchmark reports must document the evaluated
system, measurement conditions and methods. The optional catalog observations validate
the structure, official provider HTTPS URL and date. Reviewers must check that the source
actually supports the exact observation. Matching the technical workload fingerprint
does not by itself establish comparable test methods.

| Criterion | Workload checks in the Phase 6 rubric | Scope and worked example |
| --- | --- | --- |
| Security | Least-privilege named admins, boot and data encryption, administrative ingress restrictions, and audit export of role changes and denials. | Check the deployed configuration and audit evidence. A hypothetical configuration passing three checks but failing audit export rates 4. A separate deployment-specific mandatory certification remains unresolved unless supported. |
| Scalability | Path to at least double vCPU and RAM in-region, availability of a second same-size instance, traffic distribution, and a two-instance rehearsal at 1.5× the one-instance load within the same service limits. | Record the topology, regional constraints and the single-instance load reference. A hypothetical candidate meeting the first two checks and failing the other two rates 3. An unrun rehearsal leaves the rubric unknown. |
| Performance | At least 80% of requested vCPU capacity after burst credits are exhausted, p95 response ≤200 ms, at least 50 successful requests/s per requested vCPU at ≤1% errors, and p95 persistent-disk read latency ≤20 ms. | Use the same reference application, requests, load shape and disk I/O profile across candidates. Report steady-state duration, burst state, memory, and storage. A hypothetical run that meets CPU, response and disk targets but fails the request-rate target rates 4. Nominal vCPU count alone supplies no sustained-performance observation. |
| Ease of management | Documented Linux deployment and fault diagnosis, patch and service restart within 15 minutes, and successful recovery of the test service and data within 60 minutes. | Use the same operator experience, Linux application, seeded service fault and recovery objectives. A hypothetical configuration that meets all four checks rates 5. |

These thresholds define tests for a reference workload, with synthetic examples for
verification. The live catalog has no qualifying non-cost observations. The fingerprint
uses vCPU, RAM, exact decimal-rational bytes for storage and outbound traffic, and
runtime. Notes are excluded. Explicit workloads for benchmark fixtures and a formal
protocol for comparing evidence collected by different teams are open work.

## Eligibility, outcomes, and sensitivity

Documented hard-rule failure excludes a candidate even if other criteria or requirements
are unresolved. A complete scoped estimate can confirm a budget cap, including equality.
A partial subtotal can prove failure only if known charges exceed the cap. A confirmed
candidate meets all requested hard rules and has a full score. Its rank determines
whether it is recommended. A provisional candidate has unresolved requirements or
insufficient scoring evidence and receives no overall score or rank. With provisional
candidates but no confirmed one, CloudSelect reports no defensible recommendation; if
every candidate fails, it reports that no alternative meets the hard rules.

The cost-weight sweep uses 20%, 30%, 40%, and 50%, preserves the proportions of the
other submitted weights, and shares the remainder equally when all other weights are
zero. It reuses the same workload, hard rules and evidence at every step. Exact ties,
no defensible recommendation and no eligible alternative are shown explicitly. A change
means the recommendation set or the outcome category changed. Sweep inputs continue to
be generated via binary64 division, then normalized exactly like other accepted inputs.
Broader sensitivity methods and uncertain inputs are proposed for Phase 7.

## Comparison with accepted Phase 5

The archived `598f9a4` checkout was rerun for the live cases below. They use 2 vCPU,
4 GiB RAM, 100 GB data storage, 200 GB outbound traffic, and 730 billable hours.

| Case | Phase 5 | Phase 6 |
| --- | --- | --- |
| Default, USD 40 | All excluded. | All excluded. The new AWS total replaces its incomplete subtotal. |
| A. Startup, USD 32 | All excluded. | All excluded. |
| B. Security-sensitive, USD 50 and PCI DSS | AWS shown as provisional winner at 4.40. | All excluded on price. PCI DSS evidence remains unknown. |
| C. Growth, USD 50 | AWS shown as provisional winner at 4.40. | All excluded on price. |
| Same workload, USD 80 | Google Cloud shown as provisional winner at 4.30 with legacy scores. | AWS and Google Cloud have comparable cost support, Azure remains partially priced, and no candidate has a full score. |
| Same workload, USD 80 and PCI DSS | Deployment certification remained unresolved and the model could still report a provisional winner. | The missing hard rule and scoring evidence block all recommendations. |

Functional verification also uses a synthetic low-traffic Linux service over 300 hours,
with a USD 100 cap, to exercise a confirmed lower-cost choice, a mix of confirmed and
unranked candidates, exact ties, displayed near-ties, and missing mandatory certification.
These fixtures did not exist in Phase 5. Phase 5 had no equivalent evidence rubric or
tie outcome. Their rates and checklist observations are test data.

[Pricing evidence](PHASE_06_PRICING_EVIDENCE.md) · [Verification](TEST_RESULTS.md)
