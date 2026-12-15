# notes_for_docs - 2026-12-15-7-upf-association (cohort primary)

## README step row

| 7 | UPF association | `scp/2026-12-15-7-upf-association/main.py` (step 29 / 29.2 helpers imported) | step-6 enzyme microbiotypes (core K = 2..8, broad K*, LPS K*), step-4 scores and EC profiles, AGP step 26 coordinates | `metadata/2026-12-15-7-upf-association/enrichment_per_cluster.csv` (244 rows), `trend_per_cluster.csv`, `global_tests.csv`, `score_vs_diet.csv`, `ec_vs_diet.csv`, 20 figures + panels |

## Decisions rows

| step-29 / 29.2 functions imported from AGP-analysis rather than copied | identical statistics and figure conventions for the genus and the enzyme microbiotypes |
| sample NSTI added to the step-31 covariate set of the continuous models | a score-UPF slope that tracks reference coverage is an artefact (PLAN.md section 3) |
| per-EC outcome log2(ppm + 1) | ppm are right-skewed with zeros; the log2 scale gives slopes in fold-change units |
| every composition figure shows Q1-Q4 with the cohort baseline dashed | PLAN.md section 5 (the user's request after steps 27 / 29) |
| sensitivity branches not run | no PICRUSt2 run for noabx / noabx-all |

## METHODS paragraph

UPF association. Each enzyme clustering (core matrix at K = 2-8, broad and LPS matrices at their K*) was tested with the step-29 and 29.2 procedures against the within-protocol quartiles of UPF % energy, UPF % food weight (with and without beverages) and HEI-2010: per cluster, Q4 vs Q1 Fisher odds ratio with Woolf CI, Benjamini-Hochberg across the clusters of a clustering and Cochran-Mantel-Haenszel tests stratified on FFQ protocol and on collection-year bin (Breslow-Day homogeneity); across all four quartiles, the Cochran-Armitage trend, the logistic odds per quartile step and the Q4-vs-rest and Q1-vs-rest odds ratios; globally, chi-square and Cramer's V over Q1 + Q4 and over Q1-Q4. The four scores were related to the continuous exposures by Spearman correlation (pooled and within protocol) and by OLS with FFQ protocol, collection-year bin, bloom %, log10 depth and sample NSTI as covariates (HC3 standard errors; effects per 10 % of energy or 10 HEI points; BH over the score x exposure tests), and the same model was fitted per scoreable core and Lpx EC with log2(ppm + 1) as the outcome.

## RESULTS paragraph

UPF % energy (2,455 respondents): core_K8 four-quartile chi-square p = 0.69 (V = 0.049), Q4 vs Q1 p = 0.3 (V = 0.082); broad_K6 four-quartile chi-square p = 0.12 (V = 0.054), Q4 vs Q1 p = 0.027 (V = 0.101); broad_K8 four-quartile chi-square p = 0.13 (V = 0.062), Q4 vs Q1 p = 0.018 (V = 0.117); lps_K4 four-quartile chi-square p = 0.026 (V = 0.051), Q4 vs Q1 p = 0.2 (V = 0.062); lps_K8 four-quartile chi-square p = 0.22 (V = 0.059), Q4 vs Q1 p = 0.072 (V = 0.103). Clusters surviving BH and CMH on protocol: broad_K6 EM6 (OR 2.01, 1.30-3.09; q = 0.009; CMH p = 0.0017); broad_K8 EM7 (OR 1.94, 1.24-3.06; q = 0.031; CMH p = 0.0046). Significant trends across Q1-Q4: broad_K6 EM6 (z = +3.42, q = 0.0037, 18 / 22 / 27 / 33 %); broad_K8 EM7 (z = +3.17, q = 0.012, 17 / 22 / 29 / 32 %). Continuous (pooled, adjusted): mucin_core_score rho = +0.100, +29.6 ppm per 10 % energy (95% CI -68.7 to +127.9, q = 0.68); mucin_broad_score rho = +0.109, +68.6 ppm per 10 % energy (95% CI -71.7 to +209.0, q = 0.56); mucin_sulfatase_score rho = +0.097, +3.9 ppm per 10 % energy (95% CI -6.2 to +14.1, q = 0.6); lps_score rho = +0.136, +33.2 ppm per 10 % energy (95% CI -27.9 to +94.4, q = 0.56). Within protocol the UPF % energy Spearman correlations were near zero (V4 / V5 / mexico-V5: mucin_core_score +0.01 / +0.05 / +0.03; mucin_broad_score +0.02 / +0.06 / +0.02; mucin_sulfatase_score +0.01 / +0.05 / +0.06; lps_score +0.02 / +0.01 / +0.11), so the pooled correlations reflect the protocol difference in both scores and UPF share rather than a within-instrument gradient. HEI-2010: mucin_core_score rho = -0.074, -200.1 ppm per 10 points (q = 0.006); mucin_broad_score rho = -0.083, -322.5 ppm per 10 points (q = 0.002); mucin_sulfatase_score rho = -0.065, -16.5 ppm per 10 points (q = 0.03); lps_score rho = -0.057, -56.4 ppm per 10 points (q = 0.43).

## Not run

Sensitivity branches noabx / noabx-all (no PICRUSt2 run; rerun with AGP_COHORT=<branch> once steps 2-6 exist there).
