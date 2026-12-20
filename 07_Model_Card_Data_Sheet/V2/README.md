# Deliverable 07 — Model Card and Datasheet

**Cendik Leonardo Mauricio Orcón** · Universidad Nacional Mayor de San Marcos  
Research Methods and Scientific Integrity in AI and Advanced Technologies · 2026-II · Version 2.0 (19 December 2026)

[Read the Model Card and Datasheet (PDF)](Deliverable%207%20-%20Model%20Card%20and%20Data%20Sheet%20-%20Cendik%20Mauricio%20V2.pdf)

## Scope

This deliverable documents XPRISM (eXplainable Prediction of Risk of Interruption in Schools Model), version 0.1, developed for the doctoral research on explainable artificial intelligence for early prediction of school interruption risk among secondary education students in Peru, following the nine Model Card sections (Mitchell et al., 2019) and the seven Datasheet sections (Gebru et al., 2021).

XPRISM v0.1 compares an L2-regularized logistic regression baseline with a histogram-based gradient boosting classifier. It uses three predictors observable at an early cutoff of year t to anticipate interruption in year t+1, with temporal partitions (training on outcome years 2020–2023, validation on 2024, test on 2025), five fixed seeds and average precision as the proposed primary metric. The Datasheet describes the administrative records supplied by MINEDU for 2018–2025 in aggregate form.

## Documentation self-audit

Seven of eight documentation criteria derived from Mitchell et al. (2019) and Gebru et al. (2021) are fully met. Metrics by group are reported for grade and prior-year history; territorial and demographic groups remain pending because the records do not contain those attributes.

## Limitations

XPRISM v0.1 has been run once, in exploratory form, on the MINEDU records with a provisional outcome (test average precision 0.2046 for gradient boosting and 0.1773 for logistic regression). These results describe the pipeline, not thesis findings, and the 2025 cohort can no longer serve as an untouched test set. Confirmatory evaluation will follow once the outcome definition, the temporal availability of predictors and the conditions of data use have been validated with MINEDU. All data figures are aggregate counts of identifier-year observations, not unique students. No individual records, predictions or model weights are included in this package.
