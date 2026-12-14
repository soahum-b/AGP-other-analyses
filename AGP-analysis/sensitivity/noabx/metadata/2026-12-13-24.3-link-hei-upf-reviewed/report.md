# Step 24.3 - HEI-2010 linked to the cohort (all VioScreen protocols) with the reviewed-key UPF values of step 14.3

Step 24.2 with the step-14.2 NOVA / UPF columns replaced by step 14.3's (reviewed key v3). Input metadata: `../../metadata/2026-12-09-17-min-depth-after-blooms/agp_metadata_cohort_depth.tsv.gz`; UPF source: `../../metadata/2026-12-13-14.3-nova-reviewed-key/agp_metadata_cohort_nova.tsv.gz`. Columns replaced (27): nova1_g_day, nova2_g_day, nova3_g_day, nova4_g_day, total_g_day, nova1_pct_grams, nova2_pct_grams, nova3_pct_grams, nova4_pct_grams, upf_pct_grams, upf_pct_grams_sensitivity, upf_pct_grams_highconf, upf_pct_grams_excl_beverages, has_kcal, nova1_kcal_day, nova2_kcal_day, nova3_kcal_day, nova4_kcal_day, total_kcal_day, nova1_pct_energy, nova2_pct_energy, nova3_pct_energy, nova4_pct_energy, upf_pct_energy, upf_pct_energy_sensitivity, upf_pct_energy_highconf, upf_pct_energy_excl_beverages. Cells whose text changed: 4,052.

## UPF replacement by protocol (upf_pct_energy, FFQ respondents with a value)
| protocol | n | values changed | median 14.2 | median 14.3 | Spearman rho 14.2 vs 14.3 |
|---|---|---|---|---|---|
| V4 | 2,066 | 0 | 21.7 | 21.7 | 1.0000 |
| V5 | 977 | 0 | 33.7 | 33.7 | 1.0000 |
| mexico-V5 | 297 | 229 | 31.8 | 31.7 | 0.9863 |
V4 and V5 values are identical to 24.2 (asserted); only mexico-V5 respondents move.

| | n |
|---|---|
| cohort samples | 12,238 |
| FFQ respondents (has_ffq) | 3,484 |
| with an HEI total | 3,484 |
| of which from the Nov2022 table (hei_source = nov2022) | 3,339 |
| of which from vioscreen_scores.tsv only (hei_source = 2019-scores) | 145 |
| with HEI and UPF % energy | 3,340 |
| respondents in both sources (2019 scores vs Nov2022 re-processing) | 1,960: median abs. difference of totals 0.334, max 6.106, Spearman rho 0.9976 |
| duplicate sample IDs in the Nov2022 HEI table | 0 |
| component values outside the published bounds | 0 |
| rows whose components do not sum to the total (> 0.01) | 0 |

HEI total: median 72.7, IQR 64.6-79.1, p10-p90 55.7-83.8, range 19.6-96.3; overall quartile cut-points 64.6 / 72.7 / 79.1.
Spearman correlation of HEI total with UPF % energy (n = 3,340): rho = -0.156.

## HEI by protocol (hei_quartile_within_protocol is cut within these strata)
| protocol | n | median HEI | quartile cut-points |
|---|---|---|---|
| (no protocol: 2019 scores only) | 144 | 73.5 | 66.9 / 73.5 / 78.6 |
| V4 | 2,066 | 73.4 | 65.8 / 73.4 / 79.6 |
| V5 | 977 | 73.4 | 65.5 / 73.4 / 79.3 |
| mexico-V5 | 297 | 65.3 | 58.2 / 65.3 / 71.7 |

## Components (FFQ respondents)
| component | bounds | median | IQR | at maximum |
|---|---|---|---|---|
| TotalVegetables | 0-5 | 5.00 | 4.95-5.00 | 74.6% |
| GreensAndBeans | 0-5 | 5.00 | 4.18-5.00 | 68.6% |
| TotalFruit | 0-5 | 4.94 | 2.63-5.00 | 49.5% |
| WholeFruit | 0-5 | 5.00 | 4.51-5.00 | 72.0% |
| WholeGrains | 0-10 | 4.26 | 1.38-8.00 | 16.4% |
| Dairy | 0-10 | 5.14 | 2.70-7.76 | 12.7% |
| TotalProteins | 0-5 | 5.00 | 4.66-5.00 | 69.6% |
| SeafoodAndPlantProteins | 0-5 | 5.00 | 4.77-5.00 | 73.2% |
| FattyAcids | 0-10 | 5.71 | 3.09-10.00 | 25.5% |
| RefinedGrains | 0-10 | 10.00 | 9.14-10.00 | 69.1% |
| Sodium | 0-10 | 2.28 | 0.00-4.90 | 1.7% |
| EmptyCalories | 0-20 | 19.30 | 15.72-20.00 | 44.7% |

- variables with data: 699; empty: 836

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-24.3-link-hei-upf-reviewed/agp_metadata_cohort_hei.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-24.3-link-hei-upf-reviewed/upf_replacement_by_protocol.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-24.3-link-hei-upf-reviewed/variable_codebook.md
