# Step 7 - minimum read depth (1,250 reads)

## Flow
| stage | samples |
|---|---|
| healthy-subset samples from step 5 | 17,437 |
| dropped: not in the feature table (sequencing not in the Deblur context) | -1,435 |
| dropped: fewer than 1,250 reads | -174 |
| **kept: healthy-subset samples with >= 1,250 reads** | **15,828** |

- unique participants (host_subject_id): 13,769
- participants with more than one sample: 851
- variables with data: 568; empty: 838

## Reads per sample
| statistic | all samples in feature table | kept samples |
|---|---|---|
| count | 24,727 | 15,828 |
| min | 2 | 1,256 |
| 5% | 4,506 | 5,325 |
| 25% | 10,767 | 10,942 |
| 50% | 15,230 | 15,244 |
| mean | 21,810 | 22,001 |
| 75% | 21,777 | 21,548 |
| 95% | 40,873 | 40,573 |
| max | 499,002 | 499,002 |

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-7-min-read-depth/agp_metadata_healthy_min_depth.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-7-min-read-depth/read_depth.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-7-min-read-depth/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-7-min-read-depth/variable_codebook.csv
