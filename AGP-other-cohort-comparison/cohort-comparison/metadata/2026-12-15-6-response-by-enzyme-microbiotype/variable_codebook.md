# Cohort comparison step 6 - response_by_enzyme_component.csv codebook

All counts are over n = 476 samples.
Blank = missing after removing Qiita missing codes.

### grouping

non-missing: 476 of 476 (100.0%); distinct values: 68

| response (top 10 of 68) | n |
|---|---|
| upf_enriched_union | 7 |
| core_K2_EM1 | 7 |
| core_K2_EM2 | 7 |
| core_K4_EM1 | 7 |
| lps_K14_EM2 | 7 |
| lps_K14_EM3 | 7 |
| lps_K14_EM4 | 7 |
| lps_K14_EM5 | 7 |
| lps_K14_EM6 | 7 |
| lps_K14_EM7 | 7 |

### family

non-missing: 476 of 476 (100.0%); distinct values: 2

| response | n |
|---|---|
| component | 455 |
| upf_enriched | 21 |

### clustering

non-missing: 476 of 476 (100.0%); distinct values: 9

| response | n |
|---|---|
| core_K14 | 98 |
| lps_K14 | 98 |
| broad_K13 | 91 |
| core_K8 | 56 |
| broad_K6 | 42 |
| lps_K4 | 28 |
| core_K4 | 28 |
| upf_enriched | 21 |
| core_K2 | 14 |

### label

non-missing: 476 of 476 (100.0%); distinct values: 68

| response (top 10 of 68) | n |
|---|---|
| UPF-enriched enzyme clusters (union of broad_K6 EM6 + broad_K8 EM7) | 7 |
| mucin core K = 2 EM1 | 7 |
| mucin core K = 2 EM2 | 7 |
| mucin core K = 4 EM1 | 7 |
| lipid A / LPS K = 14 EM2 | 7 |
| lipid A / LPS K = 14 EM3 | 7 |
| lipid A / LPS K = 14 EM4 | 7 |
| lipid A / LPS K = 14 EM5 | 7 |
| lipid A / LPS K = 14 EM6 | 7 |
| lipid A / LPS K = 14 EM7 | 7 |

### set

non-missing: 476 of 476 (100.0%); distinct values: 2

| response | n |
|---|---|
| all_labelled | 340 |
| strict_baseline | 136 |

### cohort

non-missing: 476 of 476 (100.0%); distinct values: 5

| response | n |
|---|---|
| UPMC-adjuvant | 136 |
| UPMC-advanced | 136 |
| PRIMM | 68 |
| MDAnderson-16S | 68 |
| MDAnderson-WGS | 68 |

### n

non-missing: 476 of 476 (100.0%); distinct values: 7

| response | n |
|---|---|
| 62 | 68 |
| 135 | 68 |
| 161 | 68 |
| 293 | 68 |
| 167 | 68 |
| 3 | 68 |
| 15 | 68 |

### R_in

non-missing: 476 of 476 (100.0%); distinct values: 56

| statistic | n |
|---|---|
| min | 0.00 |
| 25% | 0.00 |
| 50% | 2.00 |
| mean | 8.92 |
| 75% | 9.00 |
| max | 174.00 |

### NR_in

non-missing: 476 of 476 (100.0%); distinct values: 42

| statistic | n |
|---|---|
| min | 0.00 |
| 25% | 0.00 |
| 50% | 1.00 |
| mean | 5.13 |
| 75% | 5.00 |
| max | 84.00 |

### R_out

non-missing: 476 of 476 (100.0%); distinct values: 104

| statistic | n |
|---|---|
| min | 0.00 |
| 25% | 6.00 |
| 50% | 68.50 |
| mean | 66.93 |
| 75% | 91.00 |
| max | 193.00 |

### NR_out

non-missing: 476 of 476 (100.0%); distinct values: 76

| statistic | n |
|---|---|
| min | 0.00 |
| 25% | 9.00 |
| 50% | 41.50 |
| mean | 38.45 |
| 75% | 61.00 |
| max | 100.00 |

### step5_verdict

non-missing: 476 of 476 (100.0%); distinct values: 4

| response | n |
|---|---|
| usable with caution | 329 |
| needs calibration | 98 |
| trusted | 28 |
| n/a (two clusterings) | 21 |

### odds_ratio

non-missing: 347 of 476 (72.9%); distinct values: 240

| statistic | n |
|---|---|
| min | 0.05 |
| 25% | 0.51 |
| 50% | 0.92 |
| mean | 1.68 |
| 75% | 1.70 |
| max | 19.00 |

### or_lo

non-missing: 347 of 476 (72.9%); distinct values: 244

| statistic | n |
|---|---|
| min | 0.00 |
| 25% | 0.07 |
| 50% | 0.18 |
| mean | 0.27 |
| 75% | 0.41 |
| max | 1.45 |

### or_hi

non-missing: 347 of 476 (72.9%); distinct values: 244

| statistic | n |
|---|---|
| min | 0.59 |
| 25% | 2.31 |
| 50% | 4.68 |
| mean | 39.94 |
| 75% | 13.73 |
| max | 1236.28 |

### log_or

non-missing: 347 of 476 (72.9%); distinct values: 240

| statistic | n |
|---|---|
| min | -2.94 |
| 25% | -0.68 |
| 50% | -0.09 |
| mean | -0.08 |
| 75% | 0.53 |
| max | 2.94 |

### se_log_or

non-missing: 347 of 476 (72.9%); distinct values: 238

| statistic | n |
|---|---|
| min | 0.25 |
| 25% | 0.51 |
| 50% | 0.83 |
| mean | 0.98 |
| 75% | 1.52 |
| max | 2.25 |

### fisher_p

non-missing: 347 of 476 (72.9%); distinct values: 190

| statistic | n |
|---|---|
| min | 0.00 |
| 25% | 0.29 |
| 50% | 0.57 |
| mean | 0.58 |
| 75% | 1.00 |
| max | 1.00 |

### informative

non-missing: 476 of 476 (100.0%); distinct values: 2

| response | n |
|---|---|
| True | 347 |
| False | 129 |

### q_bh_within_clustering

non-missing: 347 of 476 (72.9%); distinct values: 91

| statistic | n |
|---|---|
| min | 0.03 |
| 25% | 0.65 |
| 50% | 0.99 |
| mean | 0.81 |
| 75% | 1.00 |
| max | 1.00 |

---

## Variables with no data (0)


