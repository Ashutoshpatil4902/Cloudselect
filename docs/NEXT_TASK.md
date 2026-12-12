# Proposed Phase 9 · Final system verification and academic submission readiness

**Status.** Proposed. Implementation requires explicit human approval.

Start from the integrated Phase 8 revision.
[Independent review](PHASE_08_REVIEW.md) · [Phase 8 evidence](PHASE_08_EVIDENCE.md) · [Traceability](PHASE_08_TRACEABILITY.md)

| Area | Proposed acceptance criteria |
| --- | --- |
| Final release verification | Pin the release SHA and environment. Verify dependencies, repeat the full local and hosted regressions, and record the results and limits against that SHA. |
| Nested export validation and result integrity | Define and test the complete v1 schema, including nested types and invariants, rational and decimal encodings, statuses, rankings and interval endpoints. Test rejection of malformed nested records and correct recomputation of altered results against the identified snapshots and software. Preserve notes exclusion and describe what digest verification establishes. |
| Display and export consistency | Compare the visible decision with its download across representative outcomes and exact ties. Verify input, revision, score, rounding, ranking, cost, evidence and interval parity. Test a snapshot change between rendering and download and make any mismatch apparent. |
| Historical reproduction | Re-run the Phase 6 and Phase 7 archive comparison from the named commits. Record input and revision provenance and explain any differences. |
| Academic artifacts | Regenerate canonical records, tables and figures in the recorded environment. Verify checksums for deterministic outputs. Report renderer-dependent differences separately and cross-check plotted values and units against the exported records. |
| Local latency statistics | Use the raw observations to calculate pooled success and error counts, pooled percentiles, and between-window variability. State the estimators, scheduled-start lag and sequential loopback limits. Keep local measurements separate from provider performance and rubric ratings. |
| Usability and accessibility | Verify desktop and mobile layouts, long-table overflow, navigation and downloads in available browsers. Check continuous keyboard focus order and visibility, disclosure activation, and screen-reader labels and reading order where available. Record gaps explicitly. |
| Official traceability | Obtain the approved Appendix A and Appendix B versions, map their statements to the implemented requirements, tests and artifacts, and identify outstanding requirements or evidence without inventing results. |
| Academic report and presentation | Prepare report and presentation material tied to reproducible artifacts. Distinguish provider evidence, scoped estimates, synthetic results and local observations. Record limits of provider comparability, available non-cost and certification evidence, Azure operations, and AWS egress billing assumptions. |
| Examination readiness | Rehearse the timed script on the actual presentation setup. Verify reproducible local startup, disabled debug mode, pinned revisions, offline fallback, artifact checksums and presentation links. |

Use free local tools. Optional Terraform configuration generation remains deferred
and requires separate approval. Deployment, provisioning and additional expenditure
are out of scope. Substantial rubric redesign, provenance scoring changes and SKU
substitutions require separate approval.
