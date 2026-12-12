#!/usr/bin/env python3
"""
Step 13: add integer codes for the ordinal (ordered-answer) variables.

Many survey answers have a natural order - Never < Rarely < Occasionally < Regularly < Daily,
or "Less than 5 hours" < "5-6 hours" < ... - that is lost when they are stored as text. This
step adds, next to each such variable, a column <variable>_code holding the position of the
answer on its scale (0 = lowest / least frequent). The text column is kept unchanged.

Which variables are ordinal, and in what order, is NOT decided in this script: it is written
in ../reference/ordinal_scales.csv (with its human-readable twin ordinal_scales.md). Convention:
0 = none / never / lowest band, higher = more; for two questions asked only of people who first
said "yes" (fiber supplements, migraines) code 0 is filled from a companion column. The script
applies that file and copies it into the output folder, so the coded table always travels with
its key. An answer present in the data but absent from the file is left blank in the code
column and counted in the report - the file is then incomplete and should be fixed, not the
data.

Input    ../../metadata/2026-12-09-12-collection-and-ffq-dates/agp_metadata_cohort_dates.tsv.gz
         ../reference/ordinal_scales.csv
Outputs  ../../metadata/<step>/agp_metadata_cohort_coded.tsv.gz        <step> = this script's folder name
         ../../metadata/<step>/ordinal_scales.{csv,md}                  copy of the key and its codebook
         ../../metadata/<step>/{variable_codebook.md, variable_codebook.csv, report.md}
Run      cd AGP-analysis/scp/2026-12-09-13-ordinal-scales && python3 main.py
"""

import csv
import gzip
import os
import shutil
import sys

import pandas as pd

STEP = os.path.basename(os.getcwd())
INPUT = "../../metadata/2026-12-09-12-collection-and-ffq-dates/agp_metadata_cohort_dates.tsv.gz"
SCALES = "../reference/ordinal_scales.csv"
OUT_DIR = f"../../metadata/{STEP}"

# shared codebook writer lives in scp/lib; the relative path only resolves from inside scp/<step>
sys.path.insert(0, "../lib")
try:
    from codebook.main import write_variable_codebook
except ModuleNotFoundError:
    sys.exit(f"../lib/codebook/main.py not found - run this from inside scp/{STEP}")


def check_inputs():
    """Stop early, with a plain message, if the step-12 table or the scales file is missing."""
    if not os.path.exists(INPUT):
        sys.exit(f"{INPUT} not found - run step 12 first, and run this from scp/{STEP}")
    if not os.path.exists(SCALES):
        sys.exit(f"{SCALES} not found - the ordinal key must be in scp/reference/")


def read_text_table(path):
    """Read a gzipped TSV written by an earlier step, every column as text ("" = missing)."""
    with gzip.open(path, "rt") as fh:
        return pd.read_csv(fh, sep="\t", dtype=str, na_filter=False, quoting=csv.QUOTE_NONE, low_memory=False)


def read_scales(path):
    """Read ordinal_scales.csv and check it is well formed.

    Returns two dicts:
      scales     {variable: {answer text: code}}
      zero_from  {variable: (companion column, companion value)} for variables whose code 0
                 is not an answer option but is assigned when a companion column has a given
                 value (e.g. freq_fiber_supplement = 0 when the "I do not take fiber
                 supplements" checkbox is true). Such rows have zero_from_column filled.
    Fails if a variable lists the same value twice or the same code twice.
    """
    spec = pd.read_csv(path, dtype=str, keep_default_na=False)
    required = ["variable", "value", "code", "zero_from_column", "zero_from_value"]
    missing = [c for c in required if c not in spec.columns]
    if missing:
        sys.exit(f"{path} is missing column(s) {missing} - it is an older or hand-edited version of the key; "
                 f"copy the current scp/reference/ordinal_scales.csv (sha256 starts 0cd7a3b4) and re-run")
    spec["code"] = spec["code"].astype(int)
    scales, zero_from = {}, {}
    for var, grp in spec.groupby("variable", sort=False):
        if grp["value"].duplicated().any() or grp["code"].duplicated().any():
            sys.exit(f"{path}: variable {var} has a duplicated value or code")
        companion = grp[grp["zero_from_column"] != ""]
        answers = grp[grp["zero_from_column"] == ""]
        scales[var] = dict(zip(answers["value"], answers["code"]))
        if len(companion):
            zero_from[var] = (companion["zero_from_column"].iloc[0], companion["zero_from_value"].iloc[0])
    return scales, zero_from


def main():
    """Apply the ordinal key, write the coded table, the key copy, the codebook and a report.

    Steps
    1. Read the step-12 table and the ordinal key.
    2. For each variable in the key that exists in the table, add <variable>_code: the code
       of the answer, blank where the answer is blank or not in the key. Count the answers
       that were not in the key (per variable and value). Where the key says code 0 comes
       from a companion column, rows with a blank answer and the companion value get 0.
    3. Variables in the key that are not in the table are reported, not an error (a future
       export may drop a question).
    4. Write the coded table, copy the key into the output folder, write the codebook and
       report.md (coverage per variable, any answers not in the key).
    """
    check_inputs()

    # 1. read
    table = read_text_table(INPUT)
    scales, zero_from = read_scales(SCALES)

    # 2. apply
    coverage, unmapped = [], []
    missing_vars = [v for v in scales if v not in table.columns]
    for var, mapping in scales.items():
        if var not in table.columns:
            continue
        values = table[var]
        answered = values != ""
        codes = values.map(mapping)                       # NaN where blank or not in key
        n_zero_filled = 0
        if var in zero_from:                              # code 0 from the companion column
            col, val = zero_from[var]
            if col in table.columns:
                fill = ~answered & (table[col] == val)
                codes = codes.where(~fill, 0)
                n_zero_filled = int(fill.sum())
        table[f"{var}_code"] = codes.astype("Int64").astype(str).replace("<NA>", "")
        not_in_key = values[answered & codes.isna()]
        for val, n in not_in_key.value_counts().items():
            unmapped.append((var, val, int(n)))
        coverage.append((var, int(answered.sum()), int(codes.notna().sum()), len(mapping), n_zero_filled))

    # 4. write
    os.makedirs(OUT_DIR, exist_ok=True)
    out_path = os.path.join(OUT_DIR, "agp_metadata_cohort_coded.tsv.gz")
    with gzip.open(out_path, "wt", newline="") as fh:
        table.to_csv(fh, sep="\t", index=False)
    shutil.copy(SCALES, os.path.join(OUT_DIR, "ordinal_scales.csv"))
    if os.path.exists(SCALES.replace(".csv", ".md")):
        shutil.copy(SCALES.replace(".csv", ".md"), os.path.join(OUT_DIR, "ordinal_scales.md"))
    has_ffq = table["has_ffq"] == "true"
    n_populated, n_empty = write_variable_codebook(
        table, os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
        title="AGP metadata codebook - adult cohort with ordinal codes",
        subset=has_ffq, subset_label="FFQ respondents")

    cov = pd.DataFrame(coverage, columns=["variable", "answered", "coded", "levels", "zero_from_companion"])
    lines = ["# Step 13 - ordinal scales", "",
             f"Rows: {len(table):,} (no rows removed). Key: ../reference/ordinal_scales.csv "
             f"({len(scales)} variables); a copy is in this folder.", "",
             "## Summary", "| | n |", "|---|---|",
             f"| variables in the key | {len(scales)} |",
             f"| of which present in the table and coded | {len(cov)} |",
             f"| in the key but not in the table | {len(missing_vars)} |",
             f"| answers not in the key (left blank) | {sum(n for _, _, n in unmapped):,} |", "",
             "## Coverage per variable", "| variable | levels | answered | coded | not in key | 0 from companion |", "|---|---|---|---|---|---|"] + \
            [f"| {r.variable} | {r.levels} | {r.answered:,} | {r.coded:,} | {r.answered - (r.coded - r.zero_from_companion):,} | {r.zero_from_companion:,} |" for r in cov.itertuples()] + [
             "", "## Answers not in the key", "| variable | value | rows |", "|---|---|---|"] + \
            ([f"| {v} | {val} | {n:,} |" for v, val, n in unmapped] or ["| (none) | | |"]) + [
             "", "## In the key but not in the table", ", ".join(missing_vars) or "(none)", "",
             f"- variables with data: {n_populated:,}; empty: {n_empty:,}", "",
             "## Outputs"] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
                              ("agp_metadata_cohort_coded.tsv.gz", "ordinal_scales.csv", "variable_codebook.md", "variable_codebook.csv")]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")

    print(f"rows={len(table)} variables_coded={len(cov)} not_in_table={len(missing_vars)} "
          f"answers_not_in_key={sum(n for _, _, n in unmapped)}")
    print(f"report: {os.path.join(OUT_DIR, 'report.md')}")


if __name__ == "__main__":
    main()
