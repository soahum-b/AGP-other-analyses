# Variable codebook - step 2026-12-13-31-alpha-diversity-vs-upf

## alpha_vs_diet.csv (one row per alpha metric x exposure x stratum)

| column | meaning |
|---|---|
| alpha_metric / alpha_label | step-20 alpha column (rarefied to 1,250 reads) |
| exposure / exposure_label | diet variable: upf_pct_energy, upf_pct_grams, upf_pct_grams_excl_beverages (step 14.2), hei_total (step 24.2) |
| stratum | FFQ protocol (V4, V5, mexico-V5) or pooled (protocol as a factor in the OLS) |
| n | respondents with the exposure, the metric and a known collection year |
| spearman_rho, spearman_p, spearman_q_bh | Spearman correlation (unadjusted); BH across the 16 tests of the stratum |
| slope_per_10, slope_lo, slope_hi, slope_p, slope_q_bh | OLS slope of alpha per 10 units of exposure (10 % or 10 HEI points), 95% CI and p (HC3 SE), adjusted for year_bin, bloom_pct, log10_depth (+ ffq_protocol when pooled); BH across the stratum's 16 tests |
| std_beta | slope x SD(exposure) / SD(alpha) |
| unadjusted_slope_per_10 | the same slope without covariates |
| model_r2, n_fit | OLS R2 and rows fitted |
| alpha_mean, alpha_sd, exposure_mean, exposure_sd | descriptive, on the fitted rows |

## alpha_vs_diet_input.csv

Respondent rows (2,455): sample_name, ffq_protocol, bloom_pct, the four alpha columns, the four exposures, log10_depth, year_bin.
