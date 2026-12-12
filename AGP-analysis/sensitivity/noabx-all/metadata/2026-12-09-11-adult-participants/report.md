# Step 11 - adult participants (18-100 years)

Cohort switch AGP_COHORT = `noabx-all` -> age rule DISABLED: every row kept.

A blank or unparseable age fails the rule.

## Flow
| stage | participants |
|---|---|
| text-cleaned cohort from step 10 | 15,828 |
| dropped: age blank / not a number | -375 |
| dropped: age below 18 (incl. 22 negative values) | -987 |
| dropped: age above 100 | -3 |
| **kept: adult cohort** | **15,828** |

- with an FFQ: 4,278
- age of kept participants: min -44.0, median 47.0, max 146.8
- variables with data: 578; empty: 836

## Age by decade (kept)
| age | participants |
|---|---|
| 18-19 | 149 |
| 20-29 | 1,631 |
| 30-39 | 2,881 |
| 40-49 | 2,996 |
| 50-59 | 3,179 |
| 60-69 | 2,711 |
| 70-79 | 828 |
| 80-100 | 90 |

## age_cat of kept participants (export's own category)
| age_cat | participants |
|---|---|
| 50s | 3,179 |
| 40s | 2,996 |
| 30s | 2,881 |
| 60s | 2,711 |
| 20s | 1,631 |
| 70+ | 918 |
| child | 623 |
| (blank) | 398 |
| teen | 326 |
| baby | 165 |

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-11-adult-participants/agp_metadata_cohort_adults.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-11-adult-participants/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-11-adult-participants/variable_codebook.csv
