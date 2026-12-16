# Step 8 - UPF Q1 / Q4 respondents on the enzyme-microbiotype maps (cohort primary; figure-only step + counts table)

Samples: 9,127; UPF % energy respondents (quartiles within FFQ protocol, step-7 cut): 2,455 (Q1 617, Q2 616, Q3 611, Q4 611); baseline Q4 share 24.9 %, Q1 share 25.1 %. Matrix = scoreable ECs only: core 5 of 10 (3.2.1.111, 3.2.1.217, 3.2.1.49, 3.2.1.63, 4.2.2.15 absent from PICRUSt2), LPS 10 of 11 (LpxT absent).

Clusterings drawn (the step-6.3 maps): core K = 2, 4, 8, 9, 14; broad K = 2, 4, 6, 8, 13, 15; lps K = 2, 4, 8, 14, 15 - 16 figures, 32 panels.
Q4-vs-Q1 tests quoted from steps 7 / 7.2 for broad_K6, broad_K8, broad_K13, broad_K15, core_K2, core_K4, core_K8, core_K9, core_K14, lps_K4, lps_K8, lps_K14, lps_K15; broad_K2, broad_K4, lps_K2 were not tested there and show the composition only.
Count check: the per-component n_Q1 / n_Q4 / n respondents recomputed here agree with the step-7 / 7.2 tables in all tested components (0 mismatches).

## Components with q_BH < 0.05 (steps 7 / 7.2, UPF % energy Q4 vs Q1)

| clustering | component | n samples | n respondents | n Q1 | n Q4 | Q1 share | Q4 share (Wilson CI) | OR Q4 vs Q1 (Woolf CI) | q_BH | source |
|---|---|---|---|---|---|---|---|---|---|---|
| broad_K6 | EM6 | 661 | 192 | 34 | 64 | 17.7 % | 33.3 % (27.0-40.3) | 2.01 (1.30-3.09) | 0.009 | step 7 |
| broad_K8 | EM7 | 622 | 180 | 31 | 57 | 17.2 % | 31.7 % (25.3-38.8) | 1.94 (1.24-3.06) | 0.031 | step 7 |

## Per clustering: components with the highest and lowest Q4 share

| clustering | n assigned | respondents | highest Q4 share | lowest Q4 share | test source |
|---|---|---|---|---|---|
| core_K2 | 9,127 | 2,455 | EM1 25.2 % | EM2 23.8 % | step 7 |
| core_K4 | 9,127 | 2,455 | EM3 26.8 % | EM4 21.9 % | step 7 |
| core_K8 | 9,127 | 2,455 | EM8 44.4 % | EM7 19.0 % | step 7 |
| core_K9 | 9,127 | 2,455 | EM9 44.4 % | EM7 15.3 % | step 7.2 |
| core_K14 | 9,127 | 2,455 | EM14 44.4 % | EM9 16.5 % | step 7.2 |
| broad_K2 | 9,127 | 2,455 | EM1 25.4 % | EM2 23.9 % | not tested (composition only) |
| broad_K4 | 9,127 | 2,455 | EM4 26.8 % | EM3 22.8 % | not tested (composition only) |
| broad_K6 | 9,127 | 2,455 | EM6 33.3 % | EM2 22.2 % | step 7 |
| broad_K8 | 9,127 | 2,455 | EM7 31.7 % | EM2 21.5 % | step 7 |
| broad_K13 | 9,127 | 2,455 | EM11 34.0 % | EM4 19.4 % | step 7.2 |
| broad_K15 | 9,127 | 2,455 | EM15 35.0 % | EM3 20.3 % | step 7.2 |
| lps_K2 | 9,127 | 2,455 | EM1 25.1 % | EM2 24.3 % | not tested (composition only) |
| lps_K4 | 9,127 | 2,455 | EM3 27.2 % | EM2 24.0 % | step 7 |
| lps_K8 | 9,127 | 2,455 | EM6 30.4 % | EM8 16.9 % | step 7 |
| lps_K14 | 9,127 | 2,455 | EM7 29.9 % | EM13 11.4 % | step 7.2 |
| lps_K15 | 9,127 | 2,455 | EM5 33.2 % | EM11 16.4 % | step 7.2 |

## Full table

`upf_extremes_by_component.csv`: one row per matrix x K x component - n_samples, n_respondents (all four quartiles), n_Q1, n_Q4, Q1 / Q4 shares of the component's respondents with Wilson 95 % CIs, the step-7 / 7.2 Q4-vs-Q1 odds ratio (Woolf CI), Fisher p, q_BH (within clustering) and CMH-on-protocol p (blank where the clustering was not tested), test_source.

## Figures

`upf_extremes_<matrix>_K<k>.{png,svg,pdf}` - (a) map: all samples grey, Q1 blue, Q4 red, boxed component labels at the component medians (same placement as step 6.3); (b) shares: Q4 (red) and Q1 (blue) share of each component's respondents, Wilson CI, dashed baselines, n per component, OR / CI / q_BH from steps 7 / 7.2 above the bars (* q < 0.05). Panels under `panels/`.

## Outputs

- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-8-upf-extremes-on-enzyme-maps/upf_extremes_<matrix>_K<k>.{png,svg,pdf}
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-8-upf-extremes-on-enzyme-maps/panels/ (+ README.md)
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-8-upf-extremes-on-enzyme-maps/upf_extremes_by_component.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-8-upf-extremes-on-enzyme-maps/figure_index.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-8-upf-extremes-on-enzyme-maps/variable_codebook.md / .csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-8-upf-extremes-on-enzyme-maps/commands.sh
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-8-upf-extremes-on-enzyme-maps/notes_for_docs.md

Run: 2026-12-15 17:05, 62 s, /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python.
