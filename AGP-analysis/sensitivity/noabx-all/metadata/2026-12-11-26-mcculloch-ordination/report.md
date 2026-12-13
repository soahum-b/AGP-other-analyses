# Step 26 - McCulloch 2022 style ordination, Phenograph clusters and discriminating genera

Samples 15,478; features: step-23 set (268 genera + other), log2(ppm + 1). tUMAP: uwot::tumap, n_neighbors 15, init spca, seed 2138. Phenograph k = 30. PERMANOVA: Bray-Curtis on log2 ppm, 999 permutations, marginal terms.

## Phenograph clusters vs microbiotypes
Phenograph found 19 clusters (modularity 0.671); sizes PG1 3,994, PG5 3,749, PG3 2,837, PG4 1,804, PG2 1,596, PG7 538, PG6 360, PG14 179, PG15 140, PG8 54, PG11 52, PG10 36 ....
Adjusted Rand index: Phenograph vs DMM components 0.213; Phenograph vs final microbiotypes 0.094.

| Phenograph cluster | n | neutral | UPF-high | UPF-low (% of cluster) |
|---|---|---|---|---|
| PG1 | 3,994 | 69 | 4 | 28 |
| PG5 | 3,749 | 42 | 58 | 0 |
| PG3 | 2,837 | 95 | 2 | 2 |
| PG4 | 1,804 | 47 | 0 | 53 |
| PG2 | 1,596 | 93 | 6 | 1 |
| PG7 | 538 | 65 | 34 | 1 |
| PG6 | 360 | 85 | 0 | 14 |
| PG14 | 179 | 8 | 0 | 92 |
| PG15 | 140 | 1 | 0 | 99 |
| PG8 | 54 | 100 | 0 | 0 |
| PG11 | 52 | 12 | 88 | 0 |
| PG10 | 36 | 97 | 3 | 0 |
| PG18 | 36 | 67 | 0 | 33 |
| PG9 | 29 | 55 | 45 | 0 |
| PG13 | 22 | 91 | 9 | 0 |

## PERMANOVA (marginal R2)
| term | df | R2 | F | p |
|---|---|---|---|---|
| microbiotype | 2 | 0.0705 | 633.9 | 0.001 |
| year_bin | 9 | 0.0211 | 42.3 | 0.001 |
| bloom_pct | 1 | 0.0091 | 163.0 | 0.001 |
| log10_depth | 1 | 0.0165 | 296.9 | 0.001 |
| Residual | 15446 | 0.8584 |  |  |
| Total | 15459 | 1.0000 |  |  |
(n = 15,460 samples with a known collection year)

## Discriminating genera (MWU q < 0.01 and |log2FC| >= 1; 351 genus-type pairs)
| microbiotype | n up / down | enriched (log2FC) | depleted (log2FC) |
|---|---|---|---|
| UPF-high | 21 / 124 | g__Ruminococcus_B (+3.8), g__Otoolea_134252 (+2.2), g__Phocaeicola_A (+2.0), g__Enterocloster (+1.9), g__Lawsonibacter (+1.9), g__Otoolea_135853 (+1.8), g__Anaerotignum_189125 (+1.6), g__Eggerthella (+1.6) | g__SFMI01 (-6.9), g__Hominicoprocola (-6.0), g__Limivicinus (-6.0), g__CAG-273 (-5.9), g__CAG-269 (-5.8), g__Coprococcus_A_121497 (-5.6), g__PeH17 (-5.2), g__RUG13077 (-5.2) |
| UPF-low | 161 / 2 | g__PeH17 (+7.1), g__ (+6.3), g__SFLA01 (+6.2), g__RUG13077 (+6.1), g__Angelakisella (+6.0), g__SFMI01 (+5.9), g__Avispirillum (+5.8), g__ (+5.7) | g__Ruminococcus_B (-1.9), g__Bifidobacterium_388775 (-1.4) |
| neutral | 6 / 37 | g__Coprococcus_A_121497 (+1.9), g__Ruminococcus_C_58660 (+1.6), g__Prevotella (+1.6), g__Hominicoprocola (+1.2), g__Holdemanella (+1.2), g__Clostridium_T (+1.0) | g__Parasutterella_564865 (-2.0), g__ (-1.9), g__Lawsonibacter (-1.8), g__Alitiscatomonas (-1.7), g__ (-1.6), g__Phocaeicola_A (-1.6), g__Brotaphodocola (-1.5), g__CAG-314 (-1.5) |

Figures: `mcculloch/tumap_microbiotype_phenograph_upf.pdf`, `mcculloch/heatmap_log2fc_microbiotype.pdf`.

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-11-26-mcculloch-ordination/mcculloch
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-11-26-mcculloch-ordination/meta_input.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-11-26-mcculloch-ordination/commands.sh
