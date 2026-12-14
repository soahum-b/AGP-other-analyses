# MD Anderson step 3 (route a) - Greengenes2 taxonomy and genus table of the WGS runs

Reference: `2024.09.taxonomy.asv.nwk.qza` (sha256 `32cac5f915991c6a...`, the file of AGP-analysis step 18); proxies from `wol2gg.tsv`. Same procedure as UPMC-adjuvant step 4. Commands in `commands_gg2.sh`.

| genomes in the OGU table | n | reads | % reads |
|---|---|---|---|
| tips of the GG2 2024.09 tree | 11,588 | 2,560,889,008 | 70.42 |
| relabelled to a GG2 proxy genome | 1,235 | 524,577,361 | 14.42 |
| no tip and no proxy - dropped | 1,645 | 551,342,405 | 15.16 |

Runs: 192; GG2-assigned fraction of Woltka reads per run: median 87.64%, min 56.47%.
Genus table: 6,316 genus-level features (6,109 with a genus name; unnamed `g__` features carry 0.06% of reads).

## Twenty most abundant genera (% of reads)
| genus | % reads |
|---|---|
| g__Bacteroides_H_857956 | 29.96 |
| g__Phocaeicola_A | 16.63 |
| g__Alistipes_A_871400 | 4.79 |
| g__Prevotella | 4.24 |
| g__Parabacteroides_B_862066 | 4.11 |
| g__Escherichia | 1.67 |
| g__Akkermansia | 1.59 |
| g__Klebsiella_724518 | 1.45 |
| g__Agathobacter_164117 | 1.44 |
| g__Odoribacter_865974 | 1.44 |
| g__Enterocloster | 1.27 |
| g__Blautia_A_141781 | 1.16 |
| g__Faecalibacterium | 1.16 |
| g__Roseburia_A_166204 | 1.01 |
| g__Gemmiger_A_73129 | 0.93 |
| g__Ruminiclostridium_E | 0.82 |
| g__Barnesiella_B | 0.80 |
| g__Eisenbergiella | 0.77 |
| g__Phascolarctobacterium_A_40086 | 0.65 |
| g__Lawsonibacter | 0.62 |

## Outputs
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-3-wol2-alignment/ogu_gg2labels.biom
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-3-wol2-alignment/taxonomy_gg2.tsv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-3-wol2-alignment/genus_gg2.biom
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-3-wol2-alignment/genus_gg2.tsv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-3-wol2-alignment/sample_gg2_assignment.csv
