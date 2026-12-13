# Step 26 - McCulloch 2022 style ordination, Phenograph clusters and discriminating genera

Samples 12,238; features: step-23 set (272 genera + other), log2(ppm + 1). tUMAP: uwot::tumap, n_neighbors 15, init spca, seed 2138. Phenograph k = 30. PERMANOVA: Bray-Curtis on log2 ppm, 999 permutations, marginal terms.

## Phenograph clusters vs microbiotypes
Phenograph found 10 clusters (modularity 0.620); sizes PG5 3,243, PG6 2,559, PG4 2,078, PG2 1,674, PG3 1,089, PG1 741, PG7 557, PG8 227, PG9 35, PG10 35.
Adjusted Rand index: Phenograph vs DMM components 0.244; Phenograph vs final microbiotypes 0.042.

| Phenograph cluster | n | neutral | UPF-high | UPF-low (% of cluster) |
|---|---|---|---|---|
| PG5 | 3,243 | 53 | 0 | 47 |
| PG6 | 2,559 | 49 | 51 | 0 |
| PG4 | 2,078 | 95 | 2 | 3 |
| PG2 | 1,674 | 96 | 3 | 1 |
| PG3 | 1,089 | 92 | 8 | 0 |
| PG1 | 741 | 97 | 2 | 2 |
| PG7 | 557 | 76 | 24 | 0 |
| PG8 | 227 | 100 | 0 | 0 |
| PG10 | 35 | 83 | 0 | 17 |
| PG9 | 35 | 100 | 0 | 0 |

## PERMANOVA (marginal R2)
| term | df | R2 | F | p |
|---|---|---|---|---|
| microbiotype | 2 | 0.0621 | 439.9 | 0.001 |
| year_bin | 9 | 0.0242 | 38.1 | 0.001 |
| bloom_pct | 1 | 0.0088 | 124.1 | 0.001 |
| log10_depth | 1 | 0.0170 | 241.0 | 0.001 |
| Residual | 12218 | 0.8624 |  |  |
| Total | 12231 | 1.0000 |  |  |
(n = 12,232 samples with a known collection year)

## Discriminating genera (MWU q < 0.01 and |log2FC| >= 1; 344 genus-type pairs)
| microbiotype | n up / down | enriched (log2FC) | depleted (log2FC) |
|---|---|---|---|
| UPF-high | 10 / 140 | g__Ruminococcus_B (+3.0), g__Phocaeicola_A (+2.1), g__Enterocloster (+1.6), g__Bacteroides_H_857956 (+1.4), g__Blautia_A_141780 (+1.3), g__Alitiscatomonas (+1.3), g__Otoolea_134252 (+1.2), g__Otoolea_135853 (+1.2) | g__SFMI01 (-6.9), g__Limivicinus (-6.1), g__CAG-273 (-5.8), g__CAG-269 (-5.7), g__Faecousia (-5.7), g__Hominicoprocola (-5.6), g__Coprococcus_A_121497 (-5.6), g__PeH17 (-5.2) |
| UPF-low | 167 / 3 | g__PeH17 (+7.4), g__SFMI01 (+6.9), g__RUG13077 (+6.2), g__Avispirillum (+6.1), g__CAG-273 (+6.1), g__SFLA01 (+5.8), g__Angelakisella (+5.8), g__ (+5.7) | g__Ruminococcus_B (-1.9), g__Otoolea_134252 (-1.4), g__Eggerthella (-1.0) |
| neutral | 1 / 23 | g__Prevotella (+1.5) | g__ (-1.7), g__Parasutterella_564865 (-1.6), g__Alitiscatomonas (-1.5), g__SFEL01 (-1.4), g__CAG-313 (-1.4), g__Phocaeicola_A (-1.4), g__Brotaphodocola (-1.3), g__Avispirillum (-1.3) |

Figures: `mcculloch/tumap_microbiotype_phenograph_upf.pdf`, `mcculloch/heatmap_log2fc_microbiotype.pdf`.

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-11-26-mcculloch-ordination/mcculloch
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-11-26-mcculloch-ordination/meta_input.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-11-26-mcculloch-ordination/commands.sh
