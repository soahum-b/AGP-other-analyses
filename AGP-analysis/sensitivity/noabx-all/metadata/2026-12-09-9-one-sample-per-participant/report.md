# Step 9 - one sample per participant

Preference order: (1) sample with a linked FFQ, (2) most reads, (3) lower sample ID (exact ties only).

Cohort switch AGP_COHORT = `noabx-all` -> rule DISABLED: every sample kept (repeat samples of a participant stay in).

## Flow
| stage | samples |
|---|---|
| FFQ-linked table from step 8.2 | 15,828 |
| dropped: repeat samples of the same participant | -0 |
| **kept: analysis cohort, one sample per participant** | **15,828** |

- participants (host_subject_id): 13,769 in 15,828 samples
- participants who had more than one sample: 851
- cohort participants with an FFQ on the kept sample: 4,278 (participants with an FFQ on any sample before this step: 3,679 - must be equal)
- variables with data: 578; empty: 836

## Why repeats were dropped
| reason | dropped samples |
|---|---|

## Samples per participant before this step
| samples | participants |
|---|---|
| 1 | 12,918 |
| 2 | 523 |
| 3 | 99 |
| 4 | 134 |
| 5 | 48 |
| 6 | 17 |
| 7 | 7 |
| 8 | 2 |
| 9 | 2 |
| 10 | 3 |
| >10 | 16 |

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-9-one-sample-per-participant/agp_metadata_cohort.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-9-one-sample-per-participant/dropped_repeat_samples.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-9-one-sample-per-participant/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-9-one-sample-per-participant/variable_codebook.csv
