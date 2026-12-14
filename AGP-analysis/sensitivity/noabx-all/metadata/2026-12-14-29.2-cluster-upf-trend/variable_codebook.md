# Variable codebook - step 2026-12-14-29.2-cluster-upf-trend

## trend_per_cluster.csv - one row per clustering x contrast x cluster

| variable | meaning |
|---|---|
| clustering | `dmm_K<k>` (step-25 assignments_all_K.csv, K = 2..10) or `phenograph` (step 26) |
| contrast | upf_energy / upf_weight / upf_weight_excl_beverages / hei (step-29 CONTRASTS) |
| cluster | cluster label (MT<i> for DMM, PG<i> for Phenograph) |
| n, informative | respondents of the contrast in the cluster; informative = n >= 30 |
| n_Q1..n_Q4, pct_Q1..pct_Q4 | respondents of the cluster in each within-protocol quartile; % of the cluster's respondents (sum 100) |
| trend_T, trend_z, trend_p, trend_q_bh | Cochran-Armitage trend statistic (scores 1-4, permutation variance), z, two-sided p, BH across the clusters of the clustering |
| slope_or_per_quartile (_lo, _hi), slope_converged | odds ratio of membership per quartile step from a logistic fit on the score, Wald 95% CI |
| q4rest_or (_lo, _hi), q4rest_fisher_p, q4rest_q_bh | Q4 vs Q1-Q3 odds ratio (Woolf CI, 0.5 added if a cell is zero), Fisher p, BH |
| q4rest_cmh_or_protocol, q4rest_cmh_p_protocol, q4rest_breslow_day_p, q4rest_strata | CMH stratified on ffq_protocol (step-29 cmh()) |
| q1rest_* | the same for Q1 vs Q2-Q4 (OR > 1 = cluster enriched for Q1) |
| ext_or_recomputed (_lo, _hi) | Q4 vs Q1 OR recomputed here on the Q1+Q4 respondents (should equal step 29) |
| step29_or_q4_vs_q1, step29_or_lo, step29_or_hi, step29_fisher_p, step29_q_bh, step29_cmh_p_protocol | copied from step-29 enrichment_per_cluster.csv |
| step29_or_matches, step29_survives | abs(step-29 OR - recomputed) < 1e-6, or both undefined (cluster with no Q1/Q4 respondent); step-29 survival rule (q_BH < 0.05 and CMH-on-protocol p < 0.05) |

## global_tests.csv - one row per clustering x contrast

| variable | meaning |
|---|---|
| chi2, df, p, cramers_v, n | chi-square of cluster x quartile (4 columns) on all respondents of the contrast; V = sqrt(chi2 / (n min(r-1, 3))) |
| n_Q1..n_Q4, baseline_pct_Q1..Q4 | respondents per quartile and their share (the dashed baseline of the composition figures) |
| n_clusters, n_informative | clusters; clusters with n >= 30 |
| n_trend_bh, n_q4rest_bh, n_q4rest_bh_cmh, n_q1rest_bh, n_q1rest_bh_cmh | informative clusters with q_BH < 0.05 for each test (+ CMH-on-protocol p < 0.05) |
| n_step29_bh, n_both_trend_and_step29, n_trend_only, n_step29_only | informative clusters significant (q_BH) in the step-29 extreme test; in both; in one only |
| step29_or_all_match | every cluster's recomputed Q4-vs-Q1 OR equals the step-29 table |

## concordance.csv - informative clusters only

sig_trend / sig_step29 (q_BH < 0.05), category (both / trend only / extremes only / neither), direction_trend, direction_agrees (sign of trend z = sign of log step-29 OR), tail (which of Q4-vs-rest / Q1-vs-rest is BH-significant).
