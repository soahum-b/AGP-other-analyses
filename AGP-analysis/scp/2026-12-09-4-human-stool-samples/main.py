#!/usr/bin/env python3
"""
Step 4: keep only human stool samples.

Reads the human-sample table from step 3 and keeps samples with env_package == "human-gut"
(in this export that is exactly the same set as sample_type == "Stool"). Oral, skin and other
body-site samples are dropped. Participants may still have more than one stool sample here;
one-sample-per-participant is the next step.

Input    ../../metadata/2026-12-09-3-human-only-sample/agp_metadata_human.tsv.gz
Outputs  ../../metadata/<step>/agp_metadata_stool.tsv.gz        <step> = this script's folder name
         ../../metadata/<step>/{variable_codebook.md, variable_codebook.csv, report.md}
Run      cd AGP-analysis/scp/2026-12-09-4-human-stool-samples && python3 main.py   (needs ../lib/codebook/main.py)
"""

import csv
import gzip
import os
import sys

import pandas as pd

sys.path.insert(0, "../lib")
from codebook.main import write_variable_codebook

STEP = os.path.basename(os.getcwd())
INPUT = "../../metadata/2026-12-09-3-human-only-sample/agp_metadata_human.tsv.gz"
OUT_DIR = f"../../metadata/{STEP}"

if not os.path.exists(INPUT):
    sys.exit(f"{INPUT} not found - run step 3 first, and run this from scp/{STEP}")


def read_text_table(path):
    """Read a gzipped TSV written by an earlier step, every column as text ("" = missing)."""
    with gzip.open(path, "rt") as fh:
        return pd.read_csv(fh, sep="\t", dtype=str, na_filter=False, quoting=csv.QUOTE_NONE, low_memory=False)


def main():
    """Keep the step-3 rows with env_package == "human-gut"; write agp_metadata_stool.tsv.gz, the variable
    codebook and report.md (dropped body sites, stool samples per participant) to OUT_DIR and print the counts."""
    table = read_text_table(INPUT)
    stool = table["env_package"] == "human-gut"
    kept = table[stool].copy()

    dropped_sites = table.loc[~stool, "sample_type"].replace("", "(blank)").value_counts()
    per_participant = kept["host_subject_id"].value_counts()          # stool samples per person
    n_subjects = len(per_participant)
    dist = per_participant.value_counts().sort_index()                 # how many people have 1, 2, 3 ... samples

    os.makedirs(OUT_DIR, exist_ok=True)
    out_path = os.path.join(OUT_DIR, "agp_metadata_stool.tsv.gz")
    with gzip.open(out_path, "wt", newline="") as fh:
        kept.to_csv(fh, sep="\t", index=False)
    n_populated, n_empty = write_variable_codebook(
        kept, os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
        title="AGP metadata codebook - human stool samples")

    lines = ["# Step 4 - human stool samples only", "",
             "## Flow", "| stage | samples |", "|---|---|",
             f"| human samples from step 3 | {len(table):,} |",
             f"| dropped: not stool | -{int((~stool).sum()):,} |",
             f"| **kept: human stool samples** | **{len(kept):,}** |", "",
             f"- unique participants (host_subject_id): {n_subjects:,}",
             f"- participants with more than one stool sample: {int((per_participant > 1).sum()):,}",
             f"- variables with data: {n_populated:,}; empty: {n_empty:,}", "",
             "## Dropped body sites", "| sample_type | n |", "|---|---|"] + \
            [f"| {t} | {n:,} |" for t, n in dropped_sites.items()] + [
             "", "## Stool samples per participant", "| samples per participant | participants |", "|---|---|"] + \
            [f"| {k} | {v:,} |" for k, v in dist.head(10).items()] + \
            ([f"| >{dist.index[9]} | {int(dist.iloc[10:].sum()):,} |"] if len(dist) > 10 else []) + [
             "", "## Outputs"] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
                                  ("agp_metadata_stool.tsv.gz", "variable_codebook.md", "variable_codebook.csv")]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")

    print(f"start={len(table)} not_stool={int((~stool).sum())} kept={len(kept)} subjects={n_subjects} "
          f"multi_sample_subjects={int((per_participant > 1).sum())}")
    print(f"report: {os.path.join(OUT_DIR, 'report.md')}")


if __name__ == "__main__":
    main()
