# Step 7 - minimum read depth (1,250 reads)

## Flow
| stage | samples |
|---|---|
| healthy-subset samples from step 5 | 12,100 |
| dropped: not in the feature table (sequencing not in the Deblur context) | -957 |
| dropped: fewer than 1,250 reads | -108 |
| **kept: healthy-subset samples with >= 1,250 reads** | **11,035** |

- unique participants (host_subject_id): 9,721
- participants with more than one sample: 609
- variables with data: 560; empty: 846

## Reads per sample
| statistic | all samples in feature table | kept samples |
|---|---|---|
| count | 24,727 | 11,035 |
| min | 2 | 1,256 |
| 5% | 4,506 | 5,376 |
| 25% | 10,767 | 10,908 |
| 50% | 15,230 | 15,243 |
| mean | 21,810 | 21,785 |
| 75% | 21,777 | 21,493 |
| 95% | 40,873 | 40,337 |
| max | 499,002 | 499,002 |

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-7-min-read-depth/agp_metadata_healthy_min_depth.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-7-min-read-depth/read_depth.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-7-min-read-depth/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-7-min-read-depth/variable_codebook.csv
