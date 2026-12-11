# CloudSelect project status

| Item | Status |
| --- | --- |
| Repository | [Ashutoshpatil4902/Cloudselect](https://github.com/Ashutoshpatil4902/Cloudselect) |
| Approved Phase 1 baseline | [`5aa74509c4a465067482fe4c769349b557f1a714`](https://github.com/Ashutoshpatil4902/Cloudselect/commit/5aa74509c4a465067482fe4c769349b557f1a714) |
| Phase 1 | Approved. Flask started successfully and all 19 upstream tests passed. |
| Phase 1.5 | Documentation and agent workflow prepared on the local `development-v2` branch. Publication awaits human approval. |
| Phase 2 | Proposed baseline hardening. Implementation awaits human approval. |
| Infrastructure | Local development only. No cloud resources provisioned. |

The approved baseline is a Flask/Jinja prototype with an independent Python decision engine and three illustrative VM alternatives. It already supports weighted scoring, budget and certification gates, preset scenarios, and explanations. The audit identified non-finite numeric inputs, workload notes in an edit URL, and an illustrative catalog without workload-based pricing. The earlier authentication patch is separate from this branch.

## Codex and ChatGPT handoff

Once the branch is published, use the GitHub branch and commit SHA to open the same revision in Codex and the ChatGPT GEUE Decision Support System project. Review [requirements](REQUIREMENTS.md), [design decisions](DESIGN_DECISIONS.md), [test results](TEST_RESULTS.md), and [the proposed next task](NEXT_TASK.md). Use [the development log](DEVELOPMENT_LOG.md) and [AI usage log](AI_USAGE_LOG.md) to trace how the revision was prepared. Repository documents are the shared record. Chats and private Pages can supply context for authorized readers.
