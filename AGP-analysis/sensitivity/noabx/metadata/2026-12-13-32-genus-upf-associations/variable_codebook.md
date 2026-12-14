# Variable codebook - step 2026-12-13-32-genus-upf-associations

## genus_associations.csv (one row per genus x exposure x transform)

| column | meaning |
|---|---|
| exposure | upf_pct_energy (step 14.2) or hei_total (step 24.2) |
| transform | log2ppm = log2(ppm + 1), ppm of all genus-level reads (step 26 convention); clr = centred log-ratio over the kept genera + other, pseudocount 0.5 |
| lineage / genus | GG2 level-6 lineage and its genus label (unclassified genera named by their deepest named rank) |
| n | respondents fitted (exposure present, protocol known, collection year known) |
| beta_per_10, se_per_10, ci_lo_per_10, ci_hi_per_10 | OLS slope x 10 (per 10 % of energy or 10 HEI points), HC3 SE and 95% CI, adjusted for ffq_protocol, year_bin, bloom_pct, log10_depth |
| t, p, q_bh | test of the slope; BH across the kept genera within exposure x transform |
| prevalence, mean_ppm | share of cohort samples with the genus; mean ppm in the cohort |
| step26_microbiotype_defining | microbiotypes (step 26 MWU q < 0.01, abs log2FC >= 1) the genus defines, + enriched / - depleted; blank if none |

## top_hits.csv

The q < 0.05 genera on log2 ppm, top 20 per direction and exposure by p, with the CLR slope and q beside (direction = up / down).

## genus_associations_wide.csv

One row per genus; beta_per_10__<exposure>__<transform> and q_bh__<exposure>__<transform>.
