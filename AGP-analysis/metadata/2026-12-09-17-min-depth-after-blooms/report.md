# Step 17 - minimum depth re-applied after bloom removal

Rule: keep samples with >= 1,250 reads after the step-16 bloom removal (step 7 applied the same threshold before blooms were removed).

| | samples | participants | ASVs | reads |
|---|---|---|---|---|
| step-16 table | 9,313 | 9,313 | 433,161 | 160,722,716 |
| dropped: < 1,250 non-bloom reads | 186 | 186 | | 148,783 |
| kept | 9,127 | 9,127 | 431,250 | 160,573,933 |

ASVs left without reads once the shallow samples are gone: 1,911. FFQ respondents: 2,619 before, 2,576 after.

## Non-bloom read depth of the kept samples
| min | p10 | median | p90 | max |
|---|---|---|---|---|
| 1,256 | 3,683 | 11,925 | 26,813 | 495,406 |

## Who is dropped

Dropped samples had a median 92.9% bloom reads (kept: 2.9%) and a median 11,860 reads before removal (kept: 15,497).

| collection year | dropped (186) | kept (9,127) |
|---|---|---|
| 2016 | 56 (30.1%) | 1,478 (16.2%) |
| 2018 | 48 (25.8%) | 1,418 (15.5%) |
| 2017 | 27 (14.5%) | 1,388 (15.2%) |
| 2015 | 22 (11.8%) | 1,131 (12.4%) |
| 2019 | 12 (6.5%) | 842 (9.2%) |
| 2013 | 12 (6.5%) | 812 (8.9%) |
| 2014 | 8 (4.3%) | 740 (8.1%) |
| 2020 | 1 (0.5%) | 705 (7.7%) |
| 2021 | 0 (0.0%) | 419 (4.6%) |
| 2022 | 0 (0.0%) | 147 (1.6%) |
| 2026 | 0 (0.0%) | 30 (0.3%) |
| 2025 | 0 (0.0%) | 6 (0.1%) |

| season | dropped (186) | kept (9,127) |
|---|---|---|
| spring | 44 (23.7%) | 2,501 (27.4%) |
| winter | 49 (26.3%) | 2,501 (27.4%) |
| summer | 50 (26.9%) | 2,226 (24.4%) |
| autumn | 43 (23.1%) | 1,896 (20.8%) |
| (blank) | 0 (0.0%) | 3 (0.0%) |

| has FFQ | dropped (186) | kept (9,127) |
|---|---|---|
| false | 143 (76.9%) | 6,551 (71.8%) |
| true | 43 (23.1%) | 2,576 (28.2%) |

## New metadata columns
| column | meaning |
|---|---|
| `reads_before_blooms` | reads in the step-15 cohort table (equals step 7's `reads` for the kept preparation) |
| `bloom_reads` | reads removed by step 16 |
| `reads_after_blooms` | reads remaining; the quantity this step's rule is applied to |
| `bloom_pct` | 100 x bloom_reads / reads_before_blooms - the shipping-bloom burden, a technical covariate |

- variables with data: 675; empty: 844

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-17-min-depth-after-blooms/feature_table_cohort_depth.biom
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-17-min-depth-after-blooms/agp_metadata_cohort_depth.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-17-min-depth-after-blooms/dropped_low_depth_samples.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-17-min-depth-after-blooms/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-17-min-depth-after-blooms/variable_codebook.csv
