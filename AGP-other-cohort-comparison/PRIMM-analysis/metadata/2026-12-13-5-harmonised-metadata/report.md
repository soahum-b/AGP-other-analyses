# PRIMM step 5 - harmonised metadata

One row per sequenced run: 161 runs. The deposited table (`Segata_metadata.csv`, step 1) has no patient identifier, time point, collection date, survival time, age, sex, BMI or medication fields; those harmonised columns are empty and are NOT filled from the publication. Nothing excluded.

## Coverage (n runs non-empty, of 161)

| field | n |
|---|---|
| cohort | 161 |
| country | 161 |
| treatment | 161 |
| responder | 161 |
| responder_pfs360 | 159 |
| pfs_days | 0 |
| pfs_event | 0 |
| os_days | 0 |
| age | 0 |
| sex | 0 |
| bmi | 0 |
| best_response | 0 |
| ppi_h2ra | 0 |
| abx_3m_prior | 0 |
| ffq_pct_nova4 | 0 |
| time_point | 0 |
| stool_date | 0 |
| patient_id | 0 |
| seq_batch | 0 |
| read_pairs | 161 |
| host_rate_pct | 161 |
| bowtie2_pct_aligned | 161 |
| ogus_detected | 161 |
| pct_gg2_assigned | 161 |

Empty in the deposit: pfs_days, pfs_event, os_days, age, sex, bmi, best_response, ppi_h2ra, abx_3m_prior, ffq_pct_nova4, time_point, stool_date, patient_id, seq_batch.

## Values

| field | values |
|---|---|
| cohort | PRIMM-NL 55, PRIMM-UK 53, PRIMM-Leeds 41, PRIMM-Barcelona 12 |
| country | UK 94, Netherlands 55, Spain 12 |
| treatment | anti-PD-1 97, anti-PD-1 + anti-CTLA-4 53, other 11 |
| treatment_detail | anti-PD-1 monotherapy 97, anti-PD-1 + anti-CTLA-4 53, anti-CTLA-4 monotherapy 11 |
| treatment_source_label | ipilimumab/nivolumab 53, pembrolizumab 51, nivolumab 46, ipilimumab 11 |
| ctla4_use | 0 97, 1 64 |
| responder | 1 91, 0 70 |
| responder_pfs360 | 0 85, 1 74, (empty) 2 |

## Treatment by cohort (runs)

| cohort | anti-PD-1 | anti-PD-1 + anti-CTLA-4 | other |
|---|---|---|---|
| PRIMM-Barcelona | 11 | 1 | 0 |
| PRIMM-Leeds | 19 | 12 | 10 |
| PRIMM-NL | 42 | 12 | 1 |
| PRIMM-UK | 25 | 28 | 0 |

## Responder (Study_Clin_Response) by cohort (runs)

| cohort | 0 | 1 |
|---|---|---|
| PRIMM-Barcelona | 7 | 5 |
| PRIMM-Leeds | 20 | 21 |
| PRIMM-NL | 22 | 33 |
| PRIMM-UK | 21 | 32 |

## Study_Clin_Response (rows) vs PFS_Response_at_360 (columns)

| responder \ pfs360 | (empty) | 0 | 1 |
|---|---|---|---|
| 0 | 1 | 69 | 0 |
| 1 | 1 | 16 | 74 |

## Checks

- step 2/3/4 QC columns missing for: {'read_pairs': 0, 'bowtie2_pct_aligned': 0, 'pct_gg2_assigned': 0}
- unmapped ICI_treatment_type labels: none
- codebook: 25 populated variables, 19 empty

## Outputs
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/PRIMM-analysis/metadata/2026-12-13-5-harmonised-metadata/harmonised_metadata.tsv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/PRIMM-analysis/metadata/2026-12-13-5-harmonised-metadata/variable_codebook.md, variable_codebook.csv
