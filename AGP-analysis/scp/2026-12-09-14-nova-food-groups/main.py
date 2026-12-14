#!/usr/bin/env python3
"""
Step 14: NOVA food-processing groups and the ultra-processed-food (UPF) share, for FFQ respondents.

For every cohort participant with a VioScreen FFQ (has_ffq, step 8), the reported intake of each
of the 259 VioScreen food groups is assigned to a NOVA group using
    ../reference/nova_classification/nova_foodgroups.csv      (see nova_readme.md there)
and summed: grams/day per NOVA group from vioscreen_foods_consumed_grams_per_day.tsv and, where
available, kcal/day per NOVA group from the Nov2022 V4 calories-per-day table. The UPF share is
NOVA-4 intake as a percentage of total intake. % energy is the standard UPF measure (Martinez
Steele et al.); % grams is also given because kcal are missing for about a quarter of respondents.

Three variants of every share, as the reference file prescribes:
    primary        nova_group
    sensitivity    nova_group_sensitivity (yogurt, nuts/peanut butter, other cheese, burritos, flour
                   tortillas moved to their alternative group)
    highconf       only the 166 high-confidence items, excluded from numerator and denominator
Non-FFQ participants keep blank values in every new column. No rows are removed.

Columns added (all blank for non-FFQ participants)
    nova1_g_day .. nova4_g_day, total_g_day            grams/day by NOVA group (primary)
    nova1_pct_grams .. nova4_pct_grams                 % of total grams in each NOVA group (sum to 100)
    upf_pct_grams (= nova4_pct_grams), upf_pct_grams_sensitivity, upf_pct_grams_highconf,
    upf_pct_grams_excl_beverages
    has_kcal                                           true if the participant is in the kcal table
    nova1_kcal_day .. nova4_kcal_day, total_kcal_day   kcal/day by NOVA group (primary)
    nova1_pct_energy .. nova4_pct_energy               % of total energy in each NOVA group (sum to 100)
    upf_pct_energy (= nova4_pct_energy), upf_pct_energy_sensitivity, upf_pct_energy_highconf

Inputs   ../../metadata/2026-12-09-13-ordinal-scales/agp_metadata_cohort_coded.tsv.gz
         ../../metadata/raw/2026-12-09-vioscreen/vioscreen_foods_consumed_grams_per_day.tsv
         ../../metadata/raw/2026-12-09-vioscreen/Nov2022/barcode_indexed_vs_formatted_pivot_foodsconsumed_calories_per_day_protocol-V4.tsv.gz
         ../reference/nova_classification/nova_foodgroups.csv
Outputs  ../../metadata/<step>/agp_metadata_cohort_nova.tsv.gz       <step> = this script's folder name
         ../../metadata/<step>/nova_food_contributions.csv           per food group: mean g/day, kcal/day, NOVA group
         ../../metadata/<step>/nova_foodgroups.csv, nova_readme.md    copy of the key applied
         ../../metadata/<step>/{variable_codebook.md, variable_codebook.csv, report.md}
Run      cd AGP-analysis/scp/2026-12-09-14-nova-food-groups && python3 main.py
"""

import csv
import gzip
import os
import re
import shutil
import sys
import unicodedata

import pandas as pd

STEP = os.path.basename(os.getcwd())
INPUT = "../../metadata/2026-12-09-13-ordinal-scales/agp_metadata_cohort_coded.tsv.gz"
VIO_DIR = "../../metadata/raw/2026-12-09-vioscreen"
GRAMS = os.path.join(VIO_DIR, "vioscreen_foods_consumed_grams_per_day.tsv")
KCAL = os.path.join(VIO_DIR, "Nov2022", "barcode_indexed_vs_formatted_pivot_foodsconsumed_calories_per_day_protocol-V4.tsv.gz")
NOVA_DIR = "../reference/nova_classification"
NOVA = os.path.join(NOVA_DIR, "nova_foodgroups.csv")
OUT_DIR = f"../../metadata/{STEP}"

# shared codebook writer lives in scp/lib; the relative path only resolves from inside scp/<step>
sys.path.insert(0, "../lib")
try:
    from codebook.main import write_variable_codebook
except ModuleNotFoundError:
    sys.exit(f"../lib/codebook/main.py not found - run this from inside scp/{STEP}")


def check_inputs():
    """Stop early, with a plain message, if any input is missing."""
    for path, what in [(INPUT, "run step 13 first"), (GRAMS, "VioScreen grams table (metadata/raw/2026-12-09-vioscreen)"),
                       (KCAL, "Nov2022 V4 kcal table (same folder, Nov2022/)"), (NOVA, "NOVA key in scp/reference/nova_classification")]:
        if not os.path.exists(path):
            sys.exit(f"{path} not found - {what}; run this from scp/{STEP}")


def read_text_table(path):
    """Read a gzipped TSV written by an earlier step, every column as text ("" = missing)."""
    with gzip.open(path, "rt") as fh:
        return pd.read_csv(fh, sep="\t", dtype=str, na_filter=False, quoting=csv.QUOTE_NONE, low_memory=False)


def norm(name):
    """Normalise a food-group column name so the 2019 and Nov2022 spellings match.

    Drops the Nov2022 "_foodCode_NNNNN" suffix, lowercases, and keeps letters and digits only
    ("White_or_rosé_wine" and "White_or_rose_wine" both become "whiteorrosewine"; accents are
    stripped).
    """
    name = re.sub(r"_foodCode_\d+$", "", name)
    name = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()   # rosé -> rose
    return re.sub(r"[^a-z0-9]", "", name.lower())


def read_intake(path, key_col, food_cols):
    """Read an intake table (grams or kcal per day), numeric, indexed by sample ID.

    Columns are renamed to the VioScreen column names of the NOVA key via norm(); columns the
    key does not know are dropped and returned so the report can list them.
    """
    sep = "\t"
    df = pd.read_csv(path, sep=sep, dtype=str, na_filter=False, low_memory=False)
    df = df.set_index(key_col)
    by_norm = {norm(c): c for c in food_cols}
    rename, unknown = {}, []
    for c in df.columns:
        if c == "survey_id":
            continue
        (rename.__setitem__(c, by_norm[norm(c)]) if norm(c) in by_norm else unknown.append(c))
    df = df[list(rename)].rename(columns=rename).apply(pd.to_numeric, errors="coerce").fillna(0.0)
    df.index = df.index.str.strip()
    return df, unknown


def shares(intake, key, group_col, only=None):
    """Per-sample intake by NOVA group and the NOVA-4 share.

    intake    samples x food columns (grams or kcal per day)
    key       the NOVA key (indexed by vioscreen_column)
    group_col which assignment to use: nova_group or nova_group_sensitivity
    only      optional list of food columns to restrict to (high-confidence set, non-beverages)
    Returns a DataFrame with g1..g4, total, pct4 (NaN where total is 0).
    """
    cols = [c for c in intake.columns if c in key.index]
    if only is not None:
        cols = [c for c in cols if c in only]
    out = pd.DataFrame(index=intake.index)
    for g in (1, 2, 3, 4):
        members = [c for c in cols if key.loc[c, group_col] == g]
        out[f"g{g}"] = intake[members].sum(axis=1)
    out["total"] = out[["g1", "g2", "g3", "g4"]].sum(axis=1)
    for g in (1, 2, 3, 4):                                  # % of total in each NOVA group
        out[f"pct{g}"] = (100 * out[f"g{g}"] / out["total"]).where(out["total"] > 0)
    return out


def fmt(series, nd=1):
    """Numeric series -> text with nd decimals, blank where missing."""
    return series.round(nd).astype(str).replace({"nan": "", "<NA>": ""})


def main():
    """Compute NOVA intake and UPF shares for FFQ respondents; write table, contributions, report.

    Steps
    1. Read the step-13 cohort table and the NOVA key.
    2. Read grams/day (2019 table, keyed by #SampleID = sample_name) and kcal/day (Nov2022 V4,
       same IDs), mapping their columns onto the key's column names.
    3. For FFQ respondents in the cohort, compute intake by NOVA group and the NOVA-4 share:
       primary, sensitivity, high-confidence-only; grams and kcal; grams also excluding beverages.
    4. Attach the results to the cohort table (blank for non-FFQ rows), write it with the codebook.
    5. Write nova_food_contributions.csv (per food group: NOVA group, mean g/day and kcal/day
       among FFQ respondents, share of all NOVA-4 kcal) and report.md (coverage, distribution of
       the UPF share under each variant, top NOVA-4 contributors, unmapped columns).
    """
    check_inputs()

    # 1. cohort and key
    table = read_text_table(INPUT)
    key = pd.read_csv(NOVA, dtype={"vioscreen_column": str}).set_index("vioscreen_column")
    key["nova_group"] = key["nova_group"].astype(int)
    key["nova_group_sensitivity"] = key["nova_group_sensitivity"].astype(int)
    highconf = list(key.index[key["in_high_confidence_set"].astype(str).str.lower() == "true"])
    non_bev = list(key.index[key["is_beverage"].astype(str).str.lower() != "true"])

    # 2. intake tables
    grams, unknown_g = read_intake(GRAMS, "#SampleID", list(key.index))
    kcal, unknown_k = read_intake(KCAL, "#SampleID", list(key.index))

    # 3. shares for the cohort's FFQ respondents
    ffq = table["has_ffq"] == "true"
    ids = table.loc[ffq, "sample_name"]
    in_g, in_k = ids.isin(grams.index), ids.isin(kcal.index)
    G = grams.reindex(ids[in_g])
    K = kcal.reindex(ids[in_k])
    g_prim = shares(G, key, "nova_group"); g_sens = shares(G, key, "nova_group_sensitivity")
    g_high = shares(G, key, "nova_group", only=highconf); g_nobev = shares(G, key, "nova_group", only=non_bev)
    k_prim = shares(K, key, "nova_group"); k_sens = shares(K, key, "nova_group_sensitivity")
    k_high = shares(K, key, "nova_group", only=highconf)

    # 4. attach (by sample_name), blank elsewhere
    sn = table.set_index("sample_name")
    def put(col, series, nd=1):
        """Add column col to the outer table: series (indexed by sample_name) mapped onto every row, formatted
        with nd decimals, blank where the sample has no value."""
        table[col] = fmt(pd.Series(table["sample_name"].map(series).values, index=table.index), nd)
    for g in (1, 2, 3, 4):
        put(f"nova{g}_g_day", g_prim[f"g{g}"])
    put("total_g_day", g_prim["total"])
    for g in (1, 2, 3, 4):
        put(f"nova{g}_pct_grams", g_prim[f"pct{g}"])
    put("upf_pct_grams", g_prim["pct4"]); put("upf_pct_grams_sensitivity", g_sens["pct4"])
    put("upf_pct_grams_highconf", g_high["pct4"]); put("upf_pct_grams_excl_beverages", g_nobev["pct4"])
    table["has_kcal"] = table["sample_name"].isin(kcal.index).where(ffq, False).map({True: "true", False: "false"})
    table.loc[~ffq, "has_kcal"] = ""
    for g in (1, 2, 3, 4):
        put(f"nova{g}_kcal_day", k_prim[f"g{g}"], 0)
    put("total_kcal_day", k_prim["total"], 0)
    for g in (1, 2, 3, 4):
        put(f"nova{g}_pct_energy", k_prim[f"pct{g}"])
    put("upf_pct_energy", k_prim["pct4"]); put("upf_pct_energy_sensitivity", k_sens["pct4"])
    put("upf_pct_energy_highconf", k_high["pct4"])

    os.makedirs(OUT_DIR, exist_ok=True)
    out_path = os.path.join(OUT_DIR, "agp_metadata_cohort_nova.tsv.gz")
    with gzip.open(out_path, "wt", newline="") as fh:
        table.to_csv(fh, sep="\t", index=False)
    for f in ("nova_foodgroups.csv", "nova_readme.md"):
        if os.path.exists(os.path.join(NOVA_DIR, f)):
            shutil.copy(os.path.join(NOVA_DIR, f), os.path.join(OUT_DIR, f))
    n_populated, n_empty = write_variable_codebook(
        table, os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
        title="AGP metadata codebook - adult cohort with NOVA / UPF variables",
        subset=ffq, subset_label="FFQ respondents")

    # 5. contributions and report
    contrib = pd.DataFrame({"nova_group": key["nova_group"], "confidence": key["confidence"],
                            "mean_g_day": G.mean().reindex(key.index), "mean_kcal_day": K.mean().reindex(key.index)})
    k4_total = contrib.loc[contrib["nova_group"] == 4, "mean_kcal_day"].sum()
    contrib["pct_of_nova4_kcal"] = (100 * contrib["mean_kcal_day"] / k4_total).where(contrib["nova_group"] == 4)
    contrib = contrib.sort_values(["nova_group", "mean_kcal_day"], ascending=[True, False]).round(2)
    contrib.to_csv(os.path.join(OUT_DIR, "nova_food_contributions.csv"), index_label="vioscreen_column")

    def dist(s):
        """One markdown table row (n, mean, p10, p25, p50, p75, p90) describing the non-missing values of s."""
        q = s.dropna().describe(percentiles=[0.1, 0.25, 0.5, 0.75, 0.9])
        return f"| {int(q['count']):,} | {q['mean']:.1f} | {q['10%']:.1f} | {q['25%']:.1f} | {q['50%']:.1f} | {q['75%']:.1f} | {q['90%']:.1f} |"
    top4 = contrib[contrib["nova_group"] == 4].head(12)
    lines = ["# Step 14 - NOVA food groups and UPF share", "",
             f"Rows: {len(table):,} (no rows removed); values computed for FFQ respondents only.", "",
             "## Coverage", "| | participants |", "|---|---|",
             f"| FFQ respondents in the cohort | {int(ffq.sum()):,} |",
             f"| with grams/day (2019 table) | {int(in_g.sum()):,} |",
             f"| with kcal/day (Nov2022 V4 table) | {int(in_k.sum()):,} |",
             f"| food columns mapped: grams {grams.shape[1]} / kcal {kcal.shape[1]} of {len(key)} in the key | |",
             f"| intake columns not in the key: grams {len(unknown_g)}, kcal {len(unknown_k)} | {', '.join((unknown_g + unknown_k)[:6])} |", "",
             "## UPF share (NOVA-4 as % of total) - distribution among respondents",
             "| measure | n | mean | p10 | p25 | median | p75 | p90 |", "|---|---|---|---|---|---|---|---|",
             "| % energy, primary " + dist(k_prim["pct4"]),
             "| % energy, sensitivity " + dist(k_sens["pct4"]),
             "| % energy, high-confidence items only " + dist(k_high["pct4"]),
             "| % grams, primary " + dist(g_prim["pct4"]),
             "| % grams, sensitivity " + dist(g_sens["pct4"]),
             "| % grams, high-confidence items only " + dist(g_high["pct4"]),
             "| % grams, excluding beverages " + dist(g_nobev["pct4"]), "",
             "## Intake by NOVA group (means among respondents, primary assignment)",
             "| NOVA | g/day | % of grams | kcal/day | % of energy |", "|---|---|---|---|---|"] + \
            [f"| {g} | {g_prim[f'g{g}'].mean():,.0f} | {g_prim[f'pct{g}'].mean():.1f} | {k_prim[f'g{g}'].mean():,.0f} | {k_prim[f'pct{g}'].mean():.1f} |" for g in (1, 2, 3, 4)] + [
             "", "## Largest NOVA-4 contributors (mean kcal/day, share of all NOVA-4 kcal)",
             "| food group | kcal/day | % of NOVA-4 kcal | confidence |", "|---|---|---|---|"] + \
            [f"| {key.loc[i, 'food_item']} | {r.mean_kcal_day:.0f} | {r.pct_of_nova4_kcal:.1f} | {r.confidence} |" for i, r in top4.iterrows()] + [
             "", f"- variables with data: {n_populated:,}; empty: {n_empty:,}", "",
             "## Outputs"] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
                              ("agp_metadata_cohort_nova.tsv.gz", "nova_food_contributions.csv", "nova_foodgroups.csv", "variable_codebook.md", "variable_codebook.csv")]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")

    print(f"rows={len(table)} ffq={int(ffq.sum())} with_grams={int(in_g.sum())} with_kcal={int(in_k.sum())} "
          f"median_upf_pct_energy={k_prim['pct4'].median():.1f} median_upf_pct_grams={g_prim['pct4'].median():.1f}")
    print(f"report: {os.path.join(OUT_DIR, 'report.md')}")


if __name__ == "__main__":
    main()
