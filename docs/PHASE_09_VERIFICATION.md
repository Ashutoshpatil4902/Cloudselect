# Phase 9 final system verification

> Update, 29 December 2026: The course guidelines (Group Project Guidelines, 14 October 2026) contain Appendices A, B and C. Statements below that they are unavailable are out of date.

**Disposition.** Ready for independent Phase 9 software review. Final academic
handoff remains blocked on the approved university appendices, wider accessibility
coverage, and rehearsal on the presentation setup.

## Baseline and environment

Start revision `65fcbbe200153f246744c60927d5389cde884c6f` integrates reviewed
Phase 8 implementation `7e3fe743550966ba87095e15a409dc965247993b`. This report
is versioned with the Phase 9 candidate. Use `git rev-parse HEAD` and the matching
[reviewed hosted run](https://github.com/Ashutoshpatil4902/Cloudselect/actions/runs/48952509787)
to identify the tested release. Evaluation records also carry the offline application
source digest. Catalog `2026-12-11.1` and prices `2026-12-11.2` remain unchanged.

Local checks used Python 3.9.6 and 3.12.16 on arm64 macOS 27.2.1 (26B131).
Application dependencies are pinned in `requirements.txt`. Optional plot dependencies
are pinned separately in `requirements-report.txt`. Dependency health checks passed
in both application environments. Archived artifact reproduction used Python 3.12.16,
matplotlib 3.10.0 and the recorded renderer environment.

| Check | Status | Evidence or limit |
| --- | --- | --- |
| Local regression suites | Pass | Complete suites on Python 3.9.6 and 3.12.16. [Test results](TEST_RESULTS.md#phase-9-verification) |
| v1 compatibility and nested validation | Pass | All eight accepted Phase 8 JSON exports remain readable. Mutation tests reject mismatched inputs and contradictory capacity, budget, cost, criterion, ranking and interval claims. |
| Independent recomputation | Pass | All eight original exports matched bytes recomputed from their pinned archive. Current exports replay against their matching source and data. Unavailable revisions and tampered results have separate outcomes. |
| Display and export consistency | Pass | The results page binds the download to the full canonical decision digest. Tests cover a changed snapshot and the 409 recovery, without exposing notes. In-app download verified by independent replay. |
| Historical results and artifact checksums | Pass | The reviewed Phase 8 generator replayed the accepted Phase 6 and 7 scenarios. All 18 regenerated artifacts matched, including three SVGs. [Checksums](evidence/phase9/phase8-checksums.json) |
| Local experiment statistics | Pass | Computed from the unmodified raw observations. [Statistics](evidence/phase9/latency-statistics.json) |
| Browser, mobile and keyboard | Partial | In-app rendered layout and selected keyboard tests passed. Standalone Chrome failed to launch. Continuous focus was sampled through the first evidence disclosure. Actual screen-reader and cross-browser checks remain open. |
| Official Appendix A/B mapping | Blocked | Approved documents were unavailable in the repository and have not been supplied. [Repository-only traceability](PHASE_08_TRACEABILITY.md) |
| Examination | Partial | Local functional rehearsal passed. Group delivery timing and the presentation computer were unavailable. [Handoff checklist](PHASE_09_SUBMISSION.md#presentation-handoff) |

## Reproduce the verification

From the repository root with the approved commits locally available:

```sh
python -m pip check
python -m pytest -q -p no:cacheprovider
python -m scripts.verify_evaluation docs/evidence/phase8/D.json
python -m scripts.verify_evaluation docs/evidence/phase8/synthetic-tie.json
python -m scripts.latency_analysis
```

Use the reviewed Phase 8 source to regenerate Phase 8 files, because the
export deliberately includes a software fingerprint. In an isolated Python 3.12
environment with application and report dependencies installed:

```sh
repo_git_dir="$(git rev-parse --absolute-git-dir)"
phase8_source="$(mktemp -d)"
phase8_rebuilt="$(mktemp -d)"
git archive 615841e320b68bd17fed083ac34600e3e10b9075 | tar -xf - -C "$phase8_source"
cp scripts/academic_evaluation.py "$phase8_source/scripts/academic_evaluation.py"
(cd "$phase8_source" && GIT_DIR="$repo_git_dir" python -m scripts.academic_evaluation "$phase8_rebuilt" --historical --figures)
diff -ru -x local-pilot docs/evidence/phase8 "$phase8_rebuilt"
for artifact in "$phase8_rebuilt"/*; do
  shasum -a 256 "docs/evidence/phase8/${artifact##*/}" "$artifact"
done
```

The comparison excludes the raw latency pilot. It is an observation, so replay
does not synthesize replacement timings. The checksum record compares SHA-256 for
each previously checked-in and regenerated artifact. In another renderer,
compare the scenario costs, allowance columns, axis units, and the synthetic
50% switch in the CSV/JSON evidence before treating SVG byte differences
as model changes.

## Pooled latency and repeatability

The raw file contains **4,500 successful HTTP 200 requests and zero errors**.
Latency used all successful requests after pooling. The median is the average
of the two central samples for even counts. The p95 is the nearest-rank
observation at index `ceil(0.95 × n)` in one-based ascending order.
The pooled median was **6.385104 ms** and p95 **7.829333 ms**. The full range
was **3.173083–75.102583 ms**. The pooled p95 differs from the mean of the three
window percentiles.

Window medians spanned 6.112542–6.665625 ms with sample standard deviation
0.299219 ms. Window p95s spanned 7.208583–8.955083 ms with sample standard deviation
0.916921 ms (using `n−1`). Scheduled-start lag, measured separately from the request
duration, had pooled median 2.685250 ms, p95 3.518958 ms, and maximum 66.917333 ms.
The effective rate was **50.0 successful requests/s**, using the successful request
count divided by the sum of the larger of planned or observed duration for each
window. The generator was sequential and schedule-limited. These figures apply
to the local loopback export and support no claim about concurrent saturation,
WAN performance or provider ratings.
[Raw measurements](evidence/phase8/local-pilot/requests.csv) · [Pooled and per-window results](evidence/phase9/latency-statistics.json)

## Browser observations

On the browser host, macOS 27.2.1, the ChatGPT in-app browser in desktop app
26.1209.22210 rendered scenario D at 1280 and 390 CSS pixels. The underlying browser
engine version was unavailable. The page width matched both viewports. Wide
tables at 390 px overflowed within their own 320 px containers. A test input
rendered an exact weight of `9999999999999999/100000000000000%` without page-level
horizontal overflow. The accessibility tree exposed labeled disclosures and
captioned stability tables, row headers and cells.

Keyboard activation navigated Providers → Scenarios → scenario D. Consecutive
Tab presses traversed the skip link, brand, navigation, edit, download and first
cost disclosure with `:focus-visible` active. Space opened a sensitivity
disclosure. Enter on the download button saved an attachment whose bytes
independently verified. The stale-download warning and recovery were exercised via
automated HTTP/DOM checks. The browser check did not establish the entire focus
cycle, actual screen-reader announcements or rendered parity across engines.
Installed standalone Chrome 158.0.8127.108 exited with code 134 on headless launch.
