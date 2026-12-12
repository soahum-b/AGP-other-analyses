# Step 27 - low-K check: embedding maps and diet per component, K = 2..10

Coordinates: step-26 t-UMAP. Components: step-23 DMM assignments at every K (step-25 `assignments_all_K.csv`). Respondents with UPF % energy: 1,508 (cohort median 21.2%); with UPF % weight: 1,630 (median 5.2%; excl. beverages 11.7%); with HEI: 1,630.

## Per K and UPF definition (Kruskal-Wallis across components; Cramer's V of Q1 vs Q4 membership; ARI between consecutive K)
| UPF definition | K | smallest component | n respondents | Kruskal-Wallis p, UPF | Kruskal-Wallis p, HEI | Cramer's V Q1 vs Q4 | ARI vs K-1 |
|---|---|---|---|---|---|---|---|
| energy | 2 | 4,490 | 1,508 | 0.0069 | 3.1e-06 | 0.055 | 0.000 |
| energy | 3 | 1,128 | 1,508 | 0.0077 | 3.8e-07 | 0.075 | 0.668 |
| energy | 4 | 1,040 | 1,508 | 0.00044 | 9.9e-05 | 0.123 | 0.490 |
| energy | 5 | 967 | 1,508 | 0.012 | 6.4e-05 | 0.091 | 0.670 |
| energy | 6 | 959 | 1,508 | 0.061 | 2.9e-07 | 0.096 | 0.494 |
| energy | 7 | 918 | 1,508 | 0.067 | 4e-07 | 0.099 | 0.733 |
| energy | 8 | 827 | 1,508 | 0.053 | 1.5e-08 | 0.109 | 0.551 |
| energy | 9 | 491 | 1,508 | 0.096 | 2.3e-07 | 0.117 | 0.763 |
| energy | 10 | 495 | 1,508 | 0.037 | 1.2e-07 | 0.140 | 0.613 |
| weight | 2 | 4,490 | 1,630 | 0.0018 | 3.1e-06 | 0.101 | 0.000 |
| weight | 3 | 1,128 | 1,630 | 0.00049 | 3.8e-07 | 0.115 | 0.668 |
| weight | 4 | 1,040 | 1,630 | 0.001 | 9.9e-05 | 0.128 | 0.490 |
| weight | 5 | 967 | 1,630 | 0.013 | 6.4e-05 | 0.131 | 0.670 |
| weight | 6 | 959 | 1,630 | 0.038 | 2.9e-07 | 0.115 | 0.494 |
| weight | 7 | 918 | 1,630 | 0.016 | 4e-07 | 0.122 | 0.733 |
| weight | 8 | 827 | 1,630 | 0.11 | 1.5e-08 | 0.123 | 0.551 |
| weight | 9 | 491 | 1,630 | 0.079 | 2.3e-07 | 0.134 | 0.763 |
| weight | 10 | 495 | 1,630 | 0.0044 | 1.2e-07 | 0.171 | 0.613 |
| weight_excl_beverages | 2 | 4,490 | 1,630 | 0.0024 | 3.1e-06 | 0.101 | 0.000 |
| weight_excl_beverages | 3 | 1,128 | 1,630 | 0.0011 | 3.8e-07 | 0.124 | 0.668 |
| weight_excl_beverages | 4 | 1,040 | 1,630 | 0.00077 | 9.9e-05 | 0.140 | 0.490 |
| weight_excl_beverages | 5 | 967 | 1,630 | 0.0018 | 6.4e-05 | 0.136 | 0.670 |
| weight_excl_beverages | 6 | 959 | 1,630 | 0.016 | 2.9e-07 | 0.124 | 0.494 |
| weight_excl_beverages | 7 | 918 | 1,630 | 0.046 | 4e-07 | 0.118 | 0.733 |
| weight_excl_beverages | 8 | 827 | 1,630 | 0.024 | 1.5e-08 | 0.139 | 0.551 |
| weight_excl_beverages | 9 | 491 | 1,630 | 0.043 | 2.3e-07 | 0.151 | 0.763 |
| weight_excl_beverages | 10 | 495 | 1,630 | 0.00088 | 1.2e-07 | 0.181 | 0.613 |

## Components at K = 2..5: size, UPF share (median, IQR) and share of the UPF extremes, per definition
| UPF definition | K | component | n | n FFQ | UPF median (IQR) | HEI median | % of all Q1 | % of all Q4 | Q4 within | Q1 within |
|---|---|---|---|---|---|---|---|---|---|---|
| energy | 2 | MT1 | 4,637 | 843 | 20.3 (12.6-29.4) | 74.9 | 56 | 51 | 23% | 26% |
| energy | 2 | MT2 | 4,490 | 665 | 22.6 (12.7-32.5) | 72.5 | 44 | 49 | 28% | 25% |
| energy | 3 | MT1 | 4,150 | 754 | 20.2 (12.3-29.3) | 74.7 | 52 | 45 | 22% | 26% |
| energy | 3 | MT2 | 3,849 | 570 | 22.8 (13.4-32.5) | 72.2 | 36 | 43 | 28% | 24% |
| energy | 3 | MT3 | 1,128 | 184 | 20.9 (14.8-31.7) | 75.5 | 12 | 13 | 26% | 24% |
| energy | 4 | MT1 | 3,114 | 580 | 19.7 (11.8-28.2) | 74.9 | 43 | 32 | 21% | 28% |
| energy | 4 | MT2 | 2,941 | 443 | 21.3 (12.8-30.4) | 72.4 | 29 | 29 | 24% | 25% |
| energy | 4 | MT3 | 2,032 | 317 | 23.9 (14.6-33.8) | 72.9 | 19 | 27 | 32% | 23% |
| energy | 4 | MT4 | 1,040 | 168 | 21.2 (15.0-32.1) | 75.1 | 10 | 12 | 27% | 22% |
| energy | 5 | MT1 | 2,635 | 403 | 20.8 (12.8-30.2) | 73.0 | 26 | 25 | 23% | 25% |
| energy | 5 | MT2 | 2,258 | 434 | 19.6 (11.9-28.8) | 75.3 | 31 | 25 | 22% | 27% |
| energy | 5 | MT3 | 1,691 | 261 | 23.9 (15.2-34.0) | 72.6 | 16 | 22 | 32% | 23% |
| energy | 5 | MT4 | 1,576 | 258 | 21.4 (12.5-30.8) | 73.0 | 17 | 17 | 25% | 26% |
| energy | 5 | MT5 | 967 | 152 | 20.8 (14.9-30.6) | 75.2 | 9 | 10 | 25% | 23% |
| weight | 2 | MT1 | 4,637 | 905 | 4.9 (2.6-7.9) | 74.9 | 56 | 46 | 21% | 25% |
| weight | 2 | MT2 | 4,490 | 725 | 5.5 (2.7-10.0) | 72.5 | 44 | 54 | 30% | 25% |
| weight | 3 | MT1 | 4,150 | 805 | 4.8 (2.5-7.8) | 74.7 | 52 | 41 | 21% | 27% |
| weight | 3 | MT2 | 3,849 | 626 | 5.6 (2.8-10.2) | 72.2 | 37 | 47 | 31% | 24% |
| weight | 3 | MT3 | 1,128 | 199 | 5.4 (3.1-8.3) | 75.5 | 11 | 11 | 23% | 22% |
| weight | 4 | MT1 | 3,114 | 624 | 4.7 (2.5-7.7) | 74.9 | 42 | 31 | 20% | 28% |
| weight | 4 | MT2 | 2,941 | 475 | 5.3 (2.7-9.1) | 72.4 | 29 | 32 | 27% | 25% |
| weight | 4 | MT3 | 2,032 | 353 | 5.7 (2.9-10.7) | 72.9 | 19 | 27 | 31% | 22% |
| weight | 4 | MT4 | 1,040 | 178 | 5.4 (3.0-8.1) | 75.1 | 10 | 10 | 22% | 23% |
| weight | 5 | MT1 | 2,635 | 432 | 5.1 (2.7-8.8) | 73.0 | 26 | 28 | 26% | 25% |
| weight | 5 | MT2 | 2,258 | 471 | 4.9 (2.5-7.7) | 75.3 | 32 | 23 | 20% | 28% |
| weight | 5 | MT3 | 1,691 | 288 | 5.6 (3.0-11.0) | 72.6 | 15 | 24 | 33% | 21% |
| weight | 5 | MT4 | 1,576 | 277 | 5.2 (2.5-8.3) | 73.0 | 18 | 16 | 23% | 26% |
| weight | 5 | MT5 | 967 | 162 | 5.3 (3.1-8.5) | 75.2 | 9 | 9 | 23% | 23% |
| weight_excl_beverages | 2 | MT1 | 4,637 | 905 | 11.2 (6.5-17.7) | 74.9 | 58 | 48 | 21% | 26% |
| weight_excl_beverages | 2 | MT2 | 4,490 | 725 | 12.5 (6.9-20.5) | 72.5 | 42 | 52 | 29% | 24% |
| weight_excl_beverages | 3 | MT1 | 4,150 | 805 | 11.0 (6.4-17.5) | 74.7 | 53 | 41 | 20% | 27% |
| weight_excl_beverages | 3 | MT2 | 3,849 | 626 | 12.8 (7.0-21.0) | 72.2 | 36 | 47 | 30% | 23% |
| weight_excl_beverages | 3 | MT3 | 1,128 | 199 | 11.3 (7.3-18.8) | 75.5 | 11 | 12 | 25% | 23% |
| weight_excl_beverages | 4 | MT1 | 3,114 | 624 | 10.8 (6.1-17.3) | 74.9 | 43 | 31 | 20% | 28% |
| weight_excl_beverages | 4 | MT2 | 2,941 | 475 | 11.9 (7.0-18.6) | 72.4 | 27 | 29 | 25% | 23% |
| weight_excl_beverages | 4 | MT3 | 2,032 | 353 | 13.3 (7.2-21.8) | 72.9 | 19 | 29 | 33% | 22% |
| weight_excl_beverages | 4 | MT4 | 1,040 | 178 | 11.2 (7.0-18.7) | 75.1 | 11 | 11 | 25% | 24% |
| weight_excl_beverages | 5 | MT1 | 2,635 | 432 | 11.9 (6.8-18.2) | 73.0 | 25 | 26 | 24% | 24% |
| weight_excl_beverages | 5 | MT2 | 2,258 | 471 | 10.7 (6.1-17.6) | 75.3 | 33 | 25 | 21% | 29% |
| weight_excl_beverages | 5 | MT3 | 1,691 | 288 | 13.5 (7.8-22.7) | 72.6 | 15 | 24 | 34% | 21% |
| weight_excl_beverages | 5 | MT4 | 1,576 | 277 | 11.4 (6.5-18.0) | 73.0 | 18 | 16 | 23% | 26% |
| weight_excl_beverages | 5 | MT5 | 967 | 162 | 11.1 (7.0-18.5) | 75.2 | 10 | 9 | 23% | 24% |

Reading: a component that is a 'UPF type' would hold a large share of all Q4 respondents and few Q1 (or the reverse) and have a median far from the cohort median; Kruskal-Wallis p tests whether UPF differs at all across components; ARI vs K-1 near 1 means adding a component barely changes the partition.

Figures: `tumap_components_by_K.png` (components by K), `tumap_phenograph_upf_hei.png` (Phenograph, UPF % energy and HEI quartiles, UPF % energy continuous), `tumap_upf_weight.png` (UPF by weight, with and without beverages).

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-12-27-lowk-embedding-figures/tumap_components_by_K.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-12-27-lowk-embedding-figures/tumap_phenograph_upf_hei.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-12-27-lowk-embedding-figures/tumap_upf_weight.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-12-27-lowk-embedding-figures/component_diet_by_K.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-12-27-lowk-embedding-figures/k_summary.csv
