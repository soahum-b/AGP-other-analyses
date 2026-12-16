# notes_for_docs - cohort-comparison step 6 (2026-12-15-6-response-by-enzyme-microbiotype)

Numbers from `metadata/2026-12-15-6-response-by-enzyme-microbiotype/report.md` and CSVs.

## README step row

| step | decision / action | output |
|---|---|---|
| `2026-12-15-6-response-by-enzyme-microbiotype` | responders vs non-responders by enzyme microbiotype (step 5; core K 2 / 4 / 8 / 14, broad K 6 / 13, LPS K 4 / 14): per cohort Fisher / Woolf OR with BH within clustering, S1 pooled logistic with cohort fixed effect, DL meta for components in >= 3 cohorts (= metafor to 3.3e-15); UPF-enriched enzyme clusters (broad K6 EM6, broad K8 EM7) vs rest; inferred mucin-core / broad / LPS scores by response (Mann-Whitney, pooled per-SD logistic); strict-baseline sensitivity; forests, box plots, R / NR maps | `response_by_enzyme_component.csv`, `pooled_logistic_enzyme.csv`, `meta_random_effects_enzyme.csv`, `score_by_response.csv`, figures, report, codebook |

## Decisions rows

| date | decision | reason |
|---|---|---|
| 2026-12-15 | S1 (three shotgun cohorts + MD Anderson 16S) is the pooled set to quote; ALL5 given for completeness | the two MD Anderson cohorts are the same patients (step-2 / step-4 convention) |
| 2026-12-15 | The step-5 calibration verdict is carried on every row; K >= 8 results are exploratory where the verdict is not 'trusted' | genus-level inference reproduces the fine AGP components imperfectly (step 5) |
| 2026-12-15 | DL meta only for components with >= 3 informative cohorts | task specification; two-cohort pools are unstable |

## RESULTS paragraph (cite as [cc6])

In the S1 pooled logistic models (65 component-vs-rest tests across the eight clusterings), 2 reached nominal p < 0.05 and 0 survived BH within its clustering. UPF-enriched enzyme clusters vs rest (S1 pooled): UPF-enriched enzyme cluster broad_K6 EM6 not estimable (n in = 0); UPF-enriched enzyme cluster broad_K8 EM7 not estimable (n in = 0); UPF-enriched enzyme clusters not estimable (n in = 0). Inferred scores (S1 pooled OR per within-cohort SD): mucin_core_score 1.07 (0.91-1.25), p = 0.44; mucin_broad_score 1.08 (0.92-1.27), p = 0.35; lps_score 0.89 (0.75-1.05), p = 0.15.
