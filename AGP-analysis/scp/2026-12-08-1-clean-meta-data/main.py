#!/usr/bin/env python3
"""
Step 1: clean the American Gut (Qiita study 10317) metadata table.

Reads the raw Qiita download, converts Qiita's text codes for missing data to blanks,
adds sequenced / n_preps / is_control flags from the prep summary, and writes the clean
table plus a column inventory and a provenance report. Keeps every row and column;
cohort selection and variable derivation happen in later steps.

Inputs   ../../metadata/raw/<any>/10317_*.txt                                Qiita "Sample Information"
         ../../metadata/raw/<any>/study_10317_sample_preparations_summary.tsv  Qiita prep summary
Outputs  ../../metadata/<step>/agp_metadata_clean.tsv.gz          <step> = this script's folder name,
         ../../metadata/<step>/{column_inventory.csv, missing_code_counts.csv, import_report.md}
         ../../metadata/<step>/variable_codebook.{md,csv}         every variable, every response, counts
Run      cd AGP-analysis/scp/2026-12-08-1-clean-meta-data && python3 main.py   (needs ../lib/codebook/main.py)
"""

import csv
import glob
import gzip
import hashlib
import os
import sys

import pandas as pd

sys.path.insert(0, "../lib")
from codebook.main import write_variable_codebook  # shared with later steps

# --------------------------------------------------------------------------------------
# Paths - relative to this folder. Run from inside AGP-analysis/scp/<this step's folder>.
# metadata/raw/ holds the downloads; metadata/<this step's folder name>/ holds what this script makes.
# --------------------------------------------------------------------------------------
STEP = os.path.basename(os.getcwd())           # this folder's name, e.g. 2026-12-08-1-clean-meta-data
METADATA_DIR = "../../metadata/raw"            # Qiita downloads, never edited
PROCESSED_DIR = f"../../metadata/{STEP}"       # everything this script writes -> metadata/<same name>
RESULTS_DIR = PROCESSED_DIR

if not os.path.isdir(METADATA_DIR):
    sys.exit(f"Run this from AGP-analysis/scp/{STEP} (../../metadata/raw not found)")

# Values Qiita uses to mean "no data". Compared case-insensitively.
MISSING_CODES = {
    "not provided", "not applicable", "not collected", "unspecified",
    "restricted access", "restricted", "missing: not provided", "missing: not collected",
    "missing: restricted access", "missing: not applicable", "no_data", "nan", "none",
    "n/a", "na", "null", "labcontrol test",
    "control sample",   # written into every field of blank/control rows
}

# --------------------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------------------
def newest_file(pattern):
    """Return the most recently modified file under metadata/ matching `pattern`, or None."""
    matches = glob.glob(os.path.join(METADATA_DIR, "**", pattern), recursive=True)
    if not matches:
        return None
    matches.sort(key=os.path.getmtime)
    return matches[-1]


def file_sha256(path):
    """SHA-256 of a file, so the report records exactly which download was used."""
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(4 * 1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def read_qiita_tsv(path):
    """Read a Qiita TSV with every cell as text.

    dtype=str + na_filter=False: keeps IDs like 10317.000001000 intact and keeps the
    strings "NA"/"None" (which are Qiita missing codes, counted later) instead of NaN.
    QUOTE_NONE: Qiita does not quote fields; stray quotes in free text must not merge rows.
    """
    return pd.read_csv(path, sep="\t", dtype=str, na_filter=False,
                       quoting=csv.QUOTE_NONE, encoding_errors="replace", low_memory=False)


# --------------------------------------------------------------------------------------
# Steps
# --------------------------------------------------------------------------------------
def blank_out_missing_codes(table):
    """Replace every Qiita missing code with "" and return (clean_table, code_counts)."""
    stripped = table.apply(lambda col: col.str.strip())
    is_code = stripped.apply(lambda col: col.str.lower().isin(MISSING_CODES))
    clean = stripped.mask(is_code, "")
    code_counts = stripped[is_code].stack().str.lower().value_counts().to_dict()
    return clean, code_counts


def add_sequencing_flags(table, prep_path):
    """Add n_preps / sequenced from the prep summary, and is_control from the sample name."""
    if prep_path is None:
        table["n_preps"] = ""
        table["sequenced"] = ""
    else:
        prep = read_qiita_tsv(prep_path)
        sample_col = prep.columns[0]
        prep_cells = prep.drop(columns=sample_col)
        n_preps = (prep_cells.apply(lambda s: s.str.strip()) != "").sum(axis=1)
        n_preps.index = prep[sample_col].str.strip()
        table["n_preps"] = table["sample_name"].map(n_preps).fillna(0).astype(int)
        table["sequenced"] = table["n_preps"] > 0

    name_is_control = table["sample_name"].str.contains("blank|control", case=False)
    type_is_control = table["sample_type"].str.contains("blank|control", case=False)
    table["is_control"] = name_is_control | type_is_control
    return table


def column_inventory(table):
    """One row per column: how complete it is, how many distinct values, the top 5 values."""
    rows = []
    for col in table.columns:
        values = table[col].astype(str)
        present = values[values != ""]
        top = present.value_counts().head(5)
        rows.append({
            "column": col,
            "n_nonmissing": len(present),
            "pct_complete": round(100 * len(present) / len(values), 2),
            "n_unique": present.nunique(),
            "top_values": " | ".join(f"{v} ({n})" for v, n in top.items())[:300],
        })
    return pd.DataFrame(rows).sort_values("pct_complete", ascending=False)


def count_values(table, col, k=8):
    """Top-k value counts of a column as a list of (value, n); empty list if absent."""
    if col not in table.columns:
        return []
    present = table[col][table[col] != ""]
    return list(present.value_counts().head(k).items())


# --------------------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------------------
def main():
    """Read the newest Qiita export and prep summary, blank the missing codes, add the sequenced / n_preps /
    is_control flags; write agp_metadata_clean.tsv.gz, column_inventory.csv, missing_code_counts.csv, the
    variable codebook and import_report.md to PROCESSED_DIR. Exits if sample_name is not unique."""
    # 1. locate inputs
    sample_info = newest_file("10317_*.txt") or newest_file("Sample_information_10317_*.txt")
    prep_summary = newest_file("study_10317_sample_preparations_summary.tsv")
    if sample_info is None:
        sys.exit(f"No Qiita sample-information export found under {METADATA_DIR}")

    # 2. read
    raw = read_qiita_tsv(sample_info)
    raw["sample_name"] = raw["sample_name"].str.strip()
    if raw["sample_name"].duplicated().any():
        sys.exit("sample_name is not unique - stopping")
    n_rows, n_cols = raw.shape

    # 3. clean missing codes
    clean, code_counts = blank_out_missing_codes(raw)

    # 4. flags
    clean = add_sequencing_flags(clean, prep_summary)

    # 5. inventory + headline numbers
    inv = column_inventory(clean)
    n_subjects = clean.loc[clean["host_subject_id"] != "", "host_subject_id"].nunique()
    n_controls = int(clean["is_control"].sum())
    n_sequenced = int(clean["sequenced"].sum()) if prep_summary else None
    n_seq_noncontrol = int((clean["sequenced"] & ~clean["is_control"]).sum()) if prep_summary else None
    n_empty_cols = int((inv["n_nonmissing"] == 0).sum())

    # 6. write outputs
    os.makedirs(PROCESSED_DIR, exist_ok=True)
    os.makedirs(RESULTS_DIR, exist_ok=True)

    clean_path = os.path.join(PROCESSED_DIR, "agp_metadata_clean.tsv.gz")
    with gzip.open(clean_path, "wt", newline="") as fh:
        clean.to_csv(fh, sep="\t", index=False)

    inv.to_csv(os.path.join(RESULTS_DIR, "column_inventory.csv"), index=False)
    pd.Series(code_counts, name="n_cells").rename_axis("missing_code").sort_values(ascending=False) \
        .to_csv(os.path.join(RESULTS_DIR, "missing_code_counts.csv"))

    analysis = clean["sequenced"].astype(str).eq("True") & ~clean["is_control"]
    n_populated, n_empty = write_variable_codebook(
        clean, os.path.join(RESULTS_DIR, "variable_codebook.md"),
        os.path.join(RESULTS_DIR, "variable_codebook.csv"),
        title="AGP metadata codebook - all samples in the Qiita export",
        subset=analysis, subset_label="sequenced non-control")

    lines = [
        "# Step 1 - AGP metadata import",
        "",
        "## Inputs",
        f"- sample information: `{os.path.basename(sample_info)}` "
        f"({os.path.getsize(sample_info) / 1e6:.1f} MB, sha256 {file_sha256(sample_info)[:16]}...)",
        f"- prep summary: `{os.path.basename(prep_summary) if prep_summary else 'NOT FOUND'}`",
        "",
        "## Counts",
        f"- samples: {n_rows:,}   columns: {n_cols:,}",
        f"- unique host_subject_id: {n_subjects:,}",
        f"- sequenced (>=1 prep): {n_sequenced}   of which non-control: {n_seq_noncontrol}",
        f"- blanks / controls: {n_controls:,}",
        f"- cells that were a missing code: {sum(code_counts.values()):,}",
        f"- columns with no data: {n_empty_cols:,} of {len(inv):,}",
    ]
    for col in ["sample_type", "sex", "cancer", "level_of_education", "race", "diet_type"]:
        counts = count_values(clean, col)
        if counts:
            lines += ["", f"## {col}", "| value | n |", "|---|---|"]
            lines += [f"| {v} | {n:,} |" for v, n in counts]
    lines += ["", "## Outputs"] + [f"- {os.path.abspath(p)}" for p in (
        clean_path, os.path.join(RESULTS_DIR, "column_inventory.csv"),
        os.path.join(RESULTS_DIR, "missing_code_counts.csv"),
        os.path.join(RESULTS_DIR, "variable_codebook.md"), os.path.join(RESULTS_DIR, "variable_codebook.csv"))]
    lines += [f"- variable codebook covers {n_populated:,} populated variables; {n_empty:,} empty variables listed at its end"]

    with open(os.path.join(RESULTS_DIR, "import_report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")

    print(f"samples={n_rows} columns={n_cols} subjects={n_subjects} "
          f"sequenced={n_sequenced} controls={n_controls}")
    print(f"report: {os.path.join(RESULTS_DIR, 'import_report.md')}")


if __name__ == "__main__":
    main()
