#!/usr/bin/env python3
"""
Step 19: rarefy the Greengenes2 table once, to a fixed depth.

The one decision here is the depth. SAMPLING_DEPTH = 1,250 reads is the McDonald et al. 2018
American Gut value: every cohort sample has at least 1,256 non-bloom GG2 reads (steps 17-18),
so no sample is lost and alpha/beta diversity become comparable with the published AGP work.
The price is resolution - the median sample has ~12,000 reads - so a higher-depth sensitivity
rarefaction can be added later as its own step without touching this one. Rarefaction is
subsampling without replacement (qiime feature-table rarefy); ASVs that receive no reads in any
sample afterwards disappear from the table, and the report counts them. The subsample is random
and this QIIME 2 version exposes no seed for it, so the rarefied table is saved and every later
step reads that saved table rather than rarefying again.

    main.py --write-sbatch     write run.sbatch (4 CPU / 32 GB / 2 h), then: sbatch run.sbatch
    main.py                    run (inside the job, or interactively on a node with ~16 GB)

Inputs   ../../metadata/2026-12-10-18-greengenes2/table_gg2.qza
Outputs  ../../metadata/<step>/table_rarefied_d1250.qza          FeatureTable[Frequency], every sample at 1,250 reads
         ../../metadata/<step>/table_rarefied_d1250.biom         the same, exported
         ../../metadata/<step>/{commands.sh, report.md}
Run      cd AGP-analysis/scp/2026-12-10-19-rarefaction
         /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python main.py --write-sbatch && sbatch run.sbatch
"""

import os
import shutil
import subprocess
import sys

import numpy as np
import pandas as pd

STEP = os.path.basename(os.getcwd())
ENV = os.environ.get("QIIME_ENV", "/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10")
QIIME = os.path.join(ENV, "bin", "qiime")
TABLE = "../../metadata/2026-12-10-18-greengenes2/table_gg2.qza"
OUT_DIR = f"../../metadata/{STEP}"

SAMPLING_DEPTH = 1250      # McDonald et al. 2018

SBATCH = """#!/bin/bash
#SBATCH --job-name=agp19-rarefy
#SBATCH --cluster=htc
#SBATCH --partition=htc
#SBATCH --cpus-per-task=4
#SBATCH --mem=32000
#SBATCH --time=02:00:00
#SBATCH --mail-user=sba50@pitt.edu
#SBATCH --mail-type=END,FAIL
#SBATCH --output={step_dir}/agp19-rarefy_%j.out
#SBATCH --error={step_dir}/agp19-rarefy_%j.err
# written by main.py --write-sbatch on {date}
cd {step_dir} || exit 1
export TMPDIR="${{SLURM_SCRATCH:-/tmp}}"
{python} main.py
"""


def write_sbatch():
    """Write run.sbatch in the current step folder from the SBATCH template (this folder, the env python, today's
    date) and print the submit command. Nothing is submitted."""
    with open("run.sbatch", "w") as fh:
        fh.write(SBATCH.format(step_dir=os.path.abspath(os.getcwd()), python=os.path.join(ENV, "bin", "python"),
                               date=pd.Timestamp.now().strftime("%Y-%m-%d")))
    print("wrote run.sbatch - submit with: sbatch run.sbatch")


def run(cmd, log):
    """Append the command line to log, run it with subprocess and exit with the tail of its stderr if it fails."""
    log.write(" ".join(cmd) + "\n"); log.flush()
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"command failed: {' '.join(cmd)}\n{r.stderr[-3000:]}")


def export_biom(qza, dest, log):
    """qiime tools export the FeatureTable artifact qza, move its feature-table.biom to dest and remove the
    temporary export folder; commands go to log."""
    out = qza + ".export"
    shutil.rmtree(out, ignore_errors=True)
    run([QIIME, "tools", "export", "--input-path", qza, "--output-path", out], log)
    shutil.move(os.path.join(out, "feature-table.biom"), dest)
    shutil.rmtree(out, ignore_errors=True)


def main():
    """Rarefy and report.

    Steps
    1. Export the step-18 table to read depths and ASV counts before rarefaction.
    2. qiime feature-table rarefy at SAMPLING_DEPTH -> table_rarefied_d<depth>.qza; export to BIOM.
    3. Report: samples and ASVs before/after, samples dropped (should be none), ASVs lost, reads.
    """
    if not os.path.exists(TABLE):
        sys.exit(f"{TABLE} not found - run step 18 first, and run this from scp/{STEP}")
    if not os.path.exists(QIIME):
        sys.exit(f"{QIIME} not found")
    os.makedirs(OUT_DIR, exist_ok=True)
    log = open(os.path.join(OUT_DIR, "commands.sh"), "w")
    log.write(f"# qiime commands run by scp/{STEP}/main.py\n")
    from biom import load_table

    before_biom = os.path.join(OUT_DIR, "table_gg2_input.biom")
    export_biom(TABLE, before_biom, log)
    before = load_table(before_biom)
    depths = pd.Series(before.sum(axis="sample"), index=before.ids())
    os.remove(before_biom)

    out_qza = os.path.join(OUT_DIR, f"table_rarefied_d{SAMPLING_DEPTH}.qza")
    out_biom = os.path.join(OUT_DIR, f"table_rarefied_d{SAMPLING_DEPTH}.biom")
    run([QIIME, "feature-table", "rarefy", "--i-table", TABLE, "--p-sampling-depth", str(SAMPLING_DEPTH),
         "--o-rarefied-table", out_qza], log)
    export_biom(out_qza, out_biom, log)
    after = load_table(out_biom)
    after_depths = pd.Series(after.sum(axis="sample"), index=after.ids())
    dropped = sorted(set(depths.index) - set(after.ids()))
    below = int((depths < SAMPLING_DEPTH).sum())
    n_asv_before, n_asv_after = len(before.ids(axis="observation")), len(after.ids(axis="observation"))
    prev_after = pd.Series(after.pa(inplace=False).sum(axis="observation"), index=after.ids(axis="observation"))

    lines = [
        f"# Step {STEP.split('-')[3]} - rarefaction at {SAMPLING_DEPTH:,} reads",
        "",
        f"Rule: `qiime feature-table rarefy --p-sampling-depth {SAMPLING_DEPTH}` (subsampling without replacement; samples below the depth "
        "are dropped by the command). Depth = McDonald et al. 2018. Commands in `commands.sh`.",
        "",
        "| | samples | ASVs | reads |",
        "|---|---|---|---|",
        f"| step-18 table | {len(depths):,} | {n_asv_before:,} | {depths.sum():,.0f} |",
        f"| rarefied | {len(after_depths):,} | {n_asv_after:,} | {after_depths.sum():,.0f} |",
        "",
        f"Samples below {SAMPLING_DEPTH:,} reads before rarefaction: {below:,}; samples dropped: {len(dropped):,}"
        + (f" ({', '.join(dropped[:10])})" if dropped else "") + ".",
        f"Depth before rarefaction: min {depths.min():,.0f}, median {depths.median():,.0f}, max {depths.max():,.0f}; "
        f"every retained sample now has exactly {int(after_depths.min()):,}-{int(after_depths.max()):,} reads.",
        f"ASVs with no reads left after subsampling: {n_asv_before - n_asv_after:,} ({100 * (n_asv_before - n_asv_after) / n_asv_before:.1f}%); "
        f"of the retained ASVs, {int((prev_after == 1).sum()):,} occur in a single sample.",
        "",
        "## Outputs",
        f"- {os.path.abspath(out_qza)}",
        f"- {os.path.abspath(out_biom)}",
    ]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    log.close()
    print(f"samples={len(after_depths)} dropped={len(dropped)} asvs={n_asv_after} (from {n_asv_before}) depth={SAMPLING_DEPTH} -> {out_qza}")


if __name__ == "__main__":
    if "--write-sbatch" in sys.argv[1:]:
        write_sbatch()
    else:
        main()
