# Step 10 - clean text values

Rows in: 9,721; rows out: 9,721 (no rows or columns removed).

## Changes by rule
| rule | columns affected | cells changed |
|---|---|---|
| lowercase boolean | 7 | 68,047 |
| merge case variant | 6 | 16 |
| strip brackets | 1 | 9,719 |

## Categorical spellings merged (old -> kept spelling)
| column | old value | kept spelling | rows |
|---|---|---|---|
| bowel_movement_quality | I tend to have normal formed stool - type 3 and 4 | I tend to have normal formed stool - Type 3 and 4 | 2 |
| drinking_water_source | well | Well | 1 |
| drinking_water_source | city | City | 1 |
| geo_loc_name | SG:singapore | SG:Singapore | 2 |
| geo_loc_name | SG:SIngapore | SG:Singapore | 1 |
| geo_loc_name | NZ:AUCKLAND | NZ:Auckland | 1 |
| level_of_education | Graduate or professional degree | Graduate or Professional degree | 1 |
| physical_specimen_location | ucsdmi | UCSDMI | 2 |
| state | singapore | Singapore | 2 |
| state | SIngapore | Singapore | 1 |
| state | ag | AG | 1 |
| state | AUCKLAND | Auckland | 1 |

- boolean columns lowercased: 7
- variables with data: 570; empty: 844

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-10-clean-text-values/agp_metadata_cohort_text_clean.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-10-clean-text-values/value_recodes.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-10-clean-text-values/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-10-clean-text-values/variable_codebook.csv
