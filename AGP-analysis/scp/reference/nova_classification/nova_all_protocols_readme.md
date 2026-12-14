# NOVA key for all VioScreen protocols (V4, V5, mexico-V5)

Built by `build_nova_all_protocols.py` from `nova_foodgroups.csv` (the step-14 key, V4 column names), `vioscreen_nova_crosswalk_v2.tsv` (AGP UPF project crosswalk keyed on food code) and the column headers of the six Nov2022 grams / kcal protocol files. One row per distinct column name; the same food code may appear in several columns (different consumption contexts). Precedence of rules is in the script docstring.

- columns: 546; distinct food codes: 368

## Columns by rule
| source | columns | NOVA 1 | NOVA 2 | NOVA 3 | NOVA 4 |
|---|---|---|---|---|---|
| step14-key | 260 | 87 | 15 | 56 | 102 |
| crosswalk-v2 | 188 | 24 | 4 | 26 | 134 |
| assigned-2026-12-13 | 45 | 31 | 1 | 5 | 8 |
| inherit-prefix | 36 | 11 | 7 | 4 | 14 |
| inherit-code | 17 | 3 | 6 | 3 | 5 |

## Columns by protocol presence
| protocols | columns |
|---|---|
| V4 | 68 |
| V4+V5 | 10 |
| V4+V5+mexico-V5 | 180 |
| V4+mexico-V5 | 1 |
| V5 | 37 |
| V5+mexico-V5 | 203 |
| mexico-V5 | 47 |

## Assigned here (review these)
| column | NOVA | confidence | beverage | rationale |
|---|---|---|---|---|
| Atole_made_with_nondairy_milk_and_water_foodCode_120858 | 4 | low | True | as atole with nondairy milk |
| Atole_with_nondairy_milk_foodCode_120857 | 4 | low | True | plant-based milks are formulated products (same as fortified soy / rice milk in the V4 key) |
| Atole_with_nonfat_milk_and_water_foodCode_120856 | 1 | low | True | as atole with water |
| Atole_with_nonfat_milk_foodCode_120855 | 1 | low | True | as atole with water |
| Atole_with_semi_skimmed__milk_and_water_foodCode_140006 | 1 | low | True | as atole with water |
| Atole_with_semi_skimmed_milk_foodCode_140005 | 1 | low | True | as atole with water |
| Atole_with_water_foodCode_120848 | 1 | low | True | maize-flour drink prepared at home from NOVA 1/2 ingredients; commercial instant atole would be 4 |
| Atole_with_whole_milk_and_water_foodCode_120850 | 1 | low | True | as atole with water |
| Atole_with_whole_milk_foodCode_120849 | 1 | low | True | as atole with water, milk is NOVA 1 |
| Cantaloupe_foodCode_120027 | 1 | high | False | fresh fruit |
| Cucumber_foodCode_120863 | 1 | high | False | fresh vegetable |
| Decaf_coffee__not_lattes_or_mochas__foodCode_120603 | 1 | high | True | coffee infusion, as the V4 coffee line |
| Decaf_iced_coffee_foodCode_120603 | 1 | high | True | coffee infusion, as the V4 coffee line |
| Dried_beef__machaca__foodCode_120860 | 3 | medium | False | salted dried meat = processed food |
| Dried_fish__charalitos__cod__foodCode_120861 | 3 | medium | False | salted dried fish = processed food |
| Dry_chili_foodCode_120870 | 1 | high | False | dried vegetable, no added ingredients |
| Fried_plantain_foodCode_120871 | 1 | medium | False | fruit fried in oil (NOVA 1 + 2 culinary preparation) |
| Fruit_nectars_foodCode_120844 | 4 | medium | True | commercial fruit nectars are reconstituted juice with added sugar and additives |
| Guava_foodCode_120872 | 1 | high | False | fresh fruit |
| Hot_chilies/peppers__fresh__packaged__or_canned__foodCode_120865 | 1 | medium | False | fresh dominates; canned chilies in brine would be 3 |
| Hot_sauce_foodCode_120868 | 4 | low | False | bottled commercial sauces are NOVA 4; home-made salsa would be 1-3 (the V4 salsa line is 3) |
| Japanese_nuts_foodCode_120843 | 4 | medium | False | flour-coated, flavoured peanuts (cacahuates japoneses) are an industrial snack |
| Jicama_foodCode_120867 | 1 | high | False | fresh vegetable |
| Lime_foodCode_120869 | 1 | high | False | fresh fruit |
| Mango_foodCode_120255 | 1 | high | False | fresh fruit |
| Marshmallow_sweets_foodCode_120874 | 4 | high | False | confectionery |
| Milk__semi_skimmed__Coffee__foodCode_140001 | 1 | high | True | milk, as the V4 milk lines |
| Milk__semi_skimmed__Green__black_or_white_tea__foodCode_140001 | 1 | high | True | milk, as the V4 milk lines |
| Milk__semi_skimmed__Herbal_tea__foodCode_140001 | 1 | high | True | milk, as the V4 milk lines |
| Milk__semi_skimmed__Iced_coffee__foodCode_140001 | 1 | high | True | milk, as the V4 milk lines |
| Milk__semi_skimmed__Milk_as_a_beverage__foodCode_140001 | 1 | high | True | milk, as the V4 milk lines |
| Milk__semi_skimmed__Milk_in_cooked_cereal__foodCode_140001 | 1 | high | True | milk, as the V4 milk lines |
| Milk__semi_skimmed__Milk_on_cold_cereal__foodCode_140001 | 1 | high | True | milk, as the V4 milk lines |
| Milk__semi_skimmed__Milk_on_cooked_cereal__foodCode_140001 | 1 | high | True | milk, as the V4 milk lines |
| Natural_juices_with_sugar_foodCode_120845 | 1 | low | True | freshly squeezed juice (NOVA 1) with table sugar (NOVA 2); counted with the main ingredient |
| Nopales___cactus_foodCode_120864 | 1 | high | False | fresh vegetable |
| Papaya_foodCode_120873 | 1 | high | False | fresh fruit |
| Pozole___beef/pork_soup/stew_foodCode_120862 | 1 | low | False | traditional home-cooked dish; hominy would be 3 on its own |
| Semi_skimmed_milk__Decaf_latte__cappuccino_and_mocha__foodCode_140002 | 3 | low | True | as the V4 latte / mocha lines (3, low) |
| Semi_skimmed_milk__Hot_chocolate__foodCode_140003 | 3 | low | True | as the V4 latte / mocha / hot chocolate lines (3, low) |
| Semi_skimmed_milk__Latte__cappuccino_and_mocha__foodCode_140004 | 3 | low | True | as the V4 latte / mocha lines (3, low) |
| Vegetable_pancakes_foodCode_120866 | 1 | low | False | home-prepared dish from NOVA 1/2 ingredients |
| Vegetable_shortening__Fat_used_in_cooking__foodCode_120246 | 2 | low | False | culinary fat (NOVA 2); hydrogenated shortenings are also listed as NOVA 4 markers |
| Yogurt_drink___low_fat_with_fruit__vitalinea_fruit__alpura_light__lala_light__foodCode_120847 | 4 | medium | True | branded sweetened/flavoured dairy drinks |
| Yogurt_drink___with_fruit__whole_milk__foodCode_120846 | 4 | medium | True | sweetened/flavoured dairy drinks |

## Beverage flag set by the keyword rule (crosswalk and assigned items only)

- 1__milk__Decaf_latte__cappuccino_and_mocha__foodCode_120783
- 1__milk__Hot_chocolate__foodCode_120795
- 1__milk__Latte__cappuccino_and_mocha__foodCode_120819
- 2__milk__Decaf_latte__cappuccino_and_mocha__foodCode_120782
- 2__milk__Hot_chocolate__foodCode_120794
- 2__milk__Latte__cappuccino_and_mocha__foodCode_120818
- Almond_milk__Alternative_nondairy_milk_as_a_beverage__foodCode_120740
- Almond_milk__Coffee__foodCode_120740
- Almond_milk__Decaf_latte__cappuccino_and_mocha__foodCode_120787
- Almond_milk__Green__black_or_white_tea__foodCode_120740
- Almond_milk__Herbal_tea__foodCode_120740
- Almond_milk__Hot_chocolate__foodCode_120799
- Almond_milk__Iced_coffee__foodCode_120740
- Almond_milk__Latte__cappuccino_and_mocha__foodCode_120823
- Almond_milk__Milk_in_cooked_cereal__foodCode_120740
- Almond_milk__Milk_on_cold_cereal__foodCode_120740
- Almond_milk__Milk_on_cooked_cereal__foodCode_120740
- Atole_made_with_nondairy_milk_and_water_foodCode_120858
- Atole_with_nondairy_milk_foodCode_120857
- Atole_with_nonfat_milk_and_water_foodCode_120856
- Atole_with_nonfat_milk_foodCode_120855
- Atole_with_semi_skimmed__milk_and_water_foodCode_140006
- Atole_with_semi_skimmed_milk_foodCode_140005
- Atole_with_water_foodCode_120848
- Atole_with_whole_milk_and_water_foodCode_120850
- Atole_with_whole_milk_foodCode_120849
- Beer__light_foodCode_120355
- Cashew__hazelnut_or_pecan_milk__Alternative_nondairy_milk_as_a_beverage__foodCode_120742
- Cashew__hazelnut_or_pecan_milk__Coffee__foodCode_120742
- Cashew__hazelnut_or_pecan_milk__Decaf_latte__cappuccino_and_mocha__foodCode_120789
- Cashew__hazelnut_or_pecan_milk__Green__black_or_white_tea__foodCode_120742
- Cashew__hazelnut_or_pecan_milk__Herbal_tea__foodCode_120742
- Cashew__hazelnut_or_pecan_milk__Hot_chocolate__foodCode_120801
- Cashew__hazelnut_or_pecan_milk__Iced_coffee__foodCode_120742
- Cashew__hazelnut_or_pecan_milk__Latte__cappuccino_and_mocha__foodCode_120826
- Cashew__hazelnut_or_pecan_milk__Milk_in_cooked_cereal__foodCode_120742
- Cashew__hazelnut_or_pecan_milk__Milk_on_cold_cereal__foodCode_120742
- Cashew__hazelnut_or_pecan_milk__Milk_on_cooked_cereal__foodCode_120742
- Chocolate_and_other_flavored_milks__Milk_as_a_beverage__foodCode_120831
- Coconut_milk__Alternative_nondairy_milk_as_a_beverage__foodCode_120741
- Coconut_milk__Coffee__foodCode_120741
- Coconut_milk__Decaf_latte__cappuccino_and_mocha__foodCode_120788
- Coconut_milk__Green__black_or_white_tea__foodCode_120741
- Coconut_milk__Herbal_tea__foodCode_120741
- Coconut_milk__Hot_chocolate__foodCode_120800
- Coconut_milk__Iced_coffee__foodCode_120741
- Coconut_milk__Latte__cappuccino_and_mocha__foodCode_120824
- Coconut_milk__Milk_in_cooked_cereal__foodCode_120741
- Coconut_milk__Milk_on_cold_cereal__foodCode_120741
- Coconut_milk__Milk_on_cooked_cereal__foodCode_120741
- Decaf_coffee__not_lattes_or_mochas__foodCode_120603
- Decaf_iced_coffee_foodCode_120603
- Decaf_latte__cappuccino_and_mocha__Whole_milk__foodCode_120781
- Energy_drinks_such_as_Monster_and_Red_Bull_energy_drinks_foodCode_120662
- Flavored_waters_such_as_VitaminWater__SoBe_and_coconut_water_foodCode_120738
- Flax_or_hemp_milk__Alternative_nondairy_milk_as_a_beverage__foodCode_120743
- Flax_or_hemp_milk__Decaf_latte__cappuccino_and_mocha__foodCode_120790
- Flax_or_hemp_milk__Hot_chocolate__foodCode_120802
- Flax_or_hemp_milk__Latte__cappuccino_and_mocha__foodCode_120838
- Flax_or_hemp_milk__Milk_in_cooked_cereal__foodCode_120743
- Flax_or_hemp_milk__Milk_on_cold_cereal__foodCode_120743
- Flax_or_hemp_milk__Milk_on_cooked_cereal__foodCode_120743
- Fruit_nectars_foodCode_120844
- Green__black_or_white_tea_foodCode_120473
- Herbal_tea_such_as_mint__chamomile__herbal_blends_and_sleepy_time_foodCode_120474
- Kombucha_or_jun_foodCode_120836
- Latte__cappuccino_and_mocha__Whole_milk__foodCode_120817
- Low_calorie_orange_and_grapefruit_juice_foodCode_120839
- Low_fat_or_nonfat_chocolate_and_other_flavored_milks__Milk_as_a_beverage__foodCode_120832
- Made_with_water__Hot_chocolate__foodCode_120804
- Milk__semi_skimmed__Coffee__foodCode_140001
- Milk__semi_skimmed__Green__black_or_white_tea__foodCode_140001
- Milk__semi_skimmed__Herbal_tea__foodCode_140001
- Milk__semi_skimmed__Iced_coffee__foodCode_140001
- Milk__semi_skimmed__Milk_as_a_beverage__foodCode_140001
- Milk__semi_skimmed__Milk_in_cooked_cereal__foodCode_140001
- Milk__semi_skimmed__Milk_on_cold_cereal__foodCode_140001
- Milk__semi_skimmed__Milk_on_cooked_cereal__foodCode_140001
- Natural_juices_with_sugar_foodCode_120845
- Nondairy_almond_milk_ice_cream_foodCode_120814
- Nondairy_cashew_milk_ice_cream_foodCode_120815
- Nondairy_coconut_milk_ice_cream_foodCode_120812
- Nondairy_rice_milk_ice_cream_foodCode_120813
- Nonfat_or_skim_milk__Decaf_latte__cappuccino_and_mocha__foodCode_120784
- Nonfat_or_skim_milk__Hot_chocolate__foodCode_120796
- Nonfat_or_skim_milk__Latte__cappuccino_and_mocha__foodCode_120820
- Oat_or_quinoa_milk__Alternative_nondairy_milk_as_a_beverage__foodCode_120744
- Oat_or_quinoa_milk__Coffee__foodCode_120744
- Oat_or_quinoa_milk__Decaf_latte__cappuccino_and_mocha__foodCode_120791
- Oat_or_quinoa_milk__Green__black_or_white_tea__foodCode_120744
- Oat_or_quinoa_milk__Herbal_tea__foodCode_120744
- Oat_or_quinoa_milk__Hot_chocolate__foodCode_120803
- Oat_or_quinoa_milk__Iced_coffee__foodCode_120744
- Oat_or_quinoa_milk__Latte__cappuccino_and_mocha__foodCode_120828
- Oat_or_quinoa_milk__Milk_in_cooked_cereal__foodCode_120744
- Oat_or_quinoa_milk__Milk_on_cold_cereal__foodCode_120744
- Oat_or_quinoa_milk__Milk_on_cooked_cereal__foodCode_120744
- Orange_and_grapefruit_juice_with_Calcium_and_Vitamin_D_foodCode_120829
- Pea_protein_milk__Alternative_nondairy_milk_as_a_beverage__foodCode_120745
- Pea_protein_milk__Coffee__foodCode_120745
- Pea_protein_milk__Green__black_or_white_tea__foodCode_120745
- Pea_protein_milk__Milk_in_cooked_cereal__foodCode_120745
- Pea_protein_milk__Milk_on_cold_cereal__foodCode_120745
- Pea_protein_milk__Milk_on_cooked_cereal__foodCode_120745
- Protein_shakes_such_as_Muscle_Milk__MET_Rx_Protein__Vega_Protein_Shake_and_EAS_Protein_Shake_foodCode_120833
- Rice_milk__Decaf_latte__cappuccino_and_mocha__foodCode_120786
- Rice_milk__Hot_chocolate__foodCode_120798
- Rice_milk__Latte__cappuccino_and_mocha__foodCode_120822
- Semi_skimmed_milk__Decaf_latte__cappuccino_and_mocha__foodCode_140002
- Semi_skimmed_milk__Hot_chocolate__foodCode_140003
- Semi_skimmed_milk__Latte__cappuccino_and_mocha__foodCode_140004
- Smoothie__alternative_nondairy_based_foodCode_120756
- Smoothie__alternative_nondairy_with_nut/protein_powder_added_foodCode_120759
- Smoothie__dairy/yogurt_based_foodCode_120755
- Smoothie__dairy/yogurt_with_nut/protein_powder_added_foodCode_120758
- Smoothie__regular_with_nut/protein_powder_added_foodCode_120757
- Smoothie_fruit_and/or_vegetable_foodCode_120754
- Soy_milk__Decaf_latte__cappuccino_and_mocha__foodCode_120785
- Soy_milk__Latte__cappuccino_and_mocha__foodCode_120821
- Soy_milk__all_types___Hot_chocolate__foodCode_120797
- Soy_milk__nonfat__Alternative_nondairy_milk_as_a_beverage__foodCode_120205
- Soy_milk__nonfat__Coffee__foodCode_120205
- Soy_milk__nonfat__Milk_on_cold_cereal__foodCode_120205
- Soy_milk__nonfat__Milk_on_cooked_cereal__foodCode_120205
- Soy_milk__regular_and_low_fat__Alternative_nondairy_milk_as_a_beverage__foodCode_120204
- Soy_milk__regular_and_low_fat__Coffee__foodCode_120204
- Soy_milk__regular_and_low_fat__Green__black_or_white_tea__foodCode_120204
- Soy_milk__regular_and_low_fat__Herbal_tea__foodCode_120204
- Soy_milk__regular_and_low_fat__Iced_coffee__foodCode_120204
- Soy_milk__regular_and_low_fat__Milk_in_cooked_cereal__foodCode_120204
- Soy_milk__regular_and_low_fat__Milk_on_cold_cereal__foodCode_120204
- Soy_milk__regular_and_low_fat__Milk_on_cooked_cereal__foodCode_120204
- Sports_drinks__hydration_powders_or_tablets_such_as_Gatorade__Powerade__Skratch_and_Cytomax_foodCode_120734
- Sugar_free_or_lower_calorie_sports_drinks__hydration_powders_or_tablets_such_as_Gatorade_G2__Powerade_Zero_and_Nuun_foodCode_120735
- Whole_milk__Decaf_latte__cappuccino_and_mocha__foodCode_120781
- Whole_milk__Hot_chocolate__foodCode_120793
- Whole_milk__Latte__cappuccino_and_mocha__foodCode_120817
- Yogurt_drink___low_fat_with_fruit__vitalinea_fruit__alpura_light__lala_light__foodCode_120847
- Yogurt_drink___with_fruit__whole_milk__foodCode_120846
- Zero_calorie_flavored_waters_such_as_Bai__hint__La_Croix_and_VitaminWater_Zero_foodCode_120739

## Crosswalk items of low confidence (not reviewed here)
| column | NOVA | rationale |
|---|---|---|
| 2__milk__Latte__cappuccino_and_mocha__foodCode_120818 | 3 | Bundles plain milk with café espresso drinks; mixed NOVA groups |
| Almond_milk__Decaf_latte__cappuccino_and_mocha__foodCode_120787 | 4 | Bundles almond milk analogue with flavored coffee drinks; mixed NOVA groups |
| Almond_milk__Hot_chocolate__foodCode_120799 | 4 | Bundles plant-based milk analogue with instant hot chocolate, both ultra-processed |
| Baked_beans_or_chili_with_meat_foodCode_120807 | 3 | Likely canned/prepared product with meat; often industrial formulation |
| Cashew__hazelnut_or_pecan_milk__Hot_chocolate__foodCode_120801 | 4 | Nut milk analogue vs homemade hot chocolate bundled; nut milk is ultra-processed |
| Cashew__hazelnut_or_pecan_milk__Latte__cappuccino_and_mocha__foodCode_120826 | 4 | Bundles plant-milk analogue with formulated coffee drinks |
| Coconut_milk__Hot_chocolate__foodCode_120800 | 4 | Bundles coconut milk (group1/3) with hot chocolate mix (group4) |
| Coconut_milk__Latte__cappuccino_and_mocha__foodCode_120824 | 4 | Bundles plant-milk analogue with coffeehouse drinks spanning categories |
| Fish_or_shrimp_tacos_or_tostadas_foodCode_120773 | 4 | Bundles homemade tacos with likely frozen/breaded fish products |
| Flavored_waters_such_as_VitaminWater__SoBe_and_coconut_water_foodCode_120738 | 4 | Bundles ultra-processed flavored waters with minimally processed coconut water |
| Flax_or_hemp_milk__Decaf_latte__cappuccino_and_mocha__foodCode_120790 | 4 | Bundles group-4 plant milk with homemade-possible coffee drinks |
| Flax_or_hemp_milk__Hot_chocolate__foodCode_120802 | 4 | Bundles plant-milk analogue with cocoa beverage; both group 4 |
| Flax_or_hemp_milk__Latte__cappuccino_and_mocha__foodCode_120838 | 4 | Bundles plant-milk analogue with coffee drinks spanning groups |
| Latte__cappuccino_and_mocha__Whole_milk__foodCode_120817 | 3 | Bundles plain whole milk with prepared café drinks spanning groups |
| Nonfat_or_skim_milk__Decaf_latte__cappuccino_and_mocha__foodCode_120784 | 1 | Plain skim milk bundled with prepared decaf coffee drinks |
| Nonfat_or_skim_milk__Hot_chocolate__foodCode_120796 | 4 | Plain milk (group 1) bundled with hot chocolate mix (group 4) |
| Nonfat_or_skim_milk__Latte__cappuccino_and_mocha__foodCode_120820 | 1 | Bundles plain milk with prepared coffee drinks spanning NOVA groups |
| Oat_or_quinoa_milk__Decaf_latte__cappuccino_and_mocha__foodCode_120791 | 4 | Bundles plant-milk analogue with coffee drinks, spans NOVA groups |
| Oat_or_quinoa_milk__Hot_chocolate__foodCode_120803 | 4 | Plant-based milk analogue bundled with hot chocolate, both group 4 |
| Pupusas_or_empanadas_with_meat_foodCode_120776 | 4 | Bundles homemade savory pastry with possible commercial frozen versions |
| Rice_milk__Decaf_latte__cappuccino_and_mocha__foodCode_120786 | 4 | Bundles rice milk analogue with flavored coffee drinks, both group 4 |
| Rice_milk__Hot_chocolate__foodCode_120798 | 4 | Rice milk analogue and hot chocolate mix both ultra-processed, but bundled line |
| Rice_milk__Latte__cappuccino_and_mocha__foodCode_120822 | 3 | Rice milk and espresso drinks bundle group 3/4 items |
| Soy_milk__Decaf_latte__cappuccino_and_mocha__foodCode_120785 | 4 | Bundles plant-milk analogue with flavored coffee drinks, spans NOVA groups |
| Soy_milk__Latte__cappuccino_and_mocha__foodCode_120821 | 4 | Bundles soy milk analogue with café latte/mocha drinks, spans groups |
| Soy_sauce__tamari__teriyaki_sauce_or_Szechwan_sauce_foodCode_120227 | 3 | Industrial condiments/sauces bundled, some traditionally fermented but treated as formulated products |
| Spaghetti_or_other_pastas_with_oil_or_pesto_sauces__white__foodCode_120750 | 1 | Bundles plain pasta with oil/pesto; homemade dish assumed unless stated ready-to-eat |
| Vegetarian_enchiladas__tacos_or_tostadas_foodCode_120771 | 4 | Vague ready-to-eat framing bundles homemade and packaged frozen vegetarian versions |
| Vegetarian_pupusas_or_empanadas_foodCode_120775 | 4 | Homemade mixed dish assumed, but wording suggests ready-to-heat packaged product |
| White_flour_tortillas_foodCode_120761 | 3 | Commercial flour tortillas contain dough conditioners/preservatives, industrially formulated |
| Whole_milk__Hot_chocolate__foodCode_120793 | 4 | Whole milk is group 1; hot chocolate mix is ultra-processed |
| Whole_milk__Latte__cappuccino_and_mocha__foodCode_120817 | 3 | Bundles plain whole milk with prepared café drinks spanning groups |

## Review of 2026-12-13 (v3)

`nova_all_protocols_v3.csv` = this key with the reviewer's decisions applied (`nova_assignments_reviewed_2026-12-13.csv`: 25 of the 45 assigned columns carry an explicit decision, 10 differ from v2). nova_group and nova_group_sensitivity are both set to the decision; confidence, high-confidence set and beverage flag are unchanged. Columns added: reviewer_decision_2026-12-13, reviewer_comment. Used from step 14.3 on; steps 14.2 / 24.2 keep the v2 values. All changed columns are mexico-V5-only, so V4 and V5 UPF values are identical under v2 and v3.

| review_id | column | protocols | NOVA v2 | NOVA v3 | reviewer comment | v2 rationale |
|---|---|---|---|---|---|---|
| 6 | Pozole___beef/pork_soup/stew_foodCode_120862 | mexico-V5 | 1 | 3 | as it is processed meat | traditional home-cooked dish; hominy would be 3 on its own |
| 7 | Hot_chilies/peppers__fresh__packaged__or_canned__foodCode_120865 | mexico-V5 | 1 | 4 | packaged food and canned | fresh dominates; canned chilies in brine would be 3 |
| 9 | Vegetable_pancakes_foodCode_120866 | mexico-V5 | 1 | 3 | pancake with pre mixed stuff | home-prepared dish from NOVA 1/2 ingredients |
| 10 | Fried_plantain_foodCode_120871 | mexico-V5 | 1 | 4 | processed and reused plantian | fruit fried in oil (NOVA 1 + 2 culinary preparation) |
| 32 | Vegetable_shortening__Fat_used_in_cooking__foodCode_120246 | mexico-V5 | 2 | 1 | processed fat | culinary fat (NOVA 2); hydrogenated shortenings are also listed as NOVA 4 markers |
| 35 | Semi_skimmed_milk__Hot_chocolate__foodCode_140003 | mexico-V5 | 3 | 1 | pre mixed / homogenized milk | as the V4 latte / mocha / hot chocolate lines (3, low) |
| 38 | Japanese_nuts_foodCode_120843 | mexico-V5 | 4 | 1 | un processed and natural ingredients ( 1) | flour-coated, flavoured peanuts (cacahuates japoneses) are an industrial snack |
| 39 | Yogurt_drink___with_fruit__whole_milk__foodCode_120846 | mexico-V5 | 4 | 1 | un processed and natural ingredients ( 1) | sweetened/flavoured dairy drinks |
| 44 | Atole_made_with_nondairy_milk_and_water_foodCode_120858 | mexico-V5 | 4 | 1 | as it is from plant based souces | as atole with nondairy milk |
| 45 | Atole_with_nondairy_milk_foodCode_120857 | mexico-V5 | 4 | 1 | home made | plant-based milks are formulated products (same as fortified soy / rice milk in the V4 key) |

- review_id 32 (Vegetable_shortening__Fat_used_in_cooking__foodCode_120246): the comment says "processed fat" but the decision is NOVA 1; the decision was applied as written - confirm with the reviewer.
