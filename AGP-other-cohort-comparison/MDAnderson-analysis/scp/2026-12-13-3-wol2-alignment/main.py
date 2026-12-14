#!/usr/bin/env python3
"""
MD Anderson step 3 (route a): align every WGS run to the WoL2 genomes and count reads per genome (Woltka OGU table).

Same route as UPMC-adjuvant step 3 (this file is that script with the manifest and names changed):
bowtie2 2.4.5 (the version the WoLr2 index was built with), --very-sensitive, paired reads, SAM kept
minimal (no header, no unaligned reads, no sequences) and gzipped; `woltka classify` then assigns each
read to a genome ("OGU") and writes one BIOM table. GG2 taxonomy and the genus table follow in
gg2_genus.py (same folder, qiime2 env), run as a dependent job.

Runs: the 192 WGS runs of metadata/2026-12-13-2-register-local-fastqs/mda_runs_local.tsv
(25 PRJEB22893, Gopalakrishnan 2018; 167 PRJNA770295, Spencer 2021). One run per BioSample, so the
sample id is the run accession. 167 of the PRJNA770295 WGS BioSamples also have a 16S run (route b):
the calibration set between the two assays.

Array job with a timing pass first: --pilot 5 picks five runs spread over the read-depth range
(20/40/60/80/100th percentile of read_count), so the deepest run is in the pilot.

    main.py --write-sbatch [--pilot N]   run.sbatch for runs without a .sam.gz yet
    main.py --task I                     align run I (1-based row of the WGS manifest)
    main.py --write-gather-sbatch        gather.sbatch (4 CPU / 32 GB / 24 h)
    main.py                              woltka classify over all alignments -> ogu.biom, sample_alignment.csv, report.md

Inputs   ../../metadata/2026-12-13-2-register-local-fastqs/mda_runs_local.tsv   (library_strategy == WGS; local_r1/local_r2)
         ../../../reference/wol2/bowtie2/WoLr2                                   (index prefix)
Outputs  ../../metadata/<step>/alignments/<run>.sam.gz + <run>.bowtie2.log
         ../../metadata/<step>/ogu.biom                   genome x run read counts (Woltka)
         ../../metadata/<step>/sample_alignment.csv       run, project, instrument, read_pairs (ENA), bowtie2_pct_aligned, reads_assigned_woltka, ogus_detected
         ../../metadata/<step>/commands.sh, report.md
Run      cd MDAnderson-analysis/scp/2026-12-13-3-wol2-alignment
         /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py --write-sbatch --pilot 5 && sbatch run.sbatch
         sacct -M htc -j <ID> --format=JobID,State,Elapsed,MaxRSS -P        then --write-sbatch for the rest; gather.sbatch; gg2.sbatch
"""

import csv
import os
import re
import subprocess
import sys
import time

import pandas as pd

STEP = os.path.basename(os.getcwd())
MANIFEST = "../../metadata/2026-12-13-2-register-local-fastqs/mda_runs_local.tsv"
INDEX = os.environ.get("WOL2_INDEX", os.path.abspath("../../../reference/wol2/bowtie2/WoLr2"))
OUT_DIR = f"../../metadata/{STEP}"
ALN_DIR = os.path.join(OUT_DIR, "alignments")

BOWTIE2 = os.environ.get("BOWTIE2", "/software/rhel9/spack/install/linux-rhel9-x86_64/gcc-11.4.1/bowtie2-2.4.5-gngtmk64vjh2vf6ftwdxogpjyealmnmq/bin/bowtie2")
WOLTKA = os.environ.get("WOLTKA", "/ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/woltka")
PYTHON = "/ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python"
THREADS = 16
MEM_MB = 120000       # as UPMC step 3 (UPMC MaxRSS median 72 GB, max 123 GB over 210 tasks)
TIME = "06:00:00"     # per run; UPMC median 0.32 h, max 1.3 h at 16 CPU; MDA runs go up to 32.6 M pairs
CONCURRENT = 20       # array throttle for the full run (pilot: 5)
JOB = "mda3-wol2"

SBATCH = """#!/bin/bash
#SBATCH --job-name={job}
#SBATCH --cluster=htc
#SBATCH --partition=htc
#SBATCH --cpus-per-task={threads}
#SBATCH --mem={mem}
#SBATCH --time={time}
#SBATCH --array={array}%{concurrent}
#SBATCH --mail-user=sba50@pitt.edu
#SBATCH --mail-type=END,FAIL
#SBATCH --output={step_dir}/logs/{job}_%A_%a.out
#SBATCH --error={step_dir}/logs/{job}_%A_%a.err
# written by main.py --write-sbatch on {date}; {n} tasks
cd {step_dir} || exit 1
{python} main.py --task $SLURM_ARRAY_TASK_ID
"""


def read_samples():
    """WGS rows of the step-2 manifest, in file order; sample = run accession."""
    t = pd.read_csv(MANIFEST, sep="\t", dtype=str, na_filter=False, quoting=csv.QUOTE_NONE)
    t = t[t["library_strategy"] == "WGS"].reset_index(drop=True)
    missing = t[(t["local_r1"] == "") | (t["local_r2"] == "")]
    if len(missing):
        sys.exit(f"{len(missing)} WGS runs without local paired files (e.g. {missing.iloc[0]['run_accession']}) - step 2 is incomplete")
    t["sample"] = t["run_accession"]
    t["read_count"] = t["read_count"].astype(int)
    return t


def paths(sample):
    """(<ALN_DIR>/<sample>.sam.gz, <ALN_DIR>/<sample>.bowtie2.log): the alignment output and bowtie2 log of one WGS run."""
    return os.path.join(ALN_DIR, f"{sample}.sam.gz"), os.path.join(ALN_DIR, f"{sample}.bowtie2.log")


def done(sample):
    """True when the run's .sam.gz and bowtie2 log both exist and the log holds the 'overall alignment rate' line (bowtie2 finished)."""
    sam, log = paths(sample)
    return os.path.exists(sam) and os.path.exists(log) and "overall alignment rate" in open(log).read()


def pilot_rows(samples, n):
    """n runs spread over the read-depth range (quantile ranks), deepest run included."""
    order = samples["read_count"].sort_values().index.tolist()
    picks = [order[min(len(order) - 1, round(len(order) * (k + 1) / n) - 1)] for k in range(n)]
    return sorted(set(i + 1 for i in picks))


def write_sbatch(pilot=None):
    """Write run.sbatch as an array over the WGS runs not yet aligned (with --pilot N: the N runs pilot_rows picks across the read-depth range) and
    create logs/; exits if the WoL2 index is missing or nothing is left. Prints the submit command and the pilot rows; nothing is submitted."""
    samples = read_samples()
    for f in (f"{INDEX}.1.bt2l", f"{INDEX}.rev.2.bt2l"):
        if not os.path.exists(f):
            sys.exit(f"{f} not found - WoL2 index missing or incomplete")
    todo = [i + 1 for i, s in enumerate(samples["sample"]) if not done(s)]
    if pilot:
        todo = [i for i in pilot_rows(samples, pilot) if i in todo]
    if not todo:
        sys.exit("nothing to do - every run is aligned; run main.py (gather) next")
    os.makedirs("logs", exist_ok=True)
    array = ",".join(map(str, todo)) if len(todo) < len(samples) else f"1-{len(samples)}"
    concurrent = min(CONCURRENT, len(todo))
    with open("run.sbatch", "w") as fh:
        fh.write(SBATCH.format(job=JOB, threads=THREADS, mem=MEM_MB, time=TIME, array=array, concurrent=concurrent,
                               step_dir=os.path.abspath(os.getcwd()), python=PYTHON,
                               date=pd.Timestamp.now().strftime("%Y-%m-%d"), n=len(todo)))
    picked = samples.iloc[[i - 1 for i in todo]]
    print(f"wrote run.sbatch for {len(todo)} run(s) ({'pilot' if pilot else 'all remaining'}), "
          f"{THREADS} CPU / {MEM_MB} MB / {TIME} each, %{concurrent}; submit with: sbatch run.sbatch")
    if pilot:
        print(picked[["sample", "project", "instrument_model", "read_count"]].to_string(index=False))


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
    cmd = (f"{BOWTIE2} -p {THREADS} -x {INDEX} -1 '{row['local_r1']}' -2 '{row['local_r2']}' --very-sensitive "
           f"--no-head --no-unal 2> '{log}.part' | cut -f1-9 | sed 's/$/\\t*\\t*/' | gzip > '{tmp}'")
    t0 = time.time()
    r = subprocess.run(["bash", "-o", "pipefail", "-c", cmd])
    if r.returncode != 0:
        sys.exit(f"alignment failed for {row['sample']} (see {log}.part)")
    os.replace(tmp, sam)
    os.replace(log + ".part", log)
    print(f"{row['sample']} aligned in {(time.time() - t0) / 60:.1f} min ({row['read_count']:,} read pairs)")


GATHER_SBATCH = """#!/bin/bash
#SBATCH --job-name={job}-gather
#SBATCH --cluster=htc
#SBATCH --partition=htc
#SBATCH --cpus-per-task=4
#SBATCH --mem=32000
#SBATCH --time=24:00:00
#SBATCH --mail-user=sba50@pitt.edu
#SBATCH --mail-type=END,FAIL
#SBATCH --output={step_dir}/logs/{job}-gather_%j.out
#SBATCH --error={step_dir}/logs/{job}-gather_%j.err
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
        fh.write(GATHER_SBATCH.format(job=JOB, step_dir=os.path.abspath(os.getcwd()), python=PYTHON, date=pd.Timestamp.now().strftime("%Y-%m-%d")))
    print("wrote gather.sbatch - submit with: sbatch [--dependency=afterok:<array job>] gather.sbatch")


def alignment_table(samples):
    """Per-run bowtie2 summary from the logs (also used by the pilot check, before gather)."""
    rows = []
    for _, row in samples.iterrows():
        sam, log = paths(row["sample"])
        pct = None
        if os.path.exists(log):
            m = re.search(r"([\d.]+)% overall alignment rate", open(log).read())
            pct = float(m.group(1)) if m else None
        rows.append({"sample": row["sample"], "project": row["project"], "instrument_model": row["instrument_model"],
                     "sample_accession": row["sample_accession"], "read_pairs": row["read_count"],
                     "bowtie2_pct_aligned": pct, "sam_gb": round(os.path.getsize(sam) / 1e9, 3) if os.path.exists(sam) else None})
    return pd.DataFrame(rows)


def gather():
    """woltka classify over the alignment folder -> ogu.biom; per-run alignment table; report."""
    from biom import load_table
    samples = read_samples()
    missing = [s for s in samples["sample"] if not done(s)]
    if missing:
        sys.exit(f"{len(missing)} runs not aligned yet (e.g. {missing[0]}) - finish the array first")
    ogu = os.path.join(OUT_DIR, "ogu.biom")
    cmd = [WOLTKA, "classify", "--input", ALN_DIR, "--filext", ".sam.gz", "--output", ogu]
    with open(os.path.join(OUT_DIR, "commands.sh"), "a") as fh:   # append: the submission commands are recorded above
        fh.write("# appended by scp/%s/main.py (gather)\n" % STEP)
        fh.write(f"# per run (array task): {BOWTIE2} -p {THREADS} -x {INDEX} -1 <r1> -2 <r2> --very-sensitive --no-head --no-unal | cut -f1-9 | sed 's/$/\\t*\\t*/' | gzip > alignments/<run>.sam.gz\n")
        fh.write(" ".join(cmd) + "\n")
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"woltka failed:\n{r.stderr[-2000:]}")
    table = load_table(ogu)
    reads_per_sample = pd.Series(table.sum(axis="sample"), index=table.ids())
    ogus_per_sample = pd.Series(table.pa(inplace=False).sum(axis="sample"), index=table.ids())
    out = alignment_table(samples)
    out["reads_assigned_woltka"] = [int(reads_per_sample.get(s, 0)) for s in out["sample"]]
    out["ogus_detected"] = [int(ogus_per_sample.get(s, 0)) for s in out["sample"]]
    out.to_csv(os.path.join(OUT_DIR, "sample_alignment.csv"), index=False)
    q = out["bowtie2_pct_aligned"].quantile([0, 0.1, 0.5, 0.9, 1])
    g = out["ogus_detected"].quantile([0, 0.1, 0.5, 0.9, 1])
    top = pd.Series(table.sum(axis="observation"), index=table.ids(axis="observation")).sort_values(ascending=False)
    by = out.groupby(["project", "instrument_model"]).agg(runs=("sample", "size"), read_pairs_median=("read_pairs", "median"),
                                                          pct_aligned_median=("bowtie2_pct_aligned", "median"),
                                                          ogus_median=("ogus_detected", "median")).reset_index()
    lines = [
        "# MD Anderson step 3 (route a) - WoL2 alignment and Woltka OGU table",
        "",
        f"Rule: bowtie2 2.4.5 `--very-sensitive`, paired, against WoLr2 ({INDEX}); SAM without header/unaligned/sequences, gzipped; "
        f"`woltka classify` with default settings (each aligned read assigned to one genome; reads with ties are split by Woltka's rules). "
        "Same route and parameters as UPMC-adjuvant step 3. Commands in `commands.sh`. GG2 taxonomy and genus table: `report_gg2.md` (gg2_genus.py).",
        "",
        f"Runs: {len(out):,} (one per BioSample); genomes (OGUs) with reads: {len(table.ids(axis='observation')):,} of 15,953; "
        f"reads assigned: {reads_per_sample.sum():,.0f}.",
        "",
        "| project | instrument | runs | read pairs (median) | % aligned (median) | OGUs (median) |", "|---|---|---|---|---|---|",
    ] + [f"| {r.project} | {r.instrument_model} | {r.runs} | {r.read_pairs_median:,.0f} | {r.pct_aligned_median:.1f} | {r.ogus_median:,.0f} |" for r in by.itertuples()] + [
        "",
        "| bowtie2 % reads aligned | min | p10 | median | p90 | max |", "|---|---|---|---|---|---|",
        "| | " + " | ".join(f"{v:.1f}" for v in q) + " |",
        "",
        "| OGUs detected per run | min | p10 | median | p90 | max |", "|---|---|---|---|---|---|",
        "| | " + " | ".join(f"{v:,.0f}" for v in g) + " |",
        "",
        f"Runs with fewer than 1,000,000 read pairs (ENA read_count): {int((out['read_pairs'] < 1_000_000).sum())} "
        f"({', '.join(out.loc[out['read_pairs'] < 1_000_000, 'sample'])}) - kept in the table; a depth rule is a later step's decision.",
        "",
        "## Ten most abundant genomes (reads)",
        "| genome | reads | % |", "|---|---|---|",
    ] + [f"| {gid} | {n:,.0f} | {100 * n / top.sum():.2f} |" for gid, n in top.head(10).items()] + [
        "", "## Outputs", f"- {os.path.abspath(ogu)}", f"- {os.path.abspath(os.path.join(OUT_DIR, 'sample_alignment.csv'))}", f"- {os.path.abspath(ALN_DIR)}/",
    ]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"runs={len(out)} ogus={len(table.ids(axis='observation'))} reads_assigned={reads_per_sample.sum():,.0f} median_pct_aligned={q.iloc[2]:.1f} -> {ogu}")


if __name__ == "__main__":
    args = sys.argv[1:]
    os.makedirs(OUT_DIR, exist_ok=True)
    if "--write-sbatch" in args:
        write_sbatch(int(args[args.index("--pilot") + 1]) if "--pilot" in args else None)
    elif "--write-gather-sbatch" in args:
        write_gather_sbatch()
    elif "--task" in args:
        run_task(int(args[args.index("--task") + 1]))
    elif "--status" in args:
        t = alignment_table(read_samples())
        print(t.dropna(subset=["bowtie2_pct_aligned"]).to_string(index=False))
        print(f"aligned {t['bowtie2_pct_aligned'].notna().sum()} of {len(t)}")
    else:
        gather()
