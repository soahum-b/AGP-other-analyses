# Step 34 - genus signatures ('bugs list') per microbiotype (primary cohort)

Samples 9,127; genera tested 276 (step-23 feature set; 'other' carried in shares only); ppm matrix of step 26. Per clustering: in-vs-out Mann-Whitney U, log2FC of the geometric mean of (ppm + 1), BH across all genus x component tests; discriminating = q < 0.01 and |log2FC| >= 1. UPF direction from step 29 (upf_energy, Q4 vs Q1 within FFQ protocol; enriched/depleted only when q_BH < 0.05 and CMH-protocol p < 0.05).

## dmm_K2 (2 components; 362 discriminating genus-component pairs; heat map rows 15)

| component | n | % | label | UPF % energy | OR (95% CI) | q_BH | top 8 enriched | top 8 depleted |
|---|---|---|---|---|---|---|---|---|
| MT1 | 4,600 | 50.4 | Bacteroides_H-Phocaeicola_A type; markers Ruminococcus_B / Faecalibacterium-poor | enriched | 1.46 (1.17-1.83) | 0.0011 | Ruminococcus_B; Otoolea_134252; Eggerthella | SFMI01; PeH17; RUG13077; CAG-273; Limivicinus; Angelakisella; Avispirillum; Hominicoprocola |
| MT2 | 4,527 | 49.6 | Phocaeicola_A-Faecalibacterium type; markers SFMI01, PeH17 / Oscillospirales-rich | depleted | 0.68 (0.55-0.86) | 0.0011 | SFMI01; PeH17; RUG13077; CAG-273; Limivicinus; Angelakisella; Avispirillum; Hominicoprocola | Ruminococcus_B; Otoolea_134252; Eggerthella |

Full tables: `bugs_list_K2.md`; figure `heatmap_log2fc_K2.png`.

## dmm_K4 (4 components; 576 discriminating genus-component pairs; heat map rows 38)

| component | n | % | label | UPF % energy | OR (95% CI) | q_BH | top 8 enriched | top 8 depleted |
|---|---|---|---|---|---|---|---|---|
| MT1 | 3,137 | 34.4 | Phocaeicola_A-Bacteroides_H type; markers PeH17, SFMI01 | depleted | 0.63 (0.50-0.80) | 0.00077 | PeH17; SFMI01; RUG13077; CAG-273; Aristaeellaceae (unclassified genus); Avispirillum; SFLA01; Limivicinus | Ruminococcus_B; Otoolea_134252 |
| MT2 | 2,928 | 32.1 | Phocaeicola_A-Bacteroides_H type; markers Merdimmobilis, Holdemania / Prevotella-poor | neutral | 1.28 (1.01-1.63) | 0.065 | Merdimmobilis; Holdemania; Hominimerdicola; Roseburia_A; Phocaeicola_A; Alitiscatomonas; Clostridium_R; Hominilimicola | PeH17; CAG-273; Angelakisella; CAG-302; Avispirillum; RUG13077; SFLA01; SFMI01 |
| MT3 | 2,023 | 22.2 | Bacteroides_H-Blautia_A_141781 type (not distinctive); markers Ruminococcus_B, Eggerthella / Phocaeicola_A-poor | neutral | 1.37 (1.04-1.80) | 0.053 | Ruminococcus_B; Stenotrophomonas_A; Acinetobacter; Pseudomonas_E; Eggerthella | Hominicoprocola; Faecousia; Limivicinus; SFMI01; Eubacterium_F; Vescimonas; Ruminiclostridium_E; Porcincola |
| MT4 | 1,039 | 11.4 | Prevotella-Faecalibacterium type; markers Paraprevotella, Coprococcus_A_121497 / Phocaeicola_A-poor | neutral | 0.97 (0.69-1.35) | 0.86 | Prevotella; Paraprevotella; Coprococcus_A_121497; Holdemanella; Wujia; CAG-177; CAG-273; Alloprevotella | Thomasclavelia; Ruthenibacterium; UMGS1071; Ruminococcus_B; Phascolarctobacterium_A_40086; Holdemania; Intestinimonas; Bacteroides_H |

Full tables: `bugs_list_K4.md`; figure `heatmap_log2fc_K4.png`.

## dmm_K10 (10 components; 1,326 discriminating genus-component pairs; heat map rows 78)

| component | n | % | label | UPF % energy | OR (95% CI) | q_BH | top 8 enriched | top 8 depleted |
|---|---|---|---|---|---|---|---|---|
| MT1 | 1,265 | 13.9 | Phocaeicola_A-Bacteroides_H type; markers Eubacterium_F, Acetatifactor / Prevotella-poor | neutral | 0.86 (0.62-1.19) | 0.53 | Eubacterium_F; Acetatifactor; Hominicoprocola; Parasutterella; Merdimmobilis; Roseburia_A; Phocaeicola_A; Porcincola | Prevotella; Dialister; CAG-138 (unclassified genus); CAG-177; UBA660 (unclassified genus); CAG-273; PeH17; CAG-302 |
| MT2 | 1,263 | 13.8 | Phocaeicola_A-Faecalibacterium type; markers PeH17, SFMI01 | depleted | 0.62 (0.44-0.87) | 0.031 | PeH17; SFMI01; RUG13077; Avispirillum; SFLA01; CAG-273; CAG-138 (unclassified genus); Angelakisella | Ruminococcus_B; Otoolea_134252 |
| MT3 | 1,168 | 12.8 | Phocaeicola_A-Bacteroides_H type; markers Ruminococcus_B, Otoolea_134252 / Prevotella-poor / Lachnospirales-rich | enriched | 1.60 (1.15-2.22) | 0.031 | Ruminococcus_B; Phocaeicola_A; Bacteroides_H; Otoolea_134252; Enterocloster; Blautia_A_141780; Thomasclavelia; Lawsonibacter | SFMI01; Limivicinus; CAG-273; Coprococcus_A_121497; Faecousia; Hominicoprocola; CAG-269; PeH17 |
| MT4 | 1,098 | 12.0 | Faecalibacterium-Phocaeicola_A type; markers Ruminococcus_C_58660, Coprococcus_A_121497 / Lachnospirales-rich | neutral | 1.46 (1.02-2.09) | 0.11 | Ruminococcus_C_58660; Coprococcus_A_121497; Hominisplanchenecus_A; Hominimerdicola; Butyribacter; Limivivens; Eubacterium_F; Ruminococcus_E | CAG-138 (unclassified genus); CAG-313; SFEL01; Pradoshia; Escherichia; CAG-314; QALR01; Onthocola_B |
| MT5 | 916 | 10.0 | Akkermansia-Bacteroides_H type; markers CAG-273, Pradoshia / Agathobacter-poor | neutral | 0.63 (0.41-0.95) | 0.099 | CAG-273; Pradoshia; SFMI01; CAG-269; CAG-302; CAG-508 (unclassified genus); Enterococcus_H; Escherichia | Alitiscatomonas; Enterocloster; Porcincola; Brotaphodocola; Anaerotignaceae (unclassified genus); Lawsonibacter; Laedolimicola; Merdimmobilis |
| MT6 | 823 | 9.0 | Bacteroides_H-Akkermansia type; markers Limiplasma, Intestinimonas / Prevotella-poor | neutral | 1.43 (0.99-2.06) | 0.13 | Limiplasma; Intestinimonas; Akkermansia; Aristaeellaceae (unclassified genus); CAG-138 (unclassified genus); Porcipelethomonas; DSM-8532 (unclassified genus); SFLA01 | Haemophilus_D; Agathobacter; Veillonella_A; Ruminococcus_C_58660; Coprococcus_A_121497; Hominisplanchenecus_A; Clostridium_R; Bifidobacterium |
| MT7 | 792 | 8.7 | Bacteroides_H-Faecalibacterium type; markers Ruminococcus_B, Thomasclavelia / Phocaeicola_A-poor | neutral | 0.98 (0.63-1.54) | 1 | Ruminococcus_B; Thomasclavelia; Ruthenibacterium; Holdemania; Eggerthella; Otoolea_134252; Hungatella_A; Stoquefichus | Hominicoprocola; SFMI01; CAG-273; Coprococcus_A_121497; PeH17; CAG-269; RUG13077; Limivicinus |
| MT8 | 703 | 7.7 | Prevotella-Faecalibacterium type; markers CAG-273, Angelakisella / Phocaeicola_A-poor | neutral | 0.81 (0.55-1.18) | 0.48 | Prevotella; CAG-273; Angelakisella; QALR01; PeH17; CAG-177; Avispirillum; Paraprevotella | UMGS1071; Thomasclavelia; Ruminococcus_B; Phascolarctobacterium_A_40086; Ruthenibacterium; Bacteroides_H; Holdemania; Hungatella_A |
| MT9 | 604 | 6.6 | Stenotrophomonas_A-Acinetobacter type; markers Pseudomonas_E, Ruminococcus_B / Phocaeicola_A-poor | neutral | 1.09 (0.70-1.72) | 0.9 | Stenotrophomonas_A; Acinetobacter; Pseudomonas_E; Ruminococcus_B; Enterococcus_H; Escherichia | Faecousia; Hominicoprocola; Acetatifactor; Vescimonas; Dysosmobacter; Limivicinus; Eubacterium_F; Oscillospiraceae (unclassified genus) |
| MT10 | 495 | 5.4 | Prevotella-Agathobacter type; markers Sutterella, Ruminococcus_C_58660 / Phocaeicola_A-poor | neutral | 0.93 (0.58-1.48) | 0.9 | Prevotella; Sutterella; Ruminococcus_C_58660; Paraprevotella; Holdemanella; Coprococcus_A_121497; Alloprevotella; Wujia | Ruthenibacterium; Thomasclavelia; Akkermansia; Acutalibacteraceae (unclassified genus); UBA5905; Intestinimonas; Holdemania; UMGS1071 |

Full tables: `bugs_list_K10.md`; figure `heatmap_log2fc_K10.png`.

## phenograph (11 components; 1,562 discriminating genus-component pairs; heat map rows 98)

| component | n | % | label | UPF % energy | OR (95% CI) | q_BH | top 8 enriched | top 8 depleted |
|---|---|---|---|---|---|---|---|---|
| PG1 | 2,091 | 22.9 | Prevotella-Faecalibacterium type; markers Coprococcus_A_121497, Hominicoprocola | neutral | 1.05 (0.81-1.36) | 0.74 | Coprococcus_A_121497; Hominicoprocola; Ruminococcus_C_58660; CAG-269; SFMI01; Hominisplanchenecus_A; Limivicinus; Vescimonas | Acutalibacteraceae (unclassified genus); Anaerotignum; Thomasclavelia; Ruminococcus_B; CAG-138 (unclassified genus); Intestinimonas; Holdemania; Anaerococcus |
| PG2 | 626 | 6.9 | Acinetobacter-Stenotrophomonas_A type; markers Pseudomonas_E, Pradoshia / Phocaeicola_A-poor | neutral | 0.65 (0.39-1.09) | 0.22 | Stenotrophomonas_A; Acinetobacter; Pseudomonas_E; Pradoshia; Escherichia; Enterococcus_H; Klebsiella | Enterocloster; Alitiscatomonas; Porcincola; Brotaphodocola; Lawsonibacter; Roseburia_A; Dysosmobacter; Acetatifactor |
| PG3 | 1,701 | 18.6 | Phocaeicola_A-Faecalibacterium type; markers SFMI01, PeH17 / Oscillospirales-rich | neutral | 0.78 (0.58-1.05) | 0.22 | SFMI01; PeH17; Coprococcus_A_121497; RUG13077; CAG-273; Limivicinus; Avispirillum; CAG-269 | Ruminococcus_B; Otoolea_134252 |
| PG4 | 986 | 10.8 | Prevotella-Alistipes_A_871400 type; markers CAG-138 (unclassified genus), CAG-313 | neutral | 0.87 (0.61-1.22) | 0.47 | CAG-138 (unclassified genus); CAG-313; PeH17; SFLA01; Aristaeellaceae (unclassified genus); RUG13077; CAG-314; Limiplasma | Ruminococcus_B |
| PG5 | 308 | 3.4 | Blautia_A_141781-Phocaeicola_A type; markers Anaerotignum, Evtepia | neutral | 0.52 (0.25-1.09) | 0.22 | Anaerotignum; Evtepia; Fenollaria; Porcipelethomonas; Odoribacter; Thomasclavelia; Porphyromonas_A; Holdemania | Coprococcus_A_121497; Terrisporobacter; UBA737; UBA660 (unclassified genus); SFLA01; Ruminococcus_C_58660; Intestinibacter |
| PG6 | 1,362 | 14.9 | Phocaeicola_A-Bacteroides_H type; markers Ruminococcus_B, Blautia_A_141780 / Prevotella-poor / Lachnospirales-rich | neutral | 1.51 (1.11-2.07) | 0.052 | Ruminococcus_B; Blautia_A_141780; Otoolea_134252; Thomasclavelia; Faecalimonas; Enterocloster; Eggerthella; Otoolea_135853 | SFMI01; Limivicinus; Faecousia; Hominicoprocola; CAG-273; Coprococcus_A_121497; Vescimonas; CAG-269 |
| PG7 | 488 | 5.3 | Faecalibacterium-Prevotella type; markers Peptoniphilus_A, Anaerococcus / Akkermansia-poor / Tissierellales-rich | neutral | 1.99 (1.16-3.41) | 0.052 | Peptoniphilus_A; Anaerococcus; Finegoldia; Porphyromonas_A; Fenollaria; Corynebacterium; Aedoeadaptatus; Ezakiella | CAG-508 (unclassified genus); PeH17; RUG13077; CAG-269; CAG-302; Angelakisella; SFMI01; SFLA01 |
| PG8 | 1,029 | 11.3 | Bacteroides_H-Phocaeicola_A type; markers Holdemania, Ruthenibacterium / Prevotella-poor / Oscillospirales-rich | neutral | 1.25 (0.85-1.83) | 0.45 | Holdemania; Ruthenibacterium; Thomasclavelia; Ruminococcus_B; Acutalibacteraceae (unclassified genus); Anaerotignum; Negativibacillus; Emergencia | CAG-273; SFMI01; Coprococcus_A_121497; PeH17; CAG-269; CAG-302; Angelakisella; Prevotella |
| PG9 | 335 | 3.7 | Prevotella-Faecalibacterium type; markers UBA1259, QALR01 / Phocaeicola_A-poor | neutral | 0.56 (0.36-0.89) | 0.052 | UBA1259; QALR01; PeH17; Angelakisella; Prevotella; CAG-273; Onthocola_B; Butyrivibrio_A | Phascolarctobacterium_A_40086; UMGS1071; Thomasclavelia; Ruthenibacterium; Holdemania; Odoribacter; Anaerotignum; Faecalibacillus |
| PG10 | 175 | 1.9 | Akkermansia-Bacteroides_H type; markers Limiplasma, Hungatella_A / Faecalibacterium-poor | neutral | 1.53 (0.62-3.76) | 0.46 | Limiplasma; Akkermansia; Hungatella_A; Ruthenibacterium; Intestinimonas; Clostridium_AQ; PeH17; CAG-138 (unclassified genus) | Brotaphodocola; Agathobacter; Clostridium_R; Hominilimicola; UBA3402; Butyribacter; Agathobaculum; Alitiscatomonas |
| PG11 | 26 | 0.3 | Veillonella_A-Rothia type; markers Pauljensenia, Haemophilus_D / Phocaeicola_A-poor | neutral | 3.04 (0.32-29.30) | 0.46 | Rothia; Veillonella_A; Pauljensenia; Haemophilus_D; Fusobacterium_C; Oribacterium; Streptococcus; Acetitomaculum | Faecalibacterium; Bacteroides_H; Phocaeicola_A; Blautia_A_141781; Alistipes_A_871400; Parabacteroides_B; Gemmiger_A; Agathobacter |

Full tables: `bugs_list_phenograph.md`; figure `heatmap_log2fc_phenograph.png`.

## Cross-check against step 26 (mwu_log2fc_by_microbiotype.csv)

Step 25 selected K* = 10 in this cohort; the step-25 K10 assignment equals step-26 dmm_component for 100.00 % of samples.

| grouping | step-26 levels | n pairs | Spearman rho (log2FC) | max abs diff log2FC | max abs diff log10 p | note |
|---|---|---|---|---|---|---|
| final_microbiotype | UPF-low;neutral | 552 | 1.000000 | 3.13e-06 | 4.34e-04 | same grouping as step 26 |
| dmm_K10 | UPF-low;neutral | 0 |  |  |  | step 26 did not group by this variable - no comparison |

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-34-microbiotype-genus-signatures/genus_signatures_long.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-34-microbiotype-genus-signatures/component_labels.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-34-microbiotype-genus-signatures/bugs_list_K2.md
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-34-microbiotype-genus-signatures/bugs_list_K4.md
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-34-microbiotype-genus-signatures/bugs_list_K10.md
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-34-microbiotype-genus-signatures/bugs_list_phenograph.md
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_K2.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_K2.svg
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_K2.pdf
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_K4.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_K4.svg
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_K4.pdf
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_K10.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_K10.svg
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_K10.pdf
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_phenograph.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_phenograph.svg
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-34-microbiotype-genus-signatures/heatmap_log2fc_phenograph.pdf
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-34-microbiotype-genus-signatures/crosscheck_step26.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-34-microbiotype-genus-signatures/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-34-microbiotype-genus-signatures/commands.sh
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-34-microbiotype-genus-signatures/report.md
