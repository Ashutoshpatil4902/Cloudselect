# Phase 8 requirements-to-evidence traceability

> Update, 29 December 2026: The course guidelines (Group Project Guidelines, 14 October 2026) contain Appendices A, B and C. Statements below that they are unavailable are out of date.

This matrix maps the approved proposal requirements currently available in
the repository. The approved Appendix A and Appendix B source documents
were not available in the repository. Provide both approved revisions to the
Phase 9 report team so it can map appendix sections and confirm alignment.
[Repository requirements](REQUIREMENTS.md#approved-proposal-requirements)

| Requirement | Implementation | Acceptance tests | Scenario and artifact | Proposed report section | Status and gap |
| --- | --- | --- | --- | --- | --- |
| DSS-01 Structured workload and units | `dss/workload.py`, `dss/export.py` | `test_workload.py`, `test_export.py` | D–F, [requirements](evidence/phase8/requirements.csv) | Workload assumptions | Verified on structured inputs. Production demand remains assumed. |
| DSS-02 Three comparable alternatives | `dss/catalog.py`, `dss/pricing.py` | `test_catalog.py`, `test_costing.py` | A–F, [regional components](evidence/phase8/cost-components.csv) | Catalog scope | Verified configured SKUs and scope. Sustained performance comparison remains open. |
| DSS-03 Evaluate five criteria | `dss/mcda.py`, `dss/rubrics.py` | `test_mcda.py`, `test_export.py` | D and synthetic fixtures, [outcomes](evidence/phase8/outcomes.csv) | Evidence and scoring | Method and missingness verified. The live catalog lacks complete non-cost evidence. |
| DSS-04 Configurable exact weighting | `dss/scoring.py`, `dss/engine.py` | `test_scoring.py`, `test_sensitivity.py` | [Synthetic tie](evidence/phase8/synthetic-tie.json) | Scoring method | Normalization and exact ties verified. |
| DSS-05 Mandatory constraints | `dss/eligibility.py` | `test_costing.py`, `test_sensitivity.py` | E and F, [F record](evidence/phase8/F.json) | Eligibility findings | Known failures and unknown gates verified. PCI DSS evidence remains unresolved. |
| DSS-06 Workload cost estimate | `dss/costing.py`, `dss/pricing.py` | `test_costing.py`, `test_academic_evaluation.py` | D and E, [allowance table](evidence/phase8/allowance.csv) | Cost and uncertainty | Scoped estimates reproduced. Azure operations and AWS egress units remain open. |
| DSS-07 Explanations and ranking | `dss/engine.py`, `dss/ranking.py`, results template | `test_mcda.py`, `test_export.py` | E and synthetic tie/confirmed, [E record](evidence/phase8/E.json) | Decision explanations | Semantic DOM and HTTP verified. Phase 8 browser and assistive checks remain open. |
| DSS-08 Representative scenarios | `dss/scenarios.py` | `test_sensitivity.py`, `test_academic_evaluation.py` | D–F, [scenario costs](evidence/phase8/scenario-costs.svg) | Evaluation design | Distinct assumptions and outcomes verified. Workload sizing and budgets lack production measurements. |
| DSS-09 Functional tests and sensitivity | `dss/sensitivity.py`, `dss/cost_sensitivity.py` | `test_sensitivity.py`, `test_academic_evaluation.py` | [Stability intervals](evidence/phase8/stability.csv) | Sensitivity and limitations | Exact one-way intervals verified. Simultaneous weight changes remain outside the conclusion. |
| DSS-10 Optional Terraform configuration | Deferred | None | None | Deferred scope | Separate approval required. No deployment. |
