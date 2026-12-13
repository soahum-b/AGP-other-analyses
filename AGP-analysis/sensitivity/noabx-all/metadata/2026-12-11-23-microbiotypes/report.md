# Step 23 - microbiotypes (Dirichlet-multinomial mixtures on genus counts)

Input: step-21 genus counts, 15,478 samples; 268 of 3372 lineages with prevalence >= 10% kept, the rest pooled as `other`. DMM K = 1..10, K chosen by Laplace; seed 20261211; 50 bootstrap refits (80% subsamples).

## Model selection
| K | Laplace | BIC | AIC |
|---|---|---|---|
| 1 | 9,818,774 | 9,819,174 | 9,818,145 |
| 2 | 9,644,588 | 9,645,689 | 9,643,628 |
| 3 | 9,603,308 | 9,605,081 | 9,601,987 |
| 4 | 9,550,531 | 9,553,067 | 9,548,941 |
| 5 | 9,524,977 | 9,528,238 | 9,523,080 |
| 6 | 9,501,730 | 9,505,750 | 9,499,560 |
| 7 | 9,487,434 | 9,492,159 | 9,484,936 |
| 8 | 9,476,619 | 9,482,071 | 9,473,815 |
| 9 | 9,463,784 | 9,470,017 | 9,460,730 |
| 10 | 9,453,450 | 9,460,417 | 9,450,097 |

**Chosen K = 10** (minimum Laplace). Sizes: MT1 2,224, MT2 2,132, MT3 2,059, MT4 1,745, MT5 1,515, MT6 1,390, MT7 1,300, MT8 1,123, MT9 1,126, MT10 864. Intermediate samples (max posterior < 0.8): 946 (6.1%).

## Driver genera per microbiotype (observed mean abundance, log2 fold change of the fitted component vs the cohort mean; genera >= 0.5%)
| microbiotype | top genera |
|---|---|
| MT1 | g__Dysosmobacter (0.5%, log2FC +0.92), g__Phocaeicola_A (22.2%, log2FC +0.63), g__ (0.5%, log2FC +0.61), g__Bacteroides_H_857956 (19.0%, log2FC +0.49), g__Fusicatenibacter (0.6%, log2FC +0.31), g__Alistipes_A_871400 (4.1%, log2FC +0.29) |
| MT2 | g__Limivicinus (1.1%, log2FC +1.20), g__PeH17 (0.7%, log2FC +1.19), g__Faecousia (1.9%, log2FC +1.12), g__Dysosmobacter (0.6%, log2FC +1.06), g__Hominicoprocola (1.3%, log2FC +0.95), g__ (0.8%, log2FC +0.93) |
| MT3 | g__Enterocloster (0.6%, log2FC +1.44), g__Dorea_A (0.6%, log2FC +0.88), g__Phocaeicola_A (26.9%, log2FC +0.87), g__Anaerostipes (0.9%, log2FC +0.86), g__Fusicatenibacter (1.0%, log2FC +0.82), g__Mediterraneibacter_A_155507 (0.7%, log2FC +0.59) |
| MT4 | g__ (0.9%, log2FC +1.12), g__Dorea_A (0.9%, log2FC +1.02), g__Fusicatenibacter (1.0%, log2FC +0.84), g__Faecalibacterium (13.5%, log2FC +0.76), g__Agathobacter_164117 (6.4%, log2FC +0.75), g__Faecalibacillus (0.7%, log2FC +0.70) |
| MT5 | g__Anaerobutyricum (0.6%, log2FC +1.32), g__Romboutsia_B (0.7%, log2FC +1.28), g__Clostridium_T (0.8%, log2FC +1.13), g__Anaerostipes (0.7%, log2FC +0.80), g__Faecalibacillus (0.5%, log2FC +0.78), g__CAG-269 (1.6%, log2FC +0.75) |
| MT6 | g__Lawsonibacter (0.8%, log2FC +2.19), g__Enterocloster (0.7%, log2FC +1.92), g__Anaerobutyricum (0.8%, log2FC +1.57), g__Dysosmobacter (0.6%, log2FC +1.46), g__Dorea_A (0.9%, log2FC +1.34), g__Mediterraneibacter_A_155507 (1.3%, log2FC +1.23) |
| MT7 | g__Faecousia (1.9%, log2FC +1.20), g__Dysosmobacter (0.6%, log2FC +1.19), g__Limivicinus (0.8%, log2FC +0.77), g__PeH17 (0.9%, log2FC +0.77), g__Mediterraneibacter_A_155507 (1.1%, log2FC +0.74), g__Vescimonas (2.4%, log2FC +0.50) |
| MT8 | g__Veillonella_A (1.1%, log2FC +2.68), g__Streptococcus (1.4%, log2FC +2.60), g__Rothia (0.6%, log2FC +2.50), g__Neisseria_563205 (0.5%, log2FC +2.38), g__Enterococcus_H_360604 (0.7%, log2FC +2.04), g__Enterocloster (0.6%, log2FC +2.00) |
| MT9 | g__Prevotella (18.7%, log2FC +1.33), g__Limivicinus (1.0%, log2FC +1.18), g__Faecousia (1.7%, log2FC +1.00), g__Hominicoprocola (1.3%, log2FC +0.98), g__CAG-177 (0.5%, log2FC +0.96), g__Dysosmobacter (0.5%, log2FC +0.91) |
| MT10 | g__Prevotella (51.1%, log2FC +3.05), g__Hominicoprocola (0.6%, log2FC -0.02), g__Roseburia_A_166204 (0.8%, log2FC -0.14), g__Acetatifactor (0.8%, log2FC -0.15), g__Coprococcus_A_121497 (0.6%, log2FC -0.45), g__Lachnospira (1.0%, log2FC -0.47) |

## Cross-check: PAM on genus proportions (prediction strength on a seeded 2,000-sample subsample, 10 repeats)
| K | CH Bray | silhouette Bray | CH JSD | silhouette JSD | prediction strength JSD |
|---|---|---|---|---|---|
| 2 | 3,205 | 0.135 | 3,210 | 0.103 | 0.503 |
| 3 | 3,041 | 0.103 | 2,808 | 0.072 | 0.372 |
| 4 | 3,271 | 0.132 | 3,172 | 0.082 | 0.303 |
| 5 | 3,108 | 0.126 | 3,059 | 0.086 | 0.268 |
| 6 | 2,889 | 0.105 | 2,734 | 0.066 | 0.231 |
| 7 | 2,565 | 0.092 | 2,423 | 0.058 | 0.210 |
| 8 | 2,340 | 0.079 | 2,152 | 0.053 | 0.174 |
| 9 | 2,266 | 0.083 | 1,987 | 0.048 | nan |
| 10 | 2,069 | 0.071 | 1,880 | 0.043 | nan |

Agreement of PAM at K = 10 with the DMM assignment (ARI): Bray-Curtis 0.190, Jensen-Shannon 0.201.

## Stability: bootstrap ARI vs the full fit (n = 50): median 0.941, IQR 0.917-0.950, min 0.644

## Microbiotype composition by technical stratum (% of samples in the stratum)
| stratum | level | n | MT1 | MT2 | MT3 | MT4 | MT5 | MT6 | MT7 | MT8 | MT9 | MT10 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| year_bin | 2012-2013 | 1,406 | 15.6 | 10.4 | 11.6 | 10.7 | 10.2 | 15.3 | 12.1 | 8.0 | 3.8 | 2.3 |
| year_bin | 2014 | 1,299 | 20.1 | 15.4 | 11.4 | 9.8 | 5.9 | 12.7 | 10.2 | 6.2 | 6.3 | 2.0 |
| year_bin | 2015 | 1,763 | 12.2 | 13.7 | 10.2 | 13.7 | 10.3 | 11.2 | 9.6 | 8.7 | 8.2 | 2.3 |
| year_bin | 2016 | 2,446 | 12.3 | 15.0 | 11.1 | 10.6 | 11.5 | 8.4 | 8.8 | 7.9 | 9.3 | 5.2 |
| year_bin | 2017 | 2,788 | 15.5 | 16.3 | 14.3 | 10.3 | 8.7 | 8.8 | 6.6 | 6.5 | 5.4 | 7.7 |
| year_bin | 2018 | 2,257 | 11.4 | 16.4 | 11.6 | 11.6 | 12.3 | 5.7 | 8.2 | 7.9 | 8.6 | 6.3 |
| year_bin | 2019 | 1,343 | 11.8 | 12.6 | 12.6 | 15.9 | 12.9 | 7.4 | 6.9 | 7.7 | 7.1 | 5.1 |
| year_bin | 2020 | 1,207 | 16.9 | 6.5 | 27.0 | 9.4 | 7.0 | 6.6 | 6.9 | 7.5 | 4.1 | 8.1 |
| year_bin | 2021 | 652 | 19.8 | 10.4 | 18.4 | 7.4 | 5.2 | 4.9 | 7.7 | 3.7 | 10.6 | 12.0 |
| year_bin | 2022+ | 299 | 14.4 | 12.4 | 6.0 | 14.0 | 6.4 | 7.4 | 5.4 | 2.0 | 19.7 | 12.4 |
| year_bin | unknown | 18 | 27.8 | 0.0 | 22.2 | 5.6 | 5.6 | 5.6 | 11.1 | 5.6 | 11.1 | 5.6 |
| bloom_tertile | high | 5,159 | 14.7 | 11.6 | 12.7 | 5.8 | 19.6 | 7.5 | 8.3 | 11.5 | 5.7 | 2.5 |
| bloom_tertile | low | 5,168 | 16.6 | 11.8 | 16.3 | 15.6 | 3.6 | 8.1 | 6.0 | 4.2 | 7.9 | 9.8 |
| bloom_tertile | mid | 5,151 | 11.8 | 17.8 | 10.9 | 12.4 | 6.2 | 11.3 | 10.9 | 6.0 | 8.2 | 4.4 |
| depth_tertile | high | 5,158 | 14.4 | 16.5 | 11.3 | 13.7 | 3.8 | 9.9 | 10.6 | 4.0 | 8.6 | 7.1 |
| depth_tertile | low | 5,161 | 13.4 | 9.5 | 14.6 | 7.3 | 19.6 | 7.4 | 6.8 | 12.1 | 5.8 | 3.5 |
| depth_tertile | mid | 5,159 | 15.3 | 15.3 | 14.0 | 12.8 | 6.0 | 9.7 | 7.7 | 5.7 | 7.4 | 6.1 |

A microbiotype whose share swings strongly across year bins or bloom tertiles is suspect; the covariates stay in every later model regardless.

- variables with data: 686; empty: 836

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-11-23-microbiotypes/dmm
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-11-23-microbiotypes/agp_metadata_cohort_microbiotype.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-11-23-microbiotypes/microbiotype_by_covariate.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-11-23-microbiotypes/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-11-23-microbiotypes/commands.sh
