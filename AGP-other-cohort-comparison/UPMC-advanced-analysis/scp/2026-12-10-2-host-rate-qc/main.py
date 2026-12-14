#!/usr/bin/env python3
"""
UPMC advanced step 2: measure the human-read fraction of every sample (QC only, nothing filtered).

The UPMC advanced reads are the laboratory's own sequencing, straight off the instrument after
demultiplexing, so unlike the public PRIMM deposit they may still contain human reads. This step
measures that for every sample before deciding whether a filtering step is needed: it aligns the first SUBSAMPLE_PAIRS read pairs of each sample to the
lab's GRCh38 index with bowtie2 2.4.5 and keeps only the alignment summary, and it counts the
read pairs in each file. No filtered FASTQ is written (that would duplicate 550 GB for no gain);
if any sample shows a host rate above HOST_FLAG_PCT the report says so and a filtering step
can be added for those.

The step is an array job. Three ways to call it:
    main.py --write-sbatch [--pilot N]   write run.sbatch for the samples that have no result yet
                                         (the first N of them with --pilot), print the sbatch command
    main.py --task I                     process sample I (1-based row of upmc_samples.tsv); used by the array
    main.py                              gather the per-sample results into the table and report

Inputs   ../../metadata/2026-12-10-1-register-inputs/upmc_samples.tsv
         /ix1/ddavar/refs/hg38/GRCh38_noalt_as/GRCh38_noalt_as   (lab index, read-only)
Outputs  ../../metadata/<step>/per_sample/<sample>.bowtie2.log   bowtie2 summary on the subsample
         ../../metadata/<step>/per_sample/<sample>.pairs         total read pairs in the R1 file
         ../../metadata/<step>/sample_host_rate.csv             sample, read_pairs, pairs_tested, host_rate_pct, flagged
         ../../metadata/<step>/report.md
Run      cd UPMC-advanced-analysis/scp/2026-12-10-2-host-rate-qc
         /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py --write-sbatch --pilot 5 && sbatch run.sbatch
         (then, after checking sacct)   python main.py --write-sbatch && sbatch run.sbatch
         (when all tasks are done)      python main.py
"""

import csv
import os
import re
import subprocess
import sys

import pandas as pd

STEP = os.path.basename(os.getcwd())
SAMPLES = "../../metadata/2026-12-10-1-register-inputs/upmc_samples.tsv"
OUT_DIR = f"../../metadata/{STEP}"
PER_SAMPLE = os.path.join(OUT_DIR, "per_sample")

BOWTIE2 = os.environ.get("BOWTIE2", "/software/rhel9/spack/install/linux-rhel9-x86_64/gcc-11.4.1/bowtie2-2.4.5-gngtmk64vjh2vf6ftwdxogpjyealmnmq/bin/bowtie2")
HOST_INDEX = os.environ.get("HOST_INDEX", "/ix1/ddavar/refs/hg38/GRCh38_noalt_as/GRCh38_noalt_as")
PYTHON = "/ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python"
SUBSAMPLE_PAIRS = 2_000_000
HOST_FLAG_PCT = 1.0
THREADS = 8

SBATCH = """#!/bin/bash
#SBATCH --job-name=upmcadv2-host
#SBATCH --cluster=htc
#SBATCH --partition=htc
#SBATCH --cpus-per-task={threads}
#SBATCH --mem=8000
#SBATCH --time=01:00:00
#SBATCH --array={array}%20
#SBATCH --mail-user=sba50@pitt.edu
#SBATCH --mail-type=END,FAIL
#SBATCH --output={step_dir}/logs/upmcadv2-host_%A_%a.out
#SBATCH --error={step_dir}/logs/upmcadv2-host_%A_%a.err
# written by main.py --write-sbatch on {date}; {n} tasks
cd {step_dir} || exit 1
{python} main.py --task $SLURM_ARRAY_TASK_ID
"""


def read_samples():
    """Read the step-1 sample table (SAMPLES) as strings and keep the rows with both fastq_r1 and fastq_r2 set; returns it re-indexed from 0 (row i =
    array task i + 1)."""
    t = pd.read_csv(SAMPLES, sep="\t", dtype=str, na_filter=False, quoting=csv.QUOTE_NONE)
    return t[(t["fastq_r1"] != "") & (t["fastq_r2"] != "")].reset_index(drop=True)


def result_paths(sample):
    """(<PER_SAMPLE>/<sample>.bowtie2.log, <PER_SAMPLE>/<sample>.pairs): the two result files one array task writes for a sample."""
    return os.path.join(PER_SAMPLE, f"{sample}.bowtie2.log"), os.path.join(PER_SAMPLE, f"{sample}.pairs")


def done(sample):
    """True when both per-sample result files exist and the bowtie2 log holds the 'overall alignment rate' line."""
    log, pairs = result_paths(sample)
    return os.path.exists(log) and os.path.exists(pairs) and "overall alignment rate" in open(log).read()


def write_sbatch(pilot=None):
    """Write run.sbatch over the 1-based indices of samples without a result (first `pilot` of them if given)."""
    samples = read_samples()
    todo = [i + 1 for i, s in enumerate(samples["sample"]) if not done(s)]
    if pilot:
        todo = todo[:pilot]
    if not todo:
        sys.exit("nothing to do - every sample has a result; run main.py to gather")
    os.makedirs("logs", exist_ok=True)
    array = ",".join(map(str, todo)) if len(todo) < len(samples) else f"1-{len(samples)}"
    text = SBATCH.format(threads=THREADS, array=array, step_dir=os.path.abspath(os.getcwd()), python=PYTHON,
                         date=pd.Timestamp.now().strftime("%Y-%m-%d"), n=len(todo))
    with open("run.sbatch", "w") as fh:
        fh.write(text)
    print(f"wrote run.sbatch for {len(todo)} sample(s) ({'pilot' if pilot else 'all remaining'}); submit with: sbatch run.sbatch")


def run_task(index):
    """Align the first SUBSAMPLE_PAIRS pairs of sample `index` to GRCh38 and count its read pairs."""
    samples = read_samples()
    row = samples.iloc[index - 1]
    os.makedirs(PER_SAMPLE, exist_ok=True)
    log, pairs = result_paths(row["sample"])
    cmd = [BOWTIE2, "-p", str(THREADS), "-x", HOST_INDEX, "-1", row["fastq_r1"], "-2", row["fastq_r2"],
           "-u", str(SUBSAMPLE_PAIRS), "-S", "/dev/null"]
    with open(log + ".part", "w") as fh:
        r = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=fh)
    if r.returncode != 0:
        sys.exit(f"bowtie2 failed for {row['sample']} (see {log}.part)")
    os.replace(log + ".part", log)
    # read pairs = lines in R1 / 4; gzip -dc is single-threaded but the file is read once
    n = subprocess.run(f"gzip -dc '{row['fastq_r1']}' | wc -l", shell=True, capture_output=True, text=True, check=True).stdout.strip()
    with open(pairs, "w") as fh:
        fh.write(f"{int(n) // 4}\n")
    print(f"{row['sample']} done")


def parse_rate(log_text):
    """Extract (overall alignment rate in %, number of reads tested) from bowtie2's summary text; a value is None when its line is absent."""
    m = re.search(r"([\d.]+)% overall alignment rate", log_text)
    tested = re.search(r"^(\d+) reads; of these", log_text, re.M)
    return float(m.group(1)) if m else None, int(tested.group(1)) if tested else None


def gather():
    """Collect per-sample results into sample_host_rate.csv and write report.md."""
    samples = read_samples()
    rows, missing = [], []
    for s in samples["sample"]:
        if not done(s):
            missing.append(s)
            continue
        log, pairs = result_paths(s)
        rate, tested = parse_rate(open(log).read())
        rows.append({"sample": s, "read_pairs": int(open(pairs).read().strip()), "pairs_tested": tested,
                     "host_rate_pct": rate, "flagged": rate is not None and rate > HOST_FLAG_PCT})
    table = pd.DataFrame(rows)
    table.to_csv(os.path.join(OUT_DIR, "sample_host_rate.csv"), index=False)
    q = table["host_rate_pct"].quantile([0, 0.5, 0.9, 1.0]) if len(table) else None
    rp = table["read_pairs"].quantile([0, 0.1, 0.5, 0.9, 1.0]) if len(table) else None
    lines = [
        "# UPMC advanced step 2 - host-read fraction (QC, no filtering)",
        "",
        f"Rule: first {SUBSAMPLE_PAIRS:,} read pairs of each sample aligned to GRCh38 (`GRCh38_noalt_as`, bowtie2 2.4.5, default "
        f"end-to-end mode); the overall alignment rate is the host fraction. Samples above {HOST_FLAG_PCT}% are flagged.",
        "",
        f"Samples with a result: {len(table):,} of {len(samples):,}" + (f"; missing: {', '.join(missing[:10])}{' ...' if len(missing) > 10 else ''}" if missing else ""),
        "",
    ]
    if len(table):
        lines += [
            "| host rate % | min | median | p90 | max |", "|---|---|---|---|---|",
            f"| | {q.iloc[0]:.3f} | {q.iloc[1]:.3f} | {q.iloc[2]:.3f} | {q.iloc[3]:.3f} |",
            "",
            f"Flagged (> {HOST_FLAG_PCT}%): {int(table['flagged'].sum())}" + (": " + ", ".join(table.loc[table['flagged'], 'sample']) if table['flagged'].any() else ""),
            "",
            "| read pairs per sample | min | p10 | median | p90 | max |", "|---|---|---|---|---|---|",
            "| | " + " | ".join(f"{v:,.0f}" for v in rp) + " |",
            "",
            f"Total read pairs: {table['read_pairs'].sum():,}.",
        ]
    lines += ["", "## Outputs", f"- {os.path.abspath(os.path.join(OUT_DIR, 'sample_host_rate.csv'))}", f"- {os.path.abspath(PER_SAMPLE)}/"]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"gathered={len(table)} missing={len(missing)} flagged={int(table['flagged'].sum()) if len(table) else 0}")


if __name__ == "__main__":
    args = sys.argv[1:]
    os.makedirs(OUT_DIR, exist_ok=True)
    if "--write-sbatch" in args:
        pilot = int(args[args.index("--pilot") + 1]) if "--pilot" in args else None
        write_sbatch(pilot)
    elif "--task" in args:
        run_task(int(args[args.index("--task") + 1]))
    else:
        gather()
