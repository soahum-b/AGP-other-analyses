# Step 5 - healthy subset (metadata criteria)

A sample is kept only if it passes every rule; a blank answer fails the rule.

## Flow (rules applied in this order)
| rule | column | dropped at this point | of which blank answer | would fail this rule alone |
|---|---|---|---|---|
| stool samples from step 4 | | 27,205 | | |
| BMI normal or overweight (18.5-30) | `bmi_cat` | -6,696 | 1,704 | 6,696 |
| no IBD | `ibd` | -2,085 | 913 | 3,198 |
| no diabetes | `diabetes` | -541 | 136 | 1,878 |
| no antibiotics in the past year | `antibiotic_history` | -5,783 | 163 | 9,768 |
| **kept: healthy-subset stool samples** | | **12,100** | | |

- unique participants (host_subject_id): 10,651
- participants with more than one sample: 686
- variables with data: 565; empty: 840

## Accepted answers
| column | kept if answer is |
|---|---|
| `bmi_cat` | Normal / Overweight |
| `ibd` | I do not have this condition |
| `diabetes` | I do not have this condition |
| `antibiotic_history` | I have not taken antibiotics in the past year. |

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-5-healthy-subset/agp_metadata_healthy.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-5-healthy-subset/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-5-healthy-subset/variable_codebook.csv
