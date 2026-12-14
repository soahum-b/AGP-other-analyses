# Variable codebook - step 2026-12-13-30-upf-continuous-permanova: model_input.csv

One row per respondent in the PERMANOVA sample set (n = 3,566).

| variable | meaning | values / summary |
|---|---|---|
| sample_name | AGP sample ID | |
| ffq_protocol | VioScreen protocol (step 8.2) | V4 2,248, V5 1,018, mexico-V5 300 |
| year_bin | collection year binned (2012-2013, single years 2014-2021, 2022+) | 2012-2013 10, 2014 61, 2015 355, 2016 686, 2017 487, 2018 435, 2019 250, 2020 528, 2021 540, 2022+ 214 |
| upf_quartile_within_protocol | quartile of upf_pct_energy among the cohort's respondents of the same protocol | Q1 900, Q2 893, Q3 881, Q4 892 |
| upf_pct_energy | UPF (NOVA 4) share of energy, % (step 14.2) | median 25.8, IQR 15.9-36.7 |
| upf_q4 | Q4 vs Q1-Q3 of the within-protocol UPF quartile | Q1-Q3 2,674, Q4 892 |
| hei_total | HEI-2010 total (step 24.2) | median 72.7, IQR 64.3-79.1 |
| bloom_pct | % of reads removed as blooms (step 17) | median 0.62 |
| log10_depth | log10(reads_after_blooms) | median 4.136 |

permanova_*.csv columns: by (margin / model), term, df, sum_sq, R2, F, p, n_samples, permutations; permanova_upf_all.csv adds metric, model, diet_term.
