# Deliverable 12 — Bias Audit Report (MINEDU), V2

**Cendik Leonardo Mauricio Orcón**  
Doctoral Program in Deep Tech, Artificial Intelligence and Emerging Technologies  
Universidad Nacional Mayor de San Marcos

## Purpose

This audit examines coverage and temporal composition before modeling school interruption in secondary education, using rounded MINEDU administrative aggregates for the 2018–2025 cohorts. It compares strict longitudinal history with prior-grade availability and evaluates sensitivity across ten temporal-composition scenarios.

## Files

- [Bias Audit Report — English (PDF)](Deliverable%2012%20-%20Bias%20Audit%20Report%20-%20Cendik%20Mauricio%20V2.pdf)
- [Bias Audit Report — English notebook](Deliverable%2012%20-%20Bias%20Audit%20Report%20-%20Cendik%20Mauricio%20V2.ipynb)
- [Public aggregate results (ZIP)](D12_MINEDU_Bias_Audit_V2_EN.zip)

## Main findings

| Indicator | Result |
| --- | ---: |
| Rounded candidate records | 22,008,000 |
| Annual cohorts | 8 |
| Records with strict history | 8,552,000 |
| Strict-history coverage | 38.86% |
| Prior-grade coverage | 69.25% |
| Strict-history total variation of annual composition | 22.25 pp |
| Prior-grade total variation of annual composition | 11.76 pp |
| Temporal-composition scenarios | 10 |
| Independent checks matching vectorized calculations | 4/4 |

The record counts represent rounded aggregates, not counts of unique students. Coverage is a measure of prior information availability, not school interruption or a classifier outcome. Predictive fairness metrics, calibration, and mitigation are not estimable at this stage. Supervised training remains suspended until the outcome, temporal cutoff, longitudinal identity, and authorized group attributes are validated.

## Reproducibility and access

Run the English notebook from top to bottom in a separate working directory with Python, pandas, NumPy, Matplotlib and a Jupyter kernel. It verifies the embedded [annual input](01_public_aggregate_verification/cohort_summary_input.csv) against its SHA-256 digest and writes a ZIP to the working directory. No database connection or student records are required.

The published ZIP preserves the twelve CSV files and two figures from the original aggregate analysis. Its [provenance](provenance.json) describes that execution. A separate Windows run reproduced all twelve CSV files byte for byte. Figure rendering, software versions and associated checksums can differ across environments. The [manifest](SHA256.txt) covers every other file inside the ZIP.

- [Coverage by cohort](01_public_aggregate_verification/cohort_coverage_composition.csv) and [figure](01_public_aggregate_verification/cohort_coverage_composition.png)
- [Ten sensitivity scenarios](01_public_aggregate_verification/coverage_sensitivity_10_scenarios.csv) and [figure](01_public_aggregate_verification/coverage_sensitivity.png)
- [Independent checks](01_public_aggregate_verification/independent_validation.csv) and [evidence by report section](01_public_aggregate_verification/report_evidence_map.csv)

Only annual aggregates are analyzed here. Prior-grade availability is an observation criterion. The analysis provides no evidence of classifier performance or mitigation effects.

AI assistance supported code preparation, translation and public file preparation. Scientific interpretation remains the researcher's responsibility.
