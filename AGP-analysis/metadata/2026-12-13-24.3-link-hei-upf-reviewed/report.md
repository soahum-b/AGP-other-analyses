# Step 24.3 - HEI-2010 linked to the cohort (all VioScreen protocols) with the reviewed-key UPF values of step 14.3

Step 24.2 with the step-14.2 NOVA / UPF columns replaced by step 14.3's (reviewed key v3). Input metadata: `../../metadata/2026-12-10-20-core-diversity/agp_metadata_cohort_diversity.tsv.gz`; UPF source: `../../metadata/2026-12-13-14.3-nova-reviewed-key/agp_metadata_cohort_nova.tsv.gz`. Columns replaced (27): nova1_g_day, nova2_g_day, nova3_g_day, nova4_g_day, total_g_day, nova1_pct_grams, nova2_pct_grams, nova3_pct_grams, nova4_pct_grams, upf_pct_grams, upf_pct_grams_sensitivity, upf_pct_grams_highconf, upf_pct_grams_excl_beverages, has_kcal, nova1_kcal_day, nova2_kcal_day, nova3_kcal_day, nova4_kcal_day, total_kcal_day, nova1_pct_energy, nova2_pct_energy, nova3_pct_energy, nova4_pct_energy, upf_pct_energy, upf_pct_energy_sensitivity, upf_pct_energy_highconf, upf_pct_energy_excl_beverages. Cells whose text changed: 2,528.

## UPF replacement by protocol (upf_pct_energy, FFQ respondents with a value)
| protocol | n | values changed | median 14.2 | median 14.3 | Spearman rho 14.2 vs 14.3 |
|---|---|---|---|---|---|
| V4 | 1,583 | 0 | 21.3 | 21.3 | 1.0000 |
| V5 | 687 | 0 | 33.5 | 33.5 | 1.0000 |
| mexico-V5 | 185 | 141 | 30.9 | 31.5 | 0.9888 |
V4 and V5 values are identical to 24.2 (asserted); only mexico-V5 respondents move.

| | n |
|---|---|
| cohort samples | 9,127 |
| FFQ respondents (has_ffq) | 2,576 |
| with an HEI total | 2,576 |
| of which from the Nov2022 table (hei_source = nov2022) | 2,454 |
| of which from vioscreen_scores.tsv only (hei_source = 2019-scores) | 122 |
| with HEI and UPF % energy | 2,455 |
| respondents in both sources (2019 scores vs Nov2022 re-processing) | 1,506: median abs. difference of totals 0.322, max 6.106, Spearman rho 0.9975 |
| duplicate sample IDs in the Nov2022 HEI table | 0 |
| component values outside the published bounds | 0 |
| rows whose components do not sum to the total (> 0.01) | 0 |

HEI total: median 73.7, IQR 66.0-79.7, p10-p90 57.5-84.1, range 20.0-96.3; overall quartile cut-points 66.0 / 73.7 / 79.7.
Spearman correlation of HEI total with UPF % energy (n = 2,455): rho = -0.112.

## HEI by protocol (hei_quartile_within_protocol is cut within these strata)
| protocol | n | median HEI | quartile cut-points |
|---|---|---|---|
| (no protocol: 2019 scores only) | 121 | 73.8 | 68.1 / 73.8 / 79.0 |
| V4 | 1,583 | 74.0 | 66.5 / 74.0 / 80.1 |
| V5 | 687 | 74.4 | 67.0 / 74.4 / 79.9 |
| mexico-V5 | 185 | 66.5 | 59.2 / 66.5 / 73.4 |

## Components (FFQ respondents)
| component | bounds | median | IQR | at maximum |
|---|---|---|---|---|
| TotalVegetables | 0-5 | 5.00 | 5.00-5.00 | 76.0% |
| GreensAndBeans | 0-5 | 5.00 | 4.44-5.00 | 70.8% |
| TotalFruit | 0-5 | 5.00 | 2.79-5.00 | 51.1% |
| WholeFruit | 0-5 | 5.00 | 4.80-5.00 | 73.8% |
| WholeGrains | 0-10 | 4.51 | 1.55-8.20 | 17.4% |
| Dairy | 0-10 | 5.09 | 2.68-7.71 | 12.5% |
| TotalProteins | 0-5 | 5.00 | 4.64-5.00 | 69.1% |
| SeafoodAndPlantProteins | 0-5 | 5.00 | 5.00-5.00 | 75.3% |
| FattyAcids | 0-10 | 5.93 | 3.26-10.00 | 26.9% |
| RefinedGrains | 0-10 | 10.00 | 9.55-10.00 | 71.9% |
| Sodium | 0-10 | 2.40 | 0.00-4.99 | 1.5% |
| EmptyCalories | 0-20 | 19.63 | 16.15-20.00 | 46.7% |

- variables with data: 695; empty: 844

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-24.3-link-hei-upf-reviewed/agp_metadata_cohort_hei.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-24.3-link-hei-upf-reviewed/upf_replacement_by_protocol.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-24.3-link-hei-upf-reviewed/variable_codebook.md
