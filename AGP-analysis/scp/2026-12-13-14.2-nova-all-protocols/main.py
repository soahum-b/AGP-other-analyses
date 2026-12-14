#!/usr/bin/env python3
"""
Step 14.2: NOVA food-processing groups and the ultra-processed-food (UPF) share for every FFQ
respondent, from the Nov2022 VioScreen export (protocols V4, V5 and mexico-V5).

Supersedes step 14, which scored only the V4 instrument (2019 grams table + Nov2022 V4 kcal table)
and therefore left every V5 / mexico-V5 respondent linked by step 8.2 without a UPF value. Same
quantities, same variable names, same three variants (primary / sensitivity / high-confidence), so
later steps need no change; the key is now
    ../reference/nova_classification/nova_all_protocols.csv     one row per Nov2022 column name
(built by build_nova_all_protocols.py from the step-14 key, the AGP UPF project's food-code
crosswalk and 45 assignments made on 2026-12-13; see nova_all_protocols_readme.md).

Respondents are the rows with ffq_nov2022 = true (step 8.2): present in the grams AND kcal table of
their protocol. Grams and kcal come from the same protocol file pair, so has_kcal = has_grams here.
Intake columns absent from the key stop the script (the key is built from these very headers).

IMPORTANT for later steps: V5 reports a higher UPF share than V4 for the same shared foods (the
crosswalk notes a ~9 point gap that is not explained by item coverage), so UPF is not comparable
across protocols. Quartiles and any rank-based grouping are cut WITHIN ffq_protocol from step 25
onward, and ffq_protocol is a stratification variable in every test.

Columns added (blank for non-respondents) - as step 14, plus upf_pct_energy_excl_beverages:
    nova1_g_day .. nova4_g_day, total_g_day, nova1_pct_grams .. nova4_pct_grams,
    upf_pct_grams, upf_pct_grams_sensitivity, upf_pct_grams_highconf, upf_pct_grams_excl_beverages,
    has_kcal, nova1_kcal_day .. nova4_kcal_day, total_kcal_day, nova1_pct_energy .. nova4_pct_energy,
    upf_pct_energy, upf_pct_energy_sensitivity, upf_pct_energy_highconf, upf_pct_energy_excl_beverages

Inputs   ../../metadata/2026-12-09-13-ordinal-scales/agp_metadata_cohort_coded.tsv.gz
         ../../metadata/raw/2026-12-09-vioscreen/Nov2022/barcode_indexed_vs_formatted_pivot_foodsconsumed_{grams,calories}_per_day_protocol-{V4,V5,mexico-V5}.tsv.gz
         ../reference/nova_classification/nova_all_protocols.csv (+ readme)
         ../../metadata/2026-12-09-14-nova-food-groups/agp_metadata_cohort_nova.tsv.gz   (optional: comparison with step 14)
Outputs  ../../metadata/<step>/agp_metadata_cohort_nova.tsv.gz
         ../../metadata/<step>/nova_food_contributions.csv       per column: protocol(s), NOVA group, mean g/day, kcal/day, share of NOVA-4 kcal
         ../../metadata/<step>/upf_by_protocol.csv               distribution of every UPF measure within each protocol
         ../../metadata/<step>/nova_all_protocols.csv, nova_all_protocols_readme.md   copy of the key applied
         ../../metadata/<step>/{variable_codebook.md, variable_codebook.csv, report.md}
Run      cd AGP-analysis/scp/2026-12-13-14.2-nova-all-protocols && python3 main.py
"""

import csv
import gzip
import os
import shutil
import sys

import numpy as np
import pandas as pd

STEP = os.path.basename(os.getcwd())
INPUT = "../../metadata/2026-12-09-13-ordinal-scales/agp_metadata_cohort_coded.tsv.gz"
NOV = "../../metadata/raw/2026-12-09-vioscreen/Nov2022"
PROTOCOLS = ("V4", "V5", "mexico-V5")
FILE = "barcode_indexed_vs_formatted_pivot_foodsconsumed_{kind}_per_day_protocol-{p}.tsv.gz"
NOVA_DIR = "../reference/nova_classification"
KEY = os.path.join(NOVA_DIR, "nova_all_protocols.csv")
STEP14 = "../../metadata/2026-12-09-14-nova-food-groups/agp_metadata_cohort_nova.tsv.gz"
OUT_DIR = f"../../metadata/{STEP}"

sys.path.insert(0, "../lib")
try:
    from codebook.main import write_variable_codebook
except ModuleNotFoundError:
    sys.exit(f"../lib/codebook/main.py not found - run this from inside scp/{STEP}")


def check_inputs():
    """Exit with a message if the step-13 table, the all-protocols NOVA key or any Nov2022 grams/calories protocol
    file is missing."""
    paths = [INPUT, KEY] + [os.path.join(NOV, FILE.format(kind=k, p=p)) for p in PROTOCOLS for k in ("grams", "calories")]
    for path in paths:
        if not os.path.exists(path):
            sys.exit(f"{path} not found - run steps 8.2-13 and build_nova_all_protocols.py first; run this from scp/{STEP}")


def read_text_table(path):
    """Read a gzipped TSV written by an earlier step, every column as text ("" = missing)."""
    with gzip.open(path, "rt") as fh:
        return pd.read_csv(fh, sep="\t", dtype=str, na_filter=False, quoting=csv.QUOTE_NONE, low_memory=False)


def read_intake(path, key_cols):
    """Intake table (grams or kcal per day), numeric, indexed by sample ID; every column must be in the key."""
    df = pd.read_csv(path, sep="\t", dtype=str, na_filter=False, low_memory=False).set_index("#SampleID")
    df.index = df.index.str.strip()
    unknown = [c for c in df.columns if c not in key_cols]
    if unknown:
        sys.exit(f"{os.path.basename(path)}: {len(unknown)} columns not in the key (rebuild it): {unknown[:5]}")
    return df.apply(pd.to_numeric, errors="coerce").fillna(0.0)


def shares(intake, key, group_col, only=None):
    """Per-sample intake by NOVA group (g1..g4, total) and the share of each group (pct1..pct4)."""
    cols = [c for c in intake.columns if c in key.index]
    if only is not None:
        cols = [c for c in cols if c in only]
    out = pd.DataFrame(index=intake.index)
    for g in (1, 2, 3, 4):
        members = [c for c in cols if key.loc[c, group_col] == g]
        out[f"g{g}"] = intake[members].sum(axis=1)
    out["total"] = out[["g1", "g2", "g3", "g4"]].sum(axis=1)
    for g in (1, 2, 3, 4):
        out[f"pct{g}"] = (100 * out[f"g{g}"] / out["total"]).where(out["total"] > 0)
    return out


def fmt(series, nd=1):
    """Numeric series -> text with nd decimals, blank where missing."""
    return series.round(nd).astype(str).replace({"nan": "", "<NA>": ""})


def dist_row(s):
    """One markdown table row (n, mean, p10, p25, p50, p75, p90) of the non-missing values of s; an empty row when
    there are none."""
    q = s.dropna().describe(percentiles=[0.1, 0.25, 0.5, 0.75, 0.9])
    if q["count"] == 0:
        return "| 0 | | | | | | |"
    return f"| {int(q['count']):,} | {q['mean']:.1f} | {q['10%']:.1f} | {q['25%']:.1f} | {q['50%']:.1f} | {q['75%']:.1f} | {q['90%']:.1f} |"


def main():
    """Score every ffq_nov2022 respondent with the all-protocols key (grams and kcal; primary / sensitivity /
    high-confidence / excl. beverages); write agp_metadata_cohort_nova.tsv.gz, nova_food_contributions.csv,
    upf_by_protocol.csv, a key copy, the variable codebook and report.md to OUT_DIR. No rows are removed."""
    check_inputs()
    table = read_text_table(INPUT)
    key = pd.read_csv(KEY, dtype={"food_code": str}).set_index("column")
    key["nova_group"] = key["nova_group"].astype(int)
    key["nova_group_sensitivity"] = key["nova_group_sensitivity"].astype(int)
    highconf = set(key.index[key["in_high_confidence_set"].astype(str).str.lower() == "true"])
    non_bev = set(key.index[key["is_beverage"].astype(str).str.lower() != "true"])

    resp = table["ffq_nov2022"].str.lower() == "true"
    ffq_any = table["has_ffq"].str.lower() == "true"
    prot = table["ffq_protocol"]

    # per protocol: read, restrict to the cohort's respondents, then stack (sample sets are disjoint)
    G, K, per_prot_n = [], [], {}
    for p in PROTOCOLS:
        ids = table.loc[resp & (prot == p), "sample_name"]
        g = read_intake(os.path.join(NOV, FILE.format(kind="grams", p=p)), set(key.index))
        k = read_intake(os.path.join(NOV, FILE.format(kind="calories", p=p)), set(key.index))
        missing = set(ids) - (set(g.index) & set(k.index))
        if missing:
            sys.exit(f"{len(missing)} respondents flagged {p} by step 8.2 are not in both {p} tables")
        per_prot_n[p] = len(ids)
        G.append(g.reindex(ids)); K.append(k.reindex(ids))
    G = pd.concat(G).fillna(0.0); K = pd.concat(K).fillna(0.0)      # columns of other protocols -> 0 (food not asked)

    g_prim = shares(G, key, "nova_group"); g_sens = shares(G, key, "nova_group_sensitivity")
    g_high = shares(G, key, "nova_group", only=highconf); g_nobev = shares(G, key, "nova_group", only=non_bev)
    k_prim = shares(K, key, "nova_group"); k_sens = shares(K, key, "nova_group_sensitivity")
    k_high = shares(K, key, "nova_group", only=highconf); k_nobev = shares(K, key, "nova_group", only=non_bev)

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
    table["has_kcal"] = np.where(ffq_any, np.where(resp, "true", "false"), "")
    for g in (1, 2, 3, 4):
        put(f"nova{g}_kcal_day", k_prim[f"g{g}"], 0)
    put("total_kcal_day", k_prim["total"], 0)
    for g in (1, 2, 3, 4):
        put(f"nova{g}_pct_energy", k_prim[f"pct{g}"])
    put("upf_pct_energy", k_prim["pct4"]); put("upf_pct_energy_sensitivity", k_sens["pct4"])
    put("upf_pct_energy_highconf", k_high["pct4"]); put("upf_pct_energy_excl_beverages", k_nobev["pct4"])

    os.makedirs(OUT_DIR, exist_ok=True)
    out_path = os.path.join(OUT_DIR, "agp_metadata_cohort_nova.tsv.gz")
    with gzip.open(out_path, "wt", newline="") as fh:
        table.to_csv(fh, sep="\t", index=False)
    for f in ("nova_all_protocols.csv", "nova_all_protocols_readme.md"):
        if os.path.exists(os.path.join(NOVA_DIR, f)):
            shutil.copy(os.path.join(NOVA_DIR, f), os.path.join(OUT_DIR, f))
    n_populated, n_empty = write_variable_codebook(
        table, os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
        title="AGP metadata codebook - cohort with NOVA / UPF variables (all VioScreen protocols)",
        subset=resp, subset_label="FFQ respondents with Nov2022 intake")

    # contributions
    contrib = pd.DataFrame({"protocols": key["protocols"], "nova_group": key["nova_group"], "confidence": key["confidence"],
                            "source": key["source"], "mean_g_day": G.mean().reindex(key.index), "mean_kcal_day": K.mean().reindex(key.index)})
    k4_total = contrib.loc[contrib["nova_group"] == 4, "mean_kcal_day"].sum()
    contrib["pct_of_nova4_kcal"] = (100 * contrib["mean_kcal_day"] / k4_total).where(contrib["nova_group"] == 4)
    contrib = contrib.sort_values(["nova_group", "mean_kcal_day"], ascending=[True, False]).round(3)
    contrib.to_csv(os.path.join(OUT_DIR, "nova_food_contributions.csv"), index_label="column")

    # UPF by protocol
    measures = {"upf_pct_energy": k_prim["pct4"], "upf_pct_energy_sensitivity": k_sens["pct4"], "upf_pct_energy_highconf": k_high["pct4"],
                "upf_pct_energy_excl_beverages": k_nobev["pct4"], "upf_pct_grams": g_prim["pct4"], "upf_pct_grams_sensitivity": g_sens["pct4"],
                "upf_pct_grams_highconf": g_high["pct4"], "upf_pct_grams_excl_beverages": g_nobev["pct4"]}
    prot_of = table.set_index("sample_name")["ffq_protocol"]
    rows = []
    for m, s in measures.items():
        for p in PROTOCOLS + ("all",):
            v = s if p == "all" else s[prot_of.reindex(s.index) == p]
            q = v.dropna().describe(percentiles=[0.1, 0.25, 0.5, 0.75, 0.9])
            rows.append({"measure": m, "protocol": p, "n": int(q["count"]),
                         **{k: (round(float(q[k]), 2) if q["count"] else float("nan")) for k in ("mean", "10%", "25%", "50%", "75%", "90%")}})
    byprot = pd.DataFrame(rows)
    byprot.to_csv(os.path.join(OUT_DIR, "upf_by_protocol.csv"), index=False)

    # comparison with step 14 (V4 respondents scored by both), when step 14 was run in this tree
    cmp_lines = []
    if os.path.exists(STEP14):
        s14 = read_text_table(STEP14).set_index("sample_name")
        both = [s for s in k_prim.index if s in s14.index and s14.loc[s, "upf_pct_energy"] != ""]
        if both:
            a = k_prim.loc[both, "pct4"]; b = pd.to_numeric(s14.loc[both, "upf_pct_energy"], errors="coerce")
            ag = g_prim.loc[both, "pct4"]; bg = pd.to_numeric(s14.loc[both, "upf_pct_grams"], errors="coerce")
            cmp_lines = ["", "## Comparison with step 14 on respondents scored by both",
                         f"- respondents: {len(both):,}; UPF % energy: Spearman rho = {a.corr(b, method='spearman'):.4f}, "
                         f"median |difference| = {(a - b).abs().median():.2f} points, max = {(a - b).abs().max():.2f}",
                         f"- UPF % grams (step 14 used the 2019 grams table, this step the Nov2022 V4 table): Spearman rho = "
                         f"{ag.corr(bg, method='spearman'):.4f}, median |difference| = {(ag - bg).abs().median():.2f} points, max = {(ag - bg).abs().max():.2f}"]

    med = byprot[byprot["measure"] == "upf_pct_energy"].set_index("protocol")
    top4 = contrib[contrib["nova_group"] == 4].head(12)
    lines = ["# Step 14.2 - NOVA food groups and UPF share, all VioScreen protocols", "",
             f"Rows: {len(table):,} (no rows removed); values computed for respondents with Nov2022 intake (ffq_nov2022). "
             "Supersedes step 14 (V4 only).", "",
             "## Coverage", "| | participants |", "|---|---|",
             f"| FFQ-linked (has_ffq, step 8.2) | {int(ffq_any.sum()):,} |",
             f"| with Nov2022 grams + kcal (scored here) | {int(resp.sum()):,} |"] + \
            [f"| of which protocol {p} | {n:,} |" for p, n in per_prot_n.items()] + [
             f"| FFQ-linked without Nov2022 intake (UPF blank) | {int((ffq_any & ~resp).sum()):,} |",
             f"| respondents whose total kcal is 0 (UPF blank) | {int((k_prim['total'] <= 0).sum()):,} |",
             f"| key columns | {len(key)} |", "",
             "## UPF % energy (primary) - median by protocol",
             "| protocol | n | median |", "|---|---|---|"] + \
            [f"| {p} | {int(med.loc[p, 'n']):,} | {med.loc[p, '50%']:.1f} |" for p in PROTOCOLS + ("all",)] + [
             "", "UPF is not comparable across protocols (instrument effect, see docstring): rank-based groups are formed within protocol downstream.", "",
             "## UPF share (NOVA-4 as % of total) - distribution among all scored respondents",
             "| measure | n | mean | p10 | p25 | median | p75 | p90 |", "|---|---|---|---|---|---|---|---|"] + \
            [f"| {m} " + dist_row(s) for m, s in measures.items()] + [
             "", "## Intake by NOVA group (means among respondents, primary assignment)",
             "| NOVA | g/day | % of grams | kcal/day | % of energy |", "|---|---|---|---|---|"] + \
            [f"| {g} | {g_prim[f'g{g}'].mean():,.0f} | {g_prim[f'pct{g}'].mean():.1f} | {k_prim[f'g{g}'].mean():,.0f} | {k_prim[f'pct{g}'].mean():.1f} |" for g in (1, 2, 3, 4)] + [
             "", "## Largest NOVA-4 contributors (mean kcal/day over all scored respondents, share of all NOVA-4 kcal)",
             "| column | protocols | kcal/day | % of NOVA-4 kcal | confidence | source |", "|---|---|---|---|---|---|"] + \
            [f"| {i} | {r.protocols} | {r.mean_kcal_day:.0f} | {r.pct_of_nova4_kcal:.1f} | {r.confidence} | {r.source} |" for i, r in top4.iterrows()] + \
            cmp_lines + [
             "", f"- variables with data: {n_populated:,}; empty: {n_empty:,}", "",
             "## Outputs"] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
                              ("agp_metadata_cohort_nova.tsv.gz", "nova_food_contributions.csv", "upf_by_protocol.csv", "nova_all_protocols.csv",
                               "variable_codebook.md", "variable_codebook.csv")]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"rows={len(table)} ffq={int(ffq_any.sum())} scored={int(resp.sum())} by_protocol={per_prot_n} "
          f"median_upf_pct_energy={k_prim['pct4'].median():.1f} by_protocol_median={med['50%'].round(1).to_dict()}")
    print(f"report: {os.path.join(OUT_DIR, 'report.md')}")


if __name__ == "__main__":
    main()
