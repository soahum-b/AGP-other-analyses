#!/usr/bin/env python3
"""
Step 7: keep healthy-subset samples with at least 1,250 16S reads.

Reads the healthy-subset table from step 5 and the feature table fetched in step 6, computes
each sample's read depth (column sum of the feature table) and keeps samples with
depth >= MIN_READS. A sample that is absent from the feature table (its sequencing is not in
the Deblur context) has no depth and is dropped, counted separately.
Also writes read_depth.csv for EVERY stool sample in the feature table, so later steps and the
methods section can use the same depth numbers.

Inputs   ../../metadata/2026-12-09-5-healthy-subset/agp_metadata_healthy.tsv.gz
         ../../metadata/raw/2026-12-09-6-fetch-feature-table/feature_table.biom
Outputs  ../../metadata/<step>/agp_metadata_healthy_min_depth.tsv.gz   <step> = this script's folder name
         ../../metadata/<step>/read_depth.csv                          sample_name, reads (all samples in the BIOM)
         ../../metadata/<step>/{variable_codebook.md, variable_codebook.csv, report.md}
Run      cd AGP-analysis/scp/2026-12-09-7-min-read-depth
         /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py     (needs the biom package)
"""

import csv
import gzip
import os
import sys

import pandas as pd
from biom import load_table

STEP = os.path.basename(os.getcwd())

# shared codebook writer lives in scp/lib; the relative path only resolves from inside scp/<step>
sys.path.insert(0, "../lib")
try:
    from codebook.main import write_variable_codebook
except ModuleNotFoundError:
    sys.exit(f"../lib/codebook/main.py not found - run this from inside scp/{STEP}")
INPUT = "../../metadata/2026-12-09-5-healthy-subset/agp_metadata_healthy.tsv.gz"
BIOM = "../../metadata/raw/2026-12-09-6-fetch-feature-table/feature_table.biom"
OUT_DIR = f"../../metadata/{STEP}"

MIN_READS = 1250      # McDonald et al. 2018 (American Gut) minimum depth


def check_inputs():
    """Stop early, with a plain message, if either input file is missing.

    Two things can be wrong: an earlier step has not been run (so its output file does not
    exist), or this script was started from the wrong directory (so the relative paths point
    nowhere). The message names the missing file and which step produces it.
    """
    for path, produced_by in [(INPUT, 5), (BIOM, 6)]:
        if not os.path.exists(path):
            sys.exit(f"{path} not found - run step {produced_by} first, and run this from scp/{STEP}")


def read_text_table(path):
    """Read a gzipped TSV written by an earlier step, every column as text ("" = missing)."""
    with gzip.open(path, "rt") as fh:
        return pd.read_csv(fh, sep="\t", dtype=str, na_filter=False, quoting=csv.QUOTE_NONE, low_memory=False)


def main():
    """Apply the minimum-read-depth criterion to the healthy subset.

    Steps
    1. Read the healthy-subset metadata (step 5) as text.
    2. Open the feature table (step 6) and compute read depth per sample: the feature table is
       ASVs (rows) x samples (columns) with read counts in the cells, so a sample's depth is
       the sum of its column.
    3. Attach depth to each metadata row by sample_name. A row whose sample_name is not a
       column of the feature table gets no depth (NaN): its sequencing is not in the Deblur
       context, and it is dropped and counted separately from the shallow samples.
    4. Keep rows with depth >= MIN_READS.
    5. Write the kept table (now with a `reads` column), read_depth.csv for every sample in
       the feature table, the codebook of the kept samples, and report.md with the flow and
       the depth distribution before and after filtering.
    """
    check_inputs()

    # 1. healthy-subset metadata, every column as text
    table = read_text_table(INPUT)

    # 2. read depth of every sample in the feature table (column sums)
    biom = load_table(BIOM)
    depth = pd.Series(biom.sum(axis="sample"), index=biom.ids(axis="sample"), name="reads").astype(int)

    # 3. attach depth to the metadata; NaN means the sample is not in the feature table
    table["reads"] = table["sample_name"].map(depth)
    in_biom = table["reads"].notna()
    deep_enough = table["reads"] >= MIN_READS

    # 4. keep samples that are in the table AND deep enough; count the two kinds of loss
    kept = table[in_biom & deep_enough].copy()
    kept["reads"] = kept["reads"].astype(int)
    n_not_in_biom = int((~in_biom).sum())
    n_shallow = int((in_biom & ~deep_enough).sum())
    n_subjects = kept["host_subject_id"].nunique()

    # 5. write table, read_depth.csv, codebook, report
    os.makedirs(OUT_DIR, exist_ok=True)
    out_path = os.path.join(OUT_DIR, "agp_metadata_healthy_min_depth.tsv.gz")
    with gzip.open(out_path, "wt", newline="") as fh:
        kept.to_csv(fh, sep="\t", index=False)
    depth.sort_index().to_csv(os.path.join(OUT_DIR, "read_depth.csv"), index_label="sample_name")
    n_populated, n_empty = write_variable_codebook(
        kept, os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
        title=f"AGP metadata codebook - healthy-subset stool samples with >= {MIN_READS:,} reads")

    q_all = depth.describe(percentiles=[0.05, 0.25, 0.5, 0.75, 0.95])
    q_kept = kept["reads"].describe(percentiles=[0.05, 0.25, 0.5, 0.75, 0.95])
    lines = [f"# Step 7 - minimum read depth ({MIN_READS:,} reads)", "",
             "## Flow", "| stage | samples |", "|---|---|",
             f"| healthy-subset samples from step 5 | {len(table):,} |",
             f"| dropped: not in the feature table (sequencing not in the Deblur context) | -{n_not_in_biom:,} |",
             f"| dropped: fewer than {MIN_READS:,} reads | -{n_shallow:,} |",
             f"| **kept: healthy-subset samples with >= {MIN_READS:,} reads** | **{len(kept):,}** |", "",
             f"- unique participants (host_subject_id): {n_subjects:,}",
             f"- participants with more than one sample: {int((kept['host_subject_id'].value_counts() > 1).sum()):,}",
             f"- variables with data: {n_populated:,}; empty: {n_empty:,}", "",
             "## Reads per sample", "| statistic | all samples in feature table | kept samples |", "|---|---|---|"] + \
            [f"| {k} | {q_all[k]:,.0f} | {q_kept[k]:,.0f} |" for k in ["count", "min", "5%", "25%", "50%", "mean", "75%", "95%", "max"]] + [
             "", "## Outputs"] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
                                  ("agp_metadata_healthy_min_depth.tsv.gz", "read_depth.csv", "variable_codebook.md", "variable_codebook.csv")]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")

    print(f"start={len(table)} not_in_biom={n_not_in_biom} below_{MIN_READS}={n_shallow} kept={len(kept)} subjects={n_subjects}")
    print(f"report: {os.path.join(OUT_DIR, 'report.md')}")


if __name__ == "__main__":
    main()
