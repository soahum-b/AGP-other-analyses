# Step 22 - PERMANOVA of technical covariates (vegan::adonis2, 999 permutations, seed 20261210)

Formula: `~ collection_year+bloom_pct+log10_depth` (collection_year as a factor). Metadata rows 9,127; samples with a missing covariate (collection year unknown: 3) dropped from this test only: 3; samples tested 9,124.

## Whole model
| metric | df | R2 | F | p |
|---|---|---|---|---|
| unweighted_unifrac | 16 | 0.0280 | 16.37 | 0.001 |
| weighted_unifrac | 16 | 0.0468 | 27.97 | 0.001 |
| bray_curtis | 16 | 0.0157 | 9.07 | 0.001 |
| jaccard | 16 | 0.0127 | 7.31 | 0.001 |

## Marginal terms (each adjusted for the other two)
| metric | term | df | R2 | F | p |
|---|---|---|---|---|---|
| unweighted_unifrac | collection_year | 14 | 0.0176 | 11.75 | 0.001 |
| unweighted_unifrac | bloom_pct | 1 | 0.0050 | 47.14 | 0.001 |
| unweighted_unifrac | log10_depth | 1 | 0.0016 | 14.79 | 0.001 |
| weighted_unifrac | collection_year | 14 | 0.0339 | 23.10 | 0.001 |
| weighted_unifrac | bloom_pct | 1 | 0.0094 | 89.79 | 0.001 |
| weighted_unifrac | log10_depth | 1 | 0.0006 | 6.16 | 0.001 |
| bray_curtis | collection_year | 14 | 0.0101 | 6.68 | 0.001 |
| bray_curtis | bloom_pct | 1 | 0.0036 | 33.60 | 0.001 |
| bray_curtis | log10_depth | 1 | 0.0005 | 4.30 | 0.001 |
| jaccard | collection_year | 14 | 0.0083 | 5.50 | 0.001 |
| jaccard | bloom_pct | 1 | 0.0021 | 19.19 | 0.001 |
| jaccard | log10_depth | 1 | 0.0007 | 6.13 | 0.001 |

R2 is the share of community variation attributable to shipping/sequencing nuisance; the three terms are covariates in every later model whatever their size.

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-22-technical-permanova/permanova_technical_covariates.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-22-technical-permanova/permanova_unweighted_unifrac.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-22-technical-permanova/permanova_weighted_unifrac.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-22-technical-permanova/permanova_bray_curtis.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-22-technical-permanova/permanova_jaccard.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-22-technical-permanova/unweighted_unifrac_distance_matrix.tsv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-22-technical-permanova/weighted_unifrac_distance_matrix.tsv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-22-technical-permanova/bray_curtis_distance_matrix.tsv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-22-technical-permanova/jaccard_distance_matrix.tsv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-22-technical-permanova/commands.sh
