#!/usr/bin/env python3
"""
Build the NOVA key for every VioScreen food column of the three Nov2022 protocol files
(V4, V5, mexico-V5), so that step 14.2 can score all FFQ respondents, not only the V4 ones.

Why this exists. The step-14 key (nova_foodgroups.csv) is keyed on the 259 column names of the
V4 instrument. The Nov2022 export also holds protocol V5 (2020-2022 kits, 430 columns, 304 food
codes) and mexico-V5 (431 columns, 325 codes). V5 splits several V4 lines (one yogurt line becomes
nine) and adds items V4 did not ask about; mexico-V5 adds 36 Mexican foods. Every Nov2022 column
name ends in "_foodCode_NNNNN", which is VioScreen's own food identifier and is shared across
protocols, so decisions can be carried from one protocol to another through the food code.

Precedence (first rule that applies wins; the `source` column records which one did):
    step14-key        the column exists in V4: the step-14 decision is copied verbatim.
    inherit-prefix    a V4 column with the same food code AND the same food name before the
                      context (the text before the first double underscore, e.g. "Sugar") exists:
                      its decision is copied. This separates "Sugar (in tea)" from "Jam, jelly,
                      honey, syrup or sugar on bread", which share food code 60037.
    inherit-code      a V4 column with the same food code exists and all V4 columns of that code
                      agree: that decision is copied.
    crosswalk-v2      the food code is in vioscreen_nova_crosswalk_v2.tsv (the AGP UPF project's
                      V4+V5 crosswalk, 329 codes, keyed on food code): NOVA_Group and confidence
                      are taken from it; the sensitivity group equals the primary group.
    assigned-2026-12-13  the 45 remaining columns (mexico-V5 foods and two V5 decaf-coffee lines)
                      are assigned here, in ASSIGNED below, each with a rationale. They are listed
                      in the readme for review.
is_beverage follows the same precedence; for crosswalk and assigned items it is a keyword rule
(milk, coffee, tea, juice, drink, soda, beer, wine, liquor, water, latte, atole, nectar, smoothie)
and the readme lists every item it flagged. in_high_confidence_set = confidence == "high".

Inputs   nova_foodgroups.csv, vioscreen_nova_crosswalk_v2.tsv            (this folder)
         ../../../metadata/raw/2026-12-09-vioscreen/Nov2022/
             barcode_indexed_vs_formatted_pivot_foodsconsumed_{grams,calories}_per_day_protocol-{V4,V5,mexico-V5}.tsv.gz
             (only the header line is read)
Outputs  nova_all_protocols.csv          one row per distinct Nov2022 column name
         nova_all_protocols_readme.md    rules, counts, the assigned items and the beverage flags to review
Run      cd AGP-analysis/scp/reference/nova_classification && python3 build_nova_all_protocols.py
"""

import gzip
import os
import re
import sys
import unicodedata

import pandas as pd

KEY = "nova_foodgroups.csv"
CROSSWALK = "vioscreen_nova_crosswalk_v2.tsv"
NOV = "../../../metadata/raw/2026-12-09-vioscreen/Nov2022"
PROTOCOLS = ("V4", "V5", "mexico-V5")
FILE = "barcode_indexed_vs_formatted_pivot_foodsconsumed_{kind}_per_day_protocol-{p}.tsv.gz"
OUT = "nova_all_protocols.csv"
README = "nova_all_protocols_readme.md"

# column name (without the _foodCode suffix) -> (nova_group, confidence, rationale)
ASSIGNED = {
    "Atole_with_water": (1, "low", "maize-flour drink prepared at home from NOVA 1/2 ingredients; commercial instant atole would be 4"),
    "Atole_with_whole_milk": (1, "low", "as atole with water, milk is NOVA 1"),
    "Atole_with_whole_milk_and_water": (1, "low", "as atole with water"),
    "Atole_with_nonfat_milk": (1, "low", "as atole with water"),
    "Atole_with_nonfat_milk_and_water": (1, "low", "as atole with water"),
    "Atole_with_semi_skimmed_milk": (1, "low", "as atole with water"),
    "Atole_with_semi_skimmed__milk_and_water": (1, "low", "as atole with water"),
    "Atole_with_nondairy_milk": (4, "low", "plant-based milks are formulated products (same as fortified soy / rice milk in the V4 key)"),
    "Atole_made_with_nondairy_milk_and_water": (4, "low", "as atole with nondairy milk"),
    "Cantaloupe": (1, "high", "fresh fruit"),
    "Cucumber": (1, "high", "fresh vegetable"),
    "Guava": (1, "high", "fresh fruit"),
    "Jicama": (1, "high", "fresh vegetable"),
    "Lime": (1, "high", "fresh fruit"),
    "Mango": (1, "high", "fresh fruit"),
    "Papaya": (1, "high", "fresh fruit"),
    "Nopales___cactus": (1, "high", "fresh vegetable"),
    "Dry_chili": (1, "high", "dried vegetable, no added ingredients"),
    "Hot_chilies/peppers__fresh__packaged__or_canned_": (1, "medium", "fresh dominates; canned chilies in brine would be 3"),
    "Decaf_coffee__not_lattes_or_mochas_": (1, "high", "coffee infusion, as the V4 coffee line"),
    "Decaf_iced_coffee": (1, "high", "coffee infusion, as the V4 coffee line"),
    "Dried_beef__machaca_": (3, "medium", "salted dried meat = processed food"),
    "Dried_fish__charalitos__cod_": (3, "medium", "salted dried fish = processed food"),
    "Fried_plantain": (1, "medium", "fruit fried in oil (NOVA 1 + 2 culinary preparation)"),
    "Fruit_nectars": (4, "medium", "commercial fruit nectars are reconstituted juice with added sugar and additives"),
    "Natural_juices_with_sugar": (1, "low", "freshly squeezed juice (NOVA 1) with table sugar (NOVA 2); counted with the main ingredient"),
    "Japanese_nuts": (4, "medium", "flour-coated, flavoured peanuts (cacahuates japoneses) are an industrial snack"),
    "Hot_sauce": (4, "low", "bottled commercial sauces are NOVA 4; home-made salsa would be 1-3 (the V4 salsa line is 3)"),
    "Marshmallow_sweets": (4, "high", "confectionery"),
    "Milk__semi_skimmed__Coffee_": (1, "high", "milk, as the V4 milk lines"),
    "Milk__semi_skimmed__Green__black_or_white_tea_": (1, "high", "milk, as the V4 milk lines"),
    "Milk__semi_skimmed__Herbal_tea_": (1, "high", "milk, as the V4 milk lines"),
    "Milk__semi_skimmed__Iced_coffee_": (1, "high", "milk, as the V4 milk lines"),
    "Milk__semi_skimmed__Milk_as_a_beverage_": (1, "high", "milk, as the V4 milk lines"),
    "Milk__semi_skimmed__Milk_in_cooked_cereal_": (1, "high", "milk, as the V4 milk lines"),
    "Milk__semi_skimmed__Milk_on_cold_cereal_": (1, "high", "milk, as the V4 milk lines"),
    "Milk__semi_skimmed__Milk_on_cooked_cereal_": (1, "high", "milk, as the V4 milk lines"),
    "Semi_skimmed_milk__Decaf_latte__cappuccino_and_mocha_": (3, "low", "as the V4 latte / mocha lines (3, low)"),
    "Semi_skimmed_milk__Latte__cappuccino_and_mocha_": (3, "low", "as the V4 latte / mocha lines (3, low)"),
    "Semi_skimmed_milk__Hot_chocolate_": (3, "low", "as the V4 latte / mocha / hot chocolate lines (3, low)"),
    "Pozole___beef/pork_soup/stew": (1, "low", "traditional home-cooked dish; hominy would be 3 on its own"),
    "Vegetable_pancakes": (1, "low", "home-prepared dish from NOVA 1/2 ingredients"),
    "Vegetable_shortening__Fat_used_in_cooking_": (2, "low", "culinary fat (NOVA 2); hydrogenated shortenings are also listed as NOVA 4 markers"),
    "Yogurt_drink___low_fat_with_fruit__vitalinea_fruit__alpura_light__lala_light_": (4, "medium", "branded sweetened/flavoured dairy drinks"),
    "Yogurt_drink___with_fruit__whole_milk_": (4, "medium", "sweetened/flavoured dairy drinks"),
}
BEVERAGE_WORDS = ("milk", "coffee", "tea", "juice", "drink", "soda", "beer", "wine", "liquor", "water", "latte",
                  "atole", "nectar", "smoothie", "cappuccino", "mocha", "hot_chocolate", "cocoa", "lemonade", "cola",
                  "kombucha", "cider")


def norm(name):
    """Normalise a column name so the 2019 and Nov2022 spellings match (same rule as step 14)."""
    name = re.sub(r"_foodCode_\d+$", "", name)
    name = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]", "", name.lower())


def stem(name):
    """Food name before its context: 'Sugar__Coffee__foodCode_60037' -> 'sugar'."""
    base = re.sub(r"_foodCode_\d+$", "", name)
    return norm(base.split("__")[0])


def header(path):
    """Column names of the gzipped TSV `path`, read from its first line, without the leading #SampleID column."""
    with gzip.open(path, "rt") as fh:
        return fh.readline().rstrip("\n").split("\t")[1:]          # drop #SampleID


def main():
    """Build the all-protocol NOVA key: collect every column of the six Nov2022 grams / kcal protocol files, assign each a NOVA group by rule precedence (step-14
    key, prefix inheritance, food-code inheritance, crosswalk v2, ASSIGNED) and write OUT (CSV) and README with the counts by rule and protocol and the items to
    review. Exits on a column no rule covers or an ASSIGNED entry that matches no column.
    """
    for f in (KEY, CROSSWALK):
        if not os.path.exists(f):
            sys.exit(f"{f} not found - run from scp/reference/nova_classification")
    key = pd.read_csv(KEY, dtype=str)
    key["n"] = key["vioscreen_column"].map(norm)
    key = key.set_index("n")
    cw = pd.read_csv(CROSSWALK, sep="\t", comment="#", dtype=str).set_index("food_code")

    # 1. every column of every protocol file, grams and kcal
    cols = {}
    for p in PROTOCOLS:
        for kind in ("grams", "calories"):
            path = os.path.join(NOV, FILE.format(kind=kind, p=p))
            if not os.path.exists(path):
                sys.exit(f"{path} not found")
            for c in header(path):
                d = cols.setdefault(c, {"protocols": set(), "in_grams": False, "in_kcal": False})
                d["protocols"].add(p)
                d["in_grams" if kind == "grams" else "in_kcal"] = True
    rows = []
    for c, d in cols.items():
        m = re.search(r"_foodCode_(\d+)$", c)
        if not m:
            sys.exit(f"column without food code: {c}")
        rows.append({"column": c, "food_code": m.group(1), "protocols": "+".join(p for p in PROTOCOLS if p in d["protocols"]),
                     "in_grams_table": d["in_grams"], "in_kcal_table": d["in_kcal"], "n": norm(c), "stem": stem(c)})
    df = pd.DataFrame(rows).sort_values("column").reset_index(drop=True)

    # 2. V4 columns -> step-14 key; index the key by food code and by (code, stem) for inheritance
    v4 = df[df["n"].isin(key.index)].copy()
    v4_by_code, v4_by_code_stem = {}, {}
    for _, r in v4.iterrows():
        k = key.loc[r["n"]]
        v4_by_code.setdefault(r["food_code"], []).append((r["column"], k))
        v4_by_code_stem.setdefault((r["food_code"], r["stem"]), []).append((r["column"], k))

    def is_bev_keyword(c):
        """True when the column name `c` contains any BEVERAGE_WORDS keyword (case-insensitive)."""
        low = c.lower()
        return any(w in low for w in BEVERAGE_WORDS)

    out, bev_flagged = [], []
    for _, r in df.iterrows():
        rec = {"column": r["column"], "protocols": r["protocols"], "food_code": r["food_code"],
               "in_grams_table": r["in_grams_table"], "in_kcal_table": r["in_kcal_table"]}
        base = re.sub(r"_foodCode_\d+$", "", r["column"])
        if r["n"] in key.index:
            k = key.loc[r["n"]]
            rec.update(food_item=k["food_item"], nova_group=int(k["nova_group"]), nova_group_sensitivity=int(k["nova_group_sensitivity"]),
                       confidence=k["confidence"], is_beverage=str(k["is_beverage"]).lower() == "true", source="step14-key",
                       inherited_from=key.loc[r["n"], "vioscreen_column"], rationale=k["rationale"])
        elif (r["food_code"], r["stem"]) in v4_by_code_stem:
            col0, k = v4_by_code_stem[(r["food_code"], r["stem"])][0]
            rec.update(food_item=base.replace("_", " ").strip(), nova_group=int(k["nova_group"]), nova_group_sensitivity=int(k["nova_group_sensitivity"]),
                       confidence=k["confidence"], is_beverage=str(k["is_beverage"]).lower() == "true", source="inherit-prefix",
                       inherited_from=col0, rationale=k["rationale"])
        elif r["food_code"] in v4_by_code and len({int(k["nova_group"]) for _, k in v4_by_code[r["food_code"]]}) == 1:
            col0, k = v4_by_code[r["food_code"]][0]
            rec.update(food_item=base.replace("_", " ").strip(), nova_group=int(k["nova_group"]), nova_group_sensitivity=int(k["nova_group_sensitivity"]),
                       confidence=k["confidence"], is_beverage=str(k["is_beverage"]).lower() == "true", source="inherit-code",
                       inherited_from=col0, rationale=k["rationale"])
        elif r["food_code"] in cw.index:
            k = cw.loc[r["food_code"]]
            bev = is_bev_keyword(r["column"])
            rec.update(food_item=k["food_item"], nova_group=int(float(k["NOVA_Group"])), nova_group_sensitivity=int(float(k["NOVA_Group"])),
                       confidence=k["confidence"], is_beverage=bev, source="crosswalk-v2", inherited_from="",
                       rationale=str(k.get("model_rationale", "")))
            if bev:
                bev_flagged.append(r["column"])
        elif base in ASSIGNED:
            g, conf, why = ASSIGNED[base]
            bev = is_bev_keyword(r["column"])
            rec.update(food_item=base.replace("_", " ").strip(), nova_group=g, nova_group_sensitivity=g, confidence=conf,
                       is_beverage=bev, source="assigned-2026-12-13", inherited_from="", rationale=why)
            if bev:
                bev_flagged.append(r["column"])
        else:
            sys.exit(f"no rule covers column {r['column']} - add it to ASSIGNED")
        rec["in_high_confidence_set"] = rec["confidence"] == "high"
        out.append(rec)
    res = pd.DataFrame(out)[["column", "protocols", "food_code", "food_item", "nova_group", "nova_group_sensitivity", "confidence",
                             "in_high_confidence_set", "is_beverage", "source", "inherited_from", "rationale", "in_grams_table", "in_kcal_table"]]
    unused = sorted(set(ASSIGNED) - set(re.sub(r"_foodCode_\d+$", "", c) for c in res["column"]))
    if unused:
        sys.exit(f"ASSIGNED entries that match no column (typo?): {unused}")
    res.to_csv(OUT, index=False)

    # 3. readme
    by_src = res["source"].value_counts()
    by_prot = res.groupby("protocols").size()
    nova_by_src = res.groupby(["source", "nova_group"]).size().unstack(fill_value=0)
    lines = ["# NOVA key for all VioScreen protocols (V4, V5, mexico-V5)", "",
             "Built by `build_nova_all_protocols.py` from `nova_foodgroups.csv` (the step-14 key, V4 column names), "
             "`vioscreen_nova_crosswalk_v2.tsv` (AGP UPF project crosswalk keyed on food code) and the column headers of the six "
             "Nov2022 grams / kcal protocol files. One row per distinct column name; the same food code may appear in several "
             "columns (different consumption contexts). Precedence of rules is in the script docstring.", "",
             f"- columns: {len(res):,}; distinct food codes: {res['food_code'].nunique():,}", "",
             "## Columns by rule", "| source | columns | NOVA 1 | NOVA 2 | NOVA 3 | NOVA 4 |", "|---|---|---|---|---|---|"] + \
            [f"| {s} | {by_src[s]:,} | " + " | ".join(str(nova_by_src.loc[s].get(g, 0)) for g in (1, 2, 3, 4)) + " |" for s in by_src.index] + [
             "", "## Columns by protocol presence", "| protocols | columns |", "|---|---|"] + \
            [f"| {p} | {n:,} |" for p, n in by_prot.items()] + [
             "", "## Assigned here (review these)", "| column | NOVA | confidence | beverage | rationale |", "|---|---|---|---|---|"] + \
            [f"| {r.column} | {r.nova_group} | {r.confidence} | {r.is_beverage} | {r.rationale} |"
             for r in res[res["source"] == "assigned-2026-12-13"].itertuples()] + [
             "", "## Beverage flag set by the keyword rule (crosswalk and assigned items only)", ""] + \
            [f"- {c}" for c in bev_flagged] + [
             "", "## Crosswalk items of low confidence (not reviewed here)", "| column | NOVA | rationale |", "|---|---|---|"] + \
            [f"| {r.column} | {r.nova_group} | {r.rationale} |"
             for r in res[(res["source"] == "crosswalk-v2") & (res["confidence"] == "low")].itertuples()]
    with open(README, "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"columns={len(res)} codes={res['food_code'].nunique()} " + " ".join(f"{s}={n}" for s, n in by_src.items()))
    print(f"wrote {OUT}, {README}")


if __name__ == "__main__":
    main()
