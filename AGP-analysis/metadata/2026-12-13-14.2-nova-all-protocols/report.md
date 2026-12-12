# Step 14.2 - NOVA food groups and UPF share, all VioScreen protocols

Rows: 9,313 (no rows removed); values computed for respondents with Nov2022 intake (ffq_nov2022). Supersedes step 14 (V4 only).

## Coverage
| | participants |
|---|---|
| FFQ-linked (has_ffq, step 8.2) | 2,619 |
| with Nov2022 grams + kcal (scored here) | 2,497 |
| of which protocol V4 | 1,625 |
| of which protocol V5 | 687 |
| of which protocol mexico-V5 | 185 |
| FFQ-linked without Nov2022 intake (UPF blank) | 122 |
| respondents whose total kcal is 0 (UPF blank) | 0 |
| key columns | 546 |

## UPF % energy (primary) - median by protocol
| protocol | n | median |
|---|---|---|
| V4 | 1,625 | 21.3 |
| V5 | 687 | 33.5 |
| mexico-V5 | 185 | 30.9 |
| all | 2,497 | 24.8 |

UPF is not comparable across protocols (instrument effect, see docstring): rank-based groups are formed within protocol downstream.

## UPF share (NOVA-4 as % of total) - distribution among all scored respondents
| measure | n | mean | p10 | p25 | median | p75 | p90 |
|---|---|---|---|---|---|---|---|
| upf_pct_energy | 2,497 | 26.2 | 8.6 | 15.5 | 24.8 | 35.7 | 45.1 |
| upf_pct_energy_sensitivity | 2,497 | 37.9 | 19.0 | 27.6 | 38.0 | 47.7 | 56.8 |
| upf_pct_energy_highconf | 2,497 | 25.8 | 4.1 | 12.0 | 23.3 | 37.3 | 50.0 |
| upf_pct_energy_excl_beverages | 2,497 | 27.8 | 8.9 | 16.7 | 27.2 | 37.9 | 47.4 |
| upf_pct_grams | 2,497 | 9.0 | 1.6 | 3.5 | 6.6 | 11.6 | 18.8 |
| upf_pct_grams_sensitivity | 2,497 | 11.4 | 3.3 | 5.8 | 9.3 | 14.2 | 21.2 |
| upf_pct_grams_highconf | 2,497 | 6.5 | 0.4 | 1.3 | 3.4 | 7.7 | 15.6 |
| upf_pct_grams_excl_beverages | 2,497 | 16.1 | 4.1 | 8.1 | 14.2 | 22.3 | 30.5 |

## Intake by NOVA group (means among respondents, primary assignment)
| NOVA | g/day | % of grams | kcal/day | % of energy |
|---|---|---|---|---|
| 1 | 2,969 | 79.1 | 855 | 45.6 |
| 2 | 20 | 0.7 | 147 | 7.9 |
| 3 | 404 | 11.1 | 413 | 20.4 |
| 4 | 321 | 9.0 | 531 | 26.2 |

## Largest NOVA-4 contributors (mean kcal/day over all scored respondents, share of all NOVA-4 kcal)
| column | protocols | kcal/day | % of NOVA-4 kcal | confidence | source |
|---|---|---|---|---|---|
| Whole_grain_breads__including_bagels_and_rolls__100__Whole_Grains__foodCode_120412 | V4+V5+mexico-V5 | 46 | 8.6 | medium | step14-key |
| Pizza_foodCode_120538 | V4+V5+mexico-V5 | 38 | 7.1 | medium | step14-key |
| Chocolate__candy_bars__and_toffee_foodCode_80008 | V4+V5+mexico-V5 | 35 | 6.5 | high | step14-key |
| Cookies_and_cakes___regular_foodCode_80005 | V4+V5+mexico-V5 | 35 | 6.5 | high | step14-key |
| Regular_potato__tortilla_chips__corn_chips_and_puffs_foodCode_60031 | V4+V5+mexico-V5 | 25 | 4.6 | high | step14-key |
| Salad_dressing___regular_foodCode_30022 | V4 | 23 | 4.4 | medium | step14-key |
| White_breads__including_bagels__rolls_and_English_muffins_foodCode_60002 | V4+V5+mexico-V5 | 19 | 3.6 | medium | step14-key |
| Muffins__scones__croissants_and_biscuits_foodCode_60028 | V4+V5+mexico-V5 | 18 | 3.4 | medium | step14-key |
| Ice_cream_and_milkshakes_foodCode_80050 | V4+V5+mexico-V5 | 18 | 3.3 | high | step14-key |
| French_fries__fried_potatoes_and_hash_browns_foodCode_30024 | V4+V5+mexico-V5 | 13 | 2.5 | medium | step14-key |
| Complete_or_primarily_whole_grain_cold_cereal_foodCode_120408 | V4+V5+mexico-V5 | 12 | 2.3 | high | step14-key |
| Doughnuts__pies_and_pastries_foodCode_120012 | V4+V5+mexico-V5 | 10 | 1.9 | high | step14-key |

## Comparison with step 14 on respondents scored by both
- respondents: 1,549; UPF % energy: Spearman rho = 1.0000, median |difference| = 0.02 points, max = 0.05
- UPF % grams (step 14 used the 2019 grams table, this step the Nov2022 V4 table): Spearman rho = 0.9991, median |difference| = 0.06 points, max = 1.67

- variables with data: 671; empty: 844

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-14.2-nova-all-protocols/agp_metadata_cohort_nova.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-14.2-nova-all-protocols/nova_food_contributions.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-14.2-nova-all-protocols/upf_by_protocol.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-14.2-nova-all-protocols/nova_all_protocols.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-14.2-nova-all-protocols/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-14.2-nova-all-protocols/variable_codebook.csv
