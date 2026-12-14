#!/usr/bin/env python3
"""
MD Anderson step 3 (route b): the 439 16S V4 runs through Deblur 150 nt and Greengenes2 2024.09, to a genus table.

Route of the AGP reference itself (Qiita: forward reads, quality filter, Deblur at 150 nt) followed by
AGP-analysis step 18 (GG2 filter-features + taxonomy-from-table), then `qiime taxa collapse` to genus.

Read layout (inspected 2026-12-13):
  PRJNA770295 (438 runs, Spencer 2021): paired 2 x 250 nt MiSeq, primers already removed (R1 starts right
     after 515F: TACGG.../AACGTAGG...; R2 starts after 806R). Only the forward read is used, as Qiita did
     for the AGP (the 150-nt GG2 ASV tips are forward-read prefixes). One run per BioSample; sample id = run.
  ERR2162225 (PRJEB22894, Gopalakrishnan 2018): one single-end MiSeq run of 2,450,118 reads (253 nt, merged
     amplicons, primers removed) that is MULTIPLEXED: the read header's second field is `<alias>_<n>`,
     alias = `Wargo.<patient>` (43 aliases). No barcode map is needed - the deposit labels every read with its
     sample. It is demultiplexed here by header alias into 43 single-end FASTQs; sample id = the alias.
     The numeric part of the alias is the sample_alias of the PRJEB22893 WGS runs (109865, 115690, ...), which
     links the 2018 16S samples to the 2018 metagenomes.
Feature ids are the ASV sequences (`--p-no-hashed-feature-ids`): the first run (job 12504663) used q2-deblur's default MD5
ids and `greengenes2 filter-features` kept nothing ('No requested tips found'); `diagnose_tips.py` showed the reads themselves
match AGP GG2 tips at offset 0 (see tip_diagnosis.txt).
Primer check: the share of reads starting with the 515F primer (GTGYCAGCMGCCGCGGTAA) is counted per sample
and reported; cutadapt is applied only if that share exceeds PRIMER_MAX in any sample (not expected).

    main.py --write-sbatch     write run.sbatch (16 CPU / 96 GB / 12 h; the GG2 tree parse needs tens of GB)
    main.py                    run (inside the job)

Inputs   ../../metadata/2026-12-13-2-register-local-fastqs/mda_runs_local.tsv   (library_strategy == AMPLICON)
         ../../metadata/raw/2026-12-13-2-register-local-fastqs/ERR2162225.fastq.gz
         /ix1/ddavar/AGP/AGP-analysis/metadata/raw/2026-12-10-18-greengenes2/2024.09.taxonomy.asv.nwk.qza  (AGP step 18 file, checksum verified)
Outputs  ../../metadata/<step>/demux_ERR2162225/<alias>.fastq.gz          43 demultiplexed FASTQs + demux_ERR2162225_counts.csv
         ../../metadata/<step>/sample_table.csv                           sample, run_accession, sample_accession, project, source, alias, fastq, reads_ena
         ../../metadata/<step>/manifest.tsv                               QIIME 2 single-end manifest
         ../../metadata/<step>/demux.qza, filtered.qza, filter_stats.csv
         ../../metadata/<step>/table_deblur.qza / feature_table_deblur.biom, rep_seqs_deblur.qza / .fasta, deblur_stats.csv
         ../../metadata/<step>/table_gg2.qza / feature_table_gg2.biom     ASVs that are GG2 tips
         ../../metadata/<step>/taxonomy_gg2.qza / .tsv
         ../../metadata/<step>/genus_gg2.qza / .biom / .tsv              genus x sample counts (the cross-cohort deliverable)
         ../../metadata/<step>/sample_read_depth.csv                      per sample: reads_input, reads_qfilter, reads_deblur, reads_gg2, pct_gg2_of_deblur, below_1250
         ../../metadata/<step>/asvs_not_in_gg2.csv.gz, primer_check.csv, commands.sh, report.md
Run      cd MDAnderson-analysis/scp/2026-12-13-3b-16s-deblur-gg2
         /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python main.py --write-sbatch && sbatch run.sbatch
"""

import csv
import gzip
import hashlib
import os
import re
import shutil
import subprocess
import sys

import numpy as np
import pandas as pd

STEP = os.path.basename(os.getcwd())
ENV = os.environ.get("QIIME_ENV", "/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10")
QIIME = os.path.join(ENV, "bin", "qiime")
os.environ["PATH"] = os.path.join(ENV, "bin") + os.pathsep + os.environ.get("PATH", "")   # q2-deblur shells out to `deblur`; batch shells have no env on PATH
MANIFEST = "../../metadata/2026-12-13-2-register-local-fastqs/mda_runs_local.tsv"
MULTIPLEXED = {"ERR2162225": "../../metadata/raw/2026-12-13-2-register-local-fastqs/ERR2162225.fastq.gz"}
GG2_DIR = os.environ.get("GG2_DIR", "/ix1/ddavar/AGP/AGP-analysis/metadata/raw/2026-12-10-18-greengenes2")
TAX_TREE = os.path.join(GG2_DIR, "2024.09.taxonomy.asv.nwk.qza")
OUT_DIR = f"../../metadata/{STEP}"
DEMUX_DIR = os.path.join(OUT_DIR, "demux_ERR2162225")

TRIM_LENGTH = 150          # AGP / Qiita Deblur trim
MIN_READS = 0              # deblur --p-min-reads: Qiita's Deblur workflow keeps every sequence (no cross-sample minimum)
MIN_SIZE = 2               # deblur default (singletons within a sample removed)
JOBS = 16
PRIMER_515F = re.compile(r"^GTG[CT]CAGC[AC]GCCGCGGTAA")
PRIMER_MAX = 0.05          # cutadapt only if the 515F share exceeds this in any sample
DEPTH_FLAG = 1250          # counted only (AGP depth rule)
GENUS_LEVEL = 6
JOB = "mda3b-16s"

SBATCH = """#!/bin/bash
#SBATCH --job-name={job}
#SBATCH --cluster=htc
#SBATCH --partition=htc
#SBATCH --cpus-per-task={jobs}
#SBATCH --mem=96000
#SBATCH --time=12:00:00
#SBATCH --mail-user=sba50@pitt.edu
#SBATCH --mail-type=END,FAIL
#SBATCH --output={step_dir}/logs/{job}_%j.out
#SBATCH --error={step_dir}/logs/{job}_%j.err
# written by main.py --write-sbatch on {date}
cd {step_dir} || exit 1
export TMPDIR="${{SLURM_SCRATCH:-/tmp}}"
export OMP_NUM_THREADS={jobs}
export PATH={env_bin}:$PATH
{python} main.py
"""


def write_sbatch():
    """Write run.sbatch (JOB name, JOBS CPUs, qiime2 env) from the SBATCH template and create logs/; prints the submit command. Nothing is submitted."""
    os.makedirs("logs", exist_ok=True)
    with open("run.sbatch", "w") as fh:
        fh.write(SBATCH.format(job=JOB, jobs=JOBS, step_dir=os.path.abspath(os.getcwd()), python=os.path.join(ENV, "bin", "python"), env_bin=os.path.join(ENV, "bin"),
                               date=pd.Timestamp.now().strftime("%Y-%m-%d")))
    print("wrote run.sbatch - submit with: sbatch run.sbatch")


def run(cmd, log):
    """Run `cmd` (argument list) with subprocess, writing the command line to `log` first; exits with the tail of stderr on a non-zero return code,
    else returns stdout."""
    log.write(" ".join(cmd) + "\n"); log.flush()
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"command failed: {' '.join(cmd)}\n{r.stderr[-3000:]}")
    return r.stdout


def export(qza, log):
    """`qiime tools export` the artifact `qza` into <qza>.export (removed and recreated); exits unless exactly one file was exported, else returns
    that file's path."""
    out = qza + ".export"
    shutil.rmtree(out, ignore_errors=True)
    run([QIIME, "tools", "export", "--input-path", qza, "--output-path", out], log)
    files = os.listdir(out)
    if len(files) != 1:
        sys.exit(f"expected one exported file in {out}, found {files}")
    return os.path.join(out, files[0])


def sha256_16(path):
    """First 16 hex digits of the SHA-256 of the file at `path` (read in 1 MiB blocks)."""
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()[:16]


def demultiplex(run_acc, fastq):
    """Split a header-labelled FASTQ (`@<run>.<n> <alias>_<k>/1`) into one gzipped FASTQ per alias.

    Returns a DataFrame alias, reads. Skips the work if demux_ERR2162225_counts.csv exists and every file is there.
    """
    counts_csv = os.path.join(OUT_DIR, f"demux_{run_acc}_counts.csv")
    if os.path.exists(counts_csv):
        prev = pd.read_csv(counts_csv)
        if all(os.path.exists(os.path.join(DEMUX_DIR, f"{a}.fastq.gz")) for a in prev["alias"]):
            return prev
    os.makedirs(DEMUX_DIR, exist_ok=True)
    handles, counts, unlabelled = {}, {}, 0
    with gzip.open(fastq, "rt") as fh:
        while True:
            head = fh.readline()
            if not head:
                break
            seq, plus, qual = fh.readline(), fh.readline(), fh.readline()
            parts = head.split()
            m = re.match(r"^(.+)_\d+(/\d)?$", parts[1]) if len(parts) > 1 else None
            if not m:
                unlabelled += 1
                continue
            alias = m.group(1)
            if alias not in handles:
                handles[alias] = gzip.open(os.path.join(DEMUX_DIR, f"{alias}.fastq.gz.part"), "wt", compresslevel=6)
                counts[alias] = 0
            handles[alias].write(head + seq + plus + qual)
            counts[alias] += 1
    for alias, h in handles.items():
        h.close()
        os.replace(os.path.join(DEMUX_DIR, f"{alias}.fastq.gz.part"), os.path.join(DEMUX_DIR, f"{alias}.fastq.gz"))
    out = pd.DataFrame({"alias": list(counts), "reads": list(counts.values())}).sort_values("alias").reset_index(drop=True)
    out["run_accession"] = run_acc
    out["reads_unlabelled_in_run"] = unlabelled
    out.to_csv(counts_csv, index=False)
    return out


def primer_share(fastq, n_max=20000):
    """Fraction of the first n_max reads that begin with the 515F primer."""
    n = hit = 0
    with gzip.open(fastq, "rt") as fh:
        for i, line in enumerate(fh):
            if i % 4 == 1:
                n += 1
                if PRIMER_515F.match(line):
                    hit += 1
                if n >= n_max:
                    break
    return hit / n if n else np.nan


def build_sample_table():
    """One row per 16S sample: the 438 PRJNA770295 runs (forward read) + the 43 aliases of ERR2162225."""
    t = pd.read_csv(MANIFEST, sep="\t", dtype=str, na_filter=False, quoting=csv.QUOTE_NONE)
    t = t[t["library_strategy"] == "AMPLICON"].reset_index(drop=True)
    rows = []
    for _, r in t.iterrows():
        if r["run_accession"] in MULTIPLEXED:
            dm = demultiplex(r["run_accession"], MULTIPLEXED[r["run_accession"]])
            for a in dm.itertuples():
                rows.append({"sample": a.alias, "run_accession": r["run_accession"], "sample_accession": r["sample_accession"],
                             "project": r["project"], "source": "ERR2162225 header alias", "alias": a.alias,
                             "alias_numeric": a.alias.split(".")[-1], "layout": "SINGLE (merged 253 nt)",
                             "fastq": os.path.abspath(os.path.join(DEMUX_DIR, f"{a.alias}.fastq.gz")), "reads_input": int(a.reads)})
        else:
            if not r["local_r1"]:
                sys.exit(f"{r['run_accession']} has no local forward file")
            rows.append({"sample": r["run_accession"], "run_accession": r["run_accession"], "sample_accession": r["sample_accession"],
                         "project": r["project"], "source": "run, forward read", "alias": r["sample_alias"], "alias_numeric": "",
                         "layout": r["library_layout"], "fastq": r["local_r1"], "reads_input": int(r["read_count"])})
    s = pd.DataFrame(rows)
    if s["sample"].duplicated().any():
        sys.exit("duplicate sample ids: " + ", ".join(s.loc[s["sample"].duplicated(), "sample"]))
    return s, t


def main():
    """Demultiplex, primer check, import, quality filter, Deblur, GG2 filter + taxonomy, genus, report."""
    for p, what in [(MANIFEST, "step 2"), (TAX_TREE, "AGP-analysis step 18")]:
        if not os.path.exists(p):
            sys.exit(f"{p} not found - {what}")
    os.makedirs(OUT_DIR, exist_ok=True)
    log = open(os.path.join(OUT_DIR, "commands.sh"), "a")
    log.write(f"# commands run by scp/{STEP}/main.py ({pd.Timestamp.now():%Y-%m-%d %H:%M})\n")
    info = run([QIIME, "info"], log)
    versions = {k.strip(): v.strip() for k, v in (line.split(":", 1) for line in info.splitlines() if ":" in line)}
    for plugin in ("deblur", "greengenes2", "quality-filter"):
        if plugin not in versions:
            sys.exit(f"q2-{plugin} is not installed in {ENV}")
    tree_sum = sha256_16(TAX_TREE)
    recorded = dict(reversed(l.split()) for l in open(os.path.join(GG2_DIR, "checksums.sha256")) if l.strip()).get(os.path.basename(TAX_TREE), "")
    if recorded and not recorded.startswith(tree_sum):
        sys.exit("taxonomy tree checksum differs from AGP-analysis step 18's record")

    # 1. samples (demultiplexes ERR2162225 on the way)
    samples, runs = build_sample_table()
    samples.to_csv(os.path.join(OUT_DIR, "sample_table.csv"), index=False)

    # 2. primer check (every sample, first 20,000 reads)
    pc = pd.DataFrame({"sample": samples["sample"], "share_515F_at_start": [primer_share(f) for f in samples["fastq"]]})
    pc.to_csv(os.path.join(OUT_DIR, "primer_check.csv"), index=False)
    primers_present = bool((pc["share_515F_at_start"] > PRIMER_MAX).any())

    # 3. import single-end (forward reads)
    man = os.path.join(OUT_DIR, "manifest.tsv")
    samples[["sample", "fastq"]].rename(columns={"sample": "sample-id", "fastq": "absolute-filepath"}).to_csv(man, sep="\t", index=False)
    demux = os.path.join(OUT_DIR, "demux.qza")
    resume = os.path.exists(os.path.join(OUT_DIR, "filtered.qza")) and os.path.exists(os.path.join(OUT_DIR, "filter_stats.csv"))
    if not resume:
        run([QIIME, "tools", "import", "--type", "SampleData[SequencesWithQuality]", "--input-format", "SingleEndFastqManifestPhred33V2",
             "--input-path", man, "--output-path", demux], log)
    if primers_present and not resume:
        trimmed = os.path.join(OUT_DIR, "demux_trimmed.qza")
        run([QIIME, "cutadapt", "trim-single", "--i-demultiplexed-sequences", demux, "--p-front", "GTGYCAGCMGCCGCGGTAA",
             "--p-cores", str(JOBS), "--o-trimmed-sequences", trimmed], log)
        demux = trimmed

    # 4. quality filter (Qiita/Deblur workflow defaults: min PHRED 4) and Deblur 150 nt
    filtered = os.path.join(OUT_DIR, "filtered.qza")
    fstats = os.path.join(OUT_DIR, "filter_stats.qza")
    if os.path.exists(filtered) and os.path.exists(os.path.join(OUT_DIR, "filter_stats.csv")):
        log.write(f"# {filtered} and filter_stats.csv present from an earlier run of this step - import and q-score skipped\n")
    else:
        run([QIIME, "quality-filter", "q-score", "--i-demux", demux, "--o-filtered-sequences", filtered, "--o-filter-stats", fstats], log)
        shutil.move(export(fstats, log), os.path.join(OUT_DIR, "filter_stats.csv"))
    table_qza = os.path.join(OUT_DIR, "table_deblur.qza")
    reps_qza = os.path.join(OUT_DIR, "rep_seqs_deblur.qza")
    dstats = os.path.join(OUT_DIR, "deblur_stats.qza")
    run([QIIME, "deblur", "denoise-16S", "--i-demultiplexed-seqs", filtered, "--p-trim-length", str(TRIM_LENGTH),
         "--p-min-reads", str(MIN_READS), "--p-min-size", str(MIN_SIZE), "--p-sample-stats", "--p-jobs-to-start", str(JOBS),
         "--p-no-hashed-feature-ids",   # feature id = the 150-nt sequence, as in Qiita/AGP; GG2 filter-features matches ids to tip sequences
         "--o-table", table_qza, "--o-representative-sequences", reps_qza, "--o-stats", dstats], log)
    deblur_biom = os.path.join(OUT_DIR, "feature_table_deblur.biom")
    shutil.move(export(table_qza, log), deblur_biom)
    shutil.move(export(reps_qza, log), os.path.join(OUT_DIR, "rep_seqs_deblur.fasta"))
    shutil.move(export(dstats, log), os.path.join(OUT_DIR, "deblur_stats.csv"))

    # 5. Greengenes2: tips only, taxonomy from the tree (AGP step 18), genus
    gg2_qza = os.path.join(OUT_DIR, "table_gg2.qza")
    run([QIIME, "greengenes2", "filter-features", "--i-feature-table", table_qza, "--i-reference", TAX_TREE,
         "--o-filtered-feature-table", gg2_qza], log)
    gg2_biom = os.path.join(OUT_DIR, "feature_table_gg2.biom")
    shutil.move(export(gg2_qza, log), gg2_biom)
    tax_qza = os.path.join(OUT_DIR, "taxonomy_gg2.qza")
    run([QIIME, "greengenes2", "taxonomy-from-table", "--i-reference-taxonomy", TAX_TREE, "--i-table", gg2_qza,
         "--o-classification", tax_qza], log)
    tax_tsv = os.path.join(OUT_DIR, "taxonomy_gg2.tsv")
    shutil.move(export(tax_qza, log), tax_tsv)
    genus_qza = os.path.join(OUT_DIR, "genus_gg2.qza")
    run([QIIME, "taxa", "collapse", "--i-table", gg2_qza, "--i-taxonomy", tax_qza, "--p-level", str(GENUS_LEVEL),
         "--o-collapsed-table", genus_qza], log)
    genus_biom = os.path.join(OUT_DIR, "genus_gg2.biom")
    shutil.move(export(genus_qza, log), genus_biom)
    for q in (fstats, table_qza, reps_qza, dstats, gg2_qza, tax_qza, genus_qza):
        shutil.rmtree(q + ".export", ignore_errors=True)

    # 6. accounting
    from biom import load_table
    genus = load_table(genus_biom)
    genus.to_dataframe(dense=True).to_csv(os.path.join(OUT_DIR, "genus_gg2.tsv"), sep="\t", index_label="genus")
    deb = load_table(deblur_biom)
    gg = load_table(gg2_biom)
    fst = pd.read_csv(os.path.join(OUT_DIR, "filter_stats.csv"), dtype=str).set_index("sample-id")
    dst = pd.read_csv(os.path.join(OUT_DIR, "deblur_stats.csv"), dtype=str).set_index("sample-id")
    depth = samples[["sample", "project", "source", "reads_input"]].set_index("sample")
    depth["reads_qfilter"] = pd.to_numeric(fst["total-retained-reads"]).reindex(depth.index).fillna(0).astype(int)
    depth["reads_to_deblur"] = pd.to_numeric(dst["reads-raw"]).reindex(depth.index).fillna(0).astype(int)
    depth["reads_deblur"] = pd.Series(deb.sum(axis="sample"), index=deb.ids()).reindex(depth.index).fillna(0).astype(int)
    depth["reads_gg2"] = pd.Series(gg.sum(axis="sample"), index=gg.ids()).reindex(depth.index).fillna(0).astype(int)
    depth["pct_deblur_of_input"] = (100 * depth["reads_deblur"] / depth["reads_input"]).round(2)
    depth["pct_gg2_of_deblur"] = (100 * depth["reads_gg2"] / depth["reads_deblur"].replace(0, np.nan)).round(2)
    depth["below_1250"] = depth["reads_gg2"] < DEPTH_FLAG
    depth.to_csv(os.path.join(OUT_DIR, "sample_read_depth.csv"))
    asv_before, asv_after = set(deb.ids(axis="observation")), set(gg.ids(axis="observation"))
    lost = deb.filter(asv_before - asv_after, axis="observation", inplace=False)
    lost_df = pd.DataFrame({"asv_id": lost.ids(axis="observation"), "reads": lost.sum(axis="observation").astype(int),
                            "n_samples": lost.pa(inplace=False).sum(axis="observation").astype(int)}).sort_values("reads", ascending=False)
    with gzip.open(os.path.join(OUT_DIR, "asvs_not_in_gg2.csv.gz"), "wt") as fh:
        lost_df.to_csv(fh, index=False)
    tax = pd.read_csv(tax_tsv, sep="\t", dtype=str).set_index("Feature ID")["Taxon"]
    asv_reads = pd.Series(gg.sum(axis="observation"), index=gg.ids(axis="observation"))
    genus_named = tax.reindex(asv_reads.index).map(lambda t: any(p.startswith("g__") and len(p) > 3 for p in t.split("; ")))
    genus_reads = pd.Series(genus.sum(axis="observation"), index=genus.ids(axis="observation")).sort_values(ascending=False)
    named = genus_reads[[not g.endswith("g__") for g in genus_reads.index]]
    dm = pd.read_csv(os.path.join(OUT_DIR, "demux_ERR2162225_counts.csv"))
    wgs_alias = set(pd.read_csv(MANIFEST, sep="\t", dtype=str, na_filter=False).query("library_strategy == 'WGS' and project == 'PRJEB22893'")["sample_alias"])
    linked_2018 = sorted(a for a in dm["alias"] if a.split(".")[-1] in wgs_alias)
    by = depth.groupby("project").agg(samples=("reads_input", "size"), reads_input_median=("reads_input", "median"),
                                       reads_deblur_median=("reads_deblur", "median"), reads_gg2_median=("reads_gg2", "median"),
                                       below_1250=("below_1250", "sum")).reset_index()
    q = np.percentile(depth["pct_gg2_of_deblur"].dropna(), [0, 10, 50, 90, 100]) if depth["pct_gg2_of_deblur"].notna().any() else [np.nan] * 5
    lines = [
        "# MD Anderson step 3 (route b) - 16S V4: Deblur 150 nt and Greengenes2 2024.09 genus table",
        "",
        f"Environment: QIIME 2 {versions.get('QIIME 2 version', '?')}, q2-deblur {versions.get('deblur', '?')}, q2-greengenes2 {versions.get('greengenes2', '?')} ({ENV}). "
        f"Reference `{os.path.basename(TAX_TREE)}` sha256 `{tree_sum}...` (the file of AGP-analysis step 18). Commands in `commands.sh`.",
        "",
        f"Rule: forward reads only (as Qiita for the AGP); `quality-filter q-score` defaults; `deblur denoise-16S` trim {TRIM_LENGTH}, min-reads {MIN_READS}, min-size {MIN_SIZE}; "
        "`greengenes2 filter-features` + `taxonomy-from-table` against the taxonomy tree (AGP step 18); `taxa collapse` level 6. Feature ids are the ASV sequences "
        "(`--p-no-hashed-feature-ids`; with hashed ids the GG2 filter keeps nothing - see `tip_diagnosis.txt`)."
        + (" cutadapt 515F trimming WAS applied (primer found at read starts)." if primers_present else
           f" No primer trimming: the 515F primer begins at most {100 * pc['share_515F_at_start'].max():.2f}% of reads in any sample (`primer_check.csv`)."),
        "",
        f"Runs: {len(runs)} 16S runs -> {len(samples)} samples: {int((samples['source'] == 'run, forward read').sum())} PRJNA770295 runs (one BioSample each) "
        f"+ {len(dm)} samples demultiplexed from ERR2162225 by read-header alias ({int(dm['reads'].sum()):,} of 2,450,118 reads labelled; "
        f"{int(dm['reads_unlabelled_in_run'].iloc[0]):,} unlabelled). {len(linked_2018)} of the {len(dm)} aliases match a PRJEB22893 WGS sample_alias "
        f"(2018 16S-WGS pairs): {', '.join(linked_2018)}.",
        "",
        "| project | samples | reads in (median) | Deblur reads (median) | GG2 reads (median) | below 1,250 GG2 reads |",
        "|---|---|---|---|---|---|",
    ] + [f"| {r.project} | {r.samples} | {r.reads_input_median:,.0f} | {r.reads_deblur_median:,.0f} | {r.reads_gg2_median:,.0f} | {int(r.below_1250)} |" for r in by.itertuples()] + [
        "",
        "| | samples | ASVs | reads |",
        "|---|---|---|---|",
        f"| Deblur table | {len(deb.ids()):,} | {len(asv_before):,} | {deb.sum():,.0f} |",
        f"| ASVs that are Greengenes2 tips | {len(gg.ids()):,} | {len(asv_after):,} ({100 * len(asv_after) / max(1, len(asv_before)):.1f}%) | {gg.sum():,.0f} ({100 * gg.sum() / max(1, deb.sum()):.2f}%) |",
        f"| removed (not in Greengenes2) | | {len(lost_df):,} | {lost_df['reads'].sum():,} |",
        "",
        "## GG2-retained share of Deblur reads per sample (%)",
        "| min | p10 | median | p90 | max |", "|---|---|---|---|---|",
        "| " + " | ".join(f"{v:.1f}" for v in q) + " |",
        "",
        f"Samples with no Deblur reads: {int((depth['reads_deblur'] == 0).sum())}; samples below {DEPTH_FLAG:,} GG2 reads: {int(depth['below_1250'].sum())} "
        "(counted, not removed; the depth rule is the projection step's decision).",
        f"Genus-level resolution: {100 * asv_reads[genus_named].sum() / asv_reads.sum():.1f}% of GG2 reads in ASVs with a genus name. "
        f"Genus table: {len(genus_reads):,} genus-level features ({len(named):,} named; unnamed `g__` features carry {100 * (genus_reads.sum() - named.sum()) / genus_reads.sum():.2f}% of reads).",
        "",
        "## Twenty most abundant genera (% of reads)",
        "| genus | % reads |", "|---|---|",
    ] + [f"| {g.split(';')[-1].strip()} | {100 * v / genus_reads.sum():.2f} |" for g, v in genus_reads.head(20).items()] + [
        "", "## Outputs",
    ] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
         ["sample_table.csv", "demux_ERR2162225_counts.csv", "primer_check.csv", "feature_table_deblur.biom", "rep_seqs_deblur.fasta", "deblur_stats.csv",
          "feature_table_gg2.biom", "taxonomy_gg2.tsv", "genus_gg2.biom", "genus_gg2.tsv", "sample_read_depth.csv", "asvs_not_in_gg2.csv.gz", "commands.sh"]]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    log.close()
    print(f"samples={len(samples)} asvs_deblur={len(asv_before)} asvs_gg2={len(asv_after)} genera={len(genus_reads)} "
          f"below_{DEPTH_FLAG}={int(depth['below_1250'].sum())} -> {genus_biom}")


if __name__ == "__main__":
    if "--write-sbatch" in sys.argv[1:]:
        write_sbatch()
    else:
        main()
