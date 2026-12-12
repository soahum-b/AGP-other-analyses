# Step 18 - Greengenes2 2024.09: filter to tree tips and taxonomy

Environment: QIIME 2 2024.10.1, q2-greengenes2 2024.1, Python 3.10.14 (/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10). Reference `2024.09.taxonomy.asv.nwk.qza` sha256 `32cac5f915991c6a...`, `2024.09.phylogeny.asv.nwk.qza` sha256 `04ce6beb84d10320...`. Commands in `commands.sh`.

| | samples | ASVs | reads |
|---|---|---|---|
| step-17 table | 15,478 | 648,698 | 268,930,534 |
| ASVs that are Greengenes2 tips | 15,478 | 637,724 (98.3%) | 268,894,655 (99.99%) |
| removed (not in Greengenes2) | | 10,974 | 35,879 |

ASVs kept that are also tips of the phylogeny file: 637,724 of 637,724 (all - step 19 can use the phylogeny directly).

## Reads retained per sample (%)
| min | p10 | median | p90 | max |
|---|---|---|---|---|
| 93.3 | 100.0 | 100.0 | 100.0 | 100.0 |

Samples that lose every read: 0; samples below 1,250 reads after the filter: 0 (counted, not removed; the rarefaction depth decision is step 19's).

## Removed ASVs by prevalence
| in N samples | ASVs removed | reads removed |
|---|---|---|
| 1 | 10,871 | 31,811 |
| 2-9 | 100 | 3,911 |
| 10-99 | 3 | 157 |
| >= 100 | 0 | 0 |

Most abundant removed ASVs (first 60 nt): `TACGAAGGGTGCAAGCGTTGTTCGGAATTACTGGGTGTAAAGGGCGTGTAGGCGGACAAG` (2,254 reads, 1 samples); `TACGTAGGGAGCAAGCGTTGTCCGGAATTACTGGGTGTAAAGGGAGTGTAGGCGGGATGG` (1,265 reads, 1 samples); `TACGGAGGATGCGAGCGTTATCCGGATTTATTGGGTTTAAAGGGTGCGTAGGCGGGCTGG` (1,139 reads, 1 samples); `TACGGAGGATGCGAGCGTTATCCGGATTTATTGGGTTTAAAGGGTGCGTAGGCCGGCTGT` (963 reads, 2 samples); `TACGGAGGATGCGAGCGTTATCCGGATTTATTGGGTTTAAAGGGTGCGCAGGCGGAAAGT` (786 reads, 1 samples)

## Taxonomic resolution of the kept ASVs
| rank named | ASVs | % of ASVs | % of reads |
|---|---|---|---|
| phylum | 637,380 | 99.9 | 100.0 |
| class | 636,004 | 99.7 | 100.0 |
| order | 629,398 | 98.7 | 100.0 |
| family | 613,659 | 96.2 | 99.9 |
| genus | 512,821 | 80.4 | 97.7 |
| species | 378,595 | 59.4 | 91.8 |

## Phyla (% of reads)
| phylum | % reads |
|---|---|
| p__Bacillota_A_368345 | 43.51 |
| p__Bacteroidota | 40.88 |
| p__Pseudomonadota | 4.74 |
| p__Bacillota_I | 3.34 |
| p__Verrucomicrobiota | 2.31 |
| p__Bacillota_C | 2.16 |
| p__Actinomycetota | 1.94 |
| p__Cyanobacteriota | 0.48 |
| p__Desulfobacterota_G_459543 | 0.31 |
| p__Fusobacteriota | 0.14 |

## Twenty most abundant genera (% of reads)
| genus | % reads |
|---|---|
| g__Phocaeicola_A | 13.44 |
| g__Bacteroides_H_857956 | 12.32 |
| g__Faecalibacterium | 7.41 |
| g__Prevotella | 6.87 |
| g__Agathobacter_164117 | 3.07 |
| g__Alistipes_A_871400 | 2.91 |
| g__Blautia_A_141781 | 2.81 |
| g__ | 2.31 |
| g__Akkermansia | 2.24 |
| g__Parabacteroides_B_862066 | 2.15 |
| g__Gemmiger_A_73129 | 1.85 |
| g__Lachnospira | 1.58 |
| g__Bifidobacterium_388775 | 1.25 |
| g__Vescimonas | 1.18 |
| g__Ruminococcus_E | 1.17 |
| g__SFMI01 | 1.03 |
| g__Dialister_37762 | 1.02 |
| g__Faecousia | 0.89 |
| g__Roseburia_A_166204 | 0.88 |
| g__Acetatifactor | 0.84 |

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-10-18-greengenes2/table.qza
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-10-18-greengenes2/table_gg2.qza
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-10-18-greengenes2/taxonomy_gg2.qza
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-10-18-greengenes2/feature_table_cohort_gg2.biom
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-10-18-greengenes2/taxonomy_gg2.tsv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-10-18-greengenes2/sample_read_depth_gg2.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-10-18-greengenes2/asvs_not_in_gg2.csv.gz
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-10-18-greengenes2/commands.sh
