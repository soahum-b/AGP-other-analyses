# MD Anderson step 4 - Greengenes2 genus tables per assay

`genus_gg2_16s.tsv` (step 3b): 791 genera x 481 samples, 13,140,710 reads. `genus_gg2_wgs.tsv` (step 3, gg2_genus.py): 6,316 genera x 192 runs, 3,085,466,369 reads. `genus_gg2.tsv` in this folder = the 16S table (the assay of the AGP reference). The two assays are never pooled into one table.

Project-style trees for the cohort-comparison glob (symlinks, see each tree's README.md):

- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-16S-analysis/metadata/2026-12-13-4-greengenes2-genus/genus_gg2.tsv -> genus_gg2_16s.tsv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-WGS-analysis/metadata/2026-12-13-4-greengenes2-genus/genus_gg2.tsv -> genus_gg2_wgs.tsv

## Genus namespace overlap

Genera in both tables: 678; 16S only: 113 (carrying 1.40% of mean 16S relative abundance); WGS only: 5,638 (carrying 1.75% of mean WGS relative abundance). `genus_overlap.csv` lists every genus with its mean relative abundance per assay.

## Same-stool pairs (calibration set) - Spearman correlation of genus relative abundances over the shared genera present in either profile

| pair set | pairs | rho median | IQR | min | max |
|---|---|---|---|---|---|
| PRJNA770295 BioSamples with both assays | 167 | 0.484 | 0.449-0.512 | 0.167 | 0.568 |
| 2018 alias pairs (Wargo.<n> 16S vs <n> WGS) | 24 | 0.469 | 0.438-0.500 | 0.379 | 0.572 |

This is a first descriptive check only; the per-type agreement between the assays is the cohort-comparison steps' job.

## Outputs
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-4-greengenes2-genus/genus_gg2_16s.tsv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-4-greengenes2-genus/genus_gg2_wgs.tsv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-4-greengenes2-genus/genus_gg2.tsv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-4-greengenes2-genus/sample_assay.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-4-greengenes2-genus/genus_overlap.csv
/ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-16S-analysis/metadata/2026-12-13-4-greengenes2-genus/genus_gg2.tsv
/ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-WGS-analysis/metadata/2026-12-13-4-greengenes2-genus/genus_gg2.tsv
