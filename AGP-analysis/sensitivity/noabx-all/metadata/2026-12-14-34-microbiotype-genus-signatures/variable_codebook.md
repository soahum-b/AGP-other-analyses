# Step 34 variable codebook

## genus_signatures_long.csv (one row per clustering x component x genus)

| variable | meaning |
|---|---|
| cohort | primary / noabx / noabx-all |
| clustering | dmm_K2, dmm_K4, dmm_K10 (step-25 DMM components at that K) or phenograph (step-26 Phenograph, k = 30) |
| component | component / cluster label (MT1.., PG1..) |
| n_in, n_out | samples inside / outside the component |
| feature | full GG2 lineage of the genus (step-23 feature set, prevalence >= 10 %) |
| genus, family, order | short names (numeric GG2 suffixes stripped; an empty genus is given as 'family (unclassified genus)') |
| mean_pct_in, mean_pct_out | mean relative abundance in % of reads inside / outside |
| median_pct_in, median_pct_out | median relative abundance in % inside / outside |
| prevalence_in, prevalence_out | fraction of samples with ppm > 0 inside / outside |
| geom_mean_ppm_in, geom_mean_ppm_out | geometric mean of (ppm + 1) inside / outside |
| log2fc | log2(geom_mean_ppm_in / geom_mean_ppm_out) - the JAMS / step-26 fold change |
| mwu_U, p_mwu | two-sided Mann-Whitney U statistic (inside sample) and p on ppm |
| q_bh | Benjamini-Hochberg across every genus x component test of the clustering |
| discriminating | q_bh < 0.01 and abs(log2fc) >= 1 |

## component_labels.csv (one row per clustering x component)

| variable | meaning |
|---|---|
| n, pct_of_cohort | component size and share of the cohort |
| label | composition label: 'A-B type' = two most abundant significantly-enriched genera among the five most abundant inside (filled with the most abundant non-depleted genera; '(not distinctive)' when neither is enriched); '; markers X, Y' = the two discriminating enriched genera with the largest log2FC present in >= 25 % of the component's samples; '/ X-poor' = most abundant-outside genus (>= 2 % mean share outside) depleted at log2FC <= -1; '/ Order-rich' = >= 50 % of the top-15 enriched genera from one order different from A's |
| top3_genera_mean_share | three most abundant genera with mean share inside |
| other_mean_pct | mean share of the pooled low-prevalence genera ('other') |
| n_enriched, n_depleted | discriminating genera with log2fc > 0 / < 0 |
| top8_enriched, top8_depleted | discriminating genera (q < 0.01 and abs(log2fc) >= 1) ranked by log2FC |
| top8_enriched_q01, top8_depleted_q01 | genera with q < 0.01 ranked by log2FC without the fold-change threshold (with log2FC), for components where few genera reach abs(log2fc) >= 1 |
| upf_direction | step 29, contrast upf_energy: enriched / depleted when q_BH < 0.05 and CMH-on-FFQ-protocol p < 0.05, else neutral |
| upf_or, upf_or_lo, upf_or_hi | step-29 odds ratio Q4 vs Q1 (in cluster vs others) with Woolf 95 % CI |
| upf_q_bh, upf_cmh_p_protocol, upf_n_contrast | step-29 BH q (across the clusters of the clustering), CMH p stratified on FFQ protocol, Q1+Q4 samples in the cluster |
