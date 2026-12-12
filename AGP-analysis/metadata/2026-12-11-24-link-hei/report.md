# Step 24 - HEI-2010 linked to the cohort

| | n |
|---|---|
| cohort samples | 9,127 |
| FFQ respondents (has_ffq) | 1,630 |
| with an HEI total | 1,630 |
| with HEI and UPF % energy | 1,508 |
| survey_ids in vioscreen_scores.tsv with conflicting totals | 0 |
| component values outside the published bounds | 0 |
| rows whose components do not sum to the total (> 0.01) | 0 |

HEI total: median 73.8, IQR 66.3-79.6, p10-p90 58.4-83.7, range 22.7-96.4; quartile cut-points 66.3 / 73.8 / 79.6.
Spearman correlation of HEI total with UPF % energy (n = 1,508): rho = -0.084 (expected negative: more ultra-processed food, lower diet quality - but far from -1, the two measure different things).

## Components (FFQ respondents)
| component | bounds | median | IQR | at maximum |
|---|---|---|---|---|
| TotalVegetables | 0-5 | 5.00 | 5.00-5.00 | 79.9% |
| GreensAndBeans | 0-5 | 5.00 | 5.00-5.00 | 75.2% |
| TotalFruit | 0-5 | 4.99 | 2.65-5.00 | 49.9% |
| WholeFruit | 0-5 | 5.00 | 4.49-5.00 | 71.9% |
| WholeGrains | 0-10 | 4.33 | 1.32-7.88 | 16.9% |
| Dairy | 0-10 | 4.84 | 2.33-7.53 | 11.9% |
| TotalProteins | 0-5 | 5.00 | 4.64-5.00 | 70.1% |
| SeafoodAndPlantProteins | 0-5 | 5.00 | 5.00-5.00 | 77.0% |
| FattyAcids | 0-10 | 6.36 | 3.48-10.00 | 29.8% |
| RefinedGrains | 0-10 | 10.00 | 10.00-10.00 | 79.3% |
| Sodium | 0-10 | 2.12 | 0.00-4.72 | 1.3% |
| EmptyCalories | 0-20 | 20.00 | 16.48-20.00 | 50.2% |

- variables with data: 688; empty: 844

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-24-link-hei/agp_metadata_cohort_hei.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-24-link-hei/variable_codebook.md
