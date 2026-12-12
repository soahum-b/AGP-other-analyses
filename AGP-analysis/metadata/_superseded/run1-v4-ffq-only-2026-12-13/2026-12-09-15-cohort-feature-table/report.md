# Step 15 - cohort feature table

| | samples | ASVs | reads |
|---|---|---|---|
| step-6 table (all stool samples in the context) | 24,727 | 902,504 | 539,306,265 |
| cohort columns kept | 9,313 | 902,504 | 209,738,780 |
| after dropping ASVs with no reads in the cohort | 9,313 | 433,421 | 209,738,780 |

Cohort samples requested: 9,313; found in the table: 9,313 (all). ASVs seen only outside the cohort: 469,083.

## Per-sample read depth (cohort)
| | min | p10 | median | p90 | max |
|---|---|---|---|---|---|
| reads | 1,256 | 7,471 | 15,439 | 31,248 | 499,002 |
| ASVs observed | 19 | 125 | 238 | 416 | 1,164 |

Samples below 1,250 reads: 0 (step 7 required >= 1,250, so this should be 0).

## ASV prevalence (number of cohort samples an ASV appears in)
| samples | ASVs | % of ASVs | % of reads |
|---|---|---|---|
| 1 | 369,523 | 85.3 | 0.5 |
| 2-9 | 55,268 | 12.8 | 0.7 |
| 10-99 | 6,675 | 1.5 | 2.8 |
| 100-999 | 1,533 | 0.4 | 10.5 |
| 1,000-9,313 | 422 | 0.1 | 85.5 |

ASVs with exactly one read in the whole cohort: 124,878 (28.8%).

## ASV sequence length
| length (nt) | ASVs |
|---|---|
| 150 | 433,421 |

## Ten most abundant ASVs
| reads | % of reads | samples | sequence (first 60 nt) |
|---|---|---|---|
| 36,651,737 | 17.47 | 8,617 | `TACGGAGGGTGCAAGCGTTAATCGGAATTACTGGGCGTAAAGCGCACGCAGGCGGTTTGT...` |
| 11,766,086 | 5.61 | 7,641 | `TACGGAGGATCCGAGCGTTATCCGGATTTATTGGGTTTAAAGGGAGCGTAGATGGATGTT...` |
| 5,443,363 | 2.60 | 8,399 | `TACGGAGGATCCGAGCGTTATCCGGATTTATTGGGTTTAAAGGGAGCGTAGGCGGACGCT...` |
| 4,958,828 | 2.36 | 3,760 | `TACGGAGGGTGCAAGCGTTAATCGGAATTACTGGGCGTAAAGCGCACGCAGGCGGTCTGT...` |
| 4,905,858 | 2.34 | 8,872 | `AACGTAGGTCACAAGCGTTGTCCGGAATTACTGGGTGTAAAGGGAGCGCAGGCGGGAAGA...` |
| 4,842,584 | 2.31 | 4,006 | `TACGGAAGGTCCGGGCGTTATCCGGATTTATTGGGTTTAAAGGGAGCGTAGGCCGGAGAT...` |
| 4,820,981 | 2.30 | 4,366 | `TACGGAGGATCCGAGCGTTATCCGGATTTATTGGGTTTAAAGGGAGCGTAGATGGATGTT...` |
| 4,330,445 | 2.06 | 8,025 | `AACGTAGGTCACAAGCGTTGTCCGGAATTACTGGGTGTAAAGGGAGCGCAGGCGGGAAGA...` |
| 4,003,293 | 1.91 | 7,783 | `TACGTATGGTGCAAGCGTTATCCGGATTTACTGGGTGTAAAGGGAGCGCAGGCGGTGCGG...` |
| 2,806,910 | 1.34 | 8,270 | `TACGGAGGATCCGAGCGTTATCCGGATTTATTGGGTTTAAAGGGAGCGTAGGTGGATTGT...` |

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-15-cohort-feature-table/feature_table_cohort.biom
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-15-cohort-feature-table/asv_sequences.fna
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-15-cohort-feature-table/sample_read_depth.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-15-cohort-feature-table/asv_summary.csv
