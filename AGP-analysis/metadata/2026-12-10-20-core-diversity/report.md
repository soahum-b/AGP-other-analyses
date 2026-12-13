# Step 20 - core diversity at 1,250 reads

Inputs: step-19 rarefied table (9,127 samples, 119,431 ASVs); Greengenes2 2024.09 phylogeny sheared to 119,431 tips. Alpha: observed features, Shannon, Pielou evenness, Faith's PD. Beta: Jaccard, Bray-Curtis, unweighted and weighted UniFrac, with PCoA. Commands in `commands.sh`.

## Alpha diversity
| metric | min | p10 | median | p90 | max |
|---|---|---|---|---|---|
| observed_features | 5.00 | 79.00 | 129.00 | 185.00 | 315.00 |
| shannon | 0.07 | 3.80 | 5.20 | 6.07 | 7.20 |
| pielou_evenness | 0.03 | 0.60 | 0.74 | 0.82 | 0.93 |
| faith_pd | 975.52 | 3,968.94 | 5,705.27 | 7,628.40 | 11,950.15 |

## PCoA variance explained (first three axes)
| metric | PC1 | PC2 | PC3 |
|---|---|---|---|
| jaccard | 3.2% | 2.2% | 1.3% |
| bray_curtis | 5.4% | 3.8% | 3.3% |
| unweighted_unifrac | 6.6% | 2.9% | 2.6% |
| weighted_unifrac | 28.5% | 9.8% | 4.8% |

PERMANOVA against the technical covariates: step 22.

- variables with data: 679; empty: 844

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-20-core-diversity/tree_cohort.qza
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-20-core-diversity/alpha
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-20-core-diversity/beta
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-20-core-diversity/alpha_diversity_d1250.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-20-core-diversity/pcoa_proportion_explained.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-20-core-diversity/agp_metadata_cohort_diversity.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-20-core-diversity/variable_codebook.md
