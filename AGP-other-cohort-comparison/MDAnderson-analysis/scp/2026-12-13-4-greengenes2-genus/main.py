#!/usr/bin/env python3
"""
MD Anderson step 4: Greengenes2 genus tables per assay, where the cohort-comparison steps look for them.

The genus tables are made in step 3 (WGS route: scp/2026-12-13-3-wol2-alignment/gg2_genus.py -> genus_gg2.tsv; 16S route:
scp/2026-12-13-3b-16s-deblur-gg2/main.py -> genus_gg2.tsv). This step (a) copies them here as `genus_gg2_wgs.tsv` and
`genus_gg2_16s.tsv` with a sample-assay table, (b) checks the two tables against each other (shared genera, the 167 + 24
same-stool pairs), and (c) exposes each assay as a project-style tree for the glob `*-analysis/metadata/*-4-greengenes2-genus/genus_gg2.tsv`:
    ../../../MDAnderson-16S-analysis/metadata/<step>/genus_gg2.tsv -> MDAnderson-analysis/metadata/<step>/genus_gg2_16s.tsv
    ../../../MDAnderson-WGS-analysis/metadata/<step>/genus_gg2.tsv -> MDAnderson-analysis/metadata/<step>/genus_gg2_wgs.tsv
(symlinks; each tree also gets a README.md and, from step 6, metadata/<step6>/baseline_sample.tsv). `genus_gg2.tsv` in THIS folder
is the 16S table (the assay of the AGP reference), stated in the report - the WGS table is never mixed into it.

Inputs   ../../metadata/2026-12-13-3-wol2-alignment/genus_gg2.tsv, sample_gg2_assignment.csv
         ../../metadata/2026-12-13-3b-16s-deblur-gg2/genus_gg2.tsv, sample_table.csv, sample_read_depth.csv
Outputs  ../../metadata/<step>/genus_gg2_16s.tsv, genus_gg2_wgs.tsv, genus_gg2.tsv (= 16S), sample_assay.csv, genus_overlap.csv, report.md, commands.sh
         ../../../MDAnderson-16S-analysis/, ../../../MDAnderson-WGS-analysis/ (README.md + metadata/<step>/genus_gg2.tsv symlink)
Run      cd MDAnderson-analysis/scp/2026-12-13-4-greengenes2-genus && /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py
"""

import os
import shutil
import sys

import numpy as np
import pandas as pd

STEP = os.path.basename(os.getcwd())
S3A = "../../metadata/2026-12-13-3-wol2-alignment"
S3B = "../../metadata/2026-12-13-3b-16s-deblur-gg2"
OUT_DIR = f"../../metadata/{STEP}"
PROJECT_ROOT = os.path.abspath("../../..")
TREES = {"16S": "MDAnderson-16S-analysis", "WGS": "MDAnderson-WGS-analysis"}
README = """# {tree}

Project-style view of MDAnderson-analysis for ONE assay ({assay}), so that the cohort-comparison steps, which glob
`*-analysis/metadata/*-4-greengenes2-genus/genus_gg2.tsv` and `*-analysis/metadata/*-6-baseline-sample/baseline_sample.tsv`
per project, pick up the MD Anderson {assay} data as a cohort of its own. Everything here is a symlink into
`../MDAnderson-analysis/metadata/`; scripts, reports and decisions live there (steps 3/3b, 4, 5, 6). Do not write here.

| link | target |
|---|---|
| metadata/{step}/genus_gg2.tsv | MDAnderson-analysis/metadata/{step}/genus_gg2_{tag}.tsv |
| metadata/2026-12-13-6-baseline-sample/baseline_sample.tsv | MDAnderson-analysis/metadata/2026-12-13-6-baseline-sample/baseline_sample_{tag}.tsv |
"""


def link(assay, src):
    """Expose `src` as <TREES[assay]>/metadata/<STEP>/genus_gg2.tsv (relative symlink, replacing any existing file) and rewrite that tree's README.md;
    returns the symlink path."""
    d = os.path.join(PROJECT_ROOT, TREES[assay], "metadata", STEP)
    os.makedirs(d, exist_ok=True)
    dst = os.path.join(d, "genus_gg2.tsv")
    if os.path.islink(dst) or os.path.exists(dst):
        os.remove(dst)
    os.symlink(os.path.relpath(os.path.abspath(src), d), dst)
    with open(os.path.join(PROJECT_ROOT, TREES[assay], "README.md"), "w") as fh:
        fh.write(README.format(tree=TREES[assay], assay=assay, step=STEP, tag="16s" if assay == "16S" else "wgs"))
    return dst


def main():
    """Copy the step-3 (WGS) and step-3b (16S) genus tables into OUT_DIR as genus_gg2_wgs.tsv / genus_gg2_16s.tsv (plus genus_gg2.tsv = the 16S
    table), link both assay trees, and write sample_assay.csv, genus_overlap.csv, report.md and commands.sh. Exits if any step-3 input is missing."""
    for p in (f"{S3A}/genus_gg2.tsv", f"{S3A}/sample_gg2_assignment.csv", f"{S3B}/genus_gg2.tsv", f"{S3B}/sample_table.csv", f"{S3B}/sample_read_depth.csv"):
        if not os.path.exists(p):
            sys.exit(f"{p} not found - step 3 (both routes) must have finished")
    os.makedirs(OUT_DIR, exist_ok=True)
    tabs = {}
    for assay, src, dst in [("16S", f"{S3B}/genus_gg2.tsv", "genus_gg2_16s.tsv"), ("WGS", f"{S3A}/genus_gg2.tsv", "genus_gg2_wgs.tsv")]:
        shutil.copyfile(src, os.path.join(OUT_DIR, dst))
        tabs[assay] = pd.read_csv(os.path.join(OUT_DIR, dst), sep="\t", index_col=0)
    shutil.copyfile(os.path.join(OUT_DIR, "genus_gg2_16s.tsv"), os.path.join(OUT_DIR, "genus_gg2.tsv"))
    links = {a: link(a, os.path.join(OUT_DIR, f"genus_gg2_{'16s' if a == '16S' else 'wgs'}.tsv")) for a in tabs}

    # sample-assay table
    s16 = pd.read_csv(f"{S3B}/sample_table.csv", dtype=str, na_filter=False)
    dep = pd.read_csv(f"{S3B}/sample_read_depth.csv", dtype=str, na_filter=False).set_index("sample")
    wgs = pd.read_csv(f"{S3A}/sample_gg2_assignment.csv", dtype=str, na_filter=False).set_index("sample")
    rows = [{"sample": s, "assay": "16S", "biosample": b, "alias_numeric": a, "project": p, "reads_genus_table": int(tabs["16S"][s].sum()), "pct_gg2": dep.loc[s, "pct_gg2_of_deblur"]}
            for s, b, a, p in zip(s16["sample"], s16["sample_accession"], s16["alias_numeric"], s16["project"])]
    runs = pd.read_csv("../../metadata/2026-12-13-2-register-local-fastqs/mda_runs_local.tsv", sep="\t", dtype=str, na_filter=False).set_index("run_accession")
    for s in tabs["WGS"].columns:
        rows.append({"sample": s, "assay": "WGS", "biosample": runs.loc[s, "sample_accession"], "alias_numeric": runs.loc[s, "sample_alias"] if runs.loc[s, "project"] == "PRJEB22893" else "",
                     "project": runs.loc[s, "project"], "reads_genus_table": int(tabs["WGS"][s].sum()), "pct_gg2": wgs.loc[s, "pct_gg2_assigned"] if s in wgs.index else ""})
    sa = pd.DataFrame(rows)
    sa.to_csv(os.path.join(OUT_DIR, "sample_assay.csv"), index=False)

    # genus overlap and same-stool pairs
    g16, gw = set(tabs["16S"].index), set(tabs["WGS"].index)
    rel = {a: t.div(t.sum(axis=0), axis=1) for a, t in tabs.items()}
    mean16, meanw = rel["16S"].mean(axis=1), rel["WGS"].mean(axis=1)
    ov = pd.DataFrame({"mean_rel_16S": mean16, "mean_rel_WGS": meanw}).fillna(0)
    ov["in_16S"] = ov.index.isin(g16); ov["in_WGS"] = ov.index.isin(gw)
    ov.sort_values(["mean_rel_16S", "mean_rel_WGS"], ascending=False).to_csv(os.path.join(OUT_DIR, "genus_overlap.csv"), index_label="genus")
    shared = g16 & gw
    s16r, swr = mean16.reindex(sorted(shared)).sum(), meanw.reindex(sorted(shared)).sum()
    # pairs: PRJNA770295 BioSample with both, and 2018 alias pairs
    p16 = sa[sa.assay == "16S"].set_index("biosample"); pw = sa[sa.assay == "WGS"]
    pairs21 = [(p16.loc[b, "sample"], s) for b, s in zip(pw["biosample"], pw["sample"]) if b in p16.index and runs.loc[s, "project"] == "PRJNA770295"]
    a16 = sa[(sa.assay == "16S") & (sa.alias_numeric != "")].set_index("alias_numeric")
    pairs18 = [(a16.loc[a, "sample"], s) for a, s in zip(pw["alias_numeric"], pw["sample"]) if a and a in a16.index]
    def spearman_pairs(pairs):
        """Spearman rho of 16S vs WGS genus relative abundances for each (16S sample, WGS run) pair over the shared genera present in either profile;
        returns a Series (NaN when fewer than 3 genera)."""
        from scipy.stats import spearmanr
        idx = sorted(shared); vals = []
        for s16_, sw in pairs:
            x, y = rel["16S"][s16_].reindex(idx).fillna(0), rel["WGS"][sw].reindex(idx).fillna(0)
            keep = (x > 0) | (y > 0)
            vals.append(spearmanr(x[keep], y[keep]).correlation if keep.sum() > 2 else np.nan)
        return pd.Series(vals)
    rho21, rho18 = spearman_pairs(pairs21), spearman_pairs(pairs18)
    lines = ["# MD Anderson step 4 - Greengenes2 genus tables per assay", "",
             f"`genus_gg2_16s.tsv` (step 3b): {tabs['16S'].shape[0]:,} genera x {tabs['16S'].shape[1]} samples, {tabs['16S'].values.sum():,.0f} reads. "
             f"`genus_gg2_wgs.tsv` (step 3, gg2_genus.py): {tabs['WGS'].shape[0]:,} genera x {tabs['WGS'].shape[1]} runs, {tabs['WGS'].values.sum():,.0f} reads. "
             "`genus_gg2.tsv` in this folder = the 16S table (the assay of the AGP reference). The two assays are never pooled into one table.", "",
             "Project-style trees for the cohort-comparison glob (symlinks, see each tree's README.md):", ""] + [f"- {v} -> genus_gg2_{'16s' if k == '16S' else 'wgs'}.tsv" for k, v in links.items()] + ["",
             "## Genus namespace overlap", "",
             f"Genera in both tables: {len(shared):,}; 16S only: {len(g16 - gw):,} (carrying {100 * (1 - s16r):.2f}% of mean 16S relative abundance); "
             f"WGS only: {len(gw - g16):,} (carrying {100 * (1 - swr):.2f}% of mean WGS relative abundance). `genus_overlap.csv` lists every genus with its mean relative abundance per assay.", "",
             "## Same-stool pairs (calibration set) - Spearman correlation of genus relative abundances over the shared genera present in either profile", "",
             "| pair set | pairs | rho median | IQR | min | max |", "|---|---|---|---|---|---|",
             f"| PRJNA770295 BioSamples with both assays | {len(pairs21)} | {rho21.median():.3f} | {rho21.quantile(.25):.3f}-{rho21.quantile(.75):.3f} | {rho21.min():.3f} | {rho21.max():.3f} |",
             f"| 2018 alias pairs (Wargo.<n> 16S vs <n> WGS) | {len(pairs18)} | {rho18.median():.3f} | {rho18.quantile(.25):.3f}-{rho18.quantile(.75):.3f} | {rho18.min():.3f} | {rho18.max():.3f} |", "",
             "This is a first descriptive check only; the per-type agreement between the assays is the cohort-comparison steps' job.", "",
             "## Outputs"] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in ["genus_gg2_16s.tsv", "genus_gg2_wgs.tsv", "genus_gg2.tsv", "sample_assay.csv", "genus_overlap.csv"]] + list(links.values())
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    with open(os.path.join(OUT_DIR, "commands.sh"), "w") as fh:
        fh.write(f"cd {os.getcwd()}\n{sys.executable} main.py\n")
    print(f"16S {tabs['16S'].shape} WGS {tabs['WGS'].shape} shared={len(shared)} pairs21={len(pairs21)} rho21_median={rho21.median():.3f} pairs18={len(pairs18)} rho18_median={rho18.median():.3f}")


if __name__ == "__main__":
    main()
