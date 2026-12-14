#!/usr/bin/env python3
"""
Step 22: PERMANOVA of the step-20 distance matrices against the technical covariates.

Before any biological question is asked, this step puts on record how much of the community
variation is attributable to nuisance: collection year (the AGP spans 2013-2019 and several
protocol changes), the per-sample bloom share (the room-temperature shipping signal removed in
step 16) and log10 sequencing depth after bloom removal. vegan::adonis2 is run on each step-20
distance matrix with marginal tests (`by = "margin"`: each term adjusted for the others) and once
for the whole model; 999 permutations, fixed seed. Samples without a collection year are dropped
from this test only, and counted. Whatever the R2 values turn out to be, the three terms are
covariates in every later model; this step just sizes them.

R comes from the cluster module r/4.5.0 (vegan 2.7.3), called by absolute path because batch
shells have no Lmod. `qiime diversity adonis` (the original plan inside step 20) failed in its
R wrapper at the end of job 12471910; this step replaces it with a script that is on record.

    main.py --write-sbatch     write run.sbatch (16 CPU / 64 GB / 8 h), then: sbatch run.sbatch
    main.py                    run (inside the job)

Inputs   ../../metadata/2026-12-10-20-core-diversity/beta/<metric>_distance_matrix.qza   (4 metrics)
         ../../metadata/2026-12-10-20-core-diversity/qiime_metadata.tsv
         permanova.R (this folder)
Outputs  ../../metadata/<step>/<metric>_distance_matrix.tsv      exported matrices (kept for later steps)
         ../../metadata/<step>/permanova_<metric>.csv
         ../../metadata/<step>/permanova_technical_covariates.csv   all metrics stacked
         ../../metadata/<step>/{commands.sh, report.md}
Run      cd AGP-analysis/scp/2026-12-10-22-technical-permanova
         /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python main.py --write-sbatch && sbatch run.sbatch
"""

import os
import shutil
import subprocess
import sys

import pandas as pd

STEP = os.path.basename(os.getcwd())
ENV = os.environ.get("QIIME_ENV", "/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10")
QIIME = os.path.join(ENV, "bin", "qiime")
os.environ["PATH"] = os.path.join(ENV, "bin") + os.pathsep + os.environ.get("PATH", "")
RSCRIPT = os.environ.get("RSCRIPT", "/software/rhel9/manual/install/r/4.5.0/bin/Rscript")   # module r/4.5.0, vegan 2.7.3
BETA_DIR = "../../metadata/2026-12-10-20-core-diversity/beta"
META = "../../metadata/2026-12-10-20-core-diversity/qiime_metadata.tsv"
OUT_DIR = f"../../metadata/{STEP}"
METRICS = ["unweighted_unifrac", "weighted_unifrac", "bray_curtis", "jaccard"]
FORMULA = "collection_year+bloom_pct+log10_depth"
PERMUTATIONS = 999
THREADS = 16

SBATCH = """#!/bin/bash
#SBATCH --job-name=agp22-permanova
#SBATCH --cluster=htc
#SBATCH --partition=htc
#SBATCH --cpus-per-task={threads}
#SBATCH --mem=64000
#SBATCH --time=08:00:00
#SBATCH --mail-user=sba50@pitt.edu
#SBATCH --mail-type=END,FAIL
#SBATCH --output={step_dir}/agp22-permanova_%j.out
#SBATCH --error={step_dir}/agp22-permanova_%j.err
# written by main.py --write-sbatch on {date}
cd {step_dir} || exit 1
export TMPDIR="${{SLURM_SCRATCH:-/tmp}}"
export OMP_NUM_THREADS=1
{python} main.py
"""


def write_sbatch():
    """Write run.sbatch in the current step folder from the SBATCH template (THREADS, this folder's absolute path, the ENV python, today's date) and print the sbatch
    command; nothing is submitted.
    """
    with open("run.sbatch", "w") as fh:
        fh.write(SBATCH.format(threads=THREADS, step_dir=os.path.abspath(os.getcwd()), python=os.path.join(ENV, "bin", "python"),
                               date=pd.Timestamp.now().strftime("%Y-%m-%d")))
    print("wrote run.sbatch - submit with: sbatch run.sbatch")


def run(cmd, log):
    """Run `cmd` with subprocess after writing the command line to `log`; exit with the stdout/stderr tails on a non-zero return code, otherwise return the captured
    stdout.
    """
    log.write(" ".join(cmd) + "\n"); log.flush()
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"command failed: {' '.join(cmd)}\n{r.stdout[-1500:]}\n{r.stderr[-3000:]}")
    return r.stdout


def main():
    """Export each distance matrix, run permanova.R on it, stack the results, write the report."""
    for p in [META, RSCRIPT, "permanova.R"] + [os.path.join(BETA_DIR, f"{m}_distance_matrix.qza") for m in METRICS]:
        if not os.path.exists(p):
            sys.exit(f"{p} not found")
    os.makedirs(OUT_DIR, exist_ok=True)
    log = open(os.path.join(OUT_DIR, "commands.sh"), "w")
    log.write(f"# commands run by scp/{STEP}/main.py\n")
    md = pd.read_csv(META, sep="\t", dtype=str)
    n_md = len(md)
    n_year_missing = int(md["collection_year"].isin(["", "unknown"]).sum() + md["collection_year"].isna().sum())

    frames = []
    for m in METRICS:
        tsv = os.path.join(OUT_DIR, f"{m}_distance_matrix.tsv")
        if not os.path.exists(tsv):
            out = tsv + ".export"
            run([QIIME, "tools", "export", "--input-path", os.path.join(BETA_DIR, f"{m}_distance_matrix.qza"), "--output-path", out], log)
            shutil.move(os.path.join(out, "distance-matrix.tsv"), tsv)
            shutil.rmtree(out, ignore_errors=True)
        else:
            log.write(f"# {tsv} exists - reused\n")
        csv = os.path.join(OUT_DIR, f"permanova_{m}.csv")
        run([RSCRIPT, "permanova.R", tsv, META, FORMULA, str(PERMUTATIONS), str(THREADS), csv], log)
        r = pd.read_csv(csv)
        r.insert(0, "metric", m)
        frames.append(r)
    res = pd.concat(frames, ignore_index=True)
    res.to_csv(os.path.join(OUT_DIR, "permanova_technical_covariates.csv"), index=False)

    n_used = int(res["n_samples"].iloc[0]); n_drop = int(res["n_dropped_missing_covariate"].iloc[0])
    marg = res[(res["by"] == "margin") & (~res["term"].isin(["Residual", "Total"]))]
    model = res[(res["by"] == "model") & (res["term"] == "Model")]
    lines = [
        f"# Step 22 - PERMANOVA of technical covariates (vegan::adonis2, {PERMUTATIONS} permutations, seed 20261210)",
        "",
        f"Formula: `~ {FORMULA}` (collection_year as a factor). Metadata rows {n_md:,}; samples with a missing covariate "
        f"(collection year unknown: {n_year_missing:,}) dropped from this test only: {n_drop:,}; samples tested {n_used:,}.",
        "",
        "## Whole model",
        "| metric | df | R2 | F | p |",
        "|---|---|---|---|---|",
    ] + [f"| {r.metric} | {int(r.df)} | {r.R2:.4f} | {r.F:.2f} | {r.p} |" for r in model.itertuples()] + [
        "",
        "## Marginal terms (each adjusted for the other two)",
        "| metric | term | df | R2 | F | p |",
        "|---|---|---|---|---|---|",
    ] + [f"| {r.metric} | {r.term} | {int(r.df)} | {r.R2:.4f} | {r.F:.2f} | {r.p} |" for r in marg.itertuples()] + [
        "",
        "R2 is the share of community variation attributable to shipping/sequencing nuisance; the three terms are covariates in every later model whatever their size.",
        "",
        "## Outputs",
    ] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
         ["permanova_technical_covariates.csv"] + [f"permanova_{m}.csv" for m in METRICS] + [f"{m}_distance_matrix.tsv" for m in METRICS] + ["commands.sh"]]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    log.close()
    print(f"tested={n_used} dropped={n_drop} model_R2=" + ", ".join(f"{r.metric} {r.R2:.4f}" for r in model.itertuples()) + f" -> {OUT_DIR}/report.md")


if __name__ == "__main__":
    if "--write-sbatch" in sys.argv[1:]:
        write_sbatch()
    else:
        main()
