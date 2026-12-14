# Step 14.3 - NOVA food groups and UPF share, all VioScreen protocols, reviewed key (v3)

Rows: 9,313 (no rows removed); values computed for respondents with Nov2022 intake (ffq_nov2022). Supersedes step 14.2 (v2 key): same script, key nova_all_protocols_v3.csv = v2 + the user's review of the 45 assignments of 2026-12-13 (10 mexico-V5-only columns change group). Step 14 (V4 only) remains superseded.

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
| mexico-V5 | 185 | 31.5 |
| all | 2,497 | 24.8 |

UPF is not comparable across protocols (instrument effect, see docstring): rank-based groups are formed within protocol downstream.

## UPF share (NOVA-4 as % of total) - distribution among all scored respondents
| measure | n | mean | p10 | p25 | median | p75 | p90 |
|---|---|---|---|---|---|---|---|
| upf_pct_energy | 2,497 | 26.1 | 8.6 | 15.5 | 24.8 | 35.6 | 45.1 |
| upf_pct_energy_sensitivity | 2,497 | 37.9 | 19.0 | 27.6 | 38.0 | 47.6 | 56.8 |
| upf_pct_energy_highconf | 2,497 | 25.8 | 4.1 | 12.0 | 23.3 | 37.3 | 50.0 |
| upf_pct_energy_excl_beverages | 2,497 | 27.8 | 9.0 | 16.7 | 27.2 | 37.9 | 47.4 |
| upf_pct_grams | 2,497 | 9.1 | 1.6 | 3.5 | 6.6 | 11.6 | 18.9 |
| upf_pct_grams_sensitivity | 2,497 | 11.4 | 3.3 | 5.8 | 9.3 | 14.2 | 21.2 |
| upf_pct_grams_highconf | 2,497 | 6.5 | 0.4 | 1.3 | 3.4 | 7.7 | 15.6 |
| upf_pct_grams_excl_beverages | 2,497 | 16.1 | 4.1 | 8.2 | 14.3 | 22.4 | 30.7 |

## Intake by NOVA group (means among respondents, primary assignment)
| NOVA | g/day | % of grams | kcal/day | % of energy |
|---|---|---|---|---|
| 1 | 2,968 | 79.1 | 855 | 45.6 |
| 2 | 20 | 0.7 | 147 | 7.9 |
| 3 | 405 | 11.2 | 414 | 20.4 |
| 4 | 322 | 9.1 | 530 | 26.1 |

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

## Comparison with step 14.2 (v2 key) - this step supersedes 14.2's UPF values
Key changes applied: 10 columns (nova_all_protocols_readme.md, 'Review of 2026-12-13 (v3)'); all mexico-V5-only. V4 and V5: every UPF measure identical to 14.2 (asserted).

| protocol | n | median UPF % energy 14.2 | median 14.3 | cut-points 14.2 (Q25/Q50/Q75) | cut-points 14.3 | respondents whose value changes | quartile changes | Spearman rho |
|---|---|---|---|---|---|---|---|---|
| V4 | 1,625 | 21.3 | 21.3 | 12.8 / 21.3 / 30.7 | 12.8 / 21.3 / 30.7 | 0 | 0 (0.0%) | 1.0000 |
| V5 | 687 | 33.5 | 33.5 | 23.1 / 33.5 / 42.5 | 23.1 / 33.5 / 42.5 | 0 | 0 (0.0%) | 1.0000 |
| mexico-V5 | 185 | 30.9 | 31.5 | 23.3 / 30.9 / 38.9 | 22.9 / 31.5 / 38.3 | 141 | 21 (11.4%) | 0.9888 |

### mexico-V5: within-protocol UPF quartile 14.2 (rows) vs 14.3 (columns)
| 14.2 \ 14.3 | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|
| Q1 | 44 | 3 | 0 | 0 |
| Q2 | 3 | 39 | 4 | 0 |
| Q3 | 0 | 4 | 39 | 3 |
| Q4 | 0 | 0 | 4 | 42 |
mexico-V5 UPF % energy, 14.3 minus 14.2: median 0.00, IQR -0.50 to 0.30, range -22.40 to 4.40.

### mexico-V5: every UPF measure, 14.2 vs 14.3
| measure | n | median 14.2 | median 14.3 | values changed | Spearman rho |
|---|---|---|---|---|---|
| upf_pct_energy | 185 | 30.9 | 31.5 | 141 | 0.9888 |
| upf_pct_energy_sensitivity | 185 | 33.6 | 34.2 | 139 | 0.9911 |
| upf_pct_energy_highconf | 185 | 26.1 | 26.1 | 0 | 1.0000 |
| upf_pct_energy_excl_beverages | 185 | 32.7 | 32.9 | 142 | 0.9897 |
| upf_pct_grams | 185 | 12.0 | 11.9 | 133 | 0.9919 |
| upf_pct_grams_sensitivity | 185 | 12.2 | 12.6 | 131 | 0.9927 |
| upf_pct_grams_highconf | 185 | 6.6 | 6.6 | 0 | 1.0000 |
| upf_pct_grams_excl_beverages | 185 | 19.8 | 21.4 | 143 | 0.9849 |

### Changed key columns
- review_id 6: Pozole___beef/pork_soup/stew_foodCode_120862 NOVA 1 -> 3 (as it is processed meat)
- review_id 7: Hot_chilies/peppers__fresh__packaged__or_canned__foodCode_120865 NOVA 1 -> 4 (packaged food and canned)
- review_id 9: Vegetable_pancakes_foodCode_120866 NOVA 1 -> 3 (pancake with pre mixed stuff)
- review_id 10: Fried_plantain_foodCode_120871 NOVA 1 -> 4 (processed and reused plantian)
- review_id 32: Vegetable_shortening__Fat_used_in_cooking__foodCode_120246 NOVA 2 -> 1 (processed fat)
- review_id 35: Semi_skimmed_milk__Hot_chocolate__foodCode_140003 NOVA 3 -> 1 (pre mixed / homogenized milk)
- review_id 38: Japanese_nuts_foodCode_120843 NOVA 4 -> 1 (un processed and natural ingredients ( 1))
- review_id 39: Yogurt_drink___with_fruit__whole_milk__foodCode_120846 NOVA 4 -> 1 (un processed and natural ingredients ( 1))
- review_id 44: Atole_made_with_nondairy_milk_and_water_foodCode_120858 NOVA 4 -> 1 (as it is from plant based souces)
- review_id 45: Atole_with_nondairy_milk_foodCode_120857 NOVA 4 -> 1 (home made)
- NOTE review_id 32: the reviewer's comment ('processed fat') reads like a NOVA 3/4 call but the decision column says 1; the decision was applied as written.

## Comparison with step 14 on respondents scored by both
- respondents: 1,549; UPF % energy: Spearman rho = 1.0000, median |difference| = 0.02 points, max = 0.05
- UPF % grams (step 14 used the 2019 grams table, this step the Nov2022 V4 table): Spearman rho = 0.9991, median |difference| = 0.06 points, max = 1.67

- variables with data: 671; empty: 844

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-14.3-nova-reviewed-key/agp_metadata_cohort_nova.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-14.3-nova-reviewed-key/nova_food_contributions.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-14.3-nova-reviewed-key/upf_by_protocol.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-14.3-nova-reviewed-key/nova_all_protocols_v3.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-14.3-nova-reviewed-key/nova_v3_changes_2026-12-13.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-14.3-nova-reviewed-key/comparison_with_14.2_by_protocol.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-14.3-nova-reviewed-key/mexicoV5_quartile_changes.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-14.3-nova-reviewed-key/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-14.3-nova-reviewed-key/variable_codebook.csv
