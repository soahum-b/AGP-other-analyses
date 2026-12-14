# PRIMM baseline sample per patient - codebook

All counts are over n = 161 samples.
Blank = missing after removing Qiita missing codes.

### patient_id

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

### patient_id_assumed

non-missing: 161 of 161 (100.0%); distinct values: 1

| response | n |
|---|---|
| 1 | 161 |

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

### cohort

non-missing: 161 of 161 (100.0%); distinct values: 4

| response | n |
|---|---|
| PRIMM-NL | 55 |
| PRIMM-UK | 53 |
| PRIMM-Leeds | 41 |
| PRIMM-Barcelona | 12 |

### country

non-missing: 161 of 161 (100.0%); distinct values: 3

| response | n |
|---|---|
| UK | 94 |
| Netherlands | 55 |
| Spain | 12 |

### baseline_rule

non-missing: 161 of 161 (100.0%); distinct values: 1

| response | n |
|---|---|
| all runs kept: no patient id / time point / date in the deposit (one run = one patient assumed) | 161 |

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

---

## Variables with no data (14)

`baseline_strict`, `time_point`, `stool_date`, `days_from_rx_start`, `pfs_days`, `pfs_event`, `os_days`, `os_event`, `age`, `sex`, `bmi`, `abx_3m_prior`, `ppi_h2ra`, `ffq_pct_nova4`
