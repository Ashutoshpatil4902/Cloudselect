# CloudSelect repository handover

Audit baseline `5158cb6d925c17e822e00414b9bc0732b971510c` on
`development-v2`. GitHub reported a public repository with `main` as its default
branch, an empty description, and no configured topics, tags or published releases.

## Historical branch audit before PR #2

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

[Contributors](../CONTRIBUTORS.md) · [AI assistance and academic disclosure](../CONTRIBUTORS.md#ai-assistance-and-academic-disclosure) · [Release checklist](RELEASE_V2.0.0.md) · [Standalone installation](STANDALONE_INSTALLATION.md)

## Historical preparation for PR #2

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
[Private development records](INTERNAL_RECORDS_PROPOSAL.md) · [Release procedure](RELEASE_V2.0.0.md#post-merge-documentation-and-branch-synchronization)

## Post-merge branch audit

GitHub reported 12 remote branches with `main` as the default. The repository
owner merged [PR #2](https://github.com/Ashutoshpatil4902/Cloudselect/pull/2) at [`8c85e95bb08994cb5af1b0a713b187c022b46660`](https://github.com/Ashutoshpatil4902/Cloudselect/commit/5c6eb7aeb268df83ce2a1c053bc75c2a5707e59e).
The [reviewed development head](https://github.com/Ashutoshpatil4902/Cloudselect/commit/3e2be1baa46208189ce3fb35dd68a386511eec79)
is the second parent of the merge and the two trees are identical. Before the
documentation follow-up was prepared, each candidate below had zero unique
commits relative to either retained branch. GitHub reported no open pull
requests across the repository. The tip links pin the exact audited revisions.

| Cleanup candidate | Audited tip | Unique vs. main | Unique vs. development-v2 |
| --- | --- | ---: | ---: |
| `docs/standalone-handover` | [`bfcef61`](https://github.com/Ashutoshpatil4902/Cloudselect/commit/d49a157c60ad12ae0154a49a28089e72904cadc0) | 0 | 0 |
| `improve-ui-and-fixes` | [`c405c8c`](https://github.com/Ashutoshpatil4902/Cloudselect/commit/c405c8cf3ff90071de268bb86c20a849e6ac075c) | 0 | 0 |
| `phase-2/baseline-hardening` | [`09c3efc`](https://github.com/Ashutoshpatil4902/Cloudselect/commit/74f474ae9949318bc3d9d5983cededb883f9b082) | 0 | 0 |
| `phase-3/structured-workload` | [`d11e35d`](https://github.com/Ashutoshpatil4902/Cloudselect/commit/dc8728992b45a0c86f23bc7bc5187b028eebffe5) | 0 | 0 |
| `phase-4/evidence-backed-catalog` | [`8cfd8b3`](https://github.com/Ashutoshpatil4902/Cloudselect/commit/6966e9acc5e03ac32f601ae051c30da2fdf3c3b1) | 0 | 0 |
| `phase-5/dynamic-cost-estimation` | [`dff328f`](https://github.com/Ashutoshpatil4902/Cloudselect/commit/b40104c64cad6e539cd3c59866fd05cb291e8357) | 0 | 0 |
| `phase-6/evidence-aware-mcda` | [`a72a20a`](https://github.com/Ashutoshpatil4902/Cloudselect/commit/c0aa51cbec49779337c3d8849c0e459bf29d62ac) | 0 | 0 |
| `phase-7/sensitivity-explanations` | [`62a33d5`](https://github.com/Ashutoshpatil4902/Cloudselect/commit/10122289307232678b8bdd88dd77f2cad806bbdd) | 0 | 0 |
| `phase-8/reproducibility-evidence` | [`7e3fe74`](https://github.com/Ashutoshpatil4902/Cloudselect/commit/615841e320b68bd17fed083ac34600e3e10b9075) | 0 | 0 |
| `phase-9/final-verification` | [`756a0f9`](https://github.com/Ashutoshpatil4902/Cloudselect/commit/d5f7110c70a3e1e5247a15600016c38eb93ebef7) | 0 | 0 |

The documentation review reuses `docs/standalone-handover` to keep the branch
count at 12. Its new documentation commit needs approved integration before
the branch can be a cleanup candidate again. The other nine tips are already
reachable from both retained branches. Historical CI references now use
specific workflow run IDs. Before deletion, refresh all refs, recheck both
retained branches, open PRs and public links, and obtain owner approval. The
approved target state would retain only `main` and `development-v2`.
