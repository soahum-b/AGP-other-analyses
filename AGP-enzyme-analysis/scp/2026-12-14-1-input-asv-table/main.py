#!/usr/bin/env python3
"""
Step 1: the ASV table that goes into PICRUSt2 - the step-17 table of AGP-analysis restricted to
ASVs with >= MIN_READS reads summed over the cohort - and the ASV sequences as FASTA.

The step-17 table (bloom-filtered, >= 1,250 non-bloom reads per sample) holds every ASV seen in
the cohort, most of them singletons. A singleton carries no abundance worth predicting genes for
and each ASV costs a placement in the reference tree (EPA-ng) and a hidden-state prediction, so
the filter of the previous enzyme run (/ix1/ddavar/AGP/enzyme/agp/run_min2: >= 2 reads) is applied
again here, and what it removes is reported per sample. No sample is removed: the table keeps all
columns of the step-17 table, so the sample set is exactly the AGP-analysis cohort.

The ASV ids of the Deblur table are the 150-nt sequences themselves, so seqs.fna uses the sequence
both as the record id and as the sequence; PICRUSt2's outputs are then keyed by the same ids as
the AGP-analysis tables (taxonomy of step 18, microbiotypes of step 25).

Inputs   <AGP-analysis tree>/metadata/2026-12-09-17-min-depth-after-blooms/feature_table_cohort_depth.biom
         (the tree is AGP-analysis/ for AGP_COHORT=primary, AGP-analysis/sensitivity/<AGP_COHORT>/ otherwise)
Outputs  ../../metadata/<step>/table.biom              ASV x sample, HDF5 BIOM, ASVs with >= MIN_READS reads
         ../../metadata/<step>/seqs.fna                the kept ASVs; id = sequence = the ASV id
         ../../metadata/<step>/asv_filter_summary.csv  per sample: reads and ASVs before / after, fraction of reads retained
         ../../metadata/<step>/dropped_asv_read_counts.csv  read count of every dropped ASV (all < MIN_READS)
         ../../metadata/<step>/{report.md, variable_codebook.md, variable_codebook.csv, commands.sh}
Run      cd AGP-enzyme-analysis/scp/2026-12-14-1-input-asv-table
         source ../../env.sh
         /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py     (needs the biom package)
"""

import os
import sys
import time

import numpy as np
import pandas as pd
from biom import load_table
from biom.util import biom_open

STEP = os.path.basename(os.getcwd())

sys.path.insert(0, "../lib")
try:
    from codebook.main import write_variable_codebook
except ModuleNotFoundError:
    sys.exit(f"../lib/codebook/main.py not found - run this from inside scp/{STEP}")

COHORT = os.environ.get("AGP_COHORT", "primary")
AGP_ANALYSIS = "/ix1/ddavar/AGP/AGP-analysis" if COHORT == "primary" else f"/ix1/ddavar/AGP/AGP-analysis/sensitivity/{COHORT}"
BIOM = f"{AGP_ANALYSIS}/metadata/2026-12-09-17-min-depth-after-blooms/feature_table_cohort_depth.biom"
OUT_DIR = f"../../metadata/{STEP}"

MIN_READS = 2        # the filter of enzyme/agp/run_min2: an ASV stays if it has >= 2 reads over the whole cohort
EXPECTED_SAMPLES = {"primary": 9127}   # the step-17 cohort; a different count stops the run


def check_inputs():
    """Stop early, with a plain message, if the step-17 table is missing."""
    if not os.path.exists(BIOM):
        sys.exit(f"{BIOM} not found - AGP-analysis step 17 has not been run for AGP_COHORT={COHORT}")


def write_fasta(ids, path):
    """Write the ASV ids as FASTA records whose id and sequence are both the ASV string."""
    with open(path, "w") as fh:
        for asv in ids:
            fh.write(f">{asv}\n{asv}\n")


def quantiles(values):
    """min, 25 %, median, 75 %, max of a 1-d array as a list of floats."""
    return [float(x) for x in np.percentile(values, [0, 25, 50, 75, 100])]


def main():
    """Read the step-17 table, drop ASVs with < MIN_READS reads, write table / FASTA / summaries.

    Steps
    1. Load the BIOM table; record ASVs, samples, reads, and per-sample read and ASV counts.
    2. Keep ASVs whose read sum over all samples is >= MIN_READS; the sample axis is untouched.
    3. Write table.biom (HDF5), seqs.fna, asv_filter_summary.csv (per sample), the list of dropped
       ASVs with their read counts, the codebook of the per-sample summary, report.md and commands.sh.
    """
    t0 = time.time()
    check_inputs()
    os.makedirs(OUT_DIR, exist_ok=True)

    table = load_table(BIOM)
    samples = np.asarray(table.ids(axis="sample"))
    asvs = np.asarray(table.ids(axis="observation"))
    n_asv_before, n_samples = table.shape
    if COHORT in EXPECTED_SAMPLES and n_samples != EXPECTED_SAMPLES[COHORT]:
        sys.exit(f"{BIOM} has {n_samples} samples, expected {EXPECTED_SAMPLES[COHORT]} - wrong input")
    reads_before = table.sum(axis="sample")                    # per sample
    asv_reads = table.sum(axis="observation")                  # per ASV, over the cohort
    presence = table.pa(inplace=False)
    asvs_before = presence.sum(axis="sample")

    keep = asv_reads >= MIN_READS
    kept = table.filter(asvs[keep], axis="observation", inplace=False)
    reads_after = kept.sum(axis="sample")
    asvs_after = kept.pa(inplace=False).sum(axis="sample")
    n_asv_after = int(keep.sum())
    total_before, total_after = float(asv_reads.sum()), float(asv_reads[keep].sum())
    if (reads_after == 0).any():
        sys.exit("a sample lost all its reads - this must not happen with MIN_READS = 2 on a >= 1,250-read table")

    # 3. outputs
    biom_out = os.path.join(OUT_DIR, "table.biom")
    with biom_open(biom_out, "w") as fh:
        kept.to_hdf5(fh, f"AGP-enzyme-analysis {STEP}: step-17 table, ASVs with >= {MIN_READS} reads")
    write_fasta(kept.ids(axis="observation"), os.path.join(OUT_DIR, "seqs.fna"))

    summary = pd.DataFrame({
        "sample_name": samples,
        "reads_before": reads_before.astype(int),
        "reads_after": reads_after.astype(int),
        "reads_dropped": (reads_before - reads_after).astype(int),
        "fraction_reads_retained": reads_after / reads_before,
        "asvs_before": asvs_before.astype(int),
        "asvs_after": asvs_after.astype(int),
        "asvs_dropped": (asvs_before - asvs_after).astype(int),
    })
    summary.to_csv(os.path.join(OUT_DIR, "asv_filter_summary.csv"), index=False)
    dropped = pd.DataFrame({"asv": asvs[~keep], "reads": asv_reads[~keep].astype(int)})
    dropped["reads"].value_counts().sort_index().rename_axis("reads").reset_index(name="n_asvs").to_csv(
        os.path.join(OUT_DIR, "dropped_asv_read_counts.csv"), index=False)

    codebook_table = summary.astype(str)
    n_populated, n_empty = write_variable_codebook(
        codebook_table, os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
        title=f"AGP-enzyme-analysis step 1 - per-sample read and ASV counts before / after the >= {MIN_READS}-read ASV filter")

    frac = summary["fraction_reads_retained"]
    q_frac, q_after, q_asv = quantiles(frac), quantiles(reads_after), quantiles(asvs_after)
    lines = [
        f"# Step 1 - input ASV table for PICRUSt2 ({STEP}; AGP_COHORT = {COHORT})",
        "",
        f"Input: `{os.path.abspath(BIOM)}` - {n_asv_before:,} ASVs x {n_samples:,} samples, {total_before:,.0f} reads.",
        f"Rule: keep ASVs with >= {MIN_READS} reads summed over the cohort (the filter of `/ix1/ddavar/AGP/enzyme/agp/run_min2`); no sample is removed.",
        "",
        "## Totals",
        "",
        "| quantity | before | after | retained |",
        "|---|---|---|---|",
        f"| ASVs | {n_asv_before:,} | {n_asv_after:,} | {100 * n_asv_after / n_asv_before:.2f} % |",
        f"| reads | {total_before:,.0f} | {total_after:,.0f} | {100 * total_after / total_before:.3f} % |",
        f"| samples | {n_samples:,} | {kept.shape[1]:,} | 100 % |",
        "",
        f"- dropped ASVs: {int((~keep).sum()):,}, all with {dropped['reads'].min()}-{dropped['reads'].max()} read(s) (see `dropped_asv_read_counts.csv`)",
        "",
        "## Per sample",
        "",
        "| quantity | min | 25 % | median | 75 % | max |",
        "|---|---|---|---|---|---|",
        f"| fraction of reads retained | {q_frac[0]:.4f} | {q_frac[1]:.4f} | {q_frac[2]:.4f} | {q_frac[3]:.4f} | {q_frac[4]:.4f} |",
        f"| reads after | {q_after[0]:,.0f} | {q_after[1]:,.0f} | {q_after[2]:,.0f} | {q_after[3]:,.0f} | {q_after[4]:,.0f} |",
        f"| ASVs after | {q_asv[0]:,.0f} | {q_asv[1]:,.0f} | {q_asv[2]:,.0f} | {q_asv[3]:,.0f} | {q_asv[4]:,.0f} |",
        "",
        f"- samples with < 99 % of reads retained: {int((frac < 0.99).sum()):,}; with < 95 %: {int((frac < 0.95).sum()):,}",
        f"- minimum reads after the filter: {int(reads_after.min()):,} (step 17 required >= 1,250 before it)",
        "",
        "## Outputs",
    ] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
         ["table.biom", "seqs.fna", "asv_filter_summary.csv", "dropped_asv_read_counts.csv",
          "variable_codebook.md", "variable_codebook.csv", "commands.sh"]] + [
        "",
        f"- codebook: variables with data {n_populated}, empty {n_empty}; wall time {time.time() - t0:,.0f} s",
    ]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    with open(os.path.join(OUT_DIR, "commands.sh"), "w") as fh:
        fh.write("# commands run by step 1 (" + time.strftime("%Y-%m-%d %H:%M") + ")\n"
                 f"cd {os.path.abspath(os.getcwd())}\n"
                 f"export AGP_COHORT={COHORT}\n"
                 f"{sys.executable} main.py\n")
    print(f"asvs {n_asv_before:,} -> {n_asv_after:,}; reads retained {100 * total_after / total_before:.3f} %; "
          f"per-sample median {q_frac[2]:.4f}, min {q_frac[0]:.4f}; samples {n_samples:,} -> {biom_out}")


if __name__ == "__main__":
    main()
