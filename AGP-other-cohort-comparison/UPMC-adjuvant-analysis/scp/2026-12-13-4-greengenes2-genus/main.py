#!/usr/bin/env python3
"""
UPMC-adjuvant step 4: Greengenes2 taxonomy for the Woltka genome (OGU) table, and the genus table.

WoLr2 genome IDs are tips of the Greengenes2 2024.09 tree, so the OGU table from step 3 gets its
taxonomy with the same command the AGP 16S data used (`qiime greengenes2 taxonomy-from-table`);
this is what puts the two assays into one namespace. (Same script as PRIMM step 4; only the cohort constants differ.) Genomes that are not tips (the 2024.09 tree
has 12,283 of WoLr2's 15,953) are relabelled to the proxy Greengenes2 genome listed in WoL2's
`taxonomy/gg2/wol2gg.tsv` (the authors' own mapping) before classification; genomes with neither a
tip nor a proxy are dropped and counted. The classified table is collapsed to genus with
`qiime taxa collapse` (level 6 of the 7-rank GG2 string) - the cohort deliverable `genus_gg2.biom`.

    main.py --write-sbatch     write run.sbatch (4 CPU / 32 GB / 2 h; the taxonomy tree parse needs ~16 GB)
    main.py                    run (inside the job)

Inputs   ../../metadata/2026-12-10-3-wol2-alignment/ogu.biom
         /ix1/ddavar/AGP/AGP-analysis/metadata/raw/2026-12-10-18-greengenes2/2024.09.taxonomy.asv.nwk.qza   (same file AGP step 18 used; checksum verified)
         ../../../reference/wol2/taxonomy/wol2gg.tsv
Outputs  ../../metadata/<step>/ogu_gg2labels.biom / .qza    OGU table with non-tip genomes relabelled to their GG2 proxy
         ../../metadata/<step>/taxonomy_gg2.tsv / .qza       Feature ID (genome), Taxon, Confidence
         ../../metadata/<step>/genus_gg2.biom / .qza         genus x sample counts (the cross-cohort deliverable)
         ../../metadata/<step>/genus_gg2.tsv                 the same as text (genera in rows)
         ../../metadata/<step>/sample_gg2_assignment.csv     sample, reads_ogu, reads_on_tips, reads_via_proxy, reads_dropped, pct_gg2_assigned
         ../../metadata/<step>/{commands.sh, report.md}
Run      cd UPMC-adjuvant-analysis/scp/2026-12-13-4-greengenes2-genus
         /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python main.py --write-sbatch && sbatch run.sbatch
"""

import hashlib
import os
import shutil
import subprocess
import sys

import pandas as pd

STEP = os.path.basename(os.getcwd())
ENV = os.environ.get("QIIME_ENV", "/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10")
QIIME = os.path.join(ENV, "bin", "qiime")
OGU = "../../metadata/2026-12-10-3-wol2-alignment/ogu.biom"
GG2_DIR = os.environ.get("GG2_DIR", "/ix1/ddavar/AGP/AGP-analysis/metadata/raw/2026-12-10-18-greengenes2")
TAX_TREE = os.path.join(GG2_DIR, "2024.09.taxonomy.asv.nwk.qza")
WOL2GG = os.environ.get("WOL2GG", os.path.abspath("../../../reference/wol2/taxonomy/wol2gg.tsv"))
OUT_DIR = f"../../metadata/{STEP}"
GENUS_LEVEL = 6

SBATCH = """#!/bin/bash
#SBATCH --job-name=upmcadj4-gg2
#SBATCH --cluster=htc
#SBATCH --partition=htc
#SBATCH --cpus-per-task=4
#SBATCH --mem=32000
#SBATCH --time=02:00:00
#SBATCH --mail-user=sba50@pitt.edu
#SBATCH --mail-type=END,FAIL
#SBATCH --output={step_dir}/upmcadj4-gg2_%j.out
#SBATCH --error={step_dir}/upmcadj4-gg2_%j.err
# written by main.py --write-sbatch on {date}
cd {step_dir} || exit 1
export TMPDIR="${{SLURM_SCRATCH:-/tmp}}"
{python} main.py
"""


def write_sbatch():
    """Write run.sbatch for this step from the SBATCH template (step dir, qiime2-env python, date) and print the submit command. Nothing is submitted."""
    with open("run.sbatch", "w") as fh:
        fh.write(SBATCH.format(step_dir=os.path.abspath(os.getcwd()), python=os.path.join(ENV, "bin", "python"),
                               date=pd.Timestamp.now().strftime("%Y-%m-%d")))
    print("wrote run.sbatch - submit with: sbatch run.sbatch")


def run(cmd, log):
    """Run `cmd` (argument list) with subprocess, writing the command line to `log` first; exits with the tail of stderr on a non-zero return code.
    Returns nothing."""
    log.write(" ".join(cmd) + "\n"); log.flush()
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"command failed: {' '.join(cmd)}\n{r.stderr[-3000:]}")


def export(qza, log):
    """`qiime tools export` the artifact `qza` into <qza>.export (removed and recreated); returns the export directory."""
    out = qza + ".export"
    shutil.rmtree(out, ignore_errors=True)
    run([QIIME, "tools", "export", "--input-path", qza, "--output-path", out], log)
    return out


def verify_reference():
    """The taxonomy tree must be the file AGP step 18 recorded (its checksums.sha256)."""
    sums = os.path.join(GG2_DIR, "checksums.sha256")
    if not os.path.exists(TAX_TREE):
        sys.exit(f"{TAX_TREE} not found - AGP-analysis step 18 downloads it")
    if os.path.exists(sums):
        recorded = dict(reversed(l.split()) for l in open(sums) if l.strip()).get(os.path.basename(TAX_TREE))
        h = hashlib.sha256()
        with open(TAX_TREE, "rb") as fh:
            for block in iter(lambda: fh.read(1 << 20), b""):
                h.update(block)
        if recorded and recorded != h.hexdigest():
            sys.exit("taxonomy tree checksum differs from AGP-analysis' record")
        return h.hexdigest()[:16]
    return "unverified"


def main():
    """Relabel non-tip genomes to GG2 proxies, classify, collapse to genus, report.

    Steps
    1. Load the OGU table and the WoL2 -> GG2 proxy map.
    2. Export the taxonomy tree and read its tip set with bp (same parser as the plugin), to know which
       genomes are tips, which have a proxy, which have neither.
    3. Relabel proxy genomes to their GG2 genome (summing counts if the proxy is also in the table), drop
       the rest, write ogu_gg2labels.biom and import it.
    4. qiime greengenes2 taxonomy-from-table -> taxonomy_gg2.qza/.tsv.
    5. qiime taxa collapse at genus -> genus_gg2.qza/.biom/.tsv.
    6. Per-sample assignment accounting and report (top genera, resolution, proxies used).
    """
    for p, what in [(OGU, "run step 3 (main.py) first"), (WOL2GG, "reference/wol2 download")]:
        if not os.path.exists(p):
            sys.exit(f"{p} not found - {what}")
    tree_sum = verify_reference()
    os.makedirs(OUT_DIR, exist_ok=True)
    log = open(os.path.join(OUT_DIR, "commands.sh"), "w")
    log.write(f"# qiime commands run by scp/{STEP}/main.py\n")
    from biom import Table, load_table
    from biom.util import biom_open
    import bp

    # 1. inputs
    table = load_table(OGU)
    proxy = pd.read_csv(WOL2GG, sep="\t", dtype=str).set_index("wolr2")["gg2"].to_dict()
    genomes = list(table.ids(axis="observation"))

    # 2. tips of the taxonomy tree
    d = export(TAX_TREE, log)
    tree = bp.parse_newick(open(os.path.join(d, "tree.nwk")).read())
    tips = {tree.name(i) for i, v in enumerate(tree.B) if v}
    shutil.rmtree(d, ignore_errors=True)
    del tree
    status = {}
    for g in genomes:
        if g in tips:
            status[g] = ("tip", g)
        elif g in proxy and proxy[g] in tips:
            status[g] = ("proxy", proxy[g])
        else:
            status[g] = ("dropped", None)

    # 3. relabel / drop
    reads = pd.Series(table.sum(axis="observation"), index=genomes)
    per_sample = pd.DataFrame(index=table.ids())
    per_sample["reads_ogu"] = table.sum(axis="sample")
    for kind in ("tip", "proxy", "dropped"):
        ids = [g for g in genomes if status[g][0] == kind]
        sub = table.filter(set(ids), axis="observation", inplace=False) if ids else None
        per_sample[f"reads_{'on_tips' if kind == 'tip' else 'via_proxy' if kind == 'proxy' else 'dropped'}"] = sub.sum(axis="sample") if ids else 0
    kept = table.filter({g for g in genomes if status[g][0] != "dropped"}, axis="observation", inplace=False)
    relabel = {g: status[g][1] for g in kept.ids(axis="observation")}
    relabelled = kept.collapse(lambda id_, md: relabel[id_], axis="observation", norm=False, include_collapsed_metadata=False)
    lab_biom = os.path.join(OUT_DIR, "ogu_gg2labels.biom")
    with biom_open(lab_biom, "w") as fh:
        relabelled.to_hdf5(fh, f"{STEP}")
    lab_qza = os.path.join(OUT_DIR, "ogu_gg2labels.qza")
    run([QIIME, "tools", "import", "--type", "FeatureTable[Frequency]", "--input-format", "BIOMV210Format",
         "--input-path", lab_biom, "--output-path", lab_qza], log)

    # 4. taxonomy
    tax_qza = os.path.join(OUT_DIR, "taxonomy_gg2.qza")
    run([QIIME, "greengenes2", "taxonomy-from-table", "--i-reference-taxonomy", TAX_TREE, "--i-table", lab_qza,
         "--o-classification", tax_qza], log)
    d = export(tax_qza, log)
    tax_tsv = os.path.join(OUT_DIR, "taxonomy_gg2.tsv")
    shutil.move(os.path.join(d, "taxonomy.tsv"), tax_tsv)
    shutil.rmtree(d, ignore_errors=True)

    # 5. genus
    genus_qza = os.path.join(OUT_DIR, "genus_gg2.qza")
    run([QIIME, "taxa", "collapse", "--i-table", lab_qza, "--i-taxonomy", tax_qza, "--p-level", str(GENUS_LEVEL),
         "--o-collapsed-table", genus_qza], log)
    d = export(genus_qza, log)
    genus_biom = os.path.join(OUT_DIR, "genus_gg2.biom")
    shutil.move(os.path.join(d, "feature-table.biom"), genus_biom)
    shutil.rmtree(d, ignore_errors=True)
    genus = load_table(genus_biom)
    genus.to_dataframe(dense=True).to_csv(os.path.join(OUT_DIR, "genus_gg2.tsv"), sep="\t", index_label="genus")

    # 6. accounting and report
    per_sample["pct_gg2_assigned"] = (100 * (per_sample["reads_on_tips"] + per_sample["reads_via_proxy"]) / per_sample["reads_ogu"]).round(2)
    per_sample.index.name = "sample"
    per_sample.to_csv(os.path.join(OUT_DIR, "sample_gg2_assignment.csv"))
    tax = pd.read_csv(tax_tsv, sep="\t", dtype=str).set_index("Feature ID")["Taxon"]
    genus_reads = pd.Series(genus.sum(axis="observation"), index=genus.ids(axis="observation")).sort_values(ascending=False)
    named = genus_reads[[not g.endswith("g__") for g in genus_reads.index]]
    counts = pd.Series([status[g][0] for g in genomes]).value_counts()
    r_tip, r_proxy, r_drop = (reads[[g for g in genomes if status[g][0] == k]].sum() for k in ("tip", "proxy", "dropped"))
    lines = [
        "# UPMC-adjuvant step 4 - Greengenes2 taxonomy and genus table",
        "",
        f"Reference: `{os.path.basename(TAX_TREE)}` (sha256 `{tree_sum}...`, the file of AGP-analysis step 18); proxies from `wol2gg.tsv`. Commands in `commands.sh`.",
        "",
        "| genomes in the OGU table | n | reads | % reads |",
        "|---|---|---|---|",
        f"| tips of the GG2 2024.09 tree | {counts.get('tip', 0):,} | {r_tip:,.0f} | {100 * r_tip / reads.sum():.2f} |",
        f"| relabelled to a GG2 proxy genome | {counts.get('proxy', 0):,} | {r_proxy:,.0f} | {100 * r_proxy / reads.sum():.2f} |",
        f"| no tip and no proxy - dropped | {counts.get('dropped', 0):,} | {r_drop:,.0f} | {100 * r_drop / reads.sum():.2f} |",
        "",
        f"Samples: {len(per_sample):,}; GG2-assigned fraction of Woltka reads per sample: median {per_sample['pct_gg2_assigned'].median():.2f}%, "
        f"min {per_sample['pct_gg2_assigned'].min():.2f}%.",
        f"Genus table: {len(genus_reads):,} genus-level features ({len(named):,} with a genus name; unnamed `g__` features carry "
        f"{100 * (genus_reads.sum() - named.sum()) / genus_reads.sum():.2f}% of reads).",
        "",
        "## Twenty most abundant genera (% of reads)",
        "| genus | % reads |",
        "|---|---|",
    ] + [f"| {g.split(';')[-1].strip()} | {100 * v / genus_reads.sum():.2f} |" for g, v in genus_reads.head(20).items()] + [
        "",
        "## Outputs",
    ] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
         ["ogu_gg2labels.biom", "taxonomy_gg2.tsv", "genus_gg2.biom", "genus_gg2.tsv", "sample_gg2_assignment.csv"]]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    log.close()
    print(f"genomes={len(genomes)} tips={counts.get('tip', 0)} proxy={counts.get('proxy', 0)} dropped={counts.get('dropped', 0)} "
          f"genera={len(genus_reads)} median_pct_assigned={per_sample['pct_gg2_assigned'].median():.2f} -> {genus_biom}")


if __name__ == "__main__":
    if "--write-sbatch" in sys.argv[1:]:
        write_sbatch()
    else:
        main()
