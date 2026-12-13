# Step 27 - low-K check: embedding maps and diet per component, K = 2..10

Coordinates: step-26 t-UMAP. Components: step-23 DMM assignments at every K (step-25 `assignments_all_K.csv`). Respondents with UPF % energy: 3,570 (cohort median 25.9%); with UPF % weight: 3,570 (median 7.1%; excl. beverages 14.9%); with HEI: 4,198.

## Per K and UPF definition (Kruskal-Wallis across components; Cramer's V of Q1 vs Q4 membership; ARI between consecutive K)
| UPF definition | K | smallest component | n respondents | Kruskal-Wallis p, UPF | Kruskal-Wallis p, HEI | Cramer's V Q1 vs Q4 | ARI vs K-1 |
|---|---|---|---|---|---|---|---|
| energy | 2 | 6,991 | 3,570 | 8.6e-14 | 5.9e-05 | 0.126 | 0.000 |
| energy | 3 | 1,898 | 3,570 | 1.7e-13 | 7.5e-05 | 0.124 | 0.740 |
| energy | 4 | 1,665 | 3,570 | 3.5e-13 | 0.0012 | 0.142 | 0.509 |
| energy | 5 | 1,546 | 3,570 | 1.8e-14 | 0.025 | 0.156 | 0.640 |
| energy | 6 | 1,498 | 3,570 | 1.5e-17 | 0.0027 | 0.159 | 0.563 |
| energy | 7 | 1,316 | 3,570 | 1.7e-16 | 9.3e-19 | 0.159 | 0.700 |
| energy | 8 | 920 | 3,570 | 9.4e-18 | 2.9e-06 | 0.163 | 0.483 |
| energy | 9 | 916 | 3,570 | 1.6e-18 | 1.7e-09 | 0.165 | 0.666 |
| energy | 10 | 864 | 3,570 | 1.3e-21 | 3.4e-08 | 0.188 | 0.753 |
| weight | 2 | 6,991 | 3,570 | 2.1e-12 | 5.9e-05 | 0.132 | 0.000 |
| weight | 3 | 1,898 | 3,570 | 3.8e-13 | 7.5e-05 | 0.133 | 0.740 |
| weight | 4 | 1,665 | 3,570 | 6.1e-12 | 0.0012 | 0.149 | 0.509 |
| weight | 5 | 1,546 | 3,570 | 2.1e-13 | 0.025 | 0.157 | 0.640 |
| weight | 6 | 1,498 | 3,570 | 4.3e-16 | 0.0027 | 0.154 | 0.563 |
| weight | 7 | 1,316 | 3,570 | 3.6e-15 | 9.3e-19 | 0.148 | 0.700 |
| weight | 8 | 920 | 3,570 | 1.3e-17 | 2.9e-06 | 0.164 | 0.483 |
| weight | 9 | 916 | 3,570 | 1.3e-19 | 1.7e-09 | 0.178 | 0.666 |
| weight | 10 | 864 | 3,570 | 1.6e-21 | 3.4e-08 | 0.188 | 0.753 |
| weight_excl_beverages | 2 | 6,991 | 3,569 | 3.7e-12 | 5.9e-05 | 0.130 | 0.000 |
| weight_excl_beverages | 3 | 1,898 | 3,569 | 1e-11 | 7.5e-05 | 0.133 | 0.740 |
| weight_excl_beverages | 4 | 1,665 | 3,569 | 5.6e-11 | 0.0012 | 0.151 | 0.509 |
| weight_excl_beverages | 5 | 1,546 | 3,569 | 1.6e-13 | 0.025 | 0.165 | 0.640 |
| weight_excl_beverages | 6 | 1,498 | 3,569 | 2.9e-16 | 0.0027 | 0.168 | 0.563 |
| weight_excl_beverages | 7 | 1,316 | 3,569 | 1.8e-15 | 9.3e-19 | 0.161 | 0.700 |
| weight_excl_beverages | 8 | 920 | 3,569 | 2.1e-16 | 2.9e-06 | 0.172 | 0.483 |
| weight_excl_beverages | 9 | 916 | 3,569 | 3.1e-18 | 1.7e-09 | 0.182 | 0.666 |
| weight_excl_beverages | 10 | 864 | 3,569 | 5.1e-21 | 3.4e-08 | 0.196 | 0.753 |

## Components at K = 2..5: size, UPF share (median, IQR) and share of the UPF extremes, per definition
| UPF definition | K | component | n | n FFQ | UPF median (IQR) | HEI median | % of all Q1 | % of all Q4 | Q4 within | Q1 within |
|---|---|---|---|---|---|---|---|---|---|---|
| energy | 2 | MT1 | 8,487 | 2061 | 24.0 (15.0-34.3) | 72.0 | 62 | 49 | 21% | 27% |
| energy | 2 | MT2 | 6,991 | 1509 | 28.6 (17.5-39.8) | 71.8 | 38 | 51 | 30% | 23% |
| energy | 3 | MT1 | 7,020 | 1642 | 23.8 (14.6-33.9) | 71.8 | 49 | 38 | 21% | 27% |
| energy | 3 | MT2 | 6,560 | 1385 | 28.5 (17.5-40.0) | 71.7 | 35 | 47 | 30% | 23% |
| energy | 3 | MT3 | 1,898 | 543 | 26.3 (17.1-36.2) | 72.9 | 16 | 15 | 24% | 26% |
| energy | 4 | MT1 | 5,824 | 1409 | 23.5 (14.4-33.6) | 71.6 | 44 | 31 | 20% | 28% |
| energy | 4 | MT2 | 4,936 | 1086 | 28.1 (17.6-39.3) | 72.1 | 27 | 37 | 30% | 23% |
| energy | 4 | MT3 | 3,053 | 598 | 27.9 (16.5-39.0) | 71.6 | 16 | 20 | 29% | 24% |
| energy | 4 | MT4 | 1,665 | 477 | 27.0 (17.6-36.6) | 72.8 | 13 | 13 | 24% | 24% |
| energy | 5 | MT1 | 4,357 | 965 | 28.1 (17.7-39.1) | 72.2 | 24 | 32 | 30% | 23% |
| energy | 5 | MT2 | 4,187 | 999 | 23.0 (13.8-32.5) | 71.1 | 33 | 20 | 18% | 30% |
| energy | 5 | MT3 | 2,782 | 631 | 25.1 (15.6-36.7) | 72.4 | 18 | 18 | 26% | 25% |
| energy | 5 | MT4 | 2,606 | 524 | 28.8 (17.6-40.0) | 71.8 | 13 | 18 | 31% | 22% |
| energy | 5 | MT5 | 1,546 | 451 | 27.3 (17.8-36.6) | 72.7 | 12 | 12 | 23% | 24% |
| weight | 2 | MT1 | 8,487 | 2061 | 6.5 (3.5-11.3) | 72.0 | 61 | 48 | 20% | 27% |
| weight | 2 | MT2 | 6,991 | 1509 | 8.1 (4.2-14.5) | 71.8 | 39 | 52 | 31% | 24% |
| weight | 3 | MT1 | 7,020 | 1642 | 6.3 (3.4-10.8) | 71.8 | 50 | 38 | 21% | 28% |
| weight | 3 | MT2 | 6,560 | 1385 | 8.1 (4.2-14.7) | 71.7 | 36 | 49 | 31% | 23% |
| weight | 3 | MT3 | 1,898 | 543 | 7.6 (4.2-12.8) | 72.9 | 15 | 13 | 21% | 25% |
| weight | 4 | MT1 | 5,824 | 1409 | 6.1 (3.3-10.6) | 71.6 | 44 | 31 | 20% | 28% |
| weight | 4 | MT2 | 4,936 | 1086 | 8.0 (4.1-13.8) | 72.1 | 28 | 34 | 28% | 23% |
| weight | 4 | MT3 | 3,053 | 598 | 7.8 (4.2-14.2) | 71.6 | 15 | 23 | 34% | 23% |
| weight | 4 | MT4 | 1,665 | 477 | 7.6 (4.3-13.2) | 72.8 | 13 | 12 | 22% | 25% |
| weight | 5 | MT1 | 4,357 | 965 | 7.9 (4.1-13.4) | 72.2 | 25 | 30 | 27% | 23% |
| weight | 5 | MT2 | 4,187 | 999 | 5.9 (3.2-10.3) | 71.1 | 33 | 20 | 18% | 30% |
| weight | 5 | MT3 | 2,782 | 631 | 7.0 (3.5-12.3) | 72.4 | 17 | 19 | 26% | 25% |
| weight | 5 | MT4 | 2,606 | 524 | 8.0 (4.4-14.5) | 71.8 | 13 | 20 | 34% | 23% |
| weight | 5 | MT5 | 1,546 | 451 | 7.8 (4.5-13.2) | 72.7 | 12 | 11 | 22% | 24% |
| weight_excl_beverages | 2 | MT1 | 8,487 | 2061 | 13.9 (7.8-21.3) | 72.0 | 62 | 49 | 21% | 27% |
| weight_excl_beverages | 2 | MT2 | 6,991 | 1508 | 16.5 (9.3-25.3) | 71.8 | 38 | 51 | 30% | 23% |
| weight_excl_beverages | 3 | MT1 | 7,020 | 1642 | 13.7 (7.6-20.9) | 71.8 | 50 | 39 | 21% | 28% |
| weight_excl_beverages | 3 | MT2 | 6,560 | 1384 | 16.4 (9.3-25.2) | 71.7 | 35 | 47 | 31% | 23% |
| weight_excl_beverages | 3 | MT3 | 1,898 | 543 | 15.5 (8.9-23.7) | 72.9 | 15 | 14 | 23% | 25% |
| weight_excl_beverages | 4 | MT1 | 5,824 | 1409 | 13.4 (7.5-20.6) | 71.6 | 44 | 32 | 20% | 29% |
| weight_excl_beverages | 4 | MT2 | 4,936 | 1085 | 15.9 (9.0-25.4) | 72.1 | 28 | 36 | 29% | 23% |
| weight_excl_beverages | 4 | MT3 | 3,053 | 598 | 16.1 (9.1-24.3) | 71.6 | 14 | 21 | 31% | 21% |
| weight_excl_beverages | 4 | MT4 | 1,665 | 477 | 15.8 (9.0-23.3) | 72.8 | 14 | 12 | 22% | 26% |
| weight_excl_beverages | 5 | MT1 | 4,357 | 965 | 15.9 (9.3-25.2) | 72.2 | 25 | 32 | 29% | 23% |
| weight_excl_beverages | 5 | MT2 | 4,187 | 999 | 13.0 (7.2-20.1) | 71.1 | 33 | 21 | 19% | 30% |
| weight_excl_beverages | 5 | MT3 | 2,782 | 630 | 14.2 (7.9-22.1) | 72.4 | 18 | 17 | 23% | 26% |
| weight_excl_beverages | 5 | MT4 | 2,606 | 524 | 17.1 (9.6-25.3) | 71.8 | 12 | 19 | 33% | 20% |
| weight_excl_beverages | 5 | MT5 | 1,546 | 451 | 16.2 (9.6-23.5) | 72.7 | 12 | 11 | 22% | 25% |

Reading: a component that is a 'UPF type' would hold a large share of all Q4 respondents and few Q1 (or the reverse) and have a median far from the cohort median; Kruskal-Wallis p tests whether UPF differs at all across components; ARI vs K-1 near 1 means adding a component barely changes the partition.

Figures: `tumap_components_by_K.png` (components by K), `tumap_phenograph_upf_hei.png` (Phenograph, UPF % energy and HEI quartiles, UPF % energy continuous), `tumap_upf_weight.png` (UPF by weight, with and without beverages).

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-12-27-lowk-embedding-figures/tumap_components_by_K.png
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-12-27-lowk-embedding-figures/tumap_phenograph_upf_hei.png
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-12-27-lowk-embedding-figures/tumap_upf_weight.png
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-12-27-lowk-embedding-figures/component_diet_by_K.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-12-27-lowk-embedding-figures/k_summary.csv
