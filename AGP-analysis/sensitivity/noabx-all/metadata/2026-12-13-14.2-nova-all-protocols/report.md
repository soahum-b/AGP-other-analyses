# Step 14.2 - NOVA food groups and UPF share, all VioScreen protocols

Rows: 15,828 (no rows removed); values computed for respondents with Nov2022 intake (ffq_nov2022). Supersedes step 14 (V4 only).

## Coverage
| | participants |
|---|---|
| FFQ-linked (has_ffq, step 8.2) | 4,278 |
| with Nov2022 grams + kcal (scored here) | 3,644 |
| of which protocol V4 | 2,321 |
| of which protocol V5 | 1,023 |
| of which protocol mexico-V5 | 300 |
| FFQ-linked without Nov2022 intake (UPF blank) | 634 |
| respondents whose total kcal is 0 (UPF blank) | 0 |
| key columns | 546 |

## UPF % energy (primary) - median by protocol
| protocol | n | median |
|---|---|---|
| V4 | 2,321 | 21.8 |
| V5 | 1,023 | 33.9 |
| mexico-V5 | 300 | 31.6 |
| all | 3,644 | 25.8 |

UPF is not comparable across protocols (instrument effect, see docstring): rank-based groups are formed within protocol downstream.

## UPF share (NOVA-4 as % of total) - distribution among all scored respondents
| measure | n | mean | p10 | p25 | median | p75 | p90 |
|---|---|---|---|---|---|---|---|
| upf_pct_energy | 3,644 | 27.0 | 8.7 | 15.9 | 25.8 | 36.8 | 46.6 |
| upf_pct_energy_sensitivity | 3,644 | 38.4 | 19.3 | 27.9 | 38.2 | 48.4 | 57.7 |
| upf_pct_energy_highconf | 3,644 | 26.6 | 4.3 | 12.2 | 24.3 | 38.5 | 52.1 |
| upf_pct_energy_excl_beverages | 3,643 | 28.5 | 9.1 | 17.0 | 27.6 | 38.8 | 49.1 |
| upf_pct_grams | 3,644 | 9.8 | 1.7 | 3.7 | 7.0 | 12.4 | 21.0 |
| upf_pct_grams_sensitivity | 3,644 | 12.1 | 3.4 | 6.0 | 9.7 | 15.1 | 23.3 |
| upf_pct_grams_highconf | 3,644 | 7.2 | 0.4 | 1.4 | 3.6 | 8.5 | 17.9 |
| upf_pct_grams_excl_beverages | 3,643 | 16.9 | 4.2 | 8.4 | 14.9 | 23.2 | 32.0 |

## Intake by NOVA group (means among respondents, primary assignment)
| NOVA | g/day | % of grams | kcal/day | % of energy |
|---|---|---|---|---|
| 1 | 2,902 | 78.4 | 843 | 45.0 |
| 2 | 19 | 0.7 | 143 | 7.6 |
| 3 | 400 | 11.1 | 417 | 20.4 |
| 4 | 343 | 9.8 | 550 | 27.0 |

## Largest NOVA-4 contributors (mean kcal/day over all scored respondents, share of all NOVA-4 kcal)
| column | protocols | kcal/day | % of NOVA-4 kcal | confidence | source |
|---|---|---|---|---|---|
| Whole_grain_breads__including_bagels_and_rolls__100__Whole_Grains__foodCode_120412 | V4+V5+mexico-V5 | 44 | 8.0 | medium | step14-key |
| Pizza_foodCode_120538 | V4+V5+mexico-V5 | 38 | 7.0 | medium | step14-key |
| Cookies_and_cakes___regular_foodCode_80005 | V4+V5+mexico-V5 | 36 | 6.5 | high | step14-key |
| Chocolate__candy_bars__and_toffee_foodCode_80008 | V4+V5+mexico-V5 | 34 | 6.1 | high | step14-key |
| Regular_potato__tortilla_chips__corn_chips_and_puffs_foodCode_60031 | V4+V5+mexico-V5 | 26 | 4.7 | high | step14-key |
| Salad_dressing___regular_foodCode_30022 | V4 | 23 | 4.2 | medium | step14-key |
| White_breads__including_bagels__rolls_and_English_muffins_foodCode_60002 | V4+V5+mexico-V5 | 20 | 3.7 | medium | step14-key |
| Muffins__scones__croissants_and_biscuits_foodCode_60028 | V4+V5+mexico-V5 | 20 | 3.6 | medium | step14-key |
| Ice_cream_and_milkshakes_foodCode_80050 | V4+V5+mexico-V5 | 19 | 3.4 | high | step14-key |
| French_fries__fried_potatoes_and_hash_browns_foodCode_30024 | V4+V5+mexico-V5 | 15 | 2.7 | medium | step14-key |
| Doughnuts__pies_and_pastries_foodCode_120012 | V4+V5+mexico-V5 | 12 | 2.1 | high | step14-key |
| Complete_or_primarily_whole_grain_cold_cereal_foodCode_120408 | V4+V5+mexico-V5 | 12 | 2.1 | high | step14-key |

- variables with data: 679; empty: 836

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-14.2-nova-all-protocols/agp_metadata_cohort_nova.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-14.2-nova-all-protocols/nova_food_contributions.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-14.2-nova-all-protocols/upf_by_protocol.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-14.2-nova-all-protocols/nova_all_protocols.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-14.2-nova-all-protocols/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-14.2-nova-all-protocols/variable_codebook.csv
