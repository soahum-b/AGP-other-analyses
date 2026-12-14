#!/usr/bin/env python3
"""
Step 20: alpha and beta diversity of the rarefied table, on the Greengenes2 phylogeny.

No decision about the data is taken here; the step computes the standard metrics on the step-19
rarefied table. Alpha: observed ASVs, Shannon, Pielou evenness, Faith's PD. Beta: Jaccard,
Bray-Curtis, unweighted and weighted UniFrac, each with a PCoA. Alpha values are added to the
metadata as columns. The PERMANOVA of the distance matrices against the technical covariates
(collection year, bloom %, log depth) is step 22, its own script: `qiime diversity adonis` failed
inside its R wrapper at the end of job 12471910 after all matrices were done, and the matrices
are reused rather than recomputed (a finished alpha/beta artifact is never recomputed here).

Why the tree is sheared first: the Greengenes2 phylogeny file has ~23 million tips and UniFrac
only needs the cohort's. The tree is parsed with bp (the balanced-parentheses library used by
q2-greengenes2; ~16 GB in step 18), sheared to the table's ASVs, single-child nodes pruned, and
imported as Phylogeny[Rooted].

    main.py --write-sbatch     write run.sbatch (16 CPU / 250 GB / 12 h), then: sbatch run.sbatch
    main.py                    run everything (inside the job)

Inputs   ../../metadata/2026-12-10-19-rarefaction/table_rarefied_d1250.qza
         ../../metadata/raw/2026-12-10-18-greengenes2/2024.09.phylogeny.asv.nwk.qza
         ../../metadata/2026-12-09-17-min-depth-after-blooms/agp_metadata_cohort_depth.tsv.gz
Outputs  ../../metadata/<step>/tree_cohort.qza                     sheared GG2 phylogeny
         ../../metadata/<step>/qiime_metadata.tsv                  sample-id + technical covariates (QIIME 2 format)
         ../../metadata/<step>/alpha/<metric>.qza                  SampleData[AlphaDiversity]
         ../../metadata/<step>/beta/<metric>_distance_matrix.qza, <metric>_pcoa.qza
         ../../metadata/<step>/alpha_diversity_d1250.csv           sample_name + the four alpha metrics
         ../../metadata/<step>/pcoa_proportion_explained.csv       metric, axis, proportion (first 5 axes)
         ../../metadata/<step>/agp_metadata_cohort_diversity.tsv.gz    step-17 metadata + <metric>_d1250 columns
         ../../metadata/<step>/{variable_codebook.md, variable_codebook.csv, commands.sh, report.md}
Run      cd AGP-analysis/scp/2026-12-10-20-core-diversity
         /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python main.py --write-sbatch && sbatch run.sbatch
"""

import csv
import gzip
import os
import shutil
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

ENV = os.environ.get("QIIME_ENV", "/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10")
QIIME = os.path.join(ENV, "bin", "qiime")
# q2-diversity-lib shells out to the unifrac-binaries executables (faithpd, ssu) by bare name, so the environment's
# bin/ must be on PATH even when the script is started as <env>/bin/python without activating the environment
# (job 12469405 failed at faith_pd with "No such file or directory: 'faithpd'" for exactly this reason).
os.environ["PATH"] = os.path.join(ENV, "bin") + os.pathsep + os.environ.get("PATH", "")
DEPTH = 1250
TABLE = f"../../metadata/2026-12-10-19-rarefaction/table_rarefied_d{DEPTH}.qza"
PHYLOGENY = "../../metadata/raw/2026-12-10-18-greengenes2/2024.09.phylogeny.asv.nwk.qza"
META = "../../metadata/2026-12-09-17-min-depth-after-blooms/agp_metadata_cohort_depth.tsv.gz"
OUT_DIR = f"../../metadata/{STEP}"

THREADS = 16
# memory: `qiime diversity beta` densifies the 9,127 x 118,892 table (~8.7 GB float64) and scikit-learn's pairwise
# distances copy it per worker, so 16 jobs need well over 64 GB (job 12470101 was OOM-killed at jaccard with 64 GB);
# HTC nodes have >= 515 GB, so run.sbatch asks for 250 GB.
ALPHA = {"observed_features": ("alpha", "observed_features"), "shannon": ("alpha", "shannon"),
         "pielou_evenness": ("alpha", "pielou_e"), "faith_pd": ("alpha-phylogenetic", "faith_pd")}
BETA = {"jaccard": ("beta", "jaccard"), "bray_curtis": ("beta", "braycurtis"),
        "unweighted_unifrac": ("beta-phylogenetic", "unweighted_unifrac"), "weighted_unifrac": ("beta-phylogenetic", "weighted_unifrac")}

SBATCH = """#!/bin/bash
#SBATCH --job-name=agp20-div
#SBATCH --cluster=htc
#SBATCH --partition=htc
#SBATCH --cpus-per-task={threads}
#SBATCH --mem=250000
#SBATCH --time=12:00:00
#SBATCH --mail-user=sba50@pitt.edu
#SBATCH --mail-type=END,FAIL
#SBATCH --output={step_dir}/agp20-div_%j.out
#SBATCH --error={step_dir}/agp20-div_%j.err
# written by main.py --write-sbatch on {date}
cd {step_dir} || exit 1
export TMPDIR="${{SLURM_SCRATCH:-/tmp}}"
{python} main.py
crc-job-stats 2>/dev/null || true
"""


def write_sbatch():
    """Write run.sbatch in the current step folder from the SBATCH template (THREADS CPUs, this folder, the env
    python, today's date) and print the submit command. Nothing is submitted."""
    with open("run.sbatch", "w") as fh:
        fh.write(SBATCH.format(threads=THREADS, step_dir=os.path.abspath(os.getcwd()), python=os.path.join(ENV, "bin", "python"),
                               date=pd.Timestamp.now().strftime("%Y-%m-%d")))
    print("wrote run.sbatch - submit with: sbatch run.sbatch")


def check_inputs():
    """Exit with a message if the step-19 rarefied table, the GG2 phylogeny artifact, the step-17 metadata or the
    qiime binary is missing."""
    for path, what in [(TABLE, "step 19"), (PHYLOGENY, "step 18 (reference download)"), (META, "step 17")]:
        if not os.path.exists(path):
            sys.exit(f"{path} not found - run {what} first, and run this from scp/{STEP}")
    if not os.path.exists(QIIME):
        sys.exit(f"{QIIME} not found")


def run(cmd, log):
    """Append the command line to log, run it with subprocess and exit with the tail of its stderr if it fails."""
    log.write(" ".join(cmd) + "\n"); log.flush()
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"command failed: {' '.join(cmd)}\n{r.stderr[-3000:]}")


def export(qza, log):
    """qiime tools export the artifact qza into a fresh folder "<qza>.export" and return that folder path; the
    caller removes it. Commands go to log."""
    out = qza + ".export"
    shutil.rmtree(out, ignore_errors=True)
    run([QIIME, "tools", "export", "--input-path", qza, "--output-path", out], log)
    return out


def read_text_table(path):
    """Read a gzipped TSV written by an earlier step, every column as text ("" = missing)."""
    with gzip.open(path, "rt") as fh:
        return pd.read_csv(fh, sep="\t", dtype=str, na_filter=False, quoting=csv.QUOTE_NONE, low_memory=False)


def shear_tree(asv_ids, log):
    """Keep only the cohort ASVs of the GG2 phylogeny; prune single-child nodes; import as Phylogeny[Rooted]."""
    nwk = os.path.join(OUT_DIR, "tree_cohort.nwk")
    qza = os.path.join(OUT_DIR, "tree_cohort.qza")
    if os.path.exists(nwk) and os.path.exists(qza):
        from skbio import TreeNode
        log.write(f"# {qza} exists - reused\n")
        n_tips = sum(1 for _ in TreeNode.read(nwk).tips())
        return qza, n_tips, len(asv_ids) - n_tips
    import bp
    d = export(PHYLOGENY, log)
    tree = bp.parse_newick(open(os.path.join(d, "tree.nwk")).read())
    tips = {tree.name(i) for i, v in enumerate(tree.B) if v}
    keep = asv_ids & tips
    sk = bp.to_skbio_treenode(tree.shear(keep))
    sk.prune()
    sk.write(nwk)
    run([QIIME, "tools", "import", "--type", "Phylogeny[Rooted]", "--input-path", nwk, "--output-path", qza], log)
    shutil.rmtree(d, ignore_errors=True)
    return qza, len(keep), len(asv_ids - tips)


def main():
    """Compute the four alpha metrics and four beta distance matrices (+ PCoA) of the step-19 table on the sheared
    GG2 tree, reusing existing artifacts; write tree_cohort.qza, qiime_metadata.tsv, alpha/, beta/, the alpha
    and PCoA CSVs, agp_metadata_cohort_diversity.tsv.gz, the codebook, commands.sh and report.md to OUT_DIR."""
    check_inputs()
    for sub in ("alpha", "beta"):
        os.makedirs(os.path.join(OUT_DIR, sub), exist_ok=True)
    log = open(os.path.join(OUT_DIR, "commands.sh"), "w")
    log.write(f"# qiime commands run by scp/{STEP}/main.py\n")
    from biom import load_table

    # 1. inputs
    meta = read_text_table(META)
    d = export(TABLE, log)
    table = load_table(os.path.join(d, "feature-table.biom"))
    shutil.rmtree(d, ignore_errors=True)
    sample_ids = list(table.ids())
    asv_ids = set(table.ids(axis="observation"))
    missing_meta = set(sample_ids) - set(meta["sample_name"])
    if missing_meta:
        sys.exit(f"{len(missing_meta)} table samples are not in the step-17 metadata")

    # 2. tree
    tree_qza, n_tips, n_missing = shear_tree(asv_ids, log)
    if n_missing:
        sys.exit(f"{n_missing} ASVs of the rarefied table are not tips of the phylogeny")

    # 3. QIIME metadata (technical covariates)
    m = meta.set_index("sample_name").reindex(sample_ids)
    qmeta = pd.DataFrame({"sample-id": sample_ids,
                          "collection_year": m["collection_year"].replace("", "unknown").values,
                          "bloom_pct": pd.to_numeric(m["bloom_pct"], errors="coerce").values,
                          "log10_depth": np.log10(pd.to_numeric(m["reads_after_blooms"], errors="coerce")).values})
    qmeta_path = os.path.join(OUT_DIR, "qiime_metadata.tsv")
    qmeta.to_csv(qmeta_path, sep="\t", index=False)

    # 4. alpha
    alpha = pd.DataFrame(index=pd.Index(sample_ids, name="sample_name"))
    for name, (action, metric) in ALPHA.items():
        qza = os.path.join(OUT_DIR, "alpha", f"{name}.qza")
        cmd = [QIIME, "diversity", action, "--i-table", TABLE, "--p-metric", metric, "--o-alpha-diversity", qza]
        if action == "alpha-phylogenetic":
            cmd[5:5] = ["--i-phylogeny", tree_qza]
        if os.path.exists(qza):
            log.write(f"# {qza} exists - reused\n")
        else:
            run(cmd, log)
        d = export(qza, log)
        # sample IDs look numeric (10317.000001072): read everything as text, then convert the values only
        v = pd.read_csv(os.path.join(d, "alpha-diversity.tsv"), sep="\t", dtype=str)
        v = v.set_index(v.columns[0]).iloc[:, 0].astype(float)
        alpha[name] = v.reindex(alpha.index).values
        shutil.rmtree(d, ignore_errors=True)
    alpha.to_csv(os.path.join(OUT_DIR, f"alpha_diversity_d{DEPTH}.csv"))

    # 5. beta + PCoA
    pc_rows = []
    for name, (action, metric) in BETA.items():
        dm = os.path.join(OUT_DIR, "beta", f"{name}_distance_matrix.qza")
        cmd = [QIIME, "diversity", action, "--i-table", TABLE, "--p-metric", metric, "--o-distance-matrix", dm]
        if action == "beta-phylogenetic":
            cmd[5:5] = ["--i-phylogeny", tree_qza]
            cmd += ["--p-threads", str(THREADS)]
        else:
            cmd += ["--p-n-jobs", str(THREADS)]
        if os.path.exists(dm):
            log.write(f"# {dm} exists - reused\n")
        else:
            run(cmd, log)
        pcoa = os.path.join(OUT_DIR, "beta", f"{name}_pcoa.qza")
        run([QIIME, "diversity", "pcoa", "--i-distance-matrix", dm, "--o-pcoa", pcoa], log)
        d = export(pcoa, log)
        txt = open(os.path.join(d, "ordination.txt")).read().splitlines()
        i = next(k for k, l in enumerate(txt) if l.startswith("Proportion explained"))
        props = [float(x) for x in txt[i + 1].split("\t") if x]
        pc_rows += [{"metric": name, "axis": k + 1, "proportion": p} for k, p in enumerate(props[:5])]
        shutil.rmtree(d, ignore_errors=True)
    pcoa_df = pd.DataFrame(pc_rows)
    pcoa_df.to_csv(os.path.join(OUT_DIR, "pcoa_proportion_explained.csv"), index=False)

    # 7. metadata with alpha columns, codebook
    for name in ALPHA:
        col = alpha[name]
        meta[f"{name}_d{DEPTH}"] = meta["sample_name"].map(col).map(lambda x: "" if pd.isna(x) else f"{x:.6g}")
    meta_out = os.path.join(OUT_DIR, "agp_metadata_cohort_diversity.tsv.gz")
    with gzip.open(meta_out, "wt", newline="") as fh:
        meta.to_csv(fh, sep="\t", index=False)
    n_populated, n_empty = write_variable_codebook(
        meta, os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
        title=f"AGP metadata codebook - cohort with alpha diversity at {DEPTH:,} reads",
        subset=meta["has_ffq"].str.lower().eq("true"), subset_label="FFQ respondents")

    # 8. report
    def dist(col):
        """The min / p10 / median / p90 / max of alpha metric col as one " | "-joined markdown cell string."""
        q = alpha[col].dropna().quantile([0, 0.1, 0.5, 0.9, 1])
        return " | ".join(f"{v:,.2f}" for v in q)
    lines = [
        f"# Step {STEP.split('-')[3]} - core diversity at {DEPTH:,} reads",
        "",
        f"Inputs: step-19 rarefied table ({len(sample_ids):,} samples, {len(asv_ids):,} ASVs); Greengenes2 2024.09 phylogeny sheared to "
        f"{n_tips:,} tips. Alpha: observed features, Shannon, Pielou evenness, Faith's PD. Beta: Jaccard, Bray-Curtis, unweighted and "
        "weighted UniFrac, with PCoA. Commands in `commands.sh`.",
        "",
        "## Alpha diversity",
        "| metric | min | p10 | median | p90 | max |",
        "|---|---|---|---|---|---|",
    ] + [f"| {m} | {dist(m)} |" for m in ALPHA] + [
        "",
        "## PCoA variance explained (first three axes)",
        "| metric | PC1 | PC2 | PC3 |",
        "|---|---|---|---|",
    ] + [f"| {m} | " + " | ".join(f"{p:.1%}" for p in pcoa_df.loc[pcoa_df['metric'] == m, 'proportion'].head(3)) + " |" for m in BETA] + [
        "",
        "PERMANOVA against the technical covariates: step 22.",
        "",
        f"- variables with data: {n_populated}; empty: {n_empty}",
        "",
        "## Outputs",
    ] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
         ["tree_cohort.qza", "alpha/", "beta/", f"alpha_diversity_d{DEPTH}.csv", "pcoa_proportion_explained.csv",
          "agp_metadata_cohort_diversity.tsv.gz", "variable_codebook.md"]]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    log.close()
    print(f"samples={len(sample_ids)} tree_tips={n_tips} median_shannon={alpha['shannon'].median():.2f} "
          f"median_faith_pd={alpha['faith_pd'].median():.2f} -> {meta_out}")


if __name__ == "__main__":
    if "--write-sbatch" in sys.argv[1:]:
        write_sbatch()
    else:
        main()
