# Notes for the docs - step 2026-12-15-6.3-enzyme-microbiotype-figures

## README table row

| 6.3 | individual figures of the enzyme microbiotypes (figure-only) | `scp/2026-12-15-6.3-enzyme-microbiotype-figures/main.py` | step-6.2 assignments (K <= 8 = step 6), step-4 profiles and genus matrices, step-7 / 7.2 tables, step-26 t-UMAP | `metadata/2026-12-15-6.3-enzyme-microbiotype-figures/tumap_<matrix>_K<k>` (16 maps), `card_<matrix>_K<k>_EM<j>` (128 cards, 512 panels), figure_index.csv, panel_coverage.csv |

## METHODS paragraph

Enzyme-microbiotype figures. For each matrix and for K = 2, 4, 8 and the K* of steps 6 and 6.2, all samples were drawn on the step-26 t-UMAP coloured by Dirichlet-multinomial component, and one card per component shows its samples on the map, the median ppm of every scoreable set EC against the cohort, the ten genera contributing most to the set's copies (mean per-sample share) against the cohort, and the UPF % energy quartile composition of its FFQ respondents against all respondents, annotated with the step-7 / 7.2 Q4-vs-Q1 odds ratio, BH q, CMH-on-protocol p and Cochran-Armitage trend z. No statistic was recomputed; clusterings not tested in steps 7 / 7.2 are labelled as such.
