# Step 11 - adult participants (18-100 years)

Cohort switch AGP_COHORT = `noabx` -> age rule applied.

A blank or unparseable age fails the rule.

## Flow
| stage | participants |
|---|---|
| text-cleaned cohort from step 10 | 13,769 |
| dropped: age blank / not a number | -331 |
| dropped: age below 18 (incl. 22 negative values) | -916 |
| dropped: age above 100 | -2 |
| **kept: adult cohort** | **12,520** |

- with an FFQ: 3,554
- age of kept participants: min 18.0, median 49.1, max 96.7
- variables with data: 578; empty: 836

## Age by decade (kept)
| age | participants |
|---|---|
| 18-19 | 124 |
| 20-29 | 1,338 |
| 30-39 | 2,420 |
| 40-49 | 2,619 |
| 50-59 | 2,897 |
| 60-69 | 2,280 |
| 70-79 | 756 |
| 80-100 | 86 |

## age_cat of kept participants (export's own category)
| age_cat | participants |
|---|---|
| 50s | 2,897 |
| 40s | 2,619 |
| 30s | 2,420 |
| 60s | 2,280 |
| 20s | 1,338 |
| 70+ | 842 |
| teen | 124 |

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-09-11-adult-participants/agp_metadata_cohort_adults.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-09-11-adult-participants/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-09-11-adult-participants/variable_codebook.csv
