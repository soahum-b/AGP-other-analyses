# Step 26 - McCulloch 2022 style ordination, Phenograph clusters and discriminating genera

Samples 9,127; features: step-23 set (276 genera + other), log2(ppm + 1). tUMAP: uwot::tumap, n_neighbors 15, init spca, seed 2138. Phenograph k = 30. PERMANOVA: Bray-Curtis on log2 ppm, 999 permutations, marginal terms.

## Phenograph clusters vs microbiotypes
Phenograph found 11 clusters (modularity 0.609); sizes PG1 2,143, PG3 1,671, PG6 1,226, PG4 1,055, PG7 912, PG2 675, PG8 575, PG9 414, PG5 407, PG10 26, PG11 23.
Adjusted Rand index: Phenograph vs DMM components 0.219; Phenograph vs final microbiotypes 0.035.

| Phenograph cluster | n | neutral | UPF-low (% of cluster) |
|---|---|---|---|
| PG1 | 2,143 | 98 | 2 |
| PG3 | 1,671 | 59 | 41 |
| PG6 | 1,226 | 100 | 0 |
| PG4 | 1,055 | 93 | 7 |
| PG7 | 912 | 100 | 0 |
| PG2 | 675 | 100 | 0 |
| PG8 | 575 | 30 | 70 |
| PG9 | 414 | 100 | 0 |
| PG5 | 407 | 86 | 14 |
| PG10 | 26 | 100 | 0 |
| PG11 | 23 | 74 | 26 |

## PERMANOVA (marginal R2)
| term | df | R2 | F | p |
|---|---|---|---|---|
| microbiotype | 1 | 0.0308 | 314.5 | 0.001 |
| year_bin | 9 | 0.0243 | 27.6 | 0.001 |
| bloom_pct | 1 | 0.0092 | 93.9 | 0.001 |
| log10_depth | 1 | 0.0178 | 181.9 | 0.001 |
| Residual | 9111 | 0.8930 |  |  |
| Total | 9123 | 1.0000 |  |  |
(n = 9,124 samples with a known collection year)

## Discriminating genera (MWU q < 0.01 and |log2FC| >= 1; 334 genus-type pairs)
| microbiotype | n up / down | enriched (log2FC) | depleted (log2FC) |
|---|---|---|---|
| UPF-low | 165 / 2 | g__PeH17 (+7.3), g__SFMI01 (+6.6), g__RUG13077 (+6.2), g__Avispirillum (+6.1), g__SFLA01 (+5.9), g__CAG-273 (+5.8), g__Angelakisella (+5.7), g__ (+5.6) | g__Ruminococcus_B (-1.7), g__Otoolea_134252 (-1.3) |
| neutral | 2 / 165 | g__Ruminococcus_B (+1.7), g__Otoolea_134252 (+1.3) | g__PeH17 (-7.3), g__SFMI01 (-6.6), g__RUG13077 (-6.2), g__Avispirillum (-6.1), g__SFLA01 (-5.9), g__CAG-273 (-5.8), g__Angelakisella (-5.7), g__ (-5.6) |

Figures: `mcculloch/tumap_microbiotype_phenograph_upf.pdf`, `mcculloch/heatmap_log2fc_microbiotype.pdf`.

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-26-mcculloch-ordination/mcculloch
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-26-mcculloch-ordination/meta_input.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-26-mcculloch-ordination/commands.sh
