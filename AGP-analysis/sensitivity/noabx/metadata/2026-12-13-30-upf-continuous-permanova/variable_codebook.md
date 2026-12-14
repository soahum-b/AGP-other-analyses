# Variable codebook - step 2026-12-13-30-upf-continuous-permanova: model_input.csv

One row per respondent in the PERMANOVA sample set (n = 3,338).

| variable | meaning | values / summary |
|---|---|---|
| sample_name | AGP sample ID | |
| ffq_protocol | VioScreen protocol (step 8.2) | V4 2,066, V5 975, mexico-V5 297 |
| year_bin | collection year binned (2012-2013, single years 2014-2021, 2022+) | 2012-2013 10, 2014 58, 2015 336, 2016 636, 2017 420, 2018 403, 2019 237, 2020 496, 2021 532, 2022+ 210 |
| upf_quartile_within_protocol | quartile of upf_pct_energy among the cohort's respondents of the same protocol | Q1 844, Q2 833, Q3 834, Q4 827 |
| upf_pct_energy | UPF (NOVA 4) share of energy, % (step 14.2) | median 25.8, IQR 15.9-36.6 |
| upf_q4 | Q4 vs Q1-Q3 of the within-protocol UPF quartile | Q1-Q3 2,511, Q4 827 |
| hei_total | HEI-2010 total (step 24.2) | median 72.7, IQR 64.5-79.1 |
| bloom_pct | % of reads removed as blooms (step 17) | median 0.60 |
| log10_depth | log10(reads_after_blooms) | median 4.139 |

permanova_*.csv columns: by (margin / model), term, df, sum_sq, R2, F, p, n_samples, permutations; permanova_upf_all.csv adds metric, model, diet_term.
