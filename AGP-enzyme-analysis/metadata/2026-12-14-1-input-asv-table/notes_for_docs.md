# notes for the docs - step 1 (2026-12-14-1-input-asv-table)

## README step row

| `2026-12-14-1-input-asv-table` | keep ASVs with >= 2 reads summed over the cohort (the filter of `enzyme/agp/run_min2`); no sample removed; `seqs.fna` with id = sequence = ASV id | `AGP-analysis/metadata/2026-12-09-17-min-depth-after-blooms/feature_table_cohort_depth.biom` (431,250 ASVs x 9,127 samples) | `table.biom` (306,815 ASVs x 9,127 samples; 99.923 % of reads; per-sample median 99.93 %, min 97.37 %), `seqs.fna`, `asv_filter_summary.csv` |

## README decision rows

| date | decision | reason |
|---|---|---|
| 2026-12-14 | ASV filter >= 2 reads over the cohort before PICRUSt2 (step 1): 124,435 singletons removed, 0.077 % of reads | singletons carry no abundance worth predicting genes for and each ASV costs a placement and a hidden-state prediction; 43 samples lose 1-2.6 % of their reads, none more; the same filter as run_min2 keeps the cross-check comparable |

## METHODS paragraph

**Input table for functional inference (step 1).** The bloom-filtered ASV table of the analysis cohort (step 17 of AGP-analysis: 431,250 ASVs x 9,127 samples, 160,573,933 reads) was restricted to ASVs with at least two reads summed over the cohort, which removed 124,435 singleton ASVs and 0.077 % of reads (306,815 ASVs retained; per-sample fraction of reads retained median 0.9993, minimum 0.9737; the smallest sample keeps 1,223 reads). No sample was removed. The ASV identifiers of the Deblur table are the 150-nt sequences, which were written as `seqs.fna` with the sequence as both record id and sequence, so every PICRUSt2 output is keyed by the same identifiers as the taxonomy and microbiotype tables of AGP-analysis.
