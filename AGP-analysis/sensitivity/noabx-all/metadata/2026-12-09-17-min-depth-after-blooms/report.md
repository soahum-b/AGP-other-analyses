# Step 17 - minimum depth re-applied after bloom removal

Rule: keep samples with >= 1,250 reads after the step-16 bloom removal (step 7 applied the same threshold before blooms were removed).

| | samples | participants | ASVs | reads |
|---|---|---|---|---|
| step-16 table | 15,828 | 13,769 | 651,741 | 269,202,985 |
| dropped: < 1,250 non-bloom reads | 350 | 346 | | 272,451 |
| kept | 15,478 | 13,470 | 648,698 | 268,930,534 |

ASVs left without reads once the shallow samples are gone: 3,043. FFQ respondents: 4,278 before, 4,198 after.

## Non-bloom read depth of the kept samples
| min | p10 | median | p90 | max |
|---|---|---|---|---|
| 1,256 | 3,742 | 12,062 | 26,529 | 495,406 |

## Who is dropped

Dropped samples had a median 92.9% bloom reads (kept: 2.0%) and a median 11,276 reads before removal (kept: 15,318).

| collection year | dropped (350) | kept (15,478) |
|---|---|---|
| 2017 | 52 (14.9%) | 2,788 (18.0%) |
| 2016 | 108 (30.9%) | 2,446 (15.8%) |
| 2018 | 71 (20.3%) | 2,257 (14.6%) |
| 2015 | 43 (12.3%) | 1,763 (11.4%) |
| 2013 | 28 (8.0%) | 1,401 (9.1%) |
| 2019 | 26 (7.4%) | 1,343 (8.7%) |
| 2014 | 17 (4.9%) | 1,299 (8.4%) |
| 2020 | 5 (1.4%) | 1,207 (7.8%) |
| 2021 | 0 (0.0%) | 652 (4.2%) |
| 2022 | 0 (0.0%) | 245 (1.6%) |
| 2026 | 0 (0.0%) | 39 (0.3%) |
| (blank) | 0 (0.0%) | 18 (0.1%) |

| season | dropped (350) | kept (15,478) |
|---|---|---|
| winter | 80 (22.9%) | 4,311 (27.9%) |
| spring | 84 (24.0%) | 4,161 (26.9%) |
| summer | 101 (28.9%) | 3,837 (24.8%) |
| autumn | 85 (24.3%) | 3,151 (20.4%) |
| (blank) | 0 (0.0%) | 18 (0.1%) |

| has FFQ | dropped (350) | kept (15,478) |
|---|---|---|
| false | 270 (77.1%) | 11,280 (72.9%) |
| true | 80 (22.9%) | 4,198 (27.1%) |

## New metadata columns
| column | meaning |
|---|---|
| `reads_before_blooms` | reads in the step-15 cohort table (equals step 7's `reads` for the kept preparation) |
| `bloom_reads` | reads removed by step 16 |
| `reads_after_blooms` | reads remaining; the quantity this step's rule is applied to |
| `bloom_pct` | 100 x bloom_reads / reads_before_blooms - the shipping-bloom burden, a technical covariate |

- variables with data: 683; empty: 836

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-17-min-depth-after-blooms/feature_table_cohort_depth.biom
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-17-min-depth-after-blooms/agp_metadata_cohort_depth.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-17-min-depth-after-blooms/dropped_low_depth_samples.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-17-min-depth-after-blooms/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-17-min-depth-after-blooms/variable_codebook.csv
