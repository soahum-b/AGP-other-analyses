# Step 26 - McCulloch 2022 style ordination, Phenograph clusters and discriminating genera

Samples 9,127; features: step-23 set (276 genera + other), log2(ppm + 1). tUMAP: uwot::tumap, n_neighbors 15, init spca, seed 2138. Phenograph k = 30. PERMANOVA: Bray-Curtis on log2 ppm, 999 permutations, marginal terms.

## Phenograph clusters vs microbiotypes
Phenograph found 11 clusters (modularity 0.608); sizes PG1 2,091, PG3 1,701, PG6 1,362, PG8 1,029, PG4 986, PG2 626, PG7 488, PG9 335, PG5 308, PG10 175, PG11 26.
Adjusted Rand index: Phenograph vs DMM components 0.204; Phenograph vs final microbiotypes 0.204.

| Phenograph cluster | n | MT1 | MT10 | MT2 | MT3 | MT4 | MT5 | MT6 | MT7 | MT8 | MT9 (% of cluster) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PG1 | 2,091 | 28 | 17 | 1 | 4 | 21 | 19 | 2 | 2 | 5 | 1 |
| PG3 | 1,701 | 9 | 1 | 38 | 0 | 22 | 4 | 11 | 0 | 14 | 0 |
| PG6 | 1,362 | 6 | 1 | 0 | 57 | 0 | 2 | 0 | 12 | 0 | 20 |
| PG8 | 1,029 | 29 | 0 | 0 | 18 | 6 | 1 | 9 | 37 | 0 | 0 |
| PG4 | 986 | 2 | 0 | 52 | 0 | 0 | 0 | 27 | 0 | 18 | 0 |
| PG2 | 626 | 2 | 1 | 0 | 4 | 0 | 50 | 0 | 1 | 0 | 41 |
| PG7 | 488 | 4 | 8 | 0 | 16 | 31 | 3 | 1 | 29 | 1 | 7 |
| PG9 | 335 | 2 | 12 | 17 | 0 | 2 | 11 | 2 | 0 | 54 | 0 |
| PG5 | 308 | 29 | 2 | 3 | 1 | 16 | 8 | 24 | 16 | 2 | 0 |
| PG10 | 175 | 1 | 0 | 1 | 1 | 0 | 14 | 72 | 6 | 0 | 5 |
| PG11 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 |

## PERMANOVA (marginal R2)
| term | df | R2 | F | p |
|---|---|---|---|---|
| microbiotype | 9 | 0.1829 | 249.8 | 0.001 |
| year_bin | 9 | 0.0190 | 25.9 | 0.001 |
| bloom_pct | 1 | 0.0057 | 69.9 | 0.001 |
| log10_depth | 1 | 0.0131 | 161.1 | 0.001 |
| Residual | 9103 | 0.7407 |  |  |
| Total | 9123 | 1.0000 |  |  |
(n = 9,124 samples with a known collection year)

## Discriminating genera (MWU q < 0.01 and |log2FC| >= 1; 1,326 genus-type pairs)
| microbiotype | n up / down | enriched (log2FC) | depleted (log2FC) |
|---|---|---|---|
| MT1 | 35 / 30 | g__Eubacterium_F (+2.2), g__Acetatifactor (+2.1), g__Hominicoprocola (+2.0), g__Parasutterella_564865 (+1.9), g__Merdimmobilis (+1.9), g__Roseburia_A_166204 (+1.8), g__Phocaeicola_A (+1.8), g__Porcincola (+1.7) | g__Prevotella (-2.7), g__Dialister_37762 (-2.0), g__ (-1.8), g__CAG-177 (-1.7), g__ (-1.6), g__CAG-273 (-1.6), g__PeH17 (-1.5), g__CAG-302 (-1.5) |
| MT10 | 20 / 79 | g__Prevotella (+9.2), g__Sutterella (+3.4), g__Ruminococcus_C_58660 (+3.2), g__Paraprevotella (+3.1), g__Holdemanella (+3.0), g__Coprococcus_A_121497 (+3.0), g__Alloprevotella (+2.9), g__Wujia (+2.7) | g__Ruthenibacterium (-3.7), g__Thomasclavelia (-3.1), g__Akkermansia (-3.0), g__ (-2.9), g__UBA5905 (-2.8), g__Intestinimonas (-2.8), g__Holdemania (-2.5), g__UMGS1071 (-2.4) |
| MT2 | 167 / 2 | g__PeH17 (+7.3), g__SFMI01 (+6.6), g__RUG13077 (+6.1), g__Avispirillum (+6.1), g__SFLA01 (+5.9), g__CAG-273 (+5.8), g__ (+5.7), g__Angelakisella (+5.7) | g__Ruminococcus_B (-1.7), g__Otoolea_134252 (-1.3) |
| MT3 | 10 / 150 | g__Ruminococcus_B (+3.1), g__Phocaeicola_A (+2.1), g__Bacteroides_H_857956 (+1.4), g__Otoolea_134252 (+1.4), g__Enterocloster (+1.4), g__Blautia_A_141780 (+1.3), g__Thomasclavelia (+1.2), g__Lawsonibacter (+1.2) | g__SFMI01 (-7.1), g__Limivicinus (-6.5), g__CAG-273 (-6.1), g__Coprococcus_A_121497 (-5.9), g__Faecousia (-5.9), g__Hominicoprocola (-5.9), g__CAG-269 (-5.7), g__PeH17 (-5.4) |
| MT4 | 89 / 11 | g__Ruminococcus_C_58660 (+4.2), g__Coprococcus_A_121497 (+3.9), g__Hominisplanchenecus_A (+3.8), g__Hominimerdicola (+3.7), g__Butyribacter (+3.3), g__Limivivens (+3.3), g__Eubacterium_F (+3.3), g__Ruminococcus_E (+3.1) | g__ (-1.7), g__CAG-313 (-1.4), g__SFEL01 (-1.4), g__Pradoshia (-1.4), g__Escherichia (-1.3), g__CAG-314 (-1.3), g__QALR01 (-1.2), g__Onthocola_B (-1.2) |
| MT5 | 19 / 86 | g__CAG-273 (+3.0), g__Pradoshia (+2.8), g__SFMI01 (+2.7), g__CAG-269 (+2.7), g__CAG-302 (+2.4), g__ (+2.3), g__Enterococcus_H_360604 (+2.1), g__Escherichia (+1.8) | g__Alitiscatomonas (-4.4), g__Enterocloster (-4.4), g__Porcincola (-4.4), g__Brotaphodocola (-4.1), g__ (-3.8), g__Lawsonibacter (-3.8), g__Laedolimicola (-3.3), g__Merdimmobilis (-3.1) |
| MT6 | 103 / 27 | g__Limiplasma (+5.4), g__Intestinimonas (+5.1), g__Akkermansia (+4.8), g__ (+4.6), g__ (+4.3), g__Porcipelethomonas (+4.2), g__ (+4.0), g__SFLA01 (+3.9) | g__Haemophilus_D_735815 (-2.6), g__Agathobacter_164117 (-2.1), g__Veillonella_A (-1.9), g__Ruminococcus_C_58660 (-1.9), g__Coprococcus_A_121497 (-1.9), g__Hominisplanchenecus_A (-1.8), g__Clostridium_R_135822 (-1.6), g__Bifidobacterium_388775 (-1.5) |
| MT7 | 62 / 94 | g__Ruminococcus_B (+4.2), g__Thomasclavelia (+4.1), g__Ruthenibacterium (+3.7), g__Holdemania (+3.6), g__Eggerthella (+3.5), g__Otoolea_134252 (+3.4), g__Hungatella_A_128155 (+3.2), g__Stoquefichus (+3.0) | g__Hominicoprocola (-5.6), g__SFMI01 (-5.5), g__CAG-273 (-5.4), g__Coprococcus_A_121497 (-5.2), g__PeH17 (-4.7), g__CAG-269 (-4.4), g__RUG13077 (-4.1), g__Limivicinus (-4.0) |
| MT8 | 119 / 20 | g__Prevotella (+7.8), g__CAG-273 (+5.7), g__Angelakisella (+5.7), g__QALR01 (+5.6), g__PeH17 (+5.6), g__CAG-177 (+5.4), g__Avispirillum (+5.0), g__Paraprevotella (+4.9) | g__UMGS1071 (-2.9), g__Thomasclavelia (-2.7), g__Ruminococcus_B (-2.3), g__Phascolarctobacterium_A_40086 (-1.9), g__Ruthenibacterium (-1.9), g__Bacteroides_H_857956 (-1.6), g__Holdemania (-1.6), g__Hungatella_A_128155 (-1.5) |
| MT9 | 6 / 197 | g__Stenotrophomonas_A_615274 (+2.8), g__Acinetobacter (+2.5), g__Pseudomonas_E_647464 (+2.2), g__Ruminococcus_B (+1.4), g__Enterococcus_H_360604 (+1.2), g__Escherichia (+1.1) | g__Faecousia (-8.1), g__Hominicoprocola (-7.8), g__Acetatifactor (-7.1), g__Vescimonas (-7.0), g__Dysosmobacter (-6.7), g__Limivicinus (-6.7), g__Eubacterium_F (-6.7), g__ (-6.4) |

Figures: `mcculloch/tumap_microbiotype_phenograph_upf.pdf`, `mcculloch/heatmap_log2fc_microbiotype.pdf`.

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-26-mcculloch-ordination/mcculloch
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-26-mcculloch-ordination/meta_input.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-26-mcculloch-ordination/commands.sh
