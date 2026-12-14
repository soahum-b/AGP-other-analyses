#!/usr/bin/env python3
"""
Step 24: add the Healthy Eating Index (HEI-2010) scores of the VioScreen FFQ to the cohort metadata.

VioScreen scores each completed questionnaire on the HEI-2010 (Guenther et al. 2013): a total
0-100 and twelve components (adequacy: total vegetables, greens and beans, total fruit, whole
fruit, whole grains, dairy, total proteins, seafood and plant proteins, fatty-acid ratio;
moderation: refined grains, sodium, empty calories - the moderation components score higher
when intake is lower). The AGP export `vioscreen_scores.tsv` (step 8 raw copy) carries these per
survey_id. This step joins them to the cohort table through the step-8 `vioscreen_survey_id`
link - the same link the food-group and nutrient tables used - so the HEI describes the same
questionnaire as the UPF share of step 14. No sample is removed; HEI columns are blank for the
non-FFQ samples. HEI is a separate diet dimension from UPF: it is a check on the microbiotypes
later, never a selector (README decision 2026-12-11).

Inputs   ../../metadata/2026-12-10-20-core-diversity/agp_metadata_cohort_diversity.tsv.gz
         ../../metadata/raw/2026-12-09-vioscreen/vioscreen_scores.tsv          #SampleID, survey_id, 12 components, TotalScore
         ../../metadata/raw/2026-12-09-vioscreen/vioscreen_scores_bounds.tsv   type, lowerLimit, upperLimit
Outputs  ../../metadata/<step>/agp_metadata_cohort_hei.tsv.gz    + hei_total, hei_<component> (12), hei_quartile (in-cohort FFQ respondents)
         ../../metadata/<step>/{variable_codebook.md, variable_codebook.csv, report.md}
Run      cd AGP-analysis/scp/2026-12-11-24-link-hei && /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py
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

META = "../../metadata/2026-12-10-20-core-diversity/agp_metadata_cohort_diversity.tsv.gz"
SCORES = "../../metadata/raw/2026-12-09-vioscreen/vioscreen_scores.tsv"
BOUNDS = "../../metadata/raw/2026-12-09-vioscreen/vioscreen_scores_bounds.tsv"
OUT_DIR = f"../../metadata/{STEP}"
COMPONENTS = ["TotalVegetables", "GreensAndBeans", "TotalFruit", "WholeFruit", "WholeGrains", "Dairy", "TotalProteins",
              "SeafoodAndPlantProteins", "FattyAcids", "RefinedGrains", "Sodium", "EmptyCalories"]


def snake(s):
    """Convert a CamelCase HEI component name (e.g. 'TotalVegetables') to snake_case ('total_vegetables') for the hei_* column names."""
    return re.sub(r"(?<!^)(?=[A-Z])", "_", s).lower()


def main():
    """Join HEI scores by survey_id, add quartiles among in-cohort FFQ respondents, write table/codebook/report."""
    for p in (META, SCORES, BOUNDS):
        if not os.path.exists(p):
            sys.exit(f"{p} not found")
    os.makedirs(OUT_DIR, exist_ok=True)
    meta = pd.read_csv(META, sep="\t", dtype=str, keep_default_na=False)
    sc = pd.read_csv(SCORES, sep="\t", dtype=str, keep_default_na=False)
    bounds = pd.read_csv(BOUNDS, sep="\t").set_index("type")
    missing = [c for c in COMPONENTS + ["TotalScore"] if c not in sc.columns]
    if missing:
        sys.exit(f"columns missing from {SCORES}: {missing}")

    # one row per survey_id (a survey can be attached to several samples; the scores are identical per survey)
    per_survey = sc.drop_duplicates("survey_id").set_index("survey_id")
    n_dup_conflict = int((sc.groupby("survey_id")["TotalScore"].nunique() > 1).sum())

    svy = meta["vioscreen_survey_id"]
    new_cols = {}
    for c in ["TotalScore"] + COMPONENTS:
        name = "hei_total" if c == "TotalScore" else f"hei_{snake(c)}"
        new_cols[name] = svy.map(per_survey[c]).fillna("")
    hei = pd.DataFrame(new_cols)
    tot = pd.to_numeric(hei["hei_total"], errors="coerce")
    # range checks against the published bounds
    out_of_bounds = {}
    for c in COMPONENTS:
        v = pd.to_numeric(hei[f"hei_{snake(c)}"], errors="coerce")
        lo, hi = bounds.loc[c, "lowerLimit"], bounds.loc[c, "upperLimit"]
        out_of_bounds[c] = int(((v < lo - 1e-9) | (v > hi + 1e-9)).sum())
    comp_sum = sum(pd.to_numeric(hei[f"hei_{snake(c)}"], errors="coerce") for c in COMPONENTS)
    sum_mismatch = int(((comp_sum - tot).abs() > 0.01).sum())

    # quartiles among in-cohort FFQ respondents with an HEI total (Q1 = lowest quality)
    has = tot.notna()
    q = pd.Series("", index=meta.index, dtype=object)
    cuts = tot[has].quantile([0.25, 0.5, 0.75]).values
    q[has] = pd.cut(tot[has], bins=[-np.inf, *cuts, np.inf], labels=["Q1", "Q2", "Q3", "Q4"]).astype(str)
    hei["hei_quartile"] = q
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
        title="AGP metadata codebook - cohort with HEI-2010", subset=table["has_ffq"].str.lower().eq("true"), subset_label="FFQ respondents")

    n_ffq = int(meta["has_ffq"].str.lower().eq("true").sum())
    upf = pd.to_numeric(meta["upf_pct_energy"], errors="coerce")
    both = has & upf.notna()
    rho = tot[both].corr(upf[both], method="spearman") if both.sum() > 10 else float("nan")
    comp_rows = []
    for c in COMPONENTS:
        v = pd.to_numeric(hei[f"hei_{snake(c)}"], errors="coerce")[has]
        comp_rows.append(f"| {c} | {bounds.loc[c, 'lowerLimit']:g}-{bounds.loc[c, 'upperLimit']:g} | {v.median():.2f} | {v.quantile(.25):.2f}-{v.quantile(.75):.2f} | {100*(v >= bounds.loc[c, 'upperLimit'] - 1e-9).mean():.1f}% |")
    lines = [
        "# Step 24 - HEI-2010 linked to the cohort",
        "",
        "| | n |",
        "|---|---|",
        f"| cohort samples | {len(meta):,} |",
        f"| FFQ respondents (has_ffq) | {n_ffq:,} |",
        f"| with an HEI total | {int(has.sum()):,} |",
        f"| with HEI and UPF % energy | {int(both.sum()):,} |",
        f"| survey_ids in vioscreen_scores.tsv with conflicting totals | {n_dup_conflict:,} |",
        f"| component values outside the published bounds | {sum(out_of_bounds.values()):,} |",
        f"| rows whose components do not sum to the total (> 0.01) | {sum_mismatch:,} |",
        "",
        f"HEI total: median {tot[has].median():.1f}, IQR {tot[has].quantile(.25):.1f}-{tot[has].quantile(.75):.1f}, p10-p90 {tot[has].quantile(.1):.1f}-{tot[has].quantile(.9):.1f}, "
        f"range {tot[has].min():.1f}-{tot[has].max():.1f}; quartile cut-points {cuts[0]:.1f} / {cuts[1]:.1f} / {cuts[2]:.1f}.",
        f"Spearman correlation of HEI total with UPF % energy (n = {int(both.sum()):,}): rho = {rho:.3f} (expected negative: more ultra-processed food, lower diet quality - but far from -1, the two measure different things).",
        "",
        "## Components (FFQ respondents)",
        "| component | bounds | median | IQR | at maximum |",
        "|---|---|---|---|---|",
    ] + comp_rows + [
        "",
        f"- variables with data: {n_populated}; empty: {n_empty}",
        "",
        "## Outputs",
        f"- {os.path.abspath(out_path)}",
        f"- {os.path.abspath(os.path.join(OUT_DIR, 'variable_codebook.md'))}",
    ]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"samples={len(meta)} ffq={n_ffq} with_hei={int(has.sum())} median_hei={tot[has].median():.1f} rho_upf={rho:.3f} -> {out_path}")


if __name__ == "__main__":
    main()
