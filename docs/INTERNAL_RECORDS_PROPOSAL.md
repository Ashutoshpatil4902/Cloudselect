# Private development records

The approved cleanup removes optional agent configuration and the detailed AI
usage log from the current source tree. The development, review, and decision
records and academic evidence remain available. Historical commits retain the
files as originally recorded. The [maintenance guide](MAINTENANCE_GUIDE.md)
covers the standard Flask workflow.

| Former tracked path | Retention and use |
| --- | --- |
| `AGENTS.md` | Preserved in the private development archive. |
| `.agents/skills/cloudselect-workflow/SKILL.md` | Preserved in the private development archive. |
| `.claude/launch.json` | Preserved in the private development archive. The documented Flask commands remain the launch procedure. |
| `docs/AI_USAGE_LOG.md` | The complete log is preserved privately for preparing the university’s separate AI Usage Declaration Form. The [public contributor record](../CONTRIBUTORS.md#ai-assistance-and-academic-disclosure) acknowledges AI assistance. |

The repository owner’s approval and acceptance of the separate declaration under
the university’s requirements were confirmed for this cleanup. The declaration
itself remains part of the [academic submission checklist](NEXT_TASK.md).
This update is published to `development-v2` for independent review before
integration into `main`.

## Backup verification

The updated archive is retained outside the repository with owner-only access.
It contains 114 tracked files, including all four removed files, and separate
bundles of the current and original pre-rewrite Git histories. The SHA-256
checksum was verified. Both bundles were verified, restored, and checked with
`git fsck`. All snapshot files matched the corresponding tracked content.
The archive is kept separate from the public source ZIP.

[Release checklist](RELEASE_V2.0.0.md)
