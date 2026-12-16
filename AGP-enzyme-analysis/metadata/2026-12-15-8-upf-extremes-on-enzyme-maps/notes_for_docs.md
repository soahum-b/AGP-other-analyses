# notes_for_docs - step 2026-12-15-8-upf-extremes-on-enzyme-maps

Numbers from `metadata/2026-12-15-8-upf-extremes-on-enzyme-maps/report.md` and `upf_extremes_by_component.csv`.

## README step row

| step | decision / action | output |
|---|---|---|
| `2026-12-15-8-upf-extremes-on-enzyme-maps` | figure-only: for each step-6.3 clustering (core K 2/4/8/9/14; broad K 2/4/6/8/13/15; lps K 2/4/8/14/15) the UPF % energy Q1 (blue) / Q4 (red) respondents on the step-26 t-UMAP with boxed component labels, and the Q4 / Q1 share per component (Wilson CI, baseline dashed, n) with the step-7 / 7.2 Q4-vs-Q1 OR; counts recomputed from the labels and checked against steps 7 / 7.2 (0 mismatches); no new test | `upf_extremes_<matrix>_K<k>.{png,svg,pdf}` (16 figures, 32 panels), `upf_extremes_by_component.csv`, `figure_index.csv`, report, codebook |

## Decisions rows

| date | decision | reason |
|---|---|---|
| 2026-12-15 | Shares in panel (b) use all four quartiles of the component's respondents as denominator (Q4 share + Q1 share < 100 %), baseline = cohort share (Q4 24.9 %, Q1 25.1 %) | the step-7 q4_share (Q4 / (Q1 + Q4)) and q1_share are complementary and would show one number twice |
| 2026-12-15 | broad K 2 / 4 and LPS K 2 show the composition only | not tested in steps 7 / 7.2; this step runs no test |

## METHODS paragraph

UPF extremes on the enzyme maps. For every enzyme clustering drawn in step 6.3 the UPF % energy Q1 and Q4 respondents (quartiles within FFQ protocol, n = 2,455 respondents) were overlaid on the step-26 genus-level t-UMAP with the DMM components marked by boxed labels at their medians, and the Q1 and Q4 share of each component's respondents was shown with Wilson 95 % CIs against the cohort baseline; the Q4-vs-Q1 odds ratios and q_BH values shown are those of steps 7 / 7.2 (no statistic was recomputed; the per-component counts were re-derived from the sample labels and matched the step-7 / 7.2 tables exactly).

## RESULTS sentence

Components with q_BH < 0.05 (UPF % energy, Q4 vs Q1): broad_K6 EM6 (Q4 share 33.3 % vs Q1 17.7 %, OR 2.01, 1.30-3.09, q = 0.009); broad_K8 EM7 (Q4 share 31.7 % vs Q1 17.2 %, OR 1.94, 1.24-3.06, q = 0.031)
