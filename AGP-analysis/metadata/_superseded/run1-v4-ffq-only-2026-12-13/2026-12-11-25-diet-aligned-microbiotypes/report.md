# Step 25 - diet-aligned resolution of the microbiotypes (UPF selects K; HEI projected afterwards)

UPF variable: `upf_pct_energy`; respondents with a value: 1,508; quartile cut-points 12.6 / 21.2 / 30.7 % energy. Rows passed to R (known collection year): 1,508. Selection rule: smallest K with Cramer's V >= 90% of the best (K > 1), on the selection half; seed 20261211.

## K selection (UPF Q1 vs Q4; selection half | validation half)
| K | Laplace | V (sel) | max OR | min OR | share polarised | p chi2 (sel) | p adjusted (sel) | V (val) | p chi2 (val) | chosen |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 5,971,175 | 0.000 | 1.00 | 1.00 | nan | 1 |  | 0.000 | 1 |  |
| 2 | 5,874,216 | 0.092 | 1.22 | 0.84 | 100% | 0.075 | 0.072 | 0.019 | 0.72 |  |
| 3 | 5,847,688 | 0.127 | 1.43 | 0.77 | 60% | 0.048 | 0.058 | 0.043 | 0.71 |  |
| 4 | 5,818,991 | 0.150 | 1.68 | 0.70 | 46% | 0.037 | 0.05 | 0.118 | 0.15 |  |
| 5 | 5,804,569 | 0.127 | 1.48 | 0.76 | 46% | 0.19 | 0.24 | 0.070 | 0.76 |  |
| 6 | 5,791,181 | 0.132 | 1.58 | 0.70 | 29% | 0.25 | 0.33 | 0.133 | 0.24 |  |
| 7 | 5,783,332 | 0.130 | 1.70 | 0.80 | 29% | 0.38 | 0.52 | 0.156 | 0.16 |  |
| 8 | 5,776,412 | 0.142 | 1.76 | 0.62 | 24% | 0.37 | 0.38 | 0.160 | 0.21 |  |
| 9 | 5,769,931 | 0.174 | 1.87 | 0.61 | 24% | 0.18 | 0.17 | 0.141 | 0.48 |  |
| 10 | 5,764,870 | 0.236 | 1.95 | 0.56 | 21% | 0.013 | 0.0055 | 0.153 | 0.45 | **yes** |

**K\* = 10** (best Cramer's V 0.236).

## Merge map at K* (all Q1+Q4 respondents; OR = odds of Q4 vs Q1 in the component relative to the rest)
| component | n cohort | n Q1 | n Q4 | OR Q4:Q1 (95% CI) | microbiotype |
|---|---|---|---|---|---|
| MT1 | 1,276 | 53 | 39 | 0.75 (0.49-1.16) | neutral |
| MT2 | 1,252 | 73 | 47 | 0.66 (0.44-0.97) | UPF-low |
| MT3 | 1,167 | 38 | 47 | 1.25 (0.80-1.96) | neutral |
| MT4 | 1,096 | 42 | 43 | 1.04 (0.67-1.62) | neutral |
| MT5 | 922 | 42 | 33 | 0.80 (0.50-1.29) | neutral |
| MT6 | 821 | 33 | 47 | 1.44 (0.91-2.29) | neutral |
| MT7 | 794 | 32 | 35 | 1.11 (0.68-1.82) | neutral |
| MT8 | 699 | 26 | 35 | 1.36 (0.81-2.30) | neutral |
| MT9 | 605 | 25 | 33 | 1.33 (0.78-2.28) | neutral |
| MT10 | 495 | 17 | 16 | 0.96 (0.48-1.91) | neutral |

Final microbiotypes (whole cohort): neutral 7,875, UPF-low 1,252.

## UPF quartile by final microbiotype (FFQ respondents, % of each quartile)
| UPF quartile | n | neutral | UPF-low |
|---|---|---|---|
| Q1 | 381 | 80.8 | 19.2 |
| Q2 | 374 | 80.7 | 19.3 |
| Q3 | 378 | 82.5 | 17.5 |
| Q4 | 375 | 87.5 | 12.5 |
chi-square p = 0.048 (all respondents; circular by construction for Q1/Q4 - see the validation half); validation half, Q1 vs Q4 only: p = 0.161.

## Low-K solutions: % of each UPF quartile falling in each DMM component (all respondents; from `resolve/crosstab_quartiles_by_component_all_K.csv`)
| K | component | n FFQ | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|---|---|
| 2 | MT1 | 843 | 56.4 | 62.3 | 54.0 | 50.9 |
| 2 | MT2 | 665 | 43.6 | 37.7 | 46.0 | 49.1 |
| 3 | MT1 | 754 | 52.0 | 54.5 | 48.9 | 44.5 |
| 3 | MT2 | 570 | 36.5 | 32.1 | 39.9 | 42.7 |
| 3 | MT3 | 184 | 11.5 | 13.4 | 11.1 | 12.8 |
| 4 | MT1 | 580 | 42.5 | 41.7 | 37.3 | 32.3 |
| 4 | MT2 | 443 | 28.6 | 29.9 | 30.4 | 28.5 |
| 4 | MT3 | 317 | 19.2 | 15.8 | 22.2 | 26.9 |
| 4 | MT4 | 168 | 9.7 | 12.6 | 10.1 | 12.3 |
| 5 | MT1 | 403 | 26.2 | 28.3 | 27.2 | 25.1 |
| 5 | MT2 | 434 | 31.2 | 31.6 | 27.0 | 25.3 |
| 5 | MT3 | 261 | 16.0 | 12.0 | 19.0 | 22.1 |
| 5 | MT4 | 258 | 17.3 | 16.6 | 17.2 | 17.3 |
| 5 | MT5 | 152 | 9.2 | 11.5 | 9.5 | 10.1 |

## HEI-2010 quartile by final microbiotype (independent check; HEI played no part above)
| HEI quartile | n | neutral | UPF-low |
|---|---|---|---|
| Q1 | 379 | 85.0 | 15.0 |
| Q2 | 375 | 84.3 | 15.7 |
| Q3 | 373 | 84.2 | 15.8 |
| Q4 | 381 | 78.2 | 21.8 |
chi-square p = 0.0469; Cramer's V = 0.0726.

- variables with data: 692; empty: 844

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-25-diet-aligned-microbiotypes/resolve
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-25-diet-aligned-microbiotypes/ffq_input.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-25-diet-aligned-microbiotypes/agp_metadata_cohort_microbiotype_final.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-25-diet-aligned-microbiotypes/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-25-diet-aligned-microbiotypes/commands.sh
