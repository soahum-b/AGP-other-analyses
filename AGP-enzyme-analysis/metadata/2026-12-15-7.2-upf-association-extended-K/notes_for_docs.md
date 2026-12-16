# notes_for_docs - 2026-12-15-7.2-upf-association-extended-K (cohort primary)

## README step row

| 7.2 | UPF association, extended K | `scp/2026-12-15-7.2-upf-association-extended-K/main.py` (step 7 / 29 / 29.2 helpers imported) | step-6.2 assignments (core K = 9..16, changed K*), step-7 tables for K = 2..8, step-4 scores | `metadata/2026-12-15-7.2-upf-association-extended-K/survival_by_K.csv` (K = 2..16 x 4 contrasts), `enrichment_per_cluster_extended.csv` (623 rows), `trend_per_cluster_extended.csv`, `global_tests_extended.csv`, 13 figures + panels |

## Decisions rows

| step-7 tables for K = 2..8 read, not recomputed | the K = 1..8 fits are identical (verified in step 6.2), so the results are the same by construction |
| broad / LPS K* retested only where step 6.2 changed them | unchanged K* are already in step 7 |

## METHODS paragraph

Extended K, UPF association. The step-7 procedures (Q4-vs-Q1 Fisher odds ratios with Benjamini-Hochberg and Cochran-Mantel-Haenszel adjustment, Cochran-Armitage trend across Q1-Q4, Q4-vs-rest and Q1-vs-rest odds ratios, global chi-square and Cramer's V) were applied to the core enzyme clusterings at K = 9-16 and to the broad / LPS clusterings at their step-6.2 K* where it differed from step 6, for all four contrasts; survival across K = 2-16 was tabulated together with the step-7 results.

## RESULTS paragraph

UPF % energy, core enzyme clusterings K = 2-16: global Q4-vs-Q1 Cramer's V ranged 0.031-0.126 (chi-square p 0.12-0.73) and the four-quartile V 0.025-0.080 (p 0.18-0.79); clusters surviving BH and CMH on protocol at any K: core_K16 EM9 (n 59, OR 0.43 0.24-0.75, q 0.049, CMH p 0.0038). Trend q < 0.05: lps_K15 EM5 (z +3.08, q 0.015, 20/21/26/33 %); lps_K15 EM11 (z -3.39, q 0.011, 43/30/11/16 %). Changed broad / LPS K*: broad_K13 Q4-vs-Q1 p 0.037 V 0.134, four-quartile p 0.041, 0 surviving; broad_K15 Q4-vs-Q1 p 0.062 V 0.137, four-quartile p 0.12, 0 surviving; lps_K14 Q4-vs-Q1 p 0.1 V 0.127, four-quartile p 0.27, 0 surviving; lps_K15 Q4-vs-Q1 p 0.12 V 0.128, four-quartile p 0.3, 0 surviving.

## Not run

Sensitivity branches noabx / noabx-all (no PICRUSt2 run).
