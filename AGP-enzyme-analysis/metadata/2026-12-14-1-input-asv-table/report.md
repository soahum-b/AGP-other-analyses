# Step 1 - input ASV table for PICRUSt2 (2026-12-14-1-input-asv-table; AGP_COHORT = primary)

Input: `/ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-17-min-depth-after-blooms/feature_table_cohort_depth.biom` - 431,250 ASVs x 9,127 samples, 160,573,933 reads.
Rule: keep ASVs with >= 2 reads summed over the cohort (the filter of `/ix1/ddavar/AGP/enzyme/agp/run_min2`); no sample is removed.

## Totals

| quantity | before | after | retained |
|---|---|---|---|
| ASVs | 431,250 | 306,815 | 71.15 % |
| reads | 160,573,933 | 160,449,498 | 99.923 % |
| samples | 9,127 | 9,127 | 100 % |

- dropped ASVs: 124,435, all with 1-1 read(s) (see `dropped_asv_read_counts.csv`)

## Per sample

| quantity | min | 25 % | median | 75 % | max |
|---|---|---|---|---|---|
| fraction of reads retained | 0.9737 | 0.9980 | 0.9993 | 0.9997 | 1.0000 |
| reads after | 1,223 | 6,797 | 11,906 | 18,272 | 495,399 |
| ASVs after | 14 | 170 | 228 | 302 | 1,130 |

- samples with < 99 % of reads retained: 43; with < 95 %: 0
- minimum reads after the filter: 1,223 (step 17 required >= 1,250 before it)

## Outputs
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-14-1-input-asv-table/table.biom
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-14-1-input-asv-table/seqs.fna
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-14-1-input-asv-table/asv_filter_summary.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-14-1-input-asv-table/dropped_asv_read_counts.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-14-1-input-asv-table/variable_codebook.md
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-14-1-input-asv-table/variable_codebook.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-14-1-input-asv-table/commands.sh

- codebook: variables with data 8, empty 0; wall time 10 s
