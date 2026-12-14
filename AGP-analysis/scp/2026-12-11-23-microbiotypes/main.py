#!/usr/bin/env python3
"""
Step 23: microbiotypes - discrete community types of the AGP cohort, fitted on the genus table.

The decision of this step is how community types are defined, because the fitted model is what
the other cohorts (PRIMM, UPMC) will be *assigned to* in the cohort-comparison pipeline - the
model travels, the features never do. Choices, each on record in the report:
  * input: step-21 unrarefied genus counts (9,127 samples); genera present in >= MIN_PREVALENCE
    of samples are kept, the rest pooled into one "other" feature so every sample's read total is
    conserved (no rarefaction, no transform: the DMM is a count model)
  * primary model: Dirichlet-multinomial mixtures (Holmes, Harris & Quince 2012, PLoS ONE 7:e30126;
    R DirichletMultinomial), K = 1..K_MAX, K chosen by the Laplace approximation to the model
    evidence (BIC and AIC also reported); samples with maximum posterior < 0.8 flagged "intermediate"
  * cross-check: PAM on Bray-Curtis and Jensen-Shannon distances of genus proportions (the
    Arumugam et al. 2011 enterotype procedure) with Calinski-Harabasz, silhouette and prediction
    strength; agreement with the DMM assignment as adjusted Rand index
  * stability: DMM refit at the chosen K on N_BOOT 80% subsamples, ARI against the full fit
  * nuisance check: cross-tabulation of microbiotype against collection-year bin, bloom-% tertile
    and depth tertile (step 22 covariates), so a type that is a technical artefact is visible here
R: cluster module r/4.5.0 (DirichletMultinomial, cluster, fpc, vegan present), absolute path in
run.sbatch because batch shells have no Lmod.

    main.py --write-sbatch     write run.sbatch (16 CPU / 64 GB / 24 h), then: sbatch run.sbatch
    main.py                    run (inside the job)

Inputs   ../../metadata/2026-12-10-21-genus-table/genus_counts.tsv.gz
         ../../metadata/2026-12-10-20-core-diversity/agp_metadata_cohort_diversity.tsv.gz  (or step 17's agp_metadata_cohort_depth.tsv.gz in a sensitivity branch)
Outputs  ../../metadata/<step>/dmm/  feature_filter.csv, dmm_fit_statistics.csv, dmm_fits_all_K.rds, dmm_fit_bestK.rds,
                                   sample_microbiotype.csv, microbiotype_drivers.csv, pam_cross_check.csv,
                                   prediction_strength_jsd.csv, bootstrap_ari.csv
         ../../metadata/<step>/agp_metadata_cohort_microbiotype.tsv.gz   step-20 metadata + microbiotype, posterior_max, intermediate
         ../../metadata/<step>/microbiotype_by_covariate.csv             cross-tabs with year bin / bloom tertile / depth tertile
         ../../metadata/<step>/{variable_codebook.md, variable_codebook.csv, commands.sh, report.md}
Run      cd AGP-analysis/scp/2026-12-11-23-microbiotypes
         /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py --write-sbatch && sbatch run.sbatch
"""

import gzip
import os
import subprocess
import sys

import numpy as np
import pandas as pd

STEP = os.path.basename(os.getcwd())
sys.path.insert(0, "../lib")
try:
    from codebook.main import write_variable_codebook
except ModuleNotFoundError:
    sys.exit(f"../lib/codebook/main.py not found - run this from inside scp/{STEP}")

PYTHON = os.environ.get("STEP_PYTHON", "/ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python")
RSCRIPT = os.environ.get("RSCRIPT", "/software/rhel9/manual/install/r/4.5.0/bin/Rscript")   # module r/4.5.0
COUNTS = "../../metadata/2026-12-10-21-genus-table/genus_counts.tsv.gz"
META20 = "../../metadata/2026-12-10-20-core-diversity/agp_metadata_cohort_diversity.tsv.gz"
META17 = "../../metadata/2026-12-09-17-min-depth-after-blooms/agp_metadata_cohort_depth.tsv.gz"
# the step-20 table (cohort + alpha diversity) when step 20 was run in this tree, else the step-17 table (same samples,
# same covariates: collection_year, bloom_pct, reads_after_blooms) - the sensitivity branches do not run steps 19-20 (2026-12-13)
META = META20 if os.path.exists(META20) else META17
OUT_DIR = f"../../metadata/{STEP}"
DMM_DIR = os.path.join(OUT_DIR, "dmm")
MIN_PREVALENCE = 0.10
K_MAX = 10
N_BOOT = 50
THREADS = 16
SEED = 20261211
YEAR_BINS = {"2012": "2012-2013", "2013": "2012-2013", "2022": "2022+", "2023": "2022+", "2024": "2022+", "2025": "2022+", "2026": "2022+"}

SBATCH = """#!/bin/bash
#SBATCH --job-name=agp23-dmm
#SBATCH --cluster=htc
#SBATCH --partition=htc
#SBATCH --cpus-per-task={threads}
#SBATCH --mem=64000
#SBATCH --time=24:00:00
#SBATCH --mail-user=sba50@pitt.edu
#SBATCH --mail-type=END,FAIL
#SBATCH --output={step_dir}/agp23-dmm_%j.out
#SBATCH --error={step_dir}/agp23-dmm_%j.err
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
        fh.write(SBATCH.format(threads=THREADS, step_dir=os.path.abspath(os.getcwd()), python=PYTHON,
                               date=pd.Timestamp.now().strftime("%Y-%m-%d")))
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
    """Unzip counts for R, run dmm.R, join assignments to the metadata, cross-tab against nuisance, report."""
    for p in (COUNTS, META, RSCRIPT, "dmm.R"):
        if not os.path.exists(p):
            sys.exit(f"{p} not found")
    os.makedirs(DMM_DIR, exist_ok=True)
    log = open(os.path.join(OUT_DIR, "commands.sh"), "w")
    log.write(f"# commands run by scp/{STEP}/main.py\n")

    counts_tsv = os.path.join(OUT_DIR, "genus_counts_input.tsv")
    with gzip.open(COUNTS, "rt") as fi, open(counts_tsv, "w") as fo:
        fo.write(fi.read())
    run([RSCRIPT, "dmm.R", counts_tsv, DMM_DIR, str(MIN_PREVALENCE), str(K_MAX), str(N_BOOT), str(THREADS), str(SEED)], log)
    os.remove(counts_tsv)

    fit = pd.read_csv(os.path.join(DMM_DIR, "dmm_fit_statistics.csv"))
    assign = pd.read_csv(os.path.join(DMM_DIR, "sample_microbiotype.csv"), dtype={"sample_name": str})
    drivers = pd.read_csv(os.path.join(DMM_DIR, "microbiotype_drivers.csv"))
    pam = pd.read_csv(os.path.join(DMM_DIR, "pam_cross_check.csv"))
    boot = pd.read_csv(os.path.join(DMM_DIR, "bootstrap_ari.csv"))
    filt = pd.read_csv(os.path.join(DMM_DIR, "feature_filter.csv"))
    ps_path = os.path.join(DMM_DIR, "prediction_strength_jsd.csv")
    ps = pd.read_csv(ps_path) if os.path.exists(ps_path) else pd.DataFrame(columns=["K", "prediction_strength"])
    k_best = int(fit.loc[fit["laplace"].idxmin(), "K"])
    types = sorted(assign["microbiotype"].unique(), key=lambda s: int(s[2:]))

    # metadata join
    meta = pd.read_csv(META, sep="\t", dtype=str, keep_default_na=False)
    a = assign.set_index("sample_name")
    meta["microbiotype"] = meta["sample_name"].map(a["microbiotype"]).fillna("")
    meta["microbiotype_posterior_max"] = meta["sample_name"].map(a["posterior_max"]).map(lambda x: "" if pd.isna(x) else f"{x:.4f}")
    meta["microbiotype_intermediate"] = meta["sample_name"].map(a["intermediate"]).map(lambda x: "" if pd.isna(x) else str(bool(x)))
    meta_out = os.path.join(OUT_DIR, "agp_metadata_cohort_microbiotype.tsv.gz")
    with gzip.open(meta_out, "wt", newline="") as fh:
        meta.to_csv(fh, sep="\t", index=False)
    n_populated, n_empty = write_variable_codebook(
        meta, os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
        title="AGP metadata codebook - cohort with microbiotype", subset=meta["has_ffq"].str.lower().eq("true"), subset_label="FFQ respondents")

    # nuisance cross-tabs
    m = meta[meta["microbiotype"] != ""].copy()
    m["year_bin"] = m["collection_year"].map(year_bin)
    for col, name in (("bloom_pct", "bloom_tertile"), ("reads_after_blooms", "depth_tertile")):
        v = pd.to_numeric(m[col], errors="coerce")
        m[name] = pd.qcut(v, 3, labels=["low", "mid", "high"]).astype(str)
    rows = []
    for strat in ("year_bin", "bloom_tertile", "depth_tertile"):
        ct = pd.crosstab(m[strat], m["microbiotype"])
        pct = ct.div(ct.sum(axis=1), axis=0) * 100
        for lev in ct.index:
            rows.append({"stratum": strat, "level": lev, "n": int(ct.loc[lev].sum()), **{f"pct_{t}": round(float(pct.loc[lev, t]), 1) for t in types}})
    xt = pd.DataFrame(rows)
    xt.to_csv(os.path.join(OUT_DIR, "microbiotype_by_covariate.csv"), index=False)

    # report
    sizes = assign["microbiotype"].value_counts()
    n_inter = int(assign["intermediate"].sum())
    top_drivers = []
    for t in types:
        k = t[2:]
        d = drivers.sort_values(f"log2fc_MT{k}", ascending=False)
        d = d[d[f"observed_mean_MT{k}"] >= 0.005].head(6)
        top_drivers.append(f"| {t} | " + ", ".join(f"{r.feature.split(';')[-1]} ({100*getattr(r, f'observed_mean_MT{k}'):.1f}%, log2FC {getattr(r, f'log2fc_MT{k}'):+.2f})" for r in d.itertuples()) + " |")
    pam_best = pam[pam["K"] == k_best]
    lines = [
        f"# Step 23 - microbiotypes (Dirichlet-multinomial mixtures on genus counts)",
        "",
        f"Input: step-21 genus counts, {len(assign):,} samples; {int(filt['kept'].sum())} of {len(filt)} lineages with prevalence >= {MIN_PREVALENCE:.0%} kept, "
        f"the rest pooled as `other`. DMM K = 1..{K_MAX}, K chosen by Laplace; seed {SEED}; {N_BOOT} bootstrap refits (80% subsamples).",
        "",
        "## Model selection",
        "| K | Laplace | BIC | AIC |",
        "|---|---|---|---|",
    ] + [f"| {int(r.K)} | {r.laplace:,.0f} | {r.bic:,.0f} | {r.aic:,.0f} |" for r in fit.itertuples()] + [
        "",
        f"**Chosen K = {k_best}** (minimum Laplace). Sizes: " + ", ".join(f"{t} {sizes.get(t, 0):,}" for t in types) +
        f". Intermediate samples (max posterior < 0.8): {n_inter:,} ({100*n_inter/len(assign):.1f}%).",
        "",
        "## Driver genera per microbiotype (observed mean abundance, log2 fold change of the fitted component vs the cohort mean; genera >= 0.5%)",
        "| microbiotype | top genera |",
        "|---|---|",
    ] + top_drivers + [
        "",
        "## Cross-check: PAM on genus proportions (prediction strength on a seeded 2,000-sample subsample, 10 repeats)",
        "| K | CH Bray | silhouette Bray | CH JSD | silhouette JSD | prediction strength JSD |",
        "|---|---|---|---|---|---|",
    ] + [f"| {int(r.K)} | {r.ch_bray:,.0f} | {r.sil_bray:.3f} | {r.ch_jsd:,.0f} | {r.sil_jsd:.3f} | "
         f"{ps.loc[ps['K'] == r.K, 'prediction_strength'].squeeze() if (ps['K'] == r.K).any() else float('nan'):.3f} |" for r in pam.itertuples()] + [
        "",
        f"Agreement of PAM at K = {k_best} with the DMM assignment (ARI): Bray-Curtis {pam_best['ari_pam_bray_vs_dmm'].squeeze():.3f}, "
        f"Jensen-Shannon {pam_best['ari_pam_jsd_vs_dmm'].squeeze():.3f}.",
        "",
        f"## Stability: bootstrap ARI vs the full fit (n = {int(boot['ari'].notna().sum())}): median {boot['ari'].median():.3f}, "
        f"IQR {boot['ari'].quantile(.25):.3f}-{boot['ari'].quantile(.75):.3f}, min {boot['ari'].min():.3f}",
        "",
        "## Microbiotype composition by technical stratum (% of samples in the stratum)",
        "| stratum | level | n | " + " | ".join(types) + " |",
        "|---|---|---|" + "---|" * len(types),
    ] + [f"| {r['stratum']} | {r['level']} | {r['n']:,} | " + " | ".join(f"{r[f'pct_{t}']}" for t in types) + " |" for _, r in xt.iterrows()] + [
        "",
        "A microbiotype whose share swings strongly across year bins or bloom tertiles is suspect; the covariates stay in every later model regardless.",
        "",
        f"- variables with data: {n_populated}; empty: {n_empty}",
        "",
        "## Outputs",
    ] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
         ["dmm/", "agp_metadata_cohort_microbiotype.tsv.gz", "microbiotype_by_covariate.csv", "variable_codebook.md", "commands.sh"]]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    log.close()
    print(f"K={k_best} sizes={dict(sizes)} intermediate={n_inter} boot_ari_median={boot['ari'].median():.3f} -> {OUT_DIR}/report.md")


if __name__ == "__main__":
    if "--write-sbatch" in sys.argv[1:]:
        write_sbatch()
    else:
        main()
