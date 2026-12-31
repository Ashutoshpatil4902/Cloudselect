# Test results

## Screening review candidate

The reviewed baseline passed 285 tests on Python 3.12.16. Python 3.9.6 failed during import on runtime union annotation evaluation. Postponed annotations restore compatibility. Local Python 3.9.6 and 3.12.16 each passed 304 tests (285 existing plus 19 new) and pip check. Prefer 3.12. The [added suite](../tests/test_screening_validation.py) covers missing capacity, integer rounding, both outputs, stale downloads, altered records, ties and scenario scores.

All eight accepted evaluations replayed from Git. All 18 original artifact hashes matched the accepted manifest. Default and A–F generated 14 matching downloads and command-line replays. The in-app browser displayed the default and D–F, provider and preset pages. The default screening download replayed. No cross-browser, accessibility, provider measurement or user-effectiveness certification follows from these checks. See [sensitivity results](SCREENING_METHOD.md).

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

### Pre-publication recheck

- Complete suite: 60 passed on Python 3.9.6 (0.30 seconds) and 3.12 (0.18 seconds).
- Focused Phase 2 suite: all 41 cases passed on Python 3.9.6 (0.24 seconds).
- Archived-base comparison: the complete default and A/B/C decision and sensitivity outputs matched. Partial submissions keep the same base decision and now resolve omitted weights consistently in the sweep.
- Flask HTTP smoke, jsdom checks, JavaScript syntax, workflow lint, diff whitespace, and a credential-pattern scan passed. Synthetic workload notes remained out of generated edit URLs.
- Full browser verification remains open after the earlier headless Chrome launch failure. Repository Actions policy access previously returned 403. Hosted execution was unavailable before publication.

## Phase 2 integration verification

| Check | Observed result |
| --- | --- |
| Reviewed hosted CI | GitHub reported success for the `pytest` job at `09c3efc5f2bc9f733cc473304bc181beaee7e3c9`. [Hosted run](https://github.com/Ashutoshpatil4902/Cloudselect/actions/runs/48841058686) |
| Full suite after fast-forward | `python -m pytest -q -p no:cacheprovider` returned 60 passed on Python 3.9.6 (0.31 seconds) and 60 passed on Python 3.12.16 (0.17 seconds). |
| Verification limits | The independent review kept full browser verification open and recommended reviewing CI coverage for future branch patterns. |

See the [independent review](PHASE_02_REVIEW.md) for all acceptance findings.

## Phase 3 verification

| Check | Observed result |
| --- | --- |
| Complete suite | `python -m pytest -q -p no:cacheprovider` passed all **113 tests** on Python 3.9.6 (0.33 seconds) and Python 3.12.16 (0.21 seconds). |
| Archived Phase 2 comparison | Default and A/B/C ranks, scores, exclusions, score contributions, and sensitivity outcomes all matched at the verified base. Catalog and MCDA scoring source were unchanged. |
| Local HTTP | Flask on `127.0.0.1:5083` returned 200 for nine page and asset GETs, 404 for an unknown route, and 400 for four malformed submissions. A valid structured submission and edit POST round trip passed. Generated URLs excluded the synthetic notes. |
| Browser | The ChatGPT in-app browser blocked zero vCPU, restored the cost-sensitive preset, and rendered a custom submission with zero outbound traffic and GiB storage as a provisional result. The browser tab closed before the edit step. Editing was verified over live HTTP and with automated regression tests. Cross-browser and full visual reviews remain open. |
| CI workflow | The public-only Phase 3 trigger passed `actionlint` v1.7.12. JavaScript syntax and Git diff whitespace checks passed. Hosted status is tied to the published SHA. |

## Phase 3 integration verification

| Check | Observed result |
| --- | --- |
| Reviewed hosted CI | GitHub reported success for the `pytest` job at `d11e35dc7eea9f052b0ae74b5c638435d107614d`. [Hosted run](https://github.com/Ashutoshpatil4902/Cloudselect/actions/runs/48858215909) |
| Full suite after fast-forward | `python -m pytest -q -p no:cacheprovider` returned 113 passed on Python 3.9.6 (0.38 seconds) and 113 passed on Python 3.12.16 (0.24 seconds). |
| Verification limits | The independent review kept full browser and visual verification open. The integration did not change application or test code relative to the reviewed SHA. |

[Independent findings](PHASE_03_REVIEW.md)

## Phase 4 verification

| Check | Observed result |
| --- | --- |
| Complete suite | `python -m pytest -q -p no:cacheprovider` passed **144 tests** on Python 3.9.6 (0.43 seconds) and 3.12.16 (0.28 seconds). |
| Catalog and decisions | Tests cover schema versions, duplicate IDs and JSON keys, provenance, provider URL boundaries, units, non-finite quantities, conversion, unknown capacity, separate budget and certification outcomes, and fixture compatibility. The fixture CSV and MCDA formula were unchanged. |
| Local HTTP | Flask on `127.0.0.1:5084` returned 200 for nine page and asset GETs, 404 for an unknown route, and 400 for a malformed POST. The smoke check verified source links and Azure rates, provisional results for unknown gates, and exclusion at three required vCPU. |
| Browser | The in-app browser rendered all three provider evidence panels, their sources, the Azure rates, and the unavailable monthly and certification labels. Navigation to the evaluation form timed out and the tab closed. The results flow passed over live HTTP and in automated tests. Full visual and cross-browser checks remain open. |
| CI workflow | The public-only Phase 4 trigger passed `actionlint`. JavaScript syntax and Git diff whitespace checks passed. Hosted status is tied to the published SHA. |

## Phase 4 integration verification

| Check | Observed result |
| --- | --- |
| Reviewed hosted CI | GitHub reported success for the `pytest` job at `8cfd8b329d4a330cd0f1f755d4e5bcbd08ce0608`. [Hosted run](https://github.com/Ashutoshpatil4902/Cloudselect/actions/runs/48864450492) |
| Full suite after fast-forward | `python -m pytest -q -p no:cacheprovider` returned 144 passed on Python 3.9.6 (0.48 seconds) and 144 passed on Python 3.12.16 (0.30 seconds). |
| Scope and limits | The integration follow-up changes documentation only. Full browser and visual verification remain open. Google Cloud primary source access and the Azure rate reproduction were incomplete during independent review. |

[Independent findings](PHASE_04_REVIEW.md)

## Phase 5 verification

| Check | Observed result |
| --- | --- |
| Complete suites | `python -m pytest -q -p no:cacheprovider` passed **175 tests** on Python 3.9.6 (0.51 seconds) and 3.12.16 (0.34 seconds). |
| Price and budget regressions | Tests cover matching, invalid rates, GB/GiB conversion, disk retention and tiers, runtime, zero traffic, allowances, missing rates, lower-bound failure, complete-cost equality, certification independence, and Flask display. The original catalogs and MCDA score and ranking source matched the base. |
| Local HTTP | Flask at `127.0.0.1:5085` returned 200 for nine page and asset GETs, 404 for an unknown route, and 400 for a malformed POST. The check verified complete and partial amounts, over-budget outcomes, changed runtime and traffic, and the edit POST. |
| Browser | The ChatGPT in-app browser displayed partial and complete amounts; expanding the Google Cloud result showed its compute, boot and egress line items with sources. Edit requirements restored the structured form. Full visual and cross-browser verification remain open. |
| CI workflow | Public-only Phase 5 trigger passed `actionlint`. JavaScript syntax and Git diff whitespace checks passed. Hosted status is tied to the published SHA. |

## Phase 5 integration verification

| Check | Observed result |
| --- | --- |
| Reviewed hosted CI | GitHub reported success for the `pytest` job at `dff328f3abbddcebd5d0e6e106cdecd42d814077`. [Hosted run](https://github.com/Ashutoshpatil4902/Cloudselect/actions/runs/48873142129) |
| Full suite after fast-forward | `python -m pytest -q -p no:cacheprovider` returned 175 passed on Python 3.9.6 (0.56 seconds) and 175 passed on Python 3.12.16 (0.35 seconds). |
| Scope and limits | The integration follow-up changes documentation only. The independent manual arithmetic review agreed with the recorded amounts, but it did not reproduce provider rates from external sources. Full visual and cross-browser verification remains open. |

[Independent findings](PHASE_05_REVIEW.md)

## Phase 6 verification

| Check | Local result |
| --- | --- |
| Full `python -m pytest -q` suite | 196 passed on Python 3.9.6 and 196 passed on Python 3.12.16. |
| Regression coverage | Original illustrative presets and sweeps, exact norm boundaries and sum, close scores, ties, display reconciliation, capacity and cost comparability, provenance, conflicts, missing evidence, mixed and excluded outcomes, updated regional gp3 arithmetic, and Flask reports. Synthetic fixtures verify the confirmed and tie branches. |
| Phase 5 comparison | Reran the accepted commit from an archive. The default and scenario A outcomes agree. The new AWS disk rate changes scenarios B and C to all excluded. The higher-cap example now shows unranked candidates because its evidence is incomplete. |
| Local HTTP | Flask on `127.0.0.1:5086` returned 200 for nine pages and assets, 400 for malformed weight submission and 404 for an unknown route. Confirmed excluded and provisional responses, budget amounts, certification unknown, edit POST round trip and absence of synthetic notes from generated links and actions. |
| DOM and accessibility | Parsed the live response with jsdom and checked document language, headings, list and unranked labels, table header scopes, disclosure elements and sensitivity outcomes. The in-app browser session expired and the local Chrome headless process exited with status 134. Visual layout, keyboard focus, assistive-technology behavior and cross-browser checks remain unverified. |
| CI configuration | Existing standard public-only GitHub Actions workflow covers `phase-6/**`. Workflow lint, JavaScript syntax and Git diff whitespace checks passed. The [reviewed hosted run](https://github.com/Ashutoshpatil4902/Cloudselect/actions/runs/48885482288) records hosted execution for the published revision. |

## Phase 6 integration verification

| Check | Observed result |
| --- | --- |
| Reviewed hosted CI | GitHub reported success at `a72a20a13f46812509337f669705ba27d9b475a1`. [Reviewed run](https://github.com/Ashutoshpatil4902/Cloudselect/actions/runs/48885482288) |
| Full suite after fast-forward | `python -m pytest -q -p no:cacheprovider` passed **196 tests** on Python 3.9.6 (0.80 seconds) and **196 tests** on Python 3.12.16 (0.57 seconds). |
| Scope and limits | The integration follow-up changes documentation only. External rate reproduction by the independent reviewer and full browser, visual, keyboard and assistive-technology verification remain open. |
| Integrated hosted CI | The [development-v2 workflow history](https://github.com/Ashutoshpatil4902/Cloudselect/actions?query=branch%3Adevelopment-v2) records the integrated run. Match the run's head SHA to the published revision. |

[Independent findings](PHASE_06_REVIEW.md)

## Phase 7 verification

| Check | Observed result |
| --- | --- |
| Complete suites | `python -m pytest -q -p no:cacheprovider` passed **213 tests** on Python 3.9.6 (0.96 seconds) and **213 tests** on Python 3.12.16 (0.57 seconds). |
| Phase 1–6 regressions | Historical tests passed. Compared the default budget and A/B/C against an archive of accepted `0add559`. Outcomes, exact normalized weights, prices or partial subtotals, eligibility reasons, ratings, scores and ranks matched. |
| New coverage | Five dimensions, exact redistribution and zero remainder, interior ties and open/closed intervals, stable and changing lower ranks, positive-weight evidence activation, displayed near-ties, candidate-set comparisons, allowance-driven budget and recommendation changes, distinct workloads, and Flask explanations. |
| Local HTTP and semantic DOM | Flask at `127.0.0.1:5087` returned 200 for twelve page or asset GETs, 400 for invalid weights and 404 for an unknown route. Checked edit POST round trip, notes omitted from URLs, headings, table captions and scoped headers, the five disclosures, provisional PCI DSS and all-excluded states, and the allowance amounts. |
| Browser and accessibility | In-app browser exposed the scenario, evidence and stability tables in its accessibility tree. Enter opened the security disclosure, Space opened the egress allowance disclosure, and Enter on Edit requirements restored the scenario including 160 hours. Local headless Chrome launch returned code 134. Full visual, cross-browser, continuous keyboard focus-order, and actual screen-reader testing remain open. |
| CI workflow | Public-only `phase-7/**` trigger, workflow lint, JavaScript syntax check and Git diff whitespace check passed. The [reviewed hosted run](https://github.com/Ashutoshpatil4902/Cloudselect/actions/runs/48888340169) records hosted execution for the published revision. |

## Phase 7 integration verification

| Check | Observed result |
| --- | --- |
| Reviewed hosted CI | GitHub reported success at `62a33d5545825fd1b36f4459f5d8cc5da0906702`. [Reviewed run](https://github.com/Ashutoshpatil4902/Cloudselect/actions/runs/48888340169) |
| Full suite after fast-forward | `python -m pytest -q -p no:cacheprovider` passed **213 tests** on Python 3.9.6 (0.78 seconds) and **213 tests** on Python 3.12.16 (0.48 seconds). |
| Scope and limits | The integration follow-up changes documentation only. Independent external reproduction and full visual, cross-browser, continuous keyboard focus-order, and actual screen-reader verification remain open. |
| Integrated hosted CI | Match the run's head SHA to the published revision. [Development workflow history](https://github.com/Ashutoshpatil4902/Cloudselect/actions?query=branch%3Adevelopment-v2) |

[Independent findings](PHASE_07_REVIEW.md)

## Phase 8 verification

| Check | Observed result |
| --- | --- |
| Complete suites | `python -m pytest -q -p no:cacheprovider` passed **221 tests** on Python 3.9.6 and **221 tests** on Python 3.12.16. |
| Export | Tests cover deterministic bytes, order, exact values, ties and interval closure, unresolved cost, conflicting criterion evidence, attachment headers, version validation, generic errors and removal of notes and derived identifiers. |
| Academic reproduction | Archived both accepted implementations and compared all their scenarios with the new implementation. The generator regenerated canonical records, CSVs and three SVGs byte-for-byte twice with the same renderer. The local timing dataset is a measured artifact and is excluded from deterministic regeneration. |
| Local HTTP and semantic DOM | Flask on `127.0.0.1:5088` served home, evaluation, comparison, A–F results and the stylesheet. The export returned a JSON attachment by POST, 400 for malformed private input without reflecting it, and 405 for GET. Checked navigation targets, viewport metadata, form labels, captioned stability tables, scoped headers and native disclosure markup. |
| Browser and accessibility | The in-app browser connection failed and local headless Chrome exited with code 134. Rendered desktop/mobile layout, long-result overflow, live navigation and download behavior, keyboard focus order and visibility, disclosure activation, and screen-reader reading order remain unverified in Phase 8. HTTP and semantic DOM checks are recorded independently. |
| Local pilot | Three 30-second windows produced 4,500 successful localhost exports with zero recorded errors. The evidence package documents units, schedule lag, raw samples and limitations. [Local observations](PHASE_08_EVIDENCE.md#zero-cost-local-latency-pilot) |
| Hosted CI configuration | Existing standard public runners cover `phase-8/**`. Workflow lint and diff whitespace checks passed. Match the hosted run to the published SHA. [Reviewed hosted run](https://github.com/Ashutoshpatil4902/Cloudselect/actions/runs/48934199619) |

[Evidence](PHASE_08_EVIDENCE.md) · [Export format](PHASE_08_EXPORT.md) · [Traceability](PHASE_08_TRACEABILITY.md)

## Phase 8 integration verification

| Check | Observed result |
| --- | --- |
| Reviewed hosted CI | GitHub reported success at `7e3fe743550966ba87095e15a409dc965247993b`. [Reviewed run](https://github.com/Ashutoshpatil4902/Cloudselect/actions/runs/48934199619) |
| Full suite after fast-forward | `python -m pytest -q -p no:cacheprovider` passed **221 tests** on Python 3.9.6 (0.92 seconds) and **221 tests** on Python 3.12.16 (0.53 seconds). |
| Scope and limits | The integration follow-up changes documentation only. This check reran the automated suite. Full nested validation, export/display parity, independent evidence reproduction and rendered and assistive usability verification remain open. |
| Integrated hosted CI | Match the run's head SHA to the published revision. [Development workflow history](https://github.com/Ashutoshpatil4902/Cloudselect/actions?query=branch%3Adevelopment-v2) |

[Independent findings](PHASE_08_REVIEW.md)

## Phase 9 verification

| Check | Observed result |
| --- | --- |
| Complete suites | `python -m pytest -q -p no:cacheprovider` passed **252 tests** on Python 3.9.6 and **252 tests** on Python 3.12.16. `pip check` passed in both environments. |
| New coverage | 31 checks cover Phase 8 export compatibility, nested and contradictory records, exact small input values, independent replay states, page/download parity, stale snapshots and privacy-safe recovery. |
| Historical and academic verification | Reproduced the Phase 6 and 7 scenario outputs using the Phase 8 generator. All 18 regenerated artifacts matched SHA-256, including the three SVGs. Replayed all eight archived exports against the exact Phase 8 source and snapshots. |
| HTTP and local rehearsal | Loopback Flask started with debug off. Verified main navigation routes, scenarios A–F, D's digest-bound attachment and replay, E's unresolved PCI DSS requirement, 409 mismatch and recalculation, the archived synthetic tie, and the offline artifacts. Actual presentation hardware and group rehearsal remain open. |
| Browser and accessibility | In-app results rendered at 1280 and 390 CSS pixels. Verified route navigation, focus-visible during the first eight consecutive tabs, a keyboard-opened disclosure, long fractions, contained table overflow, semantic reading order and browser download. Standalone Chrome failed to launch. Wider focus traversal, cross-browser and actual screen-reader testing remain open. |
| Static and hosted checks | JavaScript syntax, workflow lint and Git diff whitespace checks passed. The existing public-runner workflow covers the Phase 9 branch. [Reviewed hosted run](https://github.com/Ashutoshpatil4902/Cloudselect/actions/runs/48952509787) |

[Pass, partial and blocked disposition](PHASE_09_VERIFICATION.md) · [Academic and presentation handoff](PHASE_09_SUBMISSION.md)

## Phase 9 integration verification

| Check | Observed result |
| --- | --- |
| Reviewed hosted CI | GitHub reported success at `756a0f9a331d7b5a75da34bb64dc97e55f9edf56`. [Reviewed run](https://github.com/Ashutoshpatil4902/Cloudselect/actions/runs/48952509787) |
| Full suite after fast-forward | `python -m pytest -q -p no:cacheprovider` passed **252 tests** on Python 3.9.6 (1.05 seconds) and **252 tests** on Python 3.12.16 (0.66 seconds). |
| Dependency health | `python -m pip check` reported no broken requirements in either environment. |
| Scope and limits | The integration follow-up changes documentation only. Full manual display parity, cross-browser and screen-reader testing, official appendix reconciliation and actual presentation setup remain open. |
| Integrated hosted CI | Match the run's head SHA to the published revision. [Development workflow history](https://github.com/Ashutoshpatil4902/Cloudselect/actions?query=branch%3Adevelopment-v2) |

[Independent findings](PHASE_09_REVIEW.md)

## Standalone handover verification

A local preview ZIP was built from the staged tracked tree and passed
`unzip -t`. A clean extraction on macOS arm64 with Python 3.12.16 installed
dependencies from a matching wheelhouse using `pip --no-index`. Dependency checks
and all **252 tests** passed. Flask started on loopback with debug disabled.
Scenario D served its complete results page and a digest-bound JSON attachment.
Independent replay succeeded from the extracted source without Git metadata.

Gitleaks reported zero detected credentials in the public branch patches,
commit messages, pull request #1 discussion, and the preview ZIP contents.
Existing person-linked addresses in Git metadata remain an open privacy item.
The preview is for verification and has not been published as a release.
[Repository audit](REPOSITORY_HANDOVER.md) · [Standalone guide](STANDALONE_INSTALLATION.md)

### Standalone archive publication check

The revised archive excludes Git metadata, agent and CI tooling, virtual
environments, caches and private configuration. The listing check also confirmed
that academic evidence and AI usage records remain in the ZIP. Gitleaks 8.30.1
reported zero findings in the clean extraction. All eight bundled evaluation
exports omit private workload-note fields.

The clean extraction passed `pip check` and **252 tests** on macOS arm64 with
Python 3.12.16 after installing from the local wheelhouse with `--no-index`.
Loopback startup with debug off, scenario D's digest-bound download and offline
replay all passed. Windows installation remains unverified. Hosted CI for this
review branch uses the existing public Ubuntu runner workflow.

## Final technical handover verification

| Check | Result and scope |
| --- | --- |
| Reviewed integration | Fast-forwarded to `bfcef6166ba0fb62bf6c1c362924e9f0182da3a9`. Both full local suites passed 252 tests and `python -m pip check` on macOS ARM64, Python 3.9.6 and 3.12.16. |
| Standalone extraction | A fresh Python 3.12.16 environment installed from a matching wheelhouse using `pip install --no-index --find-links=… -r requirements.txt`. From the extracted ZIP, dependency health and all 252 tests passed. |
| Runtime and demonstrations | Flask started on `127.0.0.1:5088` with debug off. Loopback HTTP checks covered the main routes, scenarios A–F, complete and partial costs, D export and independent replay without Git, E unresolved PCI DSS, F capacity exclusion, and sensitivity data. Archived synthetic tie and confirmed examples validated. The check used local-only HTTP and a disabled outbound proxy endpoint. Physical network-disconnection and browser-font rendering were not tested. |
| Runtime independence | Entry point, imports, requirements and browser asset URLs were reviewed. Computation and replay use Python and local files. The browser may fetch the optional Google Fonts stylesheet and has fallback fonts. No agent configuration or secret is required. |
| Frozen behavior | The candidate leaves application source, catalog, pricing, tests and committed academic evidence unchanged from the accepted Phase 9 baseline. JavaScript syntax, workflow lint and Git whitespace checks passed. |
| Privacy and archive review | Gitleaks reported zero detected credentials in reachable patches and clean ZIP content. ZIP excludes Git metadata, optional agent and CI tooling, secrets and local scratch inputs by packaging from the committed tree and checking the manifest. Sample exports omit workload notes. The historical email-metadata finding, hosted alert verification and institutional privacy gates remain open. |
| Platform limits | Local ZIP testing used macOS ARM64. Ubuntu hosted CI checks repository tests on Python 3.12. Native Windows installation, presentation hardware and actual screen-reader testing remain open. |

Use the preview checksum sidecar to identify the exact source ZIP. See the
[standalone installation guide](STANDALONE_INSTALLATION.md) and
[release checklist](RELEASE_V2.0.0.md).

## Post-merge verification

| Check | Observed result |
| --- | --- |
| Merged revision | [`8c85e95bb08994cb5af1b0a713b187c022b46660`](https://github.com/Ashutoshpatil4902/Cloudselect/commit/5c6eb7aeb268df83ce2a1c053bc75c2a5707e59e) was the published default-branch head. The accepted development head `ba3159f42b4a7c716b3c3169128ba4279fd47849` is a parent with the identical Git tree. |
| Clean default clone | Fresh venv with Python 3.12.16 on macOS 27.2.1 arm64. Dependencies installed from the matching local wheelhouse with `pip install --no-index --find-links`. `pip check` passed. `python -m pytest -q` passed 252 tests. The clone remained clean. |
| Standalone archive | ZIP built with `git archive` from the exact merged SHA. `unzip -t` and checksum comparison passed. The clean extraction passed `pip check` and all 252 tests. Excluded Git metadata, agent and CI tooling, venvs and caches. |
| Standalone SHA-256 | `02640d8f4c1c0b8bed79060863a22f0a5a2c1f8ad8b795335d1f4ca656291c87` for `CloudSelect-V2.0-main-8c85e95.zip`. |
| Flask and replay | Both trees ran on loopback with debug off. HTTP checks covered scenarios A–F, all five sensitivity criteria, JSON export and local replay including synthetic confirmed and tied examples. No AI tooling or credentials were used. External HTTP proxy addresses were unreachable during the checks. |
| Hosted CI | No run exists for the exact merge SHA. The workflow accepts PRs targeting main but neither pushes to main nor manual dispatch. The [candidate push run](https://github.com/Ashutoshpatil4902/Cloudselect/actions/runs/48956382958) and [PR #2 run](https://github.com/Ashutoshpatil4902/Cloudselect/actions/runs/48956389260) were successful. |
| Credential and privacy checks | Gitleaks 8.30.1 reported zero findings in the extracted ZIP and in patches reachable from fetched refs. The historical Git identity and hosted alert availability findings remain open. [Privacy audit](REPOSITORY_HANDOVER.md#public-repository-credential-and-privacy-review) |
| Not verified | Windows installation, physical network disconnection, the actual presentation computer, and the outstanding academic and accessibility checks. The archive is a verification artifact awaiting separate release approval. |
