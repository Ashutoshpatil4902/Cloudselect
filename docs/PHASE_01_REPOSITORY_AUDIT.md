# CloudSelect V2.0 Phase 1 Repository Audit

CloudSelect starts successfully and all 19 upstream tests pass. It is a working decision-support prototype. Its recommendation depends on three illustrative catalog rows and fixed ratings. V2 should first validate inputs and establish an evidence-backed cost and eligibility model.

## Audited baseline

Upstream branch `main`, commit [`5aa74509c4a465067482fe4c769349b557f1a714`](https://github.com/Ashutoshpatil4902/Cloudselect/commit/5aa74509c4a465067482fe4c769349b557f1a714), November 27, 2026. The commit merges PR #1, “Redesign UI and fix validation, tests, and config.” All 23 tracked files were reviewed and still matched the commit after testing. The earlier local authentication patch was outside the baseline. [Repository snapshot](https://github.com/Ashutoshpatil4902/Cloudselect/tree/5aa74509c4a465067482fe4c769349b557f1a714)

## Repository structure and architecture

- `app.py` handles Flask routing, GET and POST inputs, Jinja rendering, validation responses, and the 404 page.

- `dss/` contains the data loader, input parsing and decision engine, hard eligibility rules, weighted scoring, ranking, presets, and sensitivity analysis. `__init__.py` exports the decision entry point.

- `data/cloud_alternatives.csv` contains illustrative AWS EC2 t3.medium, Azure B2s, and Google Cloud e2-medium rows with region, monthly cost, ratings, controls, and evidence notes.

- `templates/` contains the shared shell, requirements, comparison, scenario, results, and 404 pages. `static/app.js` powers presets and the weight allocator. `static/styles.css` provides responsive layouts, theme styles, keyboard focus, and reduced-motion behavior.

- `tests/test_app.py` and `tests/test_scoring.py` cover routes and the engine. `README.md`, `requirements.txt`, `.claude/launch.json`, and `.gitignore` cover setup, dependencies, local launch, and ignored files.

The app is server-rendered, stateless, and anonymous. The browser submits requirements to Flask, the engine evaluates CSV rows, and Jinja renders the rankings and evidence. There is no account database, provider API integration, or saved evaluation history. [Routes](https://github.com/Ashutoshpatil4902/Cloudselect/blob/5aa74509c4a465067482fe4c769349b557f1a714/app.py) · [Results UI](https://github.com/Ashutoshpatil4902/Cloudselect/blob/5aa74509c4a465067482fe4c769349b557f1a714/templates/results.html)

## Verification

- Fresh Python 3.9.6 environment with repository dependencies installed. `pip check` passed.

- Complete upstream suite completed with **19 passed in 0.49 seconds**.

- Flask started on `127.0.0.1:5077` with debug disabled. The main pages, three preset results, JS, CSS, and a valid evaluation POST returned HTTP 200. An unknown URL returned 404. The server was stopped after verification.

- JavaScript syntax check passed. Browser interaction, responsive rendering, and accessibility were reviewed in source only.

## Decision model

The form accepts free-text workload notes, an optional USD monthly budget, one optional certification, and five percentage weights. The default mix is 30% cost, 25% security, 20% scalability, 15% performance, and 10% ease of management. Workload text is displayed for context and does not size or price the deployment. [Input processing](https://github.com/Ashutoshpatil4902/Cloudselect/blob/5aa74509c4a465067482fe4c769349b557f1a714/dss/engine.py)

Eligibility compares the fixed CSV monthly estimate against the cap and checks the requested certification label against the row. Equality passes the budget gate. The bundled values are illustrative, and a label match cannot establish workload compliance. [Dataset](https://github.com/Ashutoshpatil4902/Cloudselect/blob/5aa74509c4a465067482fe4c769349b557f1a714/data/cloud_alternatives.csv) · [Eligibility](https://github.com/Ashutoshpatil4902/Cloudselect/blob/5aa74509c4a465067482fe4c769349b557f1a714/dss/eligibility.py)

The score is the sum of each percentage weight divided by 100 and multiplied by its corresponding 1–5 rating. Eligible rows are sorted by descending score rounded to four decimals and then alphabetically. Ineligible rows show their exclusion reasons. Equal rating increments and compensation between criteria are model assumptions. The three rows have identical performance scores. [Scoring](https://github.com/Ashutoshpatil4902/Cloudselect/blob/5aa74509c4a465067482fe4c769349b557f1a714/dss/scoring.py) · [Ranking](https://github.com/Ashutoshpatil4902/Cloudselect/blob/5aa74509c4a465067482fe4c769349b557f1a714/dss/ranking.py)

The sensitivity sweep tests cost weights of 20%, 30%, 40%, and 50%, rescaling the other weights proportionally. If the base cost weight is 100%, the remaining share is split equally across the other criteria. The sweep holds prices, ratings, and eligibility fixed. [Sensitivity](https://github.com/Ashutoshpatil4902/Cloudselect/blob/5aa74509c4a465067482fe4c769349b557f1a714/dss/scenarios.py#L62-L94)

| Scenario | Base result | Sensitivity |
| --- | --- | --- |
| Default | AWS 4.35, GCP 4.30, Azure 3.95 | GCP leads at 40% and 50% |
| A · Cost | GCP 4.45, AWS 4.20. Azure is over budget. | AWS leads at 20% |
| B · Security | AWS 4.40, Azure 4.25. The GCP sample row lacks PCI DSS. | AWS leads at all tested points |
| C · Growth | AWS 4.40, GCP 4.10, Azure 4.05 | GCP leads at 40% and 50% |

## Prioritized findings

1. **P0 · Input correctness.** Non-finite budgets and NaN weights returned HTTP 200 in local checks. NaN bypassed the budget comparison and produced a NaN score when used as a weight. An unknown certification produced a valid-looking all-excluded result. The browser and server also use different weight tolerance and input-handling rules. Validate finite values, ranges, and allowed certification options consistently on both sides of the form. Add boundary and regression tests.

2. **P0 · Evidence.** The CSV lacks traceable dated quotes, itemized costs, scoped controls, and repeatable rating rubrics. A price change can leave its cost rating stale. Version catalog inputs and derive cost suitability from the same estimate used for eligibility.

3. **P1 · Workload and total cost.** Add structured capacity, region, availability, and usage inputs, plus explicit cost components and missing-data behavior.

4. **P1 · Privacy and deployment.** The edit link copies workload notes into a URL, where history and logs can retain them. Keep free text out of URLs. Direct startup enables debug by default, and Flask falls back to a known development secret. The baseline uses no authenticated session, so the fallback matters primarily if session-backed functionality is added. Use safe defaults for debug and secret configuration. Decide who may access saved workloads before adding persistence.

5. **P1 · Ranking confidence.** The sweep shows winners only. Ranking uses scores rounded to four decimals and alphabetical ordering for ties, while two-decimal display can make different scores look identical. Report close scores and ties. The default lead is 0.05 points and reverses during the sweep. Expand sensitivity to prices, eligibility thresholds, rating uncertainty, and more than one preference.

6. **P2 · Architecture and quality.** Raw dictionaries cross model boundaries, the CSV loader lacks strict schema and unique-ID validation, and a normal results request runs the decision engine and rereads the catalog six times. Some templates assume three providers. There is no CI configuration or dedicated sensitivity, catalog-schema, browser, or accessibility coverage. Validate the catalog schema and IDs, reuse one catalog snapshot per evaluation, type the model boundaries, and remove three-provider assumptions from templates. Add CI, model boundary tests, and browser coverage.

7. **P2 · Reproducibility.** The baseline has no saved comparisons or export that records the model version and dataset revision. Export inputs, dataset revision, model version, and results. Scope saved comparisons, collaboration, and authentication around approved product needs.

## Development phases and approval

1. **Phase 2 · Baseline hardening.** Fix validation, privacy, and config issues. Add CI and regression cases on a separate branch.

2. **Phase 3 · Workload and evidence.** Introduce structured workload inputs, verified catalog records, and itemized costs for compute, storage, egress, and other relevant components. Use documented units and assumptions, dated public documentation, and documented quotes. Keep illustrative rows as fixtures.

3. **Phase 4 · Decision quality.** Validate rating rubrics, explain margins and ties, expand sensitivity, and record evaluation provenance.

4. **Phase 5 · Workflow and release.** Add exports and approved access or persistence features. Verify privacy, deployment, accessibility, and browser behavior.

**Phase 1 complete. Implementation is paused pending approval.** Upstream main and the audited source are unchanged. No cloud resources were purchased or provisioned.
