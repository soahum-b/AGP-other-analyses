#!/usr/bin/env python3
"""
Step 12: parse the sample-collection and FFQ dates into usable columns.

Reads the adult cohort from step 11. collection_timestamp is text in the Qiita export; this
step parses it and adds derived columns. No participant is removed. Dates outside the window
in which the American Gut / Microsetta project collected samples (MIN_YEAR..MAX_YEAR) are
treated as implausible (a dozen values such as 1906 or 2109 are entry errors). Those
participants keep every other variable; only their date-derived columns are blank and
date_implausible = true.

A note on the three timestamp forms in the export, because the third is easy to misread:
    ISO text              2013-12-27T13:35:00       the large majority
    US text               10/30/16 10:50            a handful of rows
    Unix epoch ms         1721376000000             2024-2025 samples (Microsetta era)
A quick look at the first four characters of an epoch value reads "1721", so these ~150 rows
look like dates in the 1600s-1700s and could be mistaken for Qiita's date-shifting of
restricted dates. They are not: parsed as milliseconds since 1970-01-01 they are ordinary
2024-2025 collection dates, and parse_dates() handles them. After that only about a dozen
timestamps are genuinely out of window (years such as 1906, 1969, 2105, 2109).

Columns added
    collection_date      YYYY-MM-DD (blank if the timestamp is implausible / unparseable)
    collection_year      YYYY (blank likewise)
    collection_season    winter / spring / summer / autumn by month, northern hemisphere
                         (blank likewise)
    date_implausible     true if collection_timestamp could not be used, else false
    ffq_to_sample_days   vioscreen_started date minus collection_date, in days, for FFQ
                         participants with a usable collection date (negative = FFQ before
                         the sample was collected)

Input    ../../metadata/2026-12-09-11-adult-participants/agp_metadata_cohort_adults.tsv.gz
Outputs  ../../metadata/<step>/agp_metadata_cohort_dates.tsv.gz        <step> = this script's folder name
         ../../metadata/<step>/{variable_codebook.md, variable_codebook.csv, report.md}
Run      cd AGP-analysis/scp/2026-12-09-12-collection-and-ffq-dates && python3 main.py
"""

import csv
import gzip
import os
import sys

import pandas as pd

STEP = os.path.basename(os.getcwd())
INPUT = "../../metadata/2026-12-09-11-adult-participants/agp_metadata_cohort_adults.tsv.gz"
OUT_DIR = f"../../metadata/{STEP}"

MIN_YEAR = 2012      # first American Gut kits
MAX_YEAR = 2026      # the export was made in December 2026
SEASON = {12: "winter", 1: "winter", 2: "winter", 3: "spring", 4: "spring", 5: "spring",
          6: "summer", 7: "summer", 8: "summer", 9: "autumn", 10: "autumn", 11: "autumn"}

# shared codebook writer lives in scp/lib; the relative path only resolves from inside scp/<step>
sys.path.insert(0, "../lib")
try:
    from codebook.main import write_variable_codebook
except ModuleNotFoundError:
    sys.exit(f"../lib/codebook/main.py not found - run this from inside scp/{STEP}")


def check_inputs():
    """Stop early, with a plain message, if the step-11 table is missing."""
    if not os.path.exists(INPUT):
        sys.exit(f"{INPUT} not found - run step 11 first, and run this from scp/{STEP}")


def read_text_table(path):
    """Read a gzipped TSV written by an earlier step, every column as text ("" = missing)."""
    with gzip.open(path, "rt") as fh:
        return pd.read_csv(fh, sep="\t", dtype=str, na_filter=False, quoting=csv.QUOTE_NONE, low_memory=False)


def parse_dates(text):
    """Parse a text column of timestamps; anything unparseable becomes NaT.

    The export mixes three forms: ISO text ("2013-12-27T13:35:00"), US text ("10/30/16 10:50")
    and - for 2024-2025 samples - Unix epoch milliseconds ("1721376000000"). Digit-only values
    of 12-13 characters are treated as epoch milliseconds; everything else goes through
    pandas with format="mixed", which handles the text variants one value at a time.
    """
    is_epoch_ms = text.str.fullmatch(r"\d{12,13}")
    parsed = pd.to_datetime(text.where(~is_epoch_ms, "").replace("", pd.NA), format="mixed", errors="coerce")
    epoch = pd.to_datetime(pd.to_numeric(text.where(is_epoch_ms), errors="coerce"), unit="ms", errors="coerce")
    return parsed.fillna(epoch)


def main():
    """Derive date columns, flag implausible dates, compute the FFQ-to-sample gap.

    Steps
    1. Read the step-11 table; parse collection_timestamp and vioscreen_started.
    2. A collection date is usable if it parsed and its year is within MIN_YEAR..MAX_YEAR;
       otherwise date_implausible = true and the derived date columns stay blank.
    3. Add collection_date / collection_year / collection_season.
    4. For rows with an FFQ and a usable collection date: ffq_to_sample_days.
    5. Write the table, the codebook, and report.md: how many dates were usable, the year
       distribution (out-of-window dates as their own row), seasons, and the FFQ-gap distribution.
    """
    check_inputs()

    # 1. read and parse
    table = read_text_table(INPUT)
    collected = parse_dates(table["collection_timestamp"])
    ffq_start = parse_dates(table["vioscreen_started"])

    # 2. usable?
    year = collected.dt.year
    usable = collected.notna() & (year >= MIN_YEAR) & (year <= MAX_YEAR)
    n_unparseable = int(collected.isna().sum())
    n_out_of_window = int((collected.notna() & ~usable).sum())
    table["date_implausible"] = (~usable).map({True: "true", False: "false"})

    # 3. derived columns (blank where not usable)
    table["collection_date"] = collected.dt.strftime("%Y-%m-%d").where(usable, "")
    table["collection_year"] = year.where(usable).astype("Int64").astype(str).replace("<NA>", "")
    table["collection_season"] = collected.dt.month.map(SEASON).where(usable, "")

    # 4. FFQ-to-sample gap
    gap = (ffq_start.dt.normalize() - collected.dt.normalize()).dt.days
    has_gap = usable & ffq_start.notna()
    table["ffq_to_sample_days"] = gap.where(has_gap).astype("Int64").astype(str).replace("<NA>", "")
    gaps = gap[has_gap]

    # 5. write
    os.makedirs(OUT_DIR, exist_ok=True)
    out_path = os.path.join(OUT_DIR, "agp_metadata_cohort_dates.tsv.gz")
    with gzip.open(out_path, "wt", newline="") as fh:
        table.to_csv(fh, sep="\t", index=False)
    has_ffq = table["has_ffq"] == "true"
    n_populated, n_empty = write_variable_codebook(
        table, os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
        title="AGP metadata codebook - adult cohort with parsed dates",
        subset=has_ffq, subset_label="FFQ respondents")

    years = year[usable].astype(int).value_counts().sort_index()
    out_of_window_years = collected[collected.notna() & ~usable].dt.year.astype(int)
    seasons = table.loc[usable, "collection_season"].value_counts()
    q = gaps.describe(percentiles=[0.05, 0.25, 0.5, 0.75, 0.95]) if len(gaps) else None
    lines = ["# Step 12 - collection and FFQ dates", "",
             f"No participant removed. Rows: {len(table):,}. Collection dates are usable if they parse and fall in "
             f"{MIN_YEAR}-{MAX_YEAR}; others are entry errors and are flagged, not dropped.", "",
             "## Collection date", "| | participants |", "|---|---|",
             f"| usable collection date | {int(usable.sum()):,} |",
             f"| out of window (years seen: {', '.join(str(y) for y in sorted(out_of_window_years.unique())) or '-'}) | {n_out_of_window:,} |",
             f"| blank or unparseable | {n_unparseable:,} |", "",
             "## Collection year", "| year | participants |", "|---|---|"] + \
            [f"| {y} | {n:,} |" for y, n in years.items()] + \
            [f"| out of window (error) | {n_out_of_window:,} |", f"| blank / unparseable | {n_unparseable:,} |", "",
             "## Collection season (usable dates)", "| season | participants |", "|---|---|"] + \
            [f"| {s} | {n:,} |" for s, n in seasons.items()] + [
             "", "## FFQ start minus sample collection, days (FFQ participants with a usable date)",
             f"- FFQ participants: {int(has_ffq.sum()):,}; with a usable collection date: {len(gaps):,}",
             "| statistic | days |", "|---|---|"] + \
            ([f"| {k} | {v:,.0f} |" for k, v in q.items() if k != "count"] if q is not None else []) + \
            ([f"| within +/- 30 days | {int((gaps.abs() <= 30).sum()):,} |",
              f"| within +/- 180 days | {int((gaps.abs() <= 180).sum()):,} |",
              f"| more than 365 days apart | {int((gaps.abs() > 365).sum()):,} |"] if q is not None else []) + [
             "", f"- variables with data: {n_populated:,}; empty: {n_empty:,}", "",
             "## Outputs"] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
                              ("agp_metadata_cohort_dates.tsv.gz", "variable_codebook.md", "variable_codebook.csv")]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")

    print(f"rows={len(table)} usable_dates={int(usable.sum())} out_of_window={n_out_of_window} unparseable={n_unparseable} "
          f"ffq_gaps={len(gaps)} median_gap_days={gaps.median() if len(gaps) else 'NA'}")
    print(f"report: {os.path.join(OUT_DIR, 'report.md')}")


if __name__ == "__main__":
    main()
