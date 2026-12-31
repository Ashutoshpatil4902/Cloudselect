# CloudSelect maintenance guide

Use Python 3.12, Git, an ordinary editor and the [installation commands](../README.md#install-and-run).
The feature freeze allows targeted defect fixes, verification improvements,
and documentation corrections, each separately reviewable.

## Architecture and routes

`app.py` starts Flask on `HOST` and `PORT` (defaults `127.0.0.1:5000`) with
debug disabled unless explicitly enabled. The guides use port 5088.
`CLOUDSELECT_SECRET_KEY` is optional. No default evaluation route requires a
Flask session or signing key.

| Route | Responsibility |
| --- | --- |
| `GET/POST /` | Display or refill requirements |
| `GET /compare` | Read the local provider catalog and sources |
| `GET /evaluation`, `GET /scenario/<key>` | List and execute preset evaluations |
| `GET/POST /results` | Validate input, evaluate, and display decision and sensitivity |
| `POST /evaluation/export` | Return canonical JSON, or 409 when a supplied displayed-decision digest is stale |
| `POST /screening/export` | Return cloudselect.screening/1 after checking the required displayed digest. Missing or stale digest returns 409. |
| Unknown route | Render the 404 template |

| Modules | Responsibility |
| --- | --- |
| `validation.py`, `workload.py`, `scoring.py` | Finite and bounded workload input, unit conventions and exact actual-total weight normalization |
| `catalog.py`, `pricing.py` | Validate snapshots and match regional SKU and billing scope |
| `costing.py`, `eligibility.py` | Decimal line items, complete totals and partial subtotals, mandatory capacity, certification and budget checks |
| `engine.py`, `mcda.py`, `rubrics.py`, `ranking.py` | Evidence-aware ratings, aggregation, rank and exact competition ties |
| `scenarios.py`, `sensitivity.py`, `cost_sensitivity.py` | Frozen presets, exact one-way intervals, candidate-set and allowance effects |
| `screening.py`, `screening_export.py`, `scripts/verify_screening.py` | Draft documentation screen and canonical recomputation from validated embedded inputs. Preserve the exact judgement JSON, catalog, pricing and software together. Restart after changes. |
| `export.py`, `export_validation.py` | Canonical v1 encoding, fingerprints, nested validation and cross-field consistency |
| `scripts/verify_evaluation.py` | Independent replay from matching local software/data or approved historical source |
| `scripts/academic_evaluation.py`, `scripts/academic_figures.py`, `scripts/latency_analysis.py` | Historical comparisons, reproducible figures and analysis of recorded local timings |

Result ranking uses accepted weights divided by their actual total. Unavailable
mandatory evidence or a missing positively weighted rating prevents confirmation.
Known mandatory failure excludes the candidate. One-way sensitivity computes
exact rank transitions as one weight changes. See the [decision model](PHASE_06_MCDA_METHOD.md)
and [sensitivity method](PHASE_07_SENSITIVITY.md).

Jinja templates extend `templates/base.html`. Main pages are `index.html`,
`compare.html`, `evaluation.html`, and `results.html`, with sensitivity and
status templates. `static/styles.css` styles tables, disclosure and layout.
`static/app.js` powers weight allocation and preset inputs. Only the optional
Google Fonts stylesheet references an external asset. Evaluation and export
do not contact providers or require a database or network service.

## Verify and maintain

1. Fetch the reviewed base, inspect changes and work on a focused branch.
2. Run `python -m pip check` and `python -m pytest -q`. Test invalid input,
   scenario D download and replay, E's unresolved evidence, and F's capacity
   failure. The [public CI workflow](https://github.com/Ashutoshpatil4902/Cloudselect/actions)
   exercises Pytest on Ubuntu with Python 3.12.
3. Keep catalog and pricing revisions reproducible. A snapshot change needs
   separate approval. Record SKU, region, dates, source links, units, scope,
   assumptions and missing values. Run the schema and pricing tests,
   compare accepted scenarios and inspect affected costs and rankings.
   Keep the historical snapshots and evidence artifacts available by Git revision.
4. Review dependency updates separately. Use an isolated environment, test both
   startup and the full suite, and rebuild the target wheelhouse and ZIP. Report
   transitive dependency differences and avoid adding services.
5. For academic evidence, use the commands in [Phase 8 evidence](PHASE_08_EVIDENCE.md)
   and the verified [Phase 9 replay](PHASE_09_VERIFICATION.md). Install
   `requirements-report.txt` only for figures. Label synthetic and local
   measurements. Preserve the committed observations and checksum baselines.

Use the [export verifier](PHASE_08_EXPORT.md#validation-and-independent-replay)
with the exact installed data and executable revision. A different or missing
revision can yield **cannot independently verify**. Restart the service after
source changes because the software fingerprint is cached. An HTTP 409 export
offers recalculation against current snapshots. If Flask cannot bind the port,
select an unused loopback port. If dependencies are missing, recreate the
virtual environment and reinstall from the matching wheelhouse.
