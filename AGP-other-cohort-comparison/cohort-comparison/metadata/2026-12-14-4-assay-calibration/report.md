# Cohort comparison step 4 - assay calibration on same-stool 16S / WGS pairs (MD Anderson)

Pairs: 191 patients with the same stool in MDAnderson-16S and MDAnderson-WGS (PRJNA770295 BioSample 167; 2018 Wargo alias 24); responder label present for 167. Assignments and t-UMAP coordinates are those of step 1 (saved AGP fits, counts rescaled to AGP depth).

## Agreement of the AGP component assigned to the 16S and to the WGS profile of the same stool

| reference | K | n pairs | % agreement | expected by chance | Cohen's kappa | components used 16S / WGS | most common WGS component (share) | most common 16S component (share) |
|---|---|---|---|---|---|---|---|---|
| primary | 2 | 191 | 86.9% | 57.1% | 0.695 | 2 / 2 | MT1 (63%) | MT1 (76%) |
| primary | 4 | 191 | 68.6% | 32.3% | 0.536 | 4 / 4 | MT2 (60%) | MT3 (43%) |
| primary | 8 | 191 | 49.2% | 20.0% | 0.365 | 7 / 8 | MT2 (39%) | MT1 (36%) |
| primary | 10 | 191 | 40.8% | 15.8% | 0.297 | 9 / 7 | MT6 (36%) | MT3 (30%) |
| noabx | 2 | 191 | 81.2% | 52.1% | 0.607 | 2 / 2 | MT1 (54%) | MT1 (73%) |
| noabx | 4 | 191 | 63.9% | 32.0% | 0.469 | 4 / 4 | MT2 (51%) | MT2 (41%) |
| noabx | 8 | 191 | 47.1% | 18.7% | 0.350 | 7 / 8 | MT3 (43%) | MT1 (35%) |
| noabx | 10 | 191 | 40.8% | 15.7% | 0.298 | 9 / 7 | MT6 (34%) | MT2 (27%) |

Cross-tab primary K = 2 (rows: 16S component; columns: WGS component; counts of pairs)

| 16S \ WGS | MT1 | MT2 | total |
|---|---|---|---|
| MT1 | 121 | 25 | 146 |
| MT2 | 0 | 45 | 45 |
| total | 121 | 70 | 191 |

Cross-tab primary K = 4 (rows: 16S component; columns: WGS component; counts of pairs)

| 16S \ WGS | MT1 | MT2 | MT3 | MT4 | total |
|---|---|---|---|---|---|
| MT1 | 31 | 2 | 0 | 0 | 33 |
| MT2 | 4 | 63 | 1 | 0 | 68 |
| MT3 | 1 | 49 | 32 | 1 | 83 |
| MT4 | 2 | 0 | 0 | 5 | 7 |
| total | 38 | 114 | 33 | 6 | 191 |

Cross-tab primary K = 10 (rows: 16S component; columns: WGS component; counts of pairs)

| 16S \ WGS | MT1 | MT2 | MT3 | MT4 | MT5 | MT6 | MT7 | MT8 | MT9 | MT10 | total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| MT1 | 18 | 0 | 0 | 0 | 0 | 6 | 1 | 0 | 0 | 0 | 25 |
| MT2 | 1 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 7 |
| MT3 | 39 | 0 | 7 | 0 | 0 | 5 | 6 | 0 | 0 | 0 | 57 |
| MT4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MT5 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 |
| MT6 | 0 | 0 | 0 | 0 | 0 | 35 | 0 | 0 | 0 | 0 | 35 |
| MT7 | 2 | 0 | 1 | 0 | 0 | 13 | 9 | 0 | 0 | 0 | 25 |
| MT8 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 2 |
| MT9 | 0 | 0 | 7 | 0 | 0 | 1 | 19 | 0 | 3 | 3 | 33 |
| MT10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 5 | 6 |
| total | 60 | 0 | 15 | 0 | 0 | 68 | 35 | 2 | 3 | 8 | 191 |

## t-UMAP displacement between the two assays of the same stool

| quantity | n | median | IQR | mean | median as share of random AGP-AGP median |
|---|---|---|---|---|---|
| pair displacement 16S->WGS (all pairs) | 191 | 3.225 | 1.817-4.535 | 3.196 | 87% |
| pair displacement (2018 Wargo alias) | 24 | 3.187 | 2.285-4.515 | 3.317 | 86% |
| pair displacement (PRJNA770295 BioSample) | 167 | 3.270 | 1.798-4.535 | 3.178 | 88% |
| random AGP-AGP pair distance | 19,996 | 3.715 | 2.328-5.516 | 4.030 | 100% |
| 16S point -> nearest AGP neighbour | 191 | 0.041 | 0.027-0.060 | 0.047 | 1% |
| WGS point -> nearest AGP neighbour | 191 | 0.043 | 0.028-0.069 | 0.053 | 1% |
| AGP point -> nearest other AGP point | 9,127 | 0.035 | 0.023-0.050 | 0.039 | 1% |

58% of pairs are displaced by less than the median random AGP-AGP distance.

## Component shares by assay (primary fit; % of group; edge = components where the pooled shotgun cohorts exceed 2x their AGP share)

| K = 2 | MT1 | MT2 | edge share | chi2 GoF p vs AGP |
|---|---|---|---|---|
| AGP (n = 9,127) | 50.4 | 49.6 | 0.0% |  |
| MDA paired 16S (n = 191) | 76.4 | 23.6 | 0.0% | 6.1e-13 |
| MDA paired WGS (n = 191) | 63.4 | 36.6 | 0.0% | 0.00034 |
| MDA all 16S (n = 481) | 76.7 | 23.3 | 0.0% | 8e-31 |
| MDA all WGS (n = 192) | 63.0 | 37.0 | 0.0% | 0.00047 |
| UPMC+PRIMM (shotgun) (n = 368) | 60.6 | 39.4 | 0.0% | 9.1e-05 |

| K = 4 | MT1 | MT2 | MT3 | MT4 | edge share | chi2 GoF p vs AGP |
|---|---|---|---|---|---|---|
| AGP (n = 9,127) | 34.4 | 32.1 | 22.2 | 11.4 | 0.0% |  |
| MDA paired 16S (n = 191) | 17.3 | 35.6 | 43.5 | 3.7 | 0.0% | 3e-14 |
| MDA paired WGS (n = 191) | 19.9 | 59.7 | 17.3 | 3.1 | 0.0% | 3.4e-15 |
| MDA all 16S (n = 481) | 15.8 | 39.3 | 42.0 | 2.9 | 0.0% | 5.4e-37 |
| MDA all WGS (n = 192) | 19.8 | 59.4 | 17.2 | 3.6 | 0.0% | 8.1e-15 |
| UPMC+PRIMM (shotgun) (n = 368) | 32.1 | 33.7 | 31.8 | 2.4 | 0.0% | 3.8e-09 |

| K = 8 | MT1 | MT2 | MT3 | MT4 (edge) | MT5 | MT6 | MT7 | MT8 | edge share | chi2 GoF p vs AGP |
|---|---|---|---|---|---|---|---|---|---|---|
| AGP (n = 9,127) | 17.1 | 16.6 | 15.9 | 13.2 | 12.7 | 10.5 | 8.1 | 5.9 | 13.2% |  |
| MDA paired 16S (n = 191) | 35.6 | 17.8 | 5.2 | 15.7 | 0.0 | 20.9 | 1.6 | 3.1 | 15.7% | 1.1e-20 |
| MDA paired WGS (n = 191) | 23.0 | 39.3 | 4.2 | 26.2 | 0.5 | 1.6 | 0.5 | 4.7 | 26.2% | 4.4e-30 |
| MDA all 16S (n = 481) | 37.2 | 18.9 | 5.4 | 12.9 | 0.4 | 20.2 | 1.9 | 3.1 | 12.9% | 3.2e-56 |
| MDA all WGS (n = 192) | 22.9 | 39.1 | 4.2 | 26.0 | 0.5 | 1.6 | 0.5 | 5.2 | 26.0% | 7.6e-30 |
| UPMC+PRIMM (shotgun) (n = 368) | 5.2 | 21.2 | 3.5 | 39.7 | 20.1 | 8.2 | 0.0 | 2.2 | 39.7% | 8.6e-66 |

| K = 10 | MT1 | MT2 | MT3 | MT4 | MT5 | MT6 (edge) | MT7 (edge) | MT8 | MT9 | MT10 | edge share | chi2 GoF p vs AGP |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AGP (n = 9,127) | 13.9 | 13.8 | 12.8 | 12.0 | 10.0 | 9.0 | 8.7 | 7.7 | 6.6 | 5.4 | 17.7% |  |
| MDA paired 16S (n = 191) | 13.1 | 3.7 | 29.8 | 0.0 | 0.5 | 18.3 | 13.1 | 1.0 | 17.3 | 3.1 | 31.4% | 3.9e-31 |
| MDA paired WGS (n = 191) | 31.4 | 0.0 | 7.9 | 0.0 | 0.0 | 35.6 | 18.3 | 1.0 | 1.6 | 4.2 | 53.9% | 4.2e-60 |
| MDA all 16S (n = 481) | 15.8 | 2.9 | 27.2 | 0.4 | 0.2 | 17.5 | 15.2 | 1.0 | 16.6 | 3.1 | 32.6% | 4.5e-78 |
| MDA all WGS (n = 192) | 31.2 | 0.0 | 7.8 | 0.0 | 0.0 | 35.9 | 18.2 | 1.0 | 1.6 | 4.2 | 54.2% | 5e-61 |
| UPMC+PRIMM (shotgun) (n = 368) | 9.5 | 0.5 | 0.0 | 7.1 | 2.4 | 28.0 | 46.7 | 1.1 | 2.7 | 1.9 | 74.7% | 1e-193 |

## Verdict per reference and K

Decomposition of the paired-WGS excess edge share over AGP: cohort part = paired 16S - AGP (what the 16S profile of the melanoma stool itself contributes); assay part = paired WGS - paired 16S (what the shotgun-to-16S mapping adds for the same stool).

| reference | K | edge components | AGP edge share | paired 16S | paired WGS | all 16S | pooled shotgun | cohort part (points) | assay part (points) | assay share of WGS excess | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| primary | 2 |  | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.0 | +0.0 |  | **no edge components (shotgun cohorts not concentrated)** |
| primary | 4 |  | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.0 | +0.0 |  | **no edge components (shotgun cohorts not concentrated)** |
| primary | 8 | MT4 | 13.2% | 15.7% | 26.2% | 12.9% | 39.7% | +2.5 | +10.5 | 81% | **mixed** |
| primary | 10 | MT6+MT7 | 17.7% | 31.4% | 53.9% | 32.6% | 74.7% | +13.7 | +22.5 | 62% | **mixed** |
| noabx | 2 |  | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.0 | +0.0 |  | **no edge components (shotgun cohorts not concentrated)** |
| noabx | 4 |  | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.0 | +0.0 |  | **no edge components (shotgun cohorts not concentrated)** |
| noabx | 8 | MT4 | 13.8% | 17.8% | 27.2% | 15.0% | 67.1% | +4.0 | +9.4 | 70% | **mixed** |
| noabx | 10 | MT6+MT7 | 17.4% | 33.0% | 56.5% | 36.4% | 77.4% | +15.6 | +23.6 | 60% | **mixed** |

Plain statement: of the 8 reference x K combinations, 0 are called an assay artefact and 0 a cohort property (rule in the script docstring). The K >= 8 collapse is MIXED - predominantly an assay effect but not purely: for the same stools the WGS profile adds 9-24 points of edge share over the 16S profile, which is 60-81% of the WGS excess over AGP; the 16S profiles of the melanoma stools are themselves above AGP by 3-16 points (cohort part, 1.2-1.9x AGP), short of the 2x threshold the rule uses for 'collapse'. The pooled UPMC + PRIMM shotgun cohorts (40-77%) sit above even the MD Anderson WGS profiles, so differences between shotgun pipelines / cohorts add to the assay effect.

## Response meta-analysis by cohort set (DerSimonian-Laird on step-2 per-cohort ORs; all labelled patients)

| grouping | cohort set | k | n | pooled OR (95% CI) | p | I2 |
|---|---|---|---|---|---|---|
| step29_K2 | S0 shotgun (UPMC-adj, UPMC-adv, PRIMM) | 3 | 358 | 0.99 (0.63-1.55) | 0.95 | 0% |
| step29_K2 | S1 = S0 + MDAnderson-16S | 4 | 651 | 1.17 (0.82-1.68) | 0.39 | 0% |
| step29_K2 | S2 = S0 + MDAnderson-WGS | 4 | 525 | 1.09 (0.75-1.58) | 0.65 | 0% |
| step29_K2 | S3 all five (MD Anderson counted twice) | 5 | 818 | 1.21 (0.88-1.66) | 0.24 | 0% |
| step29_K4 | S0 shotgun (UPMC-adj, UPMC-adv, PRIMM) | 3 | 358 | 1.19 (0.74-1.91) | 0.47 | 0% |
| step29_K4 | S1 = S0 + MDAnderson-16S | 4 | 651 | 1.22 (0.84-1.78) | 0.3 | 0% |
| step29_K4 | S2 = S0 + MDAnderson-WGS | 4 | 525 | 1.11 (0.75-1.66) | 0.59 | 0% |
| step29_K4 | S3 all five (MD Anderson counted twice) | 5 | 818 | 1.16 (0.83-1.62) | 0.39 | 0% |
| step29_K10 | S0 shotgun (UPMC-adj, UPMC-adv, PRIMM) | 3 | 358 | 1.11 (0.63-1.93) | 0.73 | 27% |
| step29_K10 | S1 = S0 + MDAnderson-16S | 4 | 651 | 0.97 (0.65-1.45) | 0.88 | 24% |
| step29_K10 | S2 = S0 + MDAnderson-WGS | 4 | 525 | 1.29 (0.84-1.96) | 0.24 | 20% |
| step29_K10 | S3 all five (MD Anderson counted twice) | 5 | 818 | 1.10 (0.74-1.63) | 0.63 | 37% |
| upf_pole_noabx | S0 shotgun (UPMC-adj, UPMC-adv, PRIMM) | 3 | 358 | 1.25 (0.80-1.95) | 0.34 | 0% |
| upf_pole_noabx | S1 = S0 + MDAnderson-16S | 4 | 651 | 1.36 (0.95-1.95) | 0.094 | 0% |
| upf_pole_noabx | S2 = S0 + MDAnderson-WGS | 4 | 525 | 1.19 (0.82-1.72) | 0.35 | 0% |
| upf_pole_noabx | S3 all five (MD Anderson counted twice) | 5 | 818 | 1.29 (0.94-1.76) | 0.11 | 0% |
| upf_pole_jsd_noabx | S0 shotgun (UPMC-adj, UPMC-adv, PRIMM) | 3 | 358 | 1.05 (0.64-1.73) | 0.84 | 0% |
| upf_pole_jsd_noabx | S1 = S0 + MDAnderson-16S | 4 | 651 | 1.08 (0.73-1.59) | 0.71 | 0% |
| upf_pole_jsd_noabx | S2 = S0 + MDAnderson-WGS | 4 | 525 | 0.99 (0.63-1.56) | 0.97 | 0% |
| upf_pole_jsd_noabx | S3 all five (MD Anderson counted twice) | 5 | 818 | 1.03 (0.71-1.50) | 0.86 | 0% |
| upf_pole_primary | S0 shotgun (UPMC-adj, UPMC-adv, PRIMM) | 3 | 358 | 1.30 (0.83-2.04) | 0.25 | 0% |
| upf_pole_primary | S1 = S0 + MDAnderson-16S | 4 | 651 | 1.43 (0.99-2.05) | 0.053 | 0% |
| upf_pole_primary | S2 = S0 + MDAnderson-WGS | 4 | 525 | 1.21 (0.83-1.75) | 0.32 | 0% |
| upf_pole_primary | S3 all five (MD Anderson counted twice) | 5 | 818 | 1.32 (0.96-1.82) | 0.083 | 0% |

Continuous UPF-pole score (step-2 logistic regression, OR per within-cohort SD towards the UPF-low / UPF-depleted pole), pooled per cohort set:

| score | cohort set | k | n | pooled OR per SD (95% CI) | p | I2 |
|---|---|---|---|---|---|---|
| upf_pole_jsd_noabx | S0 shotgun (UPMC-adj, UPMC-adv, PRIMM) | 3 | 358 | 1.03 (0.82-1.28) | 0.82 | 0% |
| upf_pole_jsd_noabx | S1 = S0 + MDAnderson-16S | 4 | 651 | 0.99 (0.84-1.16) | 0.88 | 0% |
| upf_pole_jsd_noabx | S2 = S0 + MDAnderson-WGS | 4 | 525 | 0.95 (0.77-1.15) | 0.58 | 15% |
| upf_pole_jsd_noabx | S3 all five (MD Anderson counted twice) | 5 | 818 | 0.94 (0.82-1.09) | 0.44 | 0% |
| upf_pole_noabx | S0 shotgun (UPMC-adj, UPMC-adv, PRIMM) | 3 | 358 | 1.27 (0.98-1.65) | 0.076 | 22% |
| upf_pole_noabx | S1 = S0 + MDAnderson-16S | 4 | 651 | 1.24 (1.05-1.46) | 0.011 | 0% |
| upf_pole_noabx | S2 = S0 + MDAnderson-WGS | 4 | 525 | 1.22 (1.02-1.47) | 0.031 | 0% |
| upf_pole_noabx | S3 all five (MD Anderson counted twice) | 5 | 818 | 1.22 (1.06-1.42) | 0.0073 | 0% |
| upf_pole_primary | S0 shotgun (UPMC-adj, UPMC-adv, PRIMM) | 3 | 358 | 1.26 (0.97-1.64) | 0.081 | 21% |
| upf_pole_primary | S1 = S0 + MDAnderson-16S | 4 | 651 | 1.24 (1.05-1.46) | 0.012 | 0% |
| upf_pole_primary | S2 = S0 + MDAnderson-WGS | 4 | 525 | 1.22 (1.02-1.46) | 0.033 | 0% |
| upf_pole_primary | S3 all five (MD Anderson counted twice) | 5 | 818 | 1.22 (1.05-1.42) | 0.0076 | 0% |

Per cohort (step 2): UPMC-adjuvant 2.05 (1.03-4.09); UPMC-advanced 1.10 (0.77-1.55); PRIMM 1.26 (0.91-1.73); MDAnderson-16S 1.22 (0.96-1.57); MDAnderson-WGS 1.17 (0.85-1.60) (upf_pole_noabx).

MDAnderson-16S alone (step-2 per-cohort ORs) for the same groupings:

| grouping | R/n in vs out | OR (95% CI) | Fisher p |
|---|---|---|---|
| step29_K2 | 50/68 vs 143/225 | 1.59 (0.87-2.91) | 0.15 |
| step29_K4 | 40/57 vs 153/236 | 1.28 (0.68-2.39) | 0.53 |
| step29_K10 | 70/112 vs 123/181 | 0.79 (0.48-1.29) | 0.38 |
| upf_pole_noabx | 50/68 vs 143/225 | 1.59 (0.87-2.91) | 0.15 |
| upf_pole_jsd_noabx | 36/53 vs 157/240 | 1.12 (0.59-2.11) | 0.87 |
| upf_pole_primary | 50/67 vs 143/226 | 1.71 (0.92-3.15) | 0.11 |

Components whose pooled CI excludes 1 in any cohort set (k >= 2):

| grouping | cohort set | k | n | pooled OR (95% CI) | p |
|---|---|---|---|---|---|
| primary_K8_MT6 | S0 shotgun (UPMC-adj, UPMC-adv, PRIMM) | 3 | 358 | 0.42 (0.19-0.94) | 0.035 |
| primary_K8_MT6 | S1 = S0 + MDAnderson-16S | 4 | 651 | 0.61 (0.38-0.98) | 0.041 |
| primary_K8_MT6 | S2 = S0 + MDAnderson-WGS | 4 | 525 | 0.41 (0.19-0.87) | 0.02 |
| primary_K8_MT6 | S3 all five (MD Anderson counted twice) | 5 | 818 | 0.59 (0.37-0.94) | 0.027 |
| primary_K8_MT8 | S3 all five (MD Anderson counted twice) | 5 | 818 | 0.26 (0.07-0.92) | 0.036 |
| primary_K10_MT1 | S3 all five (MD Anderson counted twice) | 5 | 818 | 1.64 (1.06-2.54) | 0.027 |
| primary_K10_MT9 | S2 = S0 + MDAnderson-WGS | 4 | 525 | 0.27 (0.08-0.88) | 0.03 |
| noabx_K8_MT6 | S0 shotgun (UPMC-adj, UPMC-adv, PRIMM) | 3 | 358 | 0.31 (0.10-0.90) | 0.031 |
| noabx_K8_MT6 | S2 = S0 + MDAnderson-WGS | 4 | 525 | 0.30 (0.11-0.81) | 0.017 |
| noabx_K8_MT8 | S3 all five (MD Anderson counted twice) | 5 | 818 | 0.26 (0.07-0.92) | 0.036 |
| noabx_K10_MT1 | S2 = S0 + MDAnderson-WGS | 4 | 525 | 1.86 (1.06-3.27) | 0.03 |
| noabx_K10_MT1 | S3 all five (MD Anderson counted twice) | 5 | 818 | 1.56 (1.01-2.39) | 0.043 |
| noabx_K10_MT8 | S2 = S0 + MDAnderson-WGS | 4 | 525 | 0.27 (0.08-0.88) | 0.03 |
| noabx_K10_MT10 | S3 all five (MD Anderson counted twice) | 5 | 818 | 0.28 (0.08-0.96) | 0.043 |

Conclusion changes S0 -> S1 (adding MDAnderson-16S; a pooled CI that crosses 1 in one set and not the other): noabx_K8_MT6: S0 0.31 (0.10-0.90) -> S1 0.54 (0.26-1.11).

![pairs](fig_pairs_tumap.png)

![shares](fig_shares_by_assay.png)

![agreement](fig_agreement.png)

## Reading guide

The agreement and displacement tables measure how far the two assays move the same stool on the AGP reference; the share tables test the specific claim of steps 1-2 - that melanoma stools collapse into a few AGP components - against the 16S profiles of the same stools. If the paired 16S profiles distribute like AGP while the paired WGS profiles collapse, the collapse is a property of the shotgun-to-16S mapping, not of the patients, and shotgun cohorts should be compared through a 16S-calibrated mapping (decisions table of the project README).

## Outputs
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-4-assay-calibration/pairs_assignments.csv (patient-level; cluster only)
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-4-assay-calibration/agreement_by_K.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-4-assay-calibration/crosstab_<ref>_K<k>.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-4-assay-calibration/tumap_displacement.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-4-assay-calibration/component_shares_by_assay.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-4-assay-calibration/edge_share_by_group.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-4-assay-calibration/verdict_by_K.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-4-assay-calibration/meta_by_cohort_set.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-4-assay-calibration/pole_continuous_by_cohort_set.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-4-assay-calibration/fig_pairs_tumap.png
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-4-assay-calibration/fig_shares_by_assay.png
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-4-assay-calibration/fig_agreement.png
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-4-assay-calibration/variable_codebook.md
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-4-assay-calibration/variable_codebook.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-4-assay-calibration/commands.sh

