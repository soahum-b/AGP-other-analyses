# UPMC-adjuvant step 4 - Greengenes2 taxonomy and genus table

Reference: `2024.09.taxonomy.asv.nwk.qza` (sha256 `32cac5f915991c6a...`, the file of AGP-analysis step 18); proxies from `wol2gg.tsv`. Commands in `commands.sh`.

| genomes in the OGU table | n | reads | % reads |
|---|---|---|---|
| tips of the GG2 2024.09 tree | 11,653 | 4,638,197,483 | 74.42 |
| relabelled to a GG2 proxy genome | 1,246 | 840,348,694 | 13.48 |
| no tip and no proxy - dropped | 1,658 | 753,715,999 | 12.09 |

Samples: 208; GG2-assigned fraction of Woltka reads per sample: median 89.51%, min 60.55%.
Genus table: 6,338 genus-level features (6,134 with a genus name; unnamed `g__` features carry 0.06% of reads).

## Twenty most abundant genera (% of reads)
| genus | % reads |
|---|---|
| g__Bacteroides_H_857956 | 17.10 |
| g__Phocaeicola_A | 11.02 |
| g__Blautia_A_141781 | 10.64 |
| g__Agathobacter_164117 | 3.64 |
| g__Parabacteroides_B_862066 | 2.68 |
| g__Alistipes_A_871400 | 2.49 |
| g__Fusicatenibacter | 2.37 |
| g__Gemmiger_A_73129 | 1.85 |
| g__Prevotella | 1.82 |
| g__Mediterraneibacter_A_155507 | 1.76 |
| g__Collinsella | 1.61 |
| g__Ruminococcus_E | 1.52 |
| g__Bifidobacterium_388775 | 1.43 |
| g__Escherichia | 1.43 |
| g__Roseburia_A_166204 | 1.33 |
| g__Enterocloster | 1.32 |
| g__Akkermansia | 1.30 |
| g__Faecalibacterium | 1.30 |
| g__Streptococcus | 1.23 |
| g__Anaerostipes | 1.13 |

## Outputs
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-adjuvant-analysis/metadata/2026-12-13-4-greengenes2-genus/ogu_gg2labels.biom
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-adjuvant-analysis/metadata/2026-12-13-4-greengenes2-genus/taxonomy_gg2.tsv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-adjuvant-analysis/metadata/2026-12-13-4-greengenes2-genus/genus_gg2.biom
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-adjuvant-analysis/metadata/2026-12-13-4-greengenes2-genus/genus_gg2.tsv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-adjuvant-analysis/metadata/2026-12-13-4-greengenes2-genus/sample_gg2_assignment.csv
