# MD Anderson step 3 (route b) - 16S V4: Deblur 150 nt and Greengenes2 2024.09 genus table

Environment: QIIME 2 2024.10.1, q2-deblur 2024.10.0, q2-greengenes2 2024.1 (/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10). Reference `2024.09.taxonomy.asv.nwk.qza` sha256 `32cac5f915991c6a...` (the file of AGP-analysis step 18). Commands in `commands.sh`.

Rule: forward reads only (as Qiita for the AGP); `quality-filter q-score` defaults; `deblur denoise-16S` trim 150, min-reads 0, min-size 2; `greengenes2 filter-features` + `taxonomy-from-table` against the taxonomy tree (AGP step 18); `taxa collapse` level 6. Feature ids are the ASV sequences (`--p-no-hashed-feature-ids`; with hashed ids the GG2 filter keeps nothing - see `tip_diagnosis.txt`). No primer trimming: the 515F primer begins at most 0.00% of reads in any sample (`primer_check.csv`).

Runs: 439 16S runs -> 481 samples: 438 PRJNA770295 runs (one BioSample each) + 43 samples demultiplexed from ERR2162225 by read-header alias (2,450,118 of 2,450,118 reads labelled; 0 unlabelled). 24 of the 43 aliases match a PRJEB22893 WGS sample_alias (2018 16S-WGS pairs): Wargo.109865, Wargo.115690, Wargo.116774, Wargo.118369, Wargo.120662, Wargo.121296, Wargo.121585, Wargo.121891, Wargo.122724, Wargo.123009, Wargo.123197, Wargo.124418, Wargo.126802, Wargo.130510, Wargo.130511, Wargo.131051, Wargo.131300, Wargo.131512, Wargo.131541, Wargo.132265, Wargo.132266, Wargo.132268, Wargo.132538, Wargo.133270.

| project | samples | reads in (median) | Deblur reads (median) | GG2 reads (median) | below 1,250 GG2 reads |
|---|---|---|---|---|---|
| PRJEB22894 | 43 | 63,248 | 39,164 | 39,107 | 0 |
| PRJNA770295 | 438 | 36,580 | 23,678 | 23,597 | 0 |

| | samples | ASVs | reads |
|---|---|---|---|
| Deblur table | 481 | 27,495 | 13,172,518 |
| ASVs that are Greengenes2 tips | 481 | 15,244 (55.4%) | 13,140,710 (99.76%) |
| removed (not in Greengenes2) | | 12,251 | 31,808 |

## GG2-retained share of Deblur reads per sample (%)
| min | p10 | median | p90 | max |
|---|---|---|---|---|
| 97.4 | 99.5 | 99.8 | 100.0 | 100.0 |

Samples with no Deblur reads: 0; samples below 1,250 GG2 reads: 0 (counted, not removed; the depth rule is the projection step's decision).
Genus-level resolution: 98.4% of GG2 reads in ASVs with a genus name. Genus table: 791 genus-level features (661 named; unnamed `g__` features carry 1.55% of reads).

## Twenty most abundant genera (% of reads)
| genus | % reads |
|---|---|
| g__Phocaeicola_A | 19.69 |
| g__Bacteroides_H_857956 | 19.01 |
| g__Faecalibacterium | 5.73 |
| g__Prevotella | 5.18 |
| g__Parabacteroides_B_862066 | 4.84 |
| g__Alistipes_A_871400 | 4.01 |
| g__Akkermansia | 3.22 |
| g__Blautia_A_141781 | 1.77 |
| g__Escherichia | 1.71 |
| g__Gemmiger_A_73129 | 1.19 |
| g__Agathobacter_164117 | 1.18 |
| g__Klebsiella_724518 | 1.14 |
| g__Parasutterella_564865 | 0.89 |
| g__Roseburia_A_166204 | 0.88 |
| g__Enterocloster | 0.82 |
| g__Ruminiclostridium_E | 0.75 |
| g__Lachnospira | 0.71 |
| g__Lawsonibacter | 0.71 |
| g__Phascolarctobacterium_A_40086 | 0.69 |
| g__Ruminococcus_E | 0.69 |

## Outputs
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-3b-16s-deblur-gg2/sample_table.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-3b-16s-deblur-gg2/demux_ERR2162225_counts.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-3b-16s-deblur-gg2/primer_check.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-3b-16s-deblur-gg2/feature_table_deblur.biom
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-3b-16s-deblur-gg2/rep_seqs_deblur.fasta
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-3b-16s-deblur-gg2/deblur_stats.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-3b-16s-deblur-gg2/feature_table_gg2.biom
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-3b-16s-deblur-gg2/taxonomy_gg2.tsv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-3b-16s-deblur-gg2/genus_gg2.biom
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-3b-16s-deblur-gg2/genus_gg2.tsv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-3b-16s-deblur-gg2/sample_read_depth.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-3b-16s-deblur-gg2/asvs_not_in_gg2.csv.gz
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-3b-16s-deblur-gg2/commands.sh
