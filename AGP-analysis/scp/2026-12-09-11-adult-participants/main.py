#!/usr/bin/env python3
"""
Step 11: keep adult participants (age 18 to 100 years).

Reads the text-cleaned cohort from step 10 and keeps participants whose reported age
(host_age, years) satisfies MIN_AGE <= age <= MAX_AGE. A blank or non-numeric age fails the
rule (an adult cannot be confirmed from a missing value) and is counted separately, as are
the impossible values that happen to exist in the export (negative ages, ages above 100).
The healthy-subset criteria of step 5 did not include age; this step adds it.

Also adds one column:  age_years  the parsed numeric age (same value as host_age, as a number).
Height, weight and BMI are not touched: after the age filter they lie in plausible ranges
(height 127-208 cm, weight 42-126 kg, BMI 18.5-29.9 by construction of step 5).

Input    ../../metadata/2026-12-09-10-clean-text-values/agp_metadata_cohort_text_clean.tsv.gz
Outputs  ../../metadata/<step>/agp_metadata_cohort_adults.tsv.gz        <step> = this script's folder name
         ../../metadata/<step>/{variable_codebook.md, variable_codebook.csv, report.md}
Run      cd AGP-analysis/scp/2026-12-09-11-adult-participants && python3 main.py
"""

import csv
import gzip
import os
import sys

import pandas as pd

STEP = os.path.basename(os.getcwd())
# Cohort switch (2026-12-13): AGP_COHORT = "noabx-all" keeps every age (rule disabled; age_years still added).
COHORT = os.environ.get("AGP_COHORT", "primary")
INPUT = "../../metadata/2026-12-09-10-clean-text-values/agp_metadata_cohort_text_clean.tsv.gz"
OUT_DIR = f"../../metadata/{STEP}"

MIN_AGE = 18       # years, inclusive
MAX_AGE = 100      # years, inclusive

# shared codebook writer lives in scp/lib; the relative path only resolves from inside scp/<step>
sys.path.insert(0, "../lib")
try:
    from codebook.main import write_variable_codebook
except ModuleNotFoundError:
    sys.exit(f"../lib/codebook/main.py not found - run this from inside scp/{STEP}")


def check_inputs():
    """Stop early, with a plain message, if the step-10 table is missing."""
    if not os.path.exists(INPUT):
        sys.exit(f"{INPUT} not found - run step 10 first, and run this from scp/{STEP}")


def read_text_table(path):
    """Read a gzipped TSV written by an earlier step, every column as text ("" = missing)."""
    with gzip.open(path, "rt") as fh:
        return pd.read_csv(fh, sep="\t", dtype=str, na_filter=False, quoting=csv.QUOTE_NONE, low_memory=False)


def main():
    """Apply the age criterion and write table + codebook + report.

    Steps
    1. Read the step-10 table; parse host_age to a number (blank / unparseable -> NaN).
    2. Classify every participant: blank age, below MIN_AGE, above MAX_AGE, or in range.
    3. Keep the in-range participants; add age_years.
    4. Write the table, the codebook, and report.md with the exclusion counts and the age
       distribution of the kept participants (by decade and by the export's own age_cat).
    """
    check_inputs()

    # 1. read and parse age
    table = read_text_table(INPUT)
    age = pd.to_numeric(table["host_age"], errors="coerce")

    # 2. classify
    blank = age.isna()
    too_young = age < MIN_AGE
    too_old = age > MAX_AGE
    keep = ~blank & ~too_young & ~too_old
    if COHORT == "noabx-all":
        keep = pd.Series(True, index=table.index)

    # 3. keep
    kept = table[keep].copy()
    kept["age_years"] = age[keep].round(1).astype(str).replace({"nan": ""})
    n_ffq = int((kept["has_ffq"] == "true").sum())

    # 4. write
    os.makedirs(OUT_DIR, exist_ok=True)
    out_path = os.path.join(OUT_DIR, "agp_metadata_cohort_adults.tsv.gz")
    with gzip.open(out_path, "wt", newline="") as fh:
        kept.to_csv(fh, sep="\t", index=False)
    n_populated, n_empty = write_variable_codebook(
        kept, os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
        title=f"AGP metadata codebook - adult cohort ({MIN_AGE}-{MAX_AGE} years)",
        subset=kept["has_ffq"] == "true", subset_label="FFQ respondents")

    kept_age = age[keep]
    decades = pd.cut(kept_age, bins=[18, 20, 30, 40, 50, 60, 70, 80, 101], right=False,
                     labels=["18-19", "20-29", "30-39", "40-49", "50-59", "60-69", "70-79", "80-100"]).value_counts().sort_index()
    age_cat = kept["age_cat"].replace("", "(blank)").value_counts()
    lines = [f"# Step 11 - adult participants ({MIN_AGE}-{MAX_AGE} years)", "",
             f"Cohort switch AGP_COHORT = `{COHORT}`" + (" -> age rule DISABLED: every row kept." if COHORT == "noabx-all" else " -> age rule applied."), "",
             "A blank or unparseable age fails the rule.", "",
             "## Flow", "| stage | participants |", "|---|---|",
             f"| text-cleaned cohort from step 10 | {len(table):,} |",
             f"| dropped: age blank / not a number | -{int(blank.sum()):,} |",
             f"| dropped: age below {MIN_AGE} (incl. {int((age < 0).sum()):,} negative values) | -{int(too_young.sum()):,} |",
             f"| dropped: age above {MAX_AGE} | -{int(too_old.sum()):,} |",
             f"| **kept: adult cohort** | **{len(kept):,}** |", "",
             f"- with an FFQ: {n_ffq:,}",
             f"- age of kept participants: min {kept_age.min():.1f}, median {kept_age.median():.1f}, max {kept_age.max():.1f}",
             f"- variables with data: {n_populated:,}; empty: {n_empty:,}", "",
             "## Age by decade (kept)", "| age | participants |", "|---|---|"] + \
            [f"| {k} | {v:,} |" for k, v in decades.items()] + [
             "", "## age_cat of kept participants (export's own category)", "| age_cat | participants |", "|---|---|"] + \
            [f"| {k} | {v:,} |" for k, v in age_cat.items()] + [
             "", "## Outputs"] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
                                  ("agp_metadata_cohort_adults.tsv.gz", "variable_codebook.md", "variable_codebook.csv")]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")

    print(f"start={len(table)} blank={int(blank.sum())} under_{MIN_AGE}={int(too_young.sum())} "
          f"over_{MAX_AGE}={int(too_old.sum())} kept={len(kept)} with_ffq={n_ffq}")
    print(f"report: {os.path.join(OUT_DIR, 'report.md')}")


if __name__ == "__main__":
    main()
