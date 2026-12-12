# Step 11 - adult participants (18-100 years)

Cohort switch AGP_COHORT = `primary` -> age rule applied.

A blank or unparseable age fails the rule.

## Flow
| stage | participants |
|---|---|
| text-cleaned cohort from step 10 | 9,721 |
| dropped: age blank / not a number | -178 |
| dropped: age below 18 (incl. 15 negative values) | -229 |
| dropped: age above 100 | -1 |
| **kept: adult cohort** | **9,313** |

- with an FFQ: 2,619
- age of kept participants: min 18.0, median 48.6, max 96.7
- variables with data: 570; empty: 844

## Age by decade (kept)
| age | participants |
|---|---|
| 18-19 | 98 |
| 20-29 | 1,030 |
| 30-39 | 1,863 |
| 40-49 | 1,937 |
| 50-59 | 2,104 |
| 60-69 | 1,678 |
| 70-79 | 543 |
| 80-100 | 60 |

## age_cat of kept participants (export's own category)
| age_cat | participants |
|---|---|
| 50s | 2,104 |
| 40s | 1,937 |
| 30s | 1,863 |
| 60s | 1,678 |
| 20s | 1,030 |
| 70+ | 603 |
| teen | 98 |

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-11-adult-participants/agp_metadata_cohort_adults.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-11-adult-participants/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-11-adult-participants/variable_codebook.csv
