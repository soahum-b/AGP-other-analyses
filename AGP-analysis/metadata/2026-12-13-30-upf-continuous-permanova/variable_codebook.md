# Variable codebook - step 2026-12-13-30-upf-continuous-permanova: model_input.csv

One row per respondent in the PERMANOVA sample set (n = 2,455).

| variable | meaning | values / summary |
|---|---|---|
| sample_name | AGP sample ID | |
| ffq_protocol | VioScreen protocol (step 8.2) | V4 1,583, V5 687, mexico-V5 185 |
| year_bin | collection year binned (2012-2013, single years 2014-2021, 2022+) | 2012-2013 7, 2014 46, 2015 245, 2016 504, 2017 326, 2018 303, 2019 176, 2020 347, 2021 375, 2022+ 126 |
| upf_quartile_within_protocol | quartile of upf_pct_energy among the cohort's respondents of the same protocol | Q1 617, Q2 616, Q3 610, Q4 612 |
| upf_pct_energy | UPF (NOVA 4) share of energy, % (step 14.2) | median 24.8, IQR 15.5-35.7 |
| upf_q4 | Q4 vs Q1-Q3 of the within-protocol UPF quartile | Q1-Q3 1,843, Q4 612 |
| hei_total | HEI-2010 total (step 24.2) | median 73.7, IQR 66.0-79.8 |
| bloom_pct | % of reads removed as blooms (step 17) | median 0.69 |
| log10_depth | log10(reads_after_blooms) | median 4.128 |

permanova_*.csv columns: by (margin / model), term, df, sum_sq, R2, F, p, n_samples, permutations; permanova_upf_all.csv adds metric, model, diet_term.
