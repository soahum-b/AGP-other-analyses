# Step 25 - diet-aligned resolution of the microbiotypes (UPF selects K; HEI projected afterwards)

UPF variable: `upf_pct_energy`; respondents with a value: 3,340; quartiles cut within FFQ protocol - cut-points (% energy): V4 (n = 2,066) 13.1 / 21.7 / 31.4; V5 (n = 977) 23.6 / 33.7 / 43.5; mexico-V5 (n = 297) 23.8 / 31.8 / 39.0. Rows passed to R (known collection year): 3,338. Selection rule: smallest K with Cramer's V >= 90% of the best (K > 1), on the selection half; seed 20261211.

## K selection (UPF Q1 vs Q4; selection half | validation half)
| K | Laplace | V (sel) | max OR | min OR | share polarised | p chi2 (sel) | p adjusted (sel) | V (val) | p chi2 (val) | chosen |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 7,864,205 | 0.000 | 1.00 | 1.00 | nan | 1 |  | 0.000 | 1 |  |
| 2 | 7,733,509 | 0.092 | 1.21 | 0.84 | 100% | 0.0076 | 0.006 | 0.155 | 9e-06 |  |
| 3 | 7,698,735 | 0.073 | 1.19 | 0.88 | 57% | 0.1 | 0.089 | 0.157 | 3.7e-05 |  |
| 4 | 7,660,487 | 0.117 | 1.29 | 0.76 | 69% | 0.0089 | 0.0051 | 0.187 | 2.5e-06 |  |
| 5 | 7,640,906 | 0.115 | 1.35 | 0.73 | 48% | 0.026 | 0.017 | 0.159 | 0.00033 |  |
| 6 | 7,622,523 | 0.126 | 1.39 | 0.69 | 32% | 0.02 | 0.0094 | 0.152 | 0.0019 |  |
| 7 | 7,611,692 | 0.128 | 1.39 | 0.64 | 28% | 0.03 | 0.016 | 0.156 | 0.0026 |  |
| 8 | 7,603,789 | 0.138 | 1.43 | 0.71 | 28% | 0.025 | 0.024 | 0.174 | 0.00077 |  |
| 9 | 7,594,078 | 0.153 | 1.65 | 0.65 | 18% | 0.011 | 0.012 | 0.175 | 0.0014 |  |
| 10 | 7,586,160 | 0.200 | 1.67 | 0.56 | 23% | 9.9e-05 | 2.5e-05 | 0.183 | 0.0011 | **yes** |

**K\* = 10** (best Cramer's V 0.200).

## Merge map at K* (all Q1+Q4 respondents; OR = odds of Q4 vs Q1 in the component relative to the rest)
| component | n cohort | n Q1 | n Q4 | OR Q4:Q1 (95% CI) | microbiotype |
|---|---|---|---|---|---|
| MT1 | 1,690 | 132 | 105 | 0.81 (0.62-1.07) | neutral |
| MT2 | 1,636 | 97 | 159 | 1.67 (1.27-2.18) | UPF-high |
| MT3 | 1,629 | 146 | 76 | 0.53 (0.40-0.71) | UPF-low |
| MT4 | 1,487 | 78 | 95 | 1.24 (0.91-1.69) | neutral |
| MT5 | 1,210 | 81 | 53 | 0.67 (0.47-0.96) | neutral |
| MT6 | 1,065 | 61 | 86 | 1.43 (1.02-2.01) | neutral |
| MT7 | 1,065 | 62 | 65 | 1.07 (0.74-1.53) | neutral |
| MT8 | 883 | 51 | 66 | 1.31 (0.90-1.92) | neutral |
| MT9 | 883 | 83 | 67 | 0.82 (0.59-1.15) | neutral |
| MT10 | 690 | 52 | 56 | 1.10 (0.74-1.61) | neutral |

Final microbiotypes (whole cohort): neutral 8,973, UPF-high 1,636, UPF-low 1,629.

## UPF quartile by final microbiotype (FFQ respondents, % of each quartile)
| UPF quartile | n | neutral | UPF-high | UPF-low |
|---|---|---|---|---|
| Q1 | 843 | 71.2 | 11.5 | 17.3 |
| Q2 | 835 | 72.5 | 12.0 | 15.6 |
| Q3 | 832 | 70.8 | 14.8 | 14.4 |
| Q4 | 828 | 71.6 | 19.2 | 9.2 |
chi-square p = 8.9e-08 (all respondents; circular by construction for Q1/Q4 - see the validation half); validation half, Q1 vs Q4 only: p = 2.12e-05.

## Low-K solutions: % of each UPF quartile falling in each DMM component (all respondents; from `resolve/crosstab_quartiles_by_component_all_K.csv`)
| K | component | n FFQ | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|---|---|
| 2 | MT1 | 1577 | 42.5 | 45.0 | 46.9 | 54.7 |
| 2 | MT2 | 1761 | 57.5 | 55.0 | 53.1 | 45.3 |
| 3 | MT1 | 1542 | 49.3 | 49.1 | 47.4 | 38.9 |
| 3 | MT2 | 1318 | 36.8 | 36.2 | 38.5 | 46.6 |
| 3 | MT3 | 478 | 13.9 | 14.7 | 14.2 | 14.5 |
| 4 | MT1 | 1320 | 45.1 | 41.4 | 40.5 | 31.0 |
| 4 | MT2 | 1009 | 26.5 | 30.4 | 28.1 | 36.0 |
| 4 | MT3 | 564 | 15.7 | 14.1 | 18.1 | 19.7 |
| 4 | MT4 | 445 | 12.8 | 14.0 | 13.2 | 13.3 |
| 5 | MT1 | 903 | 26.9 | 29.3 | 26.0 | 26.0 |
| 5 | MT2 | 874 | 30.4 | 27.2 | 26.9 | 20.2 |
| 5 | MT3 | 705 | 18.5 | 18.6 | 21.9 | 25.6 |
| 5 | MT4 | 444 | 12.7 | 11.6 | 13.1 | 15.8 |
| 5 | MT5 | 412 | 11.5 | 13.3 | 12.1 | 12.4 |

## HEI-2010 quartile by final microbiotype (independent check; HEI played no part above)
| HEI quartile | n | neutral | UPF-high | UPF-low |
|---|---|---|---|---|
| Q1 | 841 | 73.2 | 16.6 | 10.1 |
| Q2 | 830 | 69.8 | 15.7 | 14.6 |
| Q3 | 830 | 71.6 | 13.7 | 14.7 |
| Q4 | 837 | 71.4 | 11.4 | 17.2 |
chi-square p = 0.000243; Cramer's V = 0.0622.

- variables with data: 703; empty: 836

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-11-25-diet-aligned-microbiotypes/resolve
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-11-25-diet-aligned-microbiotypes/ffq_input.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-11-25-diet-aligned-microbiotypes/agp_metadata_cohort_microbiotype_final.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-11-25-diet-aligned-microbiotypes/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-11-25-diet-aligned-microbiotypes/commands.sh
