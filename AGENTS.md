# CloudSelect development instructions

## Project and architecture

CloudSelect is an academic decision support system for comparing cloud alternatives against a defined workload. The Flask entry point is `app.py`, the decision components are in `dss/`, the catalog is in `data/`, and Jinja templates and browser assets are in `templates/` and `static/`. Keep the model independently testable and keep HTTP, input validation, catalog loading, eligibility, costing, scoring, ranking, and presentation responsibilities explicit.

Read [project status](docs/PROJECT_STATUS.md), [requirements](docs/REQUIREMENTS.md), and [the next task](docs/NEXT_TASK.md) before changing the project. Use the [CloudSelect workflow skill](.agents/skills/cloudselect-workflow/SKILL.md) for phase work and handoffs.

## Academic DSS standards

- Compare AWS, Azure, and Google Cloud on a common workload and comparable units. Apply mandatory eligibility rules before recommending an alternative.
- Explain inputs, cost assumptions, criteria definitions, weight normalization, score contributions, exclusion reasons, ties, and sensitivity. Preserve the inputs and evidence needed to reproduce results.
- Cite primary provider or academic sources where possible. Record source URLs, dates, service and region scope, units, and assumptions. Distinguish observed facts, estimates, illustrative fixtures, and unknowns. Never fabricate data, citations, pricing, specifications, or test results.
- Use free local development resources. Keep infrastructure cost at zero. Do not provision paid cloud resources or run Terraform deployment. Optional Terraform output is configuration generation only and needs separate scope approval.

## Python, Flask, and testing

- Follow existing Python naming, formatting, and Flask routing patterns. Keep route handlers thin, reuse existing modules where appropriate, and prefer clear functions and explicit data boundaries over unnecessary abstractions.
- Treat browser and catalog inputs as untrusted. Keep decision logic on the server and preserve explainable validation errors. Keep secrets and sensitive workload details out of Git and logs.
- Use an isolated virtual environment and the repository requirements. Run the full suite with `python -m pytest` before handoff. Add targeted tests for approved behavior changes and regressions, especially numeric boundaries, eligibility, rank ordering, sensitivity, and HTTP behavior. Report actual command, environment, outcomes, and verification limits.

## Git and handoff

- Inspect the working tree, branch, remote heads, and divergence before work. Preserve all team commits and uncommitted changes. Isolate work when necessary.
- Work on `development-v2` or an approved topic branch. Never force-push or modify `main` directly. Get human approval before major scope changes, publishing local work, or merging into `main`.
- Treat the GitHub repository docs at a named branch and commit as the durable handoff between Codex and the ChatGPT GEUE Decision Support System project. A recommendation in a chat or in `NEXT_TASK.md` does not itself approve implementation.
- Explain significant technical decisions in [the decision log](docs/DESIGN_DECISIONS.md) with **what was decided**, **why it matters**, and **why this approach was selected**. Record trade-offs and approval status.
- Before handoff, update status, development log, test results, and AI usage as applicable. Report files, commit, evidence, remaining work, and the approval needed.
