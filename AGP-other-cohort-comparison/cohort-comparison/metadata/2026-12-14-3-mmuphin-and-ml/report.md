# Cohort comparison step 3 - MMUPHin batch check and leave-one-cohort-out classifier

Merged genus table: 6,617 GG2 genera x 1041 patients (UPMC-adjuvant 67, UPMC-advanced 140, PRIMM 161, MDAnderson-16S 481, MDAnderson-WGS 192); 2,757 genera with prevalence >= 10% kept (median 100.0% of reads per sample). Labelled patients for the classifier: 818 (524 R).

## MMUPHin adjust_batch (batch = cohort) - PERMANOVA, Bray-Curtis, 999 permutations

| stage | term | n | R2 | F | p |
|---|---|---|---|---|---|
| before | cohort | 1041 | 0.1871 | 59.62 | 0.001 |
| after | cohort | 1041 | 0.0427 | 11.54 | 0.001 |
| before | cohort | 818 | 0.1967 | 49.84 | 0.001 |
| before | responder | 818 | 0.0017 | 1.74 | 0.058 |
| after | cohort | 818 | 0.0397 | 8.41 | 0.001 |
| after | responder | 818 | 0.0019 | 1.65 | 0.059 |

(`cohort + responder` rows: marginal terms on the labelled patients; `cohort` alone: all patients.)

## Discrete structure (MMUPHin discrete_discover, adjusted distances; mean +/- SE over 30 bootstraps)

| cohort | K=2 | K=3 | K=4 | K=5 | K=6 | K=7 | K=8 | K=9 | K=10 |
|---|---|---|---|---|---|---|---|---|---|
| UPMC-adjuvant internal | 0.84 | 0.50 | 0.38 | 0.28 | 0.24 | 0.23 | 0.18 | 0.15 | 0.13 |
| UPMC-adjuvant external | 0.62 | 0.52 | 0.42 | 0.37 | 0.28 | 0.30 | 0.27 | 0.24 | 0.23 |
| UPMC-advanced internal | 0.78 | 0.49 | 0.41 | 0.33 | 0.31 | 0.25 | 0.23 | 0.21 | 0.18 |
| UPMC-advanced external | 0.62 | 0.46 | 0.45 | 0.37 | 0.27 | 0.26 | 0.26 | 0.14 | 0.16 |
| PRIMM internal | 0.60 | 0.47 | 0.39 | 0.31 | 0.28 | 0.25 | 0.21 | 0.16 | 0.16 |
| PRIMM external | 0.59 | 0.49 | 0.41 | 0.38 | 0.32 | 0.31 | 0.28 | 0.21 | 0.19 |
| MDAnderson-16S internal | 0.70 | 0.53 | 0.44 | 0.38 | 0.33 | 0.32 | 0.28 | 0.29 | 0.26 |
| MDAnderson-16S external | 0.76 | 0.47 | 0.39 | 0.38 | 0.36 | 0.31 | 0.28 | 0.15 | 0.11 |
| MDAnderson-WGS internal | 0.61 | 0.47 | 0.41 | 0.33 | 0.28 | 0.25 | 0.23 | 0.18 | 0.15 |
| MDAnderson-WGS external | 0.66 | 0.58 | 0.46 | 0.26 | 0.25 | 0.28 | 0.21 | 0.16 | 0.16 |

Unadjusted distances, for comparison:

| cohort | K=2 | K=3 | K=4 | K=5 | K=6 | K=7 | K=8 | K=9 | K=10 |
|---|---|---|---|---|---|---|---|---|---|
| UPMC-adjuvant internal | 0.87 | 0.54 | 0.40 | 0.29 | 0.25 | 0.22 | 0.21 | 0.23 | 0.20 |
| UPMC-adjuvant external | 0.85 | 0.72 | 0.53 | 0.33 | 0.28 | 0.24 | 0.23 | 0.19 | 0.21 |
| UPMC-advanced internal | 0.87 | 0.55 | 0.41 | 0.36 | 0.28 | 0.20 | 0.18 | 0.11 | 0.14 |
| UPMC-advanced external | 0.84 | 0.55 | 0.47 | 0.34 | 0.21 | 0.23 | 0.21 | 0.19 | 0.19 |
| PRIMM internal | 0.56 | 0.46 | 0.39 | 0.36 | 0.30 | 0.23 | 0.18 | 0.16 | 0.10 |
| PRIMM external | 0.87 | 0.64 | 0.41 | 0.34 | 0.29 | 0.28 | 0.24 | 0.21 | 0.21 |
| MDAnderson-16S internal | 0.67 | 0.52 | 0.42 | 0.36 | 0.32 | 0.29 | 0.26 | 0.23 | 0.22 |
| MDAnderson-16S external | 0.77 | 0.49 | 0.39 | 0.31 | 0.25 | 0.28 | 0.30 | 0.18 | 0.12 |
| MDAnderson-WGS internal | 0.59 | 0.49 | 0.48 | 0.34 | 0.32 | 0.27 | 0.26 | 0.20 | 0.16 |
| MDAnderson-WGS external | 0.70 | 0.45 | 0.41 | 0.31 | 0.32 | 0.21 | 0.18 | 0.18 | 0.17 |

Reading: internal = prediction strength of a K-cluster PAM solution within the cohort (>= 0.8 is the usual threshold for supported clusters; 0.5-0.8 weak); external = how well that cohort's clusters are predicted from the other cohorts' clusterings. McCulloch 2022 reported no robust discrete structure in their four cohorts.

## Leave-one-cohort-out random forest (AUC in the held-out cohort, bootstrap 95% CI)

| feature set | features | held-out cohort | n train | n test (R) | AUC (95% CI) |
|---|---|---|---|---|---|
| clr_unadjusted | 2757 | UPMC-adjuvant | 756 | 62 (48) | 0.521 (0.359-0.689) |
| clr_unadjusted | 2757 | UPMC-advanced | 683 | 135 (86) | 0.448 (0.344-0.545) |
| clr_unadjusted | 2757 | PRIMM | 657 | 161 (91) | 0.477 (0.388-0.566) |
| clr_unadjusted | 2757 | MDAnderson-16S | 358 | 293 (193) | 0.528 (0.461-0.595) |
| clr_unadjusted | 2757 | MDAnderson-WGS | 358 | 167 (106) | 0.454 (0.358-0.542) |
| clr_mmuphin_adjusted | 2757 | UPMC-adjuvant | 756 | 62 (48) | 0.606 (0.430-0.775) |
| clr_mmuphin_adjusted | 2757 | UPMC-advanced | 683 | 135 (86) | 0.463 (0.353-0.566) |
| clr_mmuphin_adjusted | 2757 | PRIMM | 657 | 161 (91) | 0.504 (0.414-0.601) |
| clr_mmuphin_adjusted | 2757 | MDAnderson-16S | 358 | 293 (193) | 0.484 (0.414-0.557) |
| clr_mmuphin_adjusted | 2757 | MDAnderson-WGS | 358 | 167 (106) | 0.502 (0.411-0.590) |
| clr_agp_feature_set | 277 | UPMC-adjuvant | 756 | 62 (48) | 0.482 (0.293-0.674) |
| clr_agp_feature_set | 277 | UPMC-advanced | 683 | 135 (86) | 0.426 (0.324-0.527) |
| clr_agp_feature_set | 277 | PRIMM | 657 | 161 (91) | 0.527 (0.433-0.618) |
| clr_agp_feature_set | 277 | MDAnderson-16S | 358 | 293 (193) | 0.507 (0.434-0.571) |
| clr_agp_feature_set | 277 | MDAnderson-WGS | 358 | 167 (106) | 0.491 (0.398-0.578) |

Within-cohort 5-fold x 10 CV (unadjusted CLR), for scale:

| cohort | n (R) | CV AUC mean +/- SD | folds |
|---|---|---|---|
| UPMC-adjuvant | 62 (48) | 0.543 +/- 0.162 | 50 |
| UPMC-advanced | 135 (86) | 0.478 +/- 0.091 | 50 |
| PRIMM | 161 (91) | 0.428 +/- 0.084 | 50 |
| MDAnderson-16S | 293 (193) | 0.546 +/- 0.063 | 50 |
| MDAnderson-WGS | 167 (106) | 0.487 +/- 0.088 | 50 |

Top genera by impurity importance of the all-cohort model (descriptive; no held-out cohort), with their prevalence and mean relative abundance among the labelled patients:

| genus | MDI | prevalence | mean rel. abundance | median rel. abundance when present |
|---|---|---|---|---|
| g__Clostridium_A_51961 | 0.0025 | 85% | 0.1365% | 0.0515% |
| g__Thomasclavelia | 0.0024 | 86% | 0.1261% | 0.0318% |
| g__Hungatella_A_128155 | 0.0022 | 85% | 0.1256% | 0.0555% |
| g__PeH17 | 0.0022 | 72% | 0.2098% | 0.0369% |
| g__Terrisporobacter | 0.0020 | 65% | 0.0090% | 0.0005% |
| g__Anaerobutyricum | 0.0020 | 93% | 0.5121% | 0.1598% |
| g__Bariatricus | 0.0020 | 86% | 0.3117% | 0.1343% |
| g__Faecalibacterium | 0.0019 | 97% | 2.9539% | 1.4839% |
| g__Proteus | 0.0019 | 41% | 0.0137% | 0.0000% |
| g__Oribacterium | 0.0019 | 72% | 0.0024% | 0.0015% |
| g__Streptococcus | 0.0019 | 95% | 1.0234% | 0.1153% |
| g__Pygmaiobacter | 0.0018 | 75% | 0.0042% | 0.0002% |
| g__Veillonella_A | 0.0018 | 84% | 0.0846% | 0.0055% |
| g__Roseburia_A_166204 | 0.0018 | 96% | 0.9324% | 0.5721% |
| g__Evtepia | 0.0018 | 90% | 0.2064% | 0.0664% |

![PCoA](fig_pcoa_before_after.png)

![discrete](fig_discrete_structure.png)

![ROC](fig_loco_roc.png)

Caveats: response definitions differ by cohort; the UPMC cohorts share a sequencing centre and pipeline; MDAnderson-16S and MDAnderson-WGS are the same 191 patients by two assays (held-out tests exclude the sibling from training; discrete_discover treats them as separate batches, so their external validation partly reflects the same stools); the merged table mixes 16S and shotgun genus calls, so adjust_batch also absorbs the assay. No AGP sample enters this step: the AGP structure is transferred in steps 1-2, never pooled.

## Outputs
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-3-mmuphin-and-ml/mmuphin/genus_merged_adjusted.csv (cluster only)
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-3-mmuphin-and-ml/mmuphin/permanova_cohort_response.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-3-mmuphin-and-ml/mmuphin/discrete_structure.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-3-mmuphin-and-ml/mmuphin/discrete_structure_unadjusted.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-3-mmuphin-and-ml/mmuphin/pcoa_before_after.csv (cluster only)
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-3-mmuphin-and-ml/loco_auc.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-3-mmuphin-and-ml/within_cohort_cv_auc.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-3-mmuphin-and-ml/rf_importance_top.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-3-mmuphin-and-ml/fig_pcoa_before_after.png
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-3-mmuphin-and-ml/fig_discrete_structure.png
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-3-mmuphin-and-ml/fig_loco_roc.png
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-3-mmuphin-and-ml/variable_codebook.md
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-3-mmuphin-and-ml/variable_codebook.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-3-mmuphin-and-ml/commands.sh
