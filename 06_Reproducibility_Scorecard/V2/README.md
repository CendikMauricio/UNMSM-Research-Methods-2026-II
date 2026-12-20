# Deliverable 6 — Reproducibility Audit Report (V2)

**Cendik Leonardo Mauricio Orcón** · Universidad Nacional Mayor de San Marcos  
Research Methods and Scientific Integrity in AI and Advanced Technologies · 2026-II

[Read the Reproducibility Audit Report V2 (PDF)](Deliverable%206%20-%20Reproducibility%20Scorecard%20-%20Cendik%20Mauricio%20V2.pdf)

## Audited study

Pan, C., & Zhang, Z. (2024). *Examining the algorithmic fairness in predicting high school dropouts*. Proceedings of the 17th International Conference on Educational Data Mining, 262–269. Public code: [cgpan/hslsdropout](https://github.com/cgpan/hslsdropout) (MIT License, commit `296e3e1`).

I chose this study because it addresses the same phenomenon as my doctoral research, the early identification of students at risk of leaving secondary school, and because its authors released both code and processed data. That allowed me to go beyond a documentary review and actually run the repository.

## What I did

The audit combines two kinds of evidence. I first examined the paper, the README and the code line by line. I then ran the four notebooks and carried out my own reanalysis: five seeds, five alternative stratified splits, 95% bootstrap confidence intervals, McNemar's test for paired predictions, threshold selection on validation data instead of the test set, and a sensitivity check of the oversampling step.

## Main findings

| Dimension | Assessment |
| --- | --- |
| Computational reproducibility | High. The machine learning models and the neural network reproduce the published AUC values with differences below 0.005. |
| Leakage | The test set was imputed with the outcome variable available to the imputation model, and the decision threshold was tuned on test data. |
| Oversampling | Borderline-SMOTE applied to boolean dummies produced synthetic students assigned to more than one region at once. |
| Statistical rigor | Single split, no confidence intervals, an unpaired test for paired predictions and no correction for multiple comparisons. |
| External validity | One cohort, one country, students from the same school in both training and test, and no survey weights. |

The scorecard gives **1 Yes, 6 Partial and 2 No**. Under the convention I fixed in advance (Yes = 1, Partial = 0.5, No = 0), the score is **4.0 / 9 (44.4%)**: high computational reproducibility, but limited experimental rigor. A result that can be repeated is not, for that reason alone, a trustworthy estimate.

## Three priority recommendations

1. Fit imputation on the training set only, excluding the outcome and later-round variables.
2. Replace the single split with repeated validation, grouped by school when the goal is new schools, and report confidence intervals.
3. Compare models with paired tests and declare the multiplicity of thresholds tested.

## Relevance to my doctoral protocol

The report closes by turning the scorecard into design commitments for my own early warning study on MINEDU administrative records: temporal splits, leakage controls for informative missingness, repeated runs with intervals, paired comparisons and a pinned computing environment. No supervised experiment on those records has been run yet, so I do not score my own pipeline.

## Version history

| Version | Description |
| --- | --- |
| 1.0 | Original Week 6 scorecard; retained as historical evidence in the parent folder. |
| 2.0 | Reproducibility audit of Pan and Zhang (2024), a public-code study on school dropout, including execution of the repository and an independent reanalysis. |

Only the official English PDF and this README are intended for public distribution. Editable documents, protected data and private research context remain outside the public repository.
