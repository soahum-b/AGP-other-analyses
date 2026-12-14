# Step 24.3 - HEI-2010 linked to the cohort (all VioScreen protocols) with the reviewed-key UPF values of step 14.3

Step 24.2 with the step-14.2 NOVA / UPF columns replaced by step 14.3's (reviewed key v3). Input metadata: `../../metadata/2026-12-09-17-min-depth-after-blooms/agp_metadata_cohort_depth.tsv.gz`; UPF source: `../../metadata/2026-12-13-14.3-nova-reviewed-key/agp_metadata_cohort_nova.tsv.gz`. Columns replaced (27): nova1_g_day, nova2_g_day, nova3_g_day, nova4_g_day, total_g_day, nova1_pct_grams, nova2_pct_grams, nova3_pct_grams, nova4_pct_grams, upf_pct_grams, upf_pct_grams_sensitivity, upf_pct_grams_highconf, upf_pct_grams_excl_beverages, has_kcal, nova1_kcal_day, nova2_kcal_day, nova3_kcal_day, nova4_kcal_day, total_kcal_day, nova1_pct_energy, nova2_pct_energy, nova3_pct_energy, nova4_pct_energy, upf_pct_energy, upf_pct_energy_sensitivity, upf_pct_energy_highconf, upf_pct_energy_excl_beverages. Cells whose text changed: 4,098.

## UPF replacement by protocol (upf_pct_energy, FFQ respondents with a value)
| protocol | n | values changed | median 14.2 | median 14.3 | Spearman rho 14.2 vs 14.3 |
|---|---|---|---|---|---|
| V4 | 2,248 | 0 | 21.8 | 21.8 | 1.0000 |
| V5 | 1,022 | 0 | 33.9 | 33.9 | 1.0000 |
| mexico-V5 | 300 | 232 | 31.6 | 31.6 | 0.9861 |
V4 and V5 values are identical to 24.2 (asserted); only mexico-V5 respondents move.

| | n |
|---|---|
| cohort samples | 15,478 |
| FFQ respondents (has_ffq) | 4,198 |
| with an HEI total | 4,198 |
| of which from the Nov2022 table (hei_source = nov2022) | 3,569 |
| of which from vioscreen_scores.tsv only (hei_source = 2019-scores) | 629 |
| with HEI and UPF % energy | 3,570 |
| respondents in both sources (2019 scores vs Nov2022 re-processing) | 2,135: median abs. difference of totals 0.338, max 6.106, Spearman rho 0.9974 |
| duplicate sample IDs in the Nov2022 HEI table | 0 |
| component values outside the published bounds | 0 |
| rows whose components do not sum to the total (> 0.01) | 0 |

HEI total: median 71.9, IQR 65.5-78.4, p10-p90 56.6-83.2, range 19.6-96.3; overall quartile cut-points 65.5 / 71.9 / 78.4.
Spearman correlation of HEI total with UPF % energy (n = 3,570): rho = -0.160.

## HEI by protocol (hei_quartile_within_protocol is cut within these strata)
| protocol | n | median HEI | quartile cut-points |
|---|---|---|---|
| (no protocol: 2019 scores only) | 628 | 68.1 | 68.1 / 68.1 / 73.4 |
| V4 | 2,248 | 73.3 | 65.6 / 73.3 / 79.4 |
| V5 | 1,022 | 73.3 | 64.8 / 73.3 / 79.3 |
| mexico-V5 | 300 | 65.4 | 58.2 / 65.4 / 71.7 |

## Components (FFQ respondents)
| component | bounds | median | IQR | at maximum |
|---|---|---|---|---|
| TotalVegetables | 0-5 | 5.00 | 5.00-5.00 | 76.1% |
| GreensAndBeans | 0-5 | 5.00 | 4.30-5.00 | 70.2% |
| TotalFruit | 0-5 | 5.00 | 2.85-5.00 | 52.6% |
| WholeFruit | 0-5 | 5.00 | 4.80-5.00 | 73.9% |
| WholeGrains | 0-10 | 3.86 | 0.91-7.71 | 15.1% |
| Dairy | 0-10 | 5.42 | 2.88-7.50 | 11.9% |
| TotalProteins | 0-5 | 5.00 | 4.77-5.00 | 71.7% |
| SeafoodAndPlantProteins | 0-5 | 5.00 | 4.97-5.00 | 74.7% |
| FattyAcids | 0-10 | 5.35 | 2.46-9.65 | 23.9% |
| RefinedGrains | 0-10 | 10.00 | 9.30-10.00 | 70.2% |
| Sodium | 0-10 | 2.53 | 0.00-4.64 | 1.6% |
| EmptyCalories | 0-20 | 18.91 | 15.43-20.00 | 42.1% |

- variables with data: 699; empty: 836

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-24.3-link-hei-upf-reviewed/agp_metadata_cohort_hei.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-24.3-link-hei-upf-reviewed/upf_replacement_by_protocol.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-24.3-link-hei-upf-reviewed/variable_codebook.md
