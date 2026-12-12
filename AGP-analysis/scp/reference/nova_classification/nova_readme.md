# NOVA classification of the VioScreen food groups

`nova_foodgroups.csv` assigns each of the 259 food-group columns of
`metadata/raw/2026-12-09-vioscreen/vioscreen_foods_consumed_grams_per_day.tsv` (and the matching
calories-per-day tables) to a NOVA group. It is applied by the `nova-food-groups` step to the FFQ
respondents of the cohort.

## The four NOVA groups (Monteiro et al. 2019, Public Health Nutrition 22:936)

| group | definition | examples |
|---|---|---|
| 1 | unprocessed or minimally processed foods: cleaned, dried, frozen, fermented, pasteurised, nothing added | fruit, vegetables, meat, eggs, milk, plain yogurt, plain nuts, tea, coffee |
| 2 | processed culinary ingredients: substances extracted or pressed from group-1 foods, used to prepare dishes, not eaten alone | oils, butter, lard, sugar, honey, salt, flour |
| 3 | processed foods: group-1 foods with group-2 ingredients added by traditional methods | cheese, fresh bread, canned beans or fish, cured ham, wine, beer |
| 4 | ultra-processed foods: industrial formulations using ingredients not found in kitchens (emulsifiers, flavours, colours, sweeteners, protein isolates, hydrogenated oils) | soft drinks, candy, cold cereals, packaged snacks, lunch meats, flavoured yogurts, instant noodles |

Group 2 is for ingredients, never for a food eaten on its own; a food is 1, 3 or 4.

## Columns of nova_foodgroups.csv

| column | meaning |
|---|---|
| `vioscreen_column` | column name in the VioScreen tables |
| `food_item` | the FFQ item text |
| `nova_group` | **primary** assignment used by the main analysis |
| `nova_group_sensitivity` | alternative assignment for the five reviewed items (see below); equals `nova_group` otherwise |
| `confidence` | high / medium / low - how unambiguous the item is (low = the FFQ item bundles foods of different NOVA groups) |
| `in_high_confidence_set` | true for the 166 high-confidence items; the "high-confidence-only" sensitivity analysis uses these alone |
| `rationale` | why the item sits where it does (from the July 2026 classification) |
| `decision_2026_12_09` | note for the five items reviewed on 2026-12-09 |
| `nova_group_july2026` | the original July 2026 assignment, kept for the record |
| `is_beverage`, `pct_consumers`, `mean_g_day` | descriptive, from the July classification (share of FFQ respondents reporting the item; mean grams/day among all respondents) |

Counts (primary): NOVA 1 = 87, 2 = 15, 3 = 56, 4 = 101 items.

## Provenance

- Classification built July 2026 in the `upf_microbiome` project (`data/nova_classification.csv`), item by
  item, following the guidance of Martinez Steele et al. for applying NOVA to dietary-assessment data:
  classify by the item as named, assign bundled items to the predominant component, treat home-style
  mixed dishes as processed (3) unless the item names an industrial product.
- Reviewed 2026-12-09: the 47 low-confidence items were gone through; 2 assignments changed
  (burritos/tacos 4 -> 3; yogurt 3 -> 1) and a sensitivity assignment was recorded for 5 items.

## Caveats - read before using the UPF share

1. **The FFQ predates NOVA.** VioScreen items were designed to estimate nutrients, not processing, so
   47 of 259 items bundle foods from different NOVA groups in one question ("Beef, pork, ham and lamb";
   "Peanut butter, peanuts and other nuts and seeds"; "Yogurt, all types except frozen"). Such an item
   can only be assigned to one group; the assignment follows the predominant component and the
   `confidence` column records the doubt. Report UPF share with the high-confidence-only variant beside it.

2. **Yogurt.** The item bundles plain and flavoured yogurt. Monteiro et al. 2019 place plain yogurt with
   no added sugar or sweetener in group 1 and fruit/sweetened yogurts in group 4; most yogurt sold in the
   US is the latter. The primary analysis treats the item as plain (NOVA 1, i.e. not processed); the
   sensitivity assignment is 4. With 63% of respondents reporting it at a mean of 55 g/day, this single
   item moves the UPF share more than any other ambiguous item, so both results should be shown.

3. **Mixed dishes** (pasta, noodle and rice dishes, stews, chili, soups, burritos) are coded 3 as
   culinary preparations. If a respondent's version was a frozen or boxed product it would be 4; the FFQ
   cannot tell. This biases the UPF share downward by an unknown amount.

4. **The standard UPF metric is % of energy** (Martinez Steele et al.), not % of grams: grams over-weight
   water-rich NOVA-1 foods (fruit, milk, coffee) and under-weight energy-dense NOVA-4 foods. The step
   computes both; use % energy as the primary measure and % grams as descriptive.

5. **Beverages** carry large gram weights (coffee, tea, water-based drinks); `is_beverage` lets an analysis
   compute the share with and without them.

## Changing this file

Edit `nova_foodgroups.csv`, add a row to the README decisions table in `AGP-analysis/README.md`, and
re-run the `nova-food-groups` step. Do not edit assignments inside the step script.
