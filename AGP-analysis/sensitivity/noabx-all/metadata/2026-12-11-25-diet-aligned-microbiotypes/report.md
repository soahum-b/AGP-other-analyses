# Step 25 - diet-aligned resolution of the microbiotypes (UPF selects K; HEI projected afterwards)

UPF variable: `upf_pct_energy`; respondents with a value: 3,570; quartiles cut within FFQ protocol - cut-points (% energy): V4 (n = 2,248) 13.2 / 21.8 / 31.5; V5 (n = 1,022) 23.2 / 33.9 / 43.8; mexico-V5 (n = 300) 23.7 / 31.5 / 38.9. Rows passed to R (known collection year): 3,566. Selection rule: smallest K with Cramer's V >= 90% of the best (K > 1), on the selection half; seed 20261211.

## K selection (UPF Q1 vs Q4; selection half | validation half)
| K | Laplace | V (sel) | max OR | min OR | share polarised | p chi2 (sel) | p adjusted (sel) | V (val) | p chi2 (val) | chosen |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 9,818,774 | 0.000 | 1.00 | 1.00 | nan | 1 |  | 0.000 | 1 |  |
| 2 | 9,644,588 | 0.130 | 1.35 | 0.79 | 100% | 8.6e-05 | 2.4e-05 | 0.122 | 0.00028 |  |
| 3 | 9,603,308 | 0.134 | 1.36 | 0.76 | 85% | 0.00029 | 0.0001 | 0.115 | 0.0029 |  |
| 4 | 9,550,531 | 0.143 | 1.54 | 0.72 | 54% | 0.00035 | 0.00017 | 0.164 | 3e-05 |  |
| 5 | 9,524,977 | 0.160 | 1.79 | 0.64 | 41% | 0.00011 | 4.5e-05 | 0.176 | 1.8e-05 |  |
| 6 | 9,501,730 | 0.160 | 1.56 | 0.56 | 30% | 0.0003 | 0.00012 | 0.169 | 0.00013 |  |
| 7 | 9,487,434 | 0.144 | 1.60 | 0.56 | 24% | 0.0043 | 0.0014 | 0.190 | 1.7e-05 |  |
| 8 | 9,476,619 | 0.178 | 1.70 | 0.54 | 25% | 0.00016 | 4.4e-05 | 0.161 | 0.0019 | **yes** |
| 9 | 9,463,784 | 0.176 | 1.77 | 0.60 | 23% | 0.00047 | 0.00013 | 0.168 | 0.0017 |  |
| 10 | 9,453,450 | 0.192 | 1.74 | 0.52 | 28% | 0.00012 | 3.9e-05 | 0.208 | 1.6e-05 |  |

**K\* = 8** (best Cramer's V 0.192).

## Merge map at K* (all Q1+Q4 respondents; OR = odds of Q4 vs Q1 in the component relative to the rest)
| component | n cohort | n Q1 | n Q4 | OR Q4:Q1 (95% CI) | microbiotype |
|---|---|---|---|---|---|
| MT1 | 2,739 | 134 | 202 | 1.51 (1.19-1.92) | UPF-high |
| MT2 | 2,527 | 143 | 144 | 1.01 (0.79-1.30) | neutral |
| MT3 | 2,523 | 181 | 100 | 0.56 (0.43-0.72) | UPF-low |
| MT4 | 2,063 | 112 | 107 | 0.96 (0.73-1.27) | neutral |
| MT5 | 1,844 | 94 | 99 | 1.06 (0.79-1.42) | neutral |
| MT6 | 1,676 | 72 | 104 | 1.45 (1.06-1.98) | neutral |
| MT7 | 1,186 | 103 | 75 | 0.73 (0.54-1.00) | neutral |
| MT8 | 920 | 58 | 61 | 1.06 (0.73-1.53) | neutral |

Final microbiotypes (whole cohort): neutral 10,216, UPF-high 2,739, UPF-low 2,523.

## UPF quartile by final microbiotype (FFQ respondents, % of each quartile)
| UPF quartile | n | neutral | UPF-high | UPF-low |
|---|---|---|---|---|
| Q1 | 897 | 64.9 | 14.9 | 20.2 |
| Q2 | 896 | 68.1 | 15.2 | 16.7 |
| Q3 | 881 | 65.8 | 17.4 | 16.8 |
| Q4 | 892 | 66.1 | 22.6 | 11.2 |
chi-square p = 1.1e-07 (all respondents; circular by construction for Q1/Q4 - see the validation half); validation half, Q1 vs Q4 only: p = 0.000138.

## Low-K solutions: % of each UPF quartile falling in each DMM component (all respondents; from `resolve/crosstab_quartiles_by_component_all_K.csv`)
| K | component | n FFQ | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|---|---|
| 2 | MT1 | 2061 | 62.1 | 60.0 | 59.5 | 49.6 |
| 2 | MT2 | 1505 | 37.9 | 40.0 | 40.5 | 50.4 |
| 3 | MT1 | 1642 | 49.3 | 49.2 | 47.2 | 38.5 |
| 3 | MT2 | 1381 | 35.1 | 35.3 | 37.6 | 47.0 |
| 3 | MT3 | 543 | 15.6 | 15.5 | 15.2 | 14.6 |
| 4 | MT1 | 1409 | 44.1 | 42.4 | 40.4 | 31.1 |
| 4 | MT2 | 1082 | 27.2 | 28.7 | 29.1 | 36.4 |
| 4 | MT3 | 598 | 15.7 | 14.5 | 17.3 | 19.6 |
| 4 | MT4 | 477 | 12.9 | 14.4 | 13.3 | 12.9 |
| 5 | MT1 | 961 | 24.3 | 25.8 | 25.9 | 31.8 |
| 5 | MT2 | 999 | 32.9 | 29.9 | 28.9 | 20.3 |
| 5 | MT3 | 631 | 17.6 | 17.6 | 17.4 | 18.2 |
| 5 | MT4 | 524 | 12.9 | 13.1 | 14.8 | 18.0 |
| 5 | MT5 | 451 | 12.3 | 13.6 | 13.1 | 11.7 |

## HEI-2010 quartile by final microbiotype (independent check; HEI played no part above)
| HEI quartile | n | neutral | UPF-high | UPF-low |
|---|---|---|---|---|
| Q1 | 970 | 65.8 | 20.3 | 13.9 |
| Q2 | 706 | 65.3 | 18.1 | 16.6 |
| Q3 | 921 | 68.0 | 15.9 | 16.2 |
| Q4 | 969 | 65.7 | 15.9 | 18.4 |
chi-square p = 0.0303; Cramer's V = 0.0442.

- variables with data: 703; empty: 836

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-11-25-diet-aligned-microbiotypes/resolve
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-11-25-diet-aligned-microbiotypes/ffq_input.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-11-25-diet-aligned-microbiotypes/agp_metadata_cohort_microbiotype_final.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-11-25-diet-aligned-microbiotypes/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-11-25-diet-aligned-microbiotypes/commands.sh
