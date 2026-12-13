# Step 27 - low-K check: embedding maps and diet per component, K = 2..10

Coordinates: step-26 t-UMAP. Components: step-23 DMM assignments at every K (step-25 `assignments_all_K.csv`). Respondents with UPF % energy: 3,340 (cohort median 25.9%); with UPF % weight: 3,340 (median 7.1%; excl. beverages 14.9%); with HEI: 3,484.

## Per K and UPF definition (Kruskal-Wallis across components; Cramer's V of Q1 vs Q4 membership; ARI between consecutive K)
| UPF definition | K | smallest component | n respondents | Kruskal-Wallis p, UPF | Kruskal-Wallis p, HEI | Cramer's V Q1 vs Q4 | ARI vs K-1 |
|---|---|---|---|---|---|---|---|
| energy | 2 | 6,102 | 3,340 | 1.5e-11 | 3e-08 | 0.123 | 0.000 |
| energy | 3 | 1,448 | 3,340 | 7.9e-11 | 7e-07 | 0.110 | 0.657 |
| energy | 4 | 1,340 | 3,340 | 9e-12 | 1e-06 | 0.151 | 0.553 |
| energy | 5 | 1,267 | 3,340 | 5e-14 | 3.1e-06 | 0.135 | 0.498 |
| energy | 6 | 1,217 | 3,340 | 9.9e-14 | 1.4e-06 | 0.137 | 0.621 |
| energy | 7 | 1,165 | 3,340 | 1.5e-14 | 1.7e-07 | 0.137 | 0.719 |
| energy | 8 | 761 | 3,340 | 5.7e-13 | 5e-06 | 0.149 | 0.486 |
| energy | 9 | 726 | 3,340 | 5.4e-14 | 1.8e-08 | 0.149 | 0.673 |
| energy | 10 | 690 | 3,340 | 5.8e-18 | 1.2e-08 | 0.183 | 0.727 |
| weight | 2 | 6,102 | 3,340 | 1.8e-11 | 3e-08 | 0.136 | 0.000 |
| weight | 3 | 1,448 | 3,340 | 2.7e-11 | 7e-07 | 0.108 | 0.657 |
| weight | 4 | 1,340 | 3,340 | 7.4e-11 | 1e-06 | 0.139 | 0.553 |
| weight | 5 | 1,267 | 3,340 | 2.3e-13 | 3.1e-06 | 0.126 | 0.498 |
| weight | 6 | 1,217 | 3,340 | 3.2e-13 | 1.4e-06 | 0.131 | 0.621 |
| weight | 7 | 1,165 | 3,340 | 1e-14 | 1.7e-07 | 0.133 | 0.719 |
| weight | 8 | 761 | 3,340 | 8.5e-16 | 5e-06 | 0.159 | 0.486 |
| weight | 9 | 726 | 3,340 | 1e-15 | 1.8e-08 | 0.149 | 0.673 |
| weight | 10 | 690 | 3,340 | 2.2e-19 | 1.2e-08 | 0.172 | 0.727 |
| weight_excl_beverages | 2 | 6,102 | 3,339 | 2.2e-10 | 3e-08 | 0.129 | 0.000 |
| weight_excl_beverages | 3 | 1,448 | 3,339 | 1.1e-09 | 7e-07 | 0.114 | 0.657 |
| weight_excl_beverages | 4 | 1,340 | 3,339 | 2.6e-10 | 1e-06 | 0.148 | 0.553 |
| weight_excl_beverages | 5 | 1,267 | 3,339 | 1.3e-13 | 3.1e-06 | 0.151 | 0.498 |
| weight_excl_beverages | 6 | 1,217 | 3,339 | 4e-13 | 1.4e-06 | 0.146 | 0.621 |
| weight_excl_beverages | 7 | 1,165 | 3,339 | 1.6e-13 | 1.7e-07 | 0.143 | 0.719 |
| weight_excl_beverages | 8 | 761 | 3,339 | 3e-14 | 5e-06 | 0.175 | 0.486 |
| weight_excl_beverages | 9 | 726 | 3,339 | 1e-14 | 1.8e-08 | 0.163 | 0.673 |
| weight_excl_beverages | 10 | 690 | 3,339 | 2.2e-19 | 1.2e-08 | 0.186 | 0.727 |

## Components at K = 2..5: size, UPF share (median, IQR) and share of the UPF extremes, per definition
| UPF definition | K | component | n | n FFQ | UPF median (IQR) | HEI median | % of all Q1 | % of all Q4 | Q4 within | Q1 within |
|---|---|---|---|---|---|---|---|---|---|---|
| energy | 2 | MT1 | 6,136 | 1579 | 27.9 (17.5-39.1) | 71.6 | 42 | 55 | 29% | 23% |
| energy | 2 | MT2 | 6,102 | 1761 | 24.0 (14.8-34.3) | 73.5 | 58 | 45 | 21% | 28% |
| energy | 3 | MT1 | 5,597 | 1542 | 24.0 (14.6-33.9) | 73.6 | 49 | 39 | 21% | 27% |
| energy | 3 | MT2 | 5,193 | 1320 | 27.9 (17.3-39.5) | 71.6 | 37 | 47 | 29% | 23% |
| energy | 3 | MT3 | 1,448 | 478 | 27.1 (17.5-37.2) | 72.5 | 14 | 14 | 25% | 24% |
| energy | 4 | MT1 | 4,678 | 1320 | 23.5 (14.2-33.6) | 73.7 | 45 | 31 | 19% | 29% |
| energy | 4 | MT2 | 3,871 | 1011 | 27.7 (17.5-39.2) | 72.0 | 26 | 36 | 30% | 22% |
| energy | 4 | MT3 | 2,349 | 564 | 28.0 (16.8-38.8) | 71.7 | 16 | 20 | 29% | 23% |
| energy | 4 | MT4 | 1,340 | 445 | 27.1 (17.5-36.7) | 72.5 | 13 | 13 | 25% | 24% |
| energy | 5 | MT1 | 3,425 | 903 | 25.2 (15.3-35.6) | 73.3 | 27 | 26 | 24% | 25% |
| energy | 5 | MT2 | 3,055 | 874 | 23.3 (14.1-32.9) | 73.6 | 30 | 20 | 19% | 29% |
| energy | 5 | MT3 | 2,565 | 707 | 29.3 (19.8-41.2) | 71.1 | 19 | 26 | 30% | 22% |
| energy | 5 | MT4 | 1,926 | 444 | 27.0 (15.4-38.2) | 72.4 | 13 | 16 | 30% | 24% |
| energy | 5 | MT5 | 1,267 | 412 | 27.1 (17.8-37.3) | 72.2 | 12 | 12 | 25% | 24% |
| weight | 2 | MT1 | 6,136 | 1579 | 8.0 (4.2-14.2) | 71.6 | 43 | 57 | 30% | 24% |
| weight | 2 | MT2 | 6,102 | 1761 | 6.4 (3.5-11.0) | 73.5 | 57 | 43 | 20% | 27% |
| weight | 3 | MT1 | 5,597 | 1542 | 6.3 (3.4-10.8) | 73.6 | 49 | 39 | 21% | 27% |
| weight | 3 | MT2 | 5,193 | 1320 | 7.9 (4.1-14.2) | 71.6 | 37 | 47 | 29% | 24% |
| weight | 3 | MT3 | 1,448 | 478 | 7.7 (4.3-13.3) | 72.5 | 13 | 14 | 23% | 24% |
| weight | 4 | MT1 | 4,678 | 1320 | 6.1 (3.3-10.6) | 73.7 | 44 | 32 | 20% | 29% |
| weight | 4 | MT2 | 3,871 | 1011 | 7.8 (4.1-13.4) | 72.0 | 27 | 34 | 28% | 23% |
| weight | 4 | MT3 | 2,349 | 564 | 7.8 (4.2-14.2) | 71.7 | 15 | 22 | 32% | 23% |
| weight | 4 | MT4 | 1,340 | 445 | 7.7 (4.3-13.2) | 72.5 | 13 | 12 | 22% | 25% |
| weight | 5 | MT1 | 3,425 | 903 | 6.7 (3.6-11.7) | 73.3 | 28 | 24 | 22% | 27% |
| weight | 5 | MT2 | 3,055 | 874 | 6.0 (3.2-10.3) | 73.6 | 29 | 21 | 20% | 29% |
| weight | 5 | MT3 | 2,565 | 707 | 8.7 (4.6-15.1) | 71.1 | 19 | 25 | 30% | 23% |
| weight | 5 | MT4 | 1,926 | 444 | 7.4 (3.6-13.5) | 72.4 | 12 | 17 | 32% | 24% |
| weight | 5 | MT5 | 1,267 | 412 | 7.9 (4.5-13.7) | 72.2 | 11 | 12 | 23% | 23% |
| weight_excl_beverages | 2 | MT1 | 6,136 | 1578 | 16.1 (9.1-24.8) | 71.6 | 43 | 56 | 29% | 23% |
| weight_excl_beverages | 2 | MT2 | 6,102 | 1761 | 13.8 (7.8-21.2) | 73.5 | 57 | 44 | 21% | 27% |
| weight_excl_beverages | 3 | MT1 | 5,597 | 1542 | 13.6 (7.6-21.1) | 73.6 | 50 | 40 | 21% | 27% |
| weight_excl_beverages | 3 | MT2 | 5,193 | 1319 | 15.9 (9.1-24.5) | 71.6 | 36 | 47 | 30% | 23% |
| weight_excl_beverages | 3 | MT3 | 1,448 | 478 | 16.4 (9.6-24.1) | 72.5 | 14 | 13 | 23% | 24% |
| weight_excl_beverages | 4 | MT1 | 4,678 | 1320 | 13.4 (7.5-20.6) | 73.7 | 45 | 32 | 20% | 28% |
| weight_excl_beverages | 4 | MT2 | 3,871 | 1010 | 15.8 (9.0-25.1) | 72.0 | 27 | 35 | 29% | 23% |
| weight_excl_beverages | 4 | MT3 | 2,349 | 564 | 16.1 (9.1-24.1) | 71.7 | 15 | 21 | 30% | 22% |
| weight_excl_beverages | 4 | MT4 | 1,340 | 445 | 15.9 (9.2-23.6) | 72.5 | 14 | 12 | 22% | 26% |
| weight_excl_beverages | 5 | MT1 | 3,425 | 903 | 14.0 (8.0-22.0) | 73.3 | 28 | 24 | 22% | 26% |
| weight_excl_beverages | 5 | MT2 | 3,055 | 874 | 13.1 (7.3-20.3) | 73.6 | 30 | 22 | 20% | 29% |
| weight_excl_beverages | 5 | MT3 | 2,565 | 706 | 17.2 (10.6-26.6) | 71.1 | 18 | 28 | 33% | 21% |
| weight_excl_beverages | 5 | MT4 | 1,926 | 444 | 15.6 (8.2-23.3) | 72.4 | 12 | 15 | 29% | 23% |
| weight_excl_beverages | 5 | MT5 | 1,267 | 412 | 16.4 (9.6-24.0) | 72.2 | 12 | 11 | 22% | 25% |

Reading: a component that is a 'UPF type' would hold a large share of all Q4 respondents and few Q1 (or the reverse) and have a median far from the cohort median; Kruskal-Wallis p tests whether UPF differs at all across components; ARI vs K-1 near 1 means adding a component barely changes the partition.

Figures: `tumap_components_by_K.png` (components by K), `tumap_phenograph_upf_hei.png` (Phenograph, UPF % energy and HEI quartiles, UPF % energy continuous), `tumap_upf_weight.png` (UPF by weight, with and without beverages).

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-12-27-lowk-embedding-figures/tumap_components_by_K.png
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-12-27-lowk-embedding-figures/tumap_phenograph_upf_hei.png
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-12-27-lowk-embedding-figures/tumap_upf_weight.png
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-12-27-lowk-embedding-figures/component_diet_by_K.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-12-27-lowk-embedding-figures/k_summary.csv
