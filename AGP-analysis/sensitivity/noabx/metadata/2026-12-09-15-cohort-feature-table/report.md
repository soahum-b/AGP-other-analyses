# Step 15 - cohort feature table

| | samples | ASVs | reads |
|---|---|---|---|
| step-6 table (all stool samples in the context) | 24,727 | 902,504 | 539,306,265 |
| cohort columns kept | 12,520 | 902,504 | 284,424,656 |
| after dropping ASVs with no reads in the cohort | 12,520 | 549,418 | 284,424,656 |

Cohort samples requested: 12,520; found in the table: 12,520 (all). ASVs seen only outside the cohort: 353,086.

## Per-sample read depth (cohort)
| | min | p10 | median | p90 | max |
|---|---|---|---|---|---|
| reads | 1,256 | 7,446 | 15,394 | 31,557 | 499,002 |
| ASVs observed | 19 | 120 | 232 | 410 | 1,164 |

Samples below 1,250 reads: 0 (step 7 required >= 1,250, so this should be 0).

## ASV prevalence (number of cohort samples an ASV appears in)
| samples | ASVs | % of ASVs | % of reads |
|---|---|---|---|
| 1 | 466,153 | 84.8 | 0.4 |
| 2-9 | 72,575 | 13.2 | 0.6 |
| 10-99 | 8,433 | 1.5 | 2.4 |
| 100-999 | 1,739 | 0.3 | 9.3 |
| 1,000-12,520 | 518 | 0.1 | 87.2 |

ASVs with exactly one read in the whole cohort: 156,194 (28.4%).

## ASV sequence length
| length (nt) | ASVs |
|---|---|
| 150 | 549,418 |

## Ten most abundant ASVs
| reads | % of reads | samples | sequence (first 60 nt) |
|---|---|---|---|
| 49,788,124 | 17.50 | 11,560 | `TACGGAGGGTGCAAGCGTTAATCGGAATTACTGGGCGTAAAGCGCACGCAGGCGGTTTGT...` |
| 17,016,603 | 5.98 | 10,273 | `TACGGAGGATCCGAGCGTTATCCGGATTTATTGGGTTTAAAGGGAGCGTAGATGGATGTT...` |
| 7,572,769 | 2.66 | 11,208 | `TACGGAGGATCCGAGCGTTATCCGGATTTATTGGGTTTAAAGGGAGCGTAGGCGGACGCT...` |
| 6,596,606 | 2.32 | 5,691 | `TACGGAGGATCCGAGCGTTATCCGGATTTATTGGGTTTAAAGGGAGCGTAGATGGATGTT...` |
| 6,479,724 | 2.28 | 11,822 | `AACGTAGGTCACAAGCGTTGTCCGGAATTACTGGGTGTAAAGGGAGCGCAGGCGGGAAGA...` |
| 6,440,823 | 2.26 | 5,021 | `TACGGAGGGTGCAAGCGTTAATCGGAATTACTGGGCGTAAAGCGCACGCAGGCGGTCTGT...` |
| 6,368,025 | 2.24 | 5,392 | `TACGGAAGGTCCGGGCGTTATCCGGATTTATTGGGTTTAAAGGGAGCGTAGGCCGGAGAT...` |
| 5,684,687 | 2.00 | 10,585 | `AACGTAGGTCACAAGCGTTGTCCGGAATTACTGGGTGTAAAGGGAGCGCAGGCGGGAAGA...` |
| 5,330,976 | 1.87 | 10,375 | `TACGTATGGTGCAAGCGTTATCCGGATTTACTGGGTGTAAAGGGAGCGCAGGCGGTGCGG...` |
| 4,199,869 | 1.48 | 11,089 | `TACGGAGGATCCGAGCGTTATCCGGATTTATTGGGTTTAAAGGGAGCGTAGGTGGATTGT...` |

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-09-15-cohort-feature-table/feature_table_cohort.biom
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-09-15-cohort-feature-table/asv_sequences.fna
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-09-15-cohort-feature-table/sample_read_depth.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-09-15-cohort-feature-table/asv_summary.csv
