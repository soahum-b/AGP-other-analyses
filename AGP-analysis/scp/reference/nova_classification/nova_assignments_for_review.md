# NOVA assignments made on 2026-12-13 - for review

Source: `scp/reference/nova_classification/nova_all_protocols.csv` rows with `source = assigned-2026-12-13` (45 columns; the same list is in `nova_all_protocols_readme.md`, section 'Assigned here'). These are the Nov2022 VioScreen columns that neither the step-14 key (V4 names) nor the crosswalk v2 (food codes) covered: 36 Mexican-protocol foods (incl. 9 atole lines), 8 semi-skimmed-milk lines, 3 semi-skimmed-milk latte/hot-chocolate lines, 2 decaf coffee lines. All 45 are assigned by analogy to existing key lines or from NOVA definitions, not from manufacturer data - hence the review.

Columns: `nova_group` = primary assignment used for `upf_pct_energy` (NOVA 4 = ultra-processed); `nova_group_sensitivity` = assignment used in the `_sensitivity` UPF measures; `confidence` as recorded in the key; `is_beverage` = excluded from the `_excl_beverages` measures. Intake columns are computed from the step-14.2 input kcal file for mexico-V5 (the 185 scored mexico-V5 respondents of the primary cohort, same selection as step 14.2): mean kcal/day over all 185, % of their summed total energy, and % of respondents with any intake. **V5:** 43 of the 45 columns are not asked in V5; the 2 decaf coffee lines are asked in V5 and mexico-V5 but exist only in the grams tables (no kcal column), so no kcal share can be given for them in either protocol. Step 14.2's own `nova_food_contributions.csv` gives means over all 2,497 respondents, not per protocol, so the per-protocol numbers here are a re-computation, not a step output.

Weight of the whole set: the 43 columns with kcal sum to 151.6 kcal/day on average per mexico-V5 respondent = 6.43% of mexico-V5 total energy; NOVA-4 assignments among them: 36.9 kcal/day = 1.56% of mexico-V5 energy.

| # | food code | Nov2022 column | NOVA | sens. | conf. | bev. | rationale | mexico-V5 kcal/day | % energy | % consumers | V5 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 120255 | `Mango_foodCode_120255` | **1** | 1 | high | no | fresh fruit | 19.76 | 0.837 | 54.1 | not asked in V5 |
| 2 | 140001 | `Milk__semi_skimmed__Milk_as_a_beverage__foodCode_140001` | **1** | 1 | high | yes | milk, as the V4 milk lines | 11.49 | 0.487 | 11.4 | not asked in V5 |
| 3 | 120873 | `Papaya_foodCode_120873` | **1** | 1 | high | no | fresh fruit | 10.84 | 0.459 | 63.2 | not asked in V5 |
| 4 | 120869 | `Lime_foodCode_120869` | **1** | 1 | high | no | fresh fruit | 7.51 | 0.318 | 93.0 | not asked in V5 |
| 5 | 120872 | `Guava_foodCode_120872` | **1** | 1 | high | no | fresh fruit | 6.91 | 0.293 | 43.8 | not asked in V5 |
| 6 | 120862 | `Pozole___beef/pork_soup/stew_foodCode_120862` | **1** | 1 | low | no | traditional home-cooked dish; hominy would be 3 on its own | 6.79 | 0.288 | 48.6 | not asked in V5 |
| 7 | 120865 | `Hot_chilies/peppers__fresh__packaged__or_canned__foodCode_120865` | **1** | 1 | medium | no | fresh dominates; canned chilies in brine would be 3 | 6.30 | 0.267 | 63.8 | not asked in V5 |
| 8 | 120845 | `Natural_juices_with_sugar_foodCode_120845` | **1** | 1 | low | yes | freshly squeezed juice (NOVA 1) with table sugar (NOVA 2); counted with the main ingredient | 5.21 | 0.221 | 11.9 | not asked in V5 |
| 9 | 120866 | `Vegetable_pancakes_foodCode_120866` | **1** | 1 | low | no | home-prepared dish from NOVA 1/2 ingredients | 4.64 | 0.197 | 17.3 | not asked in V5 |
| 10 | 120871 | `Fried_plantain_foodCode_120871` | **1** | 1 | medium | no | fruit fried in oil (NOVA 1 + 2 culinary preparation) | 4.17 | 0.177 | 19.5 | not asked in V5 |
| 11 | 120867 | `Jicama_foodCode_120867` | **1** | 1 | high | no | fresh vegetable | 2.65 | 0.112 | 45.9 | not asked in V5 |
| 12 | 120027 | `Cantaloupe_foodCode_120027` | **1** | 1 | high | no | fresh fruit | 2.62 | 0.111 | 44.3 | not asked in V5 |
| 13 | 120863 | `Cucumber_foodCode_120863` | **1** | 1 | high | no | fresh vegetable | 2.29 | 0.097 | 77.3 | not asked in V5 |
| 14 | 120864 | `Nopales___cactus_foodCode_120864` | **1** | 1 | high | no | fresh vegetable | 2.25 | 0.095 | 70.8 | not asked in V5 |
| 15 | 120849 | `Atole_with_whole_milk_foodCode_120849` | **1** | 1 | low | yes | as atole with water, milk is NOVA 1 | 1.52 | 0.064 | 5.9 | not asked in V5 |
| 16 | 140001 | `Milk__semi_skimmed__Milk_on_cold_cereal__foodCode_140001` | **1** | 1 | high | yes | milk, as the V4 milk lines | 1.23 | 0.052 | 8.6 | not asked in V5 |
| 17 | 140001 | `Milk__semi_skimmed__Milk_in_cooked_cereal__foodCode_140001` | **1** | 1 | high | yes | milk, as the V4 milk lines | 0.83 | 0.035 | 2.7 | not asked in V5 |
| 18 | 120848 | `Atole_with_water_foodCode_120848` | **1** | 1 | low | yes | maize-flour drink prepared at home from NOVA 1/2 ingredients; commercial instant atole would be 4 | 0.73 | 0.031 | 4.3 | not asked in V5 |
| 19 | 140001 | `Milk__semi_skimmed__Coffee__foodCode_140001` | **1** | 1 | high | yes | milk, as the V4 milk lines | 0.62 | 0.026 | 5.9 | not asked in V5 |
| 20 | 120870 | `Dry_chili_foodCode_120870` | **1** | 1 | high | no | dried vegetable, no added ingredients | 0.52 | 0.022 | 35.1 | not asked in V5 |
| 21 | 140001 | `Milk__semi_skimmed__Green__black_or_white_tea__foodCode_140001` | **1** | 1 | high | yes | milk, as the V4 milk lines | 0.33 | 0.014 | 1.6 | not asked in V5 |
| 22 | 120850 | `Atole_with_whole_milk_and_water_foodCode_120850` | **1** | 1 | low | yes | as atole with water | 0.26 | 0.011 | 2.2 | not asked in V5 |
| 23 | 120855 | `Atole_with_nonfat_milk_foodCode_120855` | **1** | 1 | low | yes | as atole with water | 0.23 | 0.010 | 1.6 | not asked in V5 |
| 24 | 140001 | `Milk__semi_skimmed__Milk_on_cooked_cereal__foodCode_140001` | **1** | 1 | high | yes | milk, as the V4 milk lines | 0.20 | 0.009 | 2.2 | not asked in V5 |
| 25 | 140006 | `Atole_with_semi_skimmed__milk_and_water_foodCode_140006` | **1** | 1 | low | yes | as atole with water | 0.19 | 0.008 | 1.6 | not asked in V5 |
| 26 | 140005 | `Atole_with_semi_skimmed_milk_foodCode_140005` | **1** | 1 | low | yes | as atole with water | 0.11 | 0.004 | 1.1 | not asked in V5 |
| 27 | 140001 | `Milk__semi_skimmed__Iced_coffee__foodCode_140001` | **1** | 1 | high | yes | milk, as the V4 milk lines | 0.05 | 0.002 | 1.1 | not asked in V5 |
| 28 | 140001 | `Milk__semi_skimmed__Herbal_tea__foodCode_140001` | **1** | 1 | high | yes | milk, as the V4 milk lines | 0.04 | 0.001 | 1.1 | not asked in V5 |
| 29 | 120856 | `Atole_with_nonfat_milk_and_water_foodCode_120856` | **1** | 1 | low | yes | as atole with water | 0.00 | 0.000 | 0.0 | not asked in V5 |
| 30 | 120603 | `Decaf_coffee__not_lattes_or_mochas__foodCode_120603` | **1** | 1 | high | yes | coffee infusion, as the V4 coffee line |  |  |  | asked in V5, grams only (no kcal column) |
| 31 | 120603 | `Decaf_iced_coffee_foodCode_120603` | **1** | 1 | high | yes | coffee infusion, as the V4 coffee line |  |  |  | asked in V5, grams only (no kcal column) |
| 32 | 120246 | `Vegetable_shortening__Fat_used_in_cooking__foodCode_120246` | **2** | 2 | low | no | culinary fat (NOVA 2); hydrogenated shortenings are also listed as NOVA 4 markers | 2.55 | 0.108 | 8.1 | not asked in V5 |
| 33 | 140004 | `Semi_skimmed_milk__Latte__cappuccino_and_mocha__foodCode_140004` | **3** | 3 | low | yes | as the V4 latte / mocha lines (3, low) | 8.28 | 0.351 | 11.4 | not asked in V5 |
| 34 | 140002 | `Semi_skimmed_milk__Decaf_latte__cappuccino_and_mocha__foodCode_140002` | **3** | 3 | low | yes | as the V4 latte / mocha lines (3, low) | 1.73 | 0.073 | 6.5 | not asked in V5 |
| 35 | 140003 | `Semi_skimmed_milk__Hot_chocolate__foodCode_140003` | **3** | 3 | low | yes | as the V4 latte / mocha / hot chocolate lines (3, low) | 1.09 | 0.046 | 5.9 | not asked in V5 |
| 36 | 120860 | `Dried_beef__machaca__foodCode_120860` | **3** | 3 | medium | no | salted dried meat = processed food | 0.69 | 0.029 | 9.7 | not asked in V5 |
| 37 | 120861 | `Dried_fish__charalitos__cod__foodCode_120861` | **3** | 3 | medium | no | salted dried fish = processed food | 0.12 | 0.005 | 4.9 | not asked in V5 |
| 38 | 120843 | `Japanese_nuts_foodCode_120843` | **4** | 4 | medium | no | flour-coated, flavoured peanuts (cacahuates japoneses) are an industrial snack | 14.22 | 0.603 | 40.0 | not asked in V5 |
| 39 | 120846 | `Yogurt_drink___with_fruit__whole_milk__foodCode_120846` | **4** | 4 | medium | yes | sweetened/flavoured dairy drinks | 6.54 | 0.277 | 10.8 | not asked in V5 |
| 40 | 120844 | `Fruit_nectars_foodCode_120844` | **4** | 4 | medium | yes | commercial fruit nectars are reconstituted juice with added sugar and additives | 6.06 | 0.257 | 11.4 | not asked in V5 |
| 41 | 120874 | `Marshmallow_sweets_foodCode_120874` | **4** | 4 | high | no | confectionery | 5.06 | 0.214 | 23.8 | not asked in V5 |
| 42 | 120847 | `Yogurt_drink___low_fat_with_fruit__vitalinea_fruit__alpura_light__lala_light__foodCode_120847` | **4** | 4 | medium | yes | branded sweetened/flavoured dairy drinks | 4.48 | 0.190 | 10.3 | not asked in V5 |
| 43 | 120868 | `Hot_sauce_foodCode_120868` | **4** | 4 | low | no | bottled commercial sauces are NOVA 4; home-made salsa would be 1-3 (the V4 salsa line is 3) | 0.48 | 0.021 | 50.8 | not asked in V5 |
| 44 | 120858 | `Atole_made_with_nondairy_milk_and_water_foodCode_120858` | **4** | 4 | low | yes | as atole with nondairy milk | 0.06 | 0.003 | 0.5 | not asked in V5 |
| 45 | 120857 | `Atole_with_nondairy_milk_foodCode_120857` | **4** | 4 | low | yes | plant-based milks are formulated products (same as fortified soy / rice milk in the V4 key) | 0.00 | 0.000 | 0.0 | not asked in V5 |

## Summary by assigned group

| NOVA | columns | mexico-V5 kcal/day (sum of means) | % of mexico-V5 energy |
|---|---|---|---|
| 1 | 31 | 100.29 | 4.248 |
| 2 | 1 | 2.55 | 0.108 |
| 3 | 5 | 11.91 | 0.504 |
| 4 | 8 | 36.90 | 1.565 |

## Points most worth a reviewer's eye

- 17 assignments carry **low** confidence: #6 Pozole beef/pork soup/stew (NOVA 1), #8 Natural juices with sugar (NOVA 1), #9 Vegetable pancakes (NOVA 1), #15 Atole with whole milk (NOVA 1), #18 Atole with water (NOVA 1), #22 Atole with whole milk and water (NOVA 1), #23 Atole with nonfat milk (NOVA 1), #25 Atole with semi skimmed milk and water (NOVA 1), #26 Atole with semi skimmed milk (NOVA 1), #29 Atole with nonfat milk and water (NOVA 1), #32 Vegetable shortening Fat used in cooking (NOVA 2), #33 Semi skimmed milk Latte cappuccino and mocha (NOVA 3), #34 Semi skimmed milk Decaf latte cappuccino and mocha (NOVA 3), #35 Semi skimmed milk Hot chocolate (NOVA 3), #43 Hot sauce (NOVA 4), #44 Atole made with nondairy milk and water (NOVA 4), #45 Atole with nondairy milk (NOVA 4).
- Hot sauce (#43, NOVA 4, low confidence) is eaten by 50.8% of mexico-V5 respondents but contributes only 0.48 kcal/day, so the call matters for the gram-based UPF measures far more than for `upf_pct_energy`; the V4 salsa line is NOVA 3. The other two low-confidence NOVA-4 calls (nondairy atole, #44-45) have 0.5% consumers at most.
- Atole lines: 9 columns, all low confidence; water/dairy-milk atole set to NOVA 1 (home-prepared maize drink), nondairy-milk atole to NOVA 4 (plant milk analogue). Commercial instant atole would be NOVA 4 throughout.
- Vegetable shortening (#32) is NOVA 2 here; hydrogenated shortening is also listed as a NOVA-4 marker ingredient.
- Natural juice with sugar (NOVA 1) and fruit nectars (NOVA 4) sit on either side of the juice line; both are beverages, so they leave the `_excl_beverages` measures.

Use the `reviewer_decision` / `reviewer_comment` columns of the CSV to send changes back; the key is rebuilt by `build_nova_all_protocols.py` and step 14.2 then re-run as a sub-numbered step.
