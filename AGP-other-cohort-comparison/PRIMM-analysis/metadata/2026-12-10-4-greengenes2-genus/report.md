# PRIMM step 4 - Greengenes2 taxonomy and genus table

Reference: `2024.09.taxonomy.asv.nwk.qza` (sha256 `32cac5f915991c6a...`, the file of AGP-analysis step 18); proxies from `wol2gg.tsv`. Commands in `commands.sh`.

| genomes in the OGU table | n | reads | % reads |
|---|---|---|---|
| tips of the GG2 2024.09 tree | 11,791 | 4,221,061,124 | 79.59 |
| relabelled to a GG2 proxy genome | 1,260 | 536,761,957 | 10.12 |
| no tip and no proxy - dropped | 1,737 | 545,657,653 | 10.29 |

Samples: 161; GG2-assigned fraction of Woltka reads per sample: median 90.40%, min 47.13%.
Genus table: 6,385 genus-level features (6,178 with a genus name; unnamed `g__` features carry 0.07% of reads).

## Twenty most abundant genera (% of reads)
| genus | % reads |
|---|---|
| g__Escherichia | 7.90 |
| g__Bifidobacterium_388775 | 7.34 |
| g__Bacteroides_H_857956 | 6.63 |
| g__Blautia_A_141781 | 6.62 |
| g__Collinsella | 6.13 |
| g__Gemmiger_A_73129 | 5.06 |
| g__Alistipes_A_871400 | 3.29 |
| g__Phocaeicola_A | 3.03 |
| g__Streptococcus | 2.62 |
| g__Prevotella | 2.35 |
| g__Ruminococcus_E | 2.15 |
| g__Akkermansia | 2.15 |
| g__Klebsiella_724518 | 2.06 |
| g__Agathobacter_164117 | 2.00 |
| g__Dorea_A | 1.49 |
| g__Faecalibacterium | 1.31 |
| g__Mediterraneibacter_A_155507 | 1.12 |
| g__Fusicatenibacter | 1.11 |
| g__Adlercreutzia_A_404257 | 1.09 |
| g__Parabacteroides_B_862066 | 0.94 |

## Outputs
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/PRIMM-analysis/metadata/2026-12-10-4-greengenes2-genus/ogu_gg2labels.biom
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/PRIMM-analysis/metadata/2026-12-10-4-greengenes2-genus/taxonomy_gg2.tsv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/PRIMM-analysis/metadata/2026-12-10-4-greengenes2-genus/genus_gg2.biom
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/PRIMM-analysis/metadata/2026-12-10-4-greengenes2-genus/genus_gg2.tsv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/PRIMM-analysis/metadata/2026-12-10-4-greengenes2-genus/sample_gg2_assignment.csv
