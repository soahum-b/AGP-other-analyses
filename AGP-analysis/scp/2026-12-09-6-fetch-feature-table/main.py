#!/usr/bin/env python3
"""
Step 6: download the 16S feature table for the stool samples from Qiita (via redbiom).

Takes the sample IDs of the stool table from step 4 and fetches their Deblur feature table
(ASV x sample read counts) from the Qiita context
    Deblur_2021.09-Illumina-16S-V4-150nt-ac8c0b     16S V4, Deblur 2021.09, trimmed to 150 nt
Samples that were sequenced in more than one preparation (re-runs of the same tube, not
different samples from the same person) are resolved by keeping the preparation with the
most reads (--resolve-ambiguities most-reads), so each sample ID appears once; how many were
affected is reported. One-sample-per-participant is a later step. If feature_table.biom already
exists the download is skipped and only the reports are rebuilt. The table is a download, so it is saved under metadata/raw/ together with the sample list
that was requested, the redbiom version, the context, the date and the file's SHA-256.
No filtering happens here; read depth is computed and applied in step 7.

Input    ../../metadata/2026-12-09-4-human-stool-samples/agp_metadata_stool.tsv.gz   (sample IDs only)
Outputs  ../../metadata/raw/<step>/feature_table.biom
         ../../metadata/raw/<step>/{requested_sample_ids.txt, provenance.md, fetch_report.md}
Run      cd AGP-analysis/scp/2026-12-09-6-fetch-feature-table
         /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py     (env with redbiom + biom)
Takes    roughly 10-30 minutes for ~27,000 samples; needs network access to qiita.ucsd.edu.
"""

import csv
import datetime as dt
import gzip
import hashlib
import os
import shutil
import subprocess
import sys

import numpy as np
import pandas as pd

STEP = os.path.basename(os.getcwd())
INPUT = "../../metadata/2026-12-09-4-human-stool-samples/agp_metadata_stool.tsv.gz"
OUT_DIR = f"../../metadata/raw/{STEP}"
CONTEXT = "Deblur_2021.09-Illumina-16S-V4-150nt-ac8c0b"
BIOM_PATH = os.path.join(OUT_DIR, "feature_table.biom")

if not os.path.exists(INPUT):
    sys.exit(f"{INPUT} not found - run step 4 first, and run this from scp/{STEP}")


def find_redbiom():
    """redbiom on PATH, or next to the python interpreter running this script."""
    exe = shutil.which("redbiom") or os.path.join(os.path.dirname(sys.executable), "redbiom")
    if not os.path.exists(exe):
        sys.exit("redbiom not found - run with the redbiom_env python, e.g.\n"
                 "  /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py")
    return exe


def sha256(path):
    """Fingerprint of a file (recorded in provenance.md); reads 4 MB at a time to save memory."""
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        while True:
            block = fh.read(4 * 1024 * 1024)
            if not block:
                break
            h.update(block)
    return h.hexdigest()


def main():
    """Fetch the feature table for the step-4 stool samples and document it.

    1. Read sample_name and n_preps from the step-4 table; write the ID list to request.
    2. Run `redbiom fetch samples` for those IDs in CONTEXT, keeping the deepest prep per
       sample. Skipped if feature_table.biom already exists (a re-run only rebuilds reports).
    3. Open the BIOM, count samples/features/reads per sample, and write provenance.md
       (date, redbiom version, context, command, sha256, multi-prep count), fetch_report.md
       (requested vs returned, depth distribution, how many are below 1,250 reads) and
       samples_not_in_context.txt (requested IDs absent from the context).
    Exits non-zero if redbiom is not found or the fetch fails.
    """
    redbiom = find_redbiom()
    os.makedirs(OUT_DIR, exist_ok=True)

    # 1. sample IDs to request
    with gzip.open(INPUT, "rt") as fh:
        stool = pd.read_csv(fh, sep="\t", dtype=str, na_filter=False, quoting=csv.QUOTE_NONE,
                            usecols=["sample_name", "n_preps"], low_memory=False)
    ids = stool["sample_name"]
    n_multi_prep = int((pd.to_numeric(stool["n_preps"], errors="coerce") > 1).sum())
    ids_path = os.path.join(OUT_DIR, "requested_sample_ids.txt")
    ids.to_csv(ids_path, index=False, header=False)

    # 2. fetch (skipped if the table is already there - a re-run only rebuilds the reports)
    cmd = [redbiom, "fetch", "samples", "--from", ids_path, "--context", CONTEXT,
           "--resolve-ambiguities", "most-reads", "--output", BIOM_PATH]
    started = dt.datetime.now(dt.timezone.utc)
    if os.path.exists(BIOM_PATH):
        print(f"{BIOM_PATH} already exists - not downloading again; rebuilding reports only", flush=True)
        stderr_note = "(download skipped: file already present)"
    else:
        print("running:", " ".join(cmd), flush=True)
        run = subprocess.run(cmd, capture_output=True, text=True)
        if run.returncode != 0 or not os.path.exists(BIOM_PATH):
            sys.exit(f"redbiom failed (exit {run.returncode}):\n{run.stderr}")
        stderr_note = run.stderr.strip()[:500] or "(none)"
    version = subprocess.run([redbiom, "--version"], capture_output=True, text=True).stdout.strip()

    # 3. summarise what came back
    from biom import load_table
    table = load_table(BIOM_PATH)
    got = pd.Index(table.ids(axis="sample"))
    depth = pd.Series(table.sum(axis="sample"), index=got)
    missing = ids[~ids.isin(got)]
    q = depth.describe(percentiles=[0.05, 0.25, 0.5, 0.75, 0.95])

    prov = [f"# Provenance - {STEP}", "",
            f"- fetched (UTC): {started.isoformat(timespec='seconds')}",
            f"- tool: {version}", f"- context: `{CONTEXT}`",
            f"- command: `{' '.join(os.path.basename(c) if c == redbiom else c for c in cmd)}`",
            f"- requested sample IDs: {len(ids):,} (requested_sample_ids.txt, from step 4)",
            f"- feature_table.biom: {os.path.getsize(BIOM_PATH) / 1e6:.1f} MB, sha256 `{sha256(BIOM_PATH)}`",
            f"- samples with more than one sequencing prep (deepest run kept by --resolve-ambiguities most-reads): {n_multi_prep:,}",
            f"- redbiom stderr: {stderr_note}"]
    with open(os.path.join(OUT_DIR, "provenance.md"), "w") as fh:
        fh.write("\n".join(prov) + "\n")

    rep = [f"# Step 6 - feature table fetched from Qiita", "",
           "| | n |", "|---|---|",
           f"| stool samples requested | {len(ids):,} |",
           f"| of which sequenced in more than one prep (deepest run kept) | {n_multi_prep:,} |",
           f"| samples returned in the table | {len(got):,} |",
           f"| requested but not in this context | {len(missing):,} |",
           f"| returned but not requested | {int((~got.isin(ids)).sum()):,} |",
           f"| features (ASVs) | {table.shape[0]:,} |",
           f"| total reads | {int(depth.sum()):,} |", "",
           "## Reads per sample", "| statistic | reads |", "|---|---|"] + \
          [f"| {k} | {v:,.0f} |" for k, v in q.items() if k != "count"] + [
           f"| samples with < 1,250 reads | {int((depth < 1250).sum()):,} |", "",
           "## Outputs"] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
                            ("feature_table.biom", "requested_sample_ids.txt", "provenance.md")]
    with open(os.path.join(OUT_DIR, "fetch_report.md"), "w") as fh:
        fh.write("\n".join(rep) + "\n")
    missing.to_csv(os.path.join(OUT_DIR, "samples_not_in_context.txt"), index=False, header=False)

    print(f"requested={len(ids)} returned={len(got)} missing={len(missing)} features={table.shape[0]} "
          f"median_depth={q['50%']:.0f} below_1250={int((depth < 1250).sum())}")
    print(f"report: {os.path.join(OUT_DIR, 'fetch_report.md')}")


if __name__ == "__main__":
    main()
