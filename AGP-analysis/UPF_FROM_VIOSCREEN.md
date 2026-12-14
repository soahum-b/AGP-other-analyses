# How the ultra-processed-food (UPF) share is derived from VioScreen

AGP-analysis, 2026-12-14. Every number below is copied from the step reports named in brackets
(`metadata/<step>/report.md`); the code is `scp/<step>/main.py`. Primary cohort unless stated.

## 1. What VioScreen gives us

The American Gut Project asked participants to complete the **VioScreen** food-frequency questionnaire
(Viocare Inc.), a web-based, semi-quantitative FFQ: for each food item the participant reports how often
it is eaten and the usual portion (shown as photographs). VioScreen's own nutrient-analysis engine turns
frequency x portion into an **estimated intake per day of every food item**, and AGP released those
item-level results as "foods consumed per day" tables: one table of **grams/day** and one of
**kcal/day**, one column per food item, one row per sample. We do not re-derive intake from frequencies;
the item-level grams and kcal are taken as VioScreen reports them.

Two exports exist and the pipeline uses the newer one as the source of record [8, 8.2]:

| export | keyed by | instruments | used for |
|---|---|---|---|
| 2019 result tables (`vioscreen_foods_consumed_grams_per_day.tsv`, scores, micro/macro) | survey ID -> barcode (`sid_bc.tsv`) | V4 only (first-generation kits) | original link, step 8 and step 14 (superseded) |
| **Nov2022 barcode-indexed export** (`barcode_indexed_vs_formatted_pivot_foodsconsumed_{grams,calories}_per_day_protocol-{V4,V5,mexico-V5}.tsv.gz`, plus the HEI-2010 table) | sample ID directly | **V4** (4,009 respondents, 2015-2019), **V5** (2,228, newer kits 2020-2022), **mexico-V5** (799, Mexican food list) | steps 8.2, 14.2, 14.3, 24.2, 24.3 - the values used from step 25 onward |

The Nov2022 export is a re-processing of the same questionnaires with an updated food database; where a
sample is in both, grams agree to within 0.05 g/day in 95.5% of cells and HEI totals differ by a median
0.19 points [8.2, 24.2]. All raw files are mirrored with SHA-256 checksums in
`metadata/raw/2026-12-09-vioscreen/` (`provenance.md`, `checksums.sha256`).

## 2. Linking a questionnaire to a stool sample [8, 8.2]

A sample is an **FFQ respondent** when its sample ID appears in the Nov2022 grams **and** kcal table of
one protocol (`ffq_nov2022 = true`; the three protocol files are disjoint - the report checks that no
sample is in two). `ffq_protocol` records which instrument (V4 / V5 / mexico-V5). Samples linked only
through the 2019 tables keep `has_ffq = true` but have no Nov2022 intake and therefore **no UPF value**
(122 of the 2,619 FFQ-linked adults of the cohort [14.3]). The one-sample-per-participant rule (step 9)
prefers the FFQ-linked sample, so a participant with several stools keeps the one that has a
questionnaire.

## 3. Classifying every VioScreen food item into a NOVA group [14, 14.2, 14.3]

NOVA (Monteiro et al. 2019) has four groups: 1 unprocessed / minimally processed foods, 2 processed
culinary ingredients, 3 processed foods, 4 ultra-processed foods. UPF = group 4.

The key is `scp/reference/nova_classification/nova_all_protocols_v3.csv` - one row per Nov2022 column
name (546 columns, 368 distinct VioScreen food codes), with `nova_group`, `nova_group_sensitivity`,
`confidence` (high / medium / low), `in_high_confidence_set`, `is_beverage`, `source`, `rationale`
and the reviewer's decision. It was built in layers (`build_nova_all_protocols.py`,
`nova_all_protocols_readme.md`):

| layer | columns | how assigned |
|---|---|---|
| step-14 key (`nova_foodgroups.csv`) | 260 | the V4 items, classified in the July 2026 `upf_microbiome` work and re-reviewed on 2026-12-09 (47 low-confidence bundles gone through; burritos/tacos 4 -> 3, yogurt 3 -> 1; five items given a sensitivity assignment: yogurt 1/4, nuts and peanut butter 1/4, other cheese 3/4, burritos and tacos 3/4, flour tortillas 3/4) |
| crosswalk v2 (`vioscreen_nova_crosswalk_v2.tsv`) | 188 | V5-only items, matched on VioScreen food code to the AGP UPF project's crosswalk |
| inherit-prefix / inherit-code | 36 / 17 | V5 columns that split or repeat a V4 item take the V4 decision (same name prefix first, then same food code) |
| assigned 2026-12-13 | 45 | items with no prior entry (36 Mexican foods, semi-skimmed-milk and decaf-coffee lines), assigned with a written rationale, **reviewed by the study team on 2026-12-13**: 10 changed (2 -> NOVA 3, 2 -> NOVA 4, 6 -> NOVA 1) = key **v3** |

Because every item that changed in the review is asked only on the mexico-V5 instrument, V4 and V5 UPF
values are identical under v2 and v3 (asserted in step 14.3). A FFQ item is a bundle (e.g. "yogurt, all
types except frozen") and cannot always be placed in one group; `confidence` records that doubt and the
166 high-confidence V4 items form the **high-confidence set** used for a sensitivity variant.

## 4. Computing the UPF share for one respondent [14.3]

For a respondent with protocol *p*, read the row of the protocol-*p* grams table and the row of the
protocol-*p* kcal table (columns of other protocols are foods not asked, counted as 0). With the key's
`nova_group` for every column *j*:

    kcal_g   = sum over items j in NOVA group g of kcal_j            (g = 1..4)
    total    = kcal_1 + kcal_2 + kcal_3 + kcal_4                     (= all items in the table)
    nova_g_pct_energy = 100 * kcal_g / total
    upf_pct_energy    = nova_4_pct_energy                              <- PRIMARY exposure

and identically with grams/day in place of kcal for `nova_g_pct_grams` and `upf_pct_grams`. The
denominator is the sum over the FFQ items, i.e. VioScreen's total reported energy (or weight); a
respondent with total 0 would get a blank (0 cases). Values are stored to 0.1 %.

Variants, computed by the same function with a different column set or group column:

| variable | difference from the primary |
|---|---|
| `upf_pct_energy_sensitivity` | uses `nova_group_sensitivity` (the five bundled items counted as their alternative group, e.g. all yogurt as NOVA 4) |
| `upf_pct_energy_highconf` | numerator **and** denominator restricted to the high-confidence items |
| `upf_pct_energy_excl_beverages` | numerator and denominator restricted to items with `is_beverage = false` |
| `upf_pct_grams`, `_sensitivity`, `_highconf`, `_excl_beverages` | the same four on grams/day |

Also kept per respondent: `nova1..4_g_day`, `total_g_day`, `nova1..4_kcal_day`, `total_kcal_day`,
`nova1..4_pct_grams`, `nova1..4_pct_energy`. The per-item contribution table
(`nova_food_contributions.csv`: mean g/day, mean kcal/day, share of all NOVA-4 kcal) shows what drives the
measure: the largest NOVA-4 contributors are whole-grain breads/bagels/rolls (8.6% of NOVA-4 kcal; medium
confidence - packaged bread is NOVA 4 in the Monteiro scheme), pizza (7.1%), chocolate/candy (6.5%),
cookies and cakes (6.5%), chips (4.6%), regular salad dressing (4.4%, V4 only), white bread (3.6%),
muffins/croissants (3.4%), ice cream (3.3%).

## 5. Who has a value, and what the distribution looks like [14.3, 17]

Of the 9,313 adults at step 11, 2,619 are FFQ-linked and **2,497** have Nov2022 grams + kcal and are
scored (V4 1,625, V5 687, mexico-V5 185); after the bloom-depth filter (step 17) the primary cohort has
9,127 samples, **2,455 with `upf_pct_energy`**. Over the 2,497 scored respondents UPF supplies a median
24.8% of energy (mean 26.1; p10 8.6, p25 15.5, p75 35.6, p90 45.1) but only 6.6% of food-and-drink
weight (14.3% of food weight without beverages) - water-rich NOVA-1 foods and drinks dominate grams,
which is why energy share is the primary measure. Mean intake by NOVA group: 1 = 855 kcal (45.6%),
2 = 147 (7.9%), 3 = 414 (20.4%), 4 = 530 kcal/day (26.1%).

## 6. The instrument effect and the within-protocol quartiles [14.2, 25]

Median UPF % energy differs by instrument - V4 21.3, V5 33.5, mexico-V5 31.5 - and the crosswalk's own
comparison attributes most of the V4-V5 gap to the instrument (different item list and food database)
rather than to diet. The pipeline therefore never compares raw UPF values across protocols:

- **quartiles are cut within `ffq_protocol`** among the cohort's respondents (step 25:
  `pd.cut` at the protocol's 25/50/75th percentiles). Primary-cohort cut-points (% energy):
  V4 (n = 1,583) 12.8 / 21.3 / 30.7; V5 (n = 687) 23.1 / 33.5 / 42.5; mexico-V5 (n = 185) 22.9 / 31.5 / 38.3
  (noabx: 13.1 / 21.7 / 31.4, 23.6 / 33.7 / 43.5, 24.2 / 31.7 / 38.3; noabx-all: 13.2 / 21.8 / 31.5,
  23.2 / 33.9 / 43.8, 24.2 / 31.6 / 38.2). `upf_quartile` = Q1 (lowest) .. Q4 (highest) is the sample's
  UPF class used by steps 25, 27-29.2;
- `ffq_protocol` is a covariate in every adjusted model (steps 25, 30-33) and the stratum of every
  Cochran-Mantel-Haenszel test (steps 29, 29.2);
- continuous UPF enters models as % energy per 10 points, always with `ffq_protocol` in the model.

The HEI-2010 diet-quality score is **not** computed by us: it is VioScreen's own HEI-2010 output from the
Nov2022 HEI table (2019 scores as fallback), linked in steps 24.2 / 24.3 [24.3]. HEI and UPF % energy are
nearly uncorrelated (Spearman -0.112, n = 2,455), so they are treated as separate exposures.

## 7. Checks built into the run

- every column of every intake table must be in the key, or the step stops (`read_intake`);
- every respondent flagged by step 8.2 must be in both the grams and the kcal table of its protocol;
- step 14.3 asserts that V4 and V5 values equal step 14.2's (only mexico-V5 items changed in the review)
  and reports the mexico-V5 changes (141 of 185 values changed, median 30.9 -> 31.5%, 21 respondents = 11.4%
  moved one quartile, Spearman 0.9888 between v2 and v3);
- step 14.2 reproduced step 14 (2019 tables) for the 1,549 respondents scored by both (Spearman 1.000,
  median absolute difference 0.02 points), so the Nov2022 switch did not move the V4 values.

## 8. Where things are

| what | path |
|---|---|
| NOVA key (v3) and its documentation | `scp/reference/nova_classification/nova_all_protocols_v3.csv`, `nova_all_protocols_readme.md`, `nova_readme.md` (V4 key), review table `nova_assignments_reviewed_2026-12-13.csv` |
| computation | `scp/2026-12-13-14.3-nova-reviewed-key/main.py` (functions `read_intake`, `shares`); earlier versions steps 14, 14.2 |
| per-sample values (cluster) | `metadata/2026-12-13-14.3-nova-reviewed-key/agp_metadata_cohort_nova.tsv.gz`; merged with HEI in `metadata/2026-12-13-24.3-link-hei-upf-reviewed/agp_metadata_cohort_hei.tsv.gz`; with `upf_quartile` and microbiotypes in `metadata/2026-12-11-25-diet-aligned-microbiotypes/agp_metadata_cohort_microbiotype_final.tsv.gz` |
| slim per-sample export | `metadata/2026-12-11-25-diet-aligned-microbiotypes/sample_upf_microbiotype_export.csv` (+ README) |
| per-item contributions, by-protocol summary | `metadata/2026-12-13-14.3-nova-reviewed-key/nova_food_contributions.csv`, `upf_by_protocol.csv`, `comparison_with_14.2_by_protocol.csv` |

Reference: Monteiro CA, Cannon G, Levy RB, et al. Ultra-processed foods: what they are and how to identify
them. Public Health Nutrition 2019;22(5):936-941.
