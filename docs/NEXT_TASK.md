# Academic submission preparation

Phase 9 is conditionally accepted as the final planned software development
milestone. The planned application feature scope is frozen on `development-v2`.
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
