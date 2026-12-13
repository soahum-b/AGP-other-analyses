# Step 23 - microbiotypes (Dirichlet-multinomial mixtures on genus counts)

Input: step-21 genus counts, 12,238 samples; 272 of 3187 lineages with prevalence >= 10% kept, the rest pooled as `other`. DMM K = 1..10, K chosen by Laplace; seed 20261211; 50 bootstrap refits (80% subsamples).

## Model selection
| K | Laplace | BIC | AIC |
|---|---|---|---|
| 1 | 7,864,205 | 7,864,611 | 7,863,600 |
| 2 | 7,733,509 | 7,734,600 | 7,732,573 |
| 3 | 7,698,735 | 7,700,535 | 7,697,492 |
| 4 | 7,660,487 | 7,663,061 | 7,659,002 |
| 5 | 7,640,906 | 7,644,218 | 7,639,144 |
| 6 | 7,622,523 | 7,626,590 | 7,620,501 |
| 7 | 7,611,692 | 7,616,501 | 7,609,397 |
| 8 | 7,603,789 | 7,609,305 | 7,601,185 |
| 9 | 7,594,078 | 7,600,375 | 7,591,240 |
| 10 | 7,586,160 | 7,593,197 | 7,583,046 |

**Chosen K = 10** (minimum Laplace). Sizes: MT1 1,690, MT2 1,636, MT3 1,629, MT4 1,487, MT5 1,210, MT6 1,065, MT7 1,065, MT8 883, MT9 883, MT10 690. Intermediate samples (max posterior < 0.8): 756 (6.2%).

## Driver genera per microbiotype (observed mean abundance, log2 fold change of the fitted component vs the cohort mean; genera >= 0.5%)
| microbiotype | top genera |
|---|---|
| MT1 | g__Dysosmobacter (0.5%, log2FC +0.89), g__Phocaeicola_A (22.0%, log2FC +0.61), g__ (0.5%, log2FC +0.60), g__Bacteroides_H_857956 (18.8%, log2FC +0.48), g__Alistipes_A_871400 (4.4%, log2FC +0.36), g__Fusicatenibacter (0.5%, log2FC +0.28) |
| MT2 | g__Enterocloster (0.5%, log2FC +1.44), g__Phocaeicola_A (26.9%, log2FC +0.87), g__Anaerostipes (0.8%, log2FC +0.86), g__Dorea_A (0.6%, log2FC +0.86), g__Fusicatenibacter (0.9%, log2FC +0.83), g__Mediterraneibacter_A_155507 (0.6%, log2FC +0.58) |
| MT3 | g__PeH17 (0.7%, log2FC +1.29), g__Limivicinus (1.2%, log2FC +1.23), g__Faecousia (2.0%, log2FC +1.16), g__Dysosmobacter (0.6%, log2FC +0.98), g__Hominicoprocola (1.4%, log2FC +0.95), g__Vescimonas (2.5%, log2FC +0.94) |
| MT4 | g__ (0.9%, log2FC +1.12), g__Dorea_A (0.9%, log2FC +1.05), g__Fusicatenibacter (1.0%, log2FC +0.88), g__Agathobacter_164117 (6.4%, log2FC +0.78), g__Faecalibacterium (13.8%, log2FC +0.78), g__Faecalibacillus (0.7%, log2FC +0.77) |
| MT5 | g__Romboutsia_B (0.7%, log2FC +1.29), g__Anaerobutyricum (0.5%, log2FC +1.29), g__Clostridium_T (0.8%, log2FC +1.14), g__Enterococcus_H_360604 (0.5%, log2FC +0.97), g__CAG-302 (0.6%, log2FC +0.94), g__Limivicinus (0.5%, log2FC +0.84) |
| MT6 | g__Dysosmobacter (0.6%, log2FC +1.20), g__Faecousia (1.9%, log2FC +1.14), g__Mediterraneibacter_A_155507 (1.1%, log2FC +0.77), g__ (0.5%, log2FC +0.75), g__Limivicinus (0.8%, log2FC +0.72), g__PeH17 (0.9%, log2FC +0.68) |
| MT7 | g__Lawsonibacter (0.8%, log2FC +2.24), g__Enterocloster (0.7%, log2FC +1.97), g__Dysosmobacter (0.6%, log2FC +1.52), g__Anaerobutyricum (0.8%, log2FC +1.51), g__Dorea_A (0.9%, log2FC +1.33), g__Mediterraneibacter_A_155507 (1.3%, log2FC +1.28) |
| MT8 | g__Veillonella_A (0.8%, log2FC +2.58), g__Streptococcus (1.2%, log2FC +2.49), g__Enterocloster (0.5%, log2FC +1.97), g__Enterococcus_H_360604 (0.8%, log2FC +1.86), g__Haemophilus_D_735815 (0.7%, log2FC +1.69), g__Anaerobutyricum (0.6%, log2FC +1.69) |
| MT9 | g__Prevotella (21.0%, log2FC +1.52), g__Limivicinus (1.0%, log2FC +1.05), g__Hominicoprocola (1.3%, log2FC +0.91), g__Faecousia (1.6%, log2FC +0.90), g__Dysosmobacter (0.5%, log2FC +0.88), g__ (0.7%, log2FC +0.79) |
| MT10 | g__Prevotella (50.7%, log2FC +2.98), g__Hominicoprocola (0.6%, log2FC -0.04), g__Acetatifactor (0.8%, log2FC -0.08), g__Roseburia_A_166204 (0.8%, log2FC -0.12), g__Lachnospira (1.0%, log2FC -0.31), g__Coprococcus_A_121497 (0.6%, log2FC -0.44) |

## Cross-check: PAM on genus proportions (prediction strength on a seeded 2,000-sample subsample, 10 repeats)
| K | CH Bray | silhouette Bray | CH JSD | silhouette JSD | prediction strength JSD |
|---|---|---|---|---|---|
| 2 | 2,648 | 0.146 | 2,771 | 0.119 | 0.504 |
| 3 | 2,570 | 0.116 | 2,392 | 0.076 | 0.367 |
| 4 | 2,640 | 0.128 | 2,548 | 0.084 | 0.285 |
| 5 | 2,469 | 0.125 | 2,434 | 0.085 | 0.249 |
| 6 | 2,274 | 0.102 | 2,114 | 0.058 | 0.228 |
| 7 | 2,018 | 0.091 | 1,893 | 0.050 | 0.189 |
| 8 | 1,871 | 0.076 | 1,756 | 0.048 | 0.169 |
| 9 | 1,724 | 0.069 | 1,623 | 0.050 | nan |
| 10 | 1,581 | 0.061 | 1,554 | 0.053 | nan |

Agreement of PAM at K = 10 with the DMM assignment (ARI): Bray-Curtis 0.167, Jensen-Shannon 0.178.

## Stability: bootstrap ARI vs the full fit (n = 50): median 0.916, IQR 0.895-0.931, min 0.547

## Microbiotype composition by technical stratum (% of samples in the stratum)
| stratum | level | n | MT1 | MT2 | MT3 | MT4 | MT5 | MT6 | MT7 | MT8 | MT9 | MT10 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| year_bin | 2012-2013 | 1,146 | 13.8 | 11.7 | 11.3 | 11.7 | 9.6 | 13.0 | 15.3 | 7.7 | 3.8 | 2.3 |
| year_bin | 2014 | 1,014 | 17.8 | 11.8 | 14.6 | 10.8 | 6.2 | 12.2 | 12.0 | 6.0 | 6.3 | 2.2 |
| year_bin | 2015 | 1,489 | 11.3 | 10.8 | 15.9 | 13.3 | 9.5 | 9.6 | 11.0 | 8.7 | 7.6 | 2.3 |
| year_bin | 2016 | 1,899 | 12.1 | 9.8 | 16.8 | 11.5 | 12.8 | 7.3 | 7.9 | 8.1 | 8.4 | 5.3 |
| year_bin | 2017 | 1,805 | 14.2 | 14.0 | 12.5 | 12.3 | 10.0 | 7.8 | 9.0 | 6.9 | 5.8 | 7.8 |
| year_bin | 2018 | 1,874 | 12.0 | 11.7 | 15.0 | 12.3 | 12.3 | 8.4 | 5.4 | 7.8 | 8.2 | 6.8 |
| year_bin | 2019 | 1,099 | 11.7 | 12.8 | 11.9 | 16.6 | 11.9 | 7.6 | 7.7 | 7.5 | 7.6 | 4.7 |
| year_bin | 2020 | 1,006 | 17.2 | 28.3 | 6.5 | 10.1 | 6.2 | 6.9 | 5.8 | 7.1 | 4.1 | 8.0 |
| year_bin | 2021 | 613 | 20.6 | 19.1 | 9.5 | 8.0 | 4.7 | 7.3 | 4.6 | 3.4 | 10.8 | 12.1 |
| year_bin | 2022+ | 287 | 15.0 | 6.3 | 12.2 | 13.9 | 7.0 | 5.6 | 6.6 | 2.4 | 18.8 | 12.2 |
| year_bin | unknown | 6 | 33.3 | 16.7 | 0.0 | 0.0 | 16.7 | 0.0 | 0.0 | 0.0 | 33.3 | 0.0 |
| bloom_tertile | high | 4,078 | 14.9 | 13.2 | 11.6 | 5.6 | 19.1 | 8.2 | 7.9 | 11.5 | 5.4 | 2.6 |
| bloom_tertile | low | 4,085 | 15.2 | 16.8 | 10.3 | 17.1 | 3.8 | 6.5 | 8.2 | 4.1 | 8.1 | 9.7 |
| bloom_tertile | mid | 4,075 | 11.4 | 10.1 | 18.1 | 13.7 | 6.7 | 11.4 | 9.9 | 6.1 | 8.1 | 4.5 |
| depth_tertile | high | 4,079 | 13.2 | 11.4 | 16.1 | 15.1 | 4.0 | 10.6 | 9.4 | 4.2 | 8.9 | 7.2 |
| depth_tertile | low | 4,080 | 13.8 | 14.9 | 9.5 | 7.3 | 19.3 | 6.8 | 7.1 | 12.0 | 5.6 | 3.7 |
| depth_tertile | mid | 4,079 | 14.4 | 13.8 | 14.3 | 14.1 | 6.3 | 8.7 | 9.6 | 5.5 | 7.2 | 6.0 |

A microbiotype whose share swings strongly across year bins or bloom tertiles is suspect; the covariates stay in every later model regardless.

- variables with data: 686; empty: 836

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-11-23-microbiotypes/dmm
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-11-23-microbiotypes/agp_metadata_cohort_microbiotype.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-11-23-microbiotypes/microbiotype_by_covariate.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-11-23-microbiotypes/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-11-23-microbiotypes/commands.sh
