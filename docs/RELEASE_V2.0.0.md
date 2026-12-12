# CloudSelect v2.0.0 release checklist

The planned application feature scope is frozen. The reviewed software and
evidence are on the default branch following PR #2. Final release and academic submission each
require their outstanding approvals. [Academic handoff gates](NEXT_TASK.md)

- [ ] Approve the contributor roster and public disclosures. Review the existing
  person-linked Git author addresses and confirm the project-approved distribution
  terms. The audited tracked tree had no license file.
- [ ] Reconcile the approved Appendix A and B requirements before claiming
  official academic readiness. Verify report and presentation claims against
  the supporting evidence.
- [ ] Complete the separate university AI Usage Declaration Form using the
  verified private development records. Review it alongside the
  [public disclosure](../CONTRIBUTORS.md#ai-assistance-and-academic-disclosure).
- [ ] Verify on the presentation computer, complete available browser, keyboard
  and assistive checks, rehearse the timed presentation, and verify offline
  fallback.
- [ ] Fetch both branches. Pin the reviewed candidate commit and its
  catalog and price versions. Rerun tests, `pip check`, export replay,
  checksum comparison and the targeted secret/privacy checks at the final tag candidate.
- [x] Verify the owner merged [PR #2](https://github.com/Ashutoshpatil4902/Cloudselect/pull/2), the resulting main tree matches the reviewed development tree, and the reviewed Phase 1–9 revisions remain reachable.
- [ ] Independently review the internal tooling cleanup on `development-v2`.
  After approval, integrate it into `main` and synchronize the maintained branches.
  [Private development records](INTERNAL_RECORDS_PROPOSAL.md)
- [ ] Verify hosted CI for the exact final revision. The PR #2 merge SHA has no hosted run because pushes to `main` do not trigger the current workflow. [Test evidence](TEST_RESULTS.md#post-merge-verification)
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

## Post-merge documentation and branch synchronization

The repository owner merged PR #2 using a merge commit. The resulting revision
is [`8c85e95bb08994cb5af1b0a713b187c022b46660`](https://github.com/Ashutoshpatil4902/Cloudselect/commit/5c6eb7aeb268df83ce2a1c053bc75c2a5707e59e). Use the default-branch clone:

```sh
git clone https://github.com/Ashutoshpatil4902/Cloudselect.git
```

The contributor documentation corrections were integrated through
[PR #3](https://github.com/Ashutoshpatil4902/Cloudselect/pull/3). The repository
retains `main` and `development-v2`. After independent review and approval,
integrate the reviewed cleanup into `main` with history preserved and
synchronize `development-v2`. Refresh both heads and check ancestry first.
Recheck tests, ZIP checksum, and hosted CI at the intended release revision.
Review the CI trigger gap separately if exact-revision coverage is still
unavailable. Repository topics, visibility, licensing, and the release tag
remain subject to their own approvals.
