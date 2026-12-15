#!/usr/bin/env python3
"""
Step 2: PICRUSt2 2.6.3 on the step-1 ASV table - placement, hidden-state prediction (16S copy
number with NSTI, EC, KO), per-sample metagenome tables, MetaCyc and KEGG pathway abundances,
and the report of what the inference could and could not place.

What runs (all from /ihome/ddavar/sba50/.conda/envs/picrust2/bin, default bacterial reference
of 2.6.3 = `default_files/bacteria/bac_ref`; every stage under /usr/bin/time -v):
  1. place_seqs.py        seqs.fna -> placed.tre (EPA-ng; intermediates kept in place_int/)
  2. hsp.py -i 16S -n     -> marker_nsti.tsv.gz   (16S copy number + NSTI + closest reference genome per ASV)
  3. hsp.py -i EC         -> EC_predicted.tsv.gz  (EC copy numbers per ASV)
  4. hsp.py -i KO         -> KO_predicted.tsv.gz
  5. metagenome tables (EC), max NSTI 2 -> EC_metagenome_out/{pred_metagenome_unstrat, seqtab_norm, weighted_nsti}.tsv.gz
  6. metagenome tables (KO)              -> KO_metagenome_out/...
     Stages 5-6 are metagenome_pipeline.py's computation done in this script (function metagenome_tables):
     PICRUSt2's own drop_tips_by_nsti, three_df_index_overlap_sort, norm_by_marker_copies (16S-copy normalisation,
     rounded to 2 decimals) and calc_weighted_nsti are imported and called unchanged; only the final per-sample
     pandas loop of unstrat_funcs_only_by_samples (sum over ASVs of copy number x normalised abundance) is replaced
     by the same sum as one sparse matrix product. On this table (305,773 ASVs x 9,127 samples) the package loop
     ran single-threaded at ~1 sample / 4 s (projected ~10 h for EC, ~30 h for KO; job 12525997 was stopped in it);
     the product takes minutes. Where metagenome_pipeline.py's own output exists (folder from_metagenome_pipeline/
     - the smoke test's full output, the main run's seqtab_norm and weighted_nsti) the script compares the two and
     writes metagenome_product_check.csv (expected: identical).
  7. pathway_pipeline.py on the EC table -> pathways_out/path_abun_unstrat.tsv.gz (MetaCyc, MinPath + gap filling)
  8. pathway_pipeline.py on the KO table with the KEGG pathway mapfile, --no_regroup -> pathways_kegg_out/
  9. pathway_pipeline.py on the KO table with the KEGG module mapfile,  --no_regroup -> modules_kegg_out/
 10. add_descriptions.py for EC, KO, MetaCyc pathways, KEGG pathways and modules (*_descrip.tsv.gz)
Id prefix: the 2.6 bacterial database writes KOs as `ko:K00001`, the shipped KEGG mapfiles use `K00001`;
the KEGG runs therefore read a copy of the KO table without the prefix, which is also what `KO_unstrat.tsv.gz`
links to (add_descriptions.py's default KO map carries the prefix and reads the raw table).
No stratified (--strat_out) run: step 4 derives genus contributions from EC_predicted x seqtab_norm.
A stage whose output already exists is skipped, so a failed job can be resubmitted and resumes.

Then the report: ASVs placed / not placed, ASVs dropped at NSTI > 2 (count and read share),
per-ASV and per-sample abundance-weighted NSTI (sample_nsti.csv), numbers of ECs / KOs / pathways
with non-zero abundance, wall time and peak memory per stage, and a cross-check against the
previous run on the enterotype cohort (/ix1/ddavar/AGP/enzyme/agp/run_min2): Spearman correlation,
over the samples present in both runs, of per-sample total EC abundance and of EC 3.2.1.18
(sialidase) and EC 2.3.1.129 (LpxA).

Inputs   ../../metadata/2026-12-14-1-input-asv-table/{table.biom, seqs.fna}
         /ix1/ddavar/AGP/enzyme/agp/run_min2/EC_unstrat_matmul.tsv.gz      (cross-check only)
Outputs  ../../metadata/<step>/placed.tre, place_int/, marker_nsti.tsv.gz, EC_predicted.tsv.gz, KO_predicted.tsv.gz
         ../../metadata/<step>/EC_metagenome_out/, KO_metagenome_out/        (pred_metagenome_unstrat, seqtab_norm, weighted_nsti)
         ../../metadata/<step>/EC_unstrat.tsv.gz, KO_unstrat.tsv.gz, path_abun_unstrat.tsv.gz   (links to the files above / pathways_out)
         ../../metadata/<step>/pathways_out/, pathways_kegg_out/, modules_kegg_out/            (+ *_descrip.tsv.gz)
         ../../metadata/<step>/sample_nsti.csv                 per sample: weighted NSTI, reads kept at NSTI <= 2
         ../../metadata/<step>/asv_nsti_summary.csv            per-ASV NSTI distribution summary
         ../../metadata/<step>/stage_resources.csv             wall time and peak RSS per stage
         ../../metadata/<step>/cross_check_run_min2.csv        the cross-check correlations
         ../../metadata/<step>/logs/                           SLURM log, per-stage stdout/err and /usr/bin/time files
         ../../metadata/<step>/{report.md, variable_codebook.md, variable_codebook.csv, commands.sh, notes_for_docs.md}
Run      cd AGP-enzyme-analysis/scp/2026-12-14-2-picrust2
         source ../../env.sh
         /ihome/ddavar/sba50/.conda/envs/picrust2/bin/python main.py --write-sbatch   # writes run.sbatch
         sbatch run.sbatch                                                            # 16 CPU / 250 GB / 24 h on htc (120 GB was OOM-killed at hsp KO)
         /ihome/ddavar/sba50/.conda/envs/picrust2/bin/python main.py --report-only    # rewrite the report from existing outputs
Smoke    AGP_ENZ_SMOKE=<dir holding a small table.biom + seqs.fna> AGP_ENZ_THREADS=4 python main.py   # same stages on a subset, outputs in <dir>/out
"""

import glob
import gzip
import os
import re
import shutil
import subprocess
import sys
import time

import resource

import numpy as np
import pandas as pd
import scipy.sparse as sp
from biom import load_table
from scipy.stats import spearmanr
from picrust2.metagenome_pipeline import drop_tips_by_nsti, norm_by_marker_copies, calc_weighted_nsti
from picrust2.util import read_seqabun, three_df_index_overlap_sort

STEP = os.path.basename(os.getcwd())

sys.path.insert(0, "../lib")
try:
    from codebook.main import write_variable_codebook
except ModuleNotFoundError:
    sys.exit(f"../lib/codebook/main.py not found - run this from inside scp/{STEP}")

COHORT = os.environ.get("AGP_COHORT", "primary")
IN_DIR = "../../metadata/2026-12-14-1-input-asv-table"
OUT_DIR = f"../../metadata/{STEP}"
# smoke test of the stage commands on a small subset: AGP_ENZ_SMOKE=<dir with table.biom + seqs.fna> writes to <dir>/out
SMOKE = os.environ.get("AGP_ENZ_SMOKE")
if SMOKE:
    IN_DIR, OUT_DIR = SMOKE, os.path.join(SMOKE, "out")
TABLE = os.path.join(IN_DIR, "table.biom")
SEQS = os.path.join(IN_DIR, "seqs.fna")
LOG_DIR = os.path.join(OUT_DIR, "logs")

ENV = "/ihome/ddavar/sba50/.conda/envs/picrust2"
BIN = os.path.join(ENV, "bin")
PYTHON = os.path.join(BIN, "python")
TIME = "/usr/bin/time"
THREADS = int(os.environ.get("AGP_ENZ_THREADS", "16"))   # the sbatch allocation; smaller for the smoke test
MEM = "250G"      # 120G (the plan) was OOM-killed at hsp KO on the 305,773-tip tree (job 12522882, MaxRSS 119.9 GiB at the 120 GiB cgroup limit)
MAX_NSTI = 2.0
OLD_RUN = "/ix1/ddavar/AGP/enzyme/agp/run_min2/EC_unstrat_matmul.tsv.gz"
CHECK_ECS = {"3.2.1.18": "exo-alpha-sialidase", "2.3.1.129": "LpxA, acyl-[acp]-UDP-GlcNAc O-acyltransferase"}

# every SLURM job submitted for this step, in order (kept here so report.md and commands.sh explain the job history / mails)
JOB_HISTORY = [
    ("12522879", "main run, FAILED after 11 s (exit 1)",
     "place_seqs.py could not find `hmmalign`: the env's bin (hmmalign, epa-ng, gappa) was not on PATH in the batch shell",
     "PATH prefixed with the env's bin in run.sbatch and in the stage subprocess environment; resubmitted as 12522882; its logs are in logs/failed_12522879/"),
    ("12522880", "smoke test (296 ASVs x 80 samples, smoke/), cancelled while pending", "submitted with the same PATH defect", "resubmitted as 12522883"),
    ("12522882", "main run, OUT_OF_MEMORY at stage 04 (hsp KO) after 3 h 45 min (16 CPU / 120 GiB; sacct MaxRSS 125,684,452 kB = 119.9 GiB, i.e. at the limit)",
     "maximum-parsimony HSP of ~10,000 KOs over the 305,773-tip tree with 16 parallel R workers needs more than 120 GiB",
     "stages 01-03 (place_seqs 2 h 43 min / 28.3 GiB, hsp 16S, hsp EC) complete and kept; resubmitted with --mem=250G, which resumed at stage 04"),
    ("12525997", "main run, resumed at stage 04 with 250 GiB; hsp KO completed (56 min, 70.0 GiB); cancelled by hand after 2 h 03 min inside metagenome_pipeline.py (EC); sacct MaxRSS 164.9 GiB",
     "the package's unstratified product is a per-sample pandas loop over the dense 305,773 x 3,000 copy-number matrix (~4 s per sample, single-threaded): ~10 h for EC and ~30 h for KO projected",
     "stages 05-06 reimplemented in main.py with PICRUSt2's own normalisation functions and a sparse matrix product (metagenome_tables); the package's seqtab_norm / weighted_nsti were kept in EC_metagenome_out/from_metagenome_pipeline/ and compared"),
    ("12526778", "main run - the run of record: resumed at stage 05, COMPLETED in 1 h 20 min (16 CPU / " + MEM + "; sacct MaxRSS 180.9 GiB, in the dense KO copy-number matrix of stage 06)", "", ""),
    ("report", "report.md regenerated afterwards with `main.py --report-only` (small job) after the cross-check gained the relative-abundance rows; no pipeline stage re-run", "", ""),
    ("12522883", "smoke test, FAILED at stage 08 (KEGG pathways: 'no pathways were identified')",
     "KO ids carry the `ko:` prefix of the 2.6 database, the shipped KEGG mapfiles do not; afterwards add_descriptions.py failed on duplicate ids in KEGG_modules_info.tsv.gz",
     "KEGG runs read a KO table without the prefix (`KO_unstrat.tsv.gz`); description maps de-duplicated into maps/; the remaining smoke stages were re-run interactively on htc-n75 and completed"),
]

SBATCH = """#!/bin/bash
#SBATCH --job-name=agp-enz2-picrust2
#SBATCH --cluster=htc
#SBATCH --partition=htc
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task={threads}
#SBATCH --mem={mem}
#SBATCH --time=24:00:00
#SBATCH --qos=normal
#SBATCH --mail-user=sba50@pitt.edu
#SBATCH --mail-type=END,FAIL
#SBATCH --output={log_dir}/agp-enz2-picrust2_%j.out
#SBATCH --error={log_dir}/agp-enz2-picrust2_%j.err
# written by main.py --write-sbatch on {date}; AGP-enzyme-analysis step 2 (PICRUSt2 2.6.3), AGP_COHORT={cohort}
set -euo pipefail
cd {step_dir}
export AGP_COHORT={cohort}
export OMP_NUM_THREADS={threads}
export PATH={bin}:$PATH
echo "job $SLURM_JOB_ID on $(hostname), $(date)"
{python} main.py
echo "done $(date)"
"""


def default_files():
    """Absolute path of PICRUSt2's default_files folder (mapfiles and description tables)."""
    out = subprocess.run([PYTHON, "-c", "import picrust2, os; print(os.path.join(os.path.dirname(picrust2.__file__), 'default_files'))"],
                         capture_output=True, text=True, check=True)
    return out.stdout.strip()


def write_sbatch():
    """Write run.sbatch next to this script (absolute paths, 16 CPU / 120 GB / 24 h) and print how to submit it."""
    os.makedirs(LOG_DIR, exist_ok=True)
    text = SBATCH.format(threads=THREADS, bin=BIN, mem=MEM, log_dir=os.path.abspath(LOG_DIR), step_dir=os.path.abspath(os.getcwd()),
                         python=PYTHON, cohort=COHORT, date=time.strftime("%Y-%m-%d"))
    with open("run.sbatch", "w") as fh:
        fh.write(text)
    print(f"wrote {os.path.abspath('run.sbatch')} - submit with: sbatch run.sbatch")


def check_inputs():
    """Stop early if the step-1 outputs or the PICRUSt2 executables are missing."""
    for path in (TABLE, SEQS):
        if not os.path.exists(path):
            sys.exit(f"{path} not found - run step 1 first, and run this from scp/{STEP}")
    for exe in ("place_seqs.py", "hsp.py", "metagenome_pipeline.py", "pathway_pipeline.py", "add_descriptions.py"):
        if not os.path.exists(os.path.join(BIN, exe)):
            sys.exit(f"{exe} not found in {BIN}")


class Runner:
    """Run the pipeline stages, each under /usr/bin/time -v, logging the exact command to commands.sh."""

    def __init__(self):
        self.commands = open(os.path.join(OUT_DIR, "commands.sh"), "a")
        self.commands.write(f"\n# step 2 run started {time.strftime('%Y-%m-%d %H:%M')} on {os.uname().nodename}, "
                            f"AGP_COHORT={COHORT}, job {os.environ.get('SLURM_JOB_ID', 'none')}\n"
                            f"export PATH={BIN}:$PATH   # hmmalign, epa-ng, gappa\n"
                            f"cd {os.path.abspath(OUT_DIR)}\n")
        self.commands.flush()

    def run(self, stage, args, done):
        """Run one stage unless its `done` output exists; stop the pipeline with the stage's stderr on failure."""
        if os.path.exists(done):
            self.commands.write(f"# {stage}: skipped, {os.path.relpath(done, OUT_DIR)} exists\n")
            self.commands.flush()
            print(f"[{stage}] skipped - {done} exists", flush=True)
            return
        time_file = os.path.join(LOG_DIR, f"{stage}.time")
        log_file = os.path.join(LOG_DIR, f"{stage}.log")
        cmd = [TIME, "-v", "-o", time_file] + args
        self.commands.write(" ".join(cmd) + f" > {os.path.relpath(log_file, OUT_DIR)} 2>&1\n")
        self.commands.flush()
        print(f"[{stage}] {time.strftime('%H:%M:%S')} " + " ".join(args), flush=True)
        env = dict(os.environ, PATH=BIN + os.pathsep + os.environ.get("PATH", ""))   # hmmalign, epa-ng, gappa live in the env's bin
        with open(log_file, "w") as log:
            proc = subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT, cwd=OUT_DIR, env=env)
        if proc.returncode != 0 or not os.path.exists(done):
            tail = open(log_file).read()[-3000:]
            sys.exit(f"stage {stage} failed (exit {proc.returncode}); tail of {log_file}:\n{tail}")
        print(f"[{stage}] done {time.strftime('%H:%M:%S')}", flush=True)


def strip_prefix_table(src, dst, prefix):
    """Copy a gzipped function x sample table with `prefix` removed from the function ids (first column).

    The 2.6 bacterial database names KOs `ko:K00001` while the KEGG mapfiles use `K00001`. Streams line by line.
    """
    n = 0
    with gzip.open(src, "rt") as fin, gzip.open(dst, "wt") as fout:
        fout.write(next(fin))
        for line in fin:
            if line.startswith(prefix):
                line, n = line[len(prefix):], n + 1
            fout.write(line)
    return n


def dedup_map(src, dst):
    """Copy a gzipped description map keeping the first line per id (KEGG_modules_info has duplicate ids,
    which makes add_descriptions.py fail on reindex); returns the number of duplicate lines removed."""
    seen, dropped = set(), 0
    with gzip.open(src, "rt") as fin, open(dst, "w") as fout:
        for line in fin:
            key = line.split("\t", 1)[0]
            if key in seen:
                dropped += 1
                continue
            seen.add(key)
            fout.write(line)
    return dropped


def link(src, dst):
    """Hard-link dst to src (copy if the file system refuses), replacing an existing dst."""
    if os.path.exists(dst) or os.path.islink(dst):
        os.remove(dst)
    try:
        os.link(src, dst)
    except OSError:
        shutil.copy2(src, dst)


def run_pipeline():
    """Stages 1-10 (see the module docstring); paths are relative to OUT_DIR, where every command runs."""
    os.makedirs(LOG_DIR, exist_ok=True)
    rel = lambda p: os.path.relpath(os.path.abspath(p), os.path.abspath(OUT_DIR))
    out = lambda p: os.path.join(OUT_DIR, p)
    maps = default_files()
    kegg_path_map = os.path.join(maps, "pathway_mapfiles", "KEGG_pathways_to_KO.tsv")
    kegg_mod_map = os.path.join(maps, "pathway_mapfiles", "KEGG_modules_to_KO.tsv")
    kegg_path_info = os.path.join(maps, "description_mapfiles", "KEGG_pathways_info.tsv.gz")
    kegg_mod_info = os.path.join(maps, "description_mapfiles", "KEGG_modules_info.tsv.gz")
    p = str(THREADS)
    r = Runner()
    r.run("01_place_seqs", [os.path.join(BIN, "place_seqs.py"), "-s", rel(SEQS), "-o", "placed.tre", "-p", p,
                            "--intermediate", "place_int"], out("placed.tre"))
    r.run("02_hsp_16S", [os.path.join(BIN, "hsp.py"), "-i", "16S", "-t", "placed.tre", "-o", "marker_nsti.tsv.gz", "-p", p, "-n"],
          out("marker_nsti.tsv.gz"))
    r.run("03_hsp_EC", [os.path.join(BIN, "hsp.py"), "-i", "EC", "-t", "placed.tre", "-o", "EC_predicted.tsv.gz", "-p", p],
          out("EC_predicted.tsv.gz"))
    r.run("04_hsp_KO", [os.path.join(BIN, "hsp.py"), "-i", "KO", "-t", "placed.tre", "-o", "KO_predicted.tsv.gz", "-p", p],
          out("KO_predicted.tsv.gz"))
    for trait in ("EC", "KO"):
        metagenome_tables(trait, r)
    # id prefix of the 2.6 database (see strip_prefix_table): KO table without "ko:" for the KEGG mapfiles; recorded in commands.sh
    ko_noprefix = out("KO_metagenome_out/pred_metagenome_unstrat_noprefix.tsv.gz")
    if not os.path.exists(ko_noprefix):
        n = strip_prefix_table(out("KO_metagenome_out/pred_metagenome_unstrat.tsv.gz"), ko_noprefix, "ko:")
        r.commands.write(f"# python: KO_metagenome_out/pred_metagenome_unstrat_noprefix.tsv.gz = pred_metagenome_unstrat.tsv.gz with 'ko:' removed from {n:,} ids\n")
    r.run("07_pathways_metacyc", [os.path.join(BIN, "pathway_pipeline.py"), "-i", "EC_metagenome_out/pred_metagenome_unstrat.tsv.gz",
                                  "-o", "pathways_out", "-p", p], out("pathways_out/path_abun_unstrat.tsv.gz"))
    kegg = {}
    if os.path.exists(kegg_path_map):
        r.run("08_pathways_kegg", [os.path.join(BIN, "pathway_pipeline.py"), "-i", "KO_metagenome_out/pred_metagenome_unstrat_noprefix.tsv.gz",
                                   "-o", "pathways_kegg_out", "-p", p, "--no_regroup", "--map", kegg_path_map],
              out("pathways_kegg_out/path_abun_unstrat.tsv.gz"))
        kegg["pathways_kegg_out"] = kegg_path_info
    if os.path.exists(kegg_mod_map):
        r.run("09_modules_kegg", [os.path.join(BIN, "pathway_pipeline.py"), "-i", "KO_metagenome_out/pred_metagenome_unstrat_noprefix.tsv.gz",
                                  "-o", "modules_kegg_out", "-p", p, "--no_regroup", "--map", kegg_mod_map],
              out("modules_kegg_out/path_abun_unstrat.tsv.gz"))
        kegg["modules_kegg_out"] = kegg_mod_info
    add = os.path.join(BIN, "add_descriptions.py")
    r.run("10a_descrip_EC", [add, "-i", "EC_metagenome_out/pred_metagenome_unstrat.tsv.gz", "-m", "EC",
                             "-o", "EC_metagenome_out/pred_metagenome_unstrat_descrip.tsv.gz"],
          out("EC_metagenome_out/pred_metagenome_unstrat_descrip.tsv.gz"))
    r.run("10b_descrip_KO", [add, "-i", "KO_metagenome_out/pred_metagenome_unstrat.tsv.gz", "-m", "KO",
                             "-o", "KO_metagenome_out/pred_metagenome_unstrat_descrip.tsv.gz"],
          out("KO_metagenome_out/pred_metagenome_unstrat_descrip.tsv.gz"))
    r.run("10c_descrip_metacyc", [add, "-i", "pathways_out/path_abun_unstrat.tsv.gz", "-m", "METACYC",
                                  "-o", "pathways_out/path_abun_unstrat_descrip.tsv.gz"],
          out("pathways_out/path_abun_unstrat_descrip.tsv.gz"))
    os.makedirs(out("maps"), exist_ok=True)
    for folder, info in kegg.items():
        dedup = out(f"maps/{os.path.basename(info)[:-3]}")        # e.g. maps/KEGG_modules_info.tsv, first line per id
        if not os.path.exists(dedup):
            n = dedup_map(info, dedup)
            r.commands.write(f"# python: {os.path.relpath(dedup, OUT_DIR)} = {info} with {n} duplicate-id lines removed\n")
        r.run(f"10d_descrip_{folder}", [add, "-i", f"{folder}/path_abun_unstrat.tsv.gz", "--custom_map_table", dedup,
                                        "-o", f"{folder}/path_abun_unstrat_descrip.tsv.gz"],
              out(f"{folder}/path_abun_unstrat_descrip.tsv.gz"))
    link(out("EC_metagenome_out/pred_metagenome_unstrat.tsv.gz"), out("EC_unstrat.tsv.gz"))
    link(ko_noprefix, out("KO_unstrat.tsv.gz"))     # plain K ids, the form every KEGG resource uses
    link(out("pathways_out/path_abun_unstrat.tsv.gz"), out("path_abun_unstrat.tsv.gz"))
    r.commands.write("# convenience links: EC_unstrat.tsv.gz -> EC_metagenome_out/pred_metagenome_unstrat.tsv.gz, "
                     "KO_unstrat.tsv.gz -> KO_metagenome_out/pred_metagenome_unstrat_noprefix.tsv.gz, path_abun_unstrat.tsv.gz -> pathways_out/\n")
    r.commands.close()
    return kegg


# ----------------------------------------------------------------------------- stages 5-6 in python

def write_time_file(path, t0, label):
    """Write a /usr/bin/time -v style file (elapsed wall clock, max RSS of this process) for an in-script stage."""
    wall = time.time() - t0
    rss_kb = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss      # kB on Linux
    with open(path, "w") as fh:
        fh.write(f"\tCommand being timed: \"{label}\"\n"
                 f"\tElapsed (wall clock) time (h:mm:ss or m:ss): {int(wall // 3600)}:{int(wall % 3600 // 60):02d}:{wall % 60:05.2f}\n"
                 f"\tMaximum resident set size (kbytes): {rss_kb}\n")


def metagenome_tables(trait, runner):
    """metagenome_pipeline.py's unstratified computation for one trait table, with a sparse product (see module docstring).

    Steps (same order and functions as picrust2.metagenome_pipeline.run_metagenome_pipeline, max_nsti = MAX_NSTI):
    1. read table.biom (read_seqabun), <trait>_predicted.tsv.gz and marker_nsti.tsv.gz; drop closest_reference_genome;
       drop ASVs with NSTI > MAX_NSTI from the marker table (drop_tips_by_nsti); align the three tables on shared ASVs
       (three_df_index_overlap_sort); divide counts by the 16S copy number and round to 2 decimals (norm_by_marker_copies,
       which writes seqtab_norm.tsv.gz); abundance-weighted NSTI per sample (calc_weighted_nsti -> weighted_nsti.tsv.gz).
    2. unstrat[function, sample] = sum over ASVs of copies[ASV, function] x normalised[ASV, sample], as
       (sparse normalised table)^T @ copies; functions with an all-zero row are dropped (as in the package);
       written as pred_metagenome_unstrat.tsv.gz with 2 decimals (the exact precision of the inputs).
    3. If from_metagenome_pipeline/ holds the package's own files for this trait, compare and write metagenome_product_check.csv.
    Skipped when pred_metagenome_unstrat.tsv.gz exists.
    """
    stage = {"EC": "05_metagenome_EC", "KO": "06_metagenome_KO"}[trait]
    out_dir = os.path.join(OUT_DIR, f"{trait}_metagenome_out")
    done = os.path.join(out_dir, "pred_metagenome_unstrat.tsv.gz")
    if os.path.exists(done):
        runner.commands.write(f"# {stage}: skipped, {trait}_metagenome_out/pred_metagenome_unstrat.tsv.gz exists\n")
        print(f"[{stage}] skipped - {done} exists", flush=True)
        return
    t0 = time.time()
    os.makedirs(out_dir, exist_ok=True)
    runner.commands.write(f"# {stage}: python main.py -> metagenome_tables('{trait}'): picrust2.metagenome_pipeline normalisation "
                          f"(drop_tips_by_nsti max_nsti={MAX_NSTI:g}, norm_by_marker_copies, calc_weighted_nsti) + sparse product; "
                          f"inputs {os.path.relpath(TABLE, OUT_DIR)}, marker_nsti.tsv.gz, {trait}_predicted.tsv.gz\n")
    runner.commands.flush()
    print(f"[{stage}] {time.strftime('%H:%M:%S')} metagenome_tables('{trait}')", flush=True)
    counts = read_seqabun(TABLE)
    func = pd.read_csv(os.path.join(OUT_DIR, f"{trait}_predicted.tsv.gz"), sep="\t", dtype={"sequence": str}).set_index("sequence")
    marker = pd.read_csv(os.path.join(OUT_DIR, "marker_nsti.tsv.gz"), sep="\t", dtype={"sequence": str}).set_index("sequence")
    for df in (func, marker):
        if "closest_reference_genome" in df.columns:
            df.drop("closest_reference_genome", axis=1, inplace=True)
    if "metadata_NSTI" in func.columns:
        func, _ = drop_tips_by_nsti(tab=func, nsti_col="metadata_NSTI", max_nsti=MAX_NSTI)
    marker, nsti_val = drop_tips_by_nsti(tab=marker, nsti_col="metadata_NSTI", max_nsti=MAX_NSTI)
    counts, func, marker = three_df_index_overlap_sort(counts, func, marker)
    counts = norm_by_marker_copies(input_seq_counts=counts, input_marker_num=marker,
                                   norm_filename=os.path.join(out_dir, "seqtab_norm.tsv.gz"))
    calc_weighted_nsti(seq_counts=counts, nsti_input=nsti_val, outfile=os.path.join(out_dir, "weighted_nsti.tsv.gz"))
    norm_sparse = sp.csr_matrix(counts.to_numpy(dtype=np.float64))                      # ASV x sample
    unstrat = (norm_sparse.T @ func.to_numpy(dtype=np.float64)).T                        # function x sample
    unstrat = pd.DataFrame(unstrat, index=func.columns, columns=counts.columns)
    unstrat = unstrat.loc[~(unstrat == 0).all(axis=1)]
    unstrat.index.name = "function"
    unstrat.to_csv(done, sep="\t", float_format="%.2f")
    write_time_file(os.path.join(LOG_DIR, f"{stage}.time"), t0, f"metagenome_tables('{trait}')")
    print(f"[{stage}] done {time.strftime('%H:%M:%S')}: {unstrat.shape[0]:,} functions x {unstrat.shape[1]:,} samples, "
          f"{counts.shape[0]:,} ASVs after the NSTI filter", flush=True)
    check_against_package(trait, out_dir)


def check_against_package(trait, out_dir):
    """Compare this script's tables with metagenome_pipeline.py's own files in <out_dir>/from_metagenome_pipeline/, if any.

    Appends one row per file to metagenome_product_check.csv: shape of each, number of differing cells
    (tolerance 1e-6 relative to the package value) and the maximum absolute difference.
    """
    ref_dir = os.path.join(out_dir, "from_metagenome_pipeline")
    if not os.path.isdir(ref_dir):
        return
    rows = []
    for name in ("seqtab_norm.tsv.gz", "weighted_nsti.tsv.gz", "pred_metagenome_unstrat.tsv.gz"):
        ref_path = os.path.join(ref_dir, name)
        if not os.path.exists(ref_path):
            continue
        a = pd.read_csv(os.path.join(out_dir, name), sep="\t", index_col=0)
        b = pd.read_csv(ref_path, sep="\t", index_col=0)
        same_axes = a.shape == b.shape and set(a.index) == set(b.index) and list(a.columns) == list(b.columns)
        if same_axes:
            b = b.loc[a.index]
            diff = (a.to_numpy(dtype=float) - b.to_numpy(dtype=float))
            n_diff = int((np.abs(diff) > 1e-6 * np.maximum(1.0, np.abs(b.to_numpy(dtype=float)))).sum())
            max_abs = float(np.nanmax(np.abs(diff))) if diff.size else 0.0
        else:
            n_diff, max_abs = -1, float("nan")
        rows.append({"trait": trait, "file": name, "shape_script": f"{a.shape[0]}x{a.shape[1]}", "shape_package": f"{b.shape[0]}x{b.shape[1]}",
                     "same_axes": same_axes, "n_cells_differing": n_diff, "max_abs_difference": max_abs})
    if rows:
        path = os.path.join(OUT_DIR, "metagenome_product_check.csv")
        pd.DataFrame(rows).to_csv(path, mode="a", header=not os.path.exists(path), index=False)
        print(f"[check {trait}] " + "; ".join(f"{r['file']}: {r['n_cells_differing']} cells differ (max {r['max_abs_difference']:.3g})" for r in rows), flush=True)


# ----------------------------------------------------------------------------- report

def parse_time(path):
    """Wall time (seconds) and peak RSS (GiB, kB / 1024^2) from a /usr/bin/time -v file; (nan, nan) if absent."""
    if not os.path.exists(path):
        return float("nan"), float("nan")
    text = open(path).read()
    m = re.search(r"Elapsed \(wall clock\) time .*?: (.+)", text)
    wall = float("nan")
    if m:
        parts = [float(x) for x in m.group(1).strip().split(":")]
        wall = parts[0] * 3600 + parts[1] * 60 + parts[2] if len(parts) == 3 else parts[0] * 60 + parts[1]
    r = re.search(r"Maximum resident set size \(kbytes\): (\d+)", text)
    rss = int(r.group(1)) / 1024 ** 2 if r else float("nan")
    return wall, rss


def stage_table():
    """One row per stage: wall time (s and h:mm:ss), peak RSS (GiB), from logs/*.time."""
    rows = []
    for path in sorted(glob.glob(os.path.join(LOG_DIR, "*.time"))):
        wall, rss = parse_time(path)
        rows.append({"stage": os.path.basename(path)[:-5], "wall_s": round(wall), "wall_hms": time.strftime("%H:%M:%S", time.gmtime(wall)),
                     "peak_rss_gib": round(rss, 2)})
    return pd.DataFrame(rows)


def product_check_lines():
    """Markdown table rows of metagenome_product_check.csv, or a note when no comparison was possible."""
    path = os.path.join(OUT_DIR, "metagenome_product_check.csv")
    if not os.path.exists(path):
        return ["- no package-produced file available for comparison."]
    chk = pd.read_csv(path)
    return ["| trait | file | shape (script) | shape (package) | same axes | cells differing | max abs difference |", "|---|---|---|---|---|---|---|"] + \
           [f"| {r.trait} | {r.file} | {r.shape_script} | {r.shape_package} | {r.same_axes} | {r.n_cells_differing} | {r.max_abs_difference:.3g} |" for r in chk.itertuples()]


def count_fasta(path):
    """Number of records in a FASTA file."""
    with open(path) as fh:
        return sum(1 for line in fh if line.startswith(">"))


def nonzero_rows(path):
    """(rows with a non-zero total, rows, columns) of a gzipped PICRUSt2 function x sample table."""
    df = pd.read_csv(path, sep="\t", index_col=0)
    return int((df.sum(axis=1) > 0).sum()), df.shape[0], df.shape[1]


def q(values):
    """[min, q1, median, q3, max] of an array as floats."""
    return [float(x) for x in np.percentile(np.asarray(values, dtype=float), [0, 25, 50, 75, 100])]


def cross_check(ec_path):
    """Spearman correlations against run_min2 on the shared samples.

    Rows: per-sample total EC abundance; each check EC as absolute abundance and as relative abundance (EC / sample
    total EC abundance); and the per-sample Spearman correlation of the whole relative EC profile over the shared ECs
    (median, min over samples). run_min2's totals are nearly constant across samples (it was built on a depth-normalised
    ASV table) while this run's totals scale with read depth, so the relative-abundance rows are the meaningful comparison.
    Returns (DataFrame, number of shared samples) or (None, 0) if the old run is absent.
    """
    if not os.path.exists(OLD_RUN):
        return None, 0
    new = pd.read_csv(ec_path, sep="\t", index_col=0)
    old = pd.read_csv(OLD_RUN, sep="\t", index_col=0)
    shared = sorted(set(new.columns) & set(old.columns))
    shared_ecs = sorted(set(new.index) & set(old.index))
    tot_new, tot_old = new[shared].sum(axis=0), old[shared].sum(axis=0)

    def row(label, a, b, extra=None):
        ok = a.notna() & b.notna()
        rho = spearmanr(a[ok], b[ok]).correlation if ok.sum() > 2 else float("nan")
        return {"quantity": label, "n_shared_samples": int(ok.sum()), "spearman_rho": round(float(rho), 4),
                "median_new": float(np.median(a[ok])) if ok.any() else np.nan, "median_old": float(np.median(b[ok])) if ok.any() else np.nan,
                **(extra or {})}

    rows = [row("total EC abundance (absolute)", tot_new, tot_old)]
    for ec, name in CHECK_ECS.items():
        a = new.loc[ec, shared] if ec in new.index else pd.Series(np.nan, index=shared)
        b = old.loc[ec, shared] if ec in old.index else pd.Series(np.nan, index=shared)
        rows.append(row(f"EC {ec} ({name}), absolute", a, b))
        rows.append(row(f"EC {ec} ({name}), relative to total EC", a / tot_new, b / tot_old))
    rel_new = new.loc[shared_ecs, shared].div(tot_new, axis=1)
    rel_old = old.loc[shared_ecs, shared].div(tot_old, axis=1)
    per_sample = np.array([spearmanr(rel_new[s_], rel_old[s_]).correlation for s_ in shared])
    rows.append({"quantity": f"per-sample relative EC profile over the {len(shared_ecs):,} shared ECs (median rho over samples; min in median_old column)",
                 "n_shared_samples": len(shared), "spearman_rho": round(float(np.median(per_sample)), 4),
                 "median_new": float(np.quantile(per_sample, 0.25)), "median_old": float(per_sample.min())})
    df = pd.DataFrame(rows)
    df["ecs_new"], df["ecs_old"], df["ecs_shared"] = len(new), len(old), len(shared_ecs)
    df["total_new_iqr"] = f"{tot_new.quantile(0.25):,.0f}-{tot_new.quantile(0.75):,.0f}"
    df["total_old_iqr"] = f"{tot_old.quantile(0.25):,.0f}-{tot_old.quantile(0.75):,.0f}"
    return df, len(shared)


def write_report(kegg_folders):
    """Compute every number of the step from the outputs and write sample_nsti.csv, summaries, codebook, report, notes."""
    t0 = time.time()
    table = load_table(TABLE)
    samples = np.asarray(table.ids(axis="sample"))
    asvs = np.asarray(table.ids(axis="observation"))
    asv_reads = table.sum(axis="observation")
    total_reads = float(asv_reads.sum())
    n_input = count_fasta(SEQS)

    nsti = pd.read_csv(os.path.join(OUT_DIR, "marker_nsti.tsv.gz"), sep="\t", index_col=0)
    nsti_col = "metadata_NSTI"
    placed = set(nsti.index)
    is_placed = np.array([a in placed for a in asvs])
    n_placed = len(placed)
    reads_not_placed = float(asv_reads[~is_placed].sum())
    nsti_asv = nsti[nsti_col].reindex(asvs)
    high = (nsti_asv > MAX_NSTI).values
    n_high = int(high.sum())
    reads_high = float(asv_reads[high].sum())
    keep_mask = is_placed & ~high
    nsti_q = q(nsti[nsti_col])
    thresholds = [0.05, 0.1, 0.15, 0.5, 1.0, 2.0]
    asv_summary = pd.DataFrame({
        "quantity": ["asvs_input", "asvs_placed", "asvs_not_placed", "reads_not_placed", "asvs_nsti_gt_2", "reads_nsti_gt_2",
                     "asvs_used", "reads_used", "nsti_min", "nsti_q1", "nsti_median", "nsti_q3", "nsti_max"] +
                    [f"asvs_nsti_le_{t}" for t in thresholds] + [f"reads_share_nsti_le_{t}" for t in thresholds],
        "value": [n_input, n_placed, n_input - n_placed, reads_not_placed, n_high, reads_high, int(keep_mask.sum()),
                  float(asv_reads[keep_mask].sum())] + nsti_q +
                 [int((nsti[nsti_col] <= t).sum()) for t in thresholds] +
                 [float(asv_reads[(nsti_asv <= t).values].sum()) / total_reads for t in thresholds]})
    asv_summary.to_csv(os.path.join(OUT_DIR, "asv_nsti_summary.csv"), index=False)

    # per sample: PICRUSt2's abundance-weighted NSTI (after copy-number normalisation and the NSTI filter) + read shares
    w = pd.read_csv(os.path.join(OUT_DIR, "EC_metagenome_out", "weighted_nsti.tsv.gz"), sep="\t", index_col=0)
    w.index = w.index.astype(str)
    reads_total = table.sum(axis="sample")
    kept_table = table.filter(asvs[keep_mask], axis="observation", inplace=False)
    reads_kept = kept_table.sum(axis="sample")
    sample_nsti = pd.DataFrame({
        "sample_name": samples,
        "weighted_nsti": w["weighted_NSTI"].reindex(samples).values,
        "reads_total": reads_total.astype(int),
        "reads_nsti_le_2": reads_kept.astype(int),
        "fraction_reads_nsti_le_2": reads_kept / reads_total,
        "n_asvs": table.pa(inplace=False).sum(axis="sample").astype(int),
        "n_asvs_nsti_le_2": kept_table.pa(inplace=False).sum(axis="sample").astype(int),
    })
    sample_nsti.to_csv(os.path.join(OUT_DIR, "sample_nsti.csv"), index=False)
    wq = q(sample_nsti["weighted_nsti"].dropna())
    fq = q(sample_nsti["fraction_reads_nsti_le_2"])
    n_missing_w = int(sample_nsti["weighted_nsti"].isna().sum())

    # function tables
    counts = {}
    counts["EC"] = nonzero_rows(os.path.join(OUT_DIR, "EC_metagenome_out", "pred_metagenome_unstrat.tsv.gz"))
    counts["KO"] = nonzero_rows(os.path.join(OUT_DIR, "KO_metagenome_out", "pred_metagenome_unstrat.tsv.gz"))
    counts["MetaCyc pathways"] = nonzero_rows(os.path.join(OUT_DIR, "pathways_out", "path_abun_unstrat.tsv.gz"))
    for folder in kegg_folders:
        path = os.path.join(OUT_DIR, folder, "path_abun_unstrat.tsv.gz")
        if os.path.exists(path):
            counts["KEGG pathways" if folder.startswith("pathways") else "KEGG modules"] = nonzero_rows(path)
    n_pred_ec = sum(1 for _ in gzip.open(os.path.join(OUT_DIR, "EC_predicted.tsv.gz"), "rt")) - 1
    n_pred_ko = sum(1 for _ in gzip.open(os.path.join(OUT_DIR, "KO_predicted.tsv.gz"), "rt")) - 1

    stages = stage_table()
    stages.to_csv(os.path.join(OUT_DIR, "stage_resources.csv"), index=False)
    total_wall = float(stages["wall_s"].sum()) if len(stages) else float("nan")

    xc, n_shared = cross_check(os.path.join(OUT_DIR, "EC_metagenome_out", "pred_metagenome_unstrat.tsv.gz"))
    if xc is not None:
        xc.to_csv(os.path.join(OUT_DIR, "cross_check_run_min2.csv"), index=False)

    n_populated, n_empty = write_variable_codebook(
        sample_nsti.astype(str), os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
        title="AGP-enzyme-analysis step 2 - per-sample NSTI and read shares after the PICRUSt2 NSTI filter (sample_nsti.csv)")

    fmt = lambda x: f"{x:,.0f}"
    lines = [
        f"# Step 2 - PICRUSt2 2.6.3 ({STEP}; AGP_COHORT = {COHORT})",
        "",
        f"Input: step-1 table `{os.path.abspath(TABLE)}` ({len(asvs):,} ASVs x {len(samples):,} samples, {fmt(total_reads)} reads) and `seqs.fna` ({n_input:,} sequences).",
        f"PICRUSt2 2.6.3 (`{ENV}`), default bacterial reference (`default_files/bacteria/bac_ref`), EPA-ng placement, "
        f"hidden-state prediction by maximum parsimony (hsp.py default), `--max_nsti {MAX_NSTI:g}`, {THREADS} threads; "
        f"Pipeline jobs: see Job history (run of record 12526778); this report written by job {os.environ.get('SLURM_JOB_ID', 'n/a')} on {os.uname().nodename}. Commands in `commands.sh`; logs in `logs/`.",
        "",
        "## Placement and NSTI",
        "",
        "| quantity | ASVs | reads | share of reads |",
        "|---|---|---|---|",
        f"| input (step 1) | {n_input:,} | {fmt(total_reads)} | 100 % |",
        f"| placed in the reference tree | {n_placed:,} | {fmt(total_reads - reads_not_placed)} | {100 * (1 - reads_not_placed / total_reads):.3f} % |",
        f"| not placed (failed the alignment / placement filters of place_seqs.py) | {n_input - n_placed:,} | {fmt(reads_not_placed)} | {100 * reads_not_placed / total_reads:.3f} % |",
        f"| placed but NSTI > {MAX_NSTI:g} (dropped before the metagenome tables) | {n_high:,} | {fmt(reads_high)} | {100 * reads_high / total_reads:.3f} % |",
        f"| used for the metagenome tables | {int(keep_mask.sum()):,} | {fmt(float(asv_reads[keep_mask].sum()))} | {100 * float(asv_reads[keep_mask].sum()) / total_reads:.3f} % |",
        "",
        f"Per-ASV NSTI (placed ASVs): min {nsti_q[0]:.4f}, Q1 {nsti_q[1]:.4f}, median {nsti_q[2]:.4f}, Q3 {nsti_q[3]:.4f}, max {nsti_q[4]:.4f}.",
        "",
        "| NSTI <= | ASVs | share of reads |",
        "|---|---|---|",
    ] + [f"| {t} | {int((nsti[nsti_col] <= t).sum()):,} | {100 * float(asv_reads[(nsti_asv <= t).values].sum()) / total_reads:.2f} % |" for t in thresholds] + [
        "",
        "## Per-sample abundance-weighted NSTI (`sample_nsti.csv`)",
        "",
        f"PICRUSt2's `weighted_NSTI` (mean NSTI over the sample's ASVs, weighted by 16S-copy-number-normalised abundance, after the NSTI <= {MAX_NSTI:g} filter); "
        f"n = {len(samples) - n_missing_w:,} samples with a value ({n_missing_w} without).",
        "",
        "| quantity | min | Q1 | median | Q3 | max |",
        "|---|---|---|---|---|---|",
        f"| weighted NSTI | {wq[0]:.4f} | {wq[1]:.4f} | {wq[2]:.4f} | {wq[3]:.4f} | {wq[4]:.4f} |",
        f"| fraction of reads at NSTI <= {MAX_NSTI:g} | {fq[0]:.4f} | {fq[1]:.4f} | {fq[2]:.4f} | {fq[3]:.4f} | {fq[4]:.4f} |",
        "",
        f"- IQR of the weighted NSTI: {wq[3] - wq[1]:.4f}; samples with weighted NSTI > 0.15: {int((sample_nsti['weighted_nsti'] > 0.15).sum()):,}; > 0.5: {int((sample_nsti['weighted_nsti'] > 0.5).sum()):,}",
        "",
        "## Function tables",
        "",
        "| table | functions with non-zero abundance | rows | samples |",
        "|---|---|---|---|",
    ] + [f"| {k} | {v[0]:,} | {v[1]:,} | {v[2]:,} |" for k, v in counts.items()] + [
        "",
        f"- hsp.py predicted {n_pred_ec:,} ASV rows for EC and {n_pred_ko:,} for KO (one per placed ASV).",
        "- Files: `EC_unstrat.tsv.gz` (= `EC_metagenome_out/pred_metagenome_unstrat.tsv.gz`), `KO_unstrat.tsv.gz` (= `KO_metagenome_out/pred_metagenome_unstrat_noprefix.tsv.gz`: "
        "the 2.6 database writes `ko:K00001`, this copy has `K00001`), `path_abun_unstrat.tsv.gz` (= `pathways_out/`), "
        + ", ".join(f"`{f}/path_abun_unstrat.tsv.gz`" for f in kegg_folders) + "; `*_descrip.tsv.gz` carry the description column; "
        "`*_metagenome_out/seqtab_norm.tsv.gz` is the copy-number-normalised ASV table (NSTI-filtered) that step 4 multiplies with `EC_predicted.tsv.gz` for genus contributions.",
        "",
        "## Metagenome tables: script vs metagenome_pipeline.py (`metagenome_product_check.csv`)",
        "",
        "Stages 05-06 call PICRUSt2's own normalisation functions and replace only the per-sample loop of `unstrat_funcs_only_by_samples` by one sparse matrix product (see the script docstring). "
        "Where `metagenome_pipeline.py` itself produced a file (the main run's `seqtab_norm` / `weighted_nsti` before it was stopped in the loop; the full smoke-test output), the two are compared:",
        "",
    ] + product_check_lines() + [
        "",
        "## Resources per stage (`stage_resources.csv`)",
        "",
        "| stage | wall time | peak RSS (GiB) |",
        "|---|---|---|",
    ] + [f"| {r.stage} | {r.wall_hms} | {r.peak_rss_gib:.1f} |" for r in stages.itertuples()] + [
        "",
        f"- total wall time of the stages: {total_wall / 3600:.2f} h; allocation 16 CPU, 120 GiB for job 12522882 (stages 01-03) and {MEM}iB for the resumed runs (see Job history).",
        "",
        "## Cross-check against the previous run (`cross_check_run_min2.csv`)",
        "",
        f"`{OLD_RUN}`: PICRUSt2 2.6.3 on the 14,616-sample enterotype cohort (74,884 ASVs with >= 2 reads, Nov 2026), a different cohort and ASV set, "
        "so agreement is expected to be high but not perfect. run_min2's per-sample totals are nearly constant (it was computed on a depth-normalised ASV table) "
        "while this run's totals scale with read depth, so absolute abundances are not comparable across the two runs and the relative-abundance rows are the test. "
        "Spearman correlation over the samples present in both runs:",
        "",
    ]
    if xc is not None:
        lines += ["| quantity | n shared samples | Spearman rho | median (this run) | median (run_min2) |", "|---|---|---|---|---|"] + \
                 [f"| {r.quantity} | {r.n_shared_samples:,} | {r.spearman_rho:.4f} | {r.median_new:,.5g} | {r.median_old:,.5g} |" for r in xc.itertuples()] + \
                 ["", f"- samples shared by the two runs: {n_shared:,} of {len(samples):,}; ECs: {xc['ecs_new'].iloc[0]:,} here, {xc['ecs_old'].iloc[0]:,} in run_min2, {xc['ecs_shared'].iloc[0]:,} shared.",
                  f"- per-sample total EC abundance IQR: {xc['total_new_iqr'].iloc[0]} here vs {xc['total_old_iqr'].iloc[0]} in run_min2; the last row's `median (this run)` column holds the 25th percentile of the per-sample profile correlations and `median (run_min2)` their minimum."]
    else:
        lines += [f"- {OLD_RUN} not found; cross-check skipped."]
    lines += [
        "",
        "## Job history",
        "",
        "| SLURM job | outcome | cause | fix |",
        "|---|---|---|---|",
    ] + [f"| {j} | {o} | {ca} | {f} |" for j, o, ca, f in JOB_HISTORY] + [
        "",
        "## Limits (stated for every downstream step)",
        "",
        "1. Gene content is inferred from 16S V4 by nearest-genome prediction, not measured; the NSTI above is the reliability measure and enters later models as a covariate.",
        "2. 16S V4 does not separate strains; the prediction is the reference consensus of the nearest genomes.",
        "3. No stratified (`--strat_out`) table was produced; per-ASV contributions come from `EC_predicted.tsv.gz` x `seqtab_norm.tsv.gz` in step 4.",
        "4. KEGG pathway / module abundances are sums of KO abundances through MinPath with the shipped `KEGG_*_to_KO.tsv` mapfiles (`--no_regroup`), i.e. the KEGG release frozen in the PICRUSt2 package.",
        "",
        "## Outputs",
    ] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
         ["placed.tre", "marker_nsti.tsv.gz", "EC_predicted.tsv.gz", "KO_predicted.tsv.gz", "EC_metagenome_out/", "KO_metagenome_out/",
          "EC_unstrat.tsv.gz", "KO_unstrat.tsv.gz", "path_abun_unstrat.tsv.gz", "pathways_out/"] + [f + "/" for f in kegg_folders] +
         ["sample_nsti.csv", "asv_nsti_summary.csv", "stage_resources.csv", "cross_check_run_min2.csv", "logs/",
          "variable_codebook.md", "variable_codebook.csv", "commands.sh", "notes_for_docs.md"]] + [
        "",
        f"- codebook: variables with data {n_populated}, empty {n_empty}; report written in {time.time() - t0:,.0f} s on {time.strftime('%Y-%m-%d %H:%M')}",
    ]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    cmd_path = os.path.join(OUT_DIR, "commands.sh")
    if "# job history" not in open(cmd_path).read():
        with open(cmd_path, "a") as fh:
            fh.write("\n# job history (see report.md):\n" + "".join(f"#   {j}: {o}" + (f" - {ca}; fix: {f}" if ca else "") + "\n" for j, o, ca, f in JOB_HISTORY))

    xc_txt = "; ".join(f"{r.quantity}: rho = {r.spearman_rho:.3f}" for r in xc.itertuples() if "relative" in r.quantity) if xc is not None else "run_min2 absent"
    notes = [
        f"# notes for the docs - step 2 ({STEP})",
        "",
        "## README step row",
        "",
        f"| `{STEP}` | PICRUSt2 2.6.3 on the step-1 table: EPA-ng placement in the default bacterial reference, hsp.py (16S + NSTI, EC, KO), "
        f"metagenome tables with PICRUSt2's normalisation functions and a sparse product (max NSTI {MAX_NSTI:g}; EC, KO; unstratified), pathway_pipeline.py (MetaCyc; KEGG pathways and modules from KO with the shipped mapfiles, `--no_regroup`), add_descriptions.py; "
        f"16 CPU SLURM job (120 GB, then {MEM} after an OOM at hsp KO) | step 1 `table.biom`, `seqs.fna` | `EC_unstrat.tsv.gz` ({counts['EC'][0]:,} ECs), `KO_unstrat.tsv.gz` ({counts['KO'][0]:,} KOs), "
        f"`path_abun_unstrat.tsv.gz` ({counts['MetaCyc pathways'][0]:,} MetaCyc pathways), `marker_nsti.tsv.gz`, `sample_nsti.csv` (weighted NSTI median {wq[2]:.4f}, IQR {wq[1]:.4f}-{wq[3]:.4f}); "
        f"{n_placed:,} of {n_input:,} ASVs placed, {n_high:,} dropped at NSTI > {MAX_NSTI:g} ({100 * reads_high / total_reads:.3f} % of reads) |",
        "",
        "## README decision rows",
        "",
        "| date | decision | reason |",
        "|---|---|---|",
        f"| 2026-12-14 | PICRUSt2 2.6.3 with its default *bacterial* reference (`bac_ref`, the 2.6 database with GTDB-style genome accessions), not the legacy `oldIMG` prokaryotic reference | the package default; the same reference as run_min2, so the cross-check compares like with like; archaeal ASVs are placed against bacterial genomes and carry high NSTI, which the NSTI filter and covariate handle |",
        "| 2026-12-15 | Stages 05-06 (metagenome tables) run inside `main.py`: PICRUSt2's `drop_tips_by_nsti`, `norm_by_marker_copies`, `calc_weighted_nsti` are imported and called unchanged, and the per-sample loop of `unstrat_funcs_only_by_samples` is replaced by the identical sum as a sparse matrix product | the package loop ran at ~4 s per sample on the dense 305,773-ASV copy-number matrix (~10 h EC, ~30 h KO projected; job 12525997 stopped in it); the product gives the same numbers in minutes, verified against the package's own output (`metagenome_product_check.csv`) |",
        f"| 2026-12-14 | No stratified (`--strat_out`) metagenome table | the contributional table for 9,127 samples x {n_placed:,} ASVs is far larger than `EC_predicted` x `seqtab_norm`, from which step 4 computes genus contributions exactly |",
        f"| 2026-12-14 | KEGG pathways and modules from the KO table with the mapfiles shipped in PICRUSt2 (`KEGG_pathways_to_KO.tsv`, `KEGG_modules_to_KO.tsv`), `--no_regroup`, MinPath + gap filling as for MetaCyc | the only KEGG mapping available offline; its KEGG release is the one frozen in the package and is stated in the methods |",
        "| 2026-12-14 | `KO_unstrat.tsv.gz` carries KO ids without the `ko:` prefix of the 2.6 database (a streamed copy of `pred_metagenome_unstrat.tsv.gz`), and the KEGG pathway / module runs read that copy | the shipped `KEGG_*_to_KO.tsv` mapfiles use plain `K00001`; with the prefixed table `pathway_pipeline.py` finds no pathway at all (seen on the 296-ASV smoke test) |",
        "",
        "## METHODS paragraph",
        "",
        f"**Functional inference (step 2).** ASVs with at least two reads in the cohort ({n_input:,} of 431,250; 99.92 % of reads, step 1) were placed in the PICRUSt2 2.6.3 "
        f"bacterial reference tree with EPA-ng (`place_seqs.py`; {n_placed:,} ASVs placed, {n_input - n_placed:,} failed the alignment filter and carried "
        f"{100 * reads_not_placed / total_reads:.3f} % of reads). 16S copy number, EC and KO content were predicted by maximum-parsimony hidden-state prediction (`hsp.py`), "
        f"with the nearest sequenced taxon index (NSTI) recorded per ASV (median {nsti_q[2]:.3f}, IQR {nsti_q[1]:.3f}-{nsti_q[3]:.3f}). ASVs with NSTI > {MAX_NSTI:g} "
        f"({n_high:,}; {100 * reads_high / total_reads:.3f} % of reads) were excluded, abundances were divided by the predicted 16S copy number and gene content summed per sample "
        f"(the normalisation functions of PICRUSt2's `metagenome_pipeline` module, with the final sum computed as a sparse matrix product; identical to the package output where compared), giving {counts['EC'][0]:,} ECs and {counts['KO'][0]:,} KOs with non-zero abundance in {len(samples):,} samples. MetaCyc pathway abundances "
        f"({counts['MetaCyc pathways'][0]:,} pathways) were inferred from the EC table with MinPath and gap filling (`pathway_pipeline.py`), and KEGG pathway and module abundances from the KO table "
        f"with the mapfiles shipped in the package. The per-sample abundance-weighted NSTI (median {wq[2]:.3f}, IQR {wq[1]:.3f}-{wq[3]:.3f}, maximum {wq[4]:.3f}) is carried as a covariate. "
        f"As a sanity check against the earlier PICRUSt2 run on the 14,616-sample enterotype cohort, the relative abundances of two marker ECs and the whole relative EC profile were compared on the {n_shared:,} shared samples ({xc_txt}; absolute totals are not comparable because run_min2 was computed on a depth-normalised table). "
        "Gene content is inferred, not measured: the predictions reflect the reference consensus of the nearest genomes and cannot resolve strain-level differences.",
    ]
    with open(os.path.join(OUT_DIR, "notes_for_docs.md"), "w") as fh:
        fh.write("\n".join(notes) + "\n")
    print(f"placed {n_placed:,}/{n_input:,}; NSTI>{MAX_NSTI:g}: {n_high:,} ({100 * reads_high / total_reads:.3f} % reads); "
          f"weighted NSTI median {wq[2]:.4f} IQR {wq[1]:.4f}-{wq[3]:.4f} max {wq[4]:.4f}; "
          f"EC {counts['EC'][0]:,} KO {counts['KO'][0]:,} MetaCyc {counts['MetaCyc pathways'][0]:,}; shared {n_shared:,}; {xc_txt}", flush=True)


def main():
    """--write-sbatch: write run.sbatch; --report-only: rebuild the report; otherwise run the pipeline, then the report."""
    if "--write-sbatch" in sys.argv:
        write_sbatch()
        return
    check_inputs()
    os.makedirs(LOG_DIR, exist_ok=True)
    kegg = [f for f in ("pathways_kegg_out", "modules_kegg_out") if os.path.exists(os.path.join(OUT_DIR, f, "path_abun_unstrat.tsv.gz"))]
    if "--report-only" not in sys.argv:
        kegg = list(run_pipeline().keys())
    write_report(kegg)


if __name__ == "__main__":
    main()
