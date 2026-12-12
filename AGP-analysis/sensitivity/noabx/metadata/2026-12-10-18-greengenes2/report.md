# Step 18 - Greengenes2 2024.09: filter to tree tips and taxonomy

Environment: QIIME 2 2024.10.1, q2-greengenes2 2024.1, Python 3.10.14 (/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10). Reference `2024.09.taxonomy.asv.nwk.qza` sha256 `32cac5f915991c6a...`, `2024.09.phylogeny.asv.nwk.qza` sha256 `04ce6beb84d10320...`. Commands in `commands.sh`.

| | samples | ASVs | reads |
|---|---|---|---|
| step-17 table | 12,238 | 546,730 | 217,776,501 |
| ASVs that are Greengenes2 tips | 12,238 | 536,384 (98.1%) | 217,742,239 (99.98%) |
| removed (not in Greengenes2) | | 10,346 | 34,262 |

ASVs kept that are also tips of the phylogeny file: 536,384 of 536,384 (all - step 19 can use the phylogeny directly).

## Reads retained per sample (%)
| min | p10 | median | p90 | max |
|---|---|---|---|---|
| 93.3 | 100.0 | 100.0 | 100.0 | 100.0 |

Samples that lose every read: 0; samples below 1,250 reads after the filter: 0 (counted, not removed; the rarefaction depth decision is step 19's).

## Removed ASVs by prevalence
| in N samples | ASVs removed | reads removed |
|---|---|---|
| 1 | 10,255 | 31,464 |
| 2-9 | 88 | 2,641 |
| 10-99 | 3 | 157 |
| >= 100 | 0 | 0 |

Most abundant removed ASVs (first 60 nt): `TACGAAGGGTGCAAGCGTTGTTCGGAATTACTGGGTGTAAAGGGCGTGTAGGCGGACAAG` (2,254 reads, 1 samples); `TACGTAGGGAGCAAGCGTTGTCCGGAATTACTGGGTGTAAAGGGAGTGTAGGCGGGATGG` (1,265 reads, 1 samples); `TACGGAGGATGCGAGCGTTATCCGGATTTATTGGGTTTAAAGGGTGCGTAGGCGGGCTGG` (1,139 reads, 1 samples); `TACGGAGGATGCGAGCGTTATCCGGATTTATTGGGTTTAAAGGGTGCGCAGGCGGAAAGT` (786 reads, 1 samples); `TACGGAGGATGCGAGCGTTATCCGGATTTATTGGGTTTAAAGGGTGCGTAGGCCGGCTGT` (665 reads, 1 samples)

## Taxonomic resolution of the kept ASVs
| rank named | ASVs | % of ASVs | % of reads |
|---|---|---|---|
| phylum | 536,109 | 99.9 | 100.0 |
| class | 534,959 | 99.7 | 100.0 |
| order | 529,470 | 98.7 | 100.0 |
| family | 516,376 | 96.3 | 99.9 |
| genus | 431,597 | 80.5 | 97.6 |
| species | 318,447 | 59.4 | 91.4 |

## Phyla (% of reads)
| phylum | % reads |
|---|---|
| p__Bacillota_A_368345 | 43.38 |
| p__Bacteroidota | 41.22 |
| p__Pseudomonadota | 4.91 |
| p__Bacillota_I | 3.41 |
| p__Verrucomicrobiota | 2.18 |
| p__Bacillota_C | 2.09 |
| p__Actinomycetota | 1.67 |
| p__Cyanobacteriota | 0.50 |
| p__Desulfobacterota_G_459543 | 0.32 |
| p__Fusobacteriota | 0.14 |

## Twenty most abundant genera (% of reads)
| genus | % reads |
|---|---|
| g__Phocaeicola_A | 13.38 |
| g__Bacteroides_H_857956 | 12.32 |
| g__Faecalibacterium | 7.48 |
| g__Prevotella | 7.16 |
| g__Agathobacter_164117 | 2.98 |
| g__Alistipes_A_871400 | 2.85 |
| g__Blautia_A_141781 | 2.78 |
| g__ | 2.42 |
| g__Parabacteroides_B_862066 | 2.16 |
| g__Akkermansia | 2.10 |
| g__Gemmiger_A_73129 | 1.79 |
| g__Lachnospira | 1.45 |
| g__Vescimonas | 1.19 |
| g__Ruminococcus_E | 1.17 |
| g__SFMI01 | 1.08 |
| g__Bifidobacterium_388775 | 0.97 |
| g__Dialister_37762 | 0.94 |
| g__Faecousia | 0.90 |
| g__Roseburia_A_166204 | 0.86 |
| g__Hominicoprocola | 0.82 |

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-10-18-greengenes2/table.qza
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-10-18-greengenes2/table_gg2.qza
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-10-18-greengenes2/taxonomy_gg2.qza
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-10-18-greengenes2/feature_table_cohort_gg2.biom
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-10-18-greengenes2/taxonomy_gg2.tsv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-10-18-greengenes2/sample_read_depth_gg2.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-10-18-greengenes2/asvs_not_in_gg2.csv.gz
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-10-18-greengenes2/commands.sh
