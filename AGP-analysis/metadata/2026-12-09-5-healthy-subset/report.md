# Step 5 - healthy subset (metadata criteria)

A sample is kept only if it passes every rule; a blank answer fails the rule.

## Flow (rules applied in this order)
| rule | column | dropped at this point | of which blank answer | would fail this rule alone |
|---|---|---|---|---|
| stool samples from step 4 | | 27,125 | | |
| BMI normal or overweight (18.5-30) | `bmi_cat` | -6,675 | 1,692 | 6,675 |
| no IBD | `ibd` | -2,084 | 913 | 3,188 |
| no diabetes | `diabetes` | -540 | 135 | 1,866 |
| no antibiotics in the past year | `antibiotic_history` | -5,765 | 163 | 9,737 |
| **kept: healthy-subset stool samples** | | **12,061** | | |

- unique participants (host_subject_id): 10,617
- participants with more than one sample: 682
- variables with data: 565; empty: 840

## Accepted answers
| column | kept if answer is |
|---|---|
| `bmi_cat` | Normal / Overweight |
| `ibd` | I do not have this condition |
| `diabetes` | I do not have this condition |
| `antibiotic_history` | I have not taken antibiotics in the past year. |

## Outputs
- /Users/soahum/.claude-science/orgs/b2a12749-be9b-47f9-8aaf-51f78dadc583/workspaces/36be53ac-12b5-4f20-959c-da807a55ac8e/mock6/AGP-analysis/metadata/2026-12-09-5-healthy-subset/agp_metadata_healthy.tsv.gz
- /Users/soahum/.claude-science/orgs/b2a12749-be9b-47f9-8aaf-51f78dadc583/workspaces/36be53ac-12b5-4f20-959c-da807a55ac8e/mock6/AGP-analysis/metadata/2026-12-09-5-healthy-subset/variable_codebook.md
- /Users/soahum/.claude-science/orgs/b2a12749-be9b-47f9-8aaf-51f78dadc583/workspaces/36be53ac-12b5-4f20-959c-da807a55ac8e/mock6/AGP-analysis/metadata/2026-12-09-5-healthy-subset/variable_codebook.csv
