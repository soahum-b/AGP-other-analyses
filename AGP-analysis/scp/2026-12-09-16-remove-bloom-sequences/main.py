#!/usr/bin/env python3
"""
Step 16: remove the room-temperature bloom sequences (Amir et al. 2017) from the cohort table.

American Gut samples are mailed at room temperature; Amir et al. 2017 (mSystems 2:e00199-16)
identified 20 16S V4 sequence variants (mostly Enterobacteriaceae and Pseudomonas) that grow in
the tube during shipping, ranked by their fold change under storage, and recommended removing
the top 10 of them from the American Gut cohort; McDonald et al. 2018 removed "previously
recognized bloom sequences" from every sample before analysis (median 7.9% of reads per sample).
This step applies the same rule to the cohort feature table from step 15: each bloom sequence
is trimmed to the table's sequence length, and every ASV whose sequence equals a trimmed bloom
sequence is dropped from every sample. Which set is removed is one constant, BLOOM_SET
("top10" = Amir et al.'s recommendation, the default; "all20" = every candidate); the report
always shows the reads of all 20 candidates, so the consequence of the choice is visible either
way. Nothing else changes: no sample is removed here, even if its read depth falls below 1,250
after the blooms are gone; those samples are counted and listed so the next decision (whether
to re-apply the depth rule) is taken on its own, in its own step.

Inputs   ../../metadata/2026-12-09-15-cohort-feature-table/feature_table_cohort.biom
         ../reference/blooms/newbloom.all.fna          the 20 candidate bloom sequences, ranked (see ../reference/blooms/README.md)
         ../reference/blooms/newbloom.10.fna           the top 10 of them (Amir et al.'s recommendation for AGP)
         ../reference/blooms/bloom_taxa.txt            their taxonomy, for the report
Outputs  ../../metadata/<step>/feature_table_cohort_noblooms.biom
         ../../metadata/<step>/bloom_reads_per_sample.csv   sample_name, reads_before, bloom_reads, reads_after, bloom_pct, below_1250_after
         ../../metadata/<step>/bloom_asv_summary.csv        rank, bloom_id, removed, in_table, reads, n_samples, taxonomy (all 20)
         ../../metadata/<step>/<bloom fasta>                 copy of the key actually removed
         ../../metadata/<step>/report.md
Run      cd AGP-analysis/scp/2026-12-09-16-remove-bloom-sequences
         /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py     (needs the biom package)
"""

import os
import shutil
import sys

import numpy as np
import pandas as pd
from biom import load_table
from biom.util import biom_open

STEP = os.path.basename(os.getcwd())
INPUT = "../../metadata/2026-12-09-15-cohort-feature-table/feature_table_cohort.biom"
BLOOM_ALL = "../reference/blooms/newbloom.all.fna"      # all 20 candidates, in the paper's rank order
BLOOM_TOP10 = "../reference/blooms/newbloom.10.fna"     # the first 10 of the same list
BLOOM_TAXA = "../reference/blooms/bloom_taxa.txt"
OUT_DIR = f"../../metadata/{STEP}"

BLOOM_SET = "top10"   # "top10" (Amir et al. 2017's recommendation for American Gut) or "all20"
MIN_READS = 1250      # the step-7 threshold; only counted here, not applied


def check_inputs():
    """Stop early, with a plain message, if an input file is missing."""
    for path, what in [(INPUT, "run step 15 first"), (BLOOM_ALL, "scp/reference/blooms is missing"),
                       (BLOOM_TOP10, "scp/reference/blooms is missing"), (BLOOM_TAXA, "scp/reference/blooms is missing")]:
        if not os.path.exists(path):
            sys.exit(f"{path} not found - {what}, and run this from scp/{STEP}")
    if BLOOM_SET not in ("top10", "all20"):
        sys.exit(f"BLOOM_SET must be 'top10' or 'all20', not {BLOOM_SET!r}")


def read_fasta(path):
    """Return a list of (header, sequence) from a FASTA file; sequences upper-case, one string each."""
    records, header, parts = [], None, []
    with open(path) as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            if line.startswith(">"):
                if header is not None:
                    records.append((header, "".join(parts).upper()))
                header, parts = line[1:].split()[0], []
            else:
                parts.append(line)
    if header is not None:
        records.append((header, "".join(parts).upper()))
    return records


def main():
    """Remove bloom ASVs from the cohort feature table.

    Steps
    1. Load the cohort table (step 15), the 20 candidate bloom sequences with their taxonomy,
       and the set to remove (BLOOM_SET); check that the top-10 file is the head of the 20.
    2. Trim the bloom sequences to the shortest ASV length in the table (the bloom-analyses
       rule; 150 nt here, so the trim is a no-op), and check no bloom is shorter than that.
    3. Find the ASVs whose sequence equals a trimmed bloom sequence (exact match) and record,
       for each of the 20, whether it is in the table, whether it is removed, its reads and
       the number of samples carrying it.
    4. Per sample: reads before, bloom reads, reads after, bloom percentage, and whether the
       sample would now fall below MIN_READS.
    5. Drop the bloom ASVs, write the table, the two summary tables, a copy of the key and
       report.md (reads removed, samples affected, distribution of the bloom share, samples
       that fall below the depth threshold, the per-bloom table).
    """
    check_inputs()
    os.makedirs(OUT_DIR, exist_ok=True)

    # 1. inputs
    table = load_table(INPUT)
    blooms = read_fasta(BLOOM_ALL)
    top10 = read_fasta(BLOOM_TOP10)
    if [s for _, s in top10] != [s for _, s in blooms[:len(top10)]]:
        sys.exit("newbloom.10.fna is not the first 10 records of newbloom.all.fna - reference files out of sync")
    bloom_fasta = BLOOM_TOP10 if BLOOM_SET == "top10" else BLOOM_ALL
    n_remove = len(top10) if BLOOM_SET == "top10" else len(blooms)
    taxa = pd.read_csv(BLOOM_TAXA, sep="\t", dtype=str).rename(columns=lambda c: c.strip())
    taxonomy = dict(zip(taxa["sOTU ID"], taxa["Taxonomy"]))
    asv_ids = table.ids(axis="observation")
    sample_ids = table.ids()

    # 2. trim to the table's sequence length
    table_len = min(len(a) for a in asv_ids)
    short = [h for h, s in blooms if len(s) < table_len]
    if short:
        sys.exit(f"{len(short)} bloom sequences are shorter than the table's {table_len} nt: {short}")
    trimmed = [(h, s[:table_len]) for h, s in blooms]

    # 3. exact matches
    asv_set = set(asv_ids)
    candidate_asvs = {s for _, s in trimmed if s in asv_set}                 # any of the 20
    bloom_asvs = {s for _, s in trimmed[:n_remove] if s in asv_set}          # the ones removed
    reads_before = table.sum(axis="sample")
    cand_table = table.filter(lambda v, i, m: i in candidate_asvs, axis="observation", inplace=False)
    per_bloom_reads = dict(zip(cand_table.ids(axis="observation"), cand_table.sum(axis="observation"))) if candidate_asvs else {}
    per_bloom_prev = dict(zip(cand_table.ids(axis="observation"),
                              cand_table.pa(inplace=False).sum(axis="observation"))) if candidate_asvs else {}
    bloom_table = cand_table.filter(lambda v, i, m: i in bloom_asvs, axis="observation", inplace=False)
    bloom_reads = bloom_table.sum(axis="sample") if bloom_asvs else np.zeros(len(sample_ids))
    bloom_summary = pd.DataFrame({
        "rank": range(1, len(trimmed) + 1),
        "bloom_id": [h for h, _ in trimmed],
        "removed": [i < n_remove for i in range(len(trimmed))],
        "in_table": [s in asv_set for _, s in trimmed],
        "reads": [int(per_bloom_reads.get(s, 0)) for _, s in trimmed],
        "n_samples": [int(per_bloom_prev.get(s, 0)) for _, s in trimmed],
        "taxonomy": [taxonomy.get(h, "") for h, _ in trimmed],
        "sequence": [s for _, s in trimmed],
    })

    # 4. per-sample accounting
    reads_after = reads_before - bloom_reads
    per_sample = pd.DataFrame({
        "sample_name": sample_ids,
        "reads_before": reads_before.astype(int),
        "bloom_reads": bloom_reads.astype(int),
        "reads_after": reads_after.astype(int),
        "bloom_pct": np.round(100.0 * bloom_reads / reads_before, 3),
        "below_1250_after": reads_after < MIN_READS,
    })

    # 5. remove and write
    clean = table.filter(lambda v, i, m: i not in bloom_asvs, axis="observation", inplace=False)
    biom_out = os.path.join(OUT_DIR, "feature_table_cohort_noblooms.biom")
    with biom_open(biom_out, "w") as fh:
        clean.to_hdf5(fh, f"AGP-analysis {STEP}")
    per_sample.to_csv(os.path.join(OUT_DIR, "bloom_reads_per_sample.csv"), index=False)
    bloom_summary.to_csv(os.path.join(OUT_DIR, "bloom_asv_summary.csv"), index=False)
    shutil.copy(bloom_fasta, os.path.join(OUT_DIR, os.path.basename(bloom_fasta)))

    total_before, total_bloom = reads_before.sum(), bloom_reads.sum()
    total_cand = cand_table.sum() if candidate_asvs else 0.0
    affected = int((bloom_reads > 0).sum())
    pct = per_sample["bloom_pct"]
    q = np.percentile(pct, [50, 75, 90, 95, 99, 100])
    n_below = int(per_sample["below_1250_after"].sum())
    lines = [
        f"# Step {STEP.split('-')[3]} - bloom sequences removed",
        "",
        f"Rule: BLOOM_SET = `{BLOOM_SET}` - the {n_remove} bloom sequences of `{os.path.basename(bloom_fasta)}` are trimmed to the "
        f"table's sequence length ({table_len} nt) and every ASV equal to one of them is dropped (exact match). "
        "Reference: `scp/reference/blooms/README.md`.",
        "",
        "| | ASVs | reads |",
        "|---|---|---|",
        f"| cohort table (step 15) | {len(asv_ids):,} | {total_before:,.0f} |",
        f"| bloom ASVs removed (found in the table) | {len(bloom_asvs):,} of {n_remove} | {total_bloom:,.0f} ({100 * total_bloom / total_before:.2f}% of reads) |",
        f"| all 20 candidates present in the table (for comparison) | {len(candidate_asvs):,} of {len(blooms)} | {total_cand:,.0f} ({100 * total_cand / total_before:.2f}% of reads) |",
        f"| after removal | {len(clean.ids(axis='observation')):,} | {total_before - total_bloom:,.0f} |",
        "",
        f"Samples: {len(sample_ids):,}; with at least one bloom read: {affected:,} ({100 * affected / len(sample_ids):.1f}%).",
        "",
        "## Bloom reads as % of a sample's reads",
        "| median | p75 | p90 | p95 | p99 | max |",
        "|---|---|---|---|---|---|",
        "| " + " | ".join(f"{v:.2f}" for v in q) + " |",
        "",
        f"Samples with more than half their reads from blooms: {int((pct > 50).sum()):,}; more than 10%: {int((pct > 10).sum()):,}.",
        "",
        f"## Samples that fall below {MIN_READS:,} reads after removal: {n_below:,}",
        "",
        "They are kept in this step's table (`below_1250_after` in bloom_reads_per_sample.csv). Whether to re-apply the "
        "depth rule is the next decision.",
        "",
        "## The 20 candidate bloom sequences in this cohort (paper's rank order)",
        "| rank | bloom | removed | in table | reads | samples | taxonomy (Greengenes 13_8) |",
        "|---|---|---|---|---|---|---|",
    ] + [f"| {r.rank} | {r.bloom_id[:8]} | {'yes' if r.removed else 'no'} | {'yes' if r.in_table else 'no'} | {r.reads:,} | {r.n_samples:,} | {r.taxonomy} |"
         for r in bloom_summary.itertuples()] + [
        "",
        "## Outputs",
    ] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
         ["feature_table_cohort_noblooms.biom", "bloom_reads_per_sample.csv", "bloom_asv_summary.csv", os.path.basename(bloom_fasta)]]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")

    print(f"samples={len(sample_ids)} set={BLOOM_SET} bloom_asvs={len(bloom_asvs)} bloom_reads={total_bloom:,.0f} "
          f"({100 * total_bloom / total_before:.2f}%) affected_samples={affected} below_{MIN_READS}_after={n_below} -> {biom_out}")


if __name__ == "__main__":
    main()
