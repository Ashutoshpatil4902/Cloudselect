# Academic submission preparation

Phase 9 is conditionally accepted as the final planned software development
milestone. The planned application feature scope stays frozen after PR #2 integrated the reviewed software into `main`.
Only targeted defect fixes, verification improvements and documentation
corrections may be proposed. Keep each change separately reviewable.

**Official academic submission readiness remains blocked** until the approved
Appendix A and Appendix B source documents are available and reconciled.

## Handoff checklist

- [ ] Obtain both approved appendix revisions and record their titles, approval dates and version identifiers.
- [ ] Reconcile each official requirement against the existing traceability matrix. Link implementation, tests, scenarios and artifacts. Record unresolved requirements and evidence gaps.
- [ ] Prepare the final academic report and presentation from the verified source material. Check every claim against its supporting evidence, including pricing scope, missing non-cost observations, certification applicability and the limits of local measurements.
- [ ] Verify the application on the actual presentation computer. Record the pinned revision, dependency health, catalog and pricing versions, startup with debug disabled, and the download and replay result.
- [ ] Complete available cross-browser, continuous keyboard focus and actual screen-reader checks. Record the browsers, devices, tested flows, failures and limits.
- [ ] Rehearse the timed group presentation on that computer. Preserve the offline exports, tables, figures, demo script and checksum manifest. Verify the fallback can be used without Flask or network access.
- [ ] Record the final software revision, hosted CI run and evidence versions in the submission package. Prepare the final release candidate for separate human approval.

Terraform generation and a final release tag each require separate approval.
Deployment, provisioning and additional expenditure are outside scope.
[Independent review](PHASE_09_REVIEW.md) · [Verification](PHASE_09_VERIFICATION.md) · [Presentation handoff](PHASE_09_SUBMISSION.md#presentation-handoff) · [Traceability](PHASE_08_TRACEABILITY.md)

For the release PR, branch review and standalone package, use the [repository handover](REPOSITORY_HANDOVER.md), [v2.0.0 release checklist](RELEASE_V2.0.0.md) and [installation guide](STANDALONE_INSTALLATION.md).

## Technical closure sequence

- [x] Confirm the repository owner merged PR #2 and the reviewed development revision is reachable from `main`. [Post-merge verification](TEST_RESULTS.md#post-merge-verification)
- [x] Integrate the contributor documentation corrections through [PR #3](https://github.com/Ashutoshpatil4902/Cloudselect/pull/3) and retain only the two maintenance branches.
- [ ] Independently review the internal tooling cleanup before integrating it into
  `main`. Confirm the university's disclosure requirements and prepare the AI
  Usage Declaration Form from the
  [verified private development records](INTERNAL_RECORDS_PROPOSAL.md).
- [ ] Obtain the approved Appendix A proposal and Appendix B final report requirements. Reconcile them against the recorded evidence before claiming submission readiness.
- [ ] Prepare the final report and Appendix C presentation. Verify the presentation computer, complete available browser and accessibility testing, and rehearse the timed group presentation including the offline fallback.
- [ ] Obtain final academic release approval before preparing the university submission package or creating the release tag.

[Standalone handover review](STANDALONE_HANDOVER_REVIEW.md) · [Private development records](INTERNAL_RECORDS_PROPOSAL.md) · [User guide](USER_GUIDE.md) · [Maintenance guide](MAINTENANCE_GUIDE.md)
