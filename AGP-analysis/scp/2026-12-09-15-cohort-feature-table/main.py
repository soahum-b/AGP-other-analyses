#!/usr/bin/env python3
"""
Step 15: cut the feature table down to the cohort samples.

The feature table fetched in step 6 holds every stool sample that was in the Deblur context
(about 24,700). The cohort is fixed at step 11 (one sample per adult participant in the healthy
subset) and steps 12-14 only add columns, so this step takes the sample IDs of the step-14
table and keeps exactly those columns of the feature table. ASVs that no longer have a read in
any kept sample are dropped (they would be all-zero rows). No sample and no read of a kept
sample is removed, and the metadata table is not changed, so there is no new codebook; the
report gives the table's size, read depth and ASV prevalence, which later steps (bloom removal,
Greengenes2, rarefaction) build on.

ASV IDs in this context are the 150-nt sequences themselves; they are also written out as a
FASTA file so the sequences can be imported into QIIME 2 without a lookup.

Inputs   ../../metadata/2026-12-13-14.2-nova-all-protocols/agp_metadata_cohort_nova.tsv.gz   (sample IDs only)
         ../../metadata/raw/2026-12-09-6-fetch-feature-table/feature_table.biom
Outputs  ../../metadata/<step>/feature_table_cohort.biom     ASV x sample read counts (HDF5 BIOM)
         ../../metadata/<step>/asv_sequences.fna             one record per ASV, header = ASV ID = sequence
         ../../metadata/<step>/sample_read_depth.csv         sample_name, reads, n_asvs
         ../../metadata/<step>/asv_summary.csv               asv_id, length, reads, n_samples
         ../../metadata/<step>/report.md
Run      cd AGP-analysis/scp/2026-12-09-15-cohort-feature-table
         /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py     (needs the biom package)
"""

import csv
import gzip
import os
import sys

import numpy as np
import pandas as pd
from biom import load_table
from biom.util import biom_open

STEP = os.path.basename(os.getcwd())
INPUT = "../../metadata/2026-12-13-14.2-nova-all-protocols/agp_metadata_cohort_nova.tsv.gz"
BIOM = "../../metadata/raw/2026-12-09-6-fetch-feature-table/feature_table.biom"
OUT_DIR = f"../../metadata/{STEP}"


def check_inputs():
    """Stop early, with a plain message, if either input file is missing."""
    for path, produced_by in [(INPUT, 14), (BIOM, 6)]:
        if not os.path.exists(path):
            sys.exit(f"{path} not found - run step {produced_by} first, and run this from scp/{STEP}")


def read_sample_ids(path):
    """Return the sample_name column of a gzipped TSV written by an earlier step, as a list."""
    with gzip.open(path, "rt") as fh:
        table = pd.read_csv(fh, sep="\t", dtype=str, na_filter=False, quoting=csv.QUOTE_NONE,
                            usecols=["sample_name"])
    return table["sample_name"].tolist()


def pct(part, whole):
    """part as a percentage of whole; 0.0 when whole is 0."""
    return 0.0 if whole == 0 else 100.0 * part / whole


def describe(values):
    """min / p10 / median / p90 / max of a numeric array, as a Markdown table row body."""
    q = np.percentile(values, [0, 10, 50, 90, 100])
    return " | ".join(f"{v:,.0f}" for v in q)


def main():
    """Restrict the feature table to the cohort.

    Steps
    1. Read the cohort sample IDs (step 14 table; same rows as step 11).
    2. Load the step-6 feature table and check that every cohort sample is a column of it
       (step 7 only kept samples that are, so a miss means the inputs are out of sync).
    3. Keep the cohort columns; drop ASVs whose total over the kept samples is zero.
    4. Write the table as HDF5 BIOM, the ASV sequences as FASTA, per-sample depth and
       per-ASV summary tables.
    5. Write report.md: sizes before and after, reads kept, depth and prevalence distributions,
       sequence lengths, and the ten most abundant ASVs.
    """
    check_inputs()
    os.makedirs(OUT_DIR, exist_ok=True)

    # 1. cohort sample IDs
    cohort = read_sample_ids(INPUT)
    cohort_set = set(cohort)
    if len(cohort_set) != len(cohort):
        sys.exit("duplicate sample_name in the cohort table - step 9 should have made them unique")

    # 2. full stool feature table
    full = load_table(BIOM)
    n_samples_full, n_asvs_full = len(full.ids()), len(full.ids(axis="observation"))
    reads_full = full.sum()
    missing = sorted(cohort_set - set(full.ids()))
    if missing:
        sys.exit(f"{len(missing)} cohort samples are not in the feature table (first: {missing[0]}) - "
                 "step 7 should have removed them; check that steps 7-14 ran on this BIOM")

    # 3. cohort columns, then non-empty ASVs
    table = full.filter(lambda v, i, m: i in cohort_set, axis="sample", inplace=False)
    n_asvs_cohort_before = len(table.ids(axis="observation"))
    table.remove_empty(axis="observation", inplace=True)
    del full

    sample_ids = table.ids()
    asv_ids = table.ids(axis="observation")
    depth = table.sum(axis="sample")
    n_asvs_per_sample = table.pa(inplace=False).sum(axis="sample")
    asv_reads = table.sum(axis="observation")
    asv_prev = table.pa(inplace=False).sum(axis="observation")
    reads_kept = depth.sum()

    # 4. outputs
    biom_out = os.path.join(OUT_DIR, "feature_table_cohort.biom")
    with biom_open(biom_out, "w") as fh:
        table.to_hdf5(fh, f"AGP-analysis {STEP}")
    with open(os.path.join(OUT_DIR, "asv_sequences.fna"), "w") as fh:
        for asv in asv_ids:
            fh.write(f">{asv}\n{asv}\n")
    (pd.DataFrame({"sample_name": sample_ids, "reads": depth.astype(int), "n_asvs": n_asvs_per_sample.astype(int)})
       .to_csv(os.path.join(OUT_DIR, "sample_read_depth.csv"), index=False))
    asv_summary = pd.DataFrame({"asv_id": asv_ids, "length": [len(a) for a in asv_ids],
                                "reads": asv_reads.astype(int), "n_samples": asv_prev.astype(int)})
    asv_summary = asv_summary.sort_values("reads", ascending=False)
    asv_summary.to_csv(os.path.join(OUT_DIR, "asv_summary.csv"), index=False)

    # 5. report
    lengths = asv_summary["length"].value_counts().sort_index()
    n = len(sample_ids)
    prev_bins = [(lo, min(hi, n)) for lo, hi in [(1, 1), (2, 9), (10, 99), (100, 999), (1000, n)] if lo <= n]
    singletons_reads = int(asv_summary.loc[asv_summary["reads"] == 1].shape[0])
    lines = [
        f"# Step {STEP.split('-')[3]} - cohort feature table",
        "",
        "| | samples | ASVs | reads |",
        "|---|---|---|---|",
        f"| step-6 table (all stool samples in the context) | {n_samples_full:,} | {n_asvs_full:,} | {reads_full:,.0f} |",
        f"| cohort columns kept | {len(sample_ids):,} | {n_asvs_cohort_before:,} | {reads_kept:,.0f} |",
        f"| after dropping ASVs with no reads in the cohort | {len(sample_ids):,} | {len(asv_ids):,} | {reads_kept:,.0f} |",
        "",
        f"Cohort samples requested: {len(cohort):,}; found in the table: {len(sample_ids):,} (all). "
        f"ASVs seen only outside the cohort: {n_asvs_cohort_before - len(asv_ids):,}.",
        "",
        "## Per-sample read depth (cohort)",
        "| | min | p10 | median | p90 | max |",
        "|---|---|---|---|---|---|",
        f"| reads | {describe(depth)} |",
        f"| ASVs observed | {describe(n_asvs_per_sample)} |",
        "",
        f"Samples below 1,250 reads: {int((depth < 1250).sum()):,} (step 7 required >= 1,250, so this should be 0).",
        "",
        "## ASV prevalence (number of cohort samples an ASV appears in)",
        "| samples | ASVs | % of ASVs | % of reads |",
        "|---|---|---|---|",
    ]
    for lo, hi in prev_bins:
        sel = (asv_summary["n_samples"] >= lo) & (asv_summary["n_samples"] <= hi)
        label = f"{lo:,}" if lo == hi else f"{lo:,}-{hi:,}"
        lines.append(f"| {label} | {int(sel.sum()):,} | {pct(sel.sum(), len(asv_ids)):.1f} | "
                     f"{pct(asv_summary.loc[sel, 'reads'].sum(), reads_kept):.1f} |")
    lines += [
        "",
        f"ASVs with exactly one read in the whole cohort: {singletons_reads:,} ({pct(singletons_reads, len(asv_ids)):.1f}%).",
        "",
        "## ASV sequence length",
        "| length (nt) | ASVs |",
        "|---|---|",
    ] + [f"| {l} | {n:,} |" for l, n in lengths.items()] + [
        "",
        "## Ten most abundant ASVs",
        "| reads | % of reads | samples | sequence (first 60 nt) |",
        "|---|---|---|---|",
    ] + [f"| {r.reads:,} | {pct(r.reads, reads_kept):.2f} | {r.n_samples:,} | `{r.asv_id[:60]}...` |"
         for r in asv_summary.head(10).itertuples()] + [
        "",
        "## Outputs",
    ] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
         ["feature_table_cohort.biom", "asv_sequences.fna", "sample_read_depth.csv", "asv_summary.csv"]]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")

    print(f"samples={len(sample_ids)} asvs={len(asv_ids)} reads={reads_kept:,.0f} "
          f"median_depth={np.median(depth):,.0f} -> {biom_out}")


if __name__ == "__main__":
    main()
