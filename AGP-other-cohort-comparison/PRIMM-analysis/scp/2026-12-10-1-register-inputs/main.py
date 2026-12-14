#!/usr/bin/env python3
"""
PRIMM step 1: register the inputs - the trimmed FASTQ pairs and the cohort metadata.

Nothing is filtered here. The step makes one table that every later step reads: one row per
sample with its ENA experiment (ERX) and run (ERR) accessions, the two FASTQ paths and their
sizes, and the metadata columns joined by run accession. It also copies the metadata file into
metadata/raw/ with its SHA-256, so the version used is fixed, and writes the usual codebook and
report (cohorts, countries, regimens, response and PFS availability, samples with or without
files).

Source folders are the lab's read-only data; their paths are constants here (PRIMM_DIR can be
overridden by an environment variable of the same name for testing only).

Inputs   /ix1/ddavar/Public_Data/PRIMM/Segata_metadata.csv
         /ix1/ddavar/Public_Data/PRIMM/PRIMM_cleaned_FASTQ/<ERX>_<ERR>_R{1,2}.fastq.gz
Outputs  ../../metadata/raw/<step>/Segata_metadata.csv + checksums.sha256 + provenance.md
         ../../metadata/<step>/primm_samples.tsv            sample, erx, err, fastq_r1, fastq_r2, bytes_r1, bytes_r2, has_fastq + metadata columns
         ../../metadata/<step>/{variable_codebook.md, variable_codebook.csv, report.md}
Run      cd PRIMM-analysis/scp/2026-12-10-1-register-inputs
         /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py
"""

import csv
import hashlib
import os
import re
import shutil
import sys

import pandas as pd

STEP = os.path.basename(os.getcwd())
sys.path.insert(0, "../lib")
try:
    from codebook.main import write_variable_codebook
except ModuleNotFoundError:
    sys.exit(f"../lib/codebook/main.py not found - create the symlink scp/lib -> ../../lib and run from scp/{STEP}")

PRIMM_DIR = os.environ.get("PRIMM_DIR", "/ix1/ddavar/Public_Data/PRIMM")
METADATA = os.path.join(PRIMM_DIR, "Segata_metadata.csv")
FASTQ_DIR = os.path.join(PRIMM_DIR, "PRIMM_cleaned_FASTQ")
RAW_DIR = f"../../metadata/raw/{STEP}"
OUT_DIR = f"../../metadata/{STEP}"
FASTQ_PATTERN = re.compile(r"^(?P<erx>ERX\d+)_(?P<err>ERR\d+)_R(?P<read>[12])\.fastq\.gz$")


def check_inputs():
    """Exit with a message if the metadata file (METADATA) or the FASTQ folder (FASTQ_DIR) does not exist."""
    for path in (METADATA, FASTQ_DIR):
        if not os.path.exists(path):
            sys.exit(f"{path} not found - PRIMM_DIR={PRIMM_DIR}")


def sha256(path):
    """Hex SHA-256 digest of the file at `path`, read in 1 MiB blocks."""
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def inventory_fastqs():
    """One row per run accession with the R1/R2 paths and sizes; files not matching the pattern are listed."""
    rows, odd = {}, []
    for name in sorted(os.listdir(FASTQ_DIR)):
        m = FASTQ_PATTERN.match(name)
        if not m:
            odd.append(name)
            continue
        row = rows.setdefault(m["err"], {"erx": m["erx"], "err": m["err"]})
        path = os.path.join(FASTQ_DIR, name)
        row[f"fastq_r{m['read']}"] = os.path.abspath(path)
        row[f"bytes_r{m['read']}"] = os.path.getsize(path)
    return pd.DataFrame(rows.values()), odd


def main():
    """Join the FASTQ inventory to the metadata and write the registered sample table.

    Steps
    1. Read the metadata as text (UTF-8 with BOM, CRLF line ends); the first column is the
       sample = ERR run accession.
    2. Inventory the FASTQ folder; every file must match <ERX>_<ERR>_R[12].fastq.gz.
    3. Outer-join on ERR; flag samples with metadata but no files and files with no metadata.
    4. Copy the metadata into metadata/raw with its SHA-256 and a provenance note.
    5. Write primm_samples.tsv, the codebook, and report.md.
    """
    check_inputs()
    os.makedirs(RAW_DIR, exist_ok=True)
    os.makedirs(OUT_DIR, exist_ok=True)

    # 1. metadata
    meta = pd.read_csv(METADATA, dtype=str, na_filter=False, encoding="utf-8-sig")
    meta.columns = [c.strip() for c in meta.columns]
    meta = meta.rename(columns={meta.columns[0]: "sample"})
    meta = meta.apply(lambda s: s.str.strip())
    if meta["sample"].duplicated().any():
        sys.exit("duplicate sample IDs in the metadata")

    # 2. FASTQ inventory
    fq, odd = inventory_fastqs()
    fq_missing_mate = fq[fq.get("fastq_r1", pd.Series(dtype=str)).isna() | fq.get("fastq_r2", pd.Series(dtype=str)).isna()]

    # 3. join
    table = meta.merge(fq, left_on="sample", right_on="err", how="outer", indicator=True)
    table["has_fastq"] = table["_merge"].isin(["both", "right_only"]) & table["fastq_r1"].notna() & table["fastq_r2"].notna()
    no_files = table.loc[table["_merge"] == "left_only", "sample"].tolist()
    no_meta = table.loc[table["_merge"] == "right_only", "err"].tolist()
    table["sample"] = table["sample"].fillna(table["err"])
    table = table.drop(columns="_merge")
    front = ["sample", "erx", "err", "has_fastq", "fastq_r1", "fastq_r2", "bytes_r1", "bytes_r2"]
    table = table[front + [c for c in table.columns if c not in front]]
    for c in ("bytes_r1", "bytes_r2"):
        table[c] = table[c].fillna(0).astype(int)
    table = table.fillna("").astype(str).sort_values("sample").reset_index(drop=True)

    # 4. raw copy with checksum
    raw_copy = os.path.join(RAW_DIR, os.path.basename(METADATA))
    shutil.copy(METADATA, raw_copy)
    digest = sha256(raw_copy)
    with open(os.path.join(RAW_DIR, "checksums.sha256"), "w") as fh:
        fh.write(f"{digest}  {os.path.basename(METADATA)}\n")
    with open(os.path.join(RAW_DIR, "provenance.md"), "w") as fh:
        fh.write(f"# PRIMM inputs\n\nCopied by scp/{STEP}/main.py on {pd.Timestamp.now():%Y-%m-%d} from `{METADATA}` "
                 f"(sha256 `{digest}`, {len(meta):,} rows). FASTQ files are not copied; `primm_samples.tsv` holds their "
                 f"absolute paths under `{FASTQ_DIR}` (Trimmomatic-trimmed paired reads produced by the lab's "
                 "`PRIMM_trimmomatic.sh`; host reads not yet removed).\n")

    # 5. outputs
    out_path = os.path.join(OUT_DIR, "primm_samples.tsv")
    table.to_csv(out_path, sep="\t", index=False, quoting=csv.QUOTE_NONE)
    n_populated, n_empty = write_variable_codebook(
        table.drop(columns=["fastq_r1", "fastq_r2"]), os.path.join(OUT_DIR, "variable_codebook.md"),
        os.path.join(OUT_DIR, "variable_codebook.csv"), title="PRIMM registered samples - codebook",
        subset=table["has_fastq"].eq("True"), subset_label="with FASTQ")

    gb = (table["bytes_r1"].astype(int) + table["bytes_r2"].astype(int)).sum() / 1e9
    def counts(col):
        """Value counts of `table[col]` over the samples with FASTQ files (blank shown as '(blank)') formatted as 'value n, ...' for the report."""
        vc = table.loc[table["has_fastq"].eq("True"), col].replace("", "(blank)").value_counts()
        return ", ".join(f"{k} {v:,}" for k, v in vc.items())
    lines = [
        f"# PRIMM step 1 - registered inputs",
        "",
        "| | n |",
        "|---|---|",
        f"| metadata rows | {len(meta):,} |",
        f"| FASTQ pairs found | {int(table['has_fastq'].eq('True').sum()):,} ({gb:,.1f} GB) |",
        f"| metadata rows without FASTQ | {len(no_files):,} |",
        f"| FASTQ pairs without metadata | {len(no_meta):,} |",
        f"| files in the folder not matching the naming pattern | {len(odd):,} |",
        f"| runs with only one mate | {len(fq_missing_mate):,} |",
        "",
        f"Unmatched metadata samples: {', '.join(no_files) or 'none'}. Unmatched FASTQs: {', '.join(no_meta) or 'none'}. "
        f"Other files: {', '.join(odd) or 'none'}.",
        "",
        "## Samples with FASTQ, by metadata field",
        "| field | values |",
        "|---|---|",
    ] + [f"| {col} | {counts(col)} |" for col in ["Study", "Cohort", "Country", "ICI_treatment_type", "CTLA4_use",
                                                   "Study_Clin_Response", "PFS_Response_at_360", "Progression_Event", "H2RA_PPI_Use"]
         if col in table.columns] + [
        "",
        f"PFS_days available (numeric): {int(pd.to_numeric(table['PFS_days'], errors='coerce').notna().sum()) if 'PFS_days' in table.columns else 'n/a'}.",
        "",
        f"- variables with data: {n_populated}; empty: {n_empty}",
        "",
        "## Outputs",
        f"- {os.path.abspath(out_path)}",
        f"- {os.path.abspath(raw_copy)} (+ checksums.sha256, provenance.md)",
        f"- {os.path.abspath(os.path.join(OUT_DIR, 'variable_codebook.md'))}",
    ]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"samples={len(table)} with_fastq={int(table['has_fastq'].eq('True').sum())} "
          f"no_files={len(no_files)} no_meta={len(no_meta)} odd_files={len(odd)} -> {out_path}")


if __name__ == "__main__":
    main()
