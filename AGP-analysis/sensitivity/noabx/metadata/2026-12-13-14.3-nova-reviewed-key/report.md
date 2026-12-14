# Step 14.3 - NOVA food groups and UPF share, all VioScreen protocols, reviewed key (v3)

Rows: 12,520 (no rows removed); values computed for respondents with Nov2022 intake (ffq_nov2022). Supersedes step 14.2 (v2 key): same script, key nova_all_protocols_v3.csv = v2 + the user's review of the 45 assignments of 2026-12-13 (10 mexico-V5-only columns change group). Step 14 (V4 only) remains superseded.

## Coverage
| | participants |
|---|---|
| FFQ-linked (has_ffq, step 8.2) | 3,554 |
| with Nov2022 grams + kcal (scored here) | 3,407 |
| of which protocol V4 | 2,132 |
| of which protocol V5 | 978 |
| of which protocol mexico-V5 | 297 |
| FFQ-linked without Nov2022 intake (UPF blank) | 147 |
| respondents whose total kcal is 0 (UPF blank) | 0 |
| key columns | 546 |

## UPF % energy (primary) - median by protocol
| protocol | n | median |
|---|---|---|
| V4 | 2,132 | 21.7 |
| V5 | 978 | 33.7 |
| mexico-V5 | 297 | 31.7 |
| all | 3,407 | 25.8 |

UPF is not comparable across protocols (instrument effect, see docstring): rank-based groups are formed within protocol downstream.

## UPF share (NOVA-4 as % of total) - distribution among all scored respondents
| measure | n | mean | p10 | p25 | median | p75 | p90 |
|---|---|---|---|---|---|---|---|
| upf_pct_energy | 3,407 | 26.9 | 8.7 | 15.8 | 25.8 | 36.6 | 46.1 |
| upf_pct_energy_sensitivity | 3,407 | 38.3 | 19.5 | 28.0 | 38.2 | 48.1 | 57.3 |
| upf_pct_energy_highconf | 3,407 | 26.5 | 4.5 | 12.3 | 24.2 | 38.2 | 51.7 |
| upf_pct_energy_excl_beverages | 3,406 | 28.4 | 9.1 | 17.0 | 27.6 | 38.6 | 48.7 |
| upf_pct_grams | 3,407 | 9.8 | 1.7 | 3.7 | 7.1 | 12.5 | 20.9 |
| upf_pct_grams_sensitivity | 3,407 | 12.1 | 3.4 | 6.0 | 9.7 | 14.9 | 23.1 |
| upf_pct_grams_highconf | 3,407 | 7.1 | 0.4 | 1.4 | 3.6 | 8.4 | 17.7 |
| upf_pct_grams_excl_beverages | 3,406 | 16.9 | 4.2 | 8.4 | 14.9 | 23.2 | 31.8 |

## Intake by NOVA group (means among respondents, primary assignment)
| NOVA | g/day | % of grams | kcal/day | % of energy |
|---|---|---|---|---|
| 1 | 2,934 | 78.3 | 850 | 44.9 |
| 2 | 19 | 0.7 | 143 | 7.6 |
| 3 | 409 | 11.3 | 424 | 20.6 |
| 4 | 347 | 9.8 | 553 | 26.9 |

## Largest NOVA-4 contributors (mean kcal/day over all scored respondents, share of all NOVA-4 kcal)
| column | protocols | kcal/day | % of NOVA-4 kcal | confidence | source |
|---|---|---|---|---|---|
| Whole_grain_breads__including_bagels_and_rolls__100__Whole_Grains__foodCode_120412 | V4+V5+mexico-V5 | 45 | 8.1 | medium | step14-key |
| Pizza_foodCode_120538 | V4+V5+mexico-V5 | 39 | 7.0 | medium | step14-key |
| Cookies_and_cakes___regular_foodCode_80005 | V4+V5+mexico-V5 | 36 | 6.5 | high | step14-key |
| Chocolate__candy_bars__and_toffee_foodCode_80008 | V4+V5+mexico-V5 | 34 | 6.2 | high | step14-key |
| Regular_potato__tortilla_chips__corn_chips_and_puffs_foodCode_60031 | V4+V5+mexico-V5 | 26 | 4.7 | high | step14-key |
| Salad_dressing___regular_foodCode_30022 | V4 | 23 | 4.1 | medium | step14-key |
| White_breads__including_bagels__rolls_and_English_muffins_foodCode_60002 | V4+V5+mexico-V5 | 21 | 3.7 | medium | step14-key |
| Muffins__scones__croissants_and_biscuits_foodCode_60028 | V4+V5+mexico-V5 | 20 | 3.6 | medium | step14-key |
| Ice_cream_and_milkshakes_foodCode_80050 | V4+V5+mexico-V5 | 19 | 3.4 | high | step14-key |
| French_fries__fried_potatoes_and_hash_browns_foodCode_30024 | V4+V5+mexico-V5 | 15 | 2.6 | medium | step14-key |
| Doughnuts__pies_and_pastries_foodCode_120012 | V4+V5+mexico-V5 | 12 | 2.2 | high | step14-key |
| Complete_or_primarily_whole_grain_cold_cereal_foodCode_120408 | V4+V5+mexico-V5 | 11 | 2.1 | high | step14-key |

## Comparison with step 14.2 (v2 key) - this step supersedes 14.2's UPF values
Key changes applied: 10 columns (nova_all_protocols_readme.md, 'Review of 2026-12-13 (v3)'); all mexico-V5-only. V4 and V5: every UPF measure identical to 14.2 (asserted).

| protocol | n | median UPF % energy 14.2 | median 14.3 | cut-points 14.2 (Q25/Q50/Q75) | cut-points 14.3 | respondents whose value changes | quartile changes | Spearman rho |
|---|---|---|---|---|---|---|---|---|
| V4 | 2,132 | 21.7 | 21.7 | 13.1 / 21.7 / 31.5 | 13.1 / 21.7 / 31.5 | 0 | 0 (0.0%) | 1.0000 |
| V5 | 978 | 33.7 | 33.7 | 23.6 / 33.7 / 43.6 | 23.6 / 33.7 / 43.6 | 0 | 0 (0.0%) | 1.0000 |
| mexico-V5 | 297 | 31.8 | 31.7 | 23.8 / 31.8 / 39.0 | 24.2 / 31.7 / 38.3 | 229 | 29 (9.8%) | 0.9863 |

### mexico-V5: within-protocol UPF quartile 14.2 (rows) vs 14.3 (columns)
| 14.2 \ 14.3 | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|
| Q1 | 71 | 4 | 0 | 0 |
| Q2 | 5 | 64 | 6 | 0 |
| Q3 | 0 | 5 | 67 | 4 |
| Q4 | 0 | 0 | 5 | 66 |
mexico-V5 UPF % energy, 14.3 minus 14.2: median 0.00, IQR -0.60 to 0.30, range -22.40 to 4.40.

### mexico-V5: every UPF measure, 14.2 vs 14.3
| measure | n | median 14.2 | median 14.3 | values changed | Spearman rho |
|---|---|---|---|---|---|
| upf_pct_energy | 297 | 31.8 | 31.7 | 229 | 0.9863 |
| upf_pct_energy_sensitivity | 297 | 35.3 | 35.1 | 228 | 0.9875 |
| upf_pct_energy_highconf | 297 | 27.4 | 27.4 | 0 | 1.0000 |
| upf_pct_energy_excl_beverages | 297 | 32.8 | 32.9 | 226 | 0.9907 |
| upf_pct_grams | 297 | 12.4 | 12.9 | 216 | 0.9920 |
| upf_pct_grams_sensitivity | 297 | 13.1 | 13.6 | 215 | 0.9923 |
| upf_pct_grams_highconf | 297 | 7.0 | 7.0 | 0 | 1.0000 |
| upf_pct_grams_excl_beverages | 297 | 20.6 | 21.9 | 229 | 0.9832 |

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

- variables with data: 679; empty: 836

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-14.3-nova-reviewed-key/agp_metadata_cohort_nova.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-14.3-nova-reviewed-key/nova_food_contributions.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-14.3-nova-reviewed-key/upf_by_protocol.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-14.3-nova-reviewed-key/nova_all_protocols_v3.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-14.3-nova-reviewed-key/nova_v3_changes_2026-12-13.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-14.3-nova-reviewed-key/comparison_with_14.2_by_protocol.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-14.3-nova-reviewed-key/mexicoV5_quartile_changes.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-14.3-nova-reviewed-key/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-14.3-nova-reviewed-key/variable_codebook.csv
