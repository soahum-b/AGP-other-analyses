#!/usr/bin/env python3
"""
Step 3: keep only human samples that belong to an identifiable participant.

Reads the sequenced table from step 2 and keeps a sample if
    env_package starts with "human-"     it came from a person (drops lab blanks, whose
                                         env_package is "misc environment", and "air" swabs)
    host_subject_id is not blank         it can be tied to a participant
Body site is NOT restricted here (stool, oral, skin ... all kept); stool-only is the next step.

Input    ../../metadata/2026-12-08-2-remove-non-sequenced-samples/agp_metadata_sequenced.tsv.gz
Outputs  ../../metadata/<step>/agp_metadata_human.tsv.gz        <step> = this script's folder name
         ../../metadata/<step>/{variable_codebook.md, variable_codebook.csv, report.md}
Run      cd AGP-analysis/scp/2026-12-09-3-human-only-sample && python3 main.py   (needs ../lib/codebook/main.py)
"""

import csv
import gzip
import os
import sys

import pandas as pd

sys.path.insert(0, "../lib")
from codebook.main import write_variable_codebook

STEP = os.path.basename(os.getcwd())
INPUT = "../../metadata/2026-12-08-2-remove-non-sequenced-samples/agp_metadata_sequenced.tsv.gz"
OUT_DIR = f"../../metadata/{STEP}"

if not os.path.exists(INPUT):
    sys.exit(f"{INPUT} not found - run step 2 first, and run this from scp/{STEP}")


def read_text_table(path):
    """Read a gzipped TSV written by an earlier step, every column as text ("" = missing)."""
    with gzip.open(path, "rt") as fh:
        return pd.read_csv(fh, sep="\t", dtype=str, na_filter=False, quoting=csv.QUOTE_NONE, low_memory=False)


def main():
    """Keep the step-2 rows whose env_package starts with "human-" and that carry a host_subject_id; write
    agp_metadata_human.tsv.gz, the variable codebook and report.md to OUT_DIR and print the counts."""
    table = read_text_table(INPUT)
    human = table["env_package"].str.lower().str.startswith("human-")
    has_subject = table["host_subject_id"] != ""
    kept = table[human & has_subject].copy()

    n_not_human = int((~human).sum())
    n_no_subject = int((human & ~has_subject).sum())
    not_human_types = table.loc[~human, "env_package"].replace("", "(blank)").value_counts()
    n_subjects = kept["host_subject_id"].nunique()

    os.makedirs(OUT_DIR, exist_ok=True)
    out_path = os.path.join(OUT_DIR, "agp_metadata_human.tsv.gz")
    with gzip.open(out_path, "wt", newline="") as fh:
        kept.to_csv(fh, sep="\t", index=False)
    n_populated, n_empty = write_variable_codebook(
        kept, os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
        title="AGP metadata codebook - human samples with a participant ID")

    sample_types = kept["sample_type"][kept["sample_type"] != ""].value_counts()
    lines = ["# Step 3 - human samples with a participant ID", "",
             "## Flow", "| stage | samples |", "|---|---|",
             f"| sequenced samples from step 2 | {len(table):,} |",
             f"| dropped: not a human sample ({'; '.join(f'{k} {v:,}' for k, v in not_human_types.items())}) | -{n_not_human:,} |",
             f"| dropped: no host_subject_id | -{n_no_subject:,} |",
             f"| **kept: human samples with a participant ID** | **{len(kept):,}** |", "",
             f"- unique participants (host_subject_id): {n_subjects:,}",
             f"- variables with data: {n_populated:,}; empty: {n_empty:,}", "",
             "## sample_type of kept samples", "| sample_type | n |", "|---|---|"] + \
            [f"| {t} | {n:,} |" for t, n in sample_types.items()] + [
             "", "## Outputs"] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
                                  ("agp_metadata_human.tsv.gz", "variable_codebook.md", "variable_codebook.csv")]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")

    print(f"start={len(table)} not_human={n_not_human} no_subject={n_no_subject} kept={len(kept)} subjects={n_subjects}")
    print(f"report: {os.path.join(OUT_DIR, 'report.md')}")


if __name__ == "__main__":
    main()
