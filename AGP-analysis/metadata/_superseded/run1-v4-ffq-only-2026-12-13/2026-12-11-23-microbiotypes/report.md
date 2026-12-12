# Step 23 - microbiotypes (Dirichlet-multinomial mixtures on genus counts)

Input: step-21 genus counts, 9,127 samples; 276 of 3002 lineages with prevalence >= 10% kept, the rest pooled as `other`. DMM K = 1..10, K chosen by Laplace; seed 20261211; 50 bootstrap refits (80% subsamples).

## Model selection
| K | Laplace | BIC | AIC |
|---|---|---|---|
| 1 | 5,971,175 | 5,971,586 | 5,970,600 |
| 2 | 5,874,216 | 5,875,328 | 5,873,353 |
| 3 | 5,847,688 | 5,849,513 | 5,846,548 |
| 4 | 5,818,991 | 5,821,564 | 5,817,610 |
| 5 | 5,804,569 | 5,807,908 | 5,802,964 |
| 6 | 5,791,181 | 5,795,290 | 5,789,356 |
| 7 | 5,783,332 | 5,788,209 | 5,781,286 |
| 8 | 5,776,412 | 5,782,055 | 5,774,142 |
| 9 | 5,769,931 | 5,776,307 | 5,767,405 |
| 10 | 5,764,870 | 5,772,004 | 5,762,112 |

**Chosen K = 10** (minimum Laplace). Sizes: MT1 1,276, MT2 1,252, MT3 1,167, MT4 1,096, MT5 922, MT6 821, MT7 794, MT8 699, MT9 605, MT10 495. Intermediate samples (max posterior < 0.8): 525 (5.8%).

## Driver genera per microbiotype (observed mean abundance, log2 fold change of the fitted component vs the cohort mean; genera >= 0.5%)
| microbiotype | top genera |
|---|---|
| MT1 | g__Dysosmobacter (0.5%, log2FC +0.88), g__Phocaeicola_A (21.7%, log2FC +0.62), g__ (0.5%, log2FC +0.61), g__Bacteroides_H_857956 (18.1%, log2FC +0.47), g__Fusicatenibacter (0.6%, log2FC +0.31), g__Alistipes_A_871400 (4.1%, log2FC +0.31) |
| MT2 | g__PeH17 (0.8%, log2FC +1.23), g__Limivicinus (1.3%, log2FC +1.19), g__Faecousia (2.1%, log2FC +1.10), g__Dysosmobacter (0.6%, log2FC +0.97), g__Hominicoprocola (1.4%, log2FC +0.90), g__Vescimonas (2.5%, log2FC +0.88) |
| MT3 | g__Enterocloster (0.5%, log2FC +1.53), g__Anaerostipes (0.9%, log2FC +0.91), g__Phocaeicola_A (26.8%, log2FC +0.88), g__Dorea_A (0.6%, log2FC +0.88), g__Fusicatenibacter (0.9%, log2FC +0.84), g__Mediterraneibacter_A_155507 (0.6%, log2FC +0.60) |
| MT4 | g__ (0.9%, log2FC +1.08), g__Dorea_A (0.9%, log2FC +1.06), g__Fusicatenibacter (1.0%, log2FC +0.85), g__Agathobacter_164117 (6.4%, log2FC +0.78), g__Faecalibacillus (0.7%, log2FC +0.76), g__Faecalibacterium (13.4%, log2FC +0.71) |
| MT5 | g__Romboutsia_B (0.6%, log2FC +1.25), g__Clostridium_T (0.7%, log2FC +1.11), g__CAG-302 (0.6%, log2FC +0.98), g__Anaerostipes (0.6%, log2FC +0.81), g__Limivicinus (0.6%, log2FC +0.78), g__CAG-269 (1.7%, log2FC +0.72) |
| MT6 | g__Dysosmobacter (0.6%, log2FC +1.18), g__Faecousia (1.9%, log2FC +1.06), g__Mediterraneibacter_A_155507 (1.0%, log2FC +0.71), g__ (0.5%, log2FC +0.67), g__PeH17 (0.9%, log2FC +0.60), g__Limivicinus (0.7%, log2FC +0.59) |
| MT7 | g__Lawsonibacter (0.7%, log2FC +2.17), g__Enterocloster (0.7%, log2FC +2.02), g__Anaerobutyricum (0.8%, log2FC +1.57), g__Dysosmobacter (0.6%, log2FC +1.39), g__Dorea_A (0.9%, log2FC +1.34), g__Mediterraneibacter_A_155507 (1.3%, log2FC +1.26) |
| MT8 | g__Prevotella (21.6%, log2FC +1.56), g__Limivicinus (1.0%, log2FC +1.02), g__Dysosmobacter (0.5%, log2FC +0.89), g__Hominicoprocola (1.3%, log2FC +0.86), g__Faecousia (1.6%, log2FC +0.86), g__ (0.7%, log2FC +0.73) |
| MT9 | g__Streptococcus (0.9%, log2FC +2.61), g__Veillonella_A (0.8%, log2FC +2.59), g__Rothia (0.6%, log2FC +2.09), g__Enterococcus_H_360604 (0.7%, log2FC +1.78), g__Haemophilus_D_735815 (0.7%, log2FC +1.71), g__Anaerobutyricum (0.7%, log2FC +1.71) |
| MT10 | g__Prevotella (51.1%, log2FC +2.99), g__Hominicoprocola (0.6%, log2FC -0.08), g__Roseburia_A_166204 (0.7%, log2FC -0.18), g__Acetatifactor (0.8%, log2FC -0.19), g__Lachnospira (1.0%, log2FC -0.30), g__Coprococcus_A_121497 (0.7%, log2FC -0.37) |

## Cross-check: PAM on genus proportions (prediction strength on a seeded 2,000-sample subsample, 10 repeats)
| K | CH Bray | silhouette Bray | CH JSD | silhouette JSD | prediction strength JSD |
|---|---|---|---|---|---|
| 2 | 1,910 | 0.137 | 2,021 | 0.129 | 0.501 |
| 3 | 1,898 | 0.111 | 1,762 | 0.074 | 0.399 |
| 4 | 1,937 | 0.124 | 1,786 | 0.074 | 0.341 |
| 5 | 1,696 | 0.097 | 1,765 | 0.083 | 0.287 |
| 6 | 1,699 | 0.099 | 1,543 | 0.055 | 0.233 |
| 7 | 1,522 | 0.090 | 1,372 | 0.052 | 0.206 |
| 8 | 1,360 | 0.079 | 1,282 | 0.042 | 0.192 |
| 9 | 1,302 | 0.079 | 1,201 | 0.044 | nan |
| 10 | 1,205 | 0.067 | 1,155 | 0.046 | nan |

Agreement of PAM at K = 10 with the DMM assignment (ARI): Bray-Curtis 0.166, Jensen-Shannon 0.193.

## Stability: bootstrap ARI vs the full fit (n = 50): median 0.873, IQR 0.837-0.905, min 0.657

## Microbiotype composition by technical stratum (% of samples in the stratum)
| stratum | level | n | MT1 | MT2 | MT3 | MT4 | MT5 | MT6 | MT7 | MT8 | MT9 | MT10 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| year_bin | 2012-2013 | 815 | 13.0 | 10.8 | 11.3 | 11.3 | 10.6 | 14.1 | 14.5 | 4.8 | 7.0 | 2.7 |
| year_bin | 2014 | 741 | 20.5 | 13.4 | 10.7 | 9.4 | 6.3 | 12.8 | 12.7 | 6.6 | 5.1 | 2.4 |
| year_bin | 2015 | 1,132 | 11.1 | 16.2 | 9.8 | 13.9 | 10.0 | 9.5 | 10.9 | 8.2 | 8.4 | 2.0 |
| year_bin | 2016 | 1,477 | 12.4 | 17.3 | 10.5 | 11.2 | 12.9 | 8.2 | 7.4 | 8.5 | 6.2 | 5.4 |
| year_bin | 2017 | 1,388 | 14.8 | 12.9 | 13.3 | 10.7 | 9.3 | 8.0 | 10.4 | 6.0 | 6.8 | 7.6 |
| year_bin | 2018 | 1,420 | 11.9 | 15.9 | 11.9 | 12.3 | 12.5 | 7.7 | 5.4 | 8.8 | 7.6 | 6.1 |
| year_bin | 2019 | 843 | 11.6 | 12.7 | 12.9 | 16.6 | 12.3 | 7.0 | 6.8 | 7.9 | 7.5 | 4.6 |
| year_bin | 2020 | 699 | 18.5 | 6.4 | 25.6 | 11.6 | 6.0 | 8.0 | 5.6 | 4.1 | 6.3 | 7.9 |
| year_bin | 2021 | 418 | 19.9 | 9.8 | 17.2 | 7.9 | 5.3 | 8.9 | 5.0 | 11.5 | 2.9 | 11.7 |
| year_bin | 2022+ | 191 | 12.6 | 15.2 | 8.4 | 17.8 | 5.8 | 5.2 | 5.8 | 19.9 | 1.0 | 8.4 |
| year_bin | unknown | 3 | 0.0 | 0.0 | 0.0 | 0.0 | 33.3 | 0.0 | 0.0 | 66.7 | 0.0 | 0.0 |
| bloom_tertile | high | 3,042 | 13.9 | 11.7 | 13.6 | 5.6 | 19.9 | 9.0 | 7.1 | 5.9 | 10.7 | 2.6 |
| bloom_tertile | low | 3,058 | 15.9 | 10.7 | 15.6 | 17.0 | 3.7 | 6.6 | 9.2 | 8.6 | 3.6 | 9.1 |
| bloom_tertile | mid | 3,027 | 12.1 | 18.9 | 9.2 | 13.4 | 6.7 | 11.3 | 9.8 | 8.4 | 5.6 | 4.6 |
| depth_tertile | high | 3,042 | 13.4 | 17.4 | 10.1 | 15.0 | 4.1 | 10.3 | 9.8 | 9.6 | 3.6 | 6.8 |
| depth_tertile | low | 3,043 | 13.6 | 8.9 | 14.7 | 7.5 | 20.2 | 8.0 | 6.5 | 6.0 | 11.0 | 3.6 |
| depth_tertile | mid | 3,042 | 14.9 | 14.9 | 13.6 | 13.5 | 6.0 | 8.8 | 9.8 | 7.4 | 5.3 | 5.9 |

A microbiotype whose share swings strongly across year bins or bloom tertiles is suspect; the covariates stay in every later model regardless.

- variables with data: 677; empty: 844

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-23-microbiotypes/dmm
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-23-microbiotypes/agp_metadata_cohort_microbiotype.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-23-microbiotypes/microbiotype_by_covariate.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-23-microbiotypes/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-23-microbiotypes/commands.sh
