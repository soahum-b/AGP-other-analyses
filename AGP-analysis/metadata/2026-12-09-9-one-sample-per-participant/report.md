# Step 9 - one sample per participant

Preference order: (1) sample with a linked FFQ, (2) most reads, (3) lower sample ID (exact ties only).

Cohort switch AGP_COHORT = `primary` -> rule applied.

## Flow
| stage | samples |
|---|---|
| FFQ-linked table from step 8.2 | 11,035 |
| dropped: repeat samples of the same participant | -1,314 |
| **kept: analysis cohort, one sample per participant** | **9,721** |

- participants (host_subject_id): 9,721 (one row each)
- participants who had more than one sample: 609
- cohort participants with an FFQ on the kept sample: 2,664 (participants with an FFQ on any sample before this step: 2,664 - must be equal)
- variables with data: 570; empty: 844

## Why repeats were dropped
| reason | dropped samples |
|---|---|
| kept sample has more reads | 1,221 |
| kept sample has FFQ | 93 |

## Samples per participant before this step
| samples | participants |
|---|---|
| 1 | 9,112 |
| 2 | 363 |
| 3 | 73 |
| 4 | 105 |
| 5 | 35 |
| 6 | 9 |
| 7 | 5 |
| 8 | 2 |
| 9 | 2 |
| 10 | 3 |
| >10 | 12 |

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-9-one-sample-per-participant/agp_metadata_cohort.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-9-one-sample-per-participant/dropped_repeat_samples.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-9-one-sample-per-participant/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-9-one-sample-per-participant/variable_codebook.csv
