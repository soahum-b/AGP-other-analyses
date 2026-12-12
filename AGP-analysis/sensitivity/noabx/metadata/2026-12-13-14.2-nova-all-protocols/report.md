# Step 14.2 - NOVA food groups and UPF share, all VioScreen protocols

Rows: 12,520 (no rows removed); values computed for respondents with Nov2022 intake (ffq_nov2022). Supersedes step 14 (V4 only).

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
| mexico-V5 | 297 | 31.8 |
| all | 3,407 | 25.8 |

UPF is not comparable across protocols (instrument effect, see docstring): rank-based groups are formed within protocol downstream.

## UPF share (NOVA-4 as % of total) - distribution among all scored respondents
| measure | n | mean | p10 | p25 | median | p75 | p90 |
|---|---|---|---|---|---|---|---|
| upf_pct_energy | 3,407 | 26.9 | 8.7 | 15.8 | 25.8 | 36.7 | 46.2 |
| upf_pct_energy_sensitivity | 3,407 | 38.3 | 19.4 | 28.0 | 38.2 | 48.2 | 57.3 |
| upf_pct_energy_highconf | 3,407 | 26.5 | 4.5 | 12.3 | 24.2 | 38.2 | 51.7 |
| upf_pct_energy_excl_beverages | 3,406 | 28.4 | 9.1 | 17.0 | 27.5 | 38.7 | 48.7 |
| upf_pct_grams | 3,407 | 9.8 | 1.7 | 3.7 | 7.0 | 12.3 | 20.9 |
| upf_pct_grams_sensitivity | 3,407 | 12.1 | 3.4 | 6.0 | 9.7 | 14.9 | 23.2 |
| upf_pct_grams_highconf | 3,407 | 7.1 | 0.4 | 1.4 | 3.6 | 8.4 | 17.7 |
| upf_pct_grams_excl_beverages | 3,406 | 16.8 | 4.2 | 8.4 | 14.8 | 23.1 | 31.7 |

## Intake by NOVA group (means among respondents, primary assignment)
| NOVA | g/day | % of grams | kcal/day | % of energy |
|---|---|---|---|---|
| 1 | 2,936 | 78.3 | 849 | 44.9 |
| 2 | 19 | 0.7 | 143 | 7.6 |
| 3 | 408 | 11.2 | 423 | 20.6 |
| 4 | 346 | 9.8 | 554 | 26.9 |

## Largest NOVA-4 contributors (mean kcal/day over all scored respondents, share of all NOVA-4 kcal)
| column | protocols | kcal/day | % of NOVA-4 kcal | confidence | source |
|---|---|---|---|---|---|
| Whole_grain_breads__including_bagels_and_rolls__100__Whole_Grains__foodCode_120412 | V4+V5+mexico-V5 | 45 | 8.0 | medium | step14-key |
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
| Complete_or_primarily_whole_grain_cold_cereal_foodCode_120408 | V4+V5+mexico-V5 | 11 | 2.0 | high | step14-key |

- variables with data: 679; empty: 836

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-14.2-nova-all-protocols/agp_metadata_cohort_nova.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-14.2-nova-all-protocols/nova_food_contributions.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-14.2-nova-all-protocols/upf_by_protocol.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-14.2-nova-all-protocols/nova_all_protocols.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-14.2-nova-all-protocols/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-14.2-nova-all-protocols/variable_codebook.csv
