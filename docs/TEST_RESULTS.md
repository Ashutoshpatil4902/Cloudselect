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
