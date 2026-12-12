#!/usr/bin/env python3
"""
Step 10: clean text values in the cohort table (no numbers, dates or ordering yet).

Reads the analysis cohort from step 9 and applies three rules to the TEXT of the values:
    1. host_subject_id  is stored as "['<hash>']" in the Qiita export -> strip the brackets
       and quotes so it is a plain identifier.
    2. boolean columns  a column whose non-blank values are all true/false in any mix of
       case (true, TRUE, False ...) is made all-lowercase: "true" / "false". In this export
       about 275 checkbox columns are affected.
    3. case-variant duplicates  within any other column, values that are identical after
       lowercasing (e.g. "Graduate or Professional degree" vs "Graduate or professional
       degree", "City" vs "city") are merged into the MOST FREQUENT spelling.
Nothing is converted to a number or a date, no rows or columns are dropped, and every single
change is logged (column, old value, new value, rows affected) in value_recodes.csv.

Input    ../../metadata/2026-12-09-9-one-sample-per-participant/agp_metadata_cohort.tsv.gz
Outputs  ../../metadata/<step>/agp_metadata_cohort_text_clean.tsv.gz   <step> = this script's folder name
         ../../metadata/<step>/value_recodes.csv                       every value change made
         ../../metadata/<step>/{variable_codebook.md, variable_codebook.csv, report.md}
Run      cd AGP-analysis/scp/2026-12-09-10-clean-text-values && python3 main.py
"""

import csv
import gzip
import os
import sys

import pandas as pd

STEP = os.path.basename(os.getcwd())
INPUT = "../../metadata/2026-12-09-9-one-sample-per-participant/agp_metadata_cohort.tsv.gz"
OUT_DIR = f"../../metadata/{STEP}"

# shared codebook writer lives in scp/lib; the relative path only resolves from inside scp/<step>
sys.path.insert(0, "../lib")
try:
    from codebook.main import write_variable_codebook
except ModuleNotFoundError:
    sys.exit(f"../lib/codebook/main.py not found - run this from inside scp/{STEP}")


def check_inputs():
    """Stop early, with a plain message, if the step-9 cohort table is missing."""
    if not os.path.exists(INPUT):
        sys.exit(f"{INPUT} not found - run step 9 first, and run this from scp/{STEP}")


def read_text_table(path):
    """Read a gzipped TSV written by an earlier step, every column as text ("" = missing)."""
    with gzip.open(path, "rt") as fh:
        return pd.read_csv(fh, sep="\t", dtype=str, na_filter=False, quoting=csv.QUOTE_NONE, low_memory=False)


def strip_brackets(series):
    """Turn "['abc']" into "abc"; values not in that form are returned unchanged."""
    return series.str.replace(r"^\['(.*)'\]$", r"\1", regex=True)


def is_boolean_column(values):
    """True if every non-blank value is true/false in some letter case (and there is at least one)."""
    present = values[values != ""]
    return len(present) > 0 and set(present.str.lower().unique()) <= {"true", "false"}


def merge_case_variants(values):
    """Map spellings that are equal after lowercasing onto the most frequent spelling.

    Returns a dict {old_spelling: new_spelling} for the spellings that change (may be empty).
    """
    counts = values[values != ""].value_counts()            # most frequent first
    canonical = {}                                          # lowercase -> winning spelling
    mapping = {}
    for spelling in counts.index:                           # iterate from most to least frequent
        key = spelling.lower()
        if key not in canonical:
            canonical[key] = spelling
        elif canonical[key] != spelling:
            mapping[spelling] = canonical[key]
    return mapping


def main():
    """Apply the three text rules, log every change, write table + codebook + report.

    Steps
    1. Read the step-9 cohort table.
    2. host_subject_id: strip "['...']".
    3. For every other column: if it is a boolean column, lowercase it; otherwise merge
       case-variant spellings into the most frequent one.
    4. Record each change as (column, old, new, n_rows) in value_recodes.csv.
    5. Write the cleaned table, the codebook and report.md (counts by rule, and the full
       list of categorical merges).
    """
    check_inputs()

    # 1. read
    table = read_text_table(INPUT)
    changes = []                                            # (rule, column, old, new, n_rows)

    # 2. host_subject_id
    before = table["host_subject_id"]
    after = strip_brackets(before)
    n = int((before != after).sum())
    if n:
        changes.append(("strip brackets", "host_subject_id", "['<hash>']", "<hash>", n))
    table["host_subject_id"] = after

    # 3. booleans and case variants, column by column
    bool_cols, variant_cols = [], []
    for col in table.columns:
        if col == "host_subject_id":
            continue
        values = table[col]
        if is_boolean_column(values):
            lowered = values.str.lower()
            for old in sorted(set(values[values != lowered])):
                changes.append(("lowercase boolean", col, old, old.lower(), int((values == old).sum())))
            if (values != lowered).any():
                bool_cols.append(col)
            table[col] = lowered
        else:
            mapping = merge_case_variants(values)
            if mapping:
                variant_cols.append(col)
                for old, new in mapping.items():
                    changes.append(("merge case variant", col, old, new, int((values == old).sum())))
                table[col] = values.replace(mapping)

    # 4. change log
    log = pd.DataFrame(changes, columns=["rule", "column", "old_value", "new_value", "n_rows"])

    # 5. write
    os.makedirs(OUT_DIR, exist_ok=True)
    out_path = os.path.join(OUT_DIR, "agp_metadata_cohort_text_clean.tsv.gz")
    with gzip.open(out_path, "wt", newline="") as fh:
        table.to_csv(fh, sep="\t", index=False)
    log.to_csv(os.path.join(OUT_DIR, "value_recodes.csv"), index=False)
    has_ffq = table["has_ffq"].str.lower() == "true"
    n_populated, n_empty = write_variable_codebook(
        table, os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
        title="AGP metadata codebook - analysis cohort, text values cleaned",
        subset=has_ffq, subset_label="FFQ respondents")

    by_rule = log.groupby("rule").agg(columns=("column", "nunique"), cells=("n_rows", "sum")) if len(log) else None
    lines = ["# Step 10 - clean text values", "",
             f"Rows in: {len(table):,}; rows out: {len(table):,} (no rows or columns removed).", "",
             "## Changes by rule", "| rule | columns affected | cells changed |", "|---|---|---|"]
    if by_rule is not None:
        lines += [f"| {r} | {int(v['columns']):,} | {int(v['cells']):,} |" for r, v in by_rule.iterrows()]
    merges = log[log["rule"] == "merge case variant"]
    lines += ["", "## Categorical spellings merged (old -> kept spelling)", "| column | old value | kept spelling | rows |", "|---|---|---|---|"]
    lines += [f"| {r.column} | {r.old_value} | {r.new_value} | {r.n_rows:,} |" for r in merges.itertuples()] or ["| (none) | | | |"]
    lines += ["", f"- boolean columns lowercased: {len(bool_cols):,}",
              f"- variables with data: {n_populated:,}; empty: {n_empty:,}", "",
              "## Outputs"] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
                              ("agp_metadata_cohort_text_clean.tsv.gz", "value_recodes.csv", "variable_codebook.md", "variable_codebook.csv")]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")

    print(f"rows={len(table)} changes={int(log['n_rows'].sum()) if len(log) else 0} "
          f"bool_cols={len(bool_cols)} variant_cols={len(variant_cols)}")
    print(f"report: {os.path.join(OUT_DIR, 'report.md')}")


if __name__ == "__main__":
    main()
