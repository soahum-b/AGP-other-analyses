#!/usr/bin/env python3
"""
Step 21: collapse the unrarefied Greengenes2 ASV table to genus.

Taxon-level analyses (microbiotypes, enterosignatures, genus associations with diet, socio-economic
factors and outcomes) use the full-depth table, not the 1,250-read rarefied one: rarefying discards
~93% of the reads of the median sample, and the compositional methods downstream (DMM, NMF, CLR models)
handle unequal depth themselves. The GG2 taxonomy strings of step 18 are collapsed with
`qiime taxa collapse --p-level 6`, which is the same command the shotgun cohorts use (PRIMM step 4),
so a genus means the same thing in every cohort. Nothing is filtered here: every ASV keeps its reads,
ASVs classified only to a higher rank stay as their own partial lineage (d__...;f__X;g__), and the
report says how many reads that is. Prevalence or abundance filters belong to the step that needs them.

    main.py --write-sbatch     write run.sbatch (4 CPU / 32 GB / 2 h), then: sbatch run.sbatch
    main.py                    run (inside the job)

Inputs   ../../metadata/2026-12-10-18-greengenes2/table_gg2.qza           unrarefied GG2 table (step 18)
         ../../metadata/2026-12-10-18-greengenes2/taxonomy_gg2.qza        GG2 taxonomy of its ASVs
         ../../metadata/2026-12-09-17-min-depth-after-blooms/agp_metadata_cohort_depth.tsv.gz
Outputs  ../../metadata/<step>/genus_table.qza                 FeatureTable[Frequency] at level 6
         ../../metadata/<step>/genus_table.biom                 exported
         ../../metadata/<step>/genus_counts.tsv.gz              genera x samples, read counts
         ../../metadata/<step>/genus_relative_abundance.tsv.gz  the same as proportions of each sample's reads
         ../../metadata/<step>/genus_summary.csv                per genus: lineage, reads, share of reads, prevalence, mean/median relative abundance
         ../../metadata/<step>/{commands.sh, report.md}
Run      cd AGP-analysis/scp/2026-12-10-21-genus-table
         /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python main.py --write-sbatch && sbatch run.sbatch
"""

import gzip
import os
import shutil
import subprocess
import sys

import numpy as np
import pandas as pd

STEP = os.path.basename(os.getcwd())
ENV = os.environ.get("QIIME_ENV", "/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10")
QIIME = os.path.join(ENV, "bin", "qiime")
os.environ["PATH"] = os.path.join(ENV, "bin") + os.pathsep + os.environ.get("PATH", "")
TABLE = "../../metadata/2026-12-10-18-greengenes2/table_gg2.qza"
TAXONOMY = "../../metadata/2026-12-10-18-greengenes2/taxonomy_gg2.qza"
META = "../../metadata/2026-12-09-17-min-depth-after-blooms/agp_metadata_cohort_depth.tsv.gz"
OUT_DIR = f"../../metadata/{STEP}"
LEVEL = 6   # genus

SBATCH = """#!/bin/bash
#SBATCH --job-name=agp21-genus
#SBATCH --cluster=htc
#SBATCH --partition=htc
#SBATCH --cpus-per-task=4
#SBATCH --mem=32000
#SBATCH --time=02:00:00
#SBATCH --mail-user=sba50@pitt.edu
#SBATCH --mail-type=END,FAIL
#SBATCH --output={step_dir}/agp21-genus_%j.out
#SBATCH --error={step_dir}/agp21-genus_%j.err
# written by main.py --write-sbatch on {date}
cd {step_dir} || exit 1
export TMPDIR="${{SLURM_SCRATCH:-/tmp}}"
{python} main.py
"""


def write_sbatch():
    """Write run.sbatch in the current step folder from the SBATCH template (this folder's absolute path, the ENV python, today's date) and print the sbatch command;
    nothing is submitted.
    """
    with open("run.sbatch", "w") as fh:
        fh.write(SBATCH.format(step_dir=os.path.abspath(os.getcwd()), python=os.path.join(ENV, "bin", "python"),
                               date=pd.Timestamp.now().strftime("%Y-%m-%d")))
    print("wrote run.sbatch - submit with: sbatch run.sbatch")


def run(cmd, log):
    """Run `cmd` with subprocess after writing the command line to `log`; exit with the stderr tail on a non-zero return code. Returns None."""
    log.write(" ".join(cmd) + "\n"); log.flush()
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"command failed: {' '.join(cmd)}\n{r.stderr[-3000:]}")


def export_biom(qza, dest, log):
    """Export the QIIME 2 artifact `qza` with `qiime tools export` into a temporary <qza>.export folder, move its feature-table.biom to `dest` and remove the folder;
    the command goes through run() with `log`.
    """
    out = qza + ".export"
    run([QIIME, "tools", "export", "--input-path", qza, "--output-path", out], log)
    shutil.move(os.path.join(out, "feature-table.biom"), dest)
    shutil.rmtree(out, ignore_errors=True)


def main():
    """Collapse to genus with qiime, export, write counts / proportions / per-genus summary / report."""
    for p in (TABLE, TAXONOMY, META):
        if not os.path.exists(p):
            sys.exit(f"{p} not found - run the earlier steps first")
    if not os.path.exists(QIIME):
        sys.exit(f"{QIIME} not found")
    os.makedirs(OUT_DIR, exist_ok=True)
    log = open(os.path.join(OUT_DIR, "commands.sh"), "w")
    log.write(f"# qiime commands run by scp/{STEP}/main.py\n")
    from biom import load_table

    qza = os.path.join(OUT_DIR, "genus_table.qza")
    run([QIIME, "taxa", "collapse", "--i-table", TABLE, "--i-taxonomy", TAXONOMY, "--p-level", str(LEVEL), "--o-collapsed-table", qza], log)
    biom_path = os.path.join(OUT_DIR, "genus_table.biom")
    export_biom(qza, biom_path, log)

    t = load_table(biom_path)
    n_samples, n_genera = len(t.ids()), len(t.ids(axis="observation"))
    counts = pd.DataFrame(t.matrix_data.toarray(), index=t.ids(axis="observation"), columns=t.ids()).astype(np.int64)
    counts.index.name = "lineage"
    depth = counts.sum(axis=0)
    rel = counts.div(depth, axis=1)
    counts.to_csv(os.path.join(OUT_DIR, "genus_counts.tsv.gz"), sep="\t")
    rel.round(8).to_csv(os.path.join(OUT_DIR, "genus_relative_abundance.tsv.gz"), sep="\t")

    # collapsing must conserve reads: compare with the step-18 per-sample GG2 depth
    reads_in = pd.read_csv("../../metadata/2026-12-10-18-greengenes2/sample_read_depth_gg2.csv", dtype={"sample_name": str}).set_index("sample_name")["reads_gg2"]
    reads_in = reads_in.reindex(depth.index)
    conserved = bool(np.allclose(reads_in.values, depth.values))

    # per-genus summary
    ranks = counts.index.to_series().str.split(";")
    genus = ranks.map(lambda r: r[-1].strip() if len(r) >= LEVEL else "")
    has_genus = genus.str.len().gt(3)          # "g__" alone (or missing) = not classified to genus
    summ = pd.DataFrame({
        "lineage": counts.index,
        "genus": genus.values,
        "classified_to_genus": has_genus.values,
        "reads": counts.sum(axis=1).values,
    }, index=counts.index)
    summ["pct_reads"] = 100 * summ["reads"] / summ["reads"].sum()
    summ["prevalence"] = (counts > 0).sum(axis=1).values
    summ["pct_samples"] = 100 * summ["prevalence"] / n_samples
    summ["mean_rel_abund"] = rel.mean(axis=1).values
    summ["median_rel_abund"] = rel.median(axis=1).values
    summ = summ.sort_values("reads", ascending=False)
    summ.to_csv(os.path.join(OUT_DIR, "genus_summary.csv"), index=False, float_format="%.6g")

    total = summ["reads"].sum()
    pct_genus_reads = 100 * summ.loc[summ["classified_to_genus"], "reads"].sum() / total
    n_named = int(summ["classified_to_genus"].sum())
    named = summ[summ["classified_to_genus"]]
    prev10 = int((named["pct_samples"] >= 10).sum())
    prev50 = int((named["pct_samples"] >= 50).sum())
    singletons = int((summ["prevalence"] == 1).sum())
    per_sample_named = rel.loc[summ.index[summ["classified_to_genus"]]].sum(axis=0)
    richness = (counts.loc[summ.index[summ["classified_to_genus"]]] > 0).sum(axis=0)
    top = summ[summ["classified_to_genus"]].head(25)
    top_mean = summ[summ["classified_to_genus"]].sort_values("mean_rel_abund", ascending=False).head(25)

    lines = [
        f"# Step 21 - genus table (unrarefied, Greengenes2 2024.09, `qiime taxa collapse --p-level {LEVEL}`)",
        "",
        "| | value |",
        "|---|---|",
        f"| samples | {n_samples:,} |",
        f"| reads | {total:,} (equal to step-18 per-sample GG2 reads: {conserved}) |",
        f"| collapsed features (distinct lineages to level {LEVEL}) | {n_genera:,} |",
        f"| of which named genera | {n_named:,} ({pct_genus_reads:.1f}% of reads); the rest are lineages unclassified below family or higher |",
        f"| named genera in >= 10% of samples | {prev10:,} |",
        f"| named genera in >= 50% of samples | {prev50:,} |",
        f"| lineages seen in one sample only | {singletons:,} |",
        f"| per-sample share of reads with a genus | median {100*per_sample_named.median():.1f}%, p10 {100*per_sample_named.quantile(.1):.1f}%, min {100*per_sample_named.min():.1f}% |",
        f"| named genera per sample | median {richness.median():.0f}, IQR {richness.quantile(.25):.0f}-{richness.quantile(.75):.0f}, range {richness.min()}-{richness.max()} |",
        "",
        "## Top 25 named genera by reads",
        "| genus | % reads | % samples | mean rel. abund. | median rel. abund. |",
        "|---|---|---|---|---|",
    ] + [f"| {r.genus} | {r.pct_reads:.2f} | {r.pct_samples:.1f} | {100*r.mean_rel_abund:.2f}% | {100*r.median_rel_abund:.2f}% |" for r in top.itertuples()] + [
        "",
        "## Top 25 named genera by mean relative abundance (differs from the reads ranking when depth is uneven)",
        "| genus | mean rel. abund. | % samples |",
        "|---|---|---|",
    ] + [f"| {r.genus} | {100*r.mean_rel_abund:.2f}% | {r.pct_samples:.1f} |" for r in top_mean.itertuples()] + [
        "",
        "## Unclassified-at-genus lineages with the most reads",
        "| lineage | % reads | % samples |",
        "|---|---|---|",
    ] + [f"| {r.lineage} | {r.pct_reads:.2f} | {r.pct_samples:.1f} |" for r in summ[~summ["classified_to_genus"]].head(10).itertuples()] + [
        "",
        "## Outputs",
    ] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
         ["genus_table.qza", "genus_table.biom", "genus_counts.tsv.gz", "genus_relative_abundance.tsv.gz", "genus_summary.csv", "commands.sh"]]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    log.close()
    print(f"samples={n_samples} lineages={n_genera} named_genera={n_named} pct_reads_with_genus={pct_genus_reads:.1f} conserved={conserved} -> {OUT_DIR}/report.md")


if __name__ == "__main__":
    if "--write-sbatch" in sys.argv[1:]:
        write_sbatch()
    else:
        main()
