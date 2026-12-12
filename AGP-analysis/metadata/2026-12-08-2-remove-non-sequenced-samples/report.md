# Step 2 - remove non-sequenced samples

## Flow
| stage | samples |
|---|---|
| clean table from step 1 | 42,464 |
| dropped: no sequencing prep | -5,878 |
| **kept: sequenced samples** | **36,586** |

- variables with data: 585; empty: 820

## env_package of kept samples (what step 3 filters on)
| env_package | n |
|---|---|
| human-gut | 27,218 |
| misc environment | 4,717 |
| human-oral | 2,270 |
| human-skin | 1,967 |
| human-associated | 230 |
| human-vaginal | 145 |
| air | 39 |

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-08-2-remove-non-sequenced-samples/agp_metadata_sequenced.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-08-2-remove-non-sequenced-samples/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-08-2-remove-non-sequenced-samples/variable_codebook.csv
