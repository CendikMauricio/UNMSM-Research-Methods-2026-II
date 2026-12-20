# Deliverable 11 — Data Management Plan and Legal Compliance Checklist

**Cendik Leonardo Mauricio Orcón** · Universidad Nacional Mayor de San Marcos  
Research Methods and Scientific Integrity in AI and Advanced Technologies · 2026-II · Version 2.0 (19 December 2026)

[Read the Data Management Plan and Legal Compliance Checklist (PDF)](Deliverable%2011%20-%20Data%20Management%20Plan%20and%20Legal%20Compliance%20Checklist%20-%20Cendik%20Mauricio%20V2.pdf)

## Scope

This deliverable sets out how I manage the data of my doctoral research on explainable artificial intelligence for early prediction of school interruption risk among secondary education students in Peru. The plan starts from data already in my custody: administrative enrollment, assessment and attendance records for 2018–2025, supplied by the Peruvian Ministry of Education (MINEDU) and integrated in a local PostgreSQL environment. It also covers the aggregate results of the exploratory run of XPRISM v0.1.

Part A covers data description, FAIR compliance, anonymization and privacy, storage and backup, legal compliance, sharing, and retention and disposal. Part B checks the plan against a twelve-point legal compliance checklist derived from Peru's Law No. 29733, its regulation (Supreme Decree No. 016-2024-JUS), the GDPR and the CARE principles.

## Key decisions

| Dimension | Decision |
| --- | --- |
| Data | About 151.4 million source records; a candidate table of about 22.0 million student-year observations with five analytical fields. These are records, not unique students. |
| Privacy | Working data are treated as pseudonymized personal data. Only aggregate statistics are released, with no cell below 100 observations or 10 positive cases. There are no school-level outputs, model weights or individual predictions. |
| FAIR | Public documents, reviewed code and aggregates will be deposited in Zenodo with a DOI. The restricted MINEDU data are described through metadata only. |
| Storage | Encrypted local volume, sole access, separate PostgreSQL roles, and a 3-2-1 backup on encrypted external disks with no cloud copy. |
| Legal | Law No. 29733 and DS 016-2024-JUS apply; the GDPR does not. No student-level data leave the local computer, and qualifying incidents are reported to the ANPD within 48 hours. |
| Retention | Five years from the thesis defense, unless MINEDU or the ethics committee sets a shorter period, followed by documented cryptographic erasure. |

The checklist records nine requirements as met and three as not applicable, each with a one-line justification.

## Limitations

The legal basis for secondary use and the conditions of data use rest on written confirmation that I have requested from MINEDU. Ethics review and the consultation on the data protection officer will go through UNMSM. The nature of the student identifier and the meaning of several administrative codes are still unconfirmed. The records contain no territorial or demographic attributes, so territorial fairness can only be assessed once an official school register is linked within the restricted environment. No individual records, identifiers, predictions or model weights are included in this repository.

