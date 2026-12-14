#!/usr/bin/env python3
"""
Step 2: keep only sequenced samples.

Reads the clean metadata table from step 1 and keeps the samples that have at least one
sequencing preparation (sequenced == True). Everything else is unchanged: lab blanks and
non-human samples are still present here and are removed in step 3.

Input    ../../metadata/2026-12-08-1-clean-meta-data/agp_metadata_clean.tsv.gz
Outputs  ../../metadata/<step>/agp_metadata_sequenced.tsv.gz        <step> = this script's folder name
         ../../metadata/<step>/{variable_codebook.md, variable_codebook.csv, report.md}
Run      cd AGP-analysis/scp/2026-12-08-2-remove-non-sequenced-samples && python3 main.py   (needs ../lib/codebook/main.py)
"""

import csv
import gzip
import os
import sys

import pandas as pd

sys.path.insert(0, "../lib")
from codebook.main import write_variable_codebook

STEP = os.path.basename(os.getcwd())
INPUT = "../../metadata/2026-12-08-1-clean-meta-data/agp_metadata_clean.tsv.gz"
OUT_DIR = f"../../metadata/{STEP}"

if not os.path.exists(INPUT):
    sys.exit(f"{INPUT} not found - run step 1 first, and run this from scp/{STEP}")


def read_text_table(path):
    """Read a gzipped TSV written by an earlier step, every column as text ("" = missing)."""
    with gzip.open(path, "rt") as fh:
        return pd.read_csv(fh, sep="\t", dtype=str, na_filter=False, quoting=csv.QUOTE_NONE, low_memory=False)


def main():
    """Keep the step-1 rows with sequenced == "True"; write agp_metadata_sequenced.tsv.gz, the variable codebook
    and report.md (env_package of the kept rows) to OUT_DIR and print the counts."""
    table = read_text_table(INPUT)
    sequenced = table["sequenced"] == "True"
    kept = table[sequenced].copy()

    os.makedirs(OUT_DIR, exist_ok=True)
    out_path = os.path.join(OUT_DIR, "agp_metadata_sequenced.tsv.gz")
    with gzip.open(out_path, "wt", newline="") as fh:
        kept.to_csv(fh, sep="\t", index=False)
    n_populated, n_empty = write_variable_codebook(
        kept, os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
        title="AGP metadata codebook - sequenced samples")

    env = kept["env_package"][kept["env_package"] != ""].value_counts()
    lines = ["# Step 2 - remove non-sequenced samples", "",
             "## Flow", "| stage | samples |", "|---|---|",
             f"| clean table from step 1 | {len(table):,} |",
             f"| dropped: no sequencing prep | -{int((~sequenced).sum()):,} |",
             f"| **kept: sequenced samples** | **{len(kept):,}** |", "",
             f"- variables with data: {n_populated:,}; empty: {n_empty:,}", "",
             "## env_package of kept samples (what step 3 filters on)",
             "| env_package | n |", "|---|---|"] + [f"| {e} | {n:,} |" for e, n in env.items()] + [
             "", "## Outputs"] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
                                  ("agp_metadata_sequenced.tsv.gz", "variable_codebook.md", "variable_codebook.csv")]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")

    print(f"start={len(table)} not_sequenced={int((~sequenced).sum())} kept={len(kept)}")
    print(f"report: {os.path.join(OUT_DIR, 'report.md')}")


if __name__ == "__main__":
    main()
