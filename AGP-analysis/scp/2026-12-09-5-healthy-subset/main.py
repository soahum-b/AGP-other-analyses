#!/usr/bin/env python3
"""
Step 5: keep stool samples from participants who meet the "healthy subset" criteria.

Reads the stool table from step 4 and keeps a sample only if ALL of these hold:
    bmi_cat             is Normal or Overweight          (drops Underweight, Obese)
    ibd                 is "I do not have this condition"
    diabetes            is "I do not have this condition"
    antibiotic_history  is "I have not taken antibiotics in the past year."
A blank answer fails the rule: we cannot confirm the criterion from a missing value.
These four are the metadata half of the American Gut "healthy subset" (McDonald et al. 2018);
the sequencing-depth criterion (>= 1,250 reads) needs the feature table and is a separate step.

Input    ../../metadata/2026-12-09-4-human-stool-samples/agp_metadata_stool.tsv.gz
Outputs  ../../metadata/<step>/agp_metadata_healthy.tsv.gz        <step> = this script's folder name
         ../../metadata/<step>/{variable_codebook.md, variable_codebook.csv, report.md}
Run      cd AGP-analysis/scp/2026-12-09-5-healthy-subset && python3 main.py   (needs ../lib/codebook/main.py)
"""

import csv
import gzip
import os
import sys

import pandas as pd

sys.path.insert(0, "../lib")
from codebook.main import write_variable_codebook

STEP = os.path.basename(os.getcwd())
INPUT = "../../metadata/2026-12-09-4-human-stool-samples/agp_metadata_stool.tsv.gz"
OUT_DIR = f"../../metadata/{STEP}"

# Each rule: (name, column, accepted answers). A sample must satisfy every rule.
ALL_RULES = [
    ("BMI normal or overweight (18.5-30)", "bmi_cat",            {"Normal", "Overweight"}),
    ("no IBD",                             "ibd",                {"I do not have this condition"}),
    ("no diabetes",                        "diabetes",           {"I do not have this condition"}),
    ("no antibiotics in the past year",    "antibiotic_history", {"I have not taken antibiotics in the past year."}),
]
# Cohort switch (added 2026-12-13 for the sensitivity branches; see README decisions table).
#   AGP_COHORT unset / "primary"  all four rules (the healthy subset, unchanged)
#   AGP_COHORT = "noabx"          only the antibiotic rule (one sample per participant, adults: steps 9 and 11 unchanged)
#   AGP_COHORT = "noabx-all"      only the antibiotic rule; steps 9 and 11 then keep every sample and every age
COHORT = os.environ.get("AGP_COHORT", "primary")
if COHORT not in ("primary", "noabx", "noabx-all"):
    sys.exit(f"AGP_COHORT={COHORT!r} is not one of primary / noabx / noabx-all")
RULES = ALL_RULES if COHORT == "primary" else [r for r in ALL_RULES if r[1] == "antibiotic_history"]

if not os.path.exists(INPUT):
    sys.exit(f"{INPUT} not found - run step 4 first, and run this from scp/{STEP}")


def read_text_table(path):
    """Read a gzipped TSV written by an earlier step, every column as text ("" = missing)."""
    with gzip.open(path, "rt") as fh:
        return pd.read_csv(fh, sep="\t", dtype=str, na_filter=False, quoting=csv.QUOTE_NONE, low_memory=False)


def main():
    """Apply RULES (all four for the primary cohort, antibiotics only for noabx / noabx-all) to the step-4 stool
    table in order, recording what each rule drops; write agp_metadata_healthy.tsv.gz, the variable codebook
    and report.md to OUT_DIR and print the flow counts."""
    table = read_text_table(INPUT)

    # apply the rules one after another, recording what each one removes
    remaining = pd.Series(True, index=table.index)
    flow = []
    for name, col, accepted in RULES:
        passes = table[col].isin(accepted)
        n_missing = int((remaining & (table[col] == "")).sum())
        n_fail = int((remaining & ~passes).sum())
        flow.append((name, col, n_fail, n_missing, int((~passes).sum())))
        remaining &= passes
    kept = table[remaining].copy()
    n_subjects = kept["host_subject_id"].nunique()

    os.makedirs(OUT_DIR, exist_ok=True)
    out_path = os.path.join(OUT_DIR, "agp_metadata_healthy.tsv.gz")
    with gzip.open(out_path, "wt", newline="") as fh:
        kept.to_csv(fh, sep="\t", index=False)
    n_populated, n_empty = write_variable_codebook(
        kept, os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
        title="AGP metadata codebook - healthy-subset stool samples")

    lines = ["# Step 5 - healthy subset (metadata criteria)", "",
             "A sample is kept only if it passes every rule; a blank answer fails the rule.", "",
             f"Cohort switch AGP_COHORT = `{COHORT}` -> rules applied: {len(RULES)} of {len(ALL_RULES)}.", "",
             "## Flow (rules applied in this order)",
             "| rule | column | dropped at this point | of which blank answer | would fail this rule alone |",
             "|---|---|---|---|---|",
             f"| stool samples from step 4 | | {len(table):,} | | |"]
    for name, col, n_fail, n_missing, n_alone in flow:
        lines.append(f"| {name} | `{col}` | -{n_fail:,} | {n_missing:,} | {n_alone:,} |")
    lines += [f"| **kept: healthy-subset stool samples** | | **{len(kept):,}** | | |", "",
              f"- unique participants (host_subject_id): {n_subjects:,}",
              f"- participants with more than one sample: {int((kept['host_subject_id'].value_counts() > 1).sum()):,}",
              f"- variables with data: {n_populated:,}; empty: {n_empty:,}", "",
              "## Accepted answers", "| column | kept if answer is |", "|---|---|"]
    lines += [f"| `{col}` | {' / '.join(sorted(acc))} |" for _, col, acc in RULES]
    lines += ["", "## Outputs"] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
                                   ("agp_metadata_healthy.tsv.gz", "variable_codebook.md", "variable_codebook.csv")]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")

    print(f"start={len(table)} kept={len(kept)} subjects={n_subjects} | " +
          " ".join(f"{col}=-{n}" for _, col, n, _, _ in flow))
    print(f"report: {os.path.join(OUT_DIR, 'report.md')}")


if __name__ == "__main__":
    main()
