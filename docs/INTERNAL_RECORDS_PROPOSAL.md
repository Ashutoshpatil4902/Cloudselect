# Proposed treatment of internal development records

**Review proposal.** The current public tree retains all tracked development
records. The standalone ZIP already omits agent and CI tooling. A complete
private archive preserves Git history and development records separately.
Historical commits remain public even if a future commit removes files
from the current tree. No history rewrite is proposed.

## Exact proposed removal list

| Path | Proposed disposition after approval |
| --- | --- |
| `AGENTS.md` | Archive privately and keep the maintenance guide as the ordinary engineering entry point. |
| `.agents/skills/cloudselect-workflow/SKILL.md` | Archive privately. |
| `.claude/launch.json` | Archive privately. The documented Flask commands remain the launch procedure. |
| `docs/AI_USAGE_LOG.md` | Retain unless the university permits private retention and the team approves a public disclosure replacement. Preserve the complete original record privately. Keep all required disclosure content in the replacement before changing the current tree. |

Retain historical review documents, requirements, development and decision
records, original authorship, academic evidence and workflow CI. The README
and user guides are already focused on operating and maintaining the software.
If the AI usage log moves later, update the current links in
`CONTRIBUTORS.md`, `docs/PROJECT_STATUS.md`, and `docs/REPOSITORY_HANDOVER.md`
to a reviewed public disclosure. Audit relative links to the proposed removals,
including any AGENTS or skill links. Keep factual historical mentions. Recheck
links in the public tree and standalone archive.

## Backup and approval

Keep the development archive outside the checkout with owner-only access.
It contains a complete Git bundle and a separate tracked snapshot so records
omitted by normal ZIP export remain present. Verify the SHA-256 sidecar,
list the archive entries, run `git bundle verify`, restore a temporary
clone, and inspect its refs and snapshot files. Keep a second copy in
team-approved encrypted storage with limited access. Keep its credentials
separate. Never commit or attach the private archive to a public release or PR.
Root private-archive names are ignored as a backstop. Use storage outside the
repository for both the archive and restored copies.

Before any tracked removal, obtain approval for the verified backup, the
applicable institutional AI disclosure requirements and the exact replacement
text and paths. Publish a separately reviewable correction. Keep accurate
attribution and all required academic disclosures public and in the ZIP.
[Release gates](RELEASE_V2.0.0.md)

## Private archive verification after PR #2

The existing archive passed its SHA-256 check and `git bundle verify`. A temporary
mirror restored all refs in its manifest and passed `git fsck`. All 114 tracked
snapshot files matched the corresponding Git blobs from the reviewed
`ba3159f42b4a7c716b3c3169128ba4279fd47849` revision. The archive predates the
PR #2 merge and does not include subsequent documentation. Its location and
contents remain private. Independent copy retention was not verified. All
tracked records remain in place pending the approvals above.
