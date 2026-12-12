# Final examination demonstration

Allow six minutes. Run locally, and name the reviewed Git SHA at the start.
Do not place real workload notes into the shared demonstration.

| Time | Show | Expected observable result |
| --- | --- | --- |
| 0:00–0:45 | Run environment checks and start Flask. | Local loopback, debug off, required dependencies present. |
| 0:45–1:20 | Open Providers, then Scenarios. Read revision identifiers from the exported D record. | Catalog `2026-12-11.1`, pricing `2026-12-11.2`, three unchanged provider SKUs. |
| 1:20–2:30 | Open scenario D and expand cost sensitivity. | AWS and Google Cloud have comparable scoped totals. At 100% cost, AWS is the supported first choice under full allowance. At the scenario weights all are provisional. |
| 2:30–3:10 | Open scenario E and inspect hard rules and evidence. | Deployment PCI DSS remains unknown. Azure has a partial subtotal. |
| 3:10–4:20 | Open the saved synthetic records and switch figure. | The fixture ties at 50% cost. The 51% case selects synthetic A. Label both as synthetic before showing them. |
| 4:20–5:20 | Download evaluation JSON from scenario D, inspect inputs, exact intervals and version identifiers. | Export excludes notes and preserves unknown costs. Repeating the export produces identical bytes. |
| 5:20–6:00 | Close with the local evidence pilot and remaining limits. | Local timing data demonstrates the protocol on this machine. It contributes no provider rating. |

## Preflight

```sh
git rev-parse HEAD
python --version
python -m pip check
python -m pytest -q
env -u FLASK_DEBUG HOST=127.0.0.1 PORT=5088 python app.py
```

Use `http://127.0.0.1:5088/evaluation` for the live demonstration. Inspect
a saved record with the built-in JSON reader or the v1 reference reader.

```sh
python -m json.tool docs/evidence/phase8/synthetic-tie.json
python -m json.tool docs/evidence/phase8/synthetic-confirmed.json
```

## Offline fallback

Keep the evidence directory from the published commit available locally. If
Flask or the browser is unavailable, open the D and E records and accompanying
tables and figures from disk. Use the same version numbers and distinguish
scoped estimates, unknown charges and synthetic outcomes aloud.
[Scenario D export](evidence/phase8/D.json) · [Scenario E export](evidence/phase8/E.json) · [Exact switch figure](evidence/phase8/synthetic-switch.svg)
