# CloudSelect repository handover

Audit baseline `5158cb6d925c17e822e00414b9bc0732b971510c` on
`development-v2`. GitHub reported a public repository with `main` as its default
branch, an empty description, and no configured topics, tags or published releases.

## Branch audit

The counts compare each fetched branch with the audited `development-v2` head.
“Only in branch” counts commits outside `development-v2`, irrespective of which
files those commits touched. The tip IDs below resolve to the original commits.

| Public branch | Tip | Only in development-v2 | Only in branch | Proposed disposition after approval |
| --- | --- | ---: | ---: | --- |
| `development-v2` | `5158cb6` | 0 | 0 | Retain as the integrated development and handover record. |
| `main` | `5aa7450` | 19 | 0 | Retain as the existing default and future release target. |
| `improve-ui-and-fixes` | `c405c8c` | 20 | 0 | Eligible for cleanup after release approval and branch recheck. Pull request #1 was merged. |
| `phase-2/baseline-hardening` | `09c3efc` | 15 | 0 | Eligible for cleanup after release approval and branch recheck. |
| `phase-3/structured-workload` | `d11e35d` | 13 | 0 | Eligible for cleanup after release approval and branch recheck. |
| `phase-4/evidence-backed-catalog` | `8cfd8b3` | 11 | 0 | Eligible for cleanup after release approval and branch recheck. |
| `phase-5/dynamic-cost-estimation` | `dff328f` | 9 | 0 | Eligible for cleanup after release approval and branch recheck. |
| `phase-6/evidence-aware-mcda` | `a72a20a` | 7 | 0 | Eligible for cleanup after release approval and branch recheck. |
| `phase-7/sensitivity-explanations` | `62a33d5` | 5 | 0 | Eligible for cleanup after release approval and branch recheck. |
| `phase-8/reproducibility-evidence` | `7e3fe74` | 3 | 0 | Eligible for cleanup after release approval and branch recheck. |
| `phase-9/final-verification` | `756a0f9` | 1 | 0 | Eligible for cleanup after release approval and branch recheck. |

No fetched public branch contained unique unmerged commits. Local branches in
the active checkout matched their audited remote counterparts before the handover
branch was started. `origin/HEAD` is a symbolic pointer to `main`. This handover
uses a local documentation topic branch. Keep it until the handover is reviewed.
An earlier local checkout has an uncommitted authentication prototype. That
workspace was left untouched and the prototype remains outside the frozen
release scope.

Removing an integrated topic pointer would preserve its commits through
`development-v2` and, after release integration, through `main`. Before any
approved cleanup, fetch again, confirm the topic is an ancestor of the retained
release history, check open pull requests and branch-based links, and retain the
reviewed SHA and CI links. Keep any branch with unique contributions until those
commits have been separately reviewed. No branch deletion or history rewrite was
performed. [Merged prototype pull request](https://github.com/Ashutoshpatil4902/Cloudselect/pull/1)

## Proposed GitHub metadata

### Description

Academic decision support system for comparing AWS, Azure, and Google Cloud VM options using workload, scoped cost, evidence, and sensitivity analysis.

### Topics

`decision-support-system`, `multi-criteria-decision-analysis`, `cloud-computing`,
`cloud-cost-estimation`, `sensitivity-analysis`, `reproducible-research`, `flask`,
`python`, `academic-project`.

## Public repository credential and privacy review

Gitleaks 8.30.1 reported zero findings in the active checkout and Git patches
reachable from the fetched branch heads using `git --all --full-history` log
options. Separate scans of commit messages and the public prototype pull-request discussion also reported zero findings. An additional tracked-file check covered common credential filenames,
email-like strings and developer home paths. The current text match was the
synthetic user-info URL in a catalog validation test. No credentials were
detected in these checks. GitHub's secret-scanning alerts endpoint returned 404
with the available account. The hosted alert state and any unreachable objects
or archived GitHub content were outside this verification.

Public commit metadata contains two person-linked, non-noreply email addresses.
The handover omits those addresses and preserves the original Git author records.
The repository also deliberately includes public contributor identifiers,
synthetic scenarios, and disclosed local measurement evidence. Accordingly,
the audit cannot confirm that there is no personal information in public Git
history. Review the existing metadata with the contributors before release.
A source ZIP created from the approved commit excludes Git metadata.

[Contributors](../CONTRIBUTORS.md) · [AI usage](AI_USAGE_LOG.md) · [Release checklist](RELEASE_V2.0.0.md) · [Standalone installation](STANDALONE_INSTALLATION.md)

## Final integration proposal

Fresh branch heads matched the audited main and development baselines before
handover integration. The standalone handover branch was two commits ahead of
`development-v2` and was fast-forwarded unchanged. Its tip joins the nine topic
branches in the table as a cleanup candidate once the final release and cleanup
are separately approved. The final candidate retains all ten topic tips. The
older local authentication workspace remains untouched. At the preparation
check, GitHub reported no open pull requests, no protection on `main`, and
no active rules returned for its head. Recheck those conditions at approval.

Keep `main` as the default stable branch and `development-v2` for maintenance.
Before deleting any candidate, recheck ancestry against both retained heads,
open PRs and branch links. Keep SHA-pinned review references and refresh any
branch-dependent installation links. Preserve history even when removing topic
pointers. For future commits, contributors can use their GitHub-provided
noreply addresses. Existing author records and visibility remain unchanged.
[Private-record proposal](INTERNAL_RECORDS_PROPOSAL.md) · [Release procedure](RELEASE_V2.0.0.md#after-separate-main-merge-approval)
