# Step 34 - genus signatures ('bugs list') per microbiotype (noabx cohort)

Samples 12,238; genera tested 272 (step-23 feature set; 'other' carried in shares only); ppm matrix of step 26. Per clustering: in-vs-out Mann-Whitney U, log2FC of the geometric mean of (ppm + 1), BH across all genus x component tests; discriminating = q < 0.01 and |log2FC| >= 1. UPF direction from step 29 (upf_energy, Q4 vs Q1 within FFQ protocol; enriched/depleted only when q_BH < 0.05 and CMH-protocol p < 0.05).

## dmm_K2 (2 components; 356 discriminating genus-component pairs; heat map rows 15)

| component | n | % | label | UPF % energy | OR (95% CI) | q_BH | top 8 enriched | top 8 depleted |
|---|---|---|---|---|---|---|---|---|
| MT1 | 6,136 | 50.1 | Bacteroides_H-Phocaeicola_A type; markers Ruminococcus_B, Otoolea_134252 / Faecalibacterium-poor | enriched | 1.62 (1.34-1.97) | 9.7e-07 | Ruminococcus_B; Otoolea_134252; Eggerthella | SFMI01; PeH17; RUG13077; CAG-273; Limivicinus; Hominicoprocola; Coprococcus_A_121497; Ruminiclostridium_E |
| MT2 | 6,102 | 49.9 | Phocaeicola_A-Faecalibacterium type; markers SFMI01, PeH17 / Oscillospirales-rich | depleted | 0.62 (0.51-0.75) | 9.7e-07 | SFMI01; PeH17; RUG13077; CAG-273; Limivicinus; Hominicoprocola; Coprococcus_A_121497; Ruminiclostridium_E | Ruminococcus_B; Otoolea_134252; Eggerthella |

Full tables: `bugs_list_K2.md`; figure `heatmap_log2fc_K2.png`.

## dmm_K4 (4 components; 582 discriminating genus-component pairs; heat map rows 37)

| component | n | % | label | UPF % energy | OR (95% CI) | q_BH | top 8 enriched | top 8 depleted |
|---|---|---|---|---|---|---|---|---|
| MT1 | 4,678 | 38.2 | Phocaeicola_A-Bacteroides_H type; markers SFMI01, PeH17 / Oscillospirales-rich | depleted | 0.55 (0.45-0.67) | 1.4e-08 | SFMI01; PeH17; RUG13077; CAG-273; Limivicinus; Aristaeellaceae (unclassified genus); Ruminiclostridium_E; Avispirillum | Ruminococcus_B; Otoolea_134252 |
| MT2 | 3,871 | 31.6 | Phocaeicola_A-Bacteroides_H type; markers Ruminococcus_B, Merdimmobilis / Prevotella-poor | enriched | 1.57 (1.28-1.94) | 4.8e-05 | Ruminococcus_B; Merdimmobilis; Holdemania; Phocaeicola_A; Enterocloster; Lawsonibacter; Thomasclavelia; Anaerotignum | PeH17; CAG-273; SFMI01; RUG13077; Angelakisella; CAG-302; Coprococcus_A_121497; Avispirillum |
| MT3 | 2,349 | 19.2 | Bacteroides_H-Acinetobacter type (not distinctive); markers Ruminococcus_B / Phocaeicola_A-poor | enriched | 1.32 (1.03-1.70) | 0.046 | Stenotrophomonas_A; Ruminococcus_B; Acinetobacter; Pseudomonas_E | Hominicoprocola; Faecousia; Limivicinus; Acetatifactor; Eubacterium_F; Porcincola; Vescimonas; SFMI01 |
| MT4 | 1,340 | 10.9 | Prevotella-Faecalibacterium type; markers Paraprevotella, Coprococcus_A_121497 / Phocaeicola_A-poor | neutral | 1.03 (0.78-1.37) | 0.83 | Prevotella; Paraprevotella; Coprococcus_A_121497; Holdemanella; Wujia; CAG-273; CAG-177; Ruminococcus_C_58660 | Thomasclavelia; Ruthenibacterium; UMGS1071; Ruminococcus_B; Phascolarctobacterium_A_40086; Holdemania; Intestinimonas; Bacteroides_H |

Full tables: `bugs_list_K4.md`; figure `heatmap_log2fc_K4.png`.

## dmm_K10 (10 components; 1,313 discriminating genus-component pairs; heat map rows 80)

| component | n | % | label | UPF % energy | OR (95% CI) | q_BH | top 8 enriched | top 8 depleted |
|---|---|---|---|---|---|---|---|---|
| MT1 | 1,690 | 13.8 | Phocaeicola_A-Bacteroides_H type; markers Eubacterium_F, Acetatifactor / Prevotella-poor | neutral | 0.78 (0.60-1.03) | 0.18 | Eubacterium_F; Acetatifactor; Hominicoprocola; Parasutterella; Barnesiella_B; Alistipes_A_871400; Alistipes_A_871404; Phocaeicola_A | Prevotella; Dialister; Corynebacterium; CAG-138 (unclassified genus); CAG-177; Finegoldia; Peptoniphilus_A; Anaerococcus |
| MT2 | 1,636 | 13.4 | Phocaeicola_A-Bacteroides_H type; markers Ruminococcus_B, Enterocloster / Prevotella-poor / Lachnospirales-rich | enriched | 1.82 (1.39-2.39) | 6.9e-05 | Ruminococcus_B; Phocaeicola_A; Enterocloster; Bacteroides_H; Blautia_A_141780; Alitiscatomonas; Otoolea_134252; Otoolea_135853 | SFMI01; Limivicinus; CAG-273; CAG-269; Faecousia; Hominicoprocola; Coprococcus_A_121497; PeH17 |
| MT3 | 1,629 | 13.3 | Phocaeicola_A-Faecalibacterium type; markers PeH17, SFMI01 | depleted | 0.48 (0.35-0.64) | 7.7e-06 | PeH17; SFMI01; RUG13077; Avispirillum; CAG-273; SFLA01; Angelakisella; CAG-138 (unclassified genus) | Ruminococcus_B; Otoolea_134252; Eggerthella |
| MT4 | 1,487 | 12.2 | Faecalibacterium-Phocaeicola_A type; markers Ruminococcus_C_58660, Hominimerdicola / Lachnospirales-rich | neutral | 1.31 (0.95-1.79) | 0.18 | Ruminococcus_C_58660; Hominimerdicola; Hominisplanchenecus_A; Coprococcus_A_121497; Butyribacter; Limivivens; Eubacterium_F; Porcincola | CAG-138 (unclassified genus); CAG-313; SFEL01; CAG-314; Pradoshia; Desulfovibrio; Escherichia; QALR01 |
| MT5 | 1,210 | 9.9 | Akkermansia-Bacteroides_H type; markers CAG-269, CAG-273 / Agathobacter-poor | depleted | 0.62 (0.43-0.89) | 0.038 | CAG-269; CAG-273; SFMI01; Pradoshia; CAG-508 (unclassified genus); CAG-302; Enterococcus_H; Escherichia | Alitiscatomonas; Enterocloster; Porcincola; Brotaphodocola; Lawsonibacter; Anaerotignaceae (unclassified genus); Laedolimicola; Merdimmobilis |
| MT6 | 1,065 | 8.7 | Bacteroides_H-Akkermansia type; markers Limiplasma, Intestinimonas / Agathobacter-poor / Oscillospirales-rich | neutral | 1.47 (1.04-2.07) | 0.076 | Limiplasma; Intestinimonas; Aristaeellaceae (unclassified genus); Akkermansia; CAG-138 (unclassified genus); Porcipelethomonas; DSM-8532 (unclassified genus); Aphodomorpha | Haemophilus_D; Agathobacter; Veillonella_A; Coprococcus_A_121497; Hominisplanchenecus_A; Brotaphodocola; Bifidobacterium; Ruminococcus_C_58660 |
| MT7 | 1,065 | 8.7 | Bacteroides_H-Blautia_A_141781 type; markers Ruminococcus_B, Ruthenibacterium / Phocaeicola_A-poor | neutral | 1.07 (0.75-1.54) | 0.79 | Ruminococcus_B; Ruthenibacterium; Thomasclavelia; Otoolea_134252; Eggerthella; Hungatella_A; Holdemania; Anaerotignum | Hominicoprocola; Coprococcus_A_121497; SFMI01; CAG-273; CAG-269; Limivicinus; PeH17; RUG13077 |
| MT8 | 883 | 7.2 | Acinetobacter-Stenotrophomonas_A type; markers Pseudomonas_E, Ruminococcus_B / Phocaeicola_A-poor | neutral | 1.35 (0.92-1.97) | 0.18 | Stenotrophomonas_A; Acinetobacter; Pseudomonas_E; Ruminococcus_B; Enterococcus_H | Faecousia; Hominicoprocola; Acetatifactor; Vescimonas; Dysosmobacter; Limivicinus; Eubacterium_F; Oscillospiraceae (unclassified genus) |
| MT9 | 883 | 7.2 | Prevotella-Faecalibacterium type; markers CAG-273, Angelakisella / Phocaeicola_A-poor | neutral | 0.85 (0.61-1.20) | 0.49 | Prevotella; CAG-273; Angelakisella; PeH17; QALR01; CAG-177; Coprococcus_A_121497; RUG13077 | Thomasclavelia; UMGS1071; Ruminococcus_B; Phascolarctobacterium_A_40086; Ruthenibacterium; Bacteroides_H; Holdemania; Hungatella_A |
| MT10 | 690 | 5.6 | Prevotella-Agathobacter type; markers Sutterella, Ruminococcus_C_58660 / Phocaeicola_A-poor | neutral | 1.04 (0.71-1.53) | 0.84 | Prevotella; Sutterella; Ruminococcus_C_58660; Paraprevotella; Holdemanella; Wujia; Alloprevotella; Coprococcus_A_121497 | Ruthenibacterium; Thomasclavelia; Acutalibacteraceae (unclassified genus); Intestinimonas; UBA5905; Akkermansia; UMGS1071; Phascolarctobacterium_A_40086 |

Full tables: `bugs_list_K10.md`; figure `heatmap_log2fc_K10.png`.

## phenograph (10 components; 1,337 discriminating genus-component pairs; heat map rows 103)

| component | n | % | label | UPF % energy | OR (95% CI) | q_BH | top 8 enriched | top 8 depleted |
|---|---|---|---|---|---|---|---|---|
| PG1 | 741 | 6.1 | Prevotella-Blautia_A_141781 type; markers Porphyromonas_A, Peptoniphilus_A | neutral | 0.97 (0.61-1.53) | 0.91 | Porphyromonas_A; Peptoniphilus_A; Anaerococcus; Finegoldia; Corynebacterium; Fenollaria; Anaerotignum; Ezakiella | Coprococcus_A_121497; UBA737; Avispirillum; SFLA01; RUG13077; UBA660 (unclassified genus) |
| PG2 | 1,674 | 13.7 | Bacteroides_H-Phocaeicola_A type; markers Anaerotruncus, UBA5905 / Prevotella-poor / Oscillospirales-rich | neutral | 1.17 (0.88-1.55) | 0.47 | Anaerotruncus; UBA5905; Negativibacillus; Anaerovoracaceae (unclassified genus); Ruthenibacterium; Christensenellaceae (unclassified genus); Anaeromassilibacillus; Intestinimonas | Prevotella; Paraprevotella; CAG-273; PeH17; Holdemanella; CAG-302; UBA660 (unclassified genus); Angelakisella |
| PG3 | 1,089 | 8.9 | Acinetobacter-Stenotrophomonas_A type; markers Enterococcus_H, Pseudomonas_E / Phocaeicola_A-poor | neutral | 1.13 (0.76-1.66) | 0.69 | Stenotrophomonas_A; Enterococcus_H; Acinetobacter; Pseudomonas_E; Pradoshia; Escherichia; Klebsiella | Acetatifactor; Dysosmobacter; Porcincola; Alitiscatomonas; Oscillospiraceae (unclassified genus); Roseburia_A; Lawsonibacter; Anaerovoracaceae (unclassified genus) |
| PG4 | 2,078 | 17.0 | Prevotella-Faecalibacterium type; markers Coprococcus_A_121497, CAG-273 / Akkermansia-poor | neutral | 0.76 (0.60-0.96) | 0.073 | Prevotella; Coprococcus_A_121497; CAG-273; Paraprevotella; Hominicoprocola; CAG-269; SFMI01; Ruminococcus_C_58660 | Thomasclavelia; Ruthenibacterium; Holdemania; Anaerotignum; Ruminococcus_B; Acutalibacteraceae (unclassified genus); Intestinimonas; UMGS1071 |
| PG5 | 3,243 | 26.5 | Faecalibacterium-Prevotella type; markers PeH17, RUG13077 | depleted | 0.65 (0.52-0.82) | 0.0015 | PeH17; RUG13077; SFMI01; CAG-273; Avispirillum; Aristaeellaceae (unclassified genus); Angelakisella; SFLA01 | Ruminococcus_B; Otoolea_134252 |
| PG6 | 2,559 | 20.9 | Phocaeicola_A-Bacteroides_H type; markers Ruminococcus_B, Enterocloster / Prevotella-poor / Lachnospirales-rich | enriched | 1.54 (1.22-1.95) | 0.0015 | Ruminococcus_B; Enterocloster; Blautia_A_141780; Otoolea_134252; Lawsonibacter; Thomasclavelia; Anaerotignum; Otoolea_135853 | SFMI01; CAG-273; Limivicinus; Coprococcus_A_121497; CAG-269; Hominicoprocola; PeH17; RUG13077 |
| PG7 | 557 | 4.6 | Faecalibacterium-Prevotella type; markers Peptoniphilus_A, Anaerococcus / Alistipes_A_871400-poor / Tissierellales-rich | neutral | 1.38 (0.85-2.23) | 0.44 | Peptoniphilus_A; Anaerococcus; Finegoldia; Porphyromonas_A; Fenollaria; Aedoeadaptatus; Corynebacterium; Ezakiella | CAG-508 (unclassified genus); CAG-269; SFMI01; Ruminiclostridium_E; RUG13077; PeH17; Aristaeellaceae (unclassified genus); CAG-273 |
| PG8 | 227 | 1.9 | Akkermansia-Bacteroides_H type; markers Limiplasma, Intestinimonas / Faecalibacterium-poor | neutral | 2.06 (0.96-4.44) | 0.17 | Limiplasma; Akkermansia; Intestinimonas; Hungatella_A; Ruthenibacterium; PeH17; CAG-138 (unclassified genus); Clostridium_AQ | Brotaphodocola; Agathobacter; Clostridium_R; Hominilimicola; Butyribacter; Alitiscatomonas; Agathobaculum; Acetatifactor |
| PG9 | 35 | 0.3 | Veillonella_A-Prevotella type; markers Rothia, Pauljensenia / Phocaeicola_A-poor | neutral | 2.04 (0.37-11.19) | 0.64 | Rothia; Veillonella_A; Pauljensenia; Fusobacterium_C; Haemophilus_D; Oribacterium; Streptococcus; Alloprevotella | Faecalibacterium; Bacteroides_H; Phocaeicola_A; Blautia_A_141781; Alistipes_A_871400; Parabacteroides_B; Gemmiger_A; Lachnospira |
| PG10 | 35 | 0.3 | Akkermansia-Phocaeicola_A type; markers Lactobacillus, UBA3282 / Faecalibacterium-poor | neutral | 1.53 (0.26-9.19) | 0.76 | Lactobacillus; UBA3282; Lepagella; Muribaculaceae (unclassified genus); Duncaniella; Lactococcus_A; Fimenecus; UMGS1994 | Odoribacter; Butyricimonas; Intestinibacter; Roseburia_A; Faecalibacterium |

Full tables: `bugs_list_phenograph.md`; figure `heatmap_log2fc_phenograph.png`.

## Cross-check against step 26 (mwu_log2fc_by_microbiotype.csv)

Step 25 selected K* = 10 in this cohort; the step-25 K10 assignment equals step-26 dmm_component for 100.00 % of samples.

| grouping | step-26 levels | n pairs | Spearman rho (log2FC) | max abs diff log2FC | max abs diff log10 p | note |
|---|---|---|---|---|---|---|
| final_microbiotype | UPF-high;UPF-low;neutral | 816 | 1.000000 | 2.46e-06 | 3.77e-04 | same grouping as step 26 |
| dmm_K10 | UPF-high;UPF-low;neutral | 0 |  |  |  | step 26 did not group by this variable - no comparison |

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-14-34-microbiotype-genus-signatures/genus_signatures_long.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-14-34-microbiotype-genus-signatures/component_labels.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-14-34-microbiotype-genus-signatures/bugs_list_K2.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-14-34-microbiotype-genus-signatures/bugs_list_K4.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-14-34-microbiotype-genus-signatures/bugs_list_K10.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-14-34-microbiotype-genus-signatures/bugs_list_phenograph.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_K2.png
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_K2.svg
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_K2.pdf
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_K4.png
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_K4.svg
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_K4.pdf
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_K10.png
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_K10.svg
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_K10.pdf
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_phenograph.png
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_phenograph.svg
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_phenograph.pdf
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-14-34-microbiotype-genus-signatures/crosscheck_step26.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-14-34-microbiotype-genus-signatures/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-14-34-microbiotype-genus-signatures/commands.sh
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-14-34-microbiotype-genus-signatures/report.md
