#!/usr/bin/env python3
"""
UPMC adjuvant step 3: align every sample to the WoL2 genomes and count reads per genome (Woltka OGU table).

This is the step that puts a shotgun cohort into the same namespace as the AGP 16S data: WoL2
genome IDs are tips of the Greengenes2 tree, so the per-genome counts made here get GG2 taxonomy
in step 4 with the same command AGP used. Alignment follows the WoL2 authors' recommendation:
bowtie2 2.4.5 (the version the index was built with), --very-sensitive, paired reads, SAM kept
minimal (no header, no unaligned reads, no sequences) and gzipped. Woltka then assigns each read
to a genome ("OGU", no taxonomy involved yet) and writes one BIOM table.

Array job with a timing pass first: run --pilot 5, read sacct for Elapsed and MaxRSS, adjust
MEM_MB / TIME / THREADS below if needed, then run the rest. The WoL2 index needs ~68 GB RAM.

    main.py --write-sbatch [--pilot N]   run.sbatch for samples without a .sam.gz yet
    main.py --task I                     align sample I (1-based row of upmc_samples.tsv)
    main.py --write-gather-sbatch        gather.sbatch (4 CPU / 32 GB / 24 h) that runs the gather below as a job
    main.py                              woltka classify over all alignments -> ogu.biom, per-sample mapped reads, report (hours: run it via gather.sbatch)

Inputs   ../../metadata/2026-12-10-1-register-inputs/upmc_samples.tsv
         ../../metadata/2026-12-10-2-host-rate-qc/sample_host_rate.csv      (read pairs per sample, for the mapped fraction)
         ../../../reference/wol2/bowtie2/WoLr2                               (index prefix)
Outputs  ../../metadata/<step>/alignments/<sample>.sam.gz + <sample>.bowtie2.log
         ../../metadata/<step>/ogu.biom                                      genome x sample read counts (Woltka)
         ../../metadata/<step>/sample_alignment.csv                          sample, read_pairs, reads_aligned, pct_aligned, ogus_detected
         ../../metadata/<step>/commands.sh, report.md
Run      cd UPMC-adjuvant-analysis/scp/2026-12-10-3-wol2-alignment
         /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py --write-sbatch --pilot 5 && sbatch run.sbatch
         sacct -M htc -j <ID> --format=JobID,State,Elapsed,MaxRSS -P        then --write-sbatch for the rest; then main.py
"""

import csv
import os
import re
import subprocess
import sys
import time

import pandas as pd

STEP = os.path.basename(os.getcwd())
SAMPLES = "../../metadata/2026-12-10-1-register-inputs/upmc_samples.tsv"
HOST_QC = "../../metadata/2026-12-10-2-host-rate-qc/sample_host_rate.csv"
INDEX = os.environ.get("WOL2_INDEX", os.path.abspath("../../../reference/wol2/bowtie2/WoLr2"))
OUT_DIR = f"../../metadata/{STEP}"
ALN_DIR = os.path.join(OUT_DIR, "alignments")

BOWTIE2 = os.environ.get("BOWTIE2", "/software/rhel9/spack/install/linux-rhel9-x86_64/gcc-11.4.1/bowtie2-2.4.5-gngtmk64vjh2vf6ftwdxogpjyealmnmq/bin/bowtie2")
WOLTKA = os.environ.get("WOLTKA", "/ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/woltka")
PYTHON = "/ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python"
THREADS = 16
MEM_MB = 120000       # UPMC pilot MaxRSS sat at the 100 GB cap (102.4 GB reported) on 8 of 10 tasks; 120 GB keeps clear of it (billing unchanged at 16 CPU)
TIME = "06:00:00"     # per sample; UPMC samples may be deeper than PRIMM - check the pilot
CONCURRENT = 10       # array throttle: 10 x 80 GB at once

SBATCH = """#!/bin/bash
#SBATCH --job-name=upmcadj3-wol2
#SBATCH --cluster=htc
#SBATCH --partition=htc
#SBATCH --cpus-per-task={threads}
#SBATCH --mem={mem}
#SBATCH --time={time}
#SBATCH --array={array}%{concurrent}
#SBATCH --mail-user=sba50@pitt.edu
#SBATCH --mail-type=END,FAIL
#SBATCH --output={step_dir}/logs/upmcadj3-wol2_%A_%a.out
#SBATCH --error={step_dir}/logs/upmcadj3-wol2_%A_%a.err
# written by main.py --write-sbatch on {date}; {n} tasks
cd {step_dir} || exit 1
{python} main.py --task $SLURM_ARRAY_TASK_ID
"""


def read_samples():
    """Read the step-1 sample table (SAMPLES) as strings and keep the rows with both fastq_r1 and fastq_r2 set; returns it re-indexed from 0 (row i =
    array task i + 1)."""
    t = pd.read_csv(SAMPLES, sep="\t", dtype=str, na_filter=False, quoting=csv.QUOTE_NONE)
    return t[(t["fastq_r1"] != "") & (t["fastq_r2"] != "")].reset_index(drop=True)


def paths(sample):
    """(<ALN_DIR>/<sample>.sam.gz, <ALN_DIR>/<sample>.bowtie2.log): the alignment output and bowtie2 log of one sample."""
    return os.path.join(ALN_DIR, f"{sample}.sam.gz"), os.path.join(ALN_DIR, f"{sample}.bowtie2.log")


def done(sample):
    """True when the sample's .sam.gz and bowtie2 log both exist and the log holds the 'overall alignment rate' line (bowtie2 finished)."""
    sam, log = paths(sample)
    return os.path.exists(sam) and os.path.exists(log) and "overall alignment rate" in open(log).read()


def write_sbatch(pilot=None):
    """Write run.sbatch as an array over the samples not yet aligned (with --pilot N: the first N of them) and create logs/; exits if the WoL2 index
    is missing or nothing is left. Prints the submit command; nothing is submitted."""
    samples = read_samples()
    for f in (f"{INDEX}.1.bt2l", f"{INDEX}.rev.2.bt2l"):
        if not os.path.exists(f):
            sys.exit(f"{f} not found - WoL2 index missing or incomplete")
    todo = [i + 1 for i, s in enumerate(samples["sample"]) if not done(s)]
    if pilot:
        todo = todo[:pilot]
    if not todo:
        sys.exit("nothing to do - every sample is aligned; run main.py to classify")
    os.makedirs("logs", exist_ok=True)
    array = ",".join(map(str, todo)) if len(todo) < len(samples) else f"1-{len(samples)}"
    with open("run.sbatch", "w") as fh:
        fh.write(SBATCH.format(threads=THREADS, mem=MEM_MB, time=TIME, array=array, concurrent=CONCURRENT,
                               step_dir=os.path.abspath(os.getcwd()), python=PYTHON,
                               date=pd.Timestamp.now().strftime("%Y-%m-%d"), n=len(todo)))
    print(f"wrote run.sbatch for {len(todo)} sample(s) ({'pilot' if pilot else 'all remaining'}), "
          f"{THREADS} CPU / {MEM_MB} MB / {TIME} each; submit with: sbatch run.sbatch")


def run_task(index):
    """bowtie2 --very-sensitive against WoLr2; minimal gzipped SAM (WoL2 README recipe); summary kept."""
    samples = read_samples()
    row = samples.iloc[index - 1]
    os.makedirs(ALN_DIR, exist_ok=True)
    sam, log = paths(row["sample"])
    tmp = sam + ".part"
    if done(row["sample"]):
        print(f"{row['sample']} already aligned - skipped"); return
    if os.path.exists(tmp) and time.time() - os.path.getmtime(tmp) < 600:
        sys.exit(f"{row['sample']}: {tmp} is being written by another task (modified < 10 min ago) - not starting a second alignment")
    cmd = (f"{BOWTIE2} -p {THREADS} -x {INDEX} -1 '{row['fastq_r1']}' -2 '{row['fastq_r2']}' --very-sensitive "
           f"--no-head --no-unal 2> '{log}.part' | cut -f1-9 | sed 's/$/\\t*\\t*/' | gzip > '{tmp}'")
    r = subprocess.run(["bash", "-o", "pipefail", "-c", cmd])
    if r.returncode != 0:
        sys.exit(f"alignment failed for {row['sample']} (see {log}.part)")
    os.replace(tmp, sam)
    os.replace(log + ".part", log)
    print(f"{row['sample']} aligned")


GATHER_SBATCH = """#!/bin/bash
#SBATCH --job-name=upmcadj3-wol2-gather
#SBATCH --cluster=htc
#SBATCH --partition=htc
#SBATCH --cpus-per-task=4
#SBATCH --mem=32000
#SBATCH --time=24:00:00
#SBATCH --mail-user=sba50@pitt.edu
#SBATCH --mail-type=END,FAIL
#SBATCH --output={step_dir}/logs/upmcadj3-wol2-gather_%j.out
#SBATCH --error={step_dir}/logs/upmcadj3-wol2-gather_%j.err
# written by main.py --write-gather-sbatch on {date}
cd {step_dir} || exit 1
export TMPDIR="${{SLURM_SCRATCH:-/tmp}}"
{python} main.py
"""


def write_gather_sbatch():
    """Write gather.sbatch (GATHER_SBATCH template: the woltka classify + report gather as one job) and create logs/; prints the submit command.
    Nothing is submitted."""
    os.makedirs("logs", exist_ok=True)
    with open("gather.sbatch", "w") as fh:
        fh.write(GATHER_SBATCH.format(step_dir=os.path.abspath(os.getcwd()), python=PYTHON, date=pd.Timestamp.now().strftime("%Y-%m-%d")))
    print("wrote gather.sbatch - submit with: sbatch gather.sbatch")


def gather():
    """woltka classify over the alignment folder -> ogu.biom; per-sample alignment table; report."""
    from biom import load_table
    samples = read_samples()
    missing = [s for s in samples["sample"] if not done(s)]
    if missing:
        sys.exit(f"{len(missing)} samples not aligned yet (e.g. {missing[0]}) - finish the array first")
    ogu = os.path.join(OUT_DIR, "ogu.biom")
    cmd = [WOLTKA, "classify", "--input", ALN_DIR, "--filext", ".sam.gz", "--output", ogu]
    with open(os.path.join(OUT_DIR, "commands.sh"), "w") as fh:
        fh.write(" ".join(cmd) + "\n")
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"woltka failed:\n{r.stderr[-2000:]}")
    table = load_table(ogu)
    reads_per_sample = pd.Series(table.sum(axis="sample"), index=table.ids())
    ogus_per_sample = pd.Series(table.pa(inplace=False).sum(axis="sample"), index=table.ids())
    host = pd.read_csv(HOST_QC, dtype={"sample": str}).set_index("sample")["read_pairs"] if os.path.exists(HOST_QC) else None
    rows = []
    for s in samples["sample"]:
        log = open(paths(s)[1]).read()
        m = re.search(r"([\d.]+)% overall alignment rate", log)
        rows.append({"sample": s, "read_pairs": int(host[s]) if host is not None and s in host.index else "",
                     "bowtie2_pct_aligned": float(m.group(1)) if m else None,
                     "reads_assigned_woltka": int(reads_per_sample.get(s, 0)), "ogus_detected": int(ogus_per_sample.get(s, 0))})
    out = pd.DataFrame(rows)
    out.to_csv(os.path.join(OUT_DIR, "sample_alignment.csv"), index=False)
    q = out["bowtie2_pct_aligned"].quantile([0, 0.1, 0.5, 0.9, 1])
    g = out["ogus_detected"].quantile([0, 0.1, 0.5, 0.9, 1])
    top = pd.Series(table.sum(axis="observation"), index=table.ids(axis="observation")).sort_values(ascending=False)
    lines = [
        "# UPMC adjuvant step 3 - WoL2 alignment and Woltka OGU table",
        "",
        f"Rule: bowtie2 2.4.5 `--very-sensitive`, paired, against WoLr2 ({INDEX}); SAM without header/unaligned/sequences, gzipped; "
        f"`woltka classify` with default settings (each aligned read assigned to one genome; reads with ties are split by Woltka's rules). "
        "Commands in `commands.sh`.",
        "",
        f"Samples: {len(out):,}; genomes (OGUs) with reads: {len(table.ids(axis='observation')):,} of 15,953; "
        f"reads assigned: {reads_per_sample.sum():,.0f}.",
        "",
        "| bowtie2 % reads aligned | min | p10 | median | p90 | max |", "|---|---|---|---|---|---|",
        "| | " + " | ".join(f"{v:.1f}" for v in q) + " |",
        "",
        "| OGUs detected per sample | min | p10 | median | p90 | max |", "|---|---|---|---|---|---|",
        "| | " + " | ".join(f"{v:,.0f}" for v in g) + " |",
        "",
        "## Ten most abundant genomes (reads)",
        "| genome | reads | % |", "|---|---|---|",
    ] + [f"| {gid} | {n:,.0f} | {100 * n / top.sum():.2f} |" for gid, n in top.head(10).items()] + [
        "", "## Outputs", f"- {os.path.abspath(ogu)}", f"- {os.path.abspath(os.path.join(OUT_DIR, 'sample_alignment.csv'))}", f"- {os.path.abspath(ALN_DIR)}/",
    ]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"samples={len(out)} ogus={len(table.ids(axis='observation'))} reads_assigned={reads_per_sample.sum():,.0f} median_pct_aligned={q.iloc[2]:.1f} -> {ogu}")


if __name__ == "__main__":
    args = sys.argv[1:]
    os.makedirs(OUT_DIR, exist_ok=True)
    if "--write-sbatch" in args:
        write_sbatch(int(args[args.index("--pilot") + 1]) if "--pilot" in args else None)
    elif "--write-gather-sbatch" in args:
        write_gather_sbatch()
    elif "--task" in args:
        run_task(int(args[args.index("--task") + 1]))
    else:
        gather()
