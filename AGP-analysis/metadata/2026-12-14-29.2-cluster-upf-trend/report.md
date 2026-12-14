# Step 29.2 - cluster membership across all four diet quartiles (trend, Q4 vs rest, Q1 vs rest), every clustering

Cohort `primary` (AGP_HEI_STEP = 2026-12-13-24.3-link-hei-upf-reviewed). Samples with cluster labels: 9,127. Respondents with a within-protocol quartile: UPF % energy 2,455, UPF % food weight 2,455, UPF % food weight, no beverages 2,455, HEI-2010 total 2,455.
Inputs, quartiles and clusterings are those of step 29 (helpers imported from `scp/2026-12-13-29-cluster-upf-enrichment/main.py`, quartile cut copied verbatim); the Q4-vs-Q1 odds ratios recomputed here all equal the saved step-29 table (`step29_or_all_match`).
Per cluster (in cluster vs all others): Cochran-Armitage trend across Q1 < Q2 < Q3 < Q4 (scores 1-4, all respondents) with the logistic slope as odds per quartile step; Q4 vs Q1-Q3 and Q1 vs Q2-Q4 odds ratios (Woolf CI, Fisher p, CMH on FFQ protocol); BH across the clusters of a clustering per test; informative = n >= 30. Global: chi-square of cluster x quartile over all four quartiles, Cramer's V. The Kruskal-Wallis of the continuous diet variable across the DMM components is in step 27 (`metadata/2026-12-12-27-lowk-embedding-figures/report.md`) and is not repeated.

## UPF % energy: global cluster x quartile tests and counts of significant clusters, by clustering

| clustering | n | Q1 / Q2 / Q3 / Q4 | chi2 | df | p | V | clusters (n >= 30) | trend BH | Q4-vs-rest BH (+CMH) | Q1-vs-rest BH (+CMH) | step-29 BH | both | trend only | extremes only |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dmm_K2 | 2,455 | 617 / 616 / 611 / 611 | 14.6 | 3 | 0.0022 | 0.077 | 2 (2) | 2 | 2 (2) | 0 (0) | 2 | 2 | 0 | 0 |
| dmm_K3 | 2,455 | 617 / 616 / 611 / 611 | 11.6 | 6 | 0.071 | 0.049 | 3 (3) | 2 | 2 (2) | 0 (0) | 2 | 2 | 0 | 0 |
| dmm_K4 | 2,455 | 617 / 616 / 611 / 611 | 22.7 | 9 | 0.0069 | 0.055 | 4 (4) | 3 | 2 (2) | 0 (0) | 1 | 1 | 2 | 0 |
| dmm_K5 | 2,455 | 617 / 616 / 611 / 611 | 20.8 | 12 | 0.053 | 0.053 | 5 (5) | 2 | 2 (2) | 0 (0) | 1 | 1 | 1 | 0 |
| dmm_K6 | 2,455 | 617 / 616 / 611 / 611 | 23.6 | 15 | 0.072 | 0.057 | 6 (6) | 1 | 1 (1) | 0 (0) | 1 | 1 | 0 | 0 |
| dmm_K7 | 2,455 | 617 / 616 / 611 / 611 | 27.7 | 18 | 0.067 | 0.061 | 7 (7) | 0 | 2 (2) | 0 (0) | 0 | 0 | 0 | 0 |
| dmm_K8 | 2,455 | 617 / 616 / 611 / 611 | 32.7 | 21 | 0.05 | 0.067 | 8 (8) | 0 | 1 (1) | 0 (0) | 0 | 0 | 0 | 0 |
| dmm_K9 | 2,455 | 617 / 616 / 611 / 611 | 35.5 | 24 | 0.061 | 0.069 | 9 (9) | 0 | 1 (1) | 0 (0) | 0 | 0 | 0 | 0 |
| dmm_K10 | 2,455 | 617 / 616 / 611 / 611 | 57.1 | 27 | 0.00062 | 0.088 | 10 (10) | 2 | 4 (4) | 0 (0) | 2 | 2 | 0 | 0 |
| phenograph | 2,455 | 617 / 616 / 611 / 611 | 56.9 | 30 | 0.0021 | 0.088 | 11 (10) | 2 | 1 (1) | 0 (0) | 0 | 0 | 2 | 0 |

## UPF % food weight: global cluster x quartile tests and counts of significant clusters, by clustering

| clustering | n | Q1 / Q2 / Q3 / Q4 | chi2 | df | p | V | clusters (n >= 30) | trend BH | Q4-vs-rest BH (+CMH) | Q1-vs-rest BH (+CMH) | step-29 BH | both | trend only | extremes only |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dmm_K2 | 2,455 | 623 / 610 / 614 / 608 | 20.3 | 3 | 0.00015 | 0.091 | 2 (2) | 2 | 2 (2) | 0 (0) | 2 | 2 | 0 | 0 |
| dmm_K3 | 2,455 | 623 / 610 / 614 / 608 | 15.1 | 6 | 0.02 | 0.055 | 3 (3) | 2 | 2 (2) | 0 (0) | 2 | 2 | 0 | 0 |
| dmm_K4 | 2,455 | 623 / 610 / 614 / 608 | 18.5 | 9 | 0.029 | 0.050 | 4 (4) | 2 | 2 (2) | 0 (0) | 1 | 1 | 1 | 0 |
| dmm_K5 | 2,455 | 623 / 610 / 614 / 608 | 19.8 | 12 | 0.072 | 0.052 | 5 (5) | 0 | 2 (2) | 0 (0) | 1 | 0 | 0 | 1 |
| dmm_K6 | 2,455 | 623 / 610 / 614 / 608 | 22.6 | 15 | 0.092 | 0.055 | 6 (6) | 0 | 2 (2) | 0 (0) | 0 | 0 | 0 | 0 |
| dmm_K7 | 2,455 | 623 / 610 / 614 / 608 | 42.9 | 18 | 0.00083 | 0.076 | 7 (7) | 2 | 3 (3) | 0 (0) | 0 | 0 | 2 | 0 |
| dmm_K8 | 2,455 | 623 / 610 / 614 / 608 | 32.3 | 21 | 0.054 | 0.066 | 8 (8) | 0 | 0 (0) | 0 (0) | 0 | 0 | 0 | 0 |
| dmm_K9 | 2,455 | 623 / 610 / 614 / 608 | 31.4 | 24 | 0.14 | 0.065 | 9 (9) | 0 | 0 (0) | 0 (0) | 0 | 0 | 0 | 0 |
| dmm_K10 | 2,455 | 623 / 610 / 614 / 608 | 49.2 | 27 | 0.0056 | 0.082 | 10 (10) | 0 | 0 (0) | 0 (0) | 0 | 0 | 0 | 0 |
| phenograph | 2,455 | 623 / 610 / 614 / 608 | 42.5 | 30 | 0.064 | 0.076 | 11 (10) | 1 | 3 (3) | 0 (0) | 1 | 1 | 0 | 0 |

## UPF % food weight, no beverages: global cluster x quartile tests and counts of significant clusters, by clustering

| clustering | n | Q1 / Q2 / Q3 / Q4 | chi2 | df | p | V | clusters (n >= 30) | trend BH | Q4-vs-rest BH (+CMH) | Q1-vs-rest BH (+CMH) | step-29 BH | both | trend only | extremes only |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dmm_K2 | 2,455 | 616 / 618 / 609 / 612 | 17.9 | 3 | 0.00045 | 0.085 | 2 (2) | 2 | 2 (2) | 2 (2) | 2 | 2 | 0 | 0 |
| dmm_K3 | 2,455 | 616 / 618 / 609 / 612 | 13.9 | 6 | 0.03 | 0.053 | 3 (3) | 2 | 2 (2) | 0 (0) | 2 | 2 | 0 | 0 |
| dmm_K4 | 2,455 | 616 / 618 / 609 / 612 | 20.7 | 9 | 0.014 | 0.053 | 4 (4) | 2 | 2 (2) | 1 (1) | 2 | 2 | 0 | 0 |
| dmm_K5 | 2,455 | 616 / 618 / 609 / 612 | 25.5 | 12 | 0.013 | 0.059 | 5 (5) | 2 | 1 (1) | 0 (0) | 1 | 1 | 1 | 0 |
| dmm_K6 | 2,455 | 616 / 618 / 609 / 612 | 24.9 | 15 | 0.052 | 0.058 | 6 (6) | 1 | 1 (1) | 0 (0) | 1 | 1 | 0 | 0 |
| dmm_K7 | 2,455 | 616 / 618 / 609 / 612 | 33.2 | 18 | 0.016 | 0.067 | 7 (7) | 0 | 2 (2) | 0 (0) | 0 | 0 | 0 | 0 |
| dmm_K8 | 2,455 | 616 / 618 / 609 / 612 | 29.6 | 21 | 0.1 | 0.063 | 8 (8) | 1 | 1 (1) | 0 (0) | 1 | 1 | 0 | 0 |
| dmm_K9 | 2,455 | 616 / 618 / 609 / 612 | 38.0 | 24 | 0.034 | 0.072 | 9 (9) | 0 | 2 (2) | 0 (0) | 0 | 0 | 0 | 0 |
| dmm_K10 | 2,455 | 616 / 618 / 609 / 612 | 57.4 | 27 | 0.00058 | 0.088 | 10 (10) | 1 | 4 (4) | 0 (0) | 1 | 1 | 0 | 0 |
| phenograph | 2,455 | 616 / 618 / 609 / 612 | 83.5 | 30 | 6.1e-07 | 0.106 | 11 (10) | 4 | 2 (2) | 0 (0) | 1 | 1 | 3 | 0 |

## HEI-2010 total: global cluster x quartile tests and counts of significant clusters, by clustering

| clustering | n | Q1 / Q2 / Q3 / Q4 | chi2 | df | p | V | clusters (n >= 30) | trend BH | Q4-vs-rest BH (+CMH) | Q1-vs-rest BH (+CMH) | step-29 BH | both | trend only | extremes only |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dmm_K2 | 2,455 | 615 / 614 / 612 / 614 | 15.5 | 3 | 0.0015 | 0.079 | 2 (2) | 2 | 2 (2) | 2 (2) | 2 | 2 | 0 | 0 |
| dmm_K3 | 2,455 | 615 / 614 / 612 / 614 | 21.4 | 6 | 0.0015 | 0.066 | 3 (3) | 3 | 2 (2) | 2 (2) | 3 | 3 | 0 | 0 |
| dmm_K4 | 2,455 | 615 / 614 / 612 / 614 | 29.3 | 9 | 0.00057 | 0.063 | 4 (4) | 3 | 2 (2) | 2 (2) | 3 | 3 | 0 | 0 |
| dmm_K5 | 2,455 | 615 / 614 / 612 / 614 | 31.9 | 12 | 0.0014 | 0.066 | 5 (5) | 2 | 2 (2) | 1 (1) | 3 | 2 | 0 | 1 |
| dmm_K6 | 2,455 | 615 / 614 / 612 / 614 | 37.0 | 15 | 0.0013 | 0.071 | 6 (6) | 2 | 2 (2) | 2 (2) | 2 | 2 | 0 | 0 |
| dmm_K7 | 2,455 | 615 / 614 / 612 / 614 | 42.5 | 18 | 0.00093 | 0.076 | 7 (7) | 2 | 2 (2) | 2 (2) | 2 | 2 | 0 | 0 |
| dmm_K8 | 2,455 | 615 / 614 / 612 / 614 | 48.8 | 21 | 0.00054 | 0.081 | 8 (8) | 2 | 4 (4) | 0 (0) | 2 | 2 | 0 | 0 |
| dmm_K9 | 2,455 | 615 / 614 / 612 / 614 | 58.5 | 24 | 0.0001 | 0.089 | 9 (9) | 5 | 0 (0) | 1 (1) | 7 | 5 | 0 | 2 |
| dmm_K10 | 2,455 | 615 / 614 / 612 / 614 | 75.7 | 27 | 1.6e-06 | 0.101 | 10 (10) | 4 | 4 (4) | 1 (1) | 3 | 3 | 1 | 0 |
| phenograph | 2,455 | 615 / 614 / 612 / 614 | 69.2 | 30 | 6.2e-05 | 0.097 | 11 (10) | 5 | 3 (3) | 3 (3) | 4 | 4 | 1 | 0 |

## Clusters significant in BOTH the trend test and the step-29 extreme test (q_BH < 0.05, n >= 30)

| contrast | clustering | cluster | n | % Q1 / Q2 / Q3 / Q4 | trend z | trend p | trend q | OR per quartile step (95% CI) | Q4-vs-rest OR (q; CMH p) | Q1-vs-rest OR (q; CMH p) | step-29 Q4-vs-Q1 OR (q) | direction agrees | tail |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| upf_energy | dmm_K2 | MT1 | 1163 | 23.6 / 23.6 / 24.6 / 28.3 | +3.40 | 0.00069 | 0.00069 | 1.131 (1.053-1.214) | 1.41 (0.00022; 0.00023) | 0.85 (0.093; 0.096) | 1.46 (0.0011) | yes | Q4 tail |
| upf_energy | dmm_K2 | MT2 | 1292 | 26.5 / 26.5 / 25.2 / 21.8 | -3.40 | 0.00069 | 0.00069 | 0.884 (0.823-0.949) | 0.71 (0.00022; 0.00023) | 1.17 (0.093; 0.096) | 0.68 (0.0011) | yes | Q4 tail |
| upf_energy | dmm_K3 | MT1 | 1150 | 26.3 / 26.0 / 25.4 / 22.3 | -2.37 | 0.018 | 0.026 | 0.918 (0.855-0.985) | 0.77 (0.01; 0.0069) | 1.12 (0.44; 0.24) | 0.76 (0.026) | yes | Q4 tail |
| upf_energy | dmm_K3 | MT2 | 964 | 24.0 / 23.0 / 25.0 / 28.0 | +2.68 | 0.0074 | 0.022 | 1.104 (1.027-1.187) | 1.31 (0.01; 0.0045) | 0.90 (0.44; 0.31) | 1.32 (0.026) | yes | Q4 tail |
| upf_energy | dmm_K4 | MT1 | 875 | 27.9 / 26.5 / 25.1 / 20.5 | -3.75 | 0.00018 | 0.00072 | 0.868 (0.806-0.935) | 0.68 (0.00057; 0.00017) | 1.25 (0.079; 0.022) | 0.63 (0.00077) | yes | Q4 tail |
| upf_energy | dmm_K5 | MT2 | 617 | 27.2 / 27.4 / 24.8 / 20.6 | -2.77 | 0.0056 | 0.016 | 0.891 (0.821-0.967) | 0.73 (0.022; 0.0047) | 1.16 (0.45; 0.18) | 0.70 (0.046) | yes | Q4 tail |
| upf_energy | dmm_K6 | MT3 | 481 | 27.4 / 27.7 / 26.4 / 18.5 | -2.97 | 0.003 | 0.018 | 0.873 (0.798-0.955) | 0.63 (0.0016; 0.00035) | 1.16 (0.97; 0.21) | 0.63 (0.014) | yes | Q4 tail |
| upf_energy | dmm_K10 | MT2 | 362 | 26.8 / 29.8 / 26.0 / 17.4 | -2.87 | 0.0042 | 0.021 | 0.864 (0.781-0.955) | 0.59 (0.0028; 0.00042) | 1.11 (0.73; 0.47) | 0.62 (0.031) | yes | Q4 tail |
| upf_energy | dmm_K10 | MT3 | 332 | 20.5 / 21.4 / 27.7 / 30.4 | +3.25 | 0.0012 | 0.012 | 1.188 (1.070-1.319) | 1.38 (0.035; 0.014) | 0.74 (0.35; 0.041) | 1.60 (0.031) | yes | Q4 tail |
| upf_weight | phenograph | PG7 | 117 | 15.4 / 22.2 / 27.4 / 35.0 | +3.26 | 0.0011 | 0.012 | 1.325 (1.116-1.571) | 1.69 (0.042; 0.012) | 0.52 (0.13; 0.014) | 2.43 (0.021) | yes | Q4 tail |
| upf_weight | dmm_K2 | MT1 | 1163 | 23.7 / 23.5 / 23.9 / 28.9 | +3.69 | 0.00022 | 0.00022 | 1.143 (1.065-1.227) | 1.52 (8.4e-06; 7.2e-06) | 0.85 (0.078; 0.08) | 1.55 (0.00013) | yes | Q4 tail |
| upf_weight | dmm_K2 | MT2 | 1292 | 26.9 / 26.1 / 26.0 / 21.1 | -3.69 | 0.00022 | 0.00022 | 0.875 (0.815-0.939) | 0.66 (8.4e-06; 7.2e-06) | 1.18 (0.078; 0.08) | 0.64 (0.00013) | yes | Q4 tail |
| upf_weight | dmm_K3 | MT1 | 1150 | 26.7 / 25.3 / 25.8 / 22.2 | -2.36 | 0.018 | 0.027 | 0.918 (0.855-0.986) | 0.77 (0.0085; 0.0062) | 1.14 (0.35; 0.17) | 0.74 (0.015) | yes | Q4 tail |
| upf_weight | dmm_K3 | MT2 | 964 | 24.1 / 23.9 / 23.2 / 28.8 | +2.73 | 0.0063 | 0.019 | 1.106 (1.029-1.190) | 1.43 (0.00056; 0.00018) | 0.89 (0.35; 0.25) | 1.42 (0.0079) | yes | Q4 tail |
| upf_weight | dmm_K4 | MT1 | 875 | 27.8 / 25.0 / 25.7 / 21.5 | -2.72 | 0.0066 | 0.026 | 0.903 (0.838-0.972) | 0.76 (0.011; 0.006) | 1.21 (0.19; 0.047) | 0.70 (0.014) | yes | Q4 tail |
| upf_weight_excl_beverages | phenograph | PG6 | 351 | 19.1 / 23.1 / 23.1 / 34.8 | +4.33 | 1.5e-05 | 0.00016 | 1.253 (1.131-1.389) | 1.75 (0.00011; 4.7e-06) | 0.67 (0.057; 0.0059) | 2.04 (0.00014) | yes | Q4 tail |
| upf_weight_excl_beverages | dmm_K2 | MT1 | 1163 | 23.1 / 23.8 / 24.3 / 28.7 | +3.81 | 0.00014 | 0.00014 | 1.148 (1.069-1.233) | 1.47 (3.9e-05; 3.4e-05) | 0.82 (0.036; 0.035) | 1.55 (0.00016) | yes | both tails |
| upf_weight_excl_beverages | dmm_K2 | MT2 | 1292 | 26.9 / 26.4 / 25.2 / 21.5 | -3.81 | 0.00014 | 0.00014 | 0.871 (0.811-0.935) | 0.68 (3.9e-05; 3.4e-05) | 1.22 (0.036; 0.035) | 0.65 (0.00016) | yes | both tails |
| upf_weight_excl_beverages | dmm_K3 | MT1 | 1150 | 26.3 / 26.1 / 25.5 / 22.2 | -2.50 | 0.012 | 0.019 | 0.913 (0.851-0.981) | 0.76 (0.0048; 0.0032) | 1.12 (0.34; 0.22) | 0.74 (0.015) | yes | Q4 tail |
| upf_weight_excl_beverages | dmm_K3 | MT2 | 964 | 23.3 / 23.9 / 23.9 / 28.9 | +3.15 | 0.0017 | 0.005 | 1.124 (1.045-1.208) | 1.42 (0.00084; 0.00021) | 0.86 (0.34; 0.12) | 1.46 (0.0042) | yes | Q4 tail |
| upf_weight_excl_beverages | dmm_K4 | MT1 | 875 | 28.5 / 25.3 / 24.6 / 21.7 | -3.31 | 0.00094 | 0.0038 | 0.882 (0.819-0.950) | 0.76 (0.013; 0.0064) | 1.31 (0.019; 0.0045) | 0.66 (0.0027) | yes | both tails |
| upf_weight_excl_beverages | dmm_K4 | MT3 | 496 | 21.8 / 24.8 / 23.4 / 30.0 | +2.70 | 0.0069 | 0.014 | 1.130 (1.034-1.234) | 1.39 (0.013; 0.0037) | 0.80 (0.085; 0.064) | 1.51 (0.0079) | yes | Q4 tail |
| upf_weight_excl_beverages | dmm_K5 | MT3 | 440 | 20.5 / 24.5 / 22.5 / 32.5 | +3.62 | 0.0003 | 0.0015 | 1.187 (1.081-1.303) | 1.59 (0.00037; 5.8e-05) | 0.73 (0.064; 0.015) | 1.78 (0.00054) | yes | Q4 tail |
| upf_weight_excl_beverages | dmm_K6 | MT3 | 481 | 29.3 / 26.2 / 23.7 / 20.8 | -2.98 | 0.0029 | 0.018 | 0.873 (0.798-0.955) | 0.75 (0.056; 0.021) | 1.31 (0.11; 0.019) | 0.66 (0.024) | yes | neither tail |
| upf_weight_excl_beverages | dmm_K8 | MT1 | 403 | 22.3 / 22.1 / 24.1 / 31.5 | +2.98 | 0.0029 | 0.023 | 1.157 (1.051-1.274) | 1.49 (0.0084; 0.00083) | 0.83 (0.55; 0.17) | 1.53 (0.045) | yes | Q4 tail |
| upf_weight_excl_beverages | dmm_K10 | MT3 | 332 | 19.9 / 20.8 / 23.8 / 35.5 | +4.45 | 8.4e-06 | 8.4e-05 | 1.269 (1.142-1.410) | 1.82 (3.2e-05; 1.4e-06) | 0.71 (0.2; 0.02) | 1.99 (0.00029) | yes | Q4 tail |
| hei | phenograph | PG1 | 654 | 20.5 / 26.0 / 25.7 / 27.8 | +2.92 | 0.0035 | 0.0087 | 1.127 (1.040-1.221) | 1.22 (0.13; 0.058) | 0.71 (0.017; 0.002) | 1.51 (0.0095) | yes | Q1 tail |
| hei | phenograph | PG3 | 390 | 20.8 / 23.6 / 25.6 / 30.0 | +2.88 | 0.004 | 0.0087 | 1.154 (1.047-1.272) | 1.35 (0.042; 0.014) | 0.75 (0.078; 0.037) | 1.55 (0.019) | yes | Q4 tail |
| hei | phenograph | PG6 | 351 | 31.3 / 26.5 / 24.5 / 17.7 | -3.87 | 0.00011 | 0.0012 | 0.817 (0.738-0.906) | 0.60 (0.0057; 0.00068) | 1.45 (0.023; 0.0037) | 0.52 (0.0011) | yes | both tails |
| hei | phenograph | PG8 | 225 | 30.2 / 29.8 / 21.8 / 18.2 | -3.08 | 0.0021 | 0.0076 | 0.823 (0.727-0.932) | 0.64 (0.042; 0.016) | 1.33 (0.12; 0.07) | 0.58 (0.024) | yes | Q4 tail |
| hei | dmm_K2 | MT1 | 1163 | 27.8 / 25.7 / 24.6 / 21.9 | -3.88 | 0.00011 | 0.00011 | 0.869 (0.809-0.933) | 0.73 (0.00091; 0.0008) | 1.32 (0.0033; 0.0031) | 0.64 (0.00013) | yes | both tails |
| hei | dmm_K2 | MT2 | 1292 | 22.6 / 24.4 / 25.2 / 27.8 | +3.88 | 0.00011 | 0.00011 | 1.151 (1.072-1.236) | 1.37 (0.00091; 0.0008) | 0.76 (0.0033; 0.0031) | 1.56 (0.00013) | yes | both tails |
| hei | dmm_K3 | MT1 | 1150 | 23.7 / 24.7 / 24.2 / 27.4 | +2.21 | 0.027 | 0.027 | 1.083 (1.009-1.163) | 1.27 (0.017; 0.012) | 0.88 (0.16; 0.17) | 1.32 (0.016) | yes | Q4 tail |
| hei | dmm_K3 | MT2 | 964 | 28.5 / 25.6 / 24.9 / 21.0 | -4.14 | 3.5e-05 | 0.00011 | 0.858 (0.797-0.922) | 0.69 (0.00059; 0.00019) | 1.35 (0.0049; 0.0014) | 0.61 (7.4e-05) | yes | both tails |
| hei | dmm_K3 | MT3 | 341 | 19.6 / 24.3 / 27.6 / 28.4 | +2.65 | 0.008 | 0.012 | 1.149 (1.037-1.274) | 1.23 (0.12; 0.12) | 0.70 (0.019; 0.014) | 1.53 (0.016) | yes | Q1 tail |
| hei | dmm_K4 | MT1 | 875 | 23.8 / 23.2 / 24.2 / 28.8 | +2.69 | 0.0072 | 0.014 | 1.107 (1.028-1.192) | 1.36 (0.0031; 0.0014) | 0.90 (0.29; 0.29) | 1.36 (0.016) | yes | Q4 tail |
| hei | dmm_K4 | MT2 | 763 | 26.5 / 27.3 / 26.5 / 19.8 | -3.07 | 0.0022 | 0.0086 | 0.887 (0.821-0.958) | 0.65 (0.00022; 6.8e-05) | 1.12 (0.29; 0.29) | 0.67 (0.0064) | yes | Q4 tail |
| hei | dmm_K4 | MT4 | 321 | 19.0 / 25.9 / 27.1 / 28.0 | +2.45 | 0.014 | 0.019 | 1.141 (1.027-1.268) | 1.20 (0.25; 0.19) | 0.67 (0.028; 0.0077) | 1.56 (0.016) | yes | Q1 tail |
| hei | dmm_K5 | MT2 | 617 | 23.3 / 22.2 / 24.5 / 30.0 | +2.87 | 0.004 | 0.02 | 1.127 (1.039-1.224) | 1.41 (0.0031; 0.0011) | 0.88 (0.47; 0.27) | 1.41 (0.025) | yes | Q4 tail |
| hei | dmm_K5 | MT3 | 440 | 30.0 / 24.8 / 23.4 / 21.8 | -2.66 | 0.0078 | 0.02 | 0.882 (0.804-0.968) | 0.81 (0.15; 0.097) | 1.36 (0.045; 0.009) | 0.68 (0.025) | yes | Q1 tail |
| hei | dmm_K6 | MT2 | 486 | 29.8 / 27.2 / 25.3 / 17.7 | -4.19 | 2.8e-05 | 0.00017 | 0.826 (0.755-0.904) | 0.59 (0.00015; 3.2e-05) | 1.36 (0.034; 0.0069) | 0.53 (0.00013) | yes | both tails |
| hei | dmm_K6 | MT3 | 481 | 21.6 / 23.5 / 25.6 / 29.3 | +2.77 | 0.0056 | 0.017 | 1.135 (1.038-1.241) | 1.32 (0.048; 0.017) | 0.79 (0.11; 0.059) | 1.46 (0.025) | yes | Q4 tail |
| hei | dmm_K7 | MT2 | 459 | 30.3 / 27.5 / 24.8 / 17.4 | -4.35 | 1.4e-05 | 9.5e-05 | 0.816 (0.744-0.895) | 0.58 (0.00015; 2.9e-05) | 1.39 (0.029; 0.0041) | 0.51 (9.8e-05) | yes | both tails |
| hei | dmm_K7 | MT3 | 443 | 21.0 / 23.3 / 25.5 / 30.2 | +3.14 | 0.0017 | 0.0059 | 1.160 (1.057-1.272) | 1.38 (0.022; 0.0055) | 0.76 (0.068; 0.033) | 1.57 (0.009) | yes | Q4 tail |
| hei | dmm_K8 | MT1 | 403 | 30.0 / 27.3 / 23.3 / 19.4 | -3.51 | 0.00045 | 0.0036 | 0.842 (0.764-0.927) | 0.68 (0.01; 0.0044) | 1.35 (0.11; 0.012) | 0.59 (0.0089) | yes | Q4 tail |
| hei | dmm_K8 | MT5 | 275 | 22.2 / 20.0 / 24.7 / 33.1 | +2.96 | 0.0031 | 0.012 | 1.186 (1.059-1.328) | 1.57 (0.0094; 0.0012) | 0.84 (0.31; 0.27) | 1.58 (0.037) | yes | Q4 tail |
| hei | dmm_K9 | MT1 | 391 | 21.0 / 23.3 / 26.6 / 29.2 | +2.71 | 0.0068 | 0.018 | 1.143 (1.037-1.260) | 1.29 (0.089; 0.044) | 0.76 (0.094; 0.048) | 1.48 (0.037) | yes | neither tail |
| hei | dmm_K9 | MT2 | 416 | 29.1 / 27.4 / 23.8 / 19.7 | -3.15 | 0.0016 | 0.0073 | 0.859 (0.781-0.944) | 0.70 (0.056; 0.0063) | 1.28 (0.094; 0.039) | 0.63 (0.015) | yes | neither tail |
| hei | dmm_K9 | MT3 | 366 | 21.0 / 24.3 / 25.4 / 29.2 | +2.40 | 0.016 | 0.03 | 1.130 (1.022-1.248) | 1.29 (0.089; 0.049) | 0.77 (0.1; 0.062) | 1.47 (0.037) | yes | neither tail |
| hei | dmm_K9 | MT4 | 317 | 34.1 / 25.9 / 20.2 / 19.9 | -4.10 | 4.2e-05 | 0.00038 | 0.800 (0.719-0.891) | 0.71 (0.089; 0.027) | 1.66 (0.0011; 8.6e-05) | 0.54 (0.0024) | yes | Q1 tail |
| hei | dmm_K9 | MT8 | 217 | 18.4 / 22.1 / 31.3 / 28.1 | +2.65 | 0.008 | 0.018 | 1.185 (1.045-1.344) | 1.19 (0.32; 0.29) | 0.65 (0.078; 0.02) | 1.59 (0.045) | yes | neither tail |
| hei | dmm_K10 | MT3 | 332 | 29.8 / 28.9 / 21.7 / 19.6 | -3.31 | 0.00095 | 0.0032 | 0.839 (0.756-0.931) | 0.70 (0.035; 0.015) | 1.32 (0.15; 0.034) | 0.62 (0.027) | yes | Q4 tail |
| hei | dmm_K10 | MT4 | 249 | 20.9 / 20.9 / 23.3 / 34.9 | +3.33 | 0.00086 | 0.0032 | 1.223 (1.086-1.377) | 1.71 (0.0027; 0.00016) | 0.77 (0.2; 0.12) | 1.79 (0.016) | yes | Q4 tail |
| hei | dmm_K10 | MT6 | 228 | 33.8 / 27.2 / 18.0 / 21.1 | -3.34 | 0.00083 | 0.0032 | 0.811 (0.716-0.917) | 0.78 (0.22; 0.17) | 1.60 (0.022; 0.0018) | 0.59 (0.027) | yes | Q1 tail |

## Clusters significant in the trend test ONLY

| contrast | clustering | cluster | n | % Q1 / Q2 / Q3 / Q4 | trend z | trend p | trend q | OR per quartile step (95% CI) | Q4-vs-rest OR (q; CMH p) | Q1-vs-rest OR (q; CMH p) | step-29 Q4-vs-Q1 OR (q) | direction agrees | tail |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| upf_energy | phenograph | PG6 | 351 | 22.5 / 18.5 / 27.4 / 31.6 | +3.36 | 0.00078 | 0.0086 | 1.190 (1.075-1.318) | 1.48 (0.023; 0.002) | 0.85 (0.36; 0.25) | 1.51 (0.052) | yes | Q4 tail |
| upf_energy | phenograph | PG7 | 117 | 17.9 / 17.9 / 29.9 / 34.2 | +3.05 | 0.0023 | 0.012 | 1.301 (1.097-1.543) | 1.61 (0.11; 0.022) | 0.64 (0.3; 0.083) | 1.99 (0.052) | yes | neither tail |
| upf_energy | dmm_K4 | MT2 | 763 | 23.2 / 24.1 / 25.4 / 27.3 | +2.15 | 0.032 | 0.042 | 1.087 (1.007-1.174) | 1.20 (0.093; 0.076) | 0.86 (0.29; 0.15) | 1.28 (0.065) | yes | neither tail |
| upf_energy | dmm_K4 | MT3 | 496 | 23.6 / 22.0 / 24.6 / 29.8 | +2.49 | 0.013 | 0.026 | 1.119 (1.024-1.222) | 1.37 (0.01; 0.0053) | 0.90 (0.51; 0.41) | 1.37 (0.053) | yes | Q4 tail |
| upf_energy | dmm_K5 | MT3 | 440 | 23.2 / 20.7 / 26.4 / 29.8 | +2.73 | 0.0063 | 0.016 | 1.138 (1.037-1.248) | 1.36 (0.026; 0.011) | 0.88 (0.48; 0.33) | 1.38 (0.073) | yes | Q4 tail |
| upf_weight | dmm_K4 | MT3 | 496 | 24.2 / 22.2 / 23.8 / 29.8 | +2.25 | 0.024 | 0.049 | 1.107 (1.013-1.209) | 1.39 (0.011; 0.0039) | 0.92 (0.7; 0.53) | 1.35 (0.065) | yes | Q4 tail |
| upf_weight | dmm_K7 | MT1 | 462 | 26.4 / 29.2 / 25.1 / 19.3 | -2.54 | 0.011 | 0.038 | 0.889 (0.812-0.973) | 0.68 (0.0066; 0.0029) | 1.07 (0.86; 0.61) | 0.70 (0.081) | yes | Q4 tail |
| upf_weight | dmm_K7 | MT6 | 215 | 21.4 / 18.1 / 27.0 / 33.5 | +3.21 | 0.0013 | 0.0094 | 1.230 (1.083-1.396) | 1.60 (0.0066; 0.0025) | 0.78 (0.8; 0.19) | 1.68 (0.062) | yes | Q4 tail |
| upf_weight_excl_beverages | phenograph | PG2 | 121 | 32.2 / 27.3 / 24.8 / 15.7 | -2.58 | 0.0098 | 0.027 | 0.804 (0.681-0.950) | 0.55 (0.063; 0.02) | 1.45 (0.19; 0.075) | 0.47 (0.055) | yes | neither tail |
| upf_weight_excl_beverages | phenograph | PG7 | 117 | 16.2 / 15.4 / 39.3 / 29.1 | +3.13 | 0.0017 | 0.0095 | 1.310 (1.105-1.554) | 1.25 (0.4; 0.33) | 0.57 (0.11; 0.03) | 1.85 (0.09) | yes | neither tail |
| upf_weight_excl_beverages | phenograph | PG9 | 177 | 32.2 / 28.8 / 18.1 / 20.9 | -2.70 | 0.0069 | 0.025 | 0.827 (0.719-0.950) | 0.78 (0.29; 0.21) | 1.46 (0.11; 0.022) | 0.63 (0.09) | yes | neither tail |
| upf_weight_excl_beverages | dmm_K5 | MT2 | 617 | 28.2 / 25.9 / 23.5 / 22.4 | -2.45 | 0.014 | 0.036 | 0.903 (0.832-0.980) | 0.83 (0.16; 0.093) | 1.24 (0.1; 0.042) | 0.74 (0.064) | yes | neither tail |
| hei | phenograph | PG10 | 44 | 43.2 / 22.7 / 15.9 / 18.2 | -2.44 | 0.015 | 0.027 | 0.710 (0.537-0.939) | 0.66 (0.52; 0.38) | 2.31 (0.029; 0.0084) | 0.41 (0.078) | yes | Q1 tail |
| hei | dmm_K10 | MT8 | 225 | 19.6 / 21.8 / 29.8 / 28.9 | +2.55 | 0.011 | 0.027 | 1.174 (1.037-1.328) | 1.24 (0.22; 0.17) | 0.71 (0.15; 0.049) | 1.54 (0.067) | yes | neither tail |

## Clusters significant in the step-29 extreme test (Q4 vs Q1) ONLY

| contrast | clustering | cluster | n | % Q1 / Q2 / Q3 / Q4 | trend z | trend p | trend q | OR per quartile step (95% CI) | Q4-vs-rest OR (q; CMH p) | Q1-vs-rest OR (q; CMH p) | step-29 Q4-vs-Q1 OR (q) | direction agrees | tail |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| upf_weight | dmm_K5 | MT2 | 617 | 27.7 / 25.1 / 26.4 / 20.7 | -2.30 | 0.021 | 0.08 | 0.909 (0.837-0.986) | 0.74 (0.021; 0.0089) | 1.18 (0.54; 0.13) | 0.70 (0.048) | yes | Q4 tail |
| hei | dmm_K5 | MT1 | 683 | 25.6 / 26.2 / 28.0 / 20.2 | -1.96 | 0.049 | 0.082 | 0.924 (0.854-1.000) | 0.69 (0.003; 0.00075) | 1.04 (0.85; 0.72) | 0.73 (0.031) | yes | Q4 tail |
| hei | dmm_K9 | MT5 | 255 | 21.6 / 25.1 / 22.7 / 30.6 | +1.88 | 0.06 | 0.078 | 1.118 (0.995-1.256) | 1.37 (0.089; 0.036) | 0.81 (0.25; 0.2) | 1.48 (0.045) | yes | neither tail |
| hei | dmm_K9 | MT7 | 169 | 30.8 / 24.9 / 25.4 / 18.9 | -2.09 | 0.037 | 0.055 | 0.861 (0.748-0.991) | 0.68 (0.098; 0.071) | 1.36 (0.12; 0.09) | 0.60 (0.045) | yes | neither tail |

## Summary

- Informative clusters tested: 256 (over 4 contrasts x 10 clusterings). Significant in both tests: 54; trend only: 14; extremes only: 4.
- Direction (sign of trend z vs sign of log step-29 OR) agrees in 54 of 54 clusters significant in both.
- Tail carrying the shift among clusters significant in either test: Q4 tail 42, neither tail 14, both tails 9, Q1 tail 7.
- UPF % energy, by clustering (informative clusters: trend-BH / step-29-BH / both): DMM K2 2 / 2 / 2; DMM K3 2 / 2 / 2; DMM K4 3 / 1 / 1; DMM K5 2 / 1 / 1; DMM K6 1 / 1 / 1; DMM K7 0 / 0 / 0; DMM K8 0 / 0 / 0; DMM K9 0 / 0 / 0; DMM K10 2 / 2 / 2; Phenograph 2 / 0 / 0.

## Figures and tables

- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-29.2-cluster-upf-trend/trend_per_cluster.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-29.2-cluster-upf-trend/global_tests.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-29.2-cluster-upf-trend/concordance.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-29.2-cluster-upf-trend/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-29.2-cluster-upf-trend/commands.sh
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-29.2-cluster-upf-trend/composition_upf_energy.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-29.2-cluster-upf-trend/composition_upf_weight.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-29.2-cluster-upf-trend/composition_upf_weight_excl_beverages.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-29.2-cluster-upf-trend/composition_hei.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-29.2-cluster-upf-trend/forest_q4_q1_rest_upf_energy_dmm_K2.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-29.2-cluster-upf-trend/forest_q4_q1_rest_upf_energy_dmm_K4.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-29.2-cluster-upf-trend/forest_q4_q1_rest_upf_energy_dmm_K10.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-29.2-cluster-upf-trend/forest_q4_q1_rest_upf_energy_phenograph.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-29.2-cluster-upf-trend/forest_q4_q1_rest_upf_weight_dmm_K2.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-29.2-cluster-upf-trend/forest_q4_q1_rest_upf_weight_dmm_K4.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-29.2-cluster-upf-trend/forest_q4_q1_rest_upf_weight_dmm_K10.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-29.2-cluster-upf-trend/forest_q4_q1_rest_upf_weight_phenograph.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-29.2-cluster-upf-trend/forest_q4_q1_rest_upf_weight_excl_beverages_dmm_K2.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-29.2-cluster-upf-trend/forest_q4_q1_rest_upf_weight_excl_beverages_dmm_K4.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-29.2-cluster-upf-trend/forest_q4_q1_rest_upf_weight_excl_beverages_dmm_K10.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-29.2-cluster-upf-trend/forest_q4_q1_rest_upf_weight_excl_beverages_phenograph.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-29.2-cluster-upf-trend/forest_q4_q1_rest_hei_dmm_K2.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-29.2-cluster-upf-trend/forest_q4_q1_rest_hei_dmm_K4.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-29.2-cluster-upf-trend/forest_q4_q1_rest_hei_dmm_K10.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-29.2-cluster-upf-trend/forest_q4_q1_rest_hei_phenograph.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-29.2-cluster-upf-trend/panels/README.md
