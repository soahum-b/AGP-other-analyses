# Step 27 - low-K check: embedding maps and diet per component, K = 2..10

Coordinates: step-26 t-UMAP. Components: step-23 DMM assignments at every K (step-25 `assignments_all_K.csv`). Respondents with UPF % energy: 2,455 (cohort median 24.8%); with UPF % weight: 2,455 (median 6.7%; excl. beverages 14.3%); with HEI: 2,576.

## Per K and UPF definition (Kruskal-Wallis across components; Cramer's V of Q1 vs Q4 membership; ARI between consecutive K)
| UPF definition | K | smallest component | n respondents | Kruskal-Wallis p, UPF | Kruskal-Wallis p, HEI | Cramer's V Q1 vs Q4 | ARI vs K-1 |
|---|---|---|---|---|---|---|---|
| energy | 2 | 4,527 | 2,455 | 1.5e-07 | 0.00011 | 0.095 | 0.000 |
| energy | 3 | 1,117 | 2,455 | 2.3e-05 | 0.0001 | 0.071 | 0.650 |
| energy | 4 | 1,039 | 2,455 | 5.6e-07 | 0.0048 | 0.114 | 0.499 |
| energy | 5 | 961 | 2,455 | 4.7e-06 | 0.0057 | 0.097 | 0.662 |
| energy | 6 | 959 | 2,455 | 2.9e-05 | 9e-05 | 0.097 | 0.499 |
| energy | 7 | 919 | 2,455 | 3e-05 | 1.9e-05 | 0.091 | 0.739 |
| energy | 8 | 542 | 2,455 | 4.2e-05 | 0.0015 | 0.096 | 0.557 |
| energy | 9 | 489 | 2,455 | 4.5e-05 | 3.1e-07 | 0.103 | 0.501 |
| energy | 10 | 495 | 2,455 | 3.5e-08 | 4.7e-06 | 0.146 | 0.613 |
| weight | 2 | 4,527 | 2,455 | 1.2e-07 | 0.00011 | 0.111 | 0.000 |
| weight | 3 | 1,117 | 2,455 | 1e-05 | 0.0001 | 0.087 | 0.650 |
| weight | 4 | 1,039 | 2,455 | 1.2e-05 | 0.0048 | 0.098 | 0.499 |
| weight | 5 | 961 | 2,455 | 2.2e-05 | 0.0057 | 0.091 | 0.662 |
| weight | 6 | 959 | 2,455 | 0.00013 | 9e-05 | 0.081 | 0.499 |
| weight | 7 | 919 | 2,455 | 2.6e-06 | 1.9e-05 | 0.116 | 0.739 |
| weight | 8 | 542 | 2,455 | 3.4e-06 | 0.0015 | 0.097 | 0.557 |
| weight | 9 | 489 | 2,455 | 3.1e-05 | 3.1e-07 | 0.095 | 0.501 |
| weight | 10 | 495 | 2,455 | 2e-08 | 4.7e-06 | 0.128 | 0.613 |
| weight_excl_beverages | 2 | 4,527 | 2,455 | 1e-06 | 0.00011 | 0.112 | 0.000 |
| weight_excl_beverages | 3 | 1,117 | 2,455 | 9.1e-05 | 0.0001 | 0.093 | 0.650 |
| weight_excl_beverages | 4 | 1,039 | 2,455 | 1.1e-05 | 0.0048 | 0.126 | 0.499 |
| weight_excl_beverages | 5 | 961 | 2,455 | 5.7e-06 | 0.0057 | 0.131 | 0.662 |
| weight_excl_beverages | 6 | 959 | 2,455 | 3.3e-05 | 9e-05 | 0.113 | 0.499 |
| weight_excl_beverages | 7 | 919 | 2,455 | 3.7e-05 | 1.9e-05 | 0.118 | 0.739 |
| weight_excl_beverages | 8 | 542 | 2,455 | 2.8e-05 | 0.0015 | 0.111 | 0.557 |
| weight_excl_beverages | 9 | 489 | 2,455 | 1e-05 | 3.1e-07 | 0.131 | 0.501 |
| weight_excl_beverages | 10 | 495 | 2,455 | 5.2e-10 | 4.7e-06 | 0.164 | 0.613 |

## Components at K = 2..5: size, UPF share (median, IQR) and share of the UPF extremes, per definition
| UPF definition | K | component | n | n FFQ | UPF median (IQR) | HEI median | % of all Q1 | % of all Q4 | Q4 within | Q1 within |
|---|---|---|---|---|---|---|---|---|---|---|
| energy | 2 | MT1 | 4,600 | 1163 | 26.9 (17.0-38.3) | 73.0 | 44 | 54 | 28% | 24% |
| energy | 2 | MT2 | 4,527 | 1292 | 23.5 (14.6-33.9) | 74.4 | 56 | 46 | 22% | 27% |
| energy | 3 | MT1 | 4,129 | 1150 | 23.6 (14.4-33.9) | 74.2 | 49 | 42 | 22% | 26% |
| energy | 3 | MT2 | 3,881 | 964 | 26.6 (17.0-38.2) | 72.6 | 38 | 44 | 28% | 24% |
| energy | 3 | MT3 | 1,117 | 341 | 25.4 (16.9-36.6) | 74.4 | 14 | 14 | 25% | 25% |
| energy | 4 | MT1 | 3,137 | 875 | 23.2 (13.9-32.6) | 74.5 | 39 | 29 | 20% | 28% |
| energy | 4 | MT2 | 2,928 | 763 | 26.2 (16.3-38.1) | 73.3 | 29 | 34 | 27% | 23% |
| energy | 4 | MT3 | 2,023 | 496 | 27.5 (17.2-38.2) | 72.8 | 19 | 24 | 30% | 24% |
| energy | 4 | MT4 | 1,039 | 321 | 25.4 (16.9-35.7) | 74.1 | 13 | 12 | 24% | 25% |
| energy | 5 | MT1 | 2,635 | 683 | 25.7 (16.1-37.0) | 73.7 | 26 | 29 | 26% | 23% |
| energy | 5 | MT2 | 2,228 | 617 | 22.9 (13.6-32.3) | 74.6 | 27 | 21 | 21% | 27% |
| energy | 5 | MT3 | 1,704 | 440 | 28.1 (17.9-38.8) | 72.4 | 17 | 22 | 30% | 23% |
| energy | 5 | MT4 | 1,599 | 417 | 24.6 (15.4-36.2) | 73.6 | 18 | 17 | 26% | 27% |
| energy | 5 | MT5 | 961 | 298 | 24.9 (16.8-35.9) | 74.0 | 12 | 11 | 22% | 26% |
| weight | 2 | MT1 | 4,600 | 1163 | 7.5 (4.0-13.0) | 73.0 | 44 | 55 | 29% | 24% |
| weight | 2 | MT2 | 4,527 | 1292 | 6.2 (3.4-10.3) | 74.4 | 56 | 45 | 21% | 27% |
| weight | 3 | MT1 | 4,129 | 1150 | 6.0 (3.3-10.5) | 74.2 | 49 | 42 | 22% | 27% |
| weight | 3 | MT2 | 3,881 | 964 | 7.4 (3.8-12.9) | 72.6 | 37 | 46 | 29% | 24% |
| weight | 3 | MT3 | 1,117 | 341 | 7.1 (4.1-12.4) | 74.4 | 14 | 12 | 22% | 25% |
| weight | 4 | MT1 | 3,137 | 875 | 5.9 (3.2-10.2) | 74.5 | 39 | 31 | 21% | 28% |
| weight | 4 | MT2 | 2,928 | 763 | 7.2 (3.8-12.1) | 73.3 | 29 | 33 | 26% | 23% |
| weight | 4 | MT3 | 2,023 | 496 | 7.1 (4.0-12.8) | 72.8 | 19 | 24 | 30% | 24% |
| weight | 4 | MT4 | 1,039 | 321 | 7.1 (4.1-12.4) | 74.1 | 13 | 12 | 22% | 26% |
| weight | 5 | MT1 | 2,635 | 683 | 7.0 (3.7-11.9) | 73.7 | 26 | 28 | 25% | 24% |
| weight | 5 | MT2 | 2,228 | 617 | 5.8 (3.1-9.7) | 74.6 | 27 | 21 | 21% | 28% |
| weight | 5 | MT3 | 1,704 | 440 | 7.4 (4.2-12.9) | 72.4 | 17 | 22 | 31% | 24% |
| weight | 5 | MT4 | 1,599 | 417 | 6.6 (3.3-11.6) | 73.6 | 17 | 17 | 25% | 26% |
| weight | 5 | MT5 | 961 | 298 | 7.2 (4.2-12.6) | 74.0 | 12 | 11 | 23% | 26% |
| weight_excl_beverages | 2 | MT1 | 4,600 | 1163 | 15.5 (8.7-23.8) | 73.0 | 44 | 55 | 29% | 23% |
| weight_excl_beverages | 2 | MT2 | 4,527 | 1292 | 13.3 (7.7-20.6) | 74.4 | 56 | 45 | 21% | 27% |
| weight_excl_beverages | 3 | MT1 | 4,129 | 1150 | 13.4 (7.6-20.7) | 74.2 | 49 | 41 | 22% | 26% |
| weight_excl_beverages | 3 | MT2 | 3,881 | 964 | 15.3 (8.6-23.4) | 72.6 | 37 | 46 | 29% | 23% |
| weight_excl_beverages | 3 | MT3 | 1,117 | 341 | 14.8 (8.5-22.8) | 74.4 | 15 | 13 | 23% | 26% |
| weight_excl_beverages | 4 | MT1 | 3,137 | 875 | 12.9 (7.3-20.2) | 74.5 | 40 | 31 | 21% | 28% |
| weight_excl_beverages | 4 | MT2 | 2,928 | 763 | 15.0 (8.6-23.4) | 73.3 | 28 | 33 | 27% | 22% |
| weight_excl_beverages | 4 | MT3 | 2,023 | 496 | 15.6 (9.4-23.3) | 72.8 | 18 | 24 | 30% | 22% |
| weight_excl_beverages | 4 | MT4 | 1,039 | 321 | 14.5 (8.4-22.6) | 74.1 | 14 | 12 | 22% | 27% |
| weight_excl_beverages | 5 | MT1 | 2,635 | 683 | 14.8 (8.6-23.3) | 73.7 | 26 | 29 | 26% | 24% |
| weight_excl_beverages | 5 | MT2 | 2,228 | 617 | 12.8 (7.1-20.2) | 74.6 | 28 | 22 | 22% | 28% |
| weight_excl_beverages | 5 | MT3 | 1,704 | 440 | 16.4 (9.6-24.6) | 72.4 | 15 | 23 | 32% | 20% |
| weight_excl_beverages | 5 | MT4 | 1,599 | 417 | 13.7 (7.7-20.9) | 73.6 | 18 | 15 | 22% | 26% |
| weight_excl_beverages | 5 | MT5 | 961 | 298 | 14.8 (8.4-22.6) | 74.0 | 13 | 10 | 21% | 28% |

Reading: a component that is a 'UPF type' would hold a large share of all Q4 respondents and few Q1 (or the reverse) and have a median far from the cohort median; Kruskal-Wallis p tests whether UPF differs at all across components; ARI vs K-1 near 1 means adding a component barely changes the partition.

Figures: `tumap_components_by_K.png` (components by K), `tumap_phenograph_upf_hei.png` (Phenograph, UPF % energy and HEI quartiles, UPF % energy continuous), `tumap_upf_weight.png` (UPF by weight, with and without beverages).

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-12-27-lowk-embedding-figures/tumap_components_by_K.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-12-27-lowk-embedding-figures/tumap_phenograph_upf_hei.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-12-27-lowk-embedding-figures/tumap_upf_weight.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-12-27-lowk-embedding-figures/component_diet_by_K.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-12-27-lowk-embedding-figures/k_summary.csv
