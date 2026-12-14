# notes_for_docs - cohort-comparison step 2 (2026-12-14-2-response-by-microbiotype)

Numbers from `metadata/2026-12-14-2-response-by-microbiotype/report.md` and CSVs (job 12508717, final: five cohorts, PI-adjudicated UPMC labels).

## README step row

| step | decision / action | output |
|---|---|---|
| `2026-12-14-2-response-by-microbiotype` | per cohort 2 x 2 (in group vs rest x responder vs non-responder), OR with Woolf CI and Fisher p, for every DMM component (both fits, K = 2, 4, 8, 10), the step-29 UPF direction of the patient's component (K = 2, 4, 10), the step-25 labels (formable in MDAnderson-16S only: OR 0.57, 0.12-2.78) and the UPF-pole score (dichotomised and per SD); DerSimonian-Laird random-effects meta across the five cohorts (hand-coded, = metafor to 4e-15); PFS Cox models (UPMC, MD Anderson); strict-baseline sensitivity; forest plots; McCulloch 2022 comparison | `or_per_cohort.csv`, `meta_random_effects.csv`, `pole_logistic.csv`, `pfs_cox.csv`, `fig_forest_upf_groupings.png`, `fig_forest_components_*.png`, report, codebook |

## Decisions rows

| date | decision | reason |
|---|---|---|
| 2026-12-14 | Primary analysis set = all labelled patients (UPMC adjuvant 62: 48 R / 14 NR; UPMC advanced 135: 86 / 49; PRIMM 161: 91 / 70; MD Anderson 16S 293: 193 / 100; MD Anderson WGS 167: 106 / 61); strict baseline (<= 0 d) is a sensitivity row (3 + 15 patients) | user decision 2026-12-13; UPMC responder = PI-adjudicated (step 5.2) |
| 2026-12-14 | Pooled estimates over all five cohorts count the 191 MD Anderson patients twice (two assays); the cohort-set meta of step 4 (S1 = three shotgun cohorts + MDAnderson-16S) is the one to quote | the two MD Anderson cohorts are the same patients |
| 2026-12-14 | A cohort enters a pooled estimate only when it has patients in both groups; 0.5 added to every cell of a table with a zero cell | Woolf / metafor `add = 0.5, to = "only0"` convention |

## RESULTS paragraph (cite as [cc2]; the cohort-set version is in [cc4])

Within each cohort the odds of response for patients whose stool fell in a given AGP component versus the rest were estimated with Woolf 95% CIs and Fisher's exact test and pooled by DerSimonian-Laird random-effects meta-analysis (cross-checked with metafor::rma, maximum difference 4.4e-15). Across all five cohorts (818 labelled patients, MD Anderson counted by both assays) response was not enriched in UPF-depleted communities: OR 1.21 (95% CI 0.88-1.66) at K = 2, 1.16 (0.83-1.62) at K = 4, 1.10 (0.75-1.63) at K = 10, I2 <= 37%; UPF-low-like vs UPF-high-like by the dichotomised pole score 1.29 (0.94-1.76; JSD twin 1.03, 0.71-1.50). Of 58 meta-analyses with k >= 2 cohorts, six components reached nominal p < 0.05 (primary K = 8 MT6 0.59, 0.37-0.94, n = 89; primary K = 10 MT1 1.64, 1.06-2.54, n = 130; noabx K = 10 MT1 1.56, 1.01-2.39; and three components of 20-23 patients with OR 0.26-0.28), none at a level that survives the number of tests, and none in the shotgun-concentrated MT6/MT7 pair (0.92 and 1.19 in the three shotgun cohorts). PFS (UPMC and MD Anderson, pooled k <= 4) showed no association with any grouping (pooled HR 0.32-1.19, all p > 0.26) [cc2].
