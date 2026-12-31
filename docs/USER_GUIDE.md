# CloudSelect user guide

## Start an evaluation

1. Install the application from the [README](../README.md#install-and-run) or a reviewed [standalone ZIP](STANDALONE_INSTALLATION.md). Start Flask on loopback with debug off and open [port 5088](http://127.0.0.1:5088).
2. On **Requirements**, enter minimum vCPU and RAM, data storage capacity, estimated monthly internet outbound traffic, monthly runtime, and optional monthly disk operations. RAM is in GiB. Storage and traffic accept GB or GiB. Zero outbound traffic is valid. The estimation month uses 730 hours as a convention, distinct from a calendar month's duration.
3. Enter a positive monthly budget cap or leave it blank. A certification is optional. When selected, the application requires deployment-level evidence where applicable. A generic provider certification listing cannot confirm your deployment.
4. Allocate weights to cost, security fit, scalability, performance, and ease of management. The form accepts totals within 0.01 percentage points of 100%. The engine divides each weight by the accepted total. Zero weight removes that criterion's contribution.
5. Submit the workload or open **Scenarios** to start with a preset. A–C are historical cases. D is an assumed part-time development workspace, E is an assumed PCI DSS workload, and F needs more capacity than the compared configurations. Use **Edit requirements** to adjust the workload. Notes are optional. Keep confidential data out of shared worksheets and demonstrations.

## Read the results

Results show two separate decisions. The **screening recommendation** ranks every
feasible option using the team's ratings of public provider documentation. Treat a
close call as a shortlist. The **evidence decision** below it is stricter and ranks
an option only when every weighted criterion has verified evidence. Missing verified capacity leaves the option unresolved in screening. A verified shortfall excludes it. In E the 0.0058-point lead is too small to justify choosing Azure without further investigation. Confirm PCI DSS independently.

Choose **Download screening JSON** to preserve the draft ratings, assumptions, sources, exact sensitivity ranges and strict decision. Run
`python -m scripts.verify_screening path/to/cloudselect-screening-v1.json`
from the matching installation. A conflict means you should evaluate again and review the new result. Both downloads omit notes but still disclose workload quantities. **Download evaluation JSON** remains strict-only.
[Worked comparison](SCREENING_METHOD.md) ·
[Ratings and rules](OPTION_A_TEAM_REVIEW.md)

**Providers** shows the scoped AWS, Azure, and Google Cloud alternatives and
their sources. **Results** shows capacity checks, monthly line items,
eligibility, criterion evidence, and sensitivity.

| Result | Meaning |
| --- | --- |
| Complete scoped estimate | All required cost lines in the documented configuration have amounts. Only this estimate can confirm affordability. An actual bill depends on the deployed system and account. |
| Partial subtotal | One or more required cost lines remain unavailable. A subtotal above the cap can establish budget failure. A subtotal below the cap leaves affordability unknown. |
| Confirmed | Hard requirements and every positively weighted criterion are supported. The candidate receives an exact weighted score and relative rank. |
| Provisional | A mandatory requirement or positively weighted criterion is unresolved. The candidate is unranked. |
| Excluded | A known mandatory requirement fails. |

Scores sum each normalized weight multiplied by its evidenced rating. Rounded
contributions reconcile with the displayed total. Actual ranks use exact
scores. Equal exact scores share a competition rank and all first-place
ties are shown. A first-place supported alternative is the best among ranked
candidates in the stated scope. Unranked candidates and other providers remain
outside that comparison.

Open each **Weight sensitivity and ranking stability** disclosure. It varies
one criterion at a time from 0% to 100%, redistributing the remaining weights
proportionally. It shows exact change points, ties and intervals. Brackets
include the boundary and parentheses exclude it. Evidence may become required
when a zero weight becomes positive. Cost disclosures also show the effect of
changing the candidate set or egress allowance. Fixed anchors are illustrative.

## Save, validate and replay

Choose **Download evaluation JSON**. The versioned record carries exact values,
scope, evidence references, and software and snapshot fingerprints. Workload
notes and arbitrary scenario text are omitted. Treat the remaining workload
and budget fields as potentially sensitive. If the evaluation changed since
display, use the recalculation prompt and review fresh results before downloading.

```sh
python -m scripts.verify_evaluation path/to/cloudselect-evaluation-v1.json
```

Replay compares the export to a calculation with matching locally available
software and snapshots. Archived evaluations may need the corresponding
approved Git history. An unavailable revision or fixture is explicitly reported
as unverifiable. Replay establishes agreement with the local model. It does
not certify prices, deployment compliance, or who produced the record.

Stop Flask with **Ctrl+C** and use the [subsequent startup commands](../README.md#install-and-run)
to reopen it. The [installation guide](STANDALONE_INSTALLATION.md#offline-use)
covers a disconnected setup. Missing provider non-cost observations, Azure
disk operations, AWS egress assumptions and certification applicability remain
open. Synthetic tie examples and local timings carry no provider ranking claim.
