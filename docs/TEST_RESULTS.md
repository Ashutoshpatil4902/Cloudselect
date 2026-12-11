# Test results

| Scope | Command or check | Observed result |
| --- | --- | --- |
| Phase 1 baseline | `python -m pytest -q -p no:cacheprovider` in a fresh Python 3.9.6 environment | 19 passed in 0.49 seconds. |
| Phase 1 dependencies | `python -m pip check` | No broken requirements. |
| Phase 1 startup and HTTP | `FLASK_DEBUG=0 PORT=5077 python app.py` and loopback requests | App started. Main pages, preset results, assets, and valid result POST returned 200. Unknown path returned 404. |
| Phase 1 JavaScript | `node --check static/app.js` | Passed syntax validation. |
| Phase 1.5 regression | `python -m pytest -q -p no:cacheprovider` in the audit Python 3.9.6 environment | 19 passed in 0.26 seconds on the isolated `development-v2` checkout. |
| Phase 1.5 source scope | Baseline-to-staged diff inspection | Only Markdown workflow and documentation files in scope. |

The Phase 1 baseline is `5aa74509c4a465067482fe4c769349b557f1a714`. The live startup and HTTP results are from Phase 1. Browser interaction, accessibility, cloud deployment, and GitHub Actions were outside Phase 1.5 runtime verification. [Full baseline findings](PHASE_01_REPOSITORY_AUDIT.md)

## Phase 2 verification

Base commit `630fd4a6796e5a10fdf2e9508bc45d429a7cc509` on `development-v2`.

| Check | Observed result |
| --- | --- |
| `python -m pytest -q -p no:cacheprovider` | Python 3.9.6: **60 passed in 0.31 seconds**. Python 3.12: **60 passed in 0.18 seconds**. |
| Live HTTP | Flask bound to `127.0.0.1:5082` with debug off and no signing key configured. Main pages, preset results, assets, and valid result/edit POSTs returned 200. Malformed evaluations returned 400 and a missing route returned 404. The server was stopped after testing. |
| Client logic | `node --check static/app.js` passed. A jsdom smoke test of the served form checked weight boundaries, budget validity, and preset controls. A headless Chrome launch aborted in the local sandbox, so visual and full browser verification remain open. |
| Decision regressions | Presets A, B, and C retained their winning alternatives, scores, and four-point sensitivity winners. The catalog, eligibility module, and ranking module matched the base commit. |
| CI workflow | `actionlint` v1.7.12 passed. The repository is public. The Actions policy endpoint returned 403 and the workflow has no hosted run because this branch is local. |
