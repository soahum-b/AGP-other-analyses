#!/usr/bin/env python3
"""
Step 17: re-apply the minimum read depth (1,250) to the bloom-free table, and carry the bloom
numbers into the metadata.

Step 7 required >= 1,250 reads per sample, but it counted every read, blooms included - the
blooms could not be removed before the cohort was fixed, because the filter has to be applied
identically to every sample in the cohort (Amir et al. 2017). Step 16 then removed the bloom
reads, and for some samples most of what had counted toward 1,250 was bloom growth during
shipping. McDonald et al. 2018 applied their 1,250-read minimum after bloom removal, so this step
does the same: a sample stays only if it has >= MIN_READS non-bloom reads. (Those samples could
not be rarefied to 1,250 in the diversity step anyway; dropping them here, with a report, is
better than losing them silently inside a QIIME 2 command.)

Both tables are cut together, so they stay aligned: the feature table loses the shallow samples,
and the metadata table loses the same rows. The metadata gains four technical columns from
step 16 - reads before and after bloom removal, bloom reads, and the bloom percentage - so the
shipping-bloom burden is available as a covariate in every later analysis.

Inputs   ../../metadata/2026-12-09-16-remove-bloom-sequences/feature_table_cohort_noblooms.biom
         ../../metadata/2026-12-09-16-remove-bloom-sequences/bloom_reads_per_sample.csv
         ../../metadata/2026-12-13-14.2-nova-all-protocols/agp_metadata_cohort_nova.tsv.gz
Outputs  ../../metadata/<step>/feature_table_cohort_depth.biom       ASV x sample, samples with >= MIN_READS non-bloom reads
         ../../metadata/<step>/agp_metadata_cohort_depth.tsv.gz      same samples; + reads_before_blooms, bloom_reads, reads_after_blooms, bloom_pct
         ../../metadata/<step>/dropped_low_depth_samples.csv         the removed samples with their read numbers
         ../../metadata/<step>/{variable_codebook.md, variable_codebook.csv, report.md}
Run      cd AGP-analysis/scp/2026-12-09-17-min-depth-after-blooms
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

sys.path.insert(0, "../lib")
try:
    from codebook.main import write_variable_codebook
except ModuleNotFoundError:
    sys.exit(f"../lib/codebook/main.py not found - run this from inside scp/{STEP}")

BIOM = "../../metadata/2026-12-09-16-remove-bloom-sequences/feature_table_cohort_noblooms.biom"
BLOOM_CSV = "../../metadata/2026-12-09-16-remove-bloom-sequences/bloom_reads_per_sample.csv"
META = "../../metadata/2026-12-13-14.2-nova-all-protocols/agp_metadata_cohort_nova.tsv.gz"
OUT_DIR = f"../../metadata/{STEP}"

MIN_READS = 1250      # McDonald et al. 2018 minimum, now counted on non-bloom reads
NEW_COLUMNS = ["reads_before_blooms", "bloom_reads", "reads_after_blooms", "bloom_pct"]


def check_inputs():
    """Stop early, with a plain message, if an input file is missing."""
    for path, produced_by in [(BIOM, 16), (BLOOM_CSV, 16), (META, 14)]:
        if not os.path.exists(path):
            sys.exit(f"{path} not found - run step {produced_by} first, and run this from scp/{STEP}")


def read_text_table(path):
    """Read a gzipped TSV written by an earlier step, every column as text ("" = missing)."""
    with gzip.open(path, "rt") as fh:
        return pd.read_csv(fh, sep="\t", dtype=str, na_filter=False, quoting=csv.QUOTE_NONE, low_memory=False)


def pct(part, whole):
    """part as a percentage of whole; 0.0 when whole is 0."""
    return 0.0 if whole == 0 else 100.0 * part / whole


def med(values, fmt):
    """Median of a Series formatted with `fmt`, or 'n/a' when the Series is empty."""
    return "n/a" if len(values) == 0 else fmt.format(float(np.median(values)))


def share_table(meta, keep, column, label):
    """Markdown rows comparing the distribution of `column` between dropped and kept samples."""
    dropped = meta.loc[~keep, column].replace("", "(blank)").value_counts()
    kept = meta.loc[keep, column].replace("", "(blank)").value_counts()
    levels = sorted(set(dropped.index) | set(kept.index), key=lambda v: (-kept.get(v, 0), v))[:12]
    rows = [f"| {label} | dropped ({int((~keep).sum()):,}) | kept ({int(keep.sum()):,}) |", "|---|---|---|"]
    for v in levels:
        rows.append(f"| {v} | {dropped.get(v, 0):,} ({pct(dropped.get(v, 0), (~keep).sum()):.1f}%) | "
                    f"{kept.get(v, 0):,} ({pct(kept.get(v, 0), keep.sum()):.1f}%) |")
    return rows


def main():
    """Apply the depth rule to the bloom-free table and align the metadata with it.

    Steps
    1. Read the bloom-free feature table (step 16), its per-sample read accounting, and the
       cohort metadata (step 14); check the three agree on the sample set.
    2. Attach the four read columns to the metadata, as text like every other column.
    3. Keep samples with reads_after_blooms >= MIN_READS; drop the same samples from the
       feature table and remove ASVs that are left without reads.
    4. Write both tables, the list of dropped samples, the codebook (counts for the kept
       samples, FFQ respondents as the subset column), and report.md with the flow, the depth
       distribution after filtering, and how the dropped samples compare with the kept ones on
       collection year, season, bloom share and FFQ status.
    """
    check_inputs()
    os.makedirs(OUT_DIR, exist_ok=True)

    # 1. inputs and consistency
    table = load_table(BIOM)
    blooms = pd.read_csv(BLOOM_CSV, dtype={"sample_name": str})
    meta = read_text_table(META)
    biom_ids, bloom_ids, meta_ids = set(table.ids()), set(blooms["sample_name"]), set(meta["sample_name"])
    if not (biom_ids == bloom_ids == meta_ids):
        sys.exit(f"sample sets differ: biom {len(biom_ids):,}, bloom csv {len(bloom_ids):,}, metadata {len(meta_ids):,} "
                 "- steps 14-16 are out of sync")
    actual_after = pd.Series(table.sum(axis="sample"), index=table.ids())
    recorded_after = blooms.set_index("sample_name")["reads_after"]
    if not np.allclose(actual_after.reindex(recorded_after.index).values, recorded_after.values):
        sys.exit("reads_after in bloom_reads_per_sample.csv do not match the step-16 BIOM column sums")

    # 2. read columns into the metadata
    b = blooms.set_index("sample_name")
    meta["reads_before_blooms"] = meta["sample_name"].map(b["reads_before"]).astype(int).astype(str)
    meta["bloom_reads"] = meta["sample_name"].map(b["bloom_reads"]).astype(int).astype(str)
    meta["reads_after_blooms"] = meta["sample_name"].map(b["reads_after"]).astype(int).astype(str)
    meta["bloom_pct"] = meta["sample_name"].map(b["bloom_pct"]).round(2).astype(str)

    # 3. the depth rule on non-bloom reads
    after = meta["reads_after_blooms"].astype(int)
    keep = after >= MIN_READS
    kept_ids = set(meta.loc[keep, "sample_name"])
    out_table = table.filter(lambda v, i, m: i in kept_ids, axis="sample", inplace=False)
    n_asvs_before = len(out_table.ids(axis="observation"))
    out_table.remove_empty(axis="observation", inplace=True)
    kept_meta = meta.loc[keep].reset_index(drop=True)
    dropped = meta.loc[~keep, ["sample_name", "host_subject_id", "collection_year", "collection_season", "has_ffq"] + NEW_COLUMNS]

    # 4. outputs
    with biom_open(os.path.join(OUT_DIR, "feature_table_cohort_depth.biom"), "w") as fh:
        out_table.to_hdf5(fh, f"AGP-analysis {STEP}")
    meta_out = os.path.join(OUT_DIR, "agp_metadata_cohort_depth.tsv.gz")
    with gzip.open(meta_out, "wt", newline="") as fh:
        kept_meta.to_csv(fh, sep="\t", index=False)
    dropped.to_csv(os.path.join(OUT_DIR, "dropped_low_depth_samples.csv"), index=False)
    ffq = kept_meta["has_ffq"].str.lower().eq("true")
    n_populated, n_empty = write_variable_codebook(
        kept_meta, os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
        title="AGP metadata codebook - adult cohort after bloom removal and depth >= 1,250 non-bloom reads",
        subset=ffq, subset_label="FFQ respondents")

    depth_kept = after[keep]
    q = np.percentile(depth_kept, [0, 10, 50, 90, 100])
    bloom_pct_all = meta["bloom_pct"].astype(float)
    lines = [
        f"# Step {STEP.split('-')[3]} - minimum depth re-applied after bloom removal",
        "",
        f"Rule: keep samples with >= {MIN_READS:,} reads after the step-16 bloom removal (step 7 applied the same "
        "threshold before blooms were removed).",
        "",
        "| | samples | participants | ASVs | reads |",
        "|---|---|---|---|---|",
        f"| step-16 table | {len(meta):,} | {meta['host_subject_id'].nunique():,} | {len(table.ids(axis='observation')):,} | {int(after.sum()):,} |",
        f"| dropped: < {MIN_READS:,} non-bloom reads | {int((~keep).sum()):,} | {dropped['host_subject_id'].nunique():,} | | {int(after[~keep].sum()):,} |",
        f"| kept | {int(keep.sum()):,} | {kept_meta['host_subject_id'].nunique():,} | {len(out_table.ids(axis='observation')):,} | {int(depth_kept.sum()):,} |",
        "",
        f"ASVs left without reads once the shallow samples are gone: {n_asvs_before - len(out_table.ids(axis='observation')):,}. "
        f"FFQ respondents: {int(meta['has_ffq'].str.lower().eq('true').sum()):,} before, {int(ffq.sum()):,} after.",
        "",
        "## Non-bloom read depth of the kept samples",
        "| min | p10 | median | p90 | max |",
        "|---|---|---|---|---|",
        "| " + " | ".join(f"{v:,.0f}" for v in q) + " |",
        "",
        "## Who is dropped",
        "",
        f"Dropped samples had a median {med(bloom_pct_all[~keep], '{:.1f}')}% bloom reads (kept: {med(bloom_pct_all[keep], '{:.1f}')}%) "
        f"and a median {med(meta.loc[~keep, 'reads_before_blooms'].astype(int), '{:,.0f}')} reads before removal "
        f"(kept: {med(meta.loc[keep, 'reads_before_blooms'].astype(int), '{:,.0f}')}).",
        "",
    ] + share_table(meta, keep, "collection_year", "collection year") + [""] \
      + share_table(meta, keep, "collection_season", "season") + [""] \
      + share_table(meta, keep, "has_ffq", "has FFQ") + [
        "",
        "## New metadata columns",
        "| column | meaning |",
        "|---|---|",
        "| `reads_before_blooms` | reads in the step-15 cohort table (equals step 7's `reads` for the kept preparation) |",
        "| `bloom_reads` | reads removed by step 16 |",
        "| `reads_after_blooms` | reads remaining; the quantity this step's rule is applied to |",
        "| `bloom_pct` | 100 x bloom_reads / reads_before_blooms - the shipping-bloom burden, a technical covariate |",
        "",
        f"- variables with data: {n_populated}; empty: {n_empty}",
        "",
        "## Outputs",
    ] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
         ["feature_table_cohort_depth.biom", "agp_metadata_cohort_depth.tsv.gz", "dropped_low_depth_samples.csv",
          "variable_codebook.md", "variable_codebook.csv"]]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")

    print(f"kept={int(keep.sum())} dropped={int((~keep).sum())} participants={kept_meta['host_subject_id'].nunique()} "
          f"ffq={int(ffq.sum())} asvs={len(out_table.ids(axis='observation'))} median_depth={q[2]:,.0f} -> {meta_out}")


if __name__ == "__main__":
    main()
