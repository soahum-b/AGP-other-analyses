#!/usr/bin/env python3
"""
Step 8: link the VioScreen food-frequency questionnaire (FFQ) to the samples.

The Qiita metadata has no usable VioScreen columns (they are empty placeholders). The FFQ
results are distributed by the American Gut Project on its FTP site as three tables keyed by
sample ID:  ftp://ftp.microbio.me/AmericanGut/raw-vioscreen/
    vioscreen_scores.tsv                          HEI-2010 component and total scores
    vioscreen_micromacro.tsv                      nutrients per day
    vioscreen_foods_consumed_grams_per_day.tsv    food groups, grams per day
    start_and_stop_times.tsv                      when each questionnaire (survey_id) was started / ended
AGP attached each completed FFQ (survey_id) to the sample(s) it was registered with, so the
sample <-> FFQ link is given, not inferred. This step adds that link to the step-7 table:
    has_ffq               True if the sample appears in any of the three result tables
    vioscreen_survey_id   the FFQ identifier (blank if none)
    ffq_tables            which tables contain the sample, e.g. "scores|micromacro|foods"
    vioscreen_started     questionnaire start time (ISO 8601), from start_and_stop_times.tsv
    vioscreen_finished    questionnaire end time; unreliable when a session was left open for
                          days - use vioscreen_started as the FFQ date
    vioscreen_minutes     end - start in minutes (a handful are < 5 min, i.e. not seriously answered)
No rows are removed. Choosing one sample per participant (preferring FFQ-linked samples) is
step 9; restricting an analysis to FFQ respondents is a later step.

Inputs   ../../metadata/2026-12-09-7-min-read-depth/agp_metadata_healthy_min_depth.tsv.gz
         ../../metadata/raw/2026-12-09-vioscreen/{vioscreen_scores,vioscreen_micromacro,vioscreen_foods_consumed_grams_per_day}.tsv
         ../../metadata/raw/2026-12-09-vioscreen/start_and_stop_times.tsv
Outputs  ../../metadata/<step>/agp_metadata_healthy_min_depth_ffq.tsv.gz   <step> = this script's folder name
         ../../metadata/<step>/{variable_codebook.md, variable_codebook.csv, report.md}
Run      cd AGP-analysis/scp/2026-12-09-8-link-vioscreen && python3 main.py
"""

import csv
import gzip
import hashlib
import os
import sys

import pandas as pd

STEP = os.path.basename(os.getcwd())
INPUT = "../../metadata/2026-12-09-7-min-read-depth/agp_metadata_healthy_min_depth.tsv.gz"
VIO_DIR = "../../metadata/raw/2026-12-09-vioscreen"
VIO_FILES = {"scores": "vioscreen_scores.tsv",
             "micromacro": "vioscreen_micromacro.tsv",
             "foods": "vioscreen_foods_consumed_grams_per_day.tsv"}
TIMES_FILE = "start_and_stop_times.tsv"          # columns: #survey_id, start, end
OUT_DIR = f"../../metadata/{STEP}"

# shared codebook writer lives in scp/lib; the relative path only resolves from inside scp/<step>
sys.path.insert(0, "../lib")
try:
    from codebook.main import write_variable_codebook
except ModuleNotFoundError:
    sys.exit(f"../lib/codebook/main.py not found - run this from inside scp/{STEP}")


def check_inputs():
    """Stop early, with a plain message, if the step-7 table or a VioScreen file is missing."""
    if not os.path.exists(INPUT):
        sys.exit(f"{INPUT} not found - run step 7 first, and run this from scp/{STEP}")
    for name in list(VIO_FILES.values()) + [TIMES_FILE]:
        if not os.path.exists(os.path.join(VIO_DIR, name)):
            sys.exit(f"{VIO_DIR}/{name} not found - download it from "
                     f"ftp://ftp.microbio.me/AmericanGut/raw-vioscreen/ into {VIO_DIR}")


def read_text_table(path):
    """Read a gzipped TSV written by an earlier step, every column as text ("" = missing)."""
    with gzip.open(path, "rt") as fh:
        return pd.read_csv(fh, sep="\t", dtype=str, na_filter=False, quoting=csv.QUOTE_NONE, low_memory=False)


def sha256(path):
    """Fingerprint of a file, recorded in the report for provenance."""
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        while True:
            block = fh.read(4 * 1024 * 1024)
            if not block:
                break
            h.update(block)
    return h.hexdigest()


def main():
    """Attach FFQ availability and survey ID to every sample.

    Steps
    1. Read the step-7 table.
    2. Read only the two ID columns (#SampleID, survey_id) of each VioScreen table, as text.
    3. For every sample ID across the three tables record its survey_id and which tables it
       is in. (A sample normally has one survey_id; if a table ever listed two, the first is
       kept and the case is counted in the report.)
    4. Add has_ffq / vioscreen_survey_id / ffq_tables to the step-7 table.
    5. Read start_and_stop_times.tsv, join start / end to the table through survey_id, and
       compute vioscreen_minutes = end - start.
    6. Write the table, the codebook and report.md: rows and unique samples per VioScreen
       file with sha256, how many FFQ-linked samples are in the step-7 table, how many FFQ
       participants that is, the FFQ years, and the completion-time distribution.
    """
    check_inputs()

    # 1. step-7 table
    table = read_text_table(INPUT)

    # 2-3. sample -> survey id and sample -> tables, across the three files
    survey_of, tables_of, file_stats, n_conflicts = {}, {}, [], 0
    for key, name in VIO_FILES.items():
        path = os.path.join(VIO_DIR, name)
        vio = pd.read_csv(path, sep="\t", dtype=str, na_filter=False, usecols=["#SampleID", "survey_id"])
        vio["#SampleID"] = vio["#SampleID"].str.strip()
        file_stats.append((name, len(vio), vio["#SampleID"].nunique(), vio["survey_id"].nunique(), sha256(path)[:16]))
        for sid, svy in zip(vio["#SampleID"], vio["survey_id"]):
            if sid in survey_of and survey_of[sid] != svy:
                n_conflicts += 1
            survey_of.setdefault(sid, svy)
            tables_of.setdefault(sid, []).append(key)

    # 4. attach to the table
    table["has_ffq"] = table["sample_name"].isin(survey_of)
    table["vioscreen_survey_id"] = table["sample_name"].map(survey_of).fillna("")
    table["ffq_tables"] = table["sample_name"].map(lambda s: "|".join(tables_of.get(s, []))).fillna("")

    # 5. questionnaire start / end times, joined through survey_id
    times_path = os.path.join(VIO_DIR, TIMES_FILE)
    times = pd.read_csv(times_path, sep="\t", dtype=str, na_filter=False)
    times = times.rename(columns={"#survey_id": "survey_id"}).drop_duplicates("survey_id").set_index("survey_id")
    start = pd.to_datetime(times["start"], format="ISO8601", errors="coerce")
    end = pd.to_datetime(times["end"], format="ISO8601", errors="coerce")
    minutes = ((end - start).dt.total_seconds() / 60).round(1)
    svy = table["vioscreen_survey_id"]
    table["vioscreen_started"] = svy.map(start).dt.strftime("%Y-%m-%dT%H:%M:%S").fillna("")
    table["vioscreen_finished"] = svy.map(end).dt.strftime("%Y-%m-%dT%H:%M:%S").fillna("")
    table["vioscreen_minutes"] = svy.map(minutes).astype("string").fillna("")
    file_stats.append((TIMES_FILE, len(times), times.index.nunique(), times.index.nunique(), sha256(times_path)[:16]))

    linked = table[table["has_ffq"]]
    n_with_time = int((linked["vioscreen_started"] != "").sum())
    yrs = pd.to_datetime(linked.loc[linked["vioscreen_started"] != "", "vioscreen_started"]).dt.year.value_counts().sort_index()
    mins = pd.to_numeric(linked["vioscreen_minutes"], errors="coerce").dropna()
    n_ffq_samples_total = len(survey_of)
    n_ffq_participants = linked["host_subject_id"].nunique()
    in_all_three = int((linked["ffq_tables"].str.count(r"\|") == 2).sum())

    # 6. write
    os.makedirs(OUT_DIR, exist_ok=True)
    out_path = os.path.join(OUT_DIR, "agp_metadata_healthy_min_depth_ffq.tsv.gz")
    with gzip.open(out_path, "wt", newline="") as fh:
        table.to_csv(fh, sep="\t", index=False)
    n_populated, n_empty = write_variable_codebook(
        table, os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
        title="AGP metadata codebook - depth-filtered healthy subset, with FFQ link",
        subset=table["has_ffq"], subset_label="FFQ respondents")

    lines = ["# Step 8 - link VioScreen FFQ", "",
             "No samples are removed in this step; six columns are added: has_ffq, vioscreen_survey_id, ffq_tables, "
             "vioscreen_started, vioscreen_finished, vioscreen_minutes.", "",
             "## VioScreen files (ftp://ftp.microbio.me/AmericanGut/raw-vioscreen/)",
             "| file | rows | unique sample IDs | unique survey IDs | sha256 |", "|---|---|---|---|---|"] + \
            [f"| {n} | {r:,} | {s:,} | {v:,} | `{h}...` |" for n, r, s, v, h in file_stats] + [
             f"", f"- sample IDs with an FFQ in any table: {n_ffq_samples_total:,}",
             f"- sample IDs with conflicting survey_id between tables: {n_conflicts:,}", "",
             "## Link to the step-7 table", "| | n |", "|---|---|",
             f"| samples in step-7 table | {len(table):,} |",
             f"| of which FFQ-linked (has_ffq) | {len(linked):,} |",
             f"| of which in all three VioScreen tables | {in_all_three:,} |",
             f"| of which with a questionnaire start/end time | {n_with_time:,} |",
             f"| participants with an FFQ-linked sample | {n_ffq_participants:,} |",
             f"| FFQ sample IDs NOT in the step-7 table (excluded earlier or never sequenced) | {n_ffq_samples_total - len(linked):,} |", "",
             f"- variables with data: {n_populated:,}; empty: {n_empty:,}", "",
             "## FFQ year (vioscreen_started) of linked samples", "| year | samples |", "|---|---|"] + \
            [f"| {y} | {n:,} |" for y, n in yrs.items()] + [
             "", "## Time to complete the questionnaire (minutes)", "| statistic | minutes |", "|---|---|"] + \
            [f"| {k} | {v:,.1f} |" for k, v in mins.describe(percentiles=[0.05, 0.25, 0.5, 0.75, 0.95]).items() if k != "count"] + [
             f"| under 5 min (probably not answered seriously) | {int((mins < 5).sum()):,} |",
             f"| over 24 h (session left open; end time unreliable) | {int((mins > 1440).sum()):,} |", "",
             "## Outputs"] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
                              ("agp_metadata_healthy_min_depth_ffq.tsv.gz", "variable_codebook.md", "variable_codebook.csv")]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")

    print(f"samples={len(table)} ffq_linked={len(linked)} with_time={n_with_time} ffq_participants={n_ffq_participants} "
          f"ffq_ids_total={n_ffq_samples_total} conflicts={n_conflicts}")
    print(f"report: {os.path.join(OUT_DIR, 'report.md')}")


if __name__ == "__main__":
    main()
