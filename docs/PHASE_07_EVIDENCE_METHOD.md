# Phase 7 non-cost evidence plan

The four checks per rubric and their ratings remain as accepted in Phase 6. The criteria
require comparable observations for the evaluated workload, not generic capability or
availability claims. The sources below were consulted on 2026-12-11 to assess method
and applicability. None of the reviewed sources supplied a complete set of qualifying
observations for the current CloudSelect workload and configurations. No cloud
resources were provisioned and no rubric evidence was added.

## Threshold rationale and candidate protocols

| Rubric checks | Rationale and limits | Proposed comparable observation |
| --- | --- | --- |
| Named least-privilege admins, both disks encrypted, default-deny administrative ingress, two audited administrative event types | NIST AC-6, SC-28, SC-7 and AU-family controls support the control objectives. Exact event choices and operator roles are project acceptance choices. Documentation of a provider capability cannot establish deployment compliance. | Collect the evaluated IAM assignments, both disk settings, the effective ingress policy and an audit excerpt for a role change and an access denial. Check authorized and unauthorized paths without publishing identities. Run the same review twice from a clean configuration. Record pass/fail, timestamps and any gaps in network or operator scope. [NIST SP 800-53 Rev. 5](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final) |
| Documented same-region resize with 2× CPU/RAM, a second same-size instance, routing to both, two instances serving 1.5× single-instance load at the same limits | SPEC Cloud IaaS supports controlled multi-instance scaling methodology. The 2× and 1.5× thresholds are provisional. A single nominal spec or a resize path does not prove a successful scale-out exercise. | Record the regional resize and quota constraints. Fix software, request mix and load generator. Compare three 30-minute steady windows at each topology after warmup. Log requests/s, p95 latency, errors, routing distribution and any replication or failover assumptions. This requires an exactly matching public run to substantiate a provider claim under the zero-cost scope. [SPEC Cloud IaaS 2018 run rules](https://open.spec.org/cloud_iaas2018/docs/OsgCloudRunRules2018.pdf) |
| Sustained capacity ≥80% of requested vCPU | Provider credits and documented VM variability justify controlling credit state and CPU generation. The 80% target is provisional. Nominal vCPU count and short burst measurements are insufficient. | Pin the CPU workload, build, thread count and CPU scheduling method. For credit-based SKUs, record credit mode and verify credits are depleted before measurement. For shared-core SKUs, record the documented scheduling model and report sustained capacity under contention. Compare CPU service time and application work per second over three separately started 30-minute measured windows. [AWS credit model](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-credits-baseline-concepts.html) · [Azure B-series credits](https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/b-series-cpu-credit-model) · [Google E2 scheduling](https://cloud.google.com/compute/docs/general-purpose-machines#e2_shared-core) · [Software Microbenchmarking in the Cloud](https://research.chalmers.se/en/publication/511491) |
| Application p95 ≤200 ms and ≥50 successful requests/s per requested vCPU at ≤1% errors | Tail latency, throughput and error rates are established service-level indicators. The numerical targets are reference-workload assumptions and require empirical and stakeholder justification. | Fix origin and generator placement, endpoint mix, request/response sizes, dataset and network scope. Apply the same offered rate and schedule of load steps. Exclude a documented warmup, sample at least three 30-minute steady windows and retain raw histograms with timeout counts. Report p95 milliseconds, successful requests/s and error fraction separately. [Google SRE service-level objectives](https://sre.google/sre-book/service-level-objectives/) |
| Persistent-data disk p95 read ≤20 ms | SNIA supports workload specification and steady-state measurement. The 20 ms threshold is provisional and depends on access pattern, queue depth, cache, storage tier and dataset. | Use the same versioned fio profile with dataset size relative to cache, block size, read/write mix, I/O engine, queue depth and preconditioning recorded. Use a disposable file and match volume allocation and performance limits. Report p95 read duration in ms and sustained IOPS after stabilization across three 30-minute runs. [SNIA performance test specification](https://www.snia.org/tech_activities/standards/curr_standards/pts) · [fio documentation](https://fio.readthedocs.io/en/latest/fio_doc.html) |
| Repeatable Linux deployment, diagnosis from logs and metrics, patch/restart ≤15 min, recovery of service and data ≤60 min | Service diagnosis and tested recovery are supported by operational guidance. The 15- and 60-minute limits are provisional service objectives. Diagnose and deployment checks depend on operator experience and instructions. | Use the same clean Linux image, service, scripted fault, recovery dataset and runbook conditions. Define start/stop events and verify restored data and service health. Record minutes, operator experience, documentation version, failed attempts and unresolved dependencies. Repeat three times with clean environments and rotating operators where feasible. [Google SRE monitoring guidance](https://sre.google/sre-book/monitoring-distributed-systems/) · [NIST SP 800-34 Rev. 1](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final) |

Run durations are proposed protocol parameters. Extend them if needed to reach sustained
behavior and record deviations. Summarize between-run variation, sample size and
measurement error. If comparable evidence disagrees, record it as conflicting and
keep the positively weighted criterion unscored. Security design checks support
their own scope and cannot verify a deployment certification.

## Zero-cost collection and applicability

1. **Official documentation.** Record exact excerpts or dated links for AWS EC2
   `t3.medium` in `eu-west-1`, Azure `Standard_B2s` in `westeurope`, and Google
   Compute Engine `e2-medium` in `europe-west1`. Record the Linux image and
   on-demand comparison scope, and which claim the document can substantiate. Nominal
   specifications and general capability documents remain scoped facts.
2. **Independent data.** Screen the open Chalmers cloud microbenchmark study and
   SPEC's published runs for exact SKU, region, runtime and configuration matches.
   Extract observed units, sample counts and methodology with publisher attribution
   and dataset identifiers. Use unmatched data for protocol design only. The reviewed
   studies illustrate variability and reproducibility challenges. Their reported
   outcomes cannot be transposed to these workloads.
   [Chalmers publication and full text](https://research.chalmers.se/en/publication/511491) · [SPEC results](https://spec.org/results/)
3. **Local rehearsal.** Use existing local hardware and test fixtures to rehearse
   the load generation, percentile capture, storage instrumentation, boundary logic,
   and deployment/diagnosis/recovery workflow. Publish the exact commands and
   sanitized artifacts with local hardware and software versions. Set provider, SKU
   and region to not applicable for local results. Use the resulting artifacts to
   verify instrumentation and repeatability. They cannot substantiate a provider
   score. Leave remaining provider observations unknown without a matching free
   source.

For each proposed observation, capture authorship, canonical source URL or repository
and digest, date accessed and observed, method and version, provider/SKU/region,
configuration and workload fingerprint, units, raw sample artifact, window and
repeat count, repeatability, uncertainty and applicability decision. Record missing
items explicitly. Exclude private logs and credentials. This is a proposed record
convention. The current schema supports official provider HTTPS sources with scope
matching. A future revision could add typed independent and local provenance with
reviewed publisher identifiers, reproducible artifact hashes and explicit scope
fields. Accept independent benchmarks as provider evidence only after match and
reproducibility checks. Keep local observations in a separate evidence class.
