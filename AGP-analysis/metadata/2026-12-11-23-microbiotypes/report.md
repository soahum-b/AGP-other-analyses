# Step 23 - microbiotypes (Dirichlet-multinomial mixtures on genus counts)

Input: step-21 genus counts, 9,127 samples; 276 of 3002 lineages with prevalence >= 10% kept, the rest pooled as `other`. DMM K = 1..10, K chosen by Laplace; seed 20261211; 50 bootstrap refits (80% subsamples).

## Model selection
| K | Laplace | BIC | AIC |
|---|---|---|---|
| 1 | 5,969,745 | 5,970,157 | 5,969,171 |
| 2 | 5,873,079 | 5,874,186 | 5,872,210 |
| 3 | 5,846,326 | 5,848,153 | 5,845,188 |
| 4 | 5,817,608 | 5,820,183 | 5,816,228 |
| 5 | 5,803,235 | 5,806,575 | 5,801,631 |
| 6 | 5,789,753 | 5,793,866 | 5,787,932 |
| 7 | 5,781,896 | 5,786,775 | 5,779,852 |
| 8 | 5,775,699 | 5,781,286 | 5,773,373 |
| 9 | 5,768,382 | 5,774,761 | 5,765,858 |
| 10 | 5,763,488 | 5,770,624 | 5,760,732 |

**Chosen K = 10** (minimum Laplace). Sizes: MT1 1,265, MT2 1,263, MT3 1,168, MT4 1,098, MT5 916, MT6 823, MT7 792, MT8 703, MT9 604, MT10 495. Intermediate samples (max posterior < 0.8): 534 (5.9%).

## Driver genera per microbiotype (observed mean abundance, log2 fold change of the fitted component vs the cohort mean; genera >= 0.5%)
| microbiotype | top genera |
|---|---|
| MT1 | g__Dysosmobacter (0.5%, log2FC +0.88), g__Phocaeicola_A (21.7%, log2FC +0.62), g__ (0.5%, log2FC +0.61), g__Bacteroides_H_857956 (18.1%, log2FC +0.47), g__Fusicatenibacter (0.6%, log2FC +0.31), g__Alistipes_A_871400 (4.2%, log2FC +0.31) |
| MT2 | g__PeH17 (0.7%, log2FC +1.23), g__Limivicinus (1.3%, log2FC +1.19), g__Faecousia (2.1%, log2FC +1.11), g__Dysosmobacter (0.6%, log2FC +0.97), g__Hominicoprocola (1.4%, log2FC +0.89), g__Vescimonas (2.5%, log2FC +0.89) |
| MT3 | g__Enterocloster (0.5%, log2FC +1.53), g__Anaerostipes (0.8%, log2FC +0.90), g__Phocaeicola_A (26.8%, log2FC +0.89), g__Dorea_A (0.6%, log2FC +0.87), g__Fusicatenibacter (0.9%, log2FC +0.82), g__Mediterraneibacter_A_155507 (0.6%, log2FC +0.60) |
| MT4 | g__ (0.9%, log2FC +1.07), g__Dorea_A (0.9%, log2FC +1.05), g__Fusicatenibacter (1.0%, log2FC +0.85), g__Agathobacter_164117 (6.4%, log2FC +0.78), g__Faecalibacillus (0.7%, log2FC +0.75), g__Faecalibacterium (13.3%, log2FC +0.71) |
| MT5 | g__Romboutsia_B (0.6%, log2FC +1.25), g__Clostridium_T (0.7%, log2FC +1.12), g__CAG-302 (0.6%, log2FC +0.98), g__Anaerostipes (0.6%, log2FC +0.81), g__Limivicinus (0.6%, log2FC +0.79), g__CAG-269 (1.7%, log2FC +0.72) |
| MT6 | g__Dysosmobacter (0.6%, log2FC +1.19), g__Faecousia (1.9%, log2FC +1.06), g__Mediterraneibacter_A_155507 (1.0%, log2FC +0.73), g__ (0.5%, log2FC +0.67), g__Limivicinus (0.7%, log2FC +0.57), g__PeH17 (0.9%, log2FC +0.56) |
| MT7 | g__Lawsonibacter (0.7%, log2FC +2.16), g__Enterocloster (0.6%, log2FC +2.02), g__Anaerobutyricum (0.8%, log2FC +1.58), g__Dysosmobacter (0.6%, log2FC +1.37), g__Dorea_A (0.9%, log2FC +1.36), g__Mediterraneibacter_A_155507 (1.3%, log2FC +1.26) |
| MT8 | g__Prevotella (21.5%, log2FC +1.54), g__Limivicinus (1.0%, log2FC +1.02), g__Dysosmobacter (0.5%, log2FC +0.89), g__Hominicoprocola (1.3%, log2FC +0.87), g__Faecousia (1.6%, log2FC +0.86), g__ (0.7%, log2FC +0.73) |
| MT9 | g__Streptococcus (0.9%, log2FC +2.61), g__Veillonella_A (0.8%, log2FC +2.60), g__Rothia (0.6%, log2FC +2.09), g__Enterococcus_H_360604 (0.7%, log2FC +1.78), g__Haemophilus_D_735815 (0.7%, log2FC +1.72), g__Anaerobutyricum (0.7%, log2FC +1.71) |
| MT10 | g__Prevotella (51.1%, log2FC +2.99), g__Hominicoprocola (0.6%, log2FC -0.08), g__Acetatifactor (0.8%, log2FC -0.18), g__Roseburia_A_166204 (0.7%, log2FC -0.19), g__Lachnospira (1.0%, log2FC -0.30), g__Coprococcus_A_121497 (0.7%, log2FC -0.36) |

## Cross-check: PAM on genus proportions (prediction strength on a seeded 2,000-sample subsample, 10 repeats)
| K | CH Bray | silhouette Bray | CH JSD | silhouette JSD | prediction strength JSD |
|---|---|---|---|---|---|
| 2 | 1,909 | 0.137 | 2,020 | 0.129 | 0.502 |
| 3 | 1,898 | 0.111 | 1,764 | 0.074 | 0.389 |
| 4 | 1,935 | 0.124 | 1,785 | 0.074 | 0.332 |
| 5 | 1,696 | 0.097 | 1,763 | 0.083 | 0.258 |
| 6 | 1,697 | 0.099 | 1,541 | 0.055 | 0.234 |
| 7 | 1,521 | 0.090 | 1,370 | 0.052 | 0.202 |
| 8 | 1,359 | 0.079 | 1,280 | 0.042 | 0.190 |
| 9 | 1,301 | 0.079 | 1,197 | 0.044 | nan |
| 10 | 1,204 | 0.067 | 1,151 | 0.046 | nan |

Agreement of PAM at K = 10 with the DMM assignment (ARI): Bray-Curtis 0.166, Jensen-Shannon 0.193.

## Stability: bootstrap ARI vs the full fit (n = 50): median 0.872, IQR 0.829-0.907, min 0.647

## Microbiotype composition by technical stratum (% of samples in the stratum)
| stratum | level | n | MT1 | MT2 | MT3 | MT4 | MT5 | MT6 | MT7 | MT8 | MT9 | MT10 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| year_bin | 2012-2013 | 815 | 13.0 | 11.0 | 11.3 | 11.0 | 10.7 | 14.0 | 14.5 | 4.8 | 7.0 | 2.7 |
| year_bin | 2014 | 740 | 20.3 | 13.5 | 10.7 | 9.5 | 6.2 | 13.0 | 12.7 | 6.6 | 5.1 | 2.4 |
| year_bin | 2015 | 1,131 | 11.1 | 16.4 | 9.9 | 13.4 | 9.8 | 9.5 | 11.0 | 8.3 | 8.4 | 2.0 |
| year_bin | 2016 | 1,478 | 12.0 | 17.5 | 10.5 | 11.3 | 12.9 | 8.4 | 7.4 | 8.6 | 6.2 | 5.3 |
| year_bin | 2017 | 1,388 | 14.4 | 13.0 | 13.3 | 11.0 | 9.4 | 7.9 | 10.5 | 6.0 | 6.8 | 7.6 |
| year_bin | 2018 | 1,418 | 11.7 | 15.9 | 11.6 | 12.4 | 12.3 | 7.8 | 5.6 | 9.0 | 7.5 | 6.1 |
| year_bin | 2019 | 842 | 11.5 | 12.7 | 12.9 | 16.7 | 12.1 | 7.1 | 6.5 | 8.0 | 7.6 | 4.8 |
| year_bin | 2020 | 705 | 18.9 | 6.7 | 26.1 | 11.8 | 6.0 | 7.7 | 5.1 | 4.0 | 6.2 | 7.7 |
| year_bin | 2021 | 419 | 20.3 | 9.8 | 16.9 | 7.9 | 5.3 | 8.8 | 4.8 | 11.5 | 2.9 | 11.9 |
| year_bin | 2022+ | 188 | 12.8 | 14.4 | 8.5 | 17.6 | 5.9 | 4.8 | 5.9 | 20.7 | 1.1 | 8.5 |
| year_bin | unknown | 3 | 0.0 | 0.0 | 0.0 | 0.0 | 33.3 | 0.0 | 0.0 | 66.7 | 0.0 | 0.0 |
| bloom_tertile | high | 3,042 | 13.8 | 11.9 | 13.6 | 5.6 | 19.8 | 9.1 | 7.0 | 5.9 | 10.6 | 2.7 |
| bloom_tertile | low | 3,059 | 15.9 | 10.7 | 15.6 | 17.1 | 3.7 | 6.6 | 9.1 | 8.6 | 3.6 | 9.1 |
| bloom_tertile | mid | 3,026 | 11.8 | 19.0 | 9.2 | 13.4 | 6.6 | 11.4 | 9.9 | 8.6 | 5.7 | 4.5 |
| depth_tertile | high | 3,042 | 13.3 | 17.6 | 10.0 | 15.0 | 4.0 | 10.4 | 9.8 | 9.6 | 3.6 | 6.8 |
| depth_tertile | low | 3,043 | 13.5 | 9.2 | 14.8 | 7.5 | 20.1 | 7.9 | 6.5 | 6.0 | 11.0 | 3.6 |
| depth_tertile | mid | 3,042 | 14.8 | 14.8 | 13.6 | 13.6 | 6.0 | 8.8 | 9.8 | 7.5 | 5.3 | 5.9 |

A microbiotype whose share swings strongly across year bins or bloom tertiles is suspect; the covariates stay in every later model regardless.

- variables with data: 678; empty: 844

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-23-microbiotypes/dmm
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-23-microbiotypes/agp_metadata_cohort_microbiotype.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-23-microbiotypes/microbiotype_by_covariate.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-23-microbiotypes/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-23-microbiotypes/commands.sh
