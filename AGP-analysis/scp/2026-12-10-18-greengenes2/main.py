#!/usr/bin/env python3
"""
Step 18: restrict the cohort table to Greengenes2 tree tips and assign Greengenes2 taxonomy.

Taxonomy and phylogeny for this pipeline come from Greengenes2 (release 2024.09). Its V4 ASV
tips are the 150-nt Deblur sequences themselves, so an ASV in our table is either a tip of the
GG2 tree - in which case its lineage is read straight off the taxonomy tree, no classifier -
or it is not, in which case it has no taxonomy and no place in the phylogeny and is dropped.
This step does both through the q2-greengenes2 plugin, the route the Greengenes2 authors
support (and the one Qiita itself now runs):

    qiime greengenes2 filter-features     table x taxonomy tree  -> table of ASVs that are GG2 tips
    qiime greengenes2 taxonomy-from-table  filtered table        -> FeatureData[Taxonomy]

It also checks that the ASVs kept are tips of the *phylogeny* file too (the file step 19's
UniFrac will use), and reports what the GG2 filter removed: ASVs, reads, per-sample share, and
how many samples would fall below 1,250 reads (counted, not applied). No metadata change.

The two reference artifacts are downloaded once into metadata/raw/<step>/ with SHA-256 sums
and a provenance note; the download is skipped when the files are already there and match.

Inputs   ../../metadata/2026-12-09-17-min-depth-after-blooms/feature_table_cohort_depth.biom
         http://ftp.microbio.me/greengenes_release/2024.09/2024.09.taxonomy.asv.nwk.qza   (0.22 GB)
         http://ftp.microbio.me/greengenes_release/2024.09/2024.09.phylogeny.asv.nwk.qza  (0.32 GB)
Outputs  ../../metadata/raw/<step>/{2024.09.taxonomy.asv.nwk.qza, 2024.09.phylogeny.asv.nwk.qza, 00README, 00CHANGELOG, checksums.sha256, provenance.md}
         ../../metadata/<step>/table.qza                     cohort table imported (FeatureTable[Frequency])
         ../../metadata/<step>/table_gg2.qza                 after filter-features
         ../../metadata/<step>/taxonomy_gg2.qza              FeatureData[Taxonomy]
         ../../metadata/<step>/feature_table_cohort_gg2.biom  table_gg2.qza exported
         ../../metadata/<step>/taxonomy_gg2.tsv              taxonomy_gg2.qza exported (Feature ID, Taxon, Confidence)
         ../../metadata/<step>/sample_read_depth_gg2.csv     sample_name, reads_in, reads_gg2, pct_retained, below_1250
         ../../metadata/<step>/asvs_not_in_gg2.csv.gz        asv_id, reads, n_samples  (what the filter removed)
         ../../metadata/<step>/commands.sh                   the exact qiime commands run
         ../../metadata/<step>/report.md
Run      as a SLURM job. The script writes its own job file (absolute paths, so it can be
         submitted from anywhere) and you submit it:
             cd /ix1/ddavar/AGP/AGP-analysis/scp/2026-12-10-18-greengenes2
             /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python main.py --write-sbatch
             sbatch run.sbatch
         Or interactively on a node with enough memory:
             /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python main.py
Needs    the qiime2-amplicon-2024.10 env with q2-greengenes2 installed (plugin 2024.1); ~1 h, tens of GB RAM
         for parsing the 20-million-tip trees.
"""

import gzip
import hashlib
import os
import shutil
import subprocess
import sys
import urllib.request

import numpy as np
import pandas as pd
from biom import load_table

STEP = os.path.basename(os.getcwd())
ENV = os.environ.get("QIIME_ENV", "/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10")  # env var only for tests
QIIME = os.path.join(ENV, "bin", "qiime")
INPUT = "../../metadata/2026-12-09-17-min-depth-after-blooms/feature_table_cohort_depth.biom"
RAW_DIR = f"../../metadata/raw/{STEP}"
OUT_DIR = f"../../metadata/{STEP}"

GG2_VERSION = "2024.09"
GG2_URL = f"http://ftp.microbio.me/greengenes_release/{GG2_VERSION}/"
TAXONOMY_TREE = f"{GG2_VERSION}.taxonomy.asv.nwk.qza"     # reference for filter-features and taxonomy-from-table
PHYLOGENY_TREE = f"{GG2_VERSION}.phylogeny.asv.nwk.qza"   # reference for UniFrac in step 19; checked here
REFERENCE_FILES = [TAXONOMY_TREE, PHYLOGENY_TREE, "00README", "00CHANGELOG"]
MIN_READS = 1250      # counted only

SBATCH = """#!/bin/bash
#SBATCH --job-name=agp18-gg2
#SBATCH --cluster=htc
#SBATCH --partition=htc
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=4
#SBATCH --mem=96000
#SBATCH --time=06:00:00
#SBATCH --qos=normal
#SBATCH --mail-user=sba50@pitt.edu
#SBATCH --mail-type=END,FAIL
#SBATCH --output={step_dir}/agp18-gg2_%j.out
#SBATCH --error={step_dir}/agp18-gg2_%j.err

# written by main.py --write-sbatch on {date}; submit with: sbatch {step_dir}/run.sbatch
# no module load: the env's interpreter is called by absolute path (Lmod is not initialised in batch shells)
cd {step_dir} || exit 1
export TMPDIR="${{SLURM_SCRATCH:-/tmp}}"
{python} main.py
crc-job-stats 2>/dev/null || true
"""


def write_sbatch():
    """Write run.sbatch next to this script with the folder's absolute path and the env's python."""
    step_dir = os.path.abspath(os.getcwd())
    text = SBATCH.format(step_dir=step_dir, python=os.path.join(ENV, "bin", "python"),
                         date=pd.Timestamp.now().strftime("%Y-%m-%d"))
    with open("run.sbatch", "w") as fh:
        fh.write(text)
    print(f"wrote {step_dir}/run.sbatch - submit with: sbatch run.sbatch")


def check_inputs():
    """Stop early if the input table or the QIIME 2 executable is missing."""
    if not os.path.exists(INPUT):
        sys.exit(f"{INPUT} not found - run step 17 first, and run this from scp/{STEP}")
    if not os.path.exists(QIIME):
        sys.exit(f"{QIIME} not found - the qiime2-amplicon-2024.10 env is expected at {ENV}")


def sha256(path):
    """Hex SHA-256 of a file, read in 1 MiB blocks (recorded in the report for the downloaded references)."""
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def fetch_references():
    """Download the Greengenes2 files once, record checksums and provenance; verify on later runs.

    Steps
    1. For each reference file: if absent, download it to RAW_DIR.
    2. Compute SHA-256 of every file; if checksums.sha256 already exists, compare and stop
       on any mismatch (a changed file would silently change every downstream result);
       otherwise write checksums.sha256.
    3. Write provenance.md (source URL, date, sizes, checksums).
    """
    os.makedirs(RAW_DIR, exist_ok=True)
    downloaded = []
    for name in REFERENCE_FILES:
        path = os.path.join(RAW_DIR, name)
        if not os.path.exists(path):
            print(f"downloading {name} ...", flush=True)
            urllib.request.urlretrieve(GG2_URL + name, path + ".part")
            os.replace(path + ".part", path)
            downloaded.append(name)
    sums = {name: sha256(os.path.join(RAW_DIR, name)) for name in REFERENCE_FILES}
    sums_path = os.path.join(RAW_DIR, "checksums.sha256")
    if os.path.exists(sums_path):
        recorded = dict(reversed(line.split()) for line in open(sums_path) if line.strip())
        bad = [n for n in REFERENCE_FILES if recorded.get(n) and recorded[n] != sums[n]]
        if bad:
            sys.exit(f"checksum mismatch for {bad} in {RAW_DIR} - the reference files changed; delete and re-run to re-download")
    else:
        with open(sums_path, "w") as fh:
            for name in REFERENCE_FILES:
                fh.write(f"{sums[name]}  {name}\n")
    with open(os.path.join(RAW_DIR, "provenance.md"), "w") as fh:
        fh.write(f"# Greengenes2 {GG2_VERSION} reference files\n\nSource: {GG2_URL}\n"
                 f"Downloaded by scp/{STEP}/main.py on {pd.Timestamp.now():%Y-%m-%d} "
                 f"({'files ' + ', '.join(downloaded) if downloaded else 'all files already present, checksums verified'}).\n\n"
                 "| file | bytes | sha256 |\n|---|---|---|\n")
        for name in REFERENCE_FILES:
            fh.write(f"| {name} | {os.path.getsize(os.path.join(RAW_DIR, name)):,} | {sums[name]} |\n")
        fh.write(f"\n`{TAXONOMY_TREE}`: the GG2 taxonomy as a tree whose tips are ASV sequences (used for filter-features "
                 f"and taxonomy-from-table, as Qiita does). `{PHYLOGENY_TREE}`: the phylogeny with the same tips (UniFrac).\n")
    return sums


def run(cmd, log):
    """Run one command, record it in commands.sh, stop with its stderr if it fails."""
    log.write(" ".join(cmd) + "\n")
    log.flush()
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"command failed: {' '.join(cmd)}\n{r.stderr[-3000:]}")
    return r.stdout


def export(qza, out_dir, log):
    """qiime tools export into a scratch folder; return the path of the single file it wrote."""
    tmp = qza + ".export"
    shutil.rmtree(tmp, ignore_errors=True)
    run([QIIME, "tools", "export", "--input-path", qza, "--output-path", tmp], log)
    files = os.listdir(tmp)
    if len(files) != 1:
        sys.exit(f"expected one exported file in {tmp}, found {files}")
    return os.path.join(tmp, files[0])


def rank_resolved(taxon, prefix):
    """True if the lineage names the rank (e.g. 'g__Bacteroides'), False if it is bare ('g__')."""
    for part in taxon.split("; "):
        if part.startswith(prefix):
            return len(part) > len(prefix)
    return False


def main():
    """Filter to Greengenes2 tips, assign taxonomy, verify against the phylogeny, report.

    Steps
    1. Check inputs and the QIIME 2 environment; fetch / verify the reference files.
    2. Import the step-17 BIOM as FeatureTable[Frequency].
    3. filter-features against the taxonomy tree -> table_gg2.qza; export to BIOM.
    4. taxonomy-from-table on the filtered table -> taxonomy_gg2.qza; export to TSV.
    5. filter-features against the phylogeny tree into a scratch artifact and check it keeps
       the same ASVs (step 19 needs every ASV in that tree); the scratch artifact is deleted.
    6. Per-sample reads before/after, ASVs removed with their reads, taxonomy resolution by
       rank, top phyla and genera; write tables and report.md.
    """
    check_inputs()
    os.makedirs(OUT_DIR, exist_ok=True)
    log = open(os.path.join(OUT_DIR, "commands.sh"), "w")
    log.write(f"# qiime commands run by scp/{STEP}/main.py\n")

    # 1. environment and references
    info = run([QIIME, "info"], log)
    versions = {k.strip(): v.strip() for k, v in
                (line.split(":", 1) for line in info.splitlines() if ":" in line)}
    if "greengenes2" not in versions:
        sys.exit("the greengenes2 plugin is not installed in this QIIME 2 environment (pip install q2-greengenes2)")
    sums = fetch_references()
    tax_ref = os.path.join(RAW_DIR, TAXONOMY_TREE)
    phy_ref = os.path.join(RAW_DIR, PHYLOGENY_TREE)

    # 2. import
    table_qza = os.path.join(OUT_DIR, "table.qza")
    run([QIIME, "tools", "import", "--type", "FeatureTable[Frequency]", "--input-format", "BIOMV210Format",
         "--input-path", INPUT, "--output-path", table_qza], log)

    # 3. filter to GG2 tips (taxonomy tree, as Qiita does)
    gg2_qza = os.path.join(OUT_DIR, "table_gg2.qza")
    run([QIIME, "greengenes2", "filter-features", "--i-feature-table", table_qza, "--i-reference", tax_ref,
         "--o-filtered-feature-table", gg2_qza], log)
    gg2_biom = os.path.join(OUT_DIR, "feature_table_cohort_gg2.biom")
    shutil.move(export(gg2_qza, OUT_DIR, log), gg2_biom)

    # 4. taxonomy
    tax_qza = os.path.join(OUT_DIR, "taxonomy_gg2.qza")
    run([QIIME, "greengenes2", "taxonomy-from-table", "--i-reference-taxonomy", tax_ref, "--i-table", gg2_qza,
         "--o-classification", tax_qza], log)
    tax_tsv = os.path.join(OUT_DIR, "taxonomy_gg2.tsv")
    shutil.move(export(tax_qza, OUT_DIR, log), tax_tsv)

    # 5. same ASVs in the phylogeny?
    phy_check = os.path.join(OUT_DIR, "table_phylogeny_check.qza")
    run([QIIME, "greengenes2", "filter-features", "--i-feature-table", gg2_qza, "--i-reference", phy_ref,
         "--o-filtered-feature-table", phy_check], log)
    phy_biom = export(phy_check, OUT_DIR, log)
    n_in_phylogeny = len(load_table(phy_biom).ids(axis="observation"))
    shutil.rmtree(os.path.dirname(phy_biom)); os.remove(phy_check)
    for qza in (table_qza, gg2_qza, tax_qza):
        shutil.rmtree(qza + ".export", ignore_errors=True)

    # 6. accounting
    before = load_table(INPUT)
    after = load_table(gg2_biom)
    tax = pd.read_csv(tax_tsv, sep="\t", dtype=str).set_index("Feature ID")
    asv_before, asv_after = set(before.ids(axis="observation")), set(after.ids(axis="observation"))
    reads_before = pd.Series(before.sum(axis="sample"), index=before.ids())
    reads_after = pd.Series(after.sum(axis="sample"), index=after.ids()).reindex(reads_before.index).fillna(0)
    per_sample = pd.DataFrame({"sample_name": reads_before.index, "reads_in": reads_before.astype(int).values,
                               "reads_gg2": reads_after.astype(int).values})
    per_sample["pct_retained"] = (100 * per_sample["reads_gg2"] / per_sample["reads_in"]).round(2)
    per_sample["below_1250"] = per_sample["reads_gg2"] < MIN_READS
    per_sample.to_csv(os.path.join(OUT_DIR, "sample_read_depth_gg2.csv"), index=False)

    lost_ids = sorted(asv_before - asv_after)
    lost = before.filter(lambda v, i, m: i in set(lost_ids), axis="observation", inplace=False)
    lost_df = pd.DataFrame({"asv_id": lost.ids(axis="observation"),
                            "reads": lost.sum(axis="observation").astype(int),
                            "n_samples": lost.pa(inplace=False).sum(axis="observation").astype(int)}).sort_values("reads", ascending=False)
    with gzip.open(os.path.join(OUT_DIR, "asvs_not_in_gg2.csv.gz"), "wt") as fh:
        lost_df.to_csv(fh, index=False)

    asv_reads = pd.Series(after.sum(axis="observation"), index=after.ids(axis="observation"))
    total_after = asv_reads.sum()
    tax = tax.reindex(asv_reads.index)
    resolution = []
    for rank, prefix in [("phylum", "p__"), ("class", "c__"), ("order", "o__"), ("family", "f__"), ("genus", "g__"), ("species", "s__")]:
        ok = tax["Taxon"].map(lambda t: rank_resolved(t, prefix))
        resolution.append((rank, int(ok.sum()), 100 * ok.mean(), 100 * asv_reads[ok].sum() / total_after))
    def level(t, prefix):
        """The "<prefix>..." label of a "; "-joined GG2 taxon string, or the bare prefix when that rank is absent."""
        return next((p for p in t.split("; ") if p.startswith(prefix)), prefix)
    phyla = asv_reads.groupby(tax["Taxon"].map(lambda t: level(t, "p__"))).sum().sort_values(ascending=False)
    genera = asv_reads.groupby(tax["Taxon"].map(lambda t: level(t, "g__"))).sum().sort_values(ascending=False)

    q = np.percentile(per_sample["pct_retained"], [0, 10, 50, 90, 100])
    lines = [
        f"# Step {STEP.split('-')[3]} - Greengenes2 {GG2_VERSION}: filter to tree tips and taxonomy",
        "",
        f"Environment: QIIME 2 {versions.get('QIIME 2 version', '?')}, q2-greengenes2 {versions.get('greengenes2', '?')}, "
        f"Python {versions.get('Python version', '?')} ({ENV}). Reference `{TAXONOMY_TREE}` sha256 `{sums[TAXONOMY_TREE][:16]}...`, "
        f"`{PHYLOGENY_TREE}` sha256 `{sums[PHYLOGENY_TREE][:16]}...`. Commands in `commands.sh`.",
        "",
        "| | samples | ASVs | reads |",
        "|---|---|---|---|",
        f"| step-17 table | {len(before.ids()):,} | {len(asv_before):,} | {reads_before.sum():,.0f} |",
        f"| ASVs that are Greengenes2 tips | {len(after.ids()):,} | {len(asv_after):,} ({100 * len(asv_after) / len(asv_before):.1f}%) | {total_after:,.0f} ({100 * total_after / reads_before.sum():.2f}%) |",
        f"| removed (not in Greengenes2) | | {len(lost_ids):,} | {lost_df['reads'].sum():,} |",
        "",
        f"ASVs kept that are also tips of the phylogeny file: {n_in_phylogeny:,} of {len(asv_after):,}"
        + (" (all - step 19 can use the phylogeny directly)." if n_in_phylogeny == len(asv_after) else " - MISMATCH, step 19 must filter against the phylogeny."),
        "",
        "## Reads retained per sample (%)",
        "| min | p10 | median | p90 | max |",
        "|---|---|---|---|---|",
        "| " + " | ".join(f"{v:.1f}" for v in q) + " |",
        "",
        f"Samples that lose every read: {int((per_sample['reads_gg2'] == 0).sum()):,}; samples below {MIN_READS:,} reads after the filter: "
        f"{int(per_sample['below_1250'].sum()):,} (counted, not removed; the rarefaction depth decision is step 19's).",
        "",
        "## Removed ASVs by prevalence",
        "| in N samples | ASVs removed | reads removed |",
        "|---|---|---|",
    ] + [f"| {lab} | {int(sel.sum()):,} | {int(lost_df.loc[sel, 'reads'].sum()):,} |"
         for lab, sel in [("1", lost_df["n_samples"] == 1), ("2-9", lost_df["n_samples"].between(2, 9)),
                          ("10-99", lost_df["n_samples"].between(10, 99)), (">= 100", lost_df["n_samples"] >= 100)]] + [
        "",
        "Most abundant removed ASVs (first 60 nt): " + "; ".join(f"`{a[:60]}` ({r:,} reads, {n:,} samples)"
                                                                 for a, r, n in lost_df.head(5).itertuples(index=False)),
        "",
        "## Taxonomic resolution of the kept ASVs",
        "| rank named | ASVs | % of ASVs | % of reads |",
        "|---|---|---|---|",
    ] + [f"| {r} | {n:,} | {pa:.1f} | {pr:.1f} |" for r, n, pa, pr in resolution] + [
        "",
        "## Phyla (% of reads)",
        "| phylum | % reads |",
        "|---|---|",
    ] + [f"| {p} | {100 * v / total_after:.2f} |" for p, v in phyla.head(10).items()] + [
        "",
        "## Twenty most abundant genera (% of reads)",
        "| genus | % reads |",
        "|---|---|",
    ] + [f"| {g} | {100 * v / total_after:.2f} |" for g, v in genera.head(20).items()] + [
        "",
        "## Outputs",
    ] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
         ["table.qza", "table_gg2.qza", "taxonomy_gg2.qza", "feature_table_cohort_gg2.biom", "taxonomy_gg2.tsv",
          "sample_read_depth_gg2.csv", "asvs_not_in_gg2.csv.gz", "commands.sh"]]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    log.close()
    print(f"samples={len(after.ids())} asvs_in={len(asv_before)} asvs_gg2={len(asv_after)} "
          f"reads_retained={100 * total_after / reads_before.sum():.2f}% in_phylogeny={n_in_phylogeny} "
          f"below_{MIN_READS}={int(per_sample['below_1250'].sum())} -> {gg2_biom}")


if __name__ == "__main__":
    if "--write-sbatch" in sys.argv[1:]:
        write_sbatch()
    else:
        main()
