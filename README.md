# CloudSelect

A model-driven decision support system (DSS) that compares three cloud virtual machines for a small web application. It checks workload capacity and available budget and certification evidence, then explains confirmed, provisional and excluded outcomes from the available evidence.

This is a student DSS prototype. Rankings are only as trustworthy as the ratings, weights, and assumptions shown in the interface.

## Project team

| Contributor | Verified project work |
| --- | --- |
| Ashutoshpatil4902 | Original prototype, baseline tests and the merged UI, validation and configuration work. |
| Akhil Nair | Git author on the V2 workflow, implementation, verification and integration history, with assistance recorded in the project log. |

[Contributors and supporting records](CONTRIBUTORS.md) · [AI usage](docs/AI_USAGE_LOG.md)

## Features

- **Three alternatives:** AWS EC2 `t3.medium`, Azure VM `B2s`, GCP Compute Engine `e2-medium`
- **Five criteria:** estimated cost, security fit, scalability, performance, ease of management
- **Hard rules:** maximum monthly budget and an optional required certification (ISO 27001, SOC 2, PCI DSS)
- **Weight allocator:** sliders and a live stacked bar that must total 100%, with a one-click “Scale to 100%”
- **Results:** recommended option, stacked score bars showing each criterion’s contribution, per-criterion evidence, exact one-way sensitivity across five criteria, and the model’s assumptions
- **Scenarios:** six evaluation presets, including three historical cases and three structured workload scenarios
- Light and dark mode, responsive layout, and keyboard controls. See the [verification report](docs/PHASE_09_VERIFICATION.md) for coverage and open checks
- Unit tests for the decision engine and the web routes

The offline [catalog snapshot](data/catalog.v1.json) records sourced capacity and available component rates. The [pricing snapshot](data/pricing.v1.json) drives scoped monthly estimates. Totals remain unavailable where required rates or quantities are missing. Deployment compliance is unresolved. The [illustrative regression fixture](data/cloud_alternatives.csv) preserves the earlier values and scores for historical regression tests.

## Installation

Use the [standalone ZIP and local installation guide](docs/STANDALONE_INSTALLATION.md)
for a reviewed package, Windows commands and offline setup. The
[repository handover](docs/REPOSITORY_HANDOVER.md) records Git history and release scope.

### Run from a checkout on macOS

You need Python 3.9 or newer. Check with:

```bash
python3 --version
```

If that fails, install the Xcode Command Line Tools first (`xcode-select --install`).

### 1. Get the code

```bash
git clone --branch development-v2 https://github.com/Ashutoshpatil4902/Cloudselect.git
cd Cloudselect
```

(If you already have the folder, just `cd ~/cloudselect`.)

### 2. Create a virtual environment and install dependencies

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Run the tests

```bash
pytest
```

### 4. Start the app

```bash
python app.py
```

Open <http://127.0.0.1:5000>.

> **Port 5000 busy?** On macOS the AirPlay Receiver often uses port 5000. Start on another port instead:
>
> ```bash
> PORT=5001 python app.py
> ```
>
> then open <http://127.0.0.1:5001>.

Stop the server with `Ctrl+C`. Leave the virtual environment with `deactivate`.

### Configuration

| Variable | Default | Purpose |
| --- | --- | --- |
| `PORT` | `5000` | Port for `python app.py` |
| `HOST` | `127.0.0.1` | Interface to bind |
| `FLASK_DEBUG` | `0` | Set to `1` only for local debugging |
| `CLOUDSELECT_SECRET_KEY` | unset | Optional Flask signing key. The current routes do not use sessions. |

For a production-style server:

```bash
gunicorn -w 2 -b 127.0.0.1:8000 app:app
```

## Pages

- **Requirements** (`/`): workload, budget, certification, weights, scenario presets
- **Providers** (`/compare`): sourced capacity, pricing components, certification scope, and evidence dates
- **Scenarios** (`/evaluation`): historical scenarios A–C and workload scenarios D–F
- **Results** (`/results`, `/scenario/<A–F>`): ranking, explanations, sensitivity, assumptions

## Decision model

Enter a positive finite budget or leave it blank for no cap. Each weight must be
finite and between 0% and 100%. Weight totals within 0.01 percentage points of
100% are accepted. Pick one of the listed certifications or None. Workload notes
are carried in form bodies when submitting or editing requirements.

1. The user sets weights that total 100% and optional hard rules.
2. Documented hard-rule failures exclude an alternative. Missing evidence leaves the relevant requirement unresolved.
3. A confirmed candidate receives a weighted score when every positively weighted criterion has sufficient evidence

   `S(j) = Σ weight(i) × rating(i, j)`

   where weights are fractions (30% = 0.30) and ratings are 1–5, so scores range from 1 to 5.
4. The results page shows confirmed ranks, unranked provisional candidates, exclusions, and the evidence for each. Exact ties share a rank.
5. The sensitivity view gives exact ranking and recommendation intervals for each criterion weight from 0% to 100%. Separate cost comparisons vary the candidate set, utility formula, and available egress allowance.

[Decision method](docs/PHASE_06_MCDA_METHOD.md) · [Sensitivity analysis](docs/PHASE_07_SENSITIVITY.md) · [Workload scenarios](docs/PHASE_07_SCENARIOS.md)

## Reproducible evaluations

Download a canonical JSON record from the results page. It includes accepted input
values, exact scores and sensitivity intervals, snapshot identifiers and source
evidence. The download excludes workload notes. The report script regenerates
the reference tables and figures without provisioning resources.

[Export format](docs/PHASE_08_EXPORT.md) · [Evaluation artifacts](docs/PHASE_08_EVIDENCE.md) · [Examination demo](docs/PHASE_08_DEMO.md)

## Project layout

```text
cloudselect/
  app.py                     Flask routes
  requirements.txt
  data/catalog.v1.json       Versioned provider capacity snapshot
  data/pricing.v1.json       Region-matched pricing and billing assumptions
  data/cloud_alternatives.csv  Illustrative regression fixture
  dss/
    catalog.py               offline catalog validation and adapter
    pricing.py               offline pricing validation and regional matching
    costing.py               decimal monthly cost components and totals
    data.py                  criteria, default weights, fixture loader
    eligibility.py           hard-rule checks
    scoring.py               weight validation and weighted sum
    ranking.py               ordering of eligible / ineligible results
    engine.py                input parsing and the full decision run
    scenarios.py             historical presets and current workload scenarios
    sensitivity.py           exact one-way ranking and recommendation intervals
    cost_sensitivity.py      comparative utility and allowance analysis
  templates/                 Jinja pages
  static/                    styles.css, app.js (weight allocator)
  tests/
    test_scoring.py          decision engine tests
    test_app.py              route and validation tests
```

The scoring engine is separate from the Flask routes, so the decision logic can be tested on its own.
