# Step 5 - healthy subset (metadata criteria)

A sample is kept only if it passes every rule; a blank answer fails the rule.

Cohort switch AGP_COHORT = `noabx-all` -> rules applied: 1 of 4.

## Flow (rules applied in this order)
| rule | column | dropped at this point | of which blank answer | would fail this rule alone |
|---|---|---|---|---|
| stool samples from step 4 | | 27,205 | | |
| no antibiotics in the past year | `antibiotic_history` | -9,768 | 987 | 9,768 |
| **kept: healthy-subset stool samples** | | **17,437** | | |

- unique participants (host_subject_id): 15,182
- participants with more than one sample: 955
- variables with data: 569; empty: 836

## Accepted answers
| column | kept if answer is |
|---|---|
| `antibiotic_history` | I have not taken antibiotics in the past year. |

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-5-healthy-subset/agp_metadata_healthy.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-5-healthy-subset/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-5-healthy-subset/variable_codebook.csv
