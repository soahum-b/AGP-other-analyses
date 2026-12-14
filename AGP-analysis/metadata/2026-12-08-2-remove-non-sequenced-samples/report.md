# Step 2 - remove non-sequenced samples

## Flow
| stage | samples |
|---|---|
| clean table from step 1 | 42,464 |
| dropped: no sequencing prep | -5,974 |
| **kept: sequenced samples** | **36,490** |

- variables with data: 585; empty: 820

## env_package of kept samples (what step 3 filters on)
| env_package | n |
|---|---|
| human-gut | 27,138 |
| misc environment | 4,701 |
| human-oral | 2,270 |
| human-skin | 1,967 |
| human-associated | 230 |
| human-vaginal | 145 |
| air | 39 |

## Outputs
- /Users/soahum/.claude-science/orgs/b2a12749-be9b-47f9-8aaf-51f78dadc583/workspaces/36be53ac-12b5-4f20-959c-da807a55ac8e/mock6/AGP-analysis/metadata/2026-12-08-2-remove-non-sequenced-samples/agp_metadata_sequenced.tsv.gz
- /Users/soahum/.claude-science/orgs/b2a12749-be9b-47f9-8aaf-51f78dadc583/workspaces/36be53ac-12b5-4f20-959c-da807a55ac8e/mock6/AGP-analysis/metadata/2026-12-08-2-remove-non-sequenced-samples/variable_codebook.md
- /Users/soahum/.claude-science/orgs/b2a12749-be9b-47f9-8aaf-51f78dadc583/workspaces/36be53ac-12b5-4f20-959c-da807a55ac8e/mock6/AGP-analysis/metadata/2026-12-08-2-remove-non-sequenced-samples/variable_codebook.csv
