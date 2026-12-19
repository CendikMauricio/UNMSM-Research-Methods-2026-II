# NB4 — Reproducible Pipeline (MINEDU)

**Cendik Mauricio · UNMSM Deep Tech Doctorate**  
Research Methods and Scientific Integrity in AI · Session 5

**Doctoral research:** Explainable Artificial Intelligence Model for Early Prediction of the Risk of School Interruption among Secondary Education Students in Peru.

## Notebook

[NB4_Cendik_Reproducible_Pipeline_EN_V3.ipynb](NB4_Cendik_Reproducible_Pipeline_EN_V3.ipynb)

The notebook implements the reproducibility workflow from Session 5 using annual aggregates derived from the actual MINEDU secondary-education candidate panel for 2018–2025. It verifies the data fingerprint, records Git history, tests deterministic calculations with repeated seeds, tracks runs through MLflow and exports results. The original individual records remain in private custody. There are no example or synthetic student records in this exercise.

## Reproduce the notebook

1. Open the English notebook in Google Colab or Jupyter using a Python 3 kernel. A CPU runtime is sufficient.
2. Run all cells in sequence. The notebook installs required packages if absent and creates a new working directory, its own aggregate data snapshot, local Git history and local MLflow store.
3. At the end, download the generated `NB4_MINEDU_*_results.zip`, which contains the calculated summaries, figures, scripts, dependency versions and a manifest of SHA-256 hashes.

No database credentials, raw data files, GitHub token or GPU are required. Git must be available in the execution environment. The notebook does not push to GitHub.

Alternatively, from this folder, the audit can be executed independently with:

```bash
python -m pip install -r requirements.txt
python src/audit.py --seed 42 --expected-sha 3e6bb1bd1022e22ae968d2fdd759196fca4ada3c839a217958fde876226936b0
```

## Reproducibility results

The English notebook was executed successfully by the researcher on 19 December 2026 in Google Colab. All nine code cells completed, the two independent seed-42 executions returned identical results, and MLflow recorded and retrieved five completed audit runs (seeds 0, 1, 2, 3 and 42).

| Data-readiness measure | Mean (%) | Sample SD (percentage points) |
| --- | ---: | ---: |
| Strict prior attendance-history coverage | 38.858597 | 0.000000 |
| Prior grade availability | 69.247546 | 0.000000 |

The approved source documentation reports approximately 22,007,000 candidate identifier-year records and 8,553,000 records with strict prior attendance history. Summing the independently rounded annual aggregates in the notebook yields 22,008,000 and 8,552,000 respectively; the small differences arise from rounding. The coverage metrics above are calculated from the aggregate snapshot. These observations are administrative records, not unique students. Zero prior-history coverage in 2018 reflects the lack of observable 2017 records.

The verified execution used Python 3.13.18 and MLflow 3.18.2. Package versions are recorded in [requirements.txt](requirements.txt). The data snapshot SHA-256 is:

`3e6bb1bd1022e22ae968d2fdd759196fca4ada3c839a217958fde876226936b0`

The local experimental Git commit and results are documented in [reproducibility.json](reproducibility.json). This commit identifies the execution's own temporary Git repository, not the publication commit in the course repository. The original private archive was not re-opened during this Colab run.

## Results and supporting files

[NB4_MINEDU_Results_V3.zip](NB4_MINEDU_Results_V3.zip) contains the same supporting files distributed individually in this folder, excluding the notebook itself. The archive is a publication-ready copy of the successful execution results, with the final README, updated publication ignore rules and a regenerated integrity manifest. The original execution archive is preserved privately.

| File | Description |
| --- | --- |
| [results_summary.csv](results_summary.csv) | Actual results from all five seeds |
| [cohort_results.csv](cohort_results.csv) | Annual coverage and proposed temporal partitions |
| [cohort_coverage.png](cohort_coverage.png) | Coverage visualization by academic year |
| [reproducibility.json](reproducibility.json) | Determinism, run count, fingerprints and limitations |
| [data/cohort_summary.csv](data/cohort_summary.csv) | Eight annual aggregate rows used in the audit |
| [data/provenance.json](data/provenance.json) | Source evidence fingerprints and aggregate provenance |
| [src/audit.py](src/audit.py) | Deterministic audit script |
| [src/export_aggregate.sql](src/export_aggregate.sql) | Optional read-only regeneration from the existing aggregate table, for authorized local use only; not executed by the notebook |
| [requirements.txt](requirements.txt) | Package versions from the successful execution |
| [.gitignore](.gitignore) | Local exclusions for private files and tracking databases |
| [SHA256.txt](SHA256.txt) | File-integrity manifest for the expanded results |

![Annual coverage of prior information in the MINEDU candidate panel](cohort_coverage.png)

## Scientific scope and integrity

The outcome for supervised prediction of school interruption has not been validated. Neither absence in a later register nor censored follow-up is a verified interruption event. Consequently, this deliverable demonstrates data readiness and reproducible analytical execution; it does not report a trained predictive model or performance metrics. Variation across seeds here concerns deterministic aggregate calculations, not model uncertainty. The proposed chronological separation and embargo periods are not evidence of an implemented supervised validation.

Only the English notebook with cleared outputs, approved annual aggregates, supporting audit and aggregate-export code, exported verification results and this README are distributed. Individual records, credentials, original restricted archives, executed notebook outputs and local MLflow databases remain private.

Technical assistance: ChatGPT and Codex supported implementation and technical verification. Scientific interpretation and authorization of data use remain the responsibility of the researcher.
