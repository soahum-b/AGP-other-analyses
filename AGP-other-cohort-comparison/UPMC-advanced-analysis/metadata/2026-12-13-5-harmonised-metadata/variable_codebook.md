# UPMC advanced harmonised metadata - codebook

## Source column -> harmonised column

| harmonised | source | rule |
|---|---|---|
| sample_id | upmc_samples.tsv:sample (FASTQ file stem = MFID + run tag + batch) | as is |
| patient_id | upmc_samples.tsv:studyidcode (UPF_map STUDYIDCODE) | as is |
| mfid | upmc_samples.tsv:mfid | as is |
| study / cohort / setting | constant | UPMC / UPMC-advanced / advanced |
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
| responder / responder_definition | master:Response_12_months | Responder -> 1, Non_Responder -> 0, Censored -> empty |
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
| 2L ipi/nivo | anti-PD-1 + anti-CTLA-4 | anti-PD-1 + anti-CTLA-4 | 1 |
| 2L pembrolizumab | anti-PD-1 | anti-PD-1 monotherapy | 1 |
| 3L ipi/nivo | anti-PD-1 + anti-CTLA-4 | anti-PD-1 + anti-CTLA-4 | 2 |
| 3L nivo/rela | other | anti-PD-1 + anti-LAG-3 | 1 |
| 4L nivo | anti-PD-1 | anti-PD-1 monotherapy | 1 |
| Ipi/nivo | anti-PD-1 + anti-CTLA-4 | anti-PD-1 + anti-CTLA-4 | 1 |
| TSR-042 (dostarlimab) | anti-PD-1 | anti-PD-1 monotherapy | 1 |
| brenetafusp | other | investigational agent without checkpoint inhibitor | 1 |
| dostarlimab (TSR-042) | anti-PD-1 | anti-PD-1 monotherapy | 2 |
| durva/MEDI5395 | other | anti-PD-L1 + investigational agent | 1 |
| ipi/nivo | anti-PD-1 + anti-CTLA-4 | anti-PD-1 + anti-CTLA-4 | 61 |
| nivo/ipi | anti-PD-1 + anti-CTLA-4 | anti-PD-1 + anti-CTLA-4 | 1 |
| nivo/rela | other | anti-PD-1 + anti-LAG-3 | 24 |
| nivo/rela (2L) | other | anti-PD-1 + anti-LAG-3 | 1 |
| nivolumab | anti-PD-1 | anti-PD-1 monotherapy | 14 |
| nivolumab/CMP-001 | other | anti-PD-1 + investigational agent | 7 |
| nivolumab/brenetafusp | other | anti-PD-1 + investigational agent | 1 |
| nivolumab/relatlimab | other | anti-PD-1 + anti-LAG-3 | 1 |
| pembrolizumab | anti-PD-1 | anti-PD-1 monotherapy | 18 |

## Source cohort label vs treatment_detail (patients)

| source_cohort_label | anti-PD-1 + anti-CTLA-4 | anti-PD-1 + anti-LAG-3 | anti-PD-1 + investigational agent | anti-PD-1 monotherapy | anti-PD-L1 + investigational agent | investigational agent without checkpoint inhibitor |
|---|---|---|---|---|---|---|
| Adv_PD1_CTLA4_mel | 65 | 0 | 0 | 0 | 0 | 0 |
| Adv_PD1_LAG3_mel | 1 | 27 | 0 | 0 | 0 | 0 |
| Adv_PD1_mel | 0 | 0 | 8 | 37 | 1 | 1 |

## Per-variable counts


All counts are over n = 454 samples. A second column gives counts within pre-treatment (n = 16).
Blank = missing after removing Qiita missing codes.

### study

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 1

| response | n | n pre-treatment |
|---|---|---|
| UPMC | 454 | 16 |

### cohort

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 1

| response | n | n pre-treatment |
|---|---|---|
| UPMC-advanced | 454 | 16 |

### source_cohort_label

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 3

| response | n | n pre-treatment |
|---|---|---|
| Adv_PD1_CTLA4_mel | 191 | 5 |
| Adv_PD1_mel | 161 | 4 |
| Adv_PD1_LAG3_mel | 102 | 7 |

### setting

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 1

| response | n | n pre-treatment |
|---|---|---|
| advanced | 454 | 16 |

### time_point

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 11

| response | n | n pre-treatment |
|---|---|---|
| Sample1# | 133 | 16 |
| Sample2# | 106 | 0 |
| Sample3# | 80 | 0 |
| Sample4# | 48 | 0 |
| Sample5# | 32 | 0 |
| Sample6# | 23 | 0 |
| Sample7# | 11 | 0 |
| Sample8# | 8 | 0 |
| Sample9# | 6 | 0 |
| Sample10# | 5 | 0 |
| Sample11# | 2 | 0 |

### time_point_n

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 11

| response | n | n pre-treatment |
|---|---|---|
| 1 | 133 | 16 |
| 2 | 106 | 0 |
| 3 | 80 | 0 |
| 4 | 48 | 0 |
| 5 | 32 | 0 |
| 6 | 23 | 0 |
| 7 | 11 | 0 |
| 8 | 8 | 0 |
| 9 | 6 | 0 |
| 10 | 5 | 0 |
| 11 | 2 | 0 |

### time_point_repeat

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 1

| response | n | n pre-treatment |
|---|---|---|
| 0 | 454 | 16 |

### days_from_rx_start

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 288

| statistic | n | pre-treatment |
|---|---|---|
| min | -51.00 | -51.00 |
| 25% | 44.25 | -13.75 |
| 50% | 156.00 | -9.00 |
| mean | 259.99 | -12.69 |
| 75% | 385.50 | -6.50 |
| max | 1803.00 | -1.00 |

### pre_treatment

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 2

| response | n | n pre-treatment |
|---|---|---|
| 0 | 438 | 0 |
| 1 | 16 | 16 |

### seq_batch

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 5

| response | n | n pre-treatment |
|---|---|---|
| pGTSH10d20221212 | 262 | 8 |
| pGTSH18d20250919 | 58 | 3 |
| pGTSH14d20240603 | 56 | 4 |
| pGTSH10d20230615 | 42 | 0 |
| pGTSH15d20221212 | 36 | 1 |

### seq_batch_date

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 4

| response | n | n pre-treatment |
|---|---|---|
| 2022-12-12 | 298 | 9 |
| 2025-09-19 | 58 | 3 |
| 2024-06-03 | 56 | 4 |
| 2023-06-15 | 42 | 0 |

### seq_run_tag

non-missing: 26 of 454 (5.7%); within pre-treatment: 0 of 16; distinct values: 13

| response | n | n pre-treatment |
|---|---|---|
| Repeat | 9 | 0 |
| repeat | 3 | 0 |
| P1 | 3 | 0 |
| P10 | 2 | 0 |
| P11 | 1 | 0 |
| P2 | 1 | 0 |
| P3 | 1 | 0 |
| P4 | 1 | 0 |
| P5 | 1 | 0 |
| P6 | 1 | 0 |
| P7 | 1 | 0 |
| P8 | 1 | 0 |
| P9 | 1 | 0 |

### n_runs_of_mfid

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 3

| response | n | n pre-treatment |
|---|---|---|
| 1 | 425 | 16 |
| 2 | 18 | 0 |
| 11 | 11 | 0 |

### n_samples_of_patient

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 12

| response | n | n pre-treatment |
|---|---|---|
| 3 | 81 | 5 |
| 4 | 76 | 1 |
| 5 | 55 | 0 |
| 2 | 46 | 4 |
| 6 | 42 | 0 |
| 1 | 40 | 2 |
| 7 | 28 | 1 |
| 9 | 27 | 2 |
| 8 | 24 | 1 |
| 14 | 14 | 0 |
| 11 | 11 | 0 |
| 10 | 10 | 0 |

### n_stool_dates_of_patient

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 11

| response | n | n pre-treatment |
|---|---|---|
| 3 | 87 | 5 |
| 4 | 83 | 1 |
| 5 | 58 | 0 |
| 2 | 52 | 4 |
| 6 | 42 | 0 |
| 1 | 40 | 2 |
| 7 | 28 | 1 |
| 9 | 27 | 2 |
| 8 | 16 | 1 |
| 11 | 11 | 0 |
| 10 | 10 | 0 |

### read_pairs

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 454

| statistic | n | pre-treatment |
|---|---|---|
| min | 401469.00 | 5163738.00 |
| 25% | 14886477.25 | 13549322.75 |
| 50% | 20223334.00 | 21331984.00 |
| mean | 20605209.41 | 22351968.94 |
| 75% | 24554861.00 | 25991475.25 |
| max | 57655002.00 | 57655002.00 |

### host_rate_pct

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 31

| response | n | n pre-treatment |
|---|---|---|
| 0.02 | 224 | 8 |
| 0.03 | 52 | 1 |
| 0.01 | 30 | 1 |
| 0.04 | 26 | 0 |
| 0.08 | 17 | 2 |
| 0.06 | 16 | 2 |
| 0.07 | 15 | 1 |
| 0.1 | 11 | 0 |
| 0.05 | 9 | 1 |
| 0.11 | 9 | 0 |
| 0.09 | 9 | 0 |
| 0.13 | 6 | 0 |
| 0.2 | 5 | 0 |
| 0.23 | 3 | 0 |
| 0.14 | 3 | 0 |
| 0.0 | 2 | 0 |
| 0.16 | 2 | 0 |
| 0.12 | 2 | 0 |
| 1.08 | 1 | 0 |
| 0.52 | 1 | 0 |
| 1.03 | 1 | 0 |
| 0.56 | 1 | 0 |
| 0.26 | 1 | 0 |
| 0.15 | 1 | 0 |
| 0.42 | 1 | 0 |
| 0.19 | 1 | 0 |
| 3.14 | 1 | 0 |
| 0.49 | 1 | 0 |
| 0.54 | 1 | 0 |
| 0.17 | 1 | 0 |
| 0.35 | 1 | 0 |

### host_flagged

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 2

| response | n | n pre-treatment |
|---|---|---|
| 0 | 451 | 16 |
| 1 | 3 | 0 |

### bowtie2_pct_aligned

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 410

| statistic | n | pre-treatment |
|---|---|---|
| min | 3.77 | 60.41 |
| 25% | 67.47 | 69.39 |
| 50% | 71.98 | 73.23 |
| mean | 70.71 | 71.91 |
| 75% | 75.92 | 74.33 |
| max | 89.79 | 83.58 |

### reads_assigned_woltka

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 454

| statistic | n | pre-treatment |
|---|---|---|
| min | 454195.00 | 7618918.00 |
| 25% | 20572625.50 | 19562766.75 |
| 50% | 28682759.00 | 30182953.00 |
| mean | 29188351.03 | 32204647.75 |
| 75% | 35679426.25 | 37740364.75 |
| max | 87259705.00 | 87259705.00 |

### ogus_detected

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 421

| statistic | n | pre-treatment |
|---|---|---|
| min | 1249.00 | 2164.00 |
| 25% | 2791.25 | 2716.25 |
| 50% | 3239.50 | 3156.50 |
| mean | 3290.93 | 3237.81 |
| 75% | 3740.50 | 3600.75 |
| max | 6281.00 | 4577.00 |

### reads_ogu

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 454

| statistic | n | pre-treatment |
|---|---|---|
| min | 454195.00 | 7618918.00 |
| 25% | 20572625.50 | 19562766.75 |
| 50% | 28682759.00 | 30182953.00 |
| mean | 29188351.03 | 32204647.75 |
| 75% | 35679426.25 | 37740364.75 |
| max | 87259705.00 | 87259705.00 |

### pct_gg2_assigned

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 417

| statistic | n | pre-treatment |
|---|---|---|
| min | 61.68 | 63.88 |
| 25% | 84.86 | 84.42 |
| 50% | 89.38 | 89.50 |
| mean | 88.21 | 86.63 |
| 75% | 92.59 | 91.33 |
| max | 99.85 | 96.34 |

### treatment

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 3

| response | n | n pre-treatment |
|---|---|---|
| anti-PD-1 + anti-CTLA-4 | 193 | 5 |
| anti-PD-1 | 133 | 2 |
| other | 128 | 9 |

### treatment_detail

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 6

| response | n | n pre-treatment |
|---|---|---|
| anti-PD-1 + anti-CTLA-4 | 193 | 5 |
| anti-PD-1 monotherapy | 133 | 2 |
| anti-PD-1 + anti-LAG-3 | 100 | 7 |
| anti-PD-1 + investigational agent | 25 | 2 |
| anti-PD-L1 + investigational agent | 2 | 0 |
| investigational agent without checkpoint inhibitor | 1 | 0 |

### treatment_line

non-missing: 17 of 454 (3.7%); within pre-treatment: 1 of 16; distinct values: 3

| response | n | n pre-treatment |
|---|---|---|
| 2 | 8 | 1 |
| 4 | 6 | 0 |
| 3 | 3 | 0 |

### treatment_source_label

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 19

| response | n | n pre-treatment |
|---|---|---|
| ipi/nivo | 183 | 5 |
| nivo/rela | 94 | 5 |
| nivolumab | 65 | 2 |
| pembrolizumab | 52 | 0 |
| nivolumab/CMP-001 | 22 | 2 |
| TSR-042 (dostarlimab) | 6 | 0 |
| 4L nivo | 6 | 0 |
| 2L ipi/nivo | 4 | 0 |
| Ipi/nivo | 3 | 0 |
| nivolumab/relatlimab | 3 | 1 |
| nivolumab/brenetafusp | 3 | 0 |
| dostarlimab (TSR-042) | 2 | 0 |
| 3L ipi/nivo | 2 | 0 |
| durva/MEDI5395 | 2 | 0 |
| nivo/rela (2L) | 2 | 1 |
| 2L pembrolizumab | 2 | 0 |
| brenetafusp | 1 | 0 |
| 3L nivo/rela | 1 | 0 |
| nivo/ipi | 1 | 0 |

### treatment_2_source_label

non-missing: 38 of 454 (8.4%); within pre-treatment: 2 of 16; distinct values: 12

| response | n | n pre-treatment |
|---|---|---|
| Nivo | 6 | 0 |
| Pembro/Metformin | 5 | 0 |
| Nivo/Rela | 5 | 0 |
| ipi/nivo | 5 | 1 |
| PD-1/BRAF/MEK | 4 | 0 |
| PD-1/pegIFN | 4 | 0 |
| nivo | 3 | 0 |
| nivolumab | 2 | 1 |
| Pembrolizumab | 1 | 0 |
| Adjv Pembro | 1 | 0 |
| nivo-axi | 1 | 0 |
| Ipi/Nivo | 1 | 0 |

### response_12m

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 3

| response | n | n pre-treatment |
|---|---|---|
| Responder | 302 | 6 |
| Non_Responder | 126 | 9 |
| Censored | 26 | 1 |

### response_24m

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 3

| response | n | n pre-treatment |
|---|---|---|
| Responder | 230 | 5 |
| Non_Responder | 140 | 9 |
| Censored | 84 | 2 |

### responder

non-missing: 428 of 454 (94.3%); within pre-treatment: 15 of 16; distinct values: 2

| response | n | n pre-treatment |
|---|---|---|
| 1 | 302 | 6 |
| 0 | 126 | 9 |

### responder_definition

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 1

| response | n | n pre-treatment |
|---|---|---|
| Response_12_months (source; Censored -> empty) | 454 | 16 |

### pfs_days

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 128

| statistic | n | pre-treatment |
|---|---|---|
| min | 11.00 | 38.00 |
| 25% | 238.75 | 142.25 |
| 50% | 781.50 | 223.00 |
| mean | 778.96 | 457.06 |
| 75% | 1253.00 | 916.25 |
| max | 2894.00 | 1212.00 |

### pfs_event

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 2

| response | n | n pre-treatment |
|---|---|---|
| 0 | 275 | 7 |
| 1 | 179 | 9 |

### pfs_endpoint

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 1

| response | n | n pre-treatment |
|---|---|---|
| progression-free survival | 454 | 16 |

### os_days

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 133

| statistic | n | pre-treatment |
|---|---|---|
| min | 42.00 | 42.00 |
| 25% | 502.75 | 150.75 |
| 50% | 864.00 | 486.00 |
| mean | 935.90 | 616.06 |
| 75% | 1322.00 | 1121.25 |
| max | 2894.00 | 1413.00 |

### os_event

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 2

| response | n | n pre-treatment |
|---|---|---|
| 0 | 371 | 12 |
| 1 | 83 | 4 |

### age

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 120

| statistic | n | pre-treatment |
|---|---|---|
| min | 21.20 | 43.90 |
| 25% | 61.10 | 55.95 |
| 50% | 69.60 | 63.20 |
| mean | 67.30 | 65.01 |
| 75% | 75.40 | 73.25 |
| max | 90.80 | 87.50 |

### sex

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 2

| response | n | n pre-treatment |
|---|---|---|
| M | 303 | 7 |
| F | 151 | 9 |

### stage

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 10

| response | n | n pre-treatment |
|---|---|---|
| IV-C | 121 | 3 |
| IV-B | 92 | 0 |
| IV-D | 91 | 4 |
| IV-A | 63 | 4 |
| IV | 44 | 3 |
| III | 18 | 1 |
| IIID | 15 | 1 |
| IIIC | 4 | 0 |
| III-D | 3 | 0 |
| IIID (unresectable) | 3 | 0 |

### histology

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 7

| response | n | n pre-treatment |
|---|---|---|
| MELANOMA | 387 | 12 |
| melanoma | 30 | 2 |
| MUCOSAL MELANOMA | 20 | 0 |
| mucosal melanoma | 8 | 1 |
| MELANOMA (MUCOSAL) | 6 | 1 |
| MUCOSAL | 2 | 0 |
| melanoma_adv | 1 | 0 |

### abx_3m_prior

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 2

| response | n | n pre-treatment |
|---|---|---|
| 0 | 422 | 13 |
| 1 | 32 | 3 |

### ppi_h2ra

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 2

| response | n | n pre-treatment |
|---|---|---|
| 0 | 292 | 11 |
| 1 | 162 | 5 |

### irae_any

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 2

| response | n | n pre-treatment |
|---|---|---|
| 1 | 320 | 13 |
| 0 | 134 | 3 |

### adi_national

non-missing: 402 of 454 (88.5%); within pre-treatment: 13 of 16; distinct values: 61

| statistic | n | pre-treatment |
|---|---|---|
| min | 5.00 | 19.00 |
| 25% | 37.50 | 53.00 |
| 50% | 59.00 | 67.00 |
| mean | 57.96 | 61.38 |
| 75% | 79.75 | 80.00 |
| max | 97.00 | 97.00 |

### sdi

non-missing: 402 of 454 (88.5%); within pre-treatment: 13 of 16; distinct values: 56

| statistic | n | pre-treatment |
|---|---|---|
| min | 1.00 | 1.00 |
| 25% | 10.25 | 8.00 |
| 50% | 32.50 | 27.00 |
| mean | 35.43 | 28.23 |
| 75% | 53.50 | 32.00 |
| max | 88.00 | 68.00 |

### has_ffq

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 1

| response | n | n pre-treatment |
|---|---|---|
| 1 | 454 | 16 |

### ffq_pct_nova4

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 140

| statistic | n | pre-treatment |
|---|---|---|
| min | 0.00 | 11.20 |
| 25% | 9.72 | 21.10 |
| 50% | 15.11 | 24.67 |
| mean | 21.32 | 30.57 |
| 75% | 27.24 | 35.51 |
| max | 87.03 | 73.54 |

### ffq_total_energy

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 140

| statistic | n | pre-treatment |
|---|---|---|
| min | 175.44 | 559.51 |
| 25% | 1126.86 | 991.74 |
| 50% | 1602.46 | 1654.38 |
| mean | 1733.59 | 1709.90 |
| 75% | 2202.37 | 1975.80 |
| max | 4294.46 | 4294.46 |

### ffq_total_gram

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 140

| statistic | n | pre-treatment |
|---|---|---|
| min | 200.50 | 649.77 |
| 25% | 2282.49 | 1729.34 |
| 50% | 2986.28 | 2514.10 |
| mean | 3503.59 | 2903.41 |
| 75% | 4110.10 | 3747.81 |
| max | 13084.11 | 6249.51 |

### ffq_total_fiber

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 137

| statistic | n | pre-treatment |
|---|---|---|
| min | 0.75 | 4.11 |
| 25% | 11.26 | 8.24 |
| 50% | 17.48 | 13.21 |
| mean | 18.54 | 16.98 |
| 75% | 24.51 | 22.05 |
| max | 55.05 | 40.60 |

### ffq_soluble_fiber

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 131

| statistic | n | pre-treatment |
|---|---|---|
| min | 0.24 | 1.20 |
| 25% | 3.67 | 3.11 |
| 50% | 6.26 | 5.14 |
| mean | 6.52 | 5.54 |
| 75% | 8.72 | 6.70 |
| max | 15.21 | 13.05 |

### ffq_insoluble_fiber

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 136

| statistic | n | pre-treatment |
|---|---|---|
| min | 0.51 | 1.16 |
| 25% | 6.79 | 5.10 |
| 50% | 10.39 | 8.96 |
| mean | 11.99 | 11.41 |
| 75% | 15.77 | 15.88 |
| max | 39.89 | 27.56 |

### ffq_nova4_group_10

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 2

| response | n | n pre-treatment |
|---|---|---|
| UPF intake >10% | 330 | 16 |
| UPF intake <10% | 124 | 0 |

### ffq_nova4_group_30

non-missing: 454 of 454 (100.0%); within pre-treatment: 16 of 16; distinct values: 2

| response | n | n pre-treatment |
|---|---|---|
| UPF intake <30% | 348 | 10 |
| UPF intake >30% | 106 | 6 |

### ffq_nova4_group_1030

non-missing: 230 of 454 (50.7%); within pre-treatment: 6 of 16; distinct values: 2

| response | n | n pre-treatment |
|---|---|---|
| UPF intake <10% | 124 | 0 |
| UPF intake >30% | 106 | 6 |

---

## Variables with no data (2)

`best_response`, `bmi`
