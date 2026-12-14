# UPMC adjuvant harmonised metadata - codebook

## Source column -> harmonised column

| harmonised | source | rule |
|---|---|---|
| sample_id | upmc_samples.tsv:sample (FASTQ file stem = MFID + run tag + batch) | as is |
| patient_id | upmc_samples.tsv:studyidcode (UPF_map STUDYIDCODE) | as is |
| mfid | upmc_samples.tsv:mfid | as is |
| study / cohort / setting | constant | UPMC / UPMC-adjuvant / adjuvant |
| source_cohort_label | master:Pitts_cohort | as is |
| time_point / time_point_n / time_point_repeat | UPF_map:TimePoint | label kept; integer parsed from 'Sample<n>#'; '(repeat)' flagged |
| stool_date / rx_start_date / rx_stop_date | UPF_map:Stool_Date, master:Rx_start_primary, Rx_stop_primary | m/d/yy -> ISO |
| days_from_rx_start | stool_date - rx_start_date | days; pre_treatment = 1 if <= 0 |
| seq_batch / seq_batch_date / seq_run_tag | file-name suffix | pGTSH<n>d<yyyymmdd>; tag = P<n>/Repeat prefix between MFID and batch |
| n_runs_of_mfid / n_samples_of_patient / n_stool_dates_of_patient | derived | counts within this table |
| read_pairs / host_rate_pct / host_flagged | step 2 sample_host_rate.csv | as is; flagged True/False -> 1/0 |
| bowtie2_pct_aligned / reads_assigned_woltka / ogus_detected | step 3 sample_alignment.csv | as is |
| reads_ogu / pct_gg2_assigned | step 4 sample_gg2_assignment.csv | as is |
| treatment / treatment_detail / treatment_line | master:Rx_primary | lookup table REGIMEN in main.py; line prefix '2L'/'3L'/'4L' parsed |
| treatment_source_label / treatment_2_source_label | master:Rx_primary, Rx_2 | as is |
| best_response | none | no RECIST column in the master table -> empty |
| response_12m / response_24m | master:Response_12_months, Response_24_months | Responder / Non_Responder / Censored; N_A -> empty |
| responder / responder_definition | master:Response_24_months | Responder -> 1, Non_Responder -> 0, Censored -> empty |
| pfs_days / pfs_event / pfs_endpoint | master:PFS_days, Prog_event | as is; adjuvant = recurrence-free survival |
| os_days / os_event | master:FollowUp_Time_days, Death_event | Yes -> 1, No -> 0 |
| progression_date / death_date / last_followup_date | master:Prog_date, Death_date, LFU_date | m/d/yy -> ISO; N_A -> empty |
| age / sex | master:Age_at_Rx_start, Sex | years; M/F ('Female' -> F) |
| bmi | none | not in the source -> empty |
| stage / histology | master:Stage, Histology | as is |
| abx_3m_prior / ppi_h2ra / irae_any | master:Abx_use_3Mprior_C1D1, PPI_H2RA_use, irAE_dichot | Yes -> 1, No -> 0 |
| irae_details / adi_national / sdi | master:irAE_details, ADI_national_score, SDI_Score | as is |
| has_ffq | step 1 has_ffq (pct_NOVA_4 present) | True -> 1 |
| ffq_pct_nova4 / ffq_total_energy / ffq_total_gram / ffq_total_fiber / ffq_soluble_fiber / ffq_insoluble_fiber | metadata_with_UPF_2group_1030.csv: pct_NOVA_4, Total_Energy, Total_Gram, Total_Fiber, Soluble_Fiber, Insoluble_Fiber | as is (units as in the source; the NOVA-4 share's denominator is not stated in the source) |
| ffq_nova4_group_10 / _30 / _1030 | metadata_with_UPF_2group_1030.csv: NOVA_4_discreet, NOVA_4_discreet_30, NOVA_4_discreet_1030 | labels as in the source |

## Regimen mapping (patients)

| source Rx_primary | treatment | treatment_detail | n patients |
|---|---|---|---|
| nivolumab | anti-PD-1 | anti-PD-1 monotherapy | 27 |
| nivolumab (adj) | anti-PD-1 | anti-PD-1 monotherapy | 4 |
| pembrolizumab | anti-PD-1 | anti-PD-1 monotherapy | 29 |
| pembrolizumab (adj) | anti-PD-1 | anti-PD-1 monotherapy | 5 |
| pembrolizumab/CMP-001 | other | anti-PD-1 + investigational agent | 1 |
| pembrolizumab/V940 | other | anti-PD-1 + investigational agent | 1 |

## Source cohort label vs treatment_detail (patients)

| source_cohort_label | anti-PD-1 + investigational agent | anti-PD-1 monotherapy |
|---|---|---|
| Adj_PD1_mel | 2 | 65 |

## Per-variable counts


All counts are over n = 208 samples. A second column gives counts within pre-treatment (n = 3).
Blank = missing after removing Qiita missing codes.

### study

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 1

| response | n | n pre-treatment |
|---|---|---|
| UPMC | 208 | 3 |

### cohort

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 1

| response | n | n pre-treatment |
|---|---|---|
| UPMC-adjuvant | 208 | 3 |

### source_cohort_label

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 1

| response | n | n pre-treatment |
|---|---|---|
| Adj_PD1_mel | 208 | 3 |

### setting

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 1

| response | n | n pre-treatment |
|---|---|---|
| adjuvant | 208 | 3 |

### time_point

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 13

| response | n | n pre-treatment |
|---|---|---|
| Sample1# | 67 | 3 |
| Sample2# | 50 | 0 |
| Sample3# | 29 | 0 |
| Sample4# | 21 | 0 |
| Sample5# | 16 | 0 |
| Sample6# | 11 | 0 |
| Sample7# | 6 | 0 |
| Sample8# | 3 | 0 |
| Sample9# | 1 | 0 |
| Sample10# | 1 | 0 |
| Sample1#(repeat) | 1 | 0 |
| Sample11# | 1 | 0 |
| Sample12# | 1 | 0 |

### time_point_n

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 12

| response | n | n pre-treatment |
|---|---|---|
| 1 | 68 | 3 |
| 2 | 50 | 0 |
| 3 | 29 | 0 |
| 4 | 21 | 0 |
| 5 | 16 | 0 |
| 6 | 11 | 0 |
| 7 | 6 | 0 |
| 8 | 3 | 0 |
| 9 | 1 | 0 |
| 10 | 1 | 0 |
| 11 | 1 | 0 |
| 12 | 1 | 0 |

### time_point_repeat

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 2

| response | n | n pre-treatment |
|---|---|---|
| 0 | 207 | 3 |
| 1 | 1 | 0 |

### days_from_rx_start

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 158

| statistic | n | pre-treatment |
|---|---|---|
| min | -17.00 | -17.00 |
| 25% | 44.75 | -13.00 |
| 50% | 106.00 | -9.00 |
| mean | 250.44 | -9.33 |
| 75% | 271.25 | -5.50 |
| max | 2406.00 | -2.00 |

### pre_treatment

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 2

| response | n | n pre-treatment |
|---|---|---|
| 0 | 205 | 0 |
| 1 | 3 | 3 |

### seq_batch

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 5

| response | n | n pre-treatment |
|---|---|---|
| pGTSH10d20221212 | 112 | 3 |
| pGTSH18d20250919 | 41 | 0 |
| pGTSH15d20221212 | 27 | 0 |
| pGTSH14d20240603 | 18 | 0 |
| pGTSH10d20230615 | 10 | 0 |

### seq_batch_date

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 4

| response | n | n pre-treatment |
|---|---|---|
| 2022-12-12 | 139 | 3 |
| 2025-09-19 | 41 | 0 |
| 2024-06-03 | 18 | 0 |
| 2023-06-15 | 10 | 0 |

### seq_run_tag

non-missing: 5 of 208 (2.4%); within pre-treatment: 0 of 3; distinct values: 2

| response | n | n pre-treatment |
|---|---|---|
| Repeat | 4 | 0 |
| P1 | 1 | 0 |

### n_runs_of_mfid

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 2

| response | n | n pre-treatment |
|---|---|---|
| 1 | 202 | 3 |
| 2 | 6 | 0 |

### n_samples_of_patient

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 9

| response | n | n pre-treatment |
|---|---|---|
| 3 | 39 | 1 |
| 5 | 35 | 0 |
| 4 | 32 | 0 |
| 6 | 24 | 1 |
| 1 | 21 | 1 |
| 7 | 21 | 0 |
| 2 | 18 | 0 |
| 10 | 10 | 0 |
| 8 | 8 | 0 |

### n_stool_dates_of_patient

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 8

| response | n | n pre-treatment |
|---|---|---|
| 3 | 36 | 1 |
| 5 | 35 | 0 |
| 4 | 32 | 0 |
| 7 | 29 | 0 |
| 6 | 24 | 1 |
| 1 | 23 | 1 |
| 2 | 19 | 0 |
| 10 | 10 | 0 |

### read_pairs

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 208

| statistic | n | pre-treatment |
|---|---|---|
| min | 1032909.00 | 16260738.00 |
| 25% | 15047214.00 | 16415942.50 |
| 50% | 19354054.00 | 16571147.00 |
| mean | 20740334.50 | 17054533.67 |
| 75% | 25069719.75 | 17451431.50 |
| max | 67589490.00 | 18331716.00 |

### host_rate_pct

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 20

| response | n | n pre-treatment |
|---|---|---|
| 0.02 | 105 | 3 |
| 0.01 | 18 | 0 |
| 0.03 | 18 | 0 |
| 0.07 | 12 | 0 |
| 0.08 | 9 | 0 |
| 0.06 | 9 | 0 |
| 0.04 | 7 | 0 |
| 0.1 | 7 | 0 |
| 0.05 | 6 | 0 |
| 0.09 | 5 | 0 |
| 0.14 | 3 | 0 |
| 0.12 | 1 | 0 |
| 0.18 | 1 | 0 |
| 6.47 | 1 | 0 |
| 0.11 | 1 | 0 |
| 0.13 | 1 | 0 |
| 0.21 | 1 | 0 |
| 0.95 | 1 | 0 |
| 4.36 | 1 | 0 |
| 0.23 | 1 | 0 |

### host_flagged

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 2

| response | n | n pre-treatment |
|---|---|---|
| 0 | 206 | 3 |
| 1 | 2 | 0 |

### bowtie2_pct_aligned

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 202

| statistic | n | pre-treatment |
|---|---|---|
| min | 37.25 | 74.50 |
| 25% | 68.33 | 77.08 |
| 50% | 73.44 | 79.66 |
| mean | 72.24 | 77.99 |
| 75% | 77.81 | 79.73 |
| max | 87.62 | 79.80 |

### reads_assigned_woltka

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 208

| statistic | n | pre-treatment |
|---|---|---|
| min | 1438590.00 | 24691166.00 |
| 25% | 21577341.50 | 25298509.50 |
| 50% | 28318590.50 | 25905853.00 |
| mean | 29962798.92 | 26618653.67 |
| 75% | 35199949.00 | 27582397.50 |
| max | 97375112.00 | 29258942.00 |

### ogus_detected

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 195

| statistic | n | pre-treatment |
|---|---|---|
| min | 1691.00 | 2925.00 |
| 25% | 2694.25 | 2943.50 |
| 50% | 3002.00 | 2962.00 |
| mean | 3129.33 | 3048.00 |
| 75% | 3484.25 | 3109.50 |
| max | 5352.00 | 3257.00 |

### reads_ogu

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 208

| statistic | n | pre-treatment |
|---|---|---|
| min | 1438590.00 | 24691166.00 |
| 25% | 21577341.50 | 25298509.50 |
| 50% | 28318590.50 | 25905853.00 |
| mean | 29962798.92 | 26618653.67 |
| 75% | 35199949.00 | 27582397.50 |
| max | 97375112.00 | 29258942.00 |

### pct_gg2_assigned

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 198

| statistic | n | pre-treatment |
|---|---|---|
| min | 60.55 | 89.39 |
| 25% | 84.68 | 92.00 |
| 50% | 89.51 | 94.61 |
| mean | 88.21 | 93.76 |
| 75% | 93.25 | 95.95 |
| max | 98.72 | 97.29 |

### treatment

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 2

| response | n | n pre-treatment |
|---|---|---|
| anti-PD-1 | 197 | 3 |
| other | 11 | 0 |

### treatment_detail

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 2

| response | n | n pre-treatment |
|---|---|---|
| anti-PD-1 monotherapy | 197 | 3 |
| anti-PD-1 + investigational agent | 11 | 0 |

### treatment_source_label

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 6

| response | n | n pre-treatment |
|---|---|---|
| pembrolizumab | 93 | 3 |
| nivolumab | 74 | 0 |
| pembrolizumab (adj) | 15 | 0 |
| nivolumab (adj) | 15 | 0 |
| pembrolizumab/CMP-001 | 7 | 0 |
| pembrolizumab/V940 | 4 | 0 |

### treatment_2_source_label

non-missing: 1 of 208 (0.5%); within pre-treatment: 0 of 3; distinct values: 1

| response | n | n pre-treatment |
|---|---|---|
| Adj_Nivo | 1 | 0 |

### response_24m

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 3

| response | n | n pre-treatment |
|---|---|---|
| Responder | 95 | 1 |
| Censored | 77 | 0 |
| Non_Responder | 36 | 2 |

### responder

non-missing: 131 of 208 (63.0%); within pre-treatment: 3 of 3; distinct values: 2

| response | n | n pre-treatment |
|---|---|---|
| 1 | 95 | 1 |
| 0 | 36 | 2 |

### responder_definition

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 1

| response | n | n pre-treatment |
|---|---|---|
| Response_24_months (source; Censored -> empty) | 208 | 3 |

### pfs_days

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 65

| statistic | n | pre-treatment |
|---|---|---|
| min | 0.00 | 426.00 |
| 25% | 336.00 | 478.50 |
| 50% | 686.00 | 531.00 |
| mean | 784.68 | 805.33 |
| 75% | 1174.00 | 995.00 |
| max | 2485.00 | 1459.00 |

### pfs_event

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 2

| response | n | n pre-treatment |
|---|---|---|
| 0 | 148 | 1 |
| 1 | 60 | 2 |

### pfs_endpoint

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 1

| response | n | n pre-treatment |
|---|---|---|
| recurrence-free survival (source columns PFS_days/Prog_event) | 208 | 3 |

### os_days

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 65

| statistic | n | pre-treatment |
|---|---|---|
| min | 0.00 | 1414.00 |
| 25% | 409.00 | 1436.50 |
| 50% | 930.00 | 1459.00 |
| mean | 957.00 | 1473.33 |
| 75% | 1386.00 | 1503.00 |
| max | 2621.00 | 1547.00 |

### os_event

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 2

| response | n | n pre-treatment |
|---|---|---|
| 0 | 176 | 3 |
| 1 | 32 | 0 |

### age

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 59

| statistic | n | pre-treatment |
|---|---|---|
| min | 28.00 | 60.60 |
| 25% | 57.70 | 62.25 |
| 50% | 64.15 | 63.90 |
| mean | 63.90 | 65.70 |
| 75% | 73.50 | 68.25 |
| max | 96.60 | 72.60 |

### sex

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 2

| response | n | n pre-treatment |
|---|---|---|
| M | 132 | 2 |
| F | 76 | 1 |

### stage

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 5

| response | n | n pre-treatment |
|---|---|---|
| IIIC | 102 | 3 |
| IIIB | 48 | 0 |
| III | 35 | 0 |
| IIIA | 21 | 0 |
| IIID | 2 | 0 |

### histology

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 5

| response | n | n pre-treatment |
|---|---|---|
| MELANOMA | 166 | 3 |
| melanoma (adjuvant) | 23 | 0 |
| melanoma (adj) | 10 | 0 |
| MELANOMA (MUCOSAL | 8 | 0 |
| mucosal melanoma (adjuvant) | 1 | 0 |

### abx_3m_prior

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 2

| response | n | n pre-treatment |
|---|---|---|
| 0 | 200 | 3 |
| 1 | 8 | 0 |

### ppi_h2ra

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 2

| response | n | n pre-treatment |
|---|---|---|
| 0 | 134 | 3 |
| 1 | 74 | 0 |

### irae_any

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 2

| response | n | n pre-treatment |
|---|---|---|
| 1 | 113 | 1 |
| 0 | 95 | 2 |

### adi_national

non-missing: 190 of 208 (91.3%); within pre-treatment: 3 of 3; distinct values: 49

| statistic | n | pre-treatment |
|---|---|---|
| min | 9.00 | 42.00 |
| 25% | 39.00 | 50.50 |
| 50% | 62.00 | 59.00 |
| mean | 59.98 | 62.00 |
| 75% | 79.50 | 72.00 |
| max | 98.00 | 85.00 |

### sdi

non-missing: 190 of 208 (91.3%); within pre-treatment: 3 of 3; distinct values: 38

| response | n | n pre-treatment |
|---|---|---|
| 47 | 20 | 1 |
| 9 | 14 | 0 |
| 7 | 12 | 0 |
| 43 | 12 | 0 |
| 32 | 11 | 0 |
| 37 | 9 | 0 |
| 18 | 8 | 0 |
| 36 | 7 | 1 |
| 13 | 7 | 0 |
| 16 | 7 | 0 |
| 34 | 5 | 1 |
| 41 | 5 | 0 |
| 21 | 5 | 0 |
| 5 | 5 | 0 |
| 53 | 5 | 0 |
| 87 | 5 | 0 |
| 46 | 5 | 0 |
| 58 | 4 | 0 |
| 17 | 4 | 0 |
| 59 | 4 | 0 |
| 31 | 4 | 0 |
| 45 | 3 | 0 |
| 50 | 3 | 0 |
| 64 | 3 | 0 |
| 48 | 3 | 0 |
| 19 | 3 | 0 |
| 1 | 3 | 0 |
| 29 | 2 | 0 |
| 42 | 2 | 0 |
| 67 | 2 | 0 |
| 85 | 1 | 0 |
| 52 | 1 | 0 |
| 62 | 1 | 0 |
| 71 | 1 | 0 |
| 20 | 1 | 0 |
| 25 | 1 | 0 |
| 76 | 1 | 0 |
| 55 | 1 | 0 |

### has_ffq

non-missing: 208 of 208 (100.0%); within pre-treatment: 3 of 3; distinct values: 1

| response | n | n pre-treatment |
|---|---|---|
| 0 | 208 | 3 |

---

## Variables with no data (13)

`treatment_line`, `best_response`, `response_12m`, `bmi`, `ffq_pct_nova4`, `ffq_total_energy`, `ffq_total_gram`, `ffq_total_fiber`, `ffq_soluble_fiber`, `ffq_insoluble_fiber`, `ffq_nova4_group_10`, `ffq_nova4_group_30`, `ffq_nova4_group_1030`
