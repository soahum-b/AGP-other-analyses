# notes_for_docs - cohort-comparison step 3 (2026-12-14-3-mmuphin-and-ml)

Numbers from `metadata/2026-12-14-3-mmuphin-and-ml/report.md` and CSVs (job 12508718, final: five cohorts).

## README step row

| step | decision / action | output |
|---|---|---|
| `2026-12-14-3-mmuphin-and-ml` | merged GG2 genus table of the five cohorts (6,617 genera x 1,041 patients; 2,757 with prevalence >= 10%); MMUPHin 1.22.0 `adjust_batch` (batch = cohort, unsupervised; the two MD Anderson cohorts make "cohort" absorb the assay); PERMANOVA before/after; `discrete_discover` K = 2..10 (adjusted and unadjusted); leave-one-cohort-out random forest (sklearn, 1,000 trees, balanced) on CLR genera unadjusted / adjusted / AGP feature set, the sibling MD Anderson assay excluded from training; within-cohort CV; impurity importance | `mmuphin/*.csv`, `loco_auc.csv`, `within_cohort_cv_auc.csv`, `rf_importance_top.csv`, `fig_pcoa_before_after.png`, `fig_discrete_structure.png`, `fig_loco_roc.png`, report, codebook |

## Decisions rows

| date | decision | reason |
|---|---|---|
| 2026-12-14 | MMUPHin installed into the user R library (job 12505554); `meta` / `sva` not installable (xml2 / libiconv) and not needed | metafor covers the cross-check; MMUPHin does not need sva |
| 2026-12-14 | `adjust_batch` without covariates, once on all cohorts; LOCO with adjusted features is transductive and the sibling MD Anderson assay never trains for a held-out MD Anderson cohort | label-free adjustment; the two MD Anderson cohorts are the same patients |
| 2026-12-14 | Impurity importance with prevalence / abundance context; permutation importance dropped | training-set permutation importance was identically 0 (training AUC 1.0) |

## RESULTS paragraph (cite as [cc3])

As a batch-aware check without the AGP reference, the five cohorts' genus tables were merged (2,757 genera with prevalence >= 10% among 1,041 patients) and adjusted with MMUPHin 1.22.0 `adjust_batch` (batch = cohort). The cohort term in a Bray-Curtis PERMANOVA fell from R2 = 0.187 to 0.043 (both p = 0.001; with three shotgun cohorts alone it had fallen from 0.072 to 0.004): with 16S and shotgun cohorts in one table the adjustment no longer removes the cohort/assay effect. Response explained R2 = 0.002 before and after (p = 0.058 / 0.059) on 818 labelled patients. `discrete_discover` found no supported discrete structure: prediction strength at K = 2 was 0.60-0.84 on adjusted distances (0.56-0.87 unadjusted) and below 0.55 for every K >= 3 in every cohort, with external validation <= 0.76 at K = 2 and <= 0.58 beyond. A leave-one-cohort-out random forest on CLR genus profiles was at chance in every cohort: held-out AUC 0.52, 0.45, 0.48, 0.53, 0.45 (UPMC adjuvant, UPMC advanced, PRIMM, MD Anderson 16S, MD Anderson WGS) unadjusted; 0.61 (0.43-0.78), 0.46, 0.50, 0.48, 0.50 MMUPHin-adjusted; 0.48, 0.43, 0.53, 0.51, 0.49 on the 277 AGP features; within-cohort CV 0.54, 0.48, 0.43, 0.55, 0.49. With the three shotgun cohorts only, the earlier run had reached 0.80 (0.66-0.92) for held-out UPMC adjuvant on adjusted features (trained mainly on the sibling UPMC cohort); adding MD Anderson to the training set removed it. The top impurity-importance genera are low-abundance or sporadic taxa [cc3].
