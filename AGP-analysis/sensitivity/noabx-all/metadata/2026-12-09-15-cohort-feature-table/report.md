# Step 15 - cohort feature table

| | samples | ASVs | reads |
|---|---|---|---|
| step-6 table (all stool samples in the context) | 24,727 | 902,504 | 539,306,265 |
| cohort columns kept | 15,828 | 902,504 | 348,236,397 |
| after dropping ASVs with no reads in the cohort | 15,828 | 651,751 | 348,236,397 |

Cohort samples requested: 15,828; found in the table: 15,828 (all). ASVs seen only outside the cohort: 250,753.

## Per-sample read depth (cohort)
| | min | p10 | median | p90 | max |
|---|---|---|---|---|---|
| reads | 1,256 | 7,375 | 15,244 | 30,916 | 499,002 |
| ASVs observed | 12 | 117 | 230 | 400 | 1,164 |

Samples below 1,250 reads: 0 (step 7 required >= 1,250, so this should be 0).

## ASV prevalence (number of cohort samples an ASV appears in)
| samples | ASVs | % of ASVs | % of reads |
|---|---|---|---|
| 1 | 550,742 | 84.5 | 0.4 |
| 2-9 | 88,346 | 13.6 | 0.6 |
| 10-99 | 10,086 | 1.5 | 2.1 |
| 100-999 | 1,978 | 0.3 | 8.4 |
| 1,000-15,828 | 599 | 0.1 | 88.6 |

ASVs with exactly one read in the whole cohort: 185,483 (28.5%).

## ASV sequence length
| length (nt) | ASVs |
|---|---|
| 150 | 651,751 |

## Ten most abundant ASVs
| reads | % of reads | samples | sequence (first 60 nt) |
|---|---|---|---|
| 59,385,324 | 17.05 | 14,470 | `TACGGAGGGTGCAAGCGTTAATCGGAATTACTGGGCGTAAAGCGCACGCAGGCGGTTTGT...` |
| 21,466,152 | 6.16 | 13,038 | `TACGGAGGATCCGAGCGTTATCCGGATTTATTGGGTTTAAAGGGAGCGTAGATGGATGTT...` |
| 9,204,828 | 2.64 | 14,068 | `TACGGAGGATCCGAGCGTTATCCGGATTTATTGGGTTTAAAGGGAGCGTAGGCGGACGCT...` |
| 8,108,964 | 2.33 | 6,861 | `TACGGAGGATCCGAGCGTTATCCGGATTTATTGGGTTTAAAGGGAGCGTAGATGGATGTT...` |
| 8,014,741 | 2.30 | 14,848 | `AACGTAGGTCACAAGCGTTGTCCGGAATTACTGGGTGTAAAGGGAGCGCAGGCGGGAAGA...` |
| 7,501,695 | 2.15 | 6,268 | `TACGGAGGGTGCAAGCGTTAATCGGAATTACTGGGCGTAAAGCGCACGCAGGCGGTCTGT...` |
| 7,402,063 | 2.13 | 6,746 | `TACGGAAGGTCCGGGCGTTATCCGGATTTATTGGGTTTAAAGGGAGCGTAGGCCGGAGAT...` |
| 6,791,272 | 1.95 | 13,049 | `TACGTATGGTGCAAGCGTTATCCGGATTTACTGGGTGTAAAGGGAGCGCAGGCGGTGCGG...` |
| 6,766,562 | 1.94 | 13,234 | `AACGTAGGTCACAAGCGTTGTCCGGAATTACTGGGTGTAAAGGGAGCGCAGGCGGGAAGA...` |
| 5,329,308 | 1.53 | 13,984 | `TACGGAGGATCCGAGCGTTATCCGGATTTATTGGGTTTAAAGGGAGCGTAGGTGGATTGT...` |

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-15-cohort-feature-table/feature_table_cohort.biom
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-15-cohort-feature-table/asv_sequences.fna
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-15-cohort-feature-table/sample_read_depth.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-15-cohort-feature-table/asv_summary.csv
