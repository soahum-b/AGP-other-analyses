#!/usr/bin/env python3
"""
Step 26: McCulloch et al. 2022 style ordination, Phenograph clustering and discriminating-genus heat map.

This step adds the analyses of McCulloch et al. (Nat Med 2022; Pittsburgh anti-PD-1 melanoma cohort) to the
AGP genus table, on the same feature set as the DMM (step 23: genera with prevalence >= 10%, rest pooled as
"other"), so the published picture and our microbiotypes can be compared directly:
  * relative abundance in parts per million; the JAMS package (McCulloch's code) works on log2(ppm + 1)
  * ordination with uwot::tumap exactly as JAMS plot_Ordination does it (n_neighbors 15, init "spca", seed
    2138; JAMS's "t-SNE" is this t-UMAP when uwot is used); the uwot model is saved so other cohorts can be
    placed on the same map
  * Phenograph (Rphenograph 0.99.1, k = 30 - the version and setting of the paper's microbiotype clustering)
    on the same matrix; agreement with the DMM components and with the final UPF-defined microbiotypes as
    adjusted Rand index, plus the cross-tabulation
  * PERMANOVA (vegan::adonis2, Bray-Curtis, 999 permutations, marginal terms) of the final microbiotype
    together with the technical covariates (year bin, bloom %, log depth)
  * for every genus and every final microbiotype: Mann-Whitney U (in-type vs rest) on ppm and the log2 fold
    change of the geometric mean of (ppm + 1) - the JAMS/gtools arithmetic - Benjamini-Hochberg adjusted,
    drawn as a ComplexHeatmap of the discriminating genera
Nothing is excluded; samples without a known collection year are left out of the PERMANOVA only.

    main.py --write-sbatch     write run.sbatch (16 CPU / 96 GB / 12 h), then: sbatch run.sbatch
    main.py                    run (inside the job)

Inputs   ../../metadata/2026-12-10-21-genus-table/genus_counts.tsv.gz
         ../../metadata/2026-12-11-23-microbiotypes/dmm/feature_filter.csv
         ../../metadata/2026-12-11-25-diet-aligned-microbiotypes/agp_metadata_cohort_microbiotype_final.tsv.gz
Outputs  ../../metadata/<step>/mcculloch/  genus_ppm.csv, tumap_coordinates_clusters.csv, tumap_model.uwot, cluster_agreement.csv,
                                          crosstab_phenograph_by_microbiotype.csv, permanova_microbiotype.csv, mwu_log2fc_by_microbiotype.csv,
                                          heatmap_log2fc_microbiotype.pdf, tumap_microbiotype_phenograph_upf.pdf
         ../../metadata/<step>/meta_input.csv, {commands.sh, report.md}
Options  --write-sbatch   write run.sbatch
         --report-only    skip Rscript when all six R outputs already exist; rebuild report.md from them
Run      cd AGP-analysis/scp/2026-12-11-26-mcculloch-ordination
         /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py --write-sbatch && sbatch run.sbatch
"""

import gzip
import os
import subprocess
import sys

import numpy as np
import pandas as pd

STEP = os.path.basename(os.getcwd())
PYTHON = os.environ.get("STEP_PYTHON", "/ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python")
RSCRIPT = os.environ.get("RSCRIPT", "/software/rhel9/manual/install/r/4.5.0/bin/Rscript")   # module r/4.5.0
COUNTS = "../../metadata/2026-12-10-21-genus-table/genus_counts.tsv.gz"
FILTER = "../../metadata/2026-12-11-23-microbiotypes/dmm/feature_filter.csv"
META = "../../metadata/2026-12-11-25-diet-aligned-microbiotypes/agp_metadata_cohort_microbiotype_final.tsv.gz"
OUT_DIR = f"../../metadata/{STEP}"
MC_DIR = os.path.join(OUT_DIR, "mcculloch")
THREADS = 16
PHENOGRAPH_K = 30
PERMUTATIONS = 999
YEAR_BINS = {"2012": "2012-2013", "2013": "2012-2013", "2022": "2022+", "2023": "2022+", "2024": "2022+", "2025": "2022+", "2026": "2022+"}

SBATCH = """#!/bin/bash
#SBATCH --job-name=agp26-mcculloch
#SBATCH --cluster=htc
#SBATCH --partition=htc
#SBATCH --cpus-per-task={threads}
#SBATCH --mem=96000
#SBATCH --time=12:00:00
#SBATCH --mail-user=sba50@pitt.edu
#SBATCH --mail-type=END,FAIL
#SBATCH --output={step_dir}/agp26-mcculloch_%j.out
#SBATCH --error={step_dir}/agp26-mcculloch_%j.err
# written by main.py --write-sbatch on {date}
cd {step_dir} || exit 1
export TMPDIR="${{SLURM_SCRATCH:-/tmp}}"
export OMP_NUM_THREADS=1
{python} main.py
"""


def write_sbatch():
    """Write run.sbatch in the current step folder from the SBATCH template (THREADS, this folder's absolute path, PYTHON, today's date) and print the sbatch
    command; nothing is submitted.
    """
    with open("run.sbatch", "w") as fh:
        fh.write(SBATCH.format(threads=THREADS, step_dir=os.path.abspath(os.getcwd()), python=PYTHON, date=pd.Timestamp.now().strftime("%Y-%m-%d")))
    print("wrote run.sbatch - submit with: sbatch run.sbatch")


def run(cmd, log):
    """Run `cmd` with subprocess, writing the command line and then the last 20 lines of its stdout (prefixed '# R: ') to `log`; exit with the stdout/stderr tails on
    a non-zero return code. Returns None.
    """
    log.write(" ".join(cmd) + "\n"); log.flush()
    r = subprocess.run(cmd, capture_output=True, text=True)
    log.write("".join(f"# R: {l}\n" for l in r.stdout.strip().splitlines()[-20:]))
    if r.returncode != 0:
        sys.exit(f"command failed: {' '.join(cmd)}\n{r.stdout[-1500:]}\n{r.stderr[-3000:]}")


def year_bin(y):
    """Map a collection year (any type) to its YEAR_BINS label; an unbinned all-digit year is returned as its own string, anything else as 'unknown'."""
    y = str(y)
    return YEAR_BINS.get(y, y if y.isdigit() else "unknown")


def main():
    """Prepare inputs for R, run tumap_phenograph_mcculloch.R, write the report from its tables."""
    for p in (COUNTS, FILTER, META, RSCRIPT, "tumap_phenograph_mcculloch.R"):
        if not os.path.exists(p):
            sys.exit(f"{p} not found - run steps 21, 23 and 25 first")
    os.makedirs(MC_DIR, exist_ok=True)
    log = open(os.path.join(OUT_DIR, "commands.sh"), "w")
    log.write(f"# commands run by scp/{STEP}/main.py\n")
    meta = pd.read_csv(META, sep="\t", dtype=str, keep_default_na=False)
    mi = meta[["sample_name", "microbiotype", "dmm_component", "upf_quartile", "hei_quartile", "collection_year", "bloom_pct", "reads_after_blooms"]].copy()
    mi["year_bin"] = mi["collection_year"].map(year_bin)
    mi["log10_depth"] = np.log10(pd.to_numeric(mi["reads_after_blooms"], errors="coerce"))
    mi = mi[mi["microbiotype"] != ""]
    meta_path = os.path.join(OUT_DIR, "meta_input.csv")
    mi[["sample_name", "microbiotype", "dmm_component", "upf_quartile", "hei_quartile", "year_bin", "bloom_pct", "log10_depth"]].to_csv(meta_path, index=False)
    counts_tsv = os.path.join(OUT_DIR, "genus_counts_input.tsv")
    with gzip.open(COUNTS, "rt") as fi, open(counts_tsv, "w") as fo:
        fo.write(fi.read())
    r_outputs = [os.path.join(MC_DIR, f) for f in ("cluster_agreement.csv", "permanova_microbiotype.csv", "mwu_log2fc_by_microbiotype.csv",
                                                    "crosstab_phenograph_by_microbiotype.csv", "tumap_coordinates_clusters.csv", "tumap_model.uwot")]
    if "--report-only" in sys.argv[1:] and all(os.path.exists(f) for f in r_outputs):
        # 2026-12-13: rebuild the report from an R run whose tables are complete but whose process ended non-zero
        # (noabx-all: the script file was replaced during the rename while R was still reading it; every table and
        # figure had been written). The R step is not repeated; the log records the skip.
        log.write("# --report-only: R outputs present, Rscript not re-run\n")
    else:
        run([RSCRIPT, "tumap_phenograph_mcculloch.R", counts_tsv, FILTER, meta_path, MC_DIR, str(THREADS), str(PHENOGRAPH_K), str(PERMUTATIONS)], log)
    os.remove(counts_tsv)

    agree = pd.read_csv(os.path.join(MC_DIR, "cluster_agreement.csv"))
    perm = pd.read_csv(os.path.join(MC_DIR, "permanova_microbiotype.csv"))
    mwu = pd.read_csv(os.path.join(MC_DIR, "mwu_log2fc_by_microbiotype.csv"))
    xt = pd.read_csv(os.path.join(MC_DIR, "crosstab_phenograph_by_microbiotype.csv"), index_col=0)
    coords = pd.read_csv(os.path.join(MC_DIR, "tumap_coordinates_clusters.csv"), dtype={"sample_name": str})
    pg_sizes = coords["phenograph"].value_counts()
    sig = mwu[(mwu["q_bh"] < 0.01) & (mwu["log2fc"].abs() >= 1)]
    types = sorted(mwu["microbiotype"].unique())
    top_lines = []
    for t in types:
        s = sig[sig["microbiotype"] == t].sort_values("log2fc", ascending=False)
        up = ", ".join(f"{r.genus} ({r.log2fc:+.1f})" for r in s[s["log2fc"] > 0].head(8).itertuples())
        dn = ", ".join(f"{r.genus} ({r.log2fc:+.1f})" for r in s[s["log2fc"] < 0].sort_values("log2fc").head(8).itertuples())
        top_lines.append(f"| {t} | {int((s['log2fc'] > 0).sum())} / {int((s['log2fc'] < 0).sum())} | {up} | {dn} |")
    lines = [
        "# Step 26 - McCulloch 2022 style ordination, Phenograph clusters and discriminating genera",
        "",
        f"Samples {len(coords):,}; features: step-23 set ({int(pd.read_csv(FILTER)['kept'].sum())} genera + other), log2(ppm + 1). tUMAP: uwot::tumap, n_neighbors 15, init spca, seed 2138. "
        f"Phenograph k = {PHENOGRAPH_K}. PERMANOVA: Bray-Curtis on log2 ppm, {PERMUTATIONS} permutations, marginal terms.",
        "",
        "## Phenograph clusters vs microbiotypes",
        f"Phenograph found {int(agree['n_phenograph_clusters'].iloc[0])} clusters (modularity {agree['modularity'].iloc[0]:.3f}); sizes " +
        ", ".join(f"{k} {v:,}" for k, v in pg_sizes.head(12).items()) + (" ..." if len(pg_sizes) > 12 else "") + ".",
        f"Adjusted Rand index: Phenograph vs DMM components {agree.loc[0, 'ari']:.3f}; Phenograph vs final microbiotypes {agree.loc[1, 'ari']:.3f}.",
        "",
        "| Phenograph cluster | n | " + " | ".join(xt.columns) + " (% of cluster) |",
        "|---|---|" + "---|" * len(xt.columns),
    ] + [f"| {idx} | {int(xt.loc[idx].sum()):,} | " + " | ".join(f"{100*xt.loc[idx, c]/xt.loc[idx].sum():.0f}" for c in xt.columns) + " |" for idx in xt.sum(axis=1).sort_values(ascending=False).index[:15]] + [
        "",
        "## PERMANOVA (marginal R2)",
        "| term | df | R2 | F | p |",
        "|---|---|---|---|---|",
    ] + [f"| {r.term} | {int(r.df)} | {r.R2:.4f} | {'' if pd.isna(r.F) else f'{r.F:.1f}'} | {'' if pd.isna(r.p) else r.p} |" for r in perm.itertuples()] + [
        f"(n = {int(perm['n'].iloc[0]):,} samples with a known collection year)",
        "",
        f"## Discriminating genera (MWU q < 0.01 and |log2FC| >= 1; {len(sig):,} genus-type pairs)",
        "| microbiotype | n up / down | enriched (log2FC) | depleted (log2FC) |",
        "|---|---|---|---|",
    ] + top_lines + [
        "",
        "Figures: `mcculloch/tumap_microbiotype_phenograph_upf.pdf`, `mcculloch/heatmap_log2fc_microbiotype.pdf`.",
        "",
        "## Outputs",
    ] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in ["mcculloch/", "meta_input.csv", "commands.sh"]]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    log.close()
    print(f"phenograph={int(agree['n_phenograph_clusters'].iloc[0])} ari_dmm={agree.loc[0,'ari']:.3f} ari_final={agree.loc[1,'ari']:.3f} sig_pairs={len(sig)} -> {OUT_DIR}/report.md")


if __name__ == "__main__":
    if "--write-sbatch" in sys.argv[1:]:
        write_sbatch()
    else:
        main()
