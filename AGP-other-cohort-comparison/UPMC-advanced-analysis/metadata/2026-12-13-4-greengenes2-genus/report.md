# UPMC-advanced step 4 - Greengenes2 taxonomy and genus table

Reference: `2024.09.taxonomy.asv.nwk.qza` (sha256 `32cac5f915991c6a...`, the file of AGP-analysis step 18); proxies from `wol2gg.tsv`. Commands in `commands.sh`.

| genomes in the OGU table | n | reads | % reads |
|---|---|---|---|
| tips of the GG2 2024.09 tree | 12,085 | 9,921,482,906 | 74.87 |
| relabelled to a GG2 proxy genome | 1,406 | 1,778,164,326 | 13.42 |
| no tip and no proxy - dropped | 1,907 | 1,551,864,134 | 11.71 |

Samples: 454; GG2-assigned fraction of Woltka reads per sample: median 89.38%, min 61.68%.
Genus table: 6,475 genus-level features (6,257 with a genus name; unnamed `g__` features carry 0.07% of reads).

## Twenty most abundant genera (% of reads)
| genus | % reads |
|---|---|
| g__Bacteroides_H_857956 | 15.69 |
| g__Phocaeicola_A | 9.42 |
| g__Blautia_A_141781 | 8.77 |
| g__Alistipes_A_871400 | 3.64 |
| g__Prevotella | 2.84 |
| g__Escherichia | 2.81 |
| g__Parabacteroides_B_862066 | 2.55 |
| g__Agathobacter_164117 | 2.46 |
| g__Bifidobacterium_388775 | 2.41 |
| g__Fusicatenibacter | 1.93 |
| g__Gemmiger_A_73129 | 1.81 |
| g__Akkermansia | 1.65 |
| g__Streptococcus | 1.53 |
| g__Faecalibacterium | 1.46 |
| g__Mediterraneibacter_A_155507 | 1.43 |
| g__Ruminococcus_E | 1.37 |
| g__Collinsella | 1.36 |
| g__Roseburia_A_166204 | 1.24 |
| g__Enterocloster | 1.21 |
| g__Eisenbergiella | 1.11 |

## Outputs
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-advanced-analysis/metadata/2026-12-13-4-greengenes2-genus/ogu_gg2labels.biom
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-advanced-analysis/metadata/2026-12-13-4-greengenes2-genus/taxonomy_gg2.tsv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-advanced-analysis/metadata/2026-12-13-4-greengenes2-genus/genus_gg2.biom
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-advanced-analysis/metadata/2026-12-13-4-greengenes2-genus/genus_gg2.tsv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-advanced-analysis/metadata/2026-12-13-4-greengenes2-genus/sample_gg2_assignment.csv
