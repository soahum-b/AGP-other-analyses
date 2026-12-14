#!/usr/bin/env python3
"""
Step 9: keep one stool sample per participant.

Reads the FFQ-linked table from step 8. Some participants mailed in more than one kit, so
they appear several times (same host_subject_id, different sample_name). One sample is kept
per participant, chosen in this order of preference:
    1. a sample with a linked VioScreen FFQ (has_ffq, from step 8) over one without,
       so the diet analysis later is a subset of this cohort rather than a different set;
    2. the sample with the MOST READS (reads, from step 7);
    3. the lower sample ID (sample IDs are zero-padded text such as 10317.000001905, so text
       order = numeric order = the earlier-issued kit) - only to make exact ties deterministic.
The result is the analysis cohort: one row = one person.

Input    ../../metadata/2026-12-13-8.2-link-vioscreen-all-protocols/agp_metadata_healthy_min_depth_ffq.tsv.gz  (step 8.2; was step 8 until 2026-12-13)
Outputs  ../../metadata/<step>/agp_metadata_cohort.tsv.gz        <step> = this script's folder name
         ../../metadata/<step>/dropped_repeat_samples.csv        samples not chosen, with the one kept instead
         ../../metadata/<step>/{variable_codebook.md, variable_codebook.csv, report.md}
Run      cd AGP-analysis/scp/2026-12-09-9-one-sample-per-participant && python3 main.py
"""

import csv
import gzip
import os
import sys

import pandas as pd

STEP = os.path.basename(os.getcwd())
# input moved from step 8 to step 8.2 on 2026-12-13 (FFQ link completed with the Nov2022 export)
INPUT = "../../metadata/2026-12-13-8.2-link-vioscreen-all-protocols/agp_metadata_healthy_min_depth_ffq.tsv.gz"
# Cohort switch (2026-12-13): AGP_COHORT = "noabx-all" keeps every sample (no one-per-participant rule);
# any other value (unset, "primary", "noabx") applies the rule below unchanged.
COHORT = os.environ.get("AGP_COHORT", "primary")
OUT_DIR = f"../../metadata/{STEP}"

# shared codebook writer lives in scp/lib; the relative path only resolves from inside scp/<step>
sys.path.insert(0, "../lib")
try:
    from codebook.main import write_variable_codebook
except ModuleNotFoundError:
    sys.exit(f"../lib/codebook/main.py not found - run this from inside scp/{STEP}")


def check_inputs():
    """Stop early, with a plain message, if the step-8 table is missing."""
    if not os.path.exists(INPUT):
        sys.exit(f"{INPUT} not found - run step 8 first, and run this from scp/{STEP}")


def read_text_table(path):
    """Read a gzipped TSV written by an earlier step, every column as text ("" = missing)."""
    with gzip.open(path, "rt") as fh:
        return pd.read_csv(fh, sep="\t", dtype=str, na_filter=False, quoting=csv.QUOTE_NONE, low_memory=False)


def main():
    """Reduce the table to one row per participant.

    Steps
    1. Read the step-8 table; parse `reads` back to a number and `has_ffq` back to a boolean
       (every column is stored as text).
    2. Sort by host_subject_id, then has_ffq (True first), then reads (largest first), then
       sample_name (smallest first). The first row of each participant is the one to keep.
    3. Keep the first row per host_subject_id; the other rows are the dropped repeats.
    4. Count how often each preference decided the choice (FFQ, reads, tie-break), so the
       report shows the rules that actually fired. Two checks guard the result: one row per
       participant (only while the rule is active - AGP_COHORT=noabx-all keeps every sample), and
       every participant who had an FFQ sample still has one (counted per participant in both modes).
    5. Write the cohort table, the list of dropped repeats (each with the sample kept instead
       and why), the codebook, and report.md.
    """
    check_inputs()

    # 1. read; typed columns back from text
    table = read_text_table(INPUT)
    table["reads"] = pd.to_numeric(table["reads"], errors="coerce").fillna(0).astype(int)
    table["has_ffq"] = table["has_ffq"] == "True"

    # 2. order so the sample to keep comes first within each participant
    ordered = table.sort_values(["host_subject_id", "has_ffq", "reads", "sample_name"],
                                ascending=[True, False, False, True])

    # 3. first row per participant = kept; the rest = dropped repeats
    is_first = ~ordered["host_subject_id"].duplicated(keep="first")
    if COHORT == "noabx-all":                 # sensitivity branch: every sample is kept, nothing is a repeat
        is_first[:] = True
    kept = ordered[is_first].copy()
    dropped = ordered[~is_first].copy()
    # built-in checks (guarded 2026-12-13). "One row per participant" holds only while the rule is active, so that
    # assertion is conditional. The FFQ check is counted at PARTICIPANT level in both modes: in the pass-through cohort
    # (noabx-all) a participant may keep several FFQ samples, so a sample count (kept["has_ffq"].sum()) would exceed the
    # participant count and a sample-level assert would fail although nothing was lost. Both counts go to report.md.
    rule_active = COHORT != "noabx-all"
    n_participants = table["host_subject_id"].nunique()
    n_ffq_participants_any = table.loc[table["has_ffq"], "host_subject_id"].nunique()
    n_ffq_participants_kept = kept.loc[kept["has_ffq"], "host_subject_id"].nunique()
    if rule_active:
        assert len(kept) == n_participants, "cohort is not one row per participant"
    assert n_ffq_participants_kept == n_ffq_participants_any, "a participant with an FFQ sample lost every FFQ sample"

    # 4. why was each repeat dropped? compare with the kept sample of the same participant
    kept_idx = kept.set_index("host_subject_id") if COHORT != "noabx-all" else kept.drop_duplicates("host_subject_id").set_index("host_subject_id")
    k_ffq = dropped["host_subject_id"].map(kept_idx["has_ffq"]).values
    k_reads = dropped["host_subject_id"].map(kept_idx["reads"]).values
    reason = []
    for d_ffq, d_reads, kf, kr in zip(dropped["has_ffq"], dropped["reads"], k_ffq, k_reads):
        if kf and not d_ffq:
            reason.append("kept sample has FFQ")
        elif kr > d_reads:
            reason.append("kept sample has more reads")
        else:
            reason.append("equal reads: lower sample ID kept")
    dropped_out = pd.DataFrame({
        "host_subject_id": dropped["host_subject_id"].values,
        "dropped_sample": dropped["sample_name"].values,
        "dropped_reads": dropped["reads"].values,
        "dropped_has_ffq": dropped["has_ffq"].values,
        "kept_sample": dropped["host_subject_id"].map(kept_idx["sample_name"]).values,
        "kept_reads": k_reads, "kept_has_ffq": k_ffq, "reason": reason,
    })
    reason_counts = dropped_out["reason"].value_counts()
    per_participant = table["host_subject_id"].value_counts()
    dist = per_participant.value_counts().sort_index()

    # 5. write
    os.makedirs(OUT_DIR, exist_ok=True)
    out_path = os.path.join(OUT_DIR, "agp_metadata_cohort.tsv.gz")
    with gzip.open(out_path, "wt", newline="") as fh:
        kept.sort_values("sample_name").to_csv(fh, sep="\t", index=False)
    dropped_out.to_csv(os.path.join(OUT_DIR, "dropped_repeat_samples.csv"), index=False)
    n_populated, n_empty = write_variable_codebook(
        kept, os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
        title="AGP metadata codebook - analysis cohort (one stool sample per participant)",
        subset=kept["has_ffq"], subset_label="FFQ respondents")

    lines = ["# Step 9 - one sample per participant", "",
             "Preference order: (1) sample with a linked FFQ, (2) most reads, (3) lower sample ID (exact ties only).", "",
             f"Cohort switch AGP_COHORT = `{COHORT}`" + (" -> rule DISABLED: every sample kept (repeat samples of a participant stay in)." if COHORT == "noabx-all" else " -> rule applied."), "",
             "## Flow", "| stage | samples |", "|---|---|",
             f"| FFQ-linked table from step 8.2 | {len(table):,} |",
             f"| dropped: repeat samples of the same participant | -{len(dropped):,} |",
             f"| **kept: analysis cohort, one sample per participant** | **{len(kept):,}** |", "",
             f"- participants (host_subject_id): {kept['host_subject_id'].nunique():,}" + (" (one row each)" if COHORT != "noabx-all" else f" in {len(kept):,} samples"),
             f"- participants who had more than one sample: {int((per_participant > 1).sum()):,}",
             f"- cohort participants with an FFQ on a kept sample: {n_ffq_participants_kept:,} "
             f"(participants with an FFQ on any sample before this step: {n_ffq_participants_any:,} - must be equal; checked)"
             + ("" if rule_active else f"; kept samples with an FFQ: {int(kept['has_ffq'].sum()):,} (several per participant possible)"),
             f"- variables with data: {n_populated:,}; empty: {n_empty:,}", "",
             "## Why repeats were dropped", "| reason | dropped samples |", "|---|---|"] + \
            [f"| {k} | {v:,} |" for k, v in reason_counts.items()] + [
             "", "## Samples per participant before this step", "| samples | participants |", "|---|---|"] + \
            [f"| {k} | {v:,} |" for k, v in dist.head(10).items()] + \
            ([f"| >{dist.index[9]} | {int(dist.iloc[10:].sum()):,} |"] if len(dist) > 10 else []) + [
             "", "## Outputs"] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
                                  ("agp_metadata_cohort.tsv.gz", "dropped_repeat_samples.csv", "variable_codebook.md", "variable_codebook.csv")]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")

    print(f"start={len(table)} repeats_dropped={len(dropped)} cohort={len(kept)} "
          f"with_ffq={int(kept['has_ffq'].sum())} multi_sample_participants={int((per_participant > 1).sum())}")
    print(f"report: {os.path.join(OUT_DIR, 'report.md')}")


if __name__ == "__main__":
    main()
