# PRIMM harmonised metadata - codebook

## Source column -> harmonised column

| harmonised | source | rule |
|---|---|---|
| sample_id / ena_run / ena_experiment | primm_samples.tsv: sample, err, erx | as is |
| patient_id | none | no patient identifier in the deposit -> empty (patient_id_note) |
| study / cohort / source_cohort_label / country | constant; Segata_metadata.csv: Cohort, Country | Cohort as is for PRIMM-UK/PRIMM-NL, 'PRIMM-' + Cohort for the collaborating sites (Leeds, Barcelona) |
| setting, time_point, stool_date, rx_start_date, days_from_rx_start, pre_treatment, seq_batch | none | not in the deposit -> empty |
| read_pairs / host_rate_pct / host_flagged | step 2 sample_host_rate.csv | as is; flagged True/False -> 1/0 |
| bowtie2_pct_aligned / reads_assigned_woltka / ogus_detected | step 3 sample_alignment.csv | as is |
| reads_ogu / pct_gg2_assigned | step 4 sample_gg2_assignment.csv | as is |
| treatment / treatment_detail | Segata_metadata.csv: ICI_treatment_type | PD1_only -> anti-PD-1; PD1+CTLA4 -> anti-PD-1 + anti-CTLA-4; CTLA4_only -> other (anti-CTLA-4 monotherapy) |
| treatment_source_label / ctla4_use | ICI_treatment_drug, CTLA4_use | as is; Ipilimubab_used -> 1 |
| best_response | none | not in the deposit -> empty |
| responder / responder_definition | Study_Clin_Response | Responder -> 1, Non_Responder -> 0 |
| responder_pfs360 | PFS_Response_at_360 | Responder -> 1, Non_Responder -> 0, N_A -> empty |
| pfs_days / pfs_event | PFS_days, Progression_Event | N_A for every row in the deposit -> empty |
| os_days / os_event / age / sex / bmi / abx_3m_prior | none | not in the deposit -> empty |
| ppi_h2ra | H2RA_PPI_Use | N_A for every row -> empty |
| has_ffq / ffq_pct_nova4 | none | no dietary data in the deposit -> 0 / empty |
| jams_gb_nonhost / jams_pct_assigned | GbNAHS, PctAss | the depositors' JAMS run statistics, as is |

## Per-variable counts


All counts are over n = 161 samples.
Blank = missing after removing Qiita missing codes.

### sample_id

non-missing: 161 of 161 (100.0%); distinct values: 161

| response (top 10 of 161) | n |
|---|---|
| ERR6229432 | 1 |
| ERR6281586 | 1 |
| ERR6281658 | 1 |
| ERR6281677 | 1 |
| ERR6281939 | 1 |
| ERR6281941 | 1 |
| ERR6281944 | 1 |
| ERR6281997 | 1 |
| ERR6282070 | 1 |
| ERR6282137 | 1 |

### ena_experiment

non-missing: 161 of 161 (100.0%); distinct values: 161

| response (top 10 of 161) | n |
|---|---|
| ERX5864382 | 1 |
| ERX5916393 | 1 |
| ERX5916431 | 1 |
| ERX5916432 | 1 |
| ERX5916651 | 1 |
| ERX5916653 | 1 |
| ERX5916656 | 1 |
| ERX5916685 | 1 |
| ERX5916758 | 1 |
| ERX5916825 | 1 |

### ena_run

non-missing: 161 of 161 (100.0%); distinct values: 161

| response (top 10 of 161) | n |
|---|---|
| ERR6229432 | 1 |
| ERR6281586 | 1 |
| ERR6281658 | 1 |
| ERR6281677 | 1 |
| ERR6281939 | 1 |
| ERR6281941 | 1 |
| ERR6281944 | 1 |
| ERR6281997 | 1 |
| ERR6282070 | 1 |
| ERR6282137 | 1 |

### study

non-missing: 161 of 161 (100.0%); distinct values: 1

| response | n |
|---|---|
| PRIMM | 161 |

### cohort

non-missing: 161 of 161 (100.0%); distinct values: 4

| response | n |
|---|---|
| PRIMM-NL | 55 |
| PRIMM-UK | 53 |
| PRIMM-Leeds | 41 |
| PRIMM-Barcelona | 12 |

### source_cohort_label

non-missing: 161 of 161 (100.0%); distinct values: 4

| response | n |
|---|---|
| PRIMM-NL | 55 |
| PRIMM-UK | 53 |
| Leeds | 41 |
| Barcelona | 12 |

### country

non-missing: 161 of 161 (100.0%); distinct values: 3

| response | n |
|---|---|
| UK | 94 |
| Netherlands | 55 |
| Spain | 12 |

### read_pairs

non-missing: 161 of 161 (100.0%); distinct values: 161

| statistic | n |
|---|---|
| min | 4132169.00 |
| 25% | 10206928.00 |
| 50% | 18479363.00 |
| mean | 23259508.35 |
| 75% | 30394073.00 |
| max | 100339075.00 |

### host_rate_pct

non-missing: 161 of 161 (100.0%); distinct values: 2

| response | n |
|---|---|
| 0.0 | 160 |
| 0.03 | 1 |

### host_flagged

non-missing: 161 of 161 (100.0%); distinct values: 1

| response | n |
|---|---|
| 0 | 161 |

### bowtie2_pct_aligned

non-missing: 161 of 161 (100.0%); distinct values: 157

| statistic | n |
|---|---|
| min | 52.22 |
| 25% | 65.52 |
| 50% | 70.89 |
| mean | 70.64 |
| 75% | 75.77 |
| max | 85.95 |

### reads_assigned_woltka

non-missing: 161 of 161 (100.0%); distinct values: 161

| statistic | n |
|---|---|
| min | 5408645.00 |
| 25% | 15076945.00 |
| 50% | 26220853.00 |
| mean | 32940874.12 |
| 75% | 40493164.00 |
| max | 126740387.00 |

### ogus_detected

non-missing: 161 of 161 (100.0%); distinct values: 156

| statistic | n |
|---|---|
| min | 2320.00 |
| 25% | 3027.00 |
| 50% | 3696.00 |
| mean | 3980.34 |
| 75% | 4734.00 |
| max | 7115.00 |

### reads_ogu

non-missing: 161 of 161 (100.0%); distinct values: 161

| statistic | n |
|---|---|
| min | 5408645.00 |
| 25% | 15076945.00 |
| 50% | 26220853.00 |
| mean | 32940874.12 |
| 75% | 40493164.00 |
| max | 126740387.00 |

### pct_gg2_assigned

non-missing: 161 of 161 (100.0%); distinct values: 157

| statistic | n |
|---|---|
| min | 47.13 |
| 25% | 86.22 |
| 50% | 90.40 |
| mean | 89.62 |
| 75% | 94.25 |
| max | 99.31 |

### treatment

non-missing: 161 of 161 (100.0%); distinct values: 3

| response | n |
|---|---|
| anti-PD-1 | 97 |
| anti-PD-1 + anti-CTLA-4 | 53 |
| other | 11 |

### treatment_detail

non-missing: 161 of 161 (100.0%); distinct values: 3

| response | n |
|---|---|
| anti-PD-1 monotherapy | 97 |
| anti-PD-1 + anti-CTLA-4 | 53 |
| anti-CTLA-4 monotherapy | 11 |

### treatment_source_label

non-missing: 161 of 161 (100.0%); distinct values: 4

| response | n |
|---|---|
| ipilimumab/nivolumab | 53 |
| pembrolizumab | 51 |
| nivolumab | 46 |
| ipilimumab | 11 |

### ctla4_use

non-missing: 161 of 161 (100.0%); distinct values: 2

| response | n |
|---|---|
| 0 | 97 |
| 1 | 64 |

### responder

non-missing: 161 of 161 (100.0%); distinct values: 2

| response | n |
|---|---|
| 1 | 91 |
| 0 | 70 |

### responder_definition

non-missing: 161 of 161 (100.0%); distinct values: 1

| response | n |
|---|---|
| Study_Clin_Response (deposit) | 161 |

### responder_pfs360

non-missing: 159 of 161 (98.8%); distinct values: 2

| response | n |
|---|---|
| 0 | 85 |
| 1 | 74 |

### has_ffq

non-missing: 161 of 161 (100.0%); distinct values: 1

| response | n |
|---|---|
| 0 | 161 |

### jams_gb_nonhost

non-missing: 161 of 161 (100.0%); distinct values: 145

| statistic | n |
|---|---|
| min | 1.26 |
| 25% | 3.27 |
| 50% | 5.75 |
| mean | 7.01 |
| 75% | 9.15 |
| max | 29.97 |

### jams_pct_assigned

non-missing: 161 of 161 (100.0%); distinct values: 96

| statistic | n |
|---|---|
| min | 74.70 |
| 25% | 89.40 |
| 50% | 92.50 |
| mean | 91.57 |
| 75% | 94.90 |
| max | 97.80 |

---

## Variables with no data (19)

`patient_id`, `setting`, `time_point`, `stool_date`, `rx_start_date`, `days_from_rx_start`, `pre_treatment`, `seq_batch`, `best_response`, `pfs_days`, `pfs_event`, `os_days`, `os_event`, `age`, `sex`, `bmi`, `abx_3m_prior`, `ppi_h2ra`, `ffq_pct_nova4`
