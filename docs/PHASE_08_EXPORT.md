# Phase 8 evaluation export

The Flask results page sends a POST to `/evaluation/export`. The app validates the
structured inputs again and recomputes the record against the installed snapshots.
The attachment is `cloudselect-evaluation-v1.json`, with media type
`application/json` and `Cache-Control: no-store`. Invalid inputs return a generic
400 text response. There is no import endpoint, authentication or export store.

## Canonical encoding

- The format identifier is `cloudselect.evaluation/1`. The encoding is UTF-8 JSON
  with lexically sorted object keys, no optional whitespace, and one trailing LF.
  No creation time or random identifier is included. This is CloudSelect's
  canonical encoding.
- Exact rational values use reduced `numerator/denominator` strings with a positive
  denominator, including `0/1`. Decimal measures and currency use base-ten strings
  without exponents. Stored precision and cents can be read with Python `Decimal`.
  Effective input decimals are derived from the accepted numeric values. The
  original weights are the accepted percentage values before normalization.
- Results follow the model's deterministic rank and alternative ordering. Criteria
  follow the accepted five-criterion order. Sensitivity dimensions follow that
  order, and intervals progress from zero to one. Capacity checks and cost lines
  follow model order. Evidence lists keep snapshot order.
- A numeric `null` means unscored or unavailable in its enclosing context.
  Evidence states retain unknown, conflicting or verified as appropriate. A
  partial subtotal remains separate from a complete total. A tie names the
  recommended set and leaves the unique winner null.
- `software_sha256` hashes a canonical path-to-file-digest manifest for
  `app.py`, `requirements.txt` and the Python decision modules. It works offline
  and remains stable across documentation-only commits. The export includes
  catalog and pricing identifiers and file digests, workload schema version,
  and a hash of the allowlisted effective inputs. Source references retain
  snapshot dates, URLs and their stated scope.

The reference reader `dss.export.read_evaluation` checks the v1 envelope, canonical
bytes and input digest. Consumers must select the documented schema version and
parse rational and decimal fields in context. A different schema needs a
version-specific reader. Digests support reproducibility and integrity comparisons.
They do not authenticate the producer or authenticate the source evidence.

## Privacy and interpretation

The export projects structured workload fields, a resolved budget and certification,
and accepted weight values. Notes, raw form text, and the arbitrary scenario field
are excluded from the payload, input digest, request URL and file name. The normal
results and edit flow still display submitted notes. The attachment contains workload
dimensions, finances and constraints, so treat it as user data when sharing it.

Rank, exact and displayed scores, contributions and evidence are separate fields.
Phase 6 exact ranking, half-up display rounding and largest-remainder reconciliation
are preserved. Phase 7 intervals store both exact bounds and inclusion flags. Capacity,
budget and certification remain separate hard rules. Cost includes itemized amounts,
evidence and assumptions, with explicit missing prices. Synthetic records are produced
only by the offline evaluation script and are identified in `evidence_kind`.
[Decision method](PHASE_06_MCDA_METHOD.md) · [Sensitivity method](PHASE_07_SENSITIVITY.md) · [Example export](evidence/phase8/D.json)
