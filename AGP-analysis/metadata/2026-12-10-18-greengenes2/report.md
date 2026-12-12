# Step 18 - Greengenes2 2024.09: filter to tree tips and taxonomy

Environment: QIIME 2 2024.10.1, q2-greengenes2 2024.1, Python 3.10.14 (/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10). Reference `2024.09.taxonomy.asv.nwk.qza` sha256 `32cac5f915991c6a...`, `2024.09.phylogeny.asv.nwk.qza` sha256 `04ce6beb84d10320...`. Commands in `commands.sh`.

| | samples | ASVs | reads |
|---|---|---|---|
| step-17 table | 9,127 | 431,250 | 160,573,933 |
| ASVs that are Greengenes2 tips | 9,127 | 424,216 (98.4%) | 160,549,198 (99.98%) |
| removed (not in Greengenes2) | | 7,034 | 24,735 |

ASVs kept that are also tips of the phylogeny file: 424,216 of 424,216 (all - step 19 can use the phylogeny directly).

## Reads retained per sample (%)
| min | p10 | median | p90 | max |
|---|---|---|---|---|
| 93.3 | 100.0 | 100.0 | 100.0 | 100.0 |

Samples that lose every read: 0; samples below 1,250 reads after the filter: 0 (counted, not removed; the rarefaction depth decision is step 19's).

## Removed ASVs by prevalence
| in N samples | ASVs removed | reads removed |
|---|---|---|
| 1 | 6,987 | 23,096 |
| 2-9 | 44 | 1,513 |
| 10-99 | 3 | 126 |
| >= 100 | 0 | 0 |

Most abundant removed ASVs (first 60 nt): `TACGAAGGGTGCAAGCGTTGTTCGGAATTACTGGGTGTAAAGGGCGTGTAGGCGGACAAG` (2,254 reads, 1 samples); `TACGGAGGATGCGAGCGTTATCCGGATTTATTGGGTTTAAAGGGTGCGTAGGCGGGCTGG` (1,139 reads, 1 samples); `TACGGAGGATGCGAGCGTTATCCGGATTTATTGGGTTTAAAGGGTGCGCAGGCGGAAAGT` (786 reads, 1 samples); `TACGGAGGATGCGAGCGTTATCCGGATTTATTGGGTTTAAAGGGTGCGTAGGCCGGCTGT` (665 reads, 1 samples); `TACGTAGGGGGCAAGCGTTATCCGGATTTACTGGGTGTAAAGGGAGCGTAGACGGCATCA` (511 reads, 3 samples)

## Taxonomic resolution of the kept ASVs
| rank named | ASVs | % of ASVs | % of reads |
|---|---|---|---|
| phylum | 424,013 | 100.0 | 100.0 |
| class | 423,125 | 99.7 | 100.0 |
| order | 418,839 | 98.7 | 100.0 |
| family | 408,714 | 96.3 | 99.9 |
| genus | 342,242 | 80.7 | 97.5 |
| species | 252,764 | 59.6 | 91.0 |

## Phyla (% of reads)
| phylum | % reads |
|---|---|
| p__Bacillota_A_368345 | 44.52 |
| p__Bacteroidota | 40.22 |
| p__Pseudomonadota | 4.87 |
| p__Bacillota_I | 3.52 |
| p__Verrucomicrobiota | 2.24 |
| p__Bacillota_C | 1.94 |
| p__Actinomycetota | 1.63 |
| p__Cyanobacteriota | 0.47 |
| p__Desulfobacterota_G_459543 | 0.32 |
| p__Fusobacteriota | 0.08 |

## Twenty most abundant genera (% of reads)
| genus | % reads |
|---|---|
| g__Phocaeicola_A | 12.84 |
| g__Bacteroides_H_857956 | 11.67 |
| g__Faecalibacterium | 7.72 |
| g__Prevotella | 7.32 |
| g__Agathobacter_164117 | 3.01 |
| g__Alistipes_A_871400 | 2.81 |
| g__Blautia_A_141781 | 2.65 |
| g__ | 2.51 |
| g__Akkermansia | 2.15 |
| g__Parabacteroides_B_862066 | 2.09 |
| g__Gemmiger_A_73129 | 1.83 |
| g__Lachnospira | 1.48 |
| g__Vescimonas | 1.30 |
| g__SFMI01 | 1.22 |
| g__Ruminococcus_E | 1.19 |
| g__Faecousia | 0.96 |
| g__Dialister_37762 | 0.95 |
| g__Bifidobacterium_388775 | 0.94 |
| g__Hominicoprocola | 0.86 |
| g__Acetatifactor | 0.85 |

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-18-greengenes2/table.qza
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-18-greengenes2/table_gg2.qza
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-18-greengenes2/taxonomy_gg2.qza
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-18-greengenes2/feature_table_cohort_gg2.biom
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-18-greengenes2/taxonomy_gg2.tsv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-18-greengenes2/sample_read_depth_gg2.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-18-greengenes2/asvs_not_in_gg2.csv.gz
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-18-greengenes2/commands.sh
