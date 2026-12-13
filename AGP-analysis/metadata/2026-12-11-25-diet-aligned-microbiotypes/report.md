# Step 25 - diet-aligned resolution of the microbiotypes (UPF selects K; HEI projected afterwards)

UPF variable: `upf_pct_energy`; respondents with a value: 2,455; quartiles cut within FFQ protocol - cut-points (% energy): V4 (n = 1,583) 12.8 / 21.3 / 30.7; V5 (n = 687) 23.1 / 33.5 / 42.5; mexico-V5 (n = 185) 23.3 / 30.9 / 38.9. Rows passed to R (known collection year): 2,455. Selection rule: smallest K with Cramer's V >= 90% of the best (K > 1), on the selection half; seed 20261211.

## K selection (UPF Q1 vs Q4; selection half | validation half)
| K | Laplace | V (sel) | max OR | min OR | share polarised | p chi2 (sel) | p adjusted (sel) | V (val) | p chi2 (val) | chosen |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 5,969,745 | 0.000 | 1.00 | 1.00 | nan | 1 |  | 0.000 | 1 |  |
| 2 | 5,873,079 | 0.133 | 1.30 | 0.76 | 100% | 0.00087 | 0.0008 | 0.056 | 0.17 |  |
| 3 | 5,846,326 | 0.120 | 1.27 | 0.76 | 87% | 0.011 | 0.0058 | 0.028 | 0.79 |  |
| 4 | 5,817,608 | 0.147 | 1.32 | 0.67 | 57% | 0.0036 | 0.005 | 0.082 | 0.25 |  |
| 5 | 5,803,235 | 0.139 | 1.35 | 0.72 | 52% | 0.017 | 0.04 | 0.096 | 0.24 |  |
| 6 | 5,789,753 | 0.136 | 1.39 | 0.61 | 40% | 0.041 | 0.044 | 0.081 | 0.56 |  |
| 7 | 5,781,896 | 0.137 | 1.36 | 0.64 | 37% | 0.069 | 0.052 | 0.087 | 0.59 |  |
| 8 | 5,775,699 | 0.153 | 1.67 | 0.65 | 32% | 0.041 | 0.067 | 0.118 | 0.29 |  |
| 9 | 5,768,382 | 0.171 | 1.40 | 0.54 | 21% | 0.02 | 0.024 | 0.089 | 0.78 |  |
| 10 | 5,763,488 | 0.218 | 1.90 | 0.47 | 24% | 0.00052 | 0.0011 | 0.120 | 0.46 | **yes** |

**K\* = 10** (best Cramer's V 0.218).

## Merge map at K* (all Q1+Q4 respondents; OR = odds of Q4 vs Q1 in the component relative to the rest)
| component | n cohort | n Q1 | n Q4 | OR Q4:Q1 (95% CI) | microbiotype |
|---|---|---|---|---|---|
| MT1 | 1,265 | 93 | 81 | 0.88 (0.64-1.21) | neutral |
| MT2 | 1,263 | 97 | 64 | 0.67 (0.48-0.93) | neutral |
| MT3 | 1,168 | 69 | 102 | 1.49 (1.07-2.06) | neutral |
| MT4 | 1,098 | 57 | 77 | 1.36 (0.95-1.95) | neutral |
| MT5 | 916 | 62 | 42 | 0.69 (0.46-1.03) | neutral |
| MT6 | 823 | 54 | 75 | 1.40 (0.97-2.01) | neutral |
| MT7 | 792 | 42 | 41 | 0.98 (0.63-1.53) | neutral |
| MT8 | 703 | 66 | 52 | 0.80 (0.54-1.16) | neutral |
| MT9 | 604 | 39 | 42 | 1.08 (0.69-1.70) | neutral |
| MT10 | 495 | 38 | 36 | 0.96 (0.60-1.52) | neutral |

Final microbiotypes (whole cohort): neutral 9,127.

## UPF quartile by final microbiotype (FFQ respondents, % of each quartile)
| UPF quartile | n | neutral |
|---|---|---|
| Q1 | 617 | 100.0 |
| Q2 | 616 | 100.0 |
| Q3 | 610 | 100.0 |
| Q4 | 612 | 100.0 |
chi-square p = 1 (all respondents; circular by construction for Q1/Q4 - see the validation half); validation half, Q1 vs Q4 only: p = NA.

## Low-K solutions: % of each UPF quartile falling in each DMM component (all respondents; from `resolve/crosstab_quartiles_by_component_all_K.csv`)
| K | component | n FFQ | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|---|---|
| 2 | MT1 | 1163 | 44.4 | 44.5 | 46.7 | 53.9 |
| 2 | MT2 | 1292 | 55.6 | 55.5 | 53.3 | 46.1 |
| 3 | MT1 | 1150 | 48.8 | 48.9 | 47.5 | 42.2 |
| 3 | MT2 | 964 | 37.6 | 35.9 | 39.5 | 44.1 |
| 3 | MT3 | 341 | 13.6 | 15.3 | 13.0 | 13.7 |
| 4 | MT1 | 875 | 39.4 | 37.8 | 36.1 | 29.2 |
| 4 | MT2 | 763 | 28.8 | 29.7 | 31.6 | 34.2 |
| 4 | MT3 | 496 | 19.0 | 17.7 | 20.0 | 24.2 |
| 4 | MT4 | 321 | 12.8 | 14.8 | 12.3 | 12.4 |
| 5 | MT1 | 683 | 25.8 | 28.6 | 27.7 | 29.2 |
| 5 | MT2 | 617 | 27.2 | 27.4 | 25.1 | 20.8 |
| 5 | MT3 | 440 | 16.5 | 14.8 | 18.9 | 21.6 |
| 5 | MT4 | 417 | 18.0 | 15.6 | 16.9 | 17.5 |
| 5 | MT5 | 298 | 12.5 | 13.6 | 11.5 | 10.9 |

## HEI-2010 quartile by final microbiotype (independent check; HEI played no part above)
| HEI quartile | n | neutral |
|---|---|---|
| Q1 | 615 | 100.0 |
| Q2 | 613 | 100.0 |
| Q3 | 610 | 100.0 |
| Q4 | 617 | 100.0 |
chi-square p = NA; Cramer's V = NA.

- variables with data: 699; empty: 844

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-25-diet-aligned-microbiotypes/resolve
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-25-diet-aligned-microbiotypes/ffq_input.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-25-diet-aligned-microbiotypes/agp_metadata_cohort_microbiotype_final.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-25-diet-aligned-microbiotypes/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-25-diet-aligned-microbiotypes/commands.sh
