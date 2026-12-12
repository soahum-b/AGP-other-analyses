# Step 17 - minimum depth re-applied after bloom removal

Rule: keep samples with >= 1,250 reads after the step-16 bloom removal (step 7 applied the same threshold before blooms were removed).

| | samples | participants | ASVs | reads |
|---|---|---|---|---|
| step-16 table | 12,520 | 12,520 | 549,408 | 217,994,283 |
| dropped: < 1,250 non-bloom reads | 282 | 282 | | 217,782 |
| kept | 12,238 | 12,238 | 546,730 | 217,776,501 |

ASVs left without reads once the shallow samples are gone: 2,678. FFQ respondents: 3,554 before, 3,484 after.

## Non-bloom read depth of the kept samples
| min | p10 | median | p90 | max |
|---|---|---|---|---|
| 1,256 | 3,683 | 11,948 | 27,079 | 495,406 |

## Who is dropped

Dropped samples had a median 93.2% bloom reads (kept: 2.8%) and a median 11,667 reads before removal (kept: 15,486).

| collection year | dropped (282) | kept (12,238) |
|---|---|---|
| 2016 | 87 (30.9%) | 1,899 (15.5%) |
| 2018 | 64 (22.7%) | 1,874 (15.3%) |
| 2017 | 35 (12.4%) | 1,805 (14.7%) |
| 2015 | 36 (12.8%) | 1,489 (12.2%) |
| 2013 | 25 (8.9%) | 1,143 (9.3%) |
| 2019 | 19 (6.7%) | 1,099 (9.0%) |
| 2014 | 12 (4.3%) | 1,014 (8.3%) |
| 2020 | 4 (1.4%) | 1,006 (8.2%) |
| 2021 | 0 (0.0%) | 613 (5.0%) |
| 2022 | 0 (0.0%) | 236 (1.9%) |
| 2026 | 0 (0.0%) | 37 (0.3%) |
| 2025 | 0 (0.0%) | 7 (0.1%) |

| season | dropped (282) | kept (12,238) |
|---|---|---|
| spring | 71 (25.2%) | 3,342 (27.3%) |
| winter | 71 (25.2%) | 3,324 (27.2%) |
| summer | 77 (27.3%) | 3,017 (24.7%) |
| autumn | 63 (22.3%) | 2,549 (20.8%) |
| (blank) | 0 (0.0%) | 6 (0.0%) |

| has FFQ | dropped (282) | kept (12,238) |
|---|---|---|
| false | 212 (75.2%) | 8,754 (71.5%) |
| true | 70 (24.8%) | 3,484 (28.5%) |

## New metadata columns
| column | meaning |
|---|---|
| `reads_before_blooms` | reads in the step-15 cohort table (equals step 7's `reads` for the kept preparation) |
| `bloom_reads` | reads removed by step 16 |
| `reads_after_blooms` | reads remaining; the quantity this step's rule is applied to |
| `bloom_pct` | 100 x bloom_reads / reads_before_blooms - the shipping-bloom burden, a technical covariate |

- variables with data: 683; empty: 836

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-09-17-min-depth-after-blooms/feature_table_cohort_depth.biom
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-09-17-min-depth-after-blooms/agp_metadata_cohort_depth.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-09-17-min-depth-after-blooms/dropped_low_depth_samples.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-09-17-min-depth-after-blooms/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-09-17-min-depth-after-blooms/variable_codebook.csv
