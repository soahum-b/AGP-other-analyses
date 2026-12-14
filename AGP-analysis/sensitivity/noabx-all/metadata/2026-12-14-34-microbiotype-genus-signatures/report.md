# Step 34 - genus signatures ('bugs list') per microbiotype (noabx-all cohort)

Samples 15,478; genera tested 268 (step-23 feature set; 'other' carried in shares only); ppm matrix of step 26. Per clustering: in-vs-out Mann-Whitney U, log2FC of the geometric mean of (ppm + 1), BH across all genus x component tests; discriminating = q < 0.01 and |log2FC| >= 1. UPF direction from step 29 (upf_energy, Q4 vs Q1 within FFQ protocol; enriched/depleted only when q_BH < 0.05 and CMH-protocol p < 0.05).

## dmm_K2 (2 components; 358 discriminating genus-component pairs; heat map rows 15)

| component | n | % | label | UPF % energy | OR (95% CI) | q_BH | top 8 enriched | top 8 depleted |
|---|---|---|---|---|---|---|---|---|
| MT1 | 8,487 | 54.8 | Phocaeicola_A-Bacteroides_H type; markers SFMI01, Limivicinus / Oscillospirales-rich | depleted | 0.60 (0.49-0.72) | 7.6e-08 | SFMI01; Limivicinus; Hominicoprocola; PeH17; RUG13077; CAG-273; Faecousia; Ruminiclostridium_E | Ruminococcus_B; Otoolea_134252; Eggerthella |
| MT2 | 6,991 | 45.2 | Phocaeicola_A-Bacteroides_H type (not distinctive); markers Ruminococcus_B, Otoolea_134252 / Faecalibacterium-poor | enriched | 1.67 (1.39-2.02) | 7.6e-08 | Ruminococcus_B; Otoolea_134252; Eggerthella | SFMI01; Limivicinus; Hominicoprocola; PeH17; RUG13077; CAG-273; Faecousia; Ruminiclostridium_E |

Full tables: `bugs_list_K2.md`; figure `heatmap_log2fc_K2.png`.

## dmm_K4 (4 components; 575 discriminating genus-component pairs; heat map rows 38)

| component | n | % | label | UPF % energy | OR (95% CI) | q_BH | top 8 enriched | top 8 depleted |
|---|---|---|---|---|---|---|---|---|
| MT1 | 5,824 | 37.6 | Phocaeicola_A-Bacteroides_H type; markers SFMI01, PeH17 / Oscillospirales-rich | depleted | 0.56 (0.46-0.68) | 1.9e-08 | SFMI01; PeH17; RUG13077; Limivicinus; CAG-273; Aristaeellaceae (unclassified genus); Ruminiclostridium_E; Angelakisella | Ruminococcus_B; Otoolea_134252 |
| MT2 | 4,936 | 31.9 | Phocaeicola_A-Bacteroides_H type; markers Ruminococcus_B, Holdemania / Prevotella-poor / Lachnospirales-rich | enriched | 1.55 (1.27-1.90) | 3.3e-05 | Ruminococcus_B; Holdemania; Merdimmobilis; Phocaeicola_A; Lawsonibacter; Alitiscatomonas; Enterocloster; Anaerotignum | PeH17; CAG-273; SFMI01; Angelakisella; RUG13077; Avispirillum; SFLA01; CAG-302 |
| MT3 | 3,053 | 19.7 | Bifidobacterium-Acinetobacter type (not distinctive); markers Ruminococcus_B / Phocaeicola_A-poor | enriched | 1.31 (1.03-1.68) | 0.04 | Ruminococcus_B; Acinetobacter; Pseudomonas_E | Hominicoprocola; Faecousia; Limivicinus; Acetatifactor; Eubacterium_F; Vescimonas; Porcincola; SFMI01 |
| MT4 | 1,665 | 10.8 | Prevotella-Faecalibacterium type; markers Coprococcus_A_121497, Paraprevotella / Phocaeicola_A-poor | neutral | 0.99 (0.75-1.31) | 1 | Prevotella; Coprococcus_A_121497; Paraprevotella; Holdemanella; CAG-273; CAG-177; Wujia; Ruminococcus_C_58660 | Thomasclavelia; Ruthenibacterium; UMGS1071; Ruminococcus_B; Phascolarctobacterium_A_40086; Intestinimonas; Holdemania; Bacteroides_H |

Full tables: `bugs_list_K4.md`; figure `heatmap_log2fc_K4.png`.

## dmm_K10 (10 components; 1,296 discriminating genus-component pairs; heat map rows 79)

| component | n | % | label | UPF % energy | OR (95% CI) | q_BH | top 8 enriched | top 8 depleted |
|---|---|---|---|---|---|---|---|---|
| MT1 | 2,224 | 14.4 | Phocaeicola_A-Bacteroides_H type; markers Merdimmobilis, Eubacterium_F / Prevotella-poor | neutral | 0.80 (0.62-1.05) | 0.21 | Merdimmobilis; Eubacterium_F; Acetatifactor; Parasutterella; Phocaeicola_A; Roseburia_A; Alistipes_A_871400; Hominicoprocola | Prevotella; Dialister; PeH17; CAG-273; CAG-138 (unclassified genus); Angelakisella; UBA660 (unclassified genus); CAG-302 |
| MT2 | 2,132 | 13.8 | Phocaeicola_A-Bacteroides_H type; markers PeH17, SFLA01 | depleted | 0.46 (0.35-0.62) | 4.9e-07 | PeH17; SFLA01; Angelakisella; SFMI01; RUG13077; Avispirillum; CAG-138 (unclassified genus); Ruminiclostridium_E | Ruminococcus_B; Bifidobacterium; Otoolea_134252; Eggerthella |
| MT3 | 2,059 | 13.3 | Phocaeicola_A-Bacteroides_H type; markers Ruminococcus_B, Enterocloster / Prevotella-poor / Lachnospirales-rich | enriched | 2.10 (1.60-2.74) | 4e-07 | Ruminococcus_B; Phocaeicola_A; Enterocloster; Bacteroides_H; Otoolea_134252; Alitiscatomonas; Otoolea_135853; Lawsonibacter | SFMI01; Limivicinus; Faecousia; Hominicoprocola; CAG-269; CAG-273; Ruminiclostridium_E; Coprococcus_A_121497 |
| MT4 | 1,745 | 11.3 | Faecalibacterium-Phocaeicola_A type; markers Coprococcus_A_121497, Ruminococcus_C_58660 / Lachnospirales-rich | neutral | 1.18 (0.87-1.61) | 0.42 | Coprococcus_A_121497; Ruminococcus_C_58660; Hominimerdicola; Hominisplanchenecus_A; Eubacterium_F; Hominicoprocola; Butyribacter; Ruminococcus_E | CAG-138 (unclassified genus); CAG-314; CAG-313; Desulfovibrio; Porcipelethomonas; Pradoshia; Otoolea_134252; Escherichia |
| MT5 | 1,515 | 9.8 | Bacteroides_H-Phocaeicola_A type (not distinctive); markers CAG-269, Pradoshia / Agathobacter-poor | neutral | 0.73 (0.52-1.01) | 0.21 | CAG-269; Pradoshia; SFMI01; CAG-273; Enterococcus_H; CAG-508 (unclassified genus); CAG-302; Escherichia | Alitiscatomonas; Enterocloster; Porcincola; Brotaphodocola; Lawsonibacter; Anaerotignaceae (unclassified genus); Roseburia_A; Merdimmobilis |
| MT6 | 1,390 | 9.0 | Bacteroides_H-Blautia_A_141781 type; markers Ruminococcus_B, Thomasclavelia / Phocaeicola_A-poor | neutral | 1.18 (0.83-1.67) | 0.42 | Ruminococcus_B; Thomasclavelia; Ruthenibacterium; Eggerthella; Otoolea_134252; Hungatella_A; Holdemania; Clostridium_AP | Hominicoprocola; SFMI01; CAG-273; Coprococcus_A_121497; CAG-269; PeH17; Limivicinus; RUG13077 |
| MT7 | 1,300 | 8.4 | Bacteroides_H-Akkermansia type; markers Limiplasma, Aristaeellaceae (unclassified genus) / Agathobacter-poor / Oscillospirales-rich | neutral | 1.35 (0.97-1.90) | 0.21 | Limiplasma; Akkermansia; Aristaeellaceae (unclassified genus); Intestinimonas; CAG-138 (unclassified genus); UBA5905; Ruthenibacterium; PeH17 | Haemophilus_D; Agathobacter; Veillonella_A; Brotaphodocola; Hominisplanchenecus_A; Clostridium_R; UBA3402; Butyribacter |
| MT8 | 1,123 | 7.3 | Bifidobacterium-Acinetobacter type; markers Ruminococcus_B, Pseudomonas_E / Phocaeicola_A-poor | neutral | 1.21 (0.83-1.76) | 0.42 | Acinetobacter; Ruminococcus_B; Pseudomonas_E; Enterococcus_H; Veillonella_A; Pauljensenia; Rothia | Faecousia; Hominicoprocola; Vescimonas; Acetatifactor; Limivicinus; Dysosmobacter; Eubacterium_F; Onthenecus |
| MT9 | 1,126 | 7.3 | Prevotella-Faecalibacterium type; markers CAG-273, PeH17 / Phocaeicola_A-poor | neutral | 0.78 (0.57-1.07) | 0.21 | Prevotella; CAG-273; PeH17; CAG-177; Angelakisella; Coprococcus_A_121497; CAG-302; QALR01 | Thomasclavelia; UMGS1071; Ruminococcus_B; Phascolarctobacterium_A_40086; Hungatella_A; Eggerthella; Ruthenibacterium; Otoolea_134252 |
| MT10 | 864 | 5.6 | Prevotella-Agathobacter type; markers Sutterella, Ruminococcus_C_58660 / Bacteroides_H-poor | neutral | 1.07 (0.73-1.56) | 0.77 | Prevotella; Sutterella; Ruminococcus_C_58660; Paraprevotella; Holdemanella; Coprococcus_A_121497; Wujia; Catenibacterium | Ruthenibacterium; Thomasclavelia; Akkermansia; Intestinimonas; Acutalibacteraceae (unclassified genus); UBA5905; UMGS1071; Enterenecus |

Full tables: `bugs_list_K10.md`; figure `heatmap_log2fc_K10.png`.

## phenograph (19 components; 2,383 discriminating genus-component pairs; heat map rows 153)

| component | n | % | label | UPF % energy | OR (95% CI) | q_BH | top 8 enriched | top 8 depleted |
|---|---|---|---|---|---|---|---|---|
| PG1 | 3,994 | 25.8 | Faecalibacterium-Prevotella type; markers Ruminiclostridium_E, SFMI01 / Oscillospirales-rich | neutral | 0.88 (0.71-1.10) | 0.73 | Ruminiclostridium_E; SFMI01; Anaerovoracaceae (unclassified genus); UBA5905; Anaerotruncus; Faecousia; Aristaeellaceae (unclassified genus); Eubacterium_J |  |
| PG2 | 1,596 | 10.3 | Bifidobacterium-Acinetobacter type; markers Enterococcus_H, Pradoshia / Phocaeicola_A-poor | neutral | 0.99 (0.70-1.41) | 1 | Enterococcus_H; Acinetobacter; Pradoshia; Pseudomonas_E; Escherichia; Klebsiella | Acetatifactor; Alitiscatomonas; Porcincola; Dysosmobacter; Roseburia_A; Oscillospiraceae (unclassified genus); Coprococcus_A_187866; Lawsonibacter |
| PG3 | 2,837 | 18.3 | Prevotella-Faecalibacterium type; markers Coprococcus_A_121497, Ruminococcus_C_58660 | neutral | 0.98 (0.78-1.24) | 1 | Coprococcus_A_121497; Ruminococcus_C_58660; Hominicoprocola; CAG-269; SFMI01; CAG-273; Limivicinus; Prevotella | Ruminococcus_B; Anaerotignum; Thomasclavelia; Intestinimonas; Acutalibacteraceae (unclassified genus); Anaerotignaceae (unclassified genus); CAG-138 (unclassified genus); Ruthenibacterium |
| PG4 | 1,804 | 11.7 | Prevotella-Faecalibacterium type; markers PeH17, CAG-313 | depleted | 0.48 (0.37-0.62) | 3.5e-07 | PeH17; CAG-313; CAG-273; RUG13077; Avispirillum; SFLA01; Angelakisella; UBA660 (unclassified genus) | Ruminococcus_B; Otoolea_134252; Thomasclavelia; UMGS1071; Eggerthella; Otoolea_135853; Hungatella_A |
| PG5 | 3,749 | 24.2 | Phocaeicola_A-Bacteroides_H type; markers Ruminococcus_B, Enterocloster / Prevotella-poor / Lachnospirales-rich | enriched | 1.55 (1.25-1.92) | 0.00036 | Ruminococcus_B; Enterocloster; Lawsonibacter; Otoolea_134252; Alitiscatomonas; Anaerotignum; Thomasclavelia; Blautia_A_141780 | SFMI01; CAG-273; Coprococcus_A_121497; CAG-269; Limivicinus; PeH17; RUG13077; Hominicoprocola |
| PG6 | 360 | 2.3 | Akkermansia-Bacteroides_H type; markers Limiplasma, PeH17 / Faecalibacterium-poor | neutral | 2.21 (1.14-4.30) | 0.062 | Limiplasma; Akkermansia; PeH17; CAG-138 (unclassified genus); Intestinimonas; Hungatella_A; Ruthenibacterium; Fimivivens | Brotaphodocola; Agathobacter; Clostridium_R; Hominilimicola; Agathobaculum; Alitiscatomonas; UBA3402; Butyribacter |
| PG7 | 538 | 3.5 | Prevotella-Agathobacter type; markers Peptoniphilus_A, Anaerococcus / Alistipes_A_871400-poor / Tissierellales-rich | neutral | 2.00 (1.12-3.56) | 0.062 | Peptoniphilus_A; Anaerococcus; Finegoldia; Porphyromonas_A; Fenollaria; Aedoeadaptatus; Ezakiella; Murdochiella | CAG-269; CAG-508 (unclassified genus); SFMI01; RUG13077; Ruminiclostridium_E; Angelakisella; PeH17; Aristaeellaceae (unclassified genus) |
| PG8 | 54 | 0.3 | Streptococcus-Veillonella_A type; markers Rothia, Neisseria / Phocaeicola_A-poor | neutral | 1.35 (0.30-6.03) | 1 | Rothia; Neisseria; Veillonella_A; Pauljensenia; Fusobacterium_C; Haemophilus_D; Oribacterium; Streptococcus | Faecalibacterium; Phocaeicola_A; Bacteroides_H; Blautia_A_141781; Alistipes_A_871400; Parabacteroides_B; Gemmiger_A; Lachnospira |
| PG9 | 29 | 0.2 | Bacteroides_H-Faecalibacterium type; markers CAG-196, Stercorousia | neutral | 2.02 (0.18-22.32) | 1 | CAG-196; Stercorousia; Odoribacter; Scatocola; Limenecus; Otoolea_134252; Holdemania; Intestinimonas | Hominicoprocola; Ruminococcus_E; SFMI01; Vescimonas; Onthenecus; Clostridium_R; Hominisplanchenecus_A; Oliverpabstia |
| PG10 | 36 | 0.2 | Phocaeicola_A-Akkermansia type; markers CAG-267, CAJLXD01 / Prevotella-poor | not tested |  |  | CAG-267; CAJLXD01; Otoolea_135853; Faecalimonas; Longicatena; Ruminococcus_B; Wujia; Acutalibacteraceae (unclassified genus) | CAG-269; Prevotella; Coprococcus_A_121497; Ruminiclostridium_E; Dialister; CAG-508 (unclassified genus); CAG-273; Oliverpabstia |
| PG11 | 52 | 0.3 | Phocaeicola_A-Agathobacter type; markers Haemophilus_D, Parasutterella / Alistipes_A_871400-poor / Lachnospirales-rich | neutral | 3.03 (0.12-74.48) | 1 | Haemophilus_D; Parasutterella; Dialister; Veillonella_A; Otoolea_135853; Otoolea_134252; Hominisplanchenecus_A; Ruminococcus_B | Alistipes_A_871400; Hominicoprocola; Ruminococcus_E; CAG-269; Vescimonas; SFMI01; Eubacterium_F; Ruminiclostridium_E |
| PG12 | 16 | 0.1 | Alistipes_A_871400-Agathobacter type; markers 51-20, Wujia | not tested |  |  | 51-20; Wujia; CAG-274; Blautia_A_141780; Ruminococcus_C_58660; Oxalobacter; Odoribacter; Anaerotignum | Hominicoprocola; SFMI01; Hominisplanchenecus_A; Clostridium_T; Coprococcus_A_121497; Eubacterium_R; Sutterella; Intestinibacter |
| PG13 | 22 | 0.1 | Agathobacter-Phocaeicola_A type; markers Phascolarctobacterium_A_39470, Paraprevotella | neutral | 0.34 (0.01-8.26) | 1 | Phascolarctobacterium_A_39470; Paraprevotella; Holdemanella; G11; Fimenecus; Coprococcus_A_121497; Ruminococcus_C_58660; UBA4285 | Phascolarctobacterium_A_40086; Dialister; SFMI01; UMGS1071; Aristaeellaceae (unclassified genus); Eubacterium_J; Limiplasma; Angelakisella |
| PG14 | 179 | 1.2 | Phocaeicola_A-Alistipes_A_871400 type; markers Wujia, Fimenecus | neutral | 0.34 (0.01-8.26) | 1 | Wujia; Fimenecus; Porcipelethomonas; Pseudoruminococcus; CAG-196; CAG-267; Angelakisella; Butyricicoccaceae (unclassified genus) | Bifidobacterium; Hominimerdicola; Coprococcus_A_121497; Ruminococcus_C_58660; Oliverpabstia; Intestinibacter; CAG-508 (unclassified genus); Paraprevotella |
| PG15 | 140 | 0.9 | Phocaeicola_A-Lachnospira type; markers Wujia, Porcipelethomonas | neutral | 2.02 (0.18-22.32) | 1 | Wujia; Porcipelethomonas; CAG-267; Pseudoruminococcus; CAG-196; Angelakisella; CAG-314; CAG-138 (unclassified genus) | Bifidobacterium; Hominimerdicola; Coprococcus_A_121497; Intestinibacter; Ruminococcus_C_58660; Oliverpabstia; Romboutsia_B; Clostridium_T |
| PG16 | 14 | 0.1 | Paraprevotella-CAG-267 type; markers CAJLXD01, Huintestinicola / Prevotella-poor | not tested |  |  | CAG-267; Paraprevotella; CAJLXD01; Huintestinicola; Wujia; Butyrivibrio_A; G11; COE1 | Dialister; Prevotella; Ruthenibacterium; Bifidobacterium; Collinsella |
| PG17 | 14 | 0.1 | Parabacteroides_B-Phocaeicola_A type; markers Scatocola, CAG-177 | not tested |  |  | Scatocola; CAG-177; Fenollaria; Murdochiella; Campylobacter_B; Lepagella; CAG-196; Butyricimonas | CAG-269; Phascolarctobacterium_A_40086; CAG-273; UBA5905 |
| PG18 | 36 | 0.2 | Akkermansia-Lactobacillus type; markers UBA3282, Lepagella / Faecalibacterium-poor | neutral | 1.52 (0.25-9.09) | 1 | Lactobacillus; UBA3282; Lepagella; Muribaculaceae (unclassified genus); Duncaniella; Lactococcus_A; Fimenecus; Acutalibacter | Odoribacter; Intestinibacter; Butyricimonas; Roseburia_A; Faecalibacterium |
| PG19 | 8 | 0.1 | Phocaeicola_A-Agathobacter type; markers Catenibacterium, Wujia / Akkermansia-poor | not tested |  |  | Catenibacterium; Wujia; Paraprevotella; Holdemanella; UBA660 (unclassified genus); CAG-274; Butyrivibrio_A; Anaerotignum | Barnesiella_B; Bariatricus; Limivicinus; Akkermansia |

Full tables: `bugs_list_phenograph.md`; figure `heatmap_log2fc_phenograph.png`.

## Cross-check against step 26 (mwu_log2fc_by_microbiotype.csv)

Step 25 selected K* = 8 in this cohort; the step-25 K8 assignment equals step-26 dmm_component for 100.00 % of samples.

| grouping | step-26 levels | n pairs | Spearman rho (log2FC) | max abs diff log2FC | max abs diff log10 p | note |
|---|---|---|---|---|---|---|
| final_microbiotype | UPF-high;UPF-low;neutral | 804 | 1.000000 | 3.62e-06 | 5.72e-04 | same grouping as step 26 |
| dmm_K10 | UPF-high;UPF-low;neutral | 0 |  |  |  | step 26 did not group by this variable - no comparison |

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-14-34-microbiotype-genus-signatures/genus_signatures_long.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-14-34-microbiotype-genus-signatures/component_labels.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-14-34-microbiotype-genus-signatures/bugs_list_K2.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-14-34-microbiotype-genus-signatures/bugs_list_K4.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-14-34-microbiotype-genus-signatures/bugs_list_K10.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-14-34-microbiotype-genus-signatures/bugs_list_phenograph.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_K2.png
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_K2.svg
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_K2.pdf
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_K4.png
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_K4.svg
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_K4.pdf
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_K10.png
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_K10.svg
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_K10.pdf
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_phenograph.png
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_phenograph.svg
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_phenograph.pdf
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-14-34-microbiotype-genus-signatures/crosscheck_step26.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-14-34-microbiotype-genus-signatures/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-14-34-microbiotype-genus-signatures/commands.sh
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-14-34-microbiotype-genus-signatures/report.md
