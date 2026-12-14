#!/usr/bin/env python3
"""
MD Anderson step 2: register the downloaded FASTQ files and verify them against the ENA manifest.

Step 1 listed 631 human runs (PRJNA770295 605, PRJEB22893 25, PRJEB22894 1) with their ENA MD5s and
sizes. The files were downloaded outside this pipeline into two folders (read-only here):
    /ix1/ddavar/Public_Data/Soahum/MDACC_Fiber/fastq/<SRR>_{1,2}.fastq.gz     PRJNA770295 (Spencer 2021; also holds the mouse runs)
    /ix1/ddavar/Public_Data/MDAnderson/raw_fastqs/<ERR>_{1,2}.fastq.gz          PRJEB22893 (Gopalakrishnan 2018)
Runs absent from both were fetched from ENA into ../../metadata/raw/<step>/ (provenance.md there) and are searched too.
This step finds each manifest run in those folders, records the local paths and sizes, and checks the
MD5 and the read count of every file in one pass (one array task per slice of runs; ~550 GB, I/O-bound).
Two ways to verify a file, because the Spencer runs were produced with the SRA toolkit (prefetch +
fasterq-dump, headers `@SRRxxx.1 1 length=250`) and not downloaded from ENA, so ENA's `fastq_md5` cannot
match them byte for byte:
    md5          observed MD5 equals ENA's fastq_md5 (files that came from ENA: the ERR runs)
    read-count   the gzip stream is intact and the file's read count equals ENA's read_count for the run
                 (every mate file must match; for SRA-toolkit files this is the content check)
A run is "verified" when every expected file exists and each verifies by either route. Nothing is moved or
renamed; runs that fail are listed for re-download and are excluded by later steps until they verify.

    main.py --write-sbatch            run.sbatch: array over slices of SLICE runs whose md5 results are missing
    main.py --task I                  verify slice I (1-based), writing md5/slice_I.csv
    main.py                           gather: mda_runs_local.tsv, report.md (run after the array)

Inputs   ../../metadata/2026-12-10-1-register-ena-inputs/mda_runs.tsv
Outputs  ../../metadata/<step>/md5/slice_<I>.csv              per file: run, file, expected md5, observed md5, bytes, ok
         ../../metadata/<step>/mda_runs_local.tsv              manifest + local_r1/local_r2/bytes/md5_ok/verified
         ../../metadata/<step>/runs_to_redownload.tsv          runs with a missing file or an MD5 mismatch
         ../../metadata/<step>/report.md
Run      cd MDAnderson-analysis/scp/2026-12-13-2-register-local-fastqs
         /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py --write-sbatch && sbatch -M htc run.sbatch
         ... then  python main.py
"""

import hashlib
import os
import sys

import pandas as pd

STEP = os.path.basename(os.getcwd())
MANIFEST = "../../metadata/2026-12-10-1-register-ena-inputs/mda_runs.tsv"
FASTQ_DIRS = [os.environ.get("MDA_SPENCER_DIR", "/ix1/ddavar/Public_Data/Soahum/MDACC_Fiber/fastq"),
              os.environ.get("MDA_FASTQ_DIR", "/ix1/ddavar/Public_Data/MDAnderson/raw_fastqs"),
              f"../../metadata/raw/{STEP}"]        # runs fetched by this pipeline itself (ERR2162225, PRJEB22894 16S; see its provenance.md)
OUT_DIR = f"../../metadata/{STEP}"
MD5_DIR = os.path.join(OUT_DIR, "md5")
SLICE = 32                     # runs per array task (~2 x 32 files, ~25 GB -> well under an hour at disk speed)
PYTHON = os.environ.get("STEP_PYTHON", "/ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python")

SBATCH = """#!/bin/bash
#SBATCH --job-name=mda2-md5
#SBATCH --cluster=htc
#SBATCH --partition=htc
#SBATCH --cpus-per-task=1
#SBATCH --mem=2000
#SBATCH --time=04:00:00
#SBATCH --array={array}%8
#SBATCH --output={step_dir}/logs/mda2-md5_%A_%a.out
#SBATCH --error={step_dir}/logs/mda2-md5_%A_%a.err
# written by main.py --write-sbatch on {date}: {n} slice(s) of {slice} runs
cd {step_dir} || exit 1
{python} main.py --task $SLURM_ARRAY_TASK_ID
"""


def manifest():
    """Read the step-1 run manifest (MANIFEST, mda_runs.tsv) as strings, sorted by run_accession; exits if the file is missing."""
    if not os.path.exists(MANIFEST):
        sys.exit(f"{MANIFEST} not found - run step 1 first")
    m = pd.read_csv(MANIFEST, sep="\t", dtype=str, keep_default_na=False)
    return m.sort_values("run_accession").reset_index(drop=True)


def expected_files(row):
    """(file name, md5) pairs from the ENA fastq_ftp / fastq_md5 columns (same order)."""
    urls = [u for u in row["fastq_ftp"].split(";") if u]
    md5s = [x for x in row["fastq_md5"].split(";") if x]
    if len(urls) != len(md5s):
        sys.exit(f"{row['run_accession']}: {len(urls)} URLs but {len(md5s)} MD5s in the manifest")
    return [(os.path.basename(u), h) for u, h in zip(urls, md5s)]


def locate(name):
    """Path of the FASTQ file `name` in the first of FASTQ_DIRS that holds it, or '' if none does."""
    for d in FASTQ_DIRS:
        p = os.path.join(d, name)
        if os.path.exists(p):
            return p
    return ""


def md5_and_reads(path):
    """MD5 of the file bytes and the number of FASTQ records in the gzip stream (lines / 4), in one pass.

    Returns (md5, n_reads, gzip_ok); n_reads is -1 and gzip_ok False when the stream is truncated or not gzip.
    """
    import gzip, zlib
    h = hashlib.md5(); d = zlib.decompressobj(16 + zlib.MAX_WBITS); lines = 0; tail = b""; ok = True
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(16 * 1024 * 1024), b""):
            h.update(block)
            try:
                out = d.decompress(block)
            except zlib.error:
                ok = False; break
            lines += out.count(b"\n")
            tail = out[-1:] if out else tail
            while d.eof and d.unused_data:                      # concatenated gzip members (bgzip / multi-member files)
                rest = d.unused_data; d = zlib.decompressobj(16 + zlib.MAX_WBITS)
                try:
                    out = d.decompress(rest)
                except zlib.error:
                    ok = False; break
                lines += out.count(b"\n"); tail = out[-1:] if out else tail
    if ok and not d.eof:
        ok = False                                               # truncated stream
    if ok and tail not in (b"\n", b""):
        lines += 1                                               # last line without newline
    return h.hexdigest(), (lines // 4 if ok else -1), ok


def slices(m):
    """Split the manifest `m` into consecutive slices of SLICE runs; returns [(1-based slice index, sub-DataFrame), ...]."""
    n = (len(m) + SLICE - 1) // SLICE
    return [(i + 1, m.iloc[i * SLICE:(i + 1) * SLICE]) for i in range(n)]


def write_sbatch():
    """Write run.sbatch as an array over the slices without an md5/slice_<i>.csv result yet (creates MD5_DIR and logs/); exits if every slice is
    verified. Prints the sbatch command; nothing is submitted."""
    m = manifest()
    os.makedirs(MD5_DIR, exist_ok=True); os.makedirs("logs", exist_ok=True)
    todo = [i for i, _ in slices(m) if not os.path.exists(os.path.join(MD5_DIR, f"slice_{i}.csv"))]
    if not todo:
        sys.exit("every slice is verified - run main.py to gather")
    array = ",".join(map(str, todo))
    with open("run.sbatch", "w") as fh:
        fh.write(SBATCH.format(array=array, step_dir=os.path.abspath(os.getcwd()), python=PYTHON,
                               date=pd.Timestamp.now().strftime("%Y-%m-%d"), n=len(todo), slice=SLICE))
    print(f"wrote run.sbatch for {len(todo)} slice(s) of {SLICE} runs ({len(m)} runs); submit with: sbatch -M htc run.sbatch")


def run_task(i):
    """Array task: verify every expected FASTQ file of slice `i` (MD5 against ENA, else gzip integrity + read count against ENA's read_count) and
    write the per-file results to MD5_DIR/slice_<i>.csv (via a .part file)."""
    m = manifest()
    sl = dict(slices(m))[i]
    rows = []
    for _, r in sl.iterrows():
        n_exp = int(r["read_count"]) if r["read_count"].isdigit() else -1
        for name, h in expected_files(r):
            p = locate(name)
            obs, n_obs, gz_ok = md5_and_reads(p) if p else ("", -1, False)
            how = "md5" if (p and obs == h) else ("read-count" if (p and gz_ok and n_obs == n_exp and n_exp > 0) else "failed")
            rows.append({"run_accession": r["run_accession"], "file": name, "local_path": p, "bytes": os.path.getsize(p) if p else "",
                         "md5_expected": h, "md5_observed": obs, "reads_observed": n_obs, "reads_expected": n_exp, "gzip_ok": gz_ok,
                         "verification": how, "ok": how != "failed"})
    out = os.path.join(MD5_DIR, f"slice_{i}.csv")
    os.makedirs(MD5_DIR, exist_ok=True)
    pd.DataFrame(rows).to_csv(out + ".part", index=False); os.replace(out + ".part", out)
    print(f"slice {i}: {len(rows)} files, {sum(r['ok'] for r in rows)} ok ({sum(r['verification'] == 'md5' for r in rows)} by md5, {sum(r['verification'] == 'read-count' for r in rows)} by read count)")


def gather():
    """Concatenate the slice results into md5_results.csv, join them to the manifest as mda_runs_local.tsv (local paths, verification route, verified
    flag), and write runs_to_redownload.tsv and report.md under OUT_DIR; exits if any slice result is missing."""
    m = manifest()
    parts = [os.path.join(MD5_DIR, f"slice_{i}.csv") for i, _ in slices(m)]
    missing = [p for p in parts if not os.path.exists(p)]
    if missing:
        sys.exit(f"{len(missing)} slice result(s) missing (e.g. {missing[0]}) - run --write-sbatch and submit first")
    res = pd.concat([pd.read_csv(p, dtype={"md5_expected": str, "md5_observed": str}) for p in parts], ignore_index=True)
    res.to_csv(os.path.join(OUT_DIR, "md5_results.csv"), index=False)
    by_run = res.groupby("run_accession").agg(n_files=("file", "size"), n_found=("local_path", lambda s: int((s.fillna("") != "").sum())),
                                              n_ok=("ok", "sum"), bytes_local=("bytes", lambda s: int(pd.to_numeric(s, errors="coerce").fillna(0).sum())),
                                              verification=("verification", lambda s: "md5" if set(s) == {"md5"} else ("read-count" if "failed" not in set(s) else "failed")),
                                              reads_local=("reads_observed", "max"))
    out = m.merge(by_run, left_on="run_accession", right_index=True, how="left")
    files = res.sort_values(["run_accession", "file"])
    r1 = files[files["file"].str.contains("_1.fastq.gz")].set_index("run_accession")["local_path"]
    r2 = files[files["file"].str.contains("_2.fastq.gz")].set_index("run_accession")["local_path"]
    out["local_r1"] = out["run_accession"].map(r1).fillna("")
    out["local_r2"] = out["run_accession"].map(r2).fillna("")
    out["md5_ok"] = out["verification"] == "md5"
    out["verified"] = (out["n_ok"] == out["n_files"]) & (out["n_found"] == out["n_files"])
    out.to_csv(os.path.join(OUT_DIR, "mda_runs_local.tsv"), sep="\t", index=False)
    bad = out[~out["verified"]]
    bad[["project", "run_accession", "library_strategy", "n_files", "n_found", "n_ok", "fastq_ftp"]].to_csv(os.path.join(OUT_DIR, "runs_to_redownload.tsv"), sep="\t", index=False)
    gb = out["bytes_local"].sum() / 1e9
    byproj = out.groupby(["project", "library_strategy"]).agg(runs=("run_accession", "size"), verified=("verified", "sum"), by_md5=("md5_ok", "sum"),
                                                              gb=("bytes_local", lambda s: s.sum() / 1e9)).reset_index()
    lines = ["# MD Anderson step 2 - local FASTQ registration and MD5 verification", "",
             f"Manifest runs (step 1): {len(out):,}; files expected: {len(res):,}; found: {int((res['local_path'].fillna('') != '').sum()):,}; "
             f"verified by MD5: {int((res['verification'] == 'md5').sum()):,}, by read count (SRA-toolkit files): {int((res['verification'] == 'read-count').sum()):,}, "
             f"failed: {int((res['verification'] == 'failed').sum()):,}; runs verified (all files present and verified): **{int(out['verified'].sum()):,}**; "
             f"local volume of verified runs {gb:.1f} GB.", "",
             "Folders searched (read-only): " + ", ".join(f"`{d}`" for d in FASTQ_DIRS), "",
             "| project | strategy | runs | verified | of which by MD5 | GB |", "|---|---|---|---|---|---|"] + \
            [f"| {r.project} | {r.library_strategy} | {r.runs} | {int(r.verified)} | {int(r.by_md5)} | {r.gb:.1f} |" for r in byproj.itertuples()] + [
             "", f"## Runs to re-download ({len(bad):,})", "| project | run | strategy | files | found | md5 ok |", "|---|---|---|---|---|---|"] + \
            [f"| {r.project} | {r.run_accession} | {r.library_strategy} | {r.n_files} | {r.n_found} | {r.n_ok} |" for r in bad.head(40).itertuples()] + \
            ([f"| ... | {len(bad) - 40} more in runs_to_redownload.tsv | | | | |"] if len(bad) > 40 else []) + [
             "", "## Outputs"] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in ("mda_runs_local.tsv", "md5_results.csv", "runs_to_redownload.tsv")]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"runs={len(out)} verified={int(out['verified'].sum())} (md5 {int(out['md5_ok'].sum())}, read-count {int((out['verification'] == 'read-count').sum())}) not_verified={len(bad)} files_ok={int(res['ok'].sum())}/{len(res)} gb={gb:.1f}")


if __name__ == "__main__":
    args = sys.argv[1:]
    os.makedirs(OUT_DIR, exist_ok=True)
    if "--write-sbatch" in args:
        write_sbatch()
    elif "--task" in args:
        run_task(int(args[args.index("--task") + 1]))
    else:
        gather()
