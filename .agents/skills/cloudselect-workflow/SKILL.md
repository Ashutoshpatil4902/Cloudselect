---
name: cloudselect-workflow
description: Carry out an approved CloudSelect development phase or prepare a GitHub handoff for Codex and the ChatGPT GEUE Decision Support System project. Use for CloudSelect planning, implementation, verification, and review within approved scope.
---

# CloudSelect workflow

1. Read the root [AGENTS.md](../../../AGENTS.md) for project instructions.
2. Read [project status](../../../docs/PROJECT_STATUS.md) and [requirements](../../../docs/REQUIREMENTS.md). Keep approved requirements distinct from proposed enhancements.
3. Inspect the working tree, local branch, HEAD, available remote branches, and divergence from the recorded baseline. Preserve existing work. Record any stale or unavailable remote information.
4. Read [the next task](../../../docs/NEXT_TASK.md) and confirm human approval against the current conversation or repository record. If approval is absent, limit work to authorized planning or review.
5. Establish acceptance criteria, the files in scope, and how to verify the result.
6. Implement only the approved task. Keep cloud cost at zero and deployment outside the workflow.
7. Run the relevant tests and the complete suite at handoff. Record commands, environment, counts, and unavailable checks.
8. Review the diff against the approved scope and baseline. Check for regressions, unrelated changes, secrets, and unsupported evidence claims.
9. Update the relevant status, requirements, development log, design decisions, test results, and next-task docs. Explain significant decisions with what, why, and why this approach.
10. Record the AI contribution, human authorization or review status, and verification in [AI usage](../../../docs/AI_USAGE_LOG.md).
11. Prepare a focused commit with a meaningful message. Keep publication and merge subject to explicit approval.
12. Report branch and commit, changes, tests, assumptions, and the proposed next task. Stop for review at the phase boundary.

For handoffs, give the receiving ChatGPT project the GitHub repository, published branch and immutable commit SHA, plus links to the status, requirements, decisions, test results, and next task. Until the branch is published, describe the commit as local. Capture decisions returned from ChatGPT in the repository only after a human approves the relevant scope.
