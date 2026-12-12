# CloudSelect v2.0.0 release checklist

The planned application feature scope is frozen. The reviewed software and
evidence are on `development-v2`. Final release and academic submission each
require their outstanding approvals. [Academic handoff gates](NEXT_TASK.md)

- [ ] Approve the contributor roster and public disclosures. Review the existing
  person-linked Git author addresses and confirm the project-approved distribution
  terms. The audited tracked tree had no license file.
- [ ] Reconcile the approved Appendix A and B requirements before claiming
  official academic readiness. Verify report and presentation claims against
  the supporting evidence.
- [ ] Verify on the presentation computer, complete available browser, keyboard
  and assistive checks, rehearse the timed presentation, and verify offline
  fallback.
- [ ] Fetch both branches. Pin the reviewed candidate commit and its
  catalog and price versions. Rerun tests, `pip check`, export replay,
  checksum comparison and the targeted secret/privacy checks.
- [ ] Obtain explicit approval for the release PR and subsequent tag.
- [ ] Open a reviewed PR from `development-v2` to `main`. Compare and test the
  actual merge result. After approval, use a history-preserving **merge commit**
  or an authorized fast-forward when available. Squashing or rebasing the range
  would change the published commit identities. If `main` moves, re-evaluate
  divergence and review any reconciliation before merging.
- [ ] Confirm the published `main` SHA, hosted CI for the exact result, and
  ancestry of the reviewed Phase 1–9 revisions. The last audited `main` had
  zero commits absent from `development-v2`.
- [ ] Build and test a standalone ZIP from the exact published release commit.
  Record its SHA-256, software SHA, catalog and pricing versions, and installation
  requirements. Keep the Git repository as the historical record.
- [ ] After separate tag approval, publish the `v2.0.0` tag against that validated
  SHA and attach the ZIP and checksum to the approved release.
- [ ] If branch cleanup is separately approved, recheck every tip and reference
  against retained history immediately before deleting any topic pointer.

Keep `main` and `development-v2`, original commit authorship, review records,
AI usage disclosures, and all academic artifacts. This checklist authorizes
no GitHub settings changes.

## GitHub metadata accepted in principle

**Description**

Academic decision support system for comparing AWS, Azure, and Google Cloud VM options using workload, scoped cost, evidence, and sensitivity analysis.

**Topics**

`decision-support-system`, `multi-criteria-decision-analysis`, `cloud-computing`,
`cloud-cost-estimation`, `sensitivity-analysis`, `reproducible-research`, `flask`,
`python`, `academic-project`.

Publishing this handover records the proposal. Applying it on GitHub remains a
separate settings change.

[Branch and privacy audit](REPOSITORY_HANDOVER.md) · [ZIP build and installation](STANDALONE_INSTALLATION.md)
