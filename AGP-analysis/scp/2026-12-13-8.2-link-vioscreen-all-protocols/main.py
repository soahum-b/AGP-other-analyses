#!/usr/bin/env python3
"""
Step 8.2: complete the FFQ link with the Nov2022 barcode-indexed VioScreen export (all protocols).

Supersedes the FFQ coverage of step 8, whose link runs through the 2019 result tables
(vioscreen_scores / micromacro / foods_consumed, keyed by survey_id -> barcode in sid_bc.tsv).
Those tables only hold the first-generation kits (sample IDs 10317.000NNNNNN). The Nov2022 export
in metadata/raw/2026-12-09-vioscreen/Nov2022/ is keyed directly by sample ID and holds three
instrument protocols:
    V4         4,009 respondents, first-generation kits (2015-2019)   - mostly the same people as step 8
    V5         2,228 respondents, newer kits (IDs 10317.X00NNNNNN, 2020-2022)
    mexico-V5    799 respondents, newer kits, Mexican food list
Step 8 linked none of the V5 / mexico-V5 respondents. This step adds them, keeping every step-8
column, and adds:
    ffq_protocol        V4 / V5 / mexico-V5 from the Nov2022 file the sample is in (blank if none)
    ffq_nov2022         True if the sample is in the Nov2022 grams and kcal tables (= complete intake data)
    ffq_link_source     "2019-tables", "nov2022", "both" or blank
    has_ffq             re-defined as: linked by step 8 OR present in a Nov2022 protocol file
    in_hei2010_nov2022  True if the sample is in the Nov2022 HEI-2010 table (used by step 24.2)
No rows are removed. vioscreen_survey_id / vioscreen_started / vioscreen_minutes stay as step 8
left them: the Nov2022 export carries no survey_id, so newly linked samples have no FFQ date
(step 12's FFQ-to-sample gap is blank for them; the report counts them).

Consistency checks written to the report: samples present in more than one protocol file (should
be 0); for samples in both the 2019 grams table and the Nov2022 V4 grams table, the share of
shared food columns whose values agree; step-8 respondents absent from every Nov2022 file
(they keep has_ffq = True but have no Nov2022 intake, so step 14.2 leaves their UPF blank).

Inputs   ../../metadata/2026-12-09-8-link-vioscreen/agp_metadata_healthy_min_depth_ffq.tsv.gz
         ../../metadata/raw/2026-12-09-vioscreen/Nov2022/barcode_indexed_vs_formatted_pivot_foodsconsumed_{grams,calories}_per_day_protocol-{V4,V5,mexico-V5}.tsv.gz
         ../../metadata/raw/2026-12-09-vioscreen/Nov2022/barcode_indexed_vs_formatted_pivot_dietaryscore_Hei2010.tsv.gz
         ../../metadata/raw/2026-12-09-vioscreen/vioscreen_foods_consumed_grams_per_day.tsv   (consistency check only)
Outputs  ../../metadata/<step>/agp_metadata_healthy_min_depth_ffq.tsv.gz   <step> = this script's folder name
         ../../metadata/<step>/{variable_codebook.md, variable_codebook.csv, report.md}
Run      cd AGP-analysis/scp/2026-12-13-8.2-link-vioscreen-all-protocols && python3 main.py
"""

import csv
import gzip
import hashlib
import os
import re
import sys
import unicodedata

import pandas as pd

STEP = os.path.basename(os.getcwd())
INPUT = "../../metadata/2026-12-09-8-link-vioscreen/agp_metadata_healthy_min_depth_ffq.tsv.gz"
VIO_DIR = "../../metadata/raw/2026-12-09-vioscreen"
NOV = os.path.join(VIO_DIR, "Nov2022")
PROTOCOLS = ("V4", "V5", "mexico-V5")
FILE = "barcode_indexed_vs_formatted_pivot_foodsconsumed_{kind}_per_day_protocol-{p}.tsv.gz"
HEI = os.path.join(NOV, "barcode_indexed_vs_formatted_pivot_dietaryscore_Hei2010.tsv.gz")
OLD_GRAMS = os.path.join(VIO_DIR, "vioscreen_foods_consumed_grams_per_day.tsv")
OUT_DIR = f"../../metadata/{STEP}"

sys.path.insert(0, "../lib")
try:
    from codebook.main import write_variable_codebook
except ModuleNotFoundError:
    sys.exit(f"../lib/codebook/main.py not found - run this from inside scp/{STEP}")


def check_inputs():
    """Exit with a message if the step-8 table, the Nov2022 HEI table, the 2019 grams table or any Nov2022
    grams/calories protocol file is missing."""
    paths = [INPUT, HEI, OLD_GRAMS] + [os.path.join(NOV, FILE.format(kind=k, p=p)) for p in PROTOCOLS for k in ("grams", "calories")]
    for path in paths:
        if not os.path.exists(path):
            sys.exit(f"{path} not found - run step 8 first and mirror raw-vioscreen/Nov2022; run this from scp/{STEP}")


def read_text_table(path):
    """Read a gzipped TSV written by an earlier step, every column as text ("" = missing)."""
    with gzip.open(path, "rt") as fh:
        return pd.read_csv(fh, sep="\t", dtype=str, na_filter=False, quoting=csv.QUOTE_NONE, low_memory=False)


def sha256(path):
    """Hex SHA-256 of a file, read in 4 MiB blocks (first 16 characters go into the report)."""
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(4 * 1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def ids_of(path):
    """Sample IDs of a Nov2022 table (first column), stripped."""
    df = pd.read_csv(path, sep="\t", dtype=str, na_filter=False, usecols=[0])
    return set(df.iloc[:, 0].str.strip())


def norm(name):
    """Normalise a VioScreen food-column name for matching across exports: strip a trailing _foodCode_N, drop
    accents, keep only lower-case letters and digits."""
    name = re.sub(r"_foodCode_\d+$", "", name)
    name = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]", "", name.lower())


def main():
    """Assign every sample its Nov2022 protocol (ffq_protocol, ffq_nov2022, ffq_link_source, in_hei2010_nov2022;
    has_ffq re-defined), check 2019-vs-V4 grams agreement, and write agp_metadata_healthy_min_depth_ffq.tsv.gz,
    the variable codebook and report.md to OUT_DIR. No rows are removed."""
    check_inputs()
    table = read_text_table(INPUT)
    old_linked = table["has_ffq"].str.lower() == "true"

    # 1. membership of every Nov2022 file
    file_stats, grams_ids, kcal_ids = [], {}, {}
    for p in PROTOCOLS:
        for kind, store in (("grams", grams_ids), ("calories", kcal_ids)):
            path = os.path.join(NOV, FILE.format(kind=kind, p=p))
            store[p] = ids_of(path)
            file_stats.append((os.path.basename(path), len(store[p]), sha256(path)[:16]))
    hei_ids = ids_of(HEI)
    file_stats.append((os.path.basename(HEI), len(hei_ids), sha256(HEI)[:16]))

    protocol_of, multi = {}, 0
    for p in PROTOCOLS:
        for s in grams_ids[p] | kcal_ids[p]:
            if s in protocol_of and protocol_of[s] != p:
                multi += 1
            protocol_of.setdefault(s, p)

    # 2. new columns
    sn = table["sample_name"]
    table["ffq_protocol"] = sn.map(protocol_of).fillna("")
    in_nov = pd.Series([s in grams_ids.get(protocol_of.get(s, ""), set()) and s in kcal_ids.get(protocol_of.get(s, ""), set())
                        for s in sn], index=table.index)
    table["ffq_nov2022"] = in_nov.map({True: "True", False: "False"})
    src = pd.Series("", index=table.index)
    src[old_linked & in_nov] = "both"
    src[old_linked & ~in_nov] = "2019-tables"
    src[~old_linked & in_nov] = "nov2022"
    src[~old_linked & ~in_nov & (table["ffq_protocol"] != "")] = "nov2022"   # in one Nov2022 table only
    table["ffq_link_source"] = src
    table["has_ffq"] = (old_linked | (table["ffq_protocol"] != "")).map({True: "True", False: "False"})
    table["in_hei2010_nov2022"] = sn.isin(hei_ids).map({True: "True", False: "False"})
    linked = table[table["has_ffq"] == "True"]

    # 3. consistency: 2019 grams vs Nov2022 V4 grams on shared samples / columns
    old = pd.read_csv(OLD_GRAMS, sep="\t", dtype=str, na_filter=False).set_index("#SampleID")
    old.index = old.index.str.strip()
    v4 = pd.read_csv(os.path.join(NOV, FILE.format(kind="grams", p="V4")), sep="\t", dtype=str, na_filter=False).set_index("#SampleID")
    v4.index = v4.index.str.strip()
    v4_by_norm = {norm(c): c for c in v4.columns}
    shared_cols = [(c, v4_by_norm[norm(c)]) for c in old.columns if c != "survey_id" and norm(c) in v4_by_norm]
    shared_samples = sorted((set(old.index) & set(v4.index)) & set(linked["sample_name"]))
    o = old.loc[shared_samples, [a for a, _ in shared_cols]].apply(pd.to_numeric, errors="coerce").fillna(0).to_numpy()
    v = v4.loc[shared_samples, [b for _, b in shared_cols]].apply(pd.to_numeric, errors="coerce").fillna(0).to_numpy()
    agree = float(((abs(o - v) <= 0.05).mean()) * 100) if len(shared_samples) else float("nan")
    samples_identical = int((abs(o - v) <= 0.05).all(axis=1).sum()) if len(shared_samples) else 0

    # 4. write
    os.makedirs(OUT_DIR, exist_ok=True)
    out_path = os.path.join(OUT_DIR, "agp_metadata_healthy_min_depth_ffq.tsv.gz")
    with gzip.open(out_path, "wt", newline="") as fh:
        table.to_csv(fh, sep="\t", index=False)
    n_populated, n_empty = write_variable_codebook(
        table, os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
        title="AGP metadata codebook - depth-filtered subset, FFQ link completed with the Nov2022 export",
        subset=table["has_ffq"] == "True", subset_label="FFQ respondents")

    by_src = linked["ffq_link_source"].value_counts()
    by_prot = linked["ffq_protocol"].replace("", "(2019 tables only)").value_counts()
    no_date = int((linked["vioscreen_started"] == "").sum())
    lines = ["# Step 8.2 - FFQ link completed with the Nov2022 export (protocols V4, V5, mexico-V5)", "",
             "Supersedes the FFQ coverage of step 8. No samples are removed; four columns are added "
             "(ffq_protocol, ffq_nov2022, ffq_link_source, in_hei2010_nov2022) and has_ffq is re-defined as "
             "step-8 link OR presence in a Nov2022 protocol file.", "",
             "## Nov2022 files (ftp://ftp.microbio.me/AmericanGut/raw-vioscreen/Nov2022/)",
             "| file | sample IDs | sha256 |", "|---|---|---|"] + \
            [f"| {n} | {k:,} | `{h}...` |" for n, k, h in file_stats] + [
             f"", f"- sample IDs in more than one protocol file: {multi:,}", "",
             "## Link to the step-7/8 table", "| | n |", "|---|---|",
             f"| samples in the table | {len(table):,} |",
             f"| FFQ-linked by step 8 (2019 tables) | {int(old_linked.sum()):,} |",
             f"| FFQ-linked now (has_ffq) | {len(linked):,} |",
             f"| newly linked (nov2022 only) | {int((linked['ffq_link_source'] == 'nov2022').sum()):,} |",
             f"| with complete Nov2022 intake (ffq_nov2022) | {int((linked['ffq_nov2022'] == 'True').sum()):,} |",
             f"| step-8 respondents absent from every Nov2022 file (UPF will stay blank) | {int((linked['ffq_link_source'] == '2019-tables').sum()):,} |",
             f"| in the Nov2022 HEI-2010 table | {int((linked['in_hei2010_nov2022'] == 'True').sum()):,} |",
             f"| participants with an FFQ-linked sample | {linked['host_subject_id'].nunique():,} |",
             f"| linked samples without an FFQ date (no survey_id in the Nov2022 export) | {no_date:,} |", "",
             "## Linked samples by protocol", "| ffq_protocol | samples |", "|---|---|"] + \
            [f"| {p} | {n:,} |" for p, n in by_prot.items()] + [
             "", "## Linked samples by link source", "| ffq_link_source | samples |", "|---|---|"] + \
            [f"| {p} | {n:,} |" for p, n in by_src.items()] + [
             "", "## Consistency: 2019 grams table vs Nov2022 V4 grams table",
             f"- linked samples in both tables: {len(shared_samples):,}; shared food columns: {len(shared_cols)} of {old.shape[1] - 1}",
             f"- cell-wise agreement (|difference| <= 0.05 g/day): {agree:.2f}%; samples identical on every shared column: {samples_identical:,}",
             "", f"- variables with data: {n_populated:,}; empty: {n_empty:,}", "",
             "## Outputs"] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
                              ("agp_metadata_healthy_min_depth_ffq.tsv.gz", "variable_codebook.md", "variable_codebook.csv")]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"samples={len(table)} ffq_step8={int(old_linked.sum())} ffq_now={len(linked)} new={int((linked['ffq_link_source'] == 'nov2022').sum())} "
          f"nov2022_complete={int((linked['ffq_nov2022'] == 'True').sum())} multi_protocol={multi} "
          f"protocols={by_prot.to_dict()} grams_agreement={agree:.2f}%")
    print(f"report: {os.path.join(OUT_DIR, 'report.md')}")


if __name__ == "__main__":
    main()
