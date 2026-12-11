# Development log

## Phase 1 · Repository audit

Reviewed upstream `main` at `5aa74509c4a465067482fe4c769349b557f1a714`, ran the complete 19-test suite, started Flask, and checked live HTTP behavior and model edge cases. The baseline was approved. [Audit](PHASE_01_REPOSITORY_AUDIT.md)

## Phase 1.5 · Agent workflow and project documentation

Created `development-v2` from the exact audited commit in a separate local checkout. The remote already contained `main` and `improve-ui-and-fixes`. It had no `development-v2` branch at inspection. The earlier uncommitted authentication work was preserved in its original checkout.

Added repository instructions, a reusable workflow skill, and a shared record of scope, decisions, test results, AI assistance, and the next proposed task. The source and test suite remain at their upstream versions. Phase 2 and GitHub publication await separate human approval. [Design decisions](DESIGN_DECISIONS.md) · [Test results](TEST_RESULTS.md) · [Next task](NEXT_TASK.md)

## Phase 2 · Baseline hardening

The user approved Phase 2. Created the local `phase-2/baseline-hardening` branch from the verified
`development-v2` commit `630fd4a6796e5a10fdf2e9508bc45d429a7cc509`. Aligned validation rules,
moved edit data to POST bodies, defaulted the debugger off, and removed the signing-key fallback.
The sensitivity calculation now uses the same resolved base weights as the main decision when
individual fields are omitted. The decision formulas, catalog, and preset outcomes are unchanged.

Added regression coverage and a public-only standard GitHub Actions test job. All 60 tests,
loopback HTTP checks, DOM checks, and workflow linting passed. GitHub Actions execution was
outside local verification. Publication and merging await review. [Test results](TEST_RESULTS.md)

### Phase 2 publication review

The user approved publishing only the dedicated Phase 2 branch after verification. The complete
suite and all 41 Phase 2 regression cases passed. A comparison against the archived base commit
matched the complete default and preset decision and sensitivity outputs. The reviewed diff
is limited to hardening, tests, guarded CI, and documentation. Independent ChatGPT GEUE review
and separate merge approval are pending.

### Phase 2 integration

The ChatGPT GEUE Decision Support System project recommended accepting the published Phase 2
commit. The user approved integrating it into `development-v2` only. The fetched branch matched
the reviewed SHA and was two commits ahead with no divergence. Integrated by fast-forward and
reran the full suite on Python 3.9.6 and 3.12. The next task is the proposed structured workload
model, pending approval. [Independent review](PHASE_02_REVIEW.md) · [Phase 3 proposal](NEXT_TASK.md)
