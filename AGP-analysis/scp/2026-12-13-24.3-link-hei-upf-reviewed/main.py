#!/usr/bin/env python3
"""
Step 24.3: HEI-2010 scores for every FFQ respondent (as step 24.2) PLUS the reviewed-key UPF values of step 14.3.

Identical to step 24.2 except for one addition: before the HEI join, every NOVA / UPF column that step 14.2
wrote into the cohort table (carried through steps 15-20) is replaced by the step-14.3 value of the same
sample (reviewed key v3; only mexico-V5 respondents differ). The replaced columns are those step 14.2's
codebook lists: nova1-4_g_day, total_g_day, nova1-4_pct_grams, upf_pct_grams{,_sensitivity,_highconf,
_excl_beverages}, has_kcal, nova1-4_kcal_day, total_kcal_day, nova1-4_pct_energy, upf_pct_energy{,_sensitivity,
_highconf,_excl_beverages}. Output filenames are those of 24.2, in this step's own metadata folder; steps 25-29
read this folder when AGP_HEI_STEP=2026-12-13-24.3-link-hei-upf-reviewed is exported (default: 24.2).
The report lists, per protocol, how many respondents' upf_pct_energy changed and the Spearman rho of HEI
with the reviewed UPF.

Step 24.2's description follows.

Supersedes step 24, which joined `vioscreen_scores.tsv` through the step-8 survey_id and therefore
reached only the first-generation (V4) kits. The Nov2022 export carries the same twelve HEI-2010
components and the total for all three protocols, keyed by sample ID:
    metadata/raw/2026-12-09-vioscreen/Nov2022/barcode_indexed_vs_formatted_pivot_dietaryscore_Hei2010.tsv.gz
Source per respondent (column hei_source):
    nov2022        the sample is in the Nov2022 HEI table (primary source, all protocols)
    2019-scores    not in Nov2022, but its step-8 survey_id is in vioscreen_scores.tsv (first-generation kits only)
    (blank)        no HEI
For respondents in both, the report gives the difference between the two totals: the Nov2022 export is a
re-processing of the same questionnaires with an updated food database, so values differ by fractions of a point. Column names and formats are those of step 24 (hei_total, hei_<component>, hei_quartile);
one column is added, hei_quartile_within_protocol (quartiles cut within ffq_protocol, for use next to
the within-protocol UPF quartiles of step 25 onward). hei_quartile itself stays cut over all respondents:
the HEI is an absolute 0-100 scale, unlike the UPF share whose level depends on the instrument.

Input metadata: the step-20 table (cohort + alpha diversity) when step 20 was run in this tree,
otherwise the step-17 table (same samples, no alpha-diversity columns) - the sensitivity branches do
not run the rarefaction / core-diversity steps. The report names the one used.

Inputs   ../../metadata/2026-12-10-20-core-diversity/agp_metadata_cohort_diversity.tsv.gz   (or step 17's agp_metadata_cohort_depth.tsv.gz)
         ../../metadata/2026-12-13-14.3-nova-reviewed-key/agp_metadata_cohort_nova.tsv.gz        (UPF columns to substitute)
         ../../metadata/raw/2026-12-09-vioscreen/Nov2022/barcode_indexed_vs_formatted_pivot_dietaryscore_Hei2010.tsv.gz
         ../../metadata/raw/2026-12-09-vioscreen/vioscreen_scores.tsv, vioscreen_scores_bounds.tsv
Outputs  ../../metadata/<step>/agp_metadata_cohort_hei.tsv.gz
         ../../metadata/<step>/upf_replacement_by_protocol.csv   per protocol: respondents, upf_pct_energy values changed, rho 24.2 vs 24.3 table
         ../../metadata/<step>/{variable_codebook.md, variable_codebook.csv, report.md}
Run      cd AGP-analysis/scp/2026-12-13-24.3-link-hei-upf-reviewed && python3 main.py
"""

import gzip
import os
import re
import sys

import numpy as np
import pandas as pd

STEP = os.path.basename(os.getcwd())
sys.path.insert(0, "../lib")
try:
    from codebook.main import write_variable_codebook
except ModuleNotFoundError:
    sys.exit(f"../lib/codebook/main.py not found - run this from inside scp/{STEP}")

META20 = "../../metadata/2026-12-10-20-core-diversity/agp_metadata_cohort_diversity.tsv.gz"
META17 = "../../metadata/2026-12-09-17-min-depth-after-blooms/agp_metadata_cohort_depth.tsv.gz"
NOVA143 = "../../metadata/2026-12-13-14.3-nova-reviewed-key/agp_metadata_cohort_nova.tsv.gz"
# every column step 14.2 added to the cohort table (its codebook / docstring); all are replaced by the 14.3 values
UPF_COLUMNS = ([f"nova{g}_g_day" for g in (1, 2, 3, 4)] + ["total_g_day"] + [f"nova{g}_pct_grams" for g in (1, 2, 3, 4)] +
               ["upf_pct_grams", "upf_pct_grams_sensitivity", "upf_pct_grams_highconf", "upf_pct_grams_excl_beverages", "has_kcal"] +
               [f"nova{g}_kcal_day" for g in (1, 2, 3, 4)] + ["total_kcal_day"] + [f"nova{g}_pct_energy" for g in (1, 2, 3, 4)] +
               ["upf_pct_energy", "upf_pct_energy_sensitivity", "upf_pct_energy_highconf", "upf_pct_energy_excl_beverages"])
VIO = "../../metadata/raw/2026-12-09-vioscreen"
HEI_NOV = os.path.join(VIO, "Nov2022", "barcode_indexed_vs_formatted_pivot_dietaryscore_Hei2010.tsv.gz")
SCORES = os.path.join(VIO, "vioscreen_scores.tsv")
BOUNDS = os.path.join(VIO, "vioscreen_scores_bounds.tsv")
OUT_DIR = f"../../metadata/{STEP}"
COMPONENTS = ["TotalVegetables", "GreensAndBeans", "TotalFruit", "WholeFruit", "WholeGrains", "Dairy", "TotalProteins",
              "SeafoodAndPlantProteins", "FattyAcids", "RefinedGrains", "Sodium", "EmptyCalories"]
# Nov2022 column names -> 2019 names
NOV_NAMES = {"Total Vegetables": "TotalVegetables", "Greens and Beans": "GreensAndBeans", "Total Fruit": "TotalFruit",
             "Whole Fruit": "WholeFruit", "Whole Grains": "WholeGrains", "Dairy": "Dairy", "Total Protein Foods": "TotalProteins",
             "Seafood and Plant Proteins": "SeafoodAndPlantProteins", "Fatty Acids": "FattyAcids", "Refined Grains": "RefinedGrains",
             "Sodium": "Sodium", "Empty Calories": "EmptyCalories", "Total HEI Score": "TotalScore"}


def snake(s):
    """Convert a CamelCase HEI component name (e.g. 'TotalVegetables') to snake_case ('total_vegetables') for the hei_* column names."""
    return re.sub(r"(?<!^)(?=[A-Z])", "_", s).lower()


def quartiles(values, mask):
    """Q1..Q4 labels (lowest first) for values[mask]; blank elsewhere; returns (labels, cut-points)."""
    q = pd.Series("", index=values.index, dtype=object)
    if mask.sum() >= 4:
        cuts = values[mask].quantile([0.25, 0.5, 0.75]).values
        # rank-based assignment: identical totals (repeat samples of one questionnaire) can make cut-points coincide
        q[mask] = pd.qcut(values[mask].rank(method="first"), 4, labels=["Q1", "Q2", "Q3", "Q4"]).astype(str)
        return q, cuts
    return q, np.array([np.nan] * 3)


def main():
    """Step 24.2 with the step-14.2 NOVA / UPF columns replaced by the step-14.3 (reviewed key) values before HEI linkage: checks that the respondent set is
    unchanged and V4 / V5 values untouched, then links HEI and cuts quartiles exactly as step 24.2. Writes agp_metadata_cohort_hei.tsv.gz,
    upf_replacement_by_protocol.csv, variable_codebook.md/.csv and report.md under OUT_DIR; exits on a missing input or a failed check.
    """
    meta_path = META20 if os.path.exists(META20) else META17
    for p in (meta_path, HEI_NOV, SCORES, BOUNDS, NOVA143):
        if not os.path.exists(p):
            sys.exit(f"{p} not found")
    os.makedirs(OUT_DIR, exist_ok=True)
    meta = pd.read_csv(meta_path, sep="\t", dtype=str, keep_default_na=False)

    # --- step 24.3 addition: replace the step-14.2 NOVA / UPF columns with the step-14.3 (reviewed key) values
    nova = pd.read_csv(NOVA143, sep="\t", dtype=str, keep_default_na=False, usecols=["sample_name"] + UPF_COLUMNS).set_index("sample_name")
    missing_cols = [c for c in UPF_COLUMNS if c not in meta.columns]
    if missing_cols:
        sys.exit(f"columns expected from step 14.2 are missing from {meta_path}: {missing_cols}")
    not_in_143 = sorted(set(meta["sample_name"]) - set(nova.index))
    if not_in_143:
        sys.exit(f"{len(not_in_143)} cohort samples are not in the step-14.3 table (e.g. {not_in_143[:3]})")
    upf_before = pd.to_numeric(meta["upf_pct_energy"], errors="coerce")
    n_cells_changed = 0
    for c in UPF_COLUMNS:
        new = meta["sample_name"].map(nova[c]).fillna("")
        n_cells_changed += int((new.values != meta[c].values).sum())
        meta[c] = new.values
    upf_after = pd.to_numeric(meta["upf_pct_energy"], errors="coerce")
    prot_col = meta["ffq_protocol"] if "ffq_protocol" in meta.columns else pd.Series("", index=meta.index)
    if (upf_before.notna() != upf_after.notna()).any():
        sys.exit("the set of respondents with a UPF value differs between 14.2 and 14.3 - not expected")
    repl_rows = []
    for p in sorted(set(prot_col[upf_after.notna()])):
        m = upf_after.notna() & (prot_col == p)
        d = (upf_after[m] - upf_before[m])
        repl_rows.append({"protocol": p, "n_respondents": int(m.sum()), "n_upf_pct_energy_changed": int((d.abs() > 1e-9).sum()),
                          "median_upf_pct_energy_14.2": round(float(upf_before[m].median()), 2), "median_upf_pct_energy_14.3": round(float(upf_after[m].median()), 2),
                          "spearman_rho_14.2_vs_14.3": round(float(upf_before[m].corr(upf_after[m], method="spearman")), 4) if m.sum() > 10 else float("nan")})
    for p in ("V4", "V5"):
        m = upf_after.notna() & (prot_col == p)
        if m.any() and ((upf_after[m] - upf_before[m]).abs() > 1e-9).any():
            sys.exit(f"upf_pct_energy changed for protocol {p}: the reviewed key changes mexico-V5 columns only")
    repl = pd.DataFrame(repl_rows)
    repl.to_csv(os.path.join(OUT_DIR, "upf_replacement_by_protocol.csv"), index=False)
    # --- end of the 24.3 addition; the rest is step 24.2 unchanged
    bounds = pd.read_csv(BOUNDS, sep="\t").set_index("type")

    # Nov2022 HEI, keyed by sample
    nov = pd.read_csv(HEI_NOV, sep="\t", dtype=str, keep_default_na=False)
    nov = nov.rename(columns={nov.columns[0]: "sample_name", **NOV_NAMES})
    nov["sample_name"] = nov["sample_name"].str.strip()
    missing = [c for c in COMPONENTS + ["TotalScore"] if c not in nov.columns]
    if missing:
        sys.exit(f"columns missing from the Nov2022 HEI table: {missing}")
    n_nov_dup = int(nov["sample_name"].duplicated().sum())
    nov = nov.drop_duplicates("sample_name").set_index("sample_name")

    # 2019 scores, keyed by survey_id (fallback)
    sc = pd.read_csv(SCORES, sep="\t", dtype=str, keep_default_na=False)
    per_survey = sc.drop_duplicates("survey_id").set_index("survey_id")

    sn, svy = meta["sample_name"], meta["vioscreen_survey_id"]
    in_nov = sn.isin(nov.index)
    in_old = svy.isin(per_survey.index) & (svy != "")
    source = pd.Series("", index=meta.index, dtype=object)
    source[in_old] = "2019-scores"
    source[in_nov] = "nov2022"
    new_cols = {}
    for c in ["TotalScore"] + COMPONENTS:
        name = "hei_total" if c == "TotalScore" else f"hei_{snake(c)}"
        v = pd.Series("", index=meta.index, dtype=object)
        v[in_old] = svy[in_old].map(per_survey[c]).fillna("")
        v[in_nov] = sn[in_nov].map(nov[c]).fillna("")
        new_cols[name] = v
    hei = pd.DataFrame(new_cols)
    hei["hei_source"] = source
    tot = pd.to_numeric(hei["hei_total"], errors="coerce")

    # agreement of the two sources where both exist
    both_src = in_nov & in_old
    old_tot = pd.to_numeric(svy[both_src].map(per_survey["TotalScore"]), errors="coerce")
    nov_tot = pd.to_numeric(sn[both_src].map(nov["TotalScore"]), errors="coerce")
    # the Nov2022 export is a re-processing (food database update): totals differ by fractions of a point, so report the distribution
    n_both = int(both_src.sum())
    diff = (old_tot - nov_tot).abs()
    med_diff = float(diff.median()) if n_both else float("nan")
    max_diff = float(diff.max()) if n_both else float("nan")
    rho_src = float(old_tot.corr(nov_tot, method="spearman")) if n_both > 10 else float("nan")

    # range and sum checks
    out_of_bounds = {}
    for c in COMPONENTS:
        v = pd.to_numeric(hei[f"hei_{snake(c)}"], errors="coerce")
        lo, hi = bounds.loc[c, "lowerLimit"], bounds.loc[c, "upperLimit"]
        out_of_bounds[c] = int(((v < lo - 1e-9) | (v > hi + 1e-9)).sum())
    comp_sum = sum(pd.to_numeric(hei[f"hei_{snake(c)}"], errors="coerce") for c in COMPONENTS)
    sum_mismatch = int(((comp_sum - tot).abs() > 0.01).sum())

    # quartiles: overall (as step 24) and within protocol
    has = tot.notna()
    hei["hei_quartile"], cuts = quartiles(tot, has)
    qp = pd.Series("", index=meta.index, dtype=object)
    prot = meta["ffq_protocol"] if "ffq_protocol" in meta.columns else pd.Series("", index=meta.index)
    strata = {}
    for p in sorted(set(prot[has])):
        m = has & (prot == p)
        qq, cc = quartiles(tot, m)
        qp[m] = qq[m]
        strata[p if p else "(no protocol: 2019 scores only)"] = (int(m.sum()), cc, float(tot[m].median()))
    hei["hei_quartile_within_protocol"] = qp
    hei["hei_total"] = tot.map(lambda x: "" if pd.isna(x) else f"{x:.4f}")
    for c in COMPONENTS:
        col = f"hei_{snake(c)}"
        hei[col] = pd.to_numeric(hei[col], errors="coerce").map(lambda x: "" if pd.isna(x) else f"{x:.4f}")
    table = pd.concat([meta, hei], axis=1)
    out_path = os.path.join(OUT_DIR, "agp_metadata_cohort_hei.tsv.gz")
    with gzip.open(out_path, "wt", newline="") as fh:
        table.to_csv(fh, sep="\t", index=False)
    n_populated, n_empty = write_variable_codebook(
        table, os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
        title="AGP metadata codebook - cohort with HEI-2010 (all VioScreen protocols) and reviewed-key UPF (step 14.3)",
        subset=table["has_ffq"].str.lower().eq("true"), subset_label="FFQ respondents")

    n_ffq = int(meta["has_ffq"].str.lower().eq("true").sum())
    upf = pd.to_numeric(meta["upf_pct_energy"], errors="coerce")
    both = has & upf.notna()
    rho = tot[both].corr(upf[both], method="spearman") if both.sum() > 10 else float("nan")
    comp_rows = []
    for c in COMPONENTS:
        v = pd.to_numeric(hei[f"hei_{snake(c)}"], errors="coerce")[has]
        hi = bounds.loc[c, "upperLimit"]
        comp_rows.append(f"| {c} | {bounds.loc[c, 'lowerLimit']:g}-{hi:g} | {v.median():.2f} | {v.quantile(.25):.2f}-{v.quantile(.75):.2f} | {100 * (v >= hi - 1e-9).mean():.1f}% |")
    by_prot = [f"| {p} | {n:,} | {med:.1f} | {c[0]:.1f} / {c[1]:.1f} / {c[2]:.1f} |" for p, (n, c, med) in strata.items()]
    lines = [
        "# Step 24.3 - HEI-2010 linked to the cohort (all VioScreen protocols) with the reviewed-key UPF values of step 14.3", "",
        f"Step 24.2 with the step-14.2 NOVA / UPF columns replaced by step 14.3's (reviewed key v3). Input metadata: `{meta_path}`; "
        f"UPF source: `{NOVA143}`. Columns replaced ({len(UPF_COLUMNS)}): " + ", ".join(UPF_COLUMNS) + f". Cells whose text changed: {n_cells_changed:,}.", "",
        "## UPF replacement by protocol (upf_pct_energy, FFQ respondents with a value)",
        "| protocol | n | values changed | median 14.2 | median 14.3 | Spearman rho 14.2 vs 14.3 |", "|---|---|---|---|---|---|"] + \
        [f"| {r.protocol} | {r.n_respondents:,} | {r.n_upf_pct_energy_changed} | {r._4:.1f} | {r._5:.1f} | {r._6:.4f} |" for r in repl.itertuples()] + [
        "V4 and V5 values are identical to 24.2 (asserted); only mexico-V5 respondents move.", "",
        "| | n |", "|---|---|",
        f"| cohort samples | {len(meta):,} |",
        f"| FFQ respondents (has_ffq) | {n_ffq:,} |",
        f"| with an HEI total | {int(has.sum()):,} |",
        f"| of which from the Nov2022 table (hei_source = nov2022) | {int((source == 'nov2022').sum()):,} |",
        f"| of which from vioscreen_scores.tsv only (hei_source = 2019-scores) | {int((source == '2019-scores').sum()):,} |",
        f"| with HEI and UPF % energy | {int(both.sum()):,} |",
        f"| respondents in both sources (2019 scores vs Nov2022 re-processing) | {n_both:,}: median abs. difference of totals {med_diff:.3f}, max {max_diff:.3f}, Spearman rho {rho_src:.4f} |",
        f"| duplicate sample IDs in the Nov2022 HEI table | {n_nov_dup:,} |",
        f"| component values outside the published bounds | {sum(out_of_bounds.values()):,} |",
        f"| rows whose components do not sum to the total (> 0.01) | {sum_mismatch:,} |",
        "",
        f"HEI total: median {tot[has].median():.1f}, IQR {tot[has].quantile(.25):.1f}-{tot[has].quantile(.75):.1f}, p10-p90 {tot[has].quantile(.1):.1f}-{tot[has].quantile(.9):.1f}, "
        f"range {tot[has].min():.1f}-{tot[has].max():.1f}; overall quartile cut-points {cuts[0]:.1f} / {cuts[1]:.1f} / {cuts[2]:.1f}.",
        f"Spearman correlation of HEI total with UPF % energy (n = {int(both.sum()):,}): rho = {rho:.3f}.",
        "", "## HEI by protocol (hei_quartile_within_protocol is cut within these strata)",
        "| protocol | n | median HEI | quartile cut-points |", "|---|---|---|---|"] + by_prot + [
        "", "## Components (FFQ respondents)",
        "| component | bounds | median | IQR | at maximum |", "|---|---|---|---|---|"] + comp_rows + [
        "", f"- variables with data: {n_populated}; empty: {n_empty}", "",
        "## Outputs", f"- {os.path.abspath(out_path)}", f"- {os.path.abspath(os.path.join(OUT_DIR, 'upf_replacement_by_protocol.csv'))}",
        f"- {os.path.abspath(os.path.join(OUT_DIR, 'variable_codebook.md'))}"]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("upf replaced: " + "; ".join(f"{r.protocol} changed={r.n_upf_pct_energy_changed}/{r.n_respondents} median {r._4:.1f}->{r._5:.1f}" for r in repl.itertuples()) + f" cells_changed={n_cells_changed}")
    print(f"samples={len(meta)} meta={os.path.basename(meta_path)} ffq={n_ffq} with_hei={int(has.sum())} nov2022={int((source == 'nov2022').sum())} "
          f"old_only={int((source == '2019-scores').sum())} both={n_both} med_diff={med_diff:.3f} max_diff={max_diff:.3f} median_hei={tot[has].median():.1f} rho_upf={rho:.3f}")


if __name__ == "__main__":
    main()
