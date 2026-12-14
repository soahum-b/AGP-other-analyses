# Cohort comparison step 1 - assignments_all_cohorts.csv codebook (per-component posteriors p_* and patient_id omitted)

All counts are over n = 1,041 samples. A second column gives counts within strict baseline (<= 0 d) (n = 19).
Blank = missing after removing Qiita missing codes.

### cohort

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 5

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MDAnderson-16S | 481 | 0 |
| MDAnderson-WGS | 192 | 0 |
| PRIMM | 161 | 0 |
| UPMC-advanced | 140 | 16 |
| UPMC-adjuvant | 67 | 3 |

### responder

non-missing: 818 of 1,041 (78.6%); within strict baseline (<= 0 d): 18 of 19; distinct values: 2

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| 1 | 524 | 7 |
| 0 | 294 | 11 |

### baseline_strict

non-missing: 207 of 1,041 (19.9%); within strict baseline (<= 0 d): 19 of 19; distinct values: 2

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| 0 | 188 | 0 |
| 1 | 19 | 19 |

### within_30d

non-missing: 207 of 1,041 (19.9%); within strict baseline (<= 0 d): 19 of 19; distinct values: 2

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| 0 | 114 | 0 |
| 1 | 93 | 19 |

### pfs_days

non-missing: 485 of 1,041 (46.6%); within strict baseline (<= 0 d): 19 of 19; distinct values: 315

| statistic | n | strict baseline (<= 0 d) |
|---|---|---|
| min | 0.00 | 38.00 |
| 25% | 149.00 | 172.00 |
| 50% | 553.00 | 273.00 |
| mean | 661.28 | 512.05 |
| 75% | 1013.00 | 925.50 |
| max | 2894.00 | 1459.00 |

### pfs_event

non-missing: 485 of 1,041 (46.6%); within strict baseline (<= 0 d): 19 of 19; distinct values: 2

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| 0 | 263 | 8 |
| 1 | 222 | 11 |

### treatment

non-missing: 828 of 1,041 (79.5%); within strict baseline (<= 0 d): 19 of 19; distinct values: 3

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| anti-PD-1 | 502 | 5 |
| other | 207 | 9 |
| anti-PD-1 + anti-CTLA-4 | 119 | 5 |

### seq_batch

non-missing: 207 of 1,041 (19.9%); within strict baseline (<= 0 d): 19 of 19; distinct values: 5

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| pGTSH10d20221212 | 130 | 11 |
| pGTSH14d20240603 | 24 | 4 |
| pGTSH18d20250919 | 23 | 3 |
| pGTSH15d20221212 | 18 | 1 |
| pGTSH10d20230615 | 12 | 0 |

### captured_fraction_primary

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 560

| statistic | n | strict baseline (<= 0 d) |
|---|---|---|
| min | 0.38 | 0.53 |
| 25% | 0.95 | 0.95 |
| 50% | 0.97 | 0.96 |
| mean | 0.96 | 0.93 |
| 75% | 0.99 | 0.97 |
| max | 1.00 | 0.98 |

### mt_primary_K2

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 2

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT1 | 713 | 11 |
| MT2 | 328 | 8 |

### pmax_primary_K2

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 106

| statistic | n | strict baseline (<= 0 d) |
|---|---|---|
| min | 0.50 | 0.98 |
| 25% | 1.00 | 1.00 |
| 50% | 1.00 | 1.00 |
| mean | 0.99 | 1.00 |
| 75% | 1.00 | 1.00 |
| max | 1.00 | 1.00 |

### mt_primary_K2_native

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 2

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT2 | 602 | 15 |
| MT1 | 439 | 4 |

### pmax_primary_K2_native

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 59

| statistic | n | strict baseline (<= 0 d) |
|---|---|---|
| min | 0.52 | 0.96 |
| 25% | 1.00 | 1.00 |
| 50% | 1.00 | 1.00 |
| mean | 0.99 | 1.00 |
| 75% | 1.00 | 1.00 |
| max | 1.00 | 1.00 |

### mt_primary_K2_multinomial

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 2

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT1 | 753 | 11 |
| MT2 | 288 | 8 |

### stability_primary_K2

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 13

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| 1.0 | 922 | 14 |
| 0.96 | 26 | 3 |
| 0.88 | 16 | 1 |
| 0.92 | 13 | 0 |
| 0.8 | 11 | 1 |
| 0.56 | 9 | 0 |
| 0.72 | 8 | 0 |
| 0.64 | 7 | 0 |
| 0.6 | 7 | 0 |
| 0.76 | 7 | 0 |
| 0.84 | 6 | 0 |
| 0.52 | 5 | 0 |
| 0.68 | 4 | 0 |

### mt_primary_K2_jsd

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 2

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT1 | 922 | 19 |
| MT2 | 119 | 0 |

### mt_primary_K4

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 4

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT2 | 427 | 9 |
| MT3 | 352 | 5 |
| MT1 | 232 | 5 |
| MT4 | 30 | 0 |

### pmax_primary_K4

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 162

| statistic | n | strict baseline (<= 0 d) |
|---|---|---|
| min | 0.50 | 0.98 |
| 25% | 1.00 | 1.00 |
| 50% | 1.00 | 1.00 |
| mean | 0.98 | 1.00 |
| 75% | 1.00 | 1.00 |
| max | 1.00 | 1.00 |

### mt_primary_K4_native

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 4

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT1 | 525 | 14 |
| MT2 | 244 | 2 |
| MT3 | 240 | 3 |
| MT4 | 32 | 0 |

### pmax_primary_K4_native

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 137

| statistic | n | strict baseline (<= 0 d) |
|---|---|---|
| min | 0.50 | 0.94 |
| 25% | 1.00 | 1.00 |
| 50% | 1.00 | 1.00 |
| mean | 0.98 | 1.00 |
| 75% | 1.00 | 1.00 |
| max | 1.00 | 1.00 |

### mt_primary_K4_multinomial

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 4

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT2 | 410 | 9 |
| MT3 | 397 | 5 |
| MT1 | 205 | 5 |
| MT4 | 29 | 0 |

### stability_primary_K4

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 13

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| 1.0 | 860 | 17 |
| 0.96 | 30 | 1 |
| 0.92 | 27 | 0 |
| 0.88 | 22 | 0 |
| 0.72 | 16 | 0 |
| 0.84 | 15 | 1 |
| 0.8 | 15 | 0 |
| 0.6 | 12 | 0 |
| 0.76 | 10 | 0 |
| 0.56 | 10 | 0 |
| 0.52 | 9 | 0 |
| 0.64 | 9 | 0 |
| 0.68 | 6 | 0 |

### mt_primary_K4_jsd

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 4

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT2 | 649 | 13 |
| MT3 | 257 | 6 |
| MT4 | 88 | 0 |
| MT1 | 47 | 0 |

### mt_primary_K8

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 8

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT4 | 258 | 3 |
| MT2 | 244 | 7 |
| MT1 | 242 | 1 |
| MT6 | 130 | 3 |
| MT5 | 77 | 3 |
| MT3 | 47 | 2 |
| MT8 | 33 | 0 |
| MT7 | 10 | 0 |

### pmax_primary_K8

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 266

| statistic | n | strict baseline (<= 0 d) |
|---|---|---|
| min | 0.36 | 0.56 |
| 25% | 1.00 | 1.00 |
| 50% | 1.00 | 1.00 |
| mean | 0.97 | 0.97 |
| 75% | 1.00 | 1.00 |
| max | 1.00 | 1.00 |

### mt_primary_K8_native

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 8

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT4 | 315 | 7 |
| MT2 | 234 | 5 |
| MT1 | 178 | 0 |
| MT3 | 123 | 4 |
| MT6 | 108 | 1 |
| MT5 | 47 | 2 |
| MT8 | 20 | 0 |
| MT7 | 16 | 0 |

### pmax_primary_K8_native

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 230

| statistic | n | strict baseline (<= 0 d) |
|---|---|---|
| min | 0.50 | 0.92 |
| 25% | 1.00 | 1.00 |
| 50% | 1.00 | 1.00 |
| mean | 0.97 | 0.99 |
| 75% | 1.00 | 1.00 |
| max | 1.00 | 1.00 |

### mt_primary_K8_multinomial

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 8

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT4 | 257 | 2 |
| MT1 | 251 | 2 |
| MT2 | 229 | 6 |
| MT6 | 150 | 3 |
| MT5 | 76 | 3 |
| MT3 | 38 | 3 |
| MT8 | 31 | 0 |
| MT7 | 9 | 0 |

### stability_primary_K8

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 15

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| 1.0 | 764 | 13 |
| 0.96 | 53 | 1 |
| 0.92 | 36 | 0 |
| 0.88 | 24 | 0 |
| 0.76 | 22 | 1 |
| 0.68 | 20 | 0 |
| 0.8 | 20 | 0 |
| 0.64 | 18 | 0 |
| 0.56 | 18 | 1 |
| 0.84 | 18 | 2 |
| 0.72 | 17 | 0 |
| 0.52 | 14 | 0 |
| 0.6 | 13 | 0 |
| 0.48 | 2 | 1 |
| 0.4 | 2 | 0 |

### mt_primary_K8_jsd

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 8

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT1 | 421 | 10 |
| MT2 | 232 | 4 |
| MT6 | 210 | 3 |
| MT8 | 72 | 0 |
| MT4 | 40 | 1 |
| MT5 | 39 | 1 |
| MT3 | 14 | 0 |
| MT7 | 13 | 0 |

### mt_primary_K10

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 10

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT7 | 280 | 7 |
| MT6 | 256 | 5 |
| MT1 | 171 | 3 |
| MT3 | 146 | 0 |
| MT9 | 93 | 3 |
| MT10 | 30 | 0 |
| MT4 | 28 | 1 |
| MT2 | 16 | 0 |
| MT8 | 11 | 0 |
| MT5 | 10 | 0 |

### pmax_primary_K10

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 278

| statistic | n | strict baseline (<= 0 d) |
|---|---|---|
| min | 0.41 | 0.92 |
| 25% | 0.99 | 0.99 |
| 50% | 1.00 | 1.00 |
| mean | 0.96 | 0.99 |
| 75% | 1.00 | 1.00 |
| max | 1.00 | 1.00 |

### mt_primary_K10_native

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 10

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT6 | 535 | 15 |
| MT3 | 130 | 0 |
| MT7 | 102 | 1 |
| MT9 | 92 | 1 |
| MT1 | 75 | 0 |
| MT4 | 30 | 0 |
| MT2 | 27 | 1 |
| MT10 | 21 | 0 |
| MT5 | 16 | 1 |
| MT8 | 13 | 0 |

### pmax_primary_K10_native

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 212

| statistic | n | strict baseline (<= 0 d) |
|---|---|---|
| min | 0.45 | 0.89 |
| 25% | 1.00 | 0.99 |
| 50% | 1.00 | 1.00 |
| mean | 0.98 | 0.99 |
| 75% | 1.00 | 1.00 |
| max | 1.00 | 1.00 |

### mt_primary_K10_multinomial

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 10

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT7 | 286 | 7 |
| MT6 | 231 | 5 |
| MT1 | 165 | 3 |
| MT3 | 158 | 0 |
| MT9 | 105 | 3 |
| MT10 | 29 | 0 |
| MT4 | 26 | 1 |
| MT5 | 16 | 0 |
| MT2 | 14 | 0 |
| MT8 | 11 | 0 |

### stability_primary_K10

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 16

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| 1.0 | 737 | 13 |
| 0.96 | 62 | 1 |
| 0.92 | 41 | 2 |
| 0.72 | 27 | 0 |
| 0.84 | 23 | 0 |
| 0.88 | 23 | 1 |
| 0.68 | 21 | 0 |
| 0.8 | 21 | 1 |
| 0.52 | 20 | 0 |
| 0.76 | 18 | 0 |
| 0.56 | 15 | 0 |
| 0.64 | 15 | 0 |
| 0.6 | 14 | 1 |
| 0.48 | 2 | 0 |
| 0.44 | 1 | 0 |
| 0.4 | 1 | 0 |

### mt_primary_K10_jsd

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 10

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT3 | 414 | 7 |
| MT1 | 216 | 4 |
| MT9 | 214 | 3 |
| MT10 | 67 | 0 |
| MT6 | 48 | 2 |
| MT4 | 23 | 1 |
| MT7 | 19 | 1 |
| MT5 | 15 | 1 |
| MT8 | 13 | 0 |
| MT2 | 12 | 0 |

### upf_pole_primary

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 1,021

| statistic | n | strict baseline (<= 0 d) |
|---|---|---|
| min | -216.46 | -95.77 |
| 25% | -18.36 | -22.77 |
| 50% | 41.86 | 7.41 |
| mean | 47.49 | 27.22 |
| 75% | 111.95 | 53.26 |
| max | 277.25 | 220.84 |

### mt_noabx_K2

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 2

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT1 | 665 | 9 |
| MT2 | 376 | 10 |

### pmax_noabx_K2

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 106

| statistic | n | strict baseline (<= 0 d) |
|---|---|---|
| min | 0.51 | 0.87 |
| 25% | 1.00 | 1.00 |
| 50% | 1.00 | 1.00 |
| mean | 0.99 | 0.98 |
| 75% | 1.00 | 1.00 |
| max | 1.00 | 1.00 |

### mt_noabx_K2_native

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 2

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT2 | 626 | 16 |
| MT1 | 415 | 3 |

### pmax_noabx_K2_native

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 58

| statistic | n | strict baseline (<= 0 d) |
|---|---|---|
| min | 0.51 | 1.00 |
| 25% | 1.00 | 1.00 |
| 50% | 1.00 | 1.00 |
| mean | 0.99 | 1.00 |
| 75% | 1.00 | 1.00 |
| max | 1.00 | 1.00 |

### mt_noabx_K2_multinomial

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 2

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT1 | 701 | 11 |
| MT2 | 340 | 8 |

### stability_noabx_K2

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 13

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| 1.0 | 907 | 15 |
| 0.96 | 23 | 0 |
| 0.84 | 18 | 0 |
| 0.92 | 17 | 1 |
| 0.88 | 14 | 1 |
| 0.72 | 10 | 0 |
| 0.52 | 9 | 0 |
| 0.76 | 8 | 0 |
| 0.68 | 8 | 0 |
| 0.8 | 7 | 0 |
| 0.56 | 7 | 0 |
| 0.64 | 7 | 1 |
| 0.6 | 6 | 1 |

### mt_noabx_K2_jsd

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 2

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT1 | 895 | 19 |
| MT2 | 146 | 0 |

### mt_noabx_K4

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 4

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT2 | 409 | 7 |
| MT1 | 322 | 8 |
| MT3 | 280 | 4 |
| MT4 | 30 | 0 |

### pmax_noabx_K4

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 165

| statistic | n | strict baseline (<= 0 d) |
|---|---|---|
| min | 0.51 | 0.55 |
| 25% | 1.00 | 1.00 |
| 50% | 1.00 | 1.00 |
| mean | 0.98 | 0.97 |
| 75% | 1.00 | 1.00 |
| max | 1.00 | 1.00 |

### mt_noabx_K4_native

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 4

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT1 | 586 | 15 |
| MT2 | 239 | 2 |
| MT3 | 186 | 2 |
| MT4 | 30 | 0 |

### pmax_noabx_K4_native

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 116

| statistic | n | strict baseline (<= 0 d) |
|---|---|---|
| min | 0.53 | 0.85 |
| 25% | 1.00 | 1.00 |
| 50% | 1.00 | 1.00 |
| mean | 0.99 | 0.99 |
| 75% | 1.00 | 1.00 |
| max | 1.00 | 1.00 |

### mt_noabx_K4_multinomial

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 4

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT2 | 419 | 8 |
| MT3 | 308 | 5 |
| MT1 | 285 | 6 |
| MT4 | 29 | 0 |

### stability_noabx_K4

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 15

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| 1.0 | 857 | 15 |
| 0.96 | 36 | 0 |
| 0.92 | 25 | 0 |
| 0.88 | 18 | 0 |
| 0.84 | 16 | 0 |
| 0.8 | 14 | 0 |
| 0.68 | 13 | 0 |
| 0.52 | 13 | 0 |
| 0.76 | 12 | 1 |
| 0.56 | 11 | 1 |
| 0.64 | 9 | 1 |
| 0.6 | 8 | 1 |
| 0.72 | 7 | 0 |
| 0.48 | 1 | 0 |
| 0.36 | 1 | 0 |

### mt_noabx_K4_jsd

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 4

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT2 | 650 | 14 |
| MT3 | 250 | 4 |
| MT4 | 87 | 0 |
| MT1 | 54 | 1 |

### mt_noabx_K8

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 8

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT4 | 372 | 6 |
| MT3 | 224 | 5 |
| MT1 | 203 | 1 |
| MT6 | 106 | 3 |
| MT2 | 63 | 3 |
| MT8 | 32 | 0 |
| MT5 | 31 | 1 |
| MT7 | 10 | 0 |

### pmax_noabx_K8

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 250

| statistic | n | strict baseline (<= 0 d) |
|---|---|---|
| min | 0.40 | 0.63 |
| 25% | 1.00 | 1.00 |
| 50% | 1.00 | 1.00 |
| mean | 0.97 | 0.95 |
| 75% | 1.00 | 1.00 |
| max | 1.00 | 1.00 |

### mt_noabx_K8_native

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 8

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT4 | 458 | 11 |
| MT1 | 167 | 0 |
| MT2 | 138 | 5 |
| MT3 | 111 | 0 |
| MT6 | 101 | 1 |
| MT5 | 36 | 2 |
| MT8 | 17 | 0 |
| MT7 | 13 | 0 |

### pmax_noabx_K8_native

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 228

| statistic | n | strict baseline (<= 0 d) |
|---|---|---|
| min | 0.39 | 0.86 |
| 25% | 1.00 | 1.00 |
| 50% | 1.00 | 1.00 |
| mean | 0.97 | 0.99 |
| 75% | 1.00 | 1.00 |
| max | 1.00 | 1.00 |

### mt_noabx_K8_multinomial

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 8

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT4 | 373 | 6 |
| MT1 | 212 | 1 |
| MT3 | 208 | 5 |
| MT6 | 120 | 3 |
| MT2 | 52 | 3 |
| MT5 | 33 | 1 |
| MT8 | 32 | 0 |
| MT7 | 11 | 0 |

### stability_noabx_K8

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 15

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| 1.0 | 808 | 12 |
| 0.96 | 48 | 0 |
| 0.92 | 27 | 1 |
| 0.84 | 22 | 0 |
| 0.8 | 21 | 0 |
| 0.88 | 20 | 1 |
| 0.76 | 17 | 1 |
| 0.68 | 13 | 0 |
| 0.64 | 13 | 2 |
| 0.52 | 13 | 0 |
| 0.56 | 10 | 0 |
| 0.6 | 10 | 0 |
| 0.72 | 10 | 1 |
| 0.48 | 8 | 1 |
| 0.4 | 1 | 0 |

### mt_noabx_K8_jsd

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 8

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT3 | 429 | 8 |
| MT1 | 236 | 6 |
| MT6 | 229 | 3 |
| MT8 | 74 | 0 |
| MT2 | 21 | 0 |
| MT4 | 21 | 0 |
| MT5 | 19 | 2 |
| MT7 | 12 | 0 |

### mt_noabx_K10

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 10

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT7 | 294 | 6 |
| MT6 | 275 | 6 |
| MT1 | 173 | 3 |
| MT2 | 124 | 0 |
| MT8 | 87 | 3 |
| MT10 | 29 | 0 |
| MT4 | 21 | 1 |
| MT3 | 15 | 0 |
| MT9 | 13 | 0 |
| MT5 | 10 | 0 |

### pmax_noabx_K10

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 267

| statistic | n | strict baseline (<= 0 d) |
|---|---|---|
| min | 0.43 | 0.67 |
| 25% | 1.00 | 0.82 |
| 50% | 1.00 | 1.00 |
| mean | 0.97 | 0.92 |
| 75% | 1.00 | 1.00 |
| max | 1.00 | 1.00 |

### mt_noabx_K10_native

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 10

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT6 | 579 | 16 |
| MT7 | 117 | 2 |
| MT2 | 114 | 0 |
| MT8 | 84 | 1 |
| MT1 | 78 | 0 |
| MT10 | 17 | 0 |
| MT3 | 16 | 0 |
| MT4 | 13 | 0 |
| MT9 | 12 | 0 |
| MT5 | 11 | 0 |

### pmax_noabx_K10_native

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 173

| statistic | n | strict baseline (<= 0 d) |
|---|---|---|
| min | 0.50 | 1.00 |
| 25% | 1.00 | 1.00 |
| 50% | 1.00 | 1.00 |
| mean | 0.98 | 1.00 |
| 75% | 1.00 | 1.00 |
| max | 1.00 | 1.00 |

### mt_noabx_K10_multinomial

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 10

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT7 | 299 | 6 |
| MT6 | 248 | 6 |
| MT1 | 175 | 3 |
| MT2 | 133 | 0 |
| MT8 | 98 | 3 |
| MT10 | 27 | 0 |
| MT4 | 21 | 1 |
| MT9 | 14 | 0 |
| MT5 | 13 | 0 |
| MT3 | 13 | 0 |

### stability_noabx_K10

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 16

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| 1.0 | 768 | 11 |
| 0.96 | 54 | 1 |
| 0.92 | 47 | 0 |
| 0.88 | 31 | 2 |
| 0.8 | 20 | 2 |
| 0.84 | 20 | 0 |
| 0.76 | 18 | 1 |
| 0.72 | 17 | 1 |
| 0.52 | 16 | 1 |
| 0.56 | 15 | 0 |
| 0.68 | 13 | 0 |
| 0.64 | 13 | 0 |
| 0.6 | 5 | 0 |
| 0.48 | 2 | 0 |
| 0.44 | 1 | 0 |
| 0.4 | 1 | 0 |

### mt_noabx_K10_jsd

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 10

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| MT2 | 381 | 5 |
| MT1 | 246 | 6 |
| MT8 | 216 | 3 |
| MT10 | 67 | 0 |
| MT6 | 45 | 2 |
| MT4 | 22 | 1 |
| MT7 | 19 | 1 |
| MT5 | 18 | 1 |
| MT9 | 15 | 0 |
| MT3 | 12 | 0 |

### upf_pole_noabx

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 1,010

| statistic | n | strict baseline (<= 0 d) |
|---|---|---|
| min | -217.20 | -97.91 |
| 25% | -23.84 | -27.73 |
| 50% | 36.28 | -0.52 |
| mean | 41.59 | 22.20 |
| 75% | 105.14 | 45.38 |
| max | 268.34 | 210.24 |

### upf_pole_jsd_noabx

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 818

| statistic | n | strict baseline (<= 0 d) |
|---|---|---|
| min | -0.13 | -0.02 |
| 25% | 0.01 | 0.00 |
| 50% | 0.06 | 0.06 |
| mean | 0.06 | 0.06 |
| 75% | 0.12 | 0.11 |
| max | 0.20 | 0.16 |

### tumap1

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 1,038

| statistic | n | strict baseline (<= 0 d) |
|---|---|---|
| min | -4.86 | -3.56 |
| 25% | -1.00 | -0.96 |
| 50% | 0.29 | -0.62 |
| mean | 0.88 | -0.04 |
| 75% | 3.50 | 0.03 |
| max | 5.91 | 4.83 |

### tumap2

non-missing: 1,041 of 1,041 (100.0%); within strict baseline (<= 0 d): 19 of 19; distinct values: 1,019

| statistic | n | strict baseline (<= 0 d) |
|---|---|---|
| min | -3.48 | -2.65 |
| 25% | -2.41 | -2.54 |
| 50% | -2.07 | -2.38 |
| mean | -1.31 | -1.59 |
| 75% | -0.23 | -2.17 |
| max | 4.44 | 3.74 |

### country

non-missing: 161 of 1,041 (15.5%); within strict baseline (<= 0 d): 0 of 19; distinct values: 3

| response | n | n strict baseline (<= 0 d) |
|---|---|---|
| UK | 94 | 0 |
| Netherlands | 55 | 0 |
| Spain | 12 | 0 |

---

## Variables with no data (0)


