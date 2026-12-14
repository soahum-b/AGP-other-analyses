# Bugs list - phenograph (noabx-all cohort, n = 15,478 samples)

Per component: in-vs-out Mann-Whitney U on ppm, BH across all 268 genera x 19 components; discriminating = q < 0.01 and |log2FC| >= 1 (log2FC of the geometric mean of ppm + 1). 'mean % in/out' = mean relative abundance (% of reads) inside / outside the component; prev. = fraction of samples with the genus. UPF line: step 29, Q4 vs Q1 of UPF % energy (quartiles within FFQ protocol); direction given only when q_BH < 0.05 and CMH-on-protocol p < 0.05.

## Overview

| component | n | % of cohort | composition label | UPF % energy | n enriched / depleted | top 8 enriched, q < 0.01 (log2FC) |
|---|---|---|---|---|---|---|
| PG1 | 3,994 | 25.8 | Faecalibacterium-Prevotella type; markers Ruminiclostridium_E, SFMI01 / Oscillospirales-rich | neutral (OR 0.88, q 0.73) | 133 / 0 | Ruminiclostridium_E (+3.47); SFMI01 (+3.33); Anaerovoracaceae (unclassified genus) (+3.18); UBA5905 (+3.17); Anaerotruncus (+3.16); Faecousia (+3.09); Aristaeellaceae (unclassified genus) (+3.01); Eubacterium_J (+2.99) |
| PG2 | 1,596 | 10.3 | Bifidobacterium-Acinetobacter type; markers Enterococcus_H, Pradoshia / Phocaeicola_A-poor | neutral (OR 0.99, q 1) | 6 / 186 | Enterococcus_H (+2.80); Acinetobacter (+2.70); Pradoshia (+2.53); Pseudomonas_E (+2.38); Escherichia (+2.28); Klebsiella (+1.49); Bifidobacterium (+0.48) |
| PG3 | 2,837 | 18.3 | Prevotella-Faecalibacterium type; markers Coprococcus_A_121497, Ruminococcus_C_58660 | neutral (OR 0.98, q 1) | 34 / 45 | Coprococcus_A_121497 (+4.77); Ruminococcus_C_58660 (+3.41); Hominicoprocola (+3.22); CAG-269 (+2.94); SFMI01 (+2.88); CAG-273 (+2.48); Limivicinus (+2.31); Prevotella (+2.11) |
| PG4 | 1,804 | 11.7 | Prevotella-Faecalibacterium type; markers PeH17, CAG-313 | depleted (OR 0.48, q 3.5e-07) | 154 / 7 | PeH17 (+7.70); CAG-313 (+6.84); CAG-273 (+6.77); RUG13077 (+6.63); Avispirillum (+6.57); SFLA01 (+6.38); Angelakisella (+6.21); UBA660 (unclassified genus) (+6.20) |
| PG5 | 3,749 | 24.2 | Phocaeicola_A-Bacteroides_H type; markers Ruminococcus_B, Enterocloster / Prevotella-poor / Lachnospirales-rich | enriched (OR 1.55, q 0.00036) | 13 / 129 | Ruminococcus_B (+3.24); Enterocloster (+2.03); Lawsonibacter (+1.91); Otoolea_134252 (+1.70); Alitiscatomonas (+1.50); Anaerotignum (+1.48); Thomasclavelia (+1.43); Blautia_A_141780 (+1.43) |
| PG6 | 360 | 2.3 | Akkermansia-Bacteroides_H type; markers Limiplasma, PeH17 / Faecalibacterium-poor | neutral (OR 2.21, q 0.062) | 66 / 58 | Limiplasma (+6.98); Akkermansia (+6.17); PeH17 (+6.16); CAG-138 (unclassified genus) (+5.63); Intestinimonas (+5.47); Hungatella_A (+5.11); Ruthenibacterium (+4.95); Fimivivens (+4.45) |
| PG7 | 538 | 3.5 | Prevotella-Agathobacter type; markers Peptoniphilus_A, Anaerococcus / Alistipes_A_871400-poor / Tissierellales-rich | neutral (OR 2.00, q 0.062) | 38 / 96 | Peptoniphilus_A (+9.54); Anaerococcus (+9.53); Finegoldia (+8.87); Porphyromonas_A (+8.80); Fenollaria (+8.61); Aedoeadaptatus (+7.84); Ezakiella (+7.42); Murdochiella (+7.01) |
| PG8 | 54 | 0.3 | Streptococcus-Veillonella_A type; markers Rothia, Neisseria / Phocaeicola_A-poor | neutral (OR 1.35, q 1) | 14 / 211 | Rothia (+15.02); Neisseria (+12.72); Veillonella_A (+12.18); Pauljensenia (+11.31); Fusobacterium_C (+11.30); Haemophilus_D (+10.15); Oribacterium (+9.50); Streptococcus (+8.87) |
| PG9 | 29 | 0.2 | Bacteroides_H-Faecalibacterium type; markers CAG-196, Stercorousia | neutral (OR 2.02, q 1) | 64 / 43 | CAG-196 (+8.97); Stercorousia (+8.08); Odoribacter (+7.64); Scatocola (+7.20); Limenecus (+7.01); Otoolea_134252 (+6.93); Holdemania (+5.79); Intestinimonas (+5.74) |
| PG10 | 36 | 0.2 | Phocaeicola_A-Akkermansia type; markers CAG-267, CAJLXD01 / Prevotella-poor | not tested | 95 / 37 | CAG-267 (+11.20); CAJLXD01 (+10.05); Otoolea_135853 (+8.12); Faecalimonas (+7.89); Longicatena (+7.81); Ruminococcus_B (+7.58); Wujia (+7.22); Acutalibacteraceae (unclassified genus) (+6.56) |
| PG11 | 52 | 0.3 | Phocaeicola_A-Agathobacter type; markers Haemophilus_D, Parasutterella / Alistipes_A_871400-poor / Lachnospirales-rich | neutral (OR 3.03, q 1) | 50 / 110 | Haemophilus_D (+6.36); Parasutterella (+6.27); Dialister (+6.12); Veillonella_A (+5.64); Otoolea_135853 (+5.41); Otoolea_134252 (+5.34); Hominisplanchenecus_A (+4.81); Ruminococcus_B (+4.79) |
| PG12 | 16 | 0.1 | Alistipes_A_871400-Agathobacter type; markers 51-20, Wujia | not tested | 67 / 10 | 51-20 (+12.01); Wujia (+9.81); CAG-274 (+8.07); Blautia_A_141780 (+7.87); Ruminococcus_C_58660 (+7.75); Oxalobacter (+7.49); Odoribacter (+7.46); Anaerotignum (+7.35) |
| PG13 | 22 | 0.1 | Agathobacter-Phocaeicola_A type; markers Phascolarctobacterium_A_39470, Paraprevotella | neutral (OR 0.34, q 1) | 49 / 25 | Phascolarctobacterium_A_39470 (+12.15); Paraprevotella (+10.62); Holdemanella (+8.77); G11 (+6.21); Fimenecus (+5.96); Coprococcus_A_121497 (+5.85); Ruminococcus_C_58660 (+5.45); UBA4285 (+5.22) |
| PG14 | 179 | 1.2 | Phocaeicola_A-Alistipes_A_871400 type; markers Wujia, Fimenecus | neutral (OR 0.34, q 1) | 126 / 63 | Wujia (+10.67); Fimenecus (+10.36); Porcipelethomonas (+10.16); Pseudoruminococcus (+9.87); CAG-196 (+9.24); CAG-267 (+8.89); Angelakisella (+8.23); Butyricicoccaceae (unclassified genus) (+8.02) |
| PG15 | 140 | 0.9 | Phocaeicola_A-Lachnospira type; markers Wujia, Porcipelethomonas | neutral (OR 2.02, q 1) | 122 / 70 | Wujia (+9.75); Porcipelethomonas (+9.57); CAG-267 (+9.51); Pseudoruminococcus (+9.39); CAG-196 (+8.88); Angelakisella (+8.48); CAG-314 (+8.18); CAG-138 (unclassified genus) (+8.02) |
| PG16 | 14 | 0.1 | Paraprevotella-CAG-267 type; markers CAJLXD01, Huintestinicola / Prevotella-poor | not tested | 79 / 5 | CAG-267 (+13.66); Paraprevotella (+12.00); CAJLXD01 (+11.27); Huintestinicola (+9.95); Wujia (+9.48); Butyrivibrio_A (+9.48); G11 (+9.41); COE1 (+9.20) |
| PG17 | 14 | 0.1 | Parabacteroides_B-Phocaeicola_A type; markers Scatocola, CAG-177 | not tested | 68 / 4 | Scatocola (+10.62); CAG-177 (+10.51); Fenollaria (+9.80); Murdochiella (+9.80); Campylobacter_B (+9.49); Lepagella (+9.49); CAG-196 (+9.48); Butyricimonas (+8.73) |
| PG18 | 36 | 0.2 | Akkermansia-Lactobacillus type; markers UBA3282, Lepagella / Faecalibacterium-poor | neutral (OR 1.52, q 1) | 68 / 5 | Lactobacillus (+12.56); UBA3282 (+12.54); Lepagella (+12.53); Muribaculaceae (unclassified genus) (+11.92); Duncaniella (+10.28); Lactococcus_A (+9.46); Fimenecus (+8.55); Acutalibacter (+7.82) |
| PG19 | 8 | 0.1 | Phocaeicola_A-Agathobacter type; markers Catenibacterium, Wujia / Akkermansia-poor | not tested | 29 / 4 | Catenibacterium (+10.96); Wujia (+10.10); Paraprevotella (+10.09); Holdemanella (+9.98); UBA660 (unclassified genus) (+8.16); CAG-274 (+6.93); Butyrivibrio_A (+6.91); Anaerotignum (+6.86) |

## PG1 - Faecalibacterium-Prevotella type; markers Ruminiclostridium_E, SFMI01 / Oscillospirales-rich

n = 3,994 (25.8 % of the cohort). UPF-neutral: OR Q4 vs Q1 0.88 (0.71-1.10), q_BH 0.73, CMH-protocol p 0.28, n 410.

### Top 15 enriched genera (133 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminiclostridium_E | Ruminococcaceae | +3.47 | 0.94 | 0.51 | 84% | 56% | 1.0e-208 |
| SFMI01 | Aristaeellaceae | +3.33 | 1.64 | 0.92 | 84% | 58% | 2.7e-174 |
| Anaerovoracaceae (unclassified genus) | Anaerovoracaceae | +3.18 | 0.13 | 0.07 | 92% | 61% | 2.3e-268 |
| UBA5905 | Acutalibacteraceae | +3.17 | 0.09 | 0.05 | 85% | 51% | 1.8e-265 |
| Anaerotruncus | Ruminococcaceae | +3.16 | 0.07 | 0.03 | 84% | 50% | 3.9e-290 |
| Faecousia | Oscillospiraceae | +3.09 | 1.20 | 0.74 | 99% | 81% | 9.0e-270 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | +3.01 | 0.07 | 0.06 | 75% | 40% | 2.5e-212 |
| Eubacterium_J | Lachnospiraceae | +2.99 | 0.17 | 0.09 | 76% | 45% | 1.6e-205 |
| Christensenellaceae (unclassified genus) | Christensenellaceae | +2.88 | 0.05 | 0.02 | 77% | 44% | 3.0e-252 |
| RUG13077 | CAG-272 | +2.87 | 0.09 | 0.07 | 72% | 40% | 1.7e-187 |
| Limivicinus | Oscillospiraceae | +2.86 | 0.63 | 0.43 | 91% | 68% | 7.2e-149 |
| Negativibacillus | Ruminococcaceae | +2.73 | 0.13 | 0.06 | 72% | 44% | 2.9e-191 |
| Ruminococcaceae (unclassified genus) | Ruminococcaceae | +2.70 | 0.11 | 0.10 | 84% | 54% | 5.9e-169 |
| Christensenellales (unclassified genus) |  | +2.69 | 0.06 | 0.05 | 76% | 43% | 1.1e-187 |
| Hominicoprocola | Oscillospiraceae | +2.66 | 1.07 | 0.67 | 89% | 71% | 4.8e-165 |

### Top 15 depleted genera (0 discriminating genera depleted in total)

(none)

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 12.25 | 10.36 | 13.79 | 99% | +0.41 | 9.3e-01 |
| Bacteroides_H | Bacteroidaceae | 11.40 | 9.47 | 12.85 | 100% | +0.31 | 9.1e-01 |
| Faecalibacterium | Ruminococcaceae | 8.28 | 6.64 | 6.81 | 100% | +0.86 | 4.9e-62 |
| Prevotella | Bacteroidaceae | 3.82 | 0.23 | 6.62 | 86% | +0.63 | 1.1e-04 |
| Alistipes_A_871400 | Rikenellaceae | 3.45 | 2.41 | 2.75 | 100% | +1.49 | 9.8e-88 |
| Agathobacter | Lachnospiraceae | 2.93 | 1.54 | 2.81 | 97% | +0.69 | 1.6e-11 |
| Blautia_A_141781 | Lachnospiraceae | 2.86 | 2.20 | 2.56 | 100% | +0.54 | 1.2e-43 |
| Akkermansia | Akkermansiaceae | 2.45 | 0.45 | 2.27 | 88% | +2.46 | 5.3e-86 |
| Parabacteroides_B | Tannerellaceae | 2.41 | 1.74 | 2.33 | 98% | +0.90 | 1.9e-24 |
| Gemmiger_A | Ruminococcaceae | 2.32 | 1.60 | 1.95 | 98% | +1.12 | 8.0e-70 |

## PG2 - Bifidobacterium-Acinetobacter type; markers Enterococcus_H, Pradoshia / Phocaeicola_A-poor

n = 1,596 (10.3 % of the cohort). UPF-neutral: OR Q4 vs Q1 0.99 (0.70-1.41), q_BH 1, CMH-protocol p 0.96, n 137.

### Top 15 enriched genera (6 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Enterococcus_H | Enterococcaceae | +2.80 | 0.76 | 0.12 | 51% | 32% | 1.1e-86 |
| Acinetobacter | Moraxellaceae | +2.70 | 4.01 | 0.16 | 30% | 15% | 1.2e-69 |
| Pradoshia | EAG3 | +2.53 | 0.71 | 0.13 | 34% | 16% | 2.1e-82 |
| Pseudomonas_E | Pseudomonadaceae | +2.38 | 1.50 | 0.09 | 31% | 16% | 1.5e-72 |
| Escherichia | Enterobacteriaceae_A | +2.28 | 2.14 | 0.28 | 51% | 36% | 1.7e-58 |
| Klebsiella | Enterobacteriaceae_A | +1.49 | 0.43 | 0.06 | 28% | 14% | 2.1e-54 |

### Top 15 depleted genera (186 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Acetatifactor | Lachnospiraceae | -6.69 | 0.16 | 0.91 | 38% | 89% | 0.0e+00 |
| Alitiscatomonas | Lachnospiraceae | -6.54 | 0.06 | 0.26 | 33% | 90% | 0.0e+00 |
| Porcincola | Lachnospiraceae | -6.45 | 0.01 | 0.13 | 13% | 76% | 0.0e+00 |
| Dysosmobacter | Oscillospiraceae | -6.36 | 0.11 | 0.47 | 46% | 95% | 0.0e+00 |
| Roseburia_A | Lachnospiraceae | -5.89 | 0.18 | 0.96 | 49% | 92% | 0.0e+00 |
| Oscillospiraceae (unclassified genus) | Oscillospiraceae | -5.64 | 0.03 | 0.13 | 26% | 83% | 0.0e+00 |
| Coprococcus_A_187866 | Lachnospiraceae | -5.46 | 0.04 | 0.15 | 33% | 86% | 0.0e+00 |
| Lawsonibacter | Oscillospiraceae | -5.40 | 0.14 | 0.33 | 47% | 94% | 1.2e-293 |
| Brotaphodocola | Lachnospiraceae | -5.23 | 0.07 | 0.16 | 32% | 83% | 6.8e-282 |
| Eisenbergiella | Lachnospiraceae | -5.17 | 0.09 | 0.28 | 38% | 85% | 1.9e-262 |
| Anaerovoracaceae (unclassified genus) | Anaerovoracaceae | -5.09 | 0.03 | 0.10 | 21% | 74% | 1.2e-274 |
| Faecousia | Oscillospiraceae | -5.06 | 0.28 | 0.93 | 53% | 89% | 6.7e-256 |
| Clostridium_R | Lachnospiraceae | -5.03 | 0.06 | 0.18 | 31% | 79% | 3.3e-255 |
| Butyribacter | Lachnospiraceae | -4.94 | 0.02 | 0.15 | 19% | 67% | 7.1e-261 |
| Enterocloster | Lachnospiraceae | -4.93 | 0.28 | 0.34 | 48% | 93% | 1.4e-227 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Bacteroides_H | Bacteroidaceae | 11.38 | 6.18 | 12.60 | 97% | -1.22 | 1.3e-34 |
| Phocaeicola_A | Bacteroidaceae | 10.44 | 4.52 | 13.73 | 95% | -1.72 | 1.2e-78 |
| Bifidobacterium | Bifidobacteriaceae | 4.04 | 0.33 | 0.97 | 75% | +0.48 | 2.8e-12 |
| Acinetobacter | Moraxellaceae | 4.01 | 0.00 | 0.16 | 30% | +2.70 | 1.2e-69 |
| Faecalibacterium | Ruminococcaceae | 3.10 | 1.33 | 7.66 | 89% | -3.13 | 9.6e-292 |
| Prevotella | Bacteroidaceae | 2.58 | 0.03 | 6.28 | 57% | -3.76 | 9.0e-96 |
| Blautia_A_141781 | Lachnospiraceae | 2.48 | 1.14 | 2.66 | 95% | -1.43 | 3.9e-70 |
| Akkermansia | Akkermansiaceae | 2.43 | 0.06 | 2.30 | 60% | -1.98 | 3.7e-28 |
| Parabacteroides_B | Tannerellaceae | 2.18 | 0.84 | 2.37 | 85% | -1.96 | 3.0e-54 |
| Escherichia | Enterobacteriaceae_A | 2.14 | 0.01 | 0.28 | 51% | +2.28 | 1.7e-58 |

## PG3 - Prevotella-Faecalibacterium type; markers Coprococcus_A_121497, Ruminococcus_C_58660

n = 2,837 (18.3 % of the cohort). UPF-neutral: OR Q4 vs Q1 0.98 (0.78-1.24), q_BH 1, CMH-protocol p 0.94, n 374.

### Top 15 enriched genera (34 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Coprococcus_A_121497 | Lachnospiraceae | +4.77 | 1.04 | 0.45 | 80% | 44% | 4.3e-291 |
| Ruminococcus_C_58660 | Ruminococcaceae | +3.41 | 0.28 | 0.14 | 70% | 41% | 1.9e-185 |
| Hominicoprocola | Oscillospiraceae | +3.22 | 0.99 | 0.73 | 96% | 71% | 8.9e-94 |
| CAG-269 | CAG-508 | +2.94 | 1.23 | 0.70 | 85% | 64% | 5.8e-119 |
| SFMI01 | Aristaeellaceae | +2.88 | 1.57 | 1.01 | 82% | 61% | 2.5e-103 |
| CAG-273 | CAG-508 | +2.48 | 0.82 | 0.61 | 69% | 49% | 1.2e-67 |
| Limivicinus | Oscillospiraceae | +2.31 | 0.55 | 0.47 | 91% | 70% | 2.2e-47 |
| Prevotella | Bacteroidaceae | +2.11 | 13.62 | 4.17 | 84% | 79% | 1.9e-71 |
| Ruminococcus_E | Acutalibacteraceae | +1.90 | 1.37 | 1.02 | 86% | 73% | 2.0e-45 |
| Vescimonas | Oscillospiraceae | +1.89 | 1.08 | 1.15 | 98% | 82% | 4.1e-20 |
| Onthenecus | Aristaeellaceae | +1.88 | 0.22 | 0.20 | 91% | 72% | 1.2e-29 |
| Faecousia | Oscillospiraceae | +1.72 | 0.77 | 0.88 | 98% | 83% | 2.6e-13 |
| Eubacterium_F | Lachnospiraceae | +1.71 | 0.28 | 0.20 | 81% | 67% | 5.1e-51 |
| Wujia | Lachnospiraceae | +1.69 | 0.44 | 0.33 | 46% | 33% | 1.3e-45 |
| Haemophilus_D | Pasteurellaceae | +1.66 | 0.24 | 0.19 | 61% | 48% | 7.4e-62 |

### Top 15 depleted genera (45 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | -2.44 | 0.02 | 0.15 | 14% | 38% | 2.6e-138 |
| Anaerotignum | Anaerotignaceae | -2.33 | 0.02 | 0.10 | 19% | 42% | 2.1e-113 |
| Thomasclavelia | Coprobacillaceae | -2.32 | 0.03 | 0.09 | 35% | 58% | 1.2e-120 |
| Intestinimonas | Oscillospiraceae | -2.13 | 0.02 | 0.06 | 27% | 50% | 5.0e-110 |
| Acutalibacteraceae (unclassified genus) | Acutalibacteraceae | -2.05 | 0.05 | 0.12 | 42% | 62% | 2.9e-99 |
| Anaerotignaceae (unclassified genus) | Anaerotignaceae | -1.97 | 0.02 | 0.04 | 37% | 58% | 1.3e-94 |
| CAG-138 (unclassified genus) | CAG-138 | -1.86 | 0.02 | 0.11 | 11% | 29% | 9.3e-89 |
| Ruthenibacterium | Ruminococcaceae | -1.78 | 0.06 | 0.17 | 58% | 73% | 1.8e-74 |
| Faecalimonas | Lachnospiraceae | -1.62 | 0.02 | 0.16 | 13% | 29% | 5.2e-73 |
| Negativibacillus | Ruminococcaceae | -1.59 | 0.04 | 0.09 | 39% | 54% | 4.6e-56 |
| Holdemania | Erysipelotrichaceae | -1.59 | 0.01 | 0.03 | 35% | 52% | 2.1e-67 |
| Phascolarctobacterium_A_40086 | Acidaminococcaceae | -1.58 | 0.47 | 0.60 | 48% | 60% | 3.5e-31 |
| Otoolea_134252 | Lachnospiraceae | -1.54 | 0.00 | 0.02 | 6% | 24% | 1.8e-97 |
| Porcipelethomonas | Ruminococcaceae | -1.53 | 0.06 | 0.16 | 16% | 30% | 3.2e-50 |
| Odoribacter | Marinifilaceae | -1.48 | 0.04 | 0.09 | 26% | 40% | 3.1e-46 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Prevotella | Bacteroidaceae | 13.62 | 0.65 | 4.17 | 84% | +2.11 | 1.9e-71 |
| Phocaeicola_A | Bacteroidaceae | 11.75 | 9.24 | 13.76 | 99% | -0.02 | 3.7e-11 |
| Bacteroides_H | Bacteroidaceae | 9.96 | 7.37 | 13.04 | 100% | -0.38 | 5.6e-41 |
| Faecalibacterium | Ruminococcaceae | 7.87 | 5.96 | 7.04 | 100% | +0.72 | 1.3e-15 |
| Agathobacter | Lachnospiraceae | 3.43 | 1.71 | 2.71 | 98% | +1.16 | 4.6e-33 |
| Alistipes_A_871400 | Rikenellaceae | 2.71 | 1.72 | 2.98 | 97% | +0.34 | 6.3e-02 |
| Gemmiger_A | Ruminococcaceae | 2.36 | 1.40 | 1.97 | 99% | +1.12 | 1.2e-21 |
| Blautia_A_141781 | Lachnospiraceae | 2.36 | 1.78 | 2.70 | 100% | +0.06 | 6.3e-05 |
| Parabacteroides_B | Tannerellaceae | 1.76 | 1.20 | 2.49 | 97% | -0.07 | 8.3e-32 |
| SFMI01 | Aristaeellaceae | 1.57 | 0.32 | 1.01 | 82% | +2.88 | 2.5e-103 |

## PG4 - Prevotella-Faecalibacterium type; markers PeH17, CAG-313

n = 1,804 (11.7 % of the cohort). UPF-low (Q4 depleted): OR Q4 vs Q1 0.48 (0.37-0.62), q_BH 3.5e-07, CMH-protocol p 1.3e-08, n 295.

### Top 15 enriched genera (154 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| PeH17 | CAG-138 | +7.70 | 0.80 | 0.19 | 95% | 34% | 0.0e+00 |
| CAG-313 | CAG-313 | +6.84 | 0.45 | 0.05 | 80% | 19% | 0.0e+00 |
| CAG-273 | CAG-508 | +6.77 | 1.65 | 0.52 | 94% | 47% | 0.0e+00 |
| RUG13077 | CAG-272 | +6.63 | 0.30 | 0.05 | 97% | 42% | 0.0e+00 |
| Avispirillum | CAG-272 | +6.57 | 0.16 | 0.03 | 92% | 30% | 0.0e+00 |
| SFLA01 | CAG-382 | +6.38 | 0.13 | 0.02 | 89% | 28% | 0.0e+00 |
| Angelakisella | Ruminococcaceae | +6.21 | 0.33 | 0.10 | 88% | 32% | 0.0e+00 |
| UBA660 (unclassified genus) | UBA660 | +6.20 | 0.28 | 0.06 | 81% | 26% | 0.0e+00 |
| CAG-177 | Acutalibacteraceae | +5.95 | 0.52 | 0.15 | 74% | 23% | 0.0e+00 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | +5.91 | 0.20 | 0.04 | 95% | 43% | 0.0e+00 |
| UBA737 | Acutalibacteraceae | +5.84 | 0.16 | 0.03 | 84% | 28% | 0.0e+00 |
| CAG-508 (unclassified genus) | CAG-508 | +5.73 | 1.00 | 0.36 | 88% | 44% | 0.0e+00 |
| CAG-302 | UBA660 | +5.67 | 0.38 | 0.18 | 77% | 26% | 0.0e+00 |
| SFMI01 | Aristaeellaceae | +5.60 | 2.18 | 0.97 | 98% | 60% | 4.9e-292 |
| UBA1259 | Borkfalkiaceae | +5.58 | 0.15 | 0.01 | 69% | 13% | 0.0e+00 |

### Top 15 depleted genera (7 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | -2.16 | 0.04 | 0.14 | 16% | 36% | 1.3e-72 |
| Otoolea_134252 | Lachnospiraceae | -1.50 | 0.00 | 0.02 | 6% | 22% | 2.6e-62 |
| Thomasclavelia | Coprobacillaceae | -1.38 | 0.03 | 0.08 | 44% | 55% | 2.5e-37 |
| UMGS1071 | Acutalibacteraceae | -1.28 | 0.04 | 0.07 | 53% | 63% | 6.9e-37 |
| Eggerthella | Eggerthellaceae | -1.24 | 0.00 | 0.01 | 9% | 22% | 1.2e-41 |
| Otoolea_135853 | Lachnospiraceae | -1.10 | 0.00 | 0.02 | 7% | 19% | 4.8e-36 |
| Hungatella_A | Lachnospiraceae | -1.06 | 0.02 | 0.05 | 15% | 26% | 1.7e-25 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Prevotella | Bacteroidaceae | 8.85 | 1.81 | 5.51 | 93% | +3.24 | 3.8e-110 |
| Phocaeicola_A | Bacteroidaceae | 7.48 | 6.05 | 14.17 | 100% | -0.57 | 6.8e-118 |
| Faecalibacterium | Ruminococcaceae | 7.05 | 5.83 | 7.21 | 100% | +0.63 | 8.8e-06 |
| Bacteroides_H | Bacteroidaceae | 6.71 | 5.23 | 13.24 | 100% | -0.83 | 1.0e-146 |
| Alistipes_A_871400 | Rikenellaceae | 3.11 | 2.11 | 2.91 | 99% | +0.84 | 3.5e-08 |
| Vescimonas | Oscillospiraceae | 2.33 | 1.78 | 0.98 | 100% | +3.68 | 8.0e-308 |
| SFMI01 | Aristaeellaceae | 2.18 | 0.88 | 0.97 | 98% | +5.60 | 4.9e-292 |
| Akkermansia | Akkermansiaceae | 2.16 | 0.66 | 2.34 | 88% | +2.36 | 1.6e-52 |
| Faecousia | Oscillospiraceae | 2.03 | 1.55 | 0.70 | 100% | +3.97 | 0.0e+00 |
| Blautia_A_141781 | Lachnospiraceae | 1.80 | 1.43 | 2.75 | 100% | -0.30 | 1.1e-50 |

## PG5 - Phocaeicola_A-Bacteroides_H type; markers Ruminococcus_B, Enterocloster / Prevotella-poor / Lachnospirales-rich

n = 3,749 (24.2 % of the cohort). UPF-high (Q4 enriched): OR Q4 vs Q1 1.55 (1.25-1.92), q_BH 0.00036, CMH-protocol p 6e-05, n 463.

### Top 15 enriched genera (13 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | +3.24 | 0.23 | 0.10 | 56% | 26% | 2.0e-291 |
| Enterocloster | Lachnospiraceae | +2.03 | 0.58 | 0.26 | 95% | 86% | 4.9e-271 |
| Lawsonibacter | Oscillospiraceae | +1.91 | 0.53 | 0.24 | 96% | 87% | 2.6e-276 |
| Otoolea_134252 | Lachnospiraceae | +1.70 | 0.03 | 0.01 | 34% | 16% | 4.5e-139 |
| Alitiscatomonas | Lachnospiraceae | +1.50 | 0.33 | 0.21 | 91% | 82% | 5.5e-101 |
| Anaerotignum | Anaerotignaceae | +1.48 | 0.16 | 0.06 | 46% | 35% | 3.3e-58 |
| Thomasclavelia | Coprobacillaceae | +1.43 | 0.11 | 0.07 | 63% | 51% | 4.5e-65 |
| Blautia_A_141780 | Lachnospiraceae | +1.43 | 0.12 | 0.07 | 51% | 38% | 2.3e-53 |
| Holdemania | Erysipelotrichaceae | +1.42 | 0.04 | 0.02 | 59% | 46% | 4.4e-87 |
| Otoolea_135853 | Lachnospiraceae | +1.28 | 0.04 | 0.01 | 27% | 15% | 9.2e-80 |
| Eggerthella | Eggerthellaceae | +1.27 | 0.02 | 0.01 | 31% | 17% | 3.3e-83 |
| Bacteroides_H | Bacteroidaceae | +1.18 | 19.10 | 10.36 | 99% | 99% | 0.0e+00 |
| Hungatella_A | Lachnospiraceae | +1.04 | 0.06 | 0.05 | 33% | 22% | 1.5e-45 |

### Top 15 depleted genera (129 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| SFMI01 | Aristaeellaceae | -6.91 | 0.16 | 1.41 | 25% | 77% | 0.0e+00 |
| CAG-273 | CAG-508 | -6.15 | 0.08 | 0.83 | 16% | 64% | 0.0e+00 |
| Coprococcus_A_121497 | Lachnospiraceae | -5.65 | 0.12 | 0.69 | 17% | 62% | 0.0e+00 |
| CAG-269 | CAG-508 | -5.53 | 0.33 | 0.95 | 36% | 78% | 0.0e+00 |
| Limivicinus | Oscillospiraceae | -5.49 | 0.11 | 0.61 | 42% | 84% | 0.0e+00 |
| PeH17 | CAG-138 | -5.36 | 0.01 | 0.34 | 5% | 53% | 0.0e+00 |
| RUG13077 | CAG-272 | -4.95 | 0.01 | 0.10 | 10% | 60% | 0.0e+00 |
| Hominicoprocola | Oscillospiraceae | -4.83 | 0.40 | 0.90 | 49% | 84% | 0.0e+00 |
| Angelakisella | Ruminococcaceae | -4.48 | 0.01 | 0.16 | 7% | 49% | 0.0e+00 |
| Ruminiclostridium_E | Ruminococcaceae | -4.40 | 0.24 | 0.74 | 36% | 72% | 0.0e+00 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | -4.37 | 0.01 | 0.08 | 15% | 60% | 0.0e+00 |
| Faecousia | Oscillospiraceae | -4.29 | 0.23 | 1.06 | 69% | 91% | 0.0e+00 |
| Vescimonas | Oscillospiraceae | -4.27 | 0.36 | 1.38 | 66% | 90% | 0.0e+00 |
| CAG-508 (unclassified genus) | CAG-508 | -4.17 | 0.09 | 0.54 | 22% | 57% | 7.9e-305 |
| CAG-302 | UBA660 | -3.99 | 0.02 | 0.26 | 4% | 40% | 0.0e+00 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 20.49 | 19.08 | 11.12 | 97% | +0.91 | 0.0e+00 |
| Bacteroides_H | Bacteroidaceae | 19.10 | 16.78 | 10.36 | 99% | +1.18 | 0.0e+00 |
| Faecalibacterium | Ruminococcaceae | 8.05 | 5.90 | 6.91 | 98% | +0.24 | 7.2e-12 |
| Agathobacter | Lachnospiraceae | 3.49 | 1.67 | 2.64 | 93% | +0.29 | 7.4e-19 |
| Parabacteroides_B | Tannerellaceae | 3.06 | 1.98 | 2.13 | 91% | -0.13 | 1.3e-42 |
| Blautia_A_141781 | Lachnospiraceae | 3.04 | 2.21 | 2.51 | 100% | +0.51 | 8.5e-38 |
| Prevotella | Bacteroidaceae | 3.04 | 0.05 | 6.81 | 70% | -3.19 | 5.7e-203 |
| Alistipes_A_871400 | Rikenellaceae | 2.69 | 1.58 | 3.01 | 92% | -0.67 | 1.6e-14 |
| Gemmiger_A | Ruminococcaceae | 1.88 | 1.02 | 2.10 | 88% | -1.27 | 1.8e-28 |
| Akkermansia | Akkermansiaceae | 1.80 | 0.02 | 2.48 | 58% | -3.04 | 5.4e-138 |

## PG6 - Akkermansia-Bacteroides_H type; markers Limiplasma, PeH17 / Faecalibacterium-poor

n = 360 (2.3 % of the cohort). UPF-neutral: OR Q4 vs Q1 2.21 (1.14-4.30), q_BH 0.062, CMH-protocol p 0.026, n 41.

### Top 15 enriched genera (66 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Limiplasma | Aristaeellaceae | +6.98 | 0.44 | 0.05 | 95% | 40% | 5.5e-174 |
| Akkermansia | Akkermansiaceae | +6.17 | 16.01 | 1.99 | 94% | 74% | 1.0e-110 |
| PeH17 | CAG-138 | +6.16 | 1.48 | 0.23 | 80% | 41% | 1.0e-97 |
| CAG-138 (unclassified genus) | CAG-138 | +5.63 | 0.60 | 0.08 | 71% | 25% | 1.1e-108 |
| Intestinimonas | Oscillospiraceae | +5.47 | 0.30 | 0.04 | 87% | 44% | 2.0e-117 |
| Hungatella_A | Lachnospiraceae | +5.11 | 0.55 | 0.04 | 65% | 24% | 1.1e-98 |
| Ruthenibacterium | Ruminococcaceae | +4.95 | 1.00 | 0.13 | 97% | 70% | 1.6e-111 |
| Fimivivens | Ruminococcaceae | +4.45 | 0.07 | 0.01 | 62% | 16% | 5.1e-132 |
| SFLA01 | CAG-382 | +4.25 | 0.10 | 0.04 | 76% | 34% | 3.4e-68 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | +4.24 | 0.18 | 0.06 | 85% | 48% | 3.1e-67 |
| CAG-314 | CAG-314 | +4.07 | 0.32 | 0.05 | 54% | 18% | 3.7e-76 |
| DSM-8532 (unclassified genus) |  | +3.99 | 0.09 | 0.01 | 54% | 16% | 3.5e-96 |
| Aphodomorpha | CAG-138 | +3.92 | 0.44 | 0.04 | 43% | 10% | 5.5e-93 |
| SFEL01 | CAG-138 | +3.79 | 0.64 | 0.08 | 44% | 18% | 1.5e-48 |
| Desulfovibrio | Desulfovibrionaceae | +3.79 | 0.30 | 0.11 | 68% | 37% | 1.6e-41 |

### Top 15 depleted genera (58 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Brotaphodocola | Lachnospiraceae | -4.66 | 0.04 | 0.16 | 37% | 79% | 2.9e-66 |
| Agathobacter | Lachnospiraceae | -4.34 | 0.70 | 2.89 | 77% | 94% | 1.3e-74 |
| Clostridium_R | Lachnospiraceae | -4.25 | 0.03 | 0.17 | 39% | 75% | 4.3e-57 |
| Hominilimicola | UBA1381 | -3.95 | 0.05 | 0.22 | 53% | 84% | 9.5e-60 |
| Agathobaculum | Butyricicoccaceae | -3.78 | 0.04 | 0.21 | 59% | 86% | 1.6e-71 |
| Alitiscatomonas | Lachnospiraceae | -3.59 | 0.07 | 0.24 | 61% | 85% | 1.4e-63 |
| UBA3402 | Lachnospiraceae | -3.51 | 0.02 | 0.05 | 21% | 57% | 4.9e-43 |
| Butyribacter | Lachnospiraceae | -3.43 | 0.03 | 0.13 | 31% | 63% | 7.2e-35 |
| Haemophilus_D | Pasteurellaceae | -3.40 | 0.01 | 0.21 | 20% | 52% | 1.2e-35 |
| Porcincola | Lachnospiraceae | -3.27 | 0.05 | 0.12 | 43% | 71% | 5.1e-41 |
| Veillonella_A | Veillonellaceae | -3.24 | 0.01 | 0.14 | 10% | 45% | 7.7e-37 |
| Acetatifactor | Lachnospiraceae | -3.09 | 0.24 | 0.85 | 70% | 84% | 5.4e-42 |
| Eubacterium_I | Lachnospiraceae | -3.07 | 0.02 | 0.06 | 24% | 55% | 1.1e-32 |
| Fusicatenibacter | Lachnospiraceae | -3.06 | 0.22 | 0.67 | 78% | 93% | 5.3e-59 |
| Roseburia_A | Lachnospiraceae | -3.04 | 0.29 | 0.89 | 73% | 88% | 8.6e-43 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Akkermansia | Akkermansiaceae | 16.01 | 9.23 | 1.99 | 94% | +6.17 | 1.0e-110 |
| Bacteroides_H | Bacteroidaceae | 14.90 | 12.01 | 12.42 | 100% | +0.60 | 4.4e-06 |
| Phocaeicola_A | Bacteroidaceae | 13.08 | 10.86 | 13.40 | 99% | +0.52 | 1.6e-01 |
| Alistipes_A_871400 | Rikenellaceae | 4.00 | 2.60 | 2.91 | 100% | +1.20 | 2.0e-08 |
| Parabacteroides_B | Tannerellaceae | 3.83 | 2.59 | 2.32 | 98% | +1.26 | 6.3e-20 |
| Faecalibacterium | Ruminococcaceae | 2.15 | 1.07 | 7.31 | 97% | -2.30 | 2.6e-85 |
| Vescimonas | Oscillospiraceae | 2.06 | 1.39 | 1.12 | 94% | +2.32 | 3.0e-30 |
| Faecousia | Oscillospiraceae | 1.78 | 1.37 | 0.84 | 99% | +3.28 | 1.4e-64 |
| PeH17 | CAG-138 | 1.48 | 0.82 | 0.23 | 80% | +6.16 | 1.0e-97 |
| Mediterraneibacter_A_155507 | Lachnospiraceae | 1.38 | 0.43 | 0.63 | 96% | +0.84 | 4.9e-07 |

## PG7 - Prevotella-Agathobacter type; markers Peptoniphilus_A, Anaerococcus / Alistipes_A_871400-poor / Tissierellales-rich

n = 538 (3.5 % of the cohort). UPF-neutral: OR Q4 vs Q1 2.00 (1.12-3.56), q_BH 0.062, CMH-protocol p 0.024, n 53.

### Top 15 enriched genera (38 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Peptoniphilus_A | Peptoniphilaceae | +9.54 | 1.21 | 0.03 | 96% | 23% | 0.0e+00 |
| Anaerococcus | Peptoniphilaceae | +9.53 | 1.26 | 0.03 | 96% | 22% | 0.0e+00 |
| Finegoldia | Peptoniphilaceae | +8.87 | 1.36 | 0.04 | 92% | 23% | 0.0e+00 |
| Porphyromonas_A | Porphyromonadaceae | +8.80 | 1.43 | 0.06 | 95% | 30% | 0.0e+00 |
| Fenollaria | Peptoniphilaceae | +8.61 | 3.00 | 0.11 | 92% | 34% | 6.0e-283 |
| Aedoeadaptatus | Peptoniphilaceae | +7.84 | 0.28 | 0.01 | 84% | 9% | 0.0e+00 |
| Ezakiella | Peptoniphilaceae | +7.42 | 0.85 | 0.03 | 81% | 21% | 1.2e-306 |
| Murdochiella | Peptoniphilaceae | +7.01 | 0.36 | 0.01 | 76% | 11% | 0.0e+00 |
| S5-A14a | Anaerovoracaceae | +6.76 | 0.21 | 0.01 | 75% | 9% | 0.0e+00 |
| Corynebacterium | Mycobacteriaceae | +6.76 | 1.62 | 0.27 | 86% | 34% | 1.4e-180 |
| Campylobacter_B | Campylobacteraceae | +6.24 | 0.38 | 0.01 | 72% | 15% | 0.0e+00 |
| Varibaculum | Actinomycetaceae | +6.02 | 0.26 | 0.01 | 69% | 11% | 0.0e+00 |
| Peptoniphilus_B | Peptoniphilaceae | +5.35 | 0.37 | 0.01 | 57% | 9% | 3.4e-299 |
| Dialister | Dialisteraceae | +4.58 | 1.30 | 0.98 | 96% | 60% | 3.9e-55 |
| Prevotella | Bacteroidaceae | +3.70 | 7.01 | 5.86 | 98% | 79% | 1.0e-49 |

### Top 15 depleted genera (96 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| CAG-269 | CAG-508 | -4.32 | 0.24 | 0.82 | 38% | 69% | 1.9e-57 |
| CAG-508 (unclassified genus) | CAG-508 | -4.19 | 0.06 | 0.45 | 14% | 50% | 3.2e-56 |
| SFMI01 | Aristaeellaceae | -3.91 | 0.12 | 1.14 | 40% | 66% | 1.7e-49 |
| RUG13077 | CAG-272 | -3.87 | 0.01 | 0.08 | 11% | 50% | 2.4e-67 |
| Ruminiclostridium_E | Ruminococcaceae | -3.45 | 0.12 | 0.64 | 39% | 64% | 5.0e-41 |
| Angelakisella | Ruminococcaceae | -3.44 | 0.01 | 0.13 | 8% | 40% | 2.8e-50 |
| PeH17 | CAG-138 | -3.40 | 0.04 | 0.27 | 13% | 42% | 9.7e-42 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | -3.36 | 0.01 | 0.06 | 17% | 50% | 6.6e-56 |
| Barnesiella_B | Barnesiellaceae | -3.28 | 0.29 | 0.70 | 45% | 67% | 6.5e-35 |
| Limivicinus | Oscillospiraceae | -3.25 | 0.12 | 0.50 | 53% | 74% | 4.5e-51 |
| Faecousia | Oscillospiraceae | -3.19 | 0.21 | 0.88 | 72% | 86% | 6.5e-72 |
| Alistipes_A_871404 | Rikenellaceae | -3.13 | 0.05 | 0.12 | 34% | 63% | 6.2e-43 |
| Hominicoprocola | Oscillospiraceae | -3.03 | 0.34 | 0.79 | 56% | 76% | 4.7e-40 |
| CAG-302 | UBA660 | -2.99 | 0.02 | 0.21 | 6% | 33% | 3.5e-38 |
| Coprococcus_A_121497 | Lachnospiraceae | -2.95 | 0.26 | 0.57 | 28% | 52% | 4.3e-25 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 12.92 | 10.97 | 13.41 | 99% | -0.14 | 6.5e-01 |
| Bacteroides_H | Bacteroidaceae | 10.72 | 7.87 | 12.54 | 100% | -0.18 | 2.7e-04 |
| Faecalibacterium | Ruminococcaceae | 7.70 | 6.40 | 7.17 | 98% | -0.07 | 5.7e-02 |
| Prevotella | Bacteroidaceae | 7.01 | 1.42 | 5.86 | 98% | +3.70 | 1.0e-49 |
| Agathobacter | Lachnospiraceae | 4.02 | 2.61 | 2.80 | 92% | +0.52 | 4.4e-13 |
| Blautia_A_141781 | Lachnospiraceae | 3.94 | 3.20 | 2.59 | 99% | +0.60 | 3.7e-32 |
| Fenollaria | Peptoniphilaceae | 3.00 | 0.63 | 0.11 | 92% | +8.61 | 6.0e-283 |
| Gemmiger_A | Ruminococcaceae | 2.18 | 1.24 | 2.04 | 92% | -0.21 | 7.9e-01 |
| Parabacteroides_B | Tannerellaceae | 1.86 | 1.06 | 2.37 | 93% | -0.73 | 1.7e-09 |
| Alistipes_A_871400 | Rikenellaceae | 1.73 | 0.91 | 2.98 | 93% | -1.17 | 7.8e-29 |

## PG8 - Streptococcus-Veillonella_A type; markers Rothia, Neisseria / Phocaeicola_A-poor

n = 54 (0.3 % of the cohort). UPF-neutral: OR Q4 vs Q1 1.35 (0.30-6.03), q_BH 1, CMH-protocol p 0.99, n 7.

### Top 15 enriched genera (14 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Rothia | Micrococcaceae | +15.02 | 11.67 | 0.01 | 100% | 11% | 4.1e-117 |
| Neisseria | Neisseriaceae | +12.72 | 9.79 | 0.01 | 89% | 10% | 2.3e-99 |
| Veillonella_A | Veillonellaceae | +12.18 | 12.14 | 0.09 | 100% | 44% | 8.6e-43 |
| Pauljensenia | Actinomycetaceae | +11.31 | 1.56 | 0.01 | 96% | 19% | 3.7e-69 |
| Fusobacterium_C | Fusobacteriaceae | +11.30 | 3.73 | 0.03 | 89% | 11% | 1.5e-85 |
| Haemophilus_D | Pasteurellaceae | +10.15 | 11.24 | 0.16 | 96% | 51% | 2.8e-32 |
| Oribacterium | Lachnospiraceae | +9.50 | 0.85 | 0.01 | 89% | 18% | 4.7e-58 |
| Streptococcus | Streptococcaceae | +8.87 | 12.28 | 0.24 | 100% | 74% | 4.5e-36 |
| Alloprevotella | Bacteroidaceae | +8.06 | 0.58 | 0.22 | 83% | 15% | 5.0e-46 |
| Acetitomaculum | Lachnospiraceae | +6.97 | 0.36 | 0.00 | 70% | 10% | 5.8e-55 |
| Porphyromonas_A | Porphyromonadaceae | +6.92 | 0.58 | 0.11 | 85% | 32% | 7.6e-25 |
| Prevotella | Bacteroidaceae | +4.96 | 10.94 | 5.88 | 96% | 80% | 6.7e-11 |
| Catonella | Lachnospiraceae | +3.59 | 0.07 | 0.01 | 69% | 35% | 3.0e-11 |
| Corynebacterium | Mycobacteriaceae | +3.16 | 1.41 | 0.31 | 67% | 36% | 3.0e-05 |

### Top 15 depleted genera (211 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Faecalibacterium | Ruminococcaceae | -13.97 | 0.01 | 7.21 | 15% | 98% | 1.2e-34 |
| Phocaeicola_A | Bacteroidaceae | -13.80 | 0.02 | 13.44 | 26% | 98% | 1.5e-34 |
| Bacteroides_H | Bacteroidaceae | -13.44 | 0.02 | 12.52 | 33% | 99% | 1.5e-35 |
| Blautia_A_141781 | Lachnospiraceae | -12.74 | 0.02 | 2.65 | 15% | 99% | 2.3e-35 |
| Alistipes_A_871400 | Rikenellaceae | -12.67 | 0.01 | 2.94 | 7% | 95% | 2.5e-32 |
| Parabacteroides_B | Tannerellaceae | -12.59 | 0.00 | 2.36 | 6% | 95% | 2.6e-32 |
| Gemmiger_A | Ruminococcaceae | -12.18 | 0.01 | 2.05 | 6% | 94% | 2.3e-31 |
| Lachnospira | Lachnospiraceae | -12.01 | 0.00 | 1.53 | 6% | 95% | 7.4e-33 |
| Agathobacter | Lachnospiraceae | -11.86 | 0.00 | 2.85 | 13% | 94% | 1.6e-31 |
| Dorea_A | Lachnospiraceae | -10.70 | 0.00 | 0.59 | 9% | 96% | 7.9e-33 |
| Fusicatenibacter | Lachnospiraceae | -10.64 | 0.00 | 0.67 | 4% | 93% | 1.5e-30 |
| Anaerostipes | Lachnospiraceae | -10.54 | 0.01 | 0.69 | 11% | 96% | 2.2e-32 |
| Anaerobutyricum | Lachnospiraceae | -10.53 | 0.00 | 0.44 | 2% | 94% | 6.5e-32 |
| Dysosmobacter | Oscillospiraceae | -10.45 | 0.00 | 0.43 | 0% | 91% | 5.4e-30 |
| Mediterraneibacter_A_155507 | Lachnospiraceae | -10.42 | 0.00 | 0.65 | 7% | 94% | 2.3e-31 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Streptococcus | Streptococcaceae | 12.28 | 7.84 | 0.24 | 100% | +8.87 | 4.5e-36 |
| Veillonella_A | Veillonellaceae | 12.14 | 11.94 | 0.09 | 100% | +12.18 | 8.6e-43 |
| Rothia | Micrococcaceae | 11.67 | 6.75 | 0.01 | 100% | +15.02 | 4.1e-117 |
| Haemophilus_D | Pasteurellaceae | 11.24 | 11.02 | 0.16 | 96% | +10.15 | 2.8e-32 |
| Prevotella | Bacteroidaceae | 10.94 | 8.27 | 5.88 | 96% | +4.96 | 6.7e-11 |
| Neisseria | Neisseriaceae | 9.79 | 3.36 | 0.01 | 89% | +12.72 | 2.3e-99 |
| Fusobacterium_C | Fusobacteriaceae | 3.73 | 1.13 | 0.03 | 89% | +11.30 | 1.5e-85 |
| Acinetobacter | Moraxellaceae | 1.99 | 0.00 | 0.55 | 30% | +1.77 | 1.1e-02 |
| Pauljensenia | Actinomycetaceae | 1.56 | 0.99 | 0.01 | 96% | +11.31 | 3.7e-69 |
| Staphylococcus | Staphylococcaceae | 1.52 | 0.00 | 0.08 | 33% | +1.49 | 9.7e-02 |

## PG9 - Bacteroides_H-Faecalibacterium type; markers CAG-196, Stercorousia

n = 29 (0.2 % of the cohort). UPF-neutral: OR Q4 vs Q1 2.02 (0.18-22.32), q_BH 1, CMH-protocol p 0.99, n 3.

### Top 15 enriched genera (64 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| CAG-196 | Gastranaerophilaceae | +8.97 | 0.89 | 0.14 | 90% | 23% | 9.8e-23 |
| Stercorousia | Gastranaerophilaceae | +8.08 | 0.48 | 0.08 | 83% | 16% | 1.3e-25 |
| Odoribacter | Marinifilaceae | +7.64 | 0.33 | 0.08 | 100% | 37% | 1.4e-17 |
| Scatocola | CAG-239 | +7.20 | 0.54 | 0.10 | 76% | 21% | 3.0e-16 |
| Limenecus | Gastranaerophilaceae | +7.01 | 0.19 | 0.02 | 76% | 10% | 3.4e-33 |
| Otoolea_134252 | Lachnospiraceae | +6.93 | 0.09 | 0.02 | 93% | 20% | 1.4e-24 |
| Holdemania | Erysipelotrichaceae | +5.79 | 0.14 | 0.03 | 97% | 49% | 1.8e-16 |
| Intestinimonas | Oscillospiraceae | +5.74 | 0.15 | 0.05 | 97% | 45% | 1.4e-12 |
| Parasutterella | Burkholderiaceae_A | +5.22 | 1.41 | 0.29 | 90% | 61% | 1.6e-08 |
| Anaerotignum | Anaerotignaceae | +5.15 | 0.38 | 0.09 | 83% | 38% | 4.1e-08 |
| Acutalibacteraceae (unclassified genus) | Acutalibacteraceae | +5.05 | 0.31 | 0.11 | 97% | 58% | 1.7e-10 |
| Emergencia | Anaerovoracaceae | +4.95 | 0.09 | 0.01 | 72% | 19% | 2.5e-14 |
| Anaerotignaceae (unclassified genus) | Anaerotignaceae | +4.86 | 0.11 | 0.04 | 100% | 54% | 1.6e-09 |
| Ruminococcus_B | Lachnospiraceae | +4.79 | 0.22 | 0.13 | 79% | 34% | 6.5e-08 |
| Thomasclavelia | Coprobacillaceae | +4.67 | 0.16 | 0.08 | 100% | 54% | 3.9e-07 |

### Top 15 depleted genera (43 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Hominicoprocola | Oscillospiraceae | -8.12 | 0.08 | 0.78 | 14% | 76% | 2.2e-09 |
| Ruminococcus_E | Acutalibacteraceae | -7.47 | 0.06 | 1.08 | 21% | 75% | 6.2e-09 |
| SFMI01 | Aristaeellaceae | -6.86 | 0.01 | 1.11 | 10% | 65% | 6.0e-08 |
| Vescimonas | Oscillospiraceae | -6.56 | 0.05 | 1.14 | 45% | 85% | 1.6e-10 |
| Onthenecus | Aristaeellaceae | -5.60 | 0.06 | 0.21 | 24% | 76% | 2.2e-06 |
| Clostridium_R | Lachnospiraceae | -5.56 | 0.05 | 0.16 | 21% | 74% | 5.8e-07 |
| Hominisplanchenecus_A | Lachnospiraceae | -5.43 | 0.01 | 0.13 | 7% | 59% | 5.6e-07 |
| Oliverpabstia | Lachnospiraceae | -4.95 | 0.01 | 0.11 | 21% | 67% | 8.6e-07 |
| CAG-273 | CAG-508 | -4.81 | 0.04 | 0.65 | 17% | 53% | 1.2e-04 |
| Coprococcus_A_121497 | Lachnospiraceae | -4.65 | 0.18 | 0.56 | 14% | 51% | 2.9e-04 |
| PeH17 | CAG-138 | -4.57 | 0.00 | 0.26 | 0% | 42% | 3.2e-05 |
| Clostridium_T | Clostridiaceae | -4.56 | 0.02 | 0.36 | 31% | 68% | 1.1e-05 |
| Phascolarctobacterium_A_40086 | Acidaminococcaceae | -4.35 | 0.13 | 0.58 | 24% | 58% | 7.0e-04 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | -3.98 | 0.01 | 0.06 | 7% | 49% | 4.5e-05 |
| Limivivens | Lachnospiraceae | -3.95 | 0.00 | 0.04 | 17% | 58% | 1.3e-05 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Bacteroides_H | Bacteroidaceae | 17.30 | 16.86 | 12.47 | 100% | +1.19 | 1.2e-04 |
| Phocaeicola_A | Bacteroidaceae | 11.46 | 12.03 | 13.40 | 100% | +0.64 | 8.2e-01 |
| Faecalibacterium | Ruminococcaceae | 9.88 | 9.08 | 7.18 | 100% | +1.12 | 3.1e-03 |
| Alistipes_A_871400 | Rikenellaceae | 9.41 | 6.59 | 2.92 | 100% | +2.80 | 2.6e-09 |
| Parabacteroides_B | Tannerellaceae | 4.96 | 4.45 | 2.35 | 100% | +2.33 | 1.1e-08 |
| Blautia_A_141781 | Lachnospiraceae | 3.70 | 2.84 | 2.64 | 100% | +0.94 | 8.6e-04 |
| Akkermansia | Akkermansiaceae | 3.31 | 1.37 | 2.32 | 72% | +1.00 | 1.4e-01 |
| Roseburia_A | Lachnospiraceae | 1.96 | 1.65 | 0.88 | 100% | +3.27 | 2.3e-07 |
| Dialister | Dialisteraceae | 1.95 | 0.73 | 0.99 | 72% | +2.08 | 3.7e-02 |
| Lachnospira | Lachnospiraceae | 1.93 | 1.27 | 1.53 | 100% | +1.21 | 1.1e-01 |

## PG10 - Phocaeicola_A-Akkermansia type; markers CAG-267, CAJLXD01 / Prevotella-poor

n = 36 (0.2 % of the cohort). UPF % energy: not tested in step 29.

### Top 15 enriched genera (95 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| CAG-267 | CAG-239 | +11.20 | 4.18 | 0.18 | 89% | 18% | 9.0e-37 |
| CAJLXD01 | CAG-239 | +10.05 | 2.05 | 0.16 | 89% | 18% | 2.1e-34 |
| Otoolea_135853 | Lachnospiraceae | +8.12 | 0.13 | 0.02 | 97% | 17% | 6.0e-42 |
| Faecalimonas | Lachnospiraceae | +7.89 | 0.34 | 0.13 | 92% | 26% | 7.4e-25 |
| Longicatena | Erysipelotrichaceae | +7.81 | 0.14 | 0.02 | 86% | 12% | 1.0e-46 |
| Ruminococcus_B | Lachnospiraceae | +7.58 | 0.47 | 0.13 | 94% | 34% | 9.8e-21 |
| Wujia | Lachnospiraceae | +7.22 | 0.55 | 0.35 | 94% | 35% | 6.4e-14 |
| Acutalibacteraceae (unclassified genus) | Acutalibacteraceae | +6.56 | 0.46 | 0.11 | 100% | 58% | 1.3e-20 |
| Ruminococcus_C_58660 | Ruminococcaceae | +6.11 | 0.38 | 0.16 | 94% | 46% | 9.5e-12 |
| Odoribacter | Marinifilaceae | +5.97 | 0.22 | 0.08 | 89% | 37% | 2.3e-13 |
| Sutterella | Burkholderiaceae_A | +5.92 | 0.67 | 0.25 | 86% | 43% | 2.2e-10 |
| Jutongia | Lachnospiraceae | +5.89 | 0.09 | 0.05 | 86% | 22% | 1.2e-17 |
| Phascolarctobacterium_A_40086 | Acidaminococcaceae | +5.80 | 1.24 | 0.58 | 97% | 58% | 9.4e-10 |
| Negativibacillus | Ruminococcaceae | +5.62 | 0.22 | 0.08 | 97% | 51% | 1.1e-13 |
| Akkermansia | Akkermansiaceae | +5.42 | 8.04 | 2.30 | 97% | 74% | 1.9e-09 |

### Top 15 depleted genera (37 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| CAG-269 | CAG-508 | -7.06 | 0.06 | 0.80 | 11% | 68% | 2.4e-09 |
| Prevotella | Bacteroidaceae | -6.94 | 0.02 | 5.91 | 39% | 80% | 4.4e-11 |
| Coprococcus_A_121497 | Lachnospiraceae | -5.91 | 0.00 | 0.56 | 3% | 51% | 1.2e-07 |
| Ruminiclostridium_E | Ruminococcaceae | -5.40 | 0.22 | 0.62 | 17% | 63% | 7.4e-07 |
| Dialister | Dialisteraceae | -5.17 | 0.14 | 0.99 | 25% | 61% | 4.1e-06 |
| CAG-508 (unclassified genus) | CAG-508 | -5.07 | 0.00 | 0.43 | 6% | 49% | 1.1e-06 |
| CAG-273 | CAG-508 | -4.97 | 0.12 | 0.65 | 11% | 53% | 1.6e-05 |
| Oliverpabstia | Lachnospiraceae | -4.89 | 0.01 | 0.11 | 22% | 67% | 3.4e-08 |
| Eubacterium_R | Acutalibacteraceae | -4.62 | 0.00 | 0.15 | 6% | 48% | 2.1e-06 |
| Eubacterium_I | Lachnospiraceae | -4.51 | 0.01 | 0.06 | 6% | 54% | 3.2e-07 |
| Alistipes_A_871404 | Rikenellaceae | -4.28 | 0.06 | 0.12 | 17% | 62% | 5.2e-05 |
| Veillonella_A | Veillonellaceae | -3.68 | 0.00 | 0.13 | 6% | 44% | 6.4e-06 |
| Enterococcus_H | Enterococcaceae | -3.41 | 0.00 | 0.19 | 0% | 34% | 6.7e-05 |
| Acetatifactor | Lachnospiraceae | -3.36 | 0.31 | 0.83 | 72% | 84% | 4.6e-06 |
| CAG-302 | UBA660 | -3.30 | 0.00 | 0.20 | 3% | 32% | 3.6e-04 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 18.00 | 16.73 | 13.38 | 100% | +1.22 | 5.9e-04 |
| Bacteroides_H | Bacteroidaceae | 11.83 | 11.03 | 12.48 | 100% | +0.48 | 4.7e-01 |
| Akkermansia | Akkermansiaceae | 8.04 | 3.92 | 2.30 | 97% | +5.42 | 1.9e-09 |
| Alistipes_A_871400 | Rikenellaceae | 5.27 | 4.62 | 2.93 | 100% | +2.25 | 1.2e-08 |
| CAG-267 | CAG-239 | 4.18 | 2.73 | 0.18 | 89% | +11.20 | 9.0e-37 |
| Blautia_A_141781 | Lachnospiraceae | 3.23 | 2.57 | 2.64 | 100% | +0.78 | 1.6e-03 |
| Faecalibacterium | Ruminococcaceae | 3.20 | 2.15 | 7.20 | 100% | -0.82 | 1.1e-05 |
| Gemmiger_A | Ruminococcaceae | 2.58 | 1.97 | 2.04 | 100% | +1.45 | 4.0e-03 |
| Parabacteroides_B | Tannerellaceae | 2.47 | 2.15 | 2.35 | 100% | +1.24 | 1.0e-02 |
| Ruminococcus_E | Acutalibacteraceae | 2.39 | 1.65 | 1.08 | 97% | +4.37 | 1.8e-09 |

## PG11 - Phocaeicola_A-Agathobacter type; markers Haemophilus_D, Parasutterella / Alistipes_A_871400-poor / Lachnospirales-rich

n = 52 (0.3 % of the cohort). UPF-neutral: OR Q4 vs Q1 3.03 (0.12-74.48), q_BH 1, CMH-protocol p nan, n 1.

### Top 15 enriched genera (50 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Haemophilus_D | Pasteurellaceae | +6.36 | 1.06 | 0.20 | 92% | 51% | 2.4e-19 |
| Parasutterella | Burkholderiaceae_A | +6.27 | 1.56 | 0.29 | 96% | 61% | 3.4e-20 |
| Dialister | Dialisteraceae | +6.12 | 3.24 | 0.98 | 98% | 61% | 5.1e-14 |
| Veillonella_A | Veillonellaceae | +5.64 | 0.32 | 0.13 | 92% | 44% | 1.1e-18 |
| Otoolea_135853 | Lachnospiraceae | +5.41 | 0.08 | 0.02 | 73% | 17% | 1.8e-28 |
| Otoolea_134252 | Lachnospiraceae | +5.34 | 0.06 | 0.02 | 79% | 20% | 7.7e-27 |
| Hominisplanchenecus_A | Lachnospiraceae | +4.81 | 0.47 | 0.13 | 90% | 59% | 1.6e-16 |
| Ruminococcus_B | Lachnospiraceae | +4.79 | 0.08 | 0.13 | 90% | 34% | 3.9e-14 |
| Collinsella | Coriobacteriaceae | +4.72 | 0.65 | 0.15 | 96% | 71% | 1.6e-20 |
| Merdimmobilis | Ruminococcaceae | +4.28 | 0.10 | 0.04 | 94% | 54% | 6.5e-14 |
| Eubacterium_I | Lachnospiraceae | +4.23 | 0.17 | 0.06 | 88% | 54% | 9.1e-13 |
| Oliverpabstia | Lachnospiraceae | +4.05 | 0.39 | 0.11 | 92% | 67% | 5.3e-14 |
| Clostridium_R | Lachnospiraceae | +3.98 | 0.63 | 0.16 | 94% | 74% | 4.3e-17 |
| Butyrivibrio_A | Lachnospiraceae | +3.87 | 0.10 | 0.18 | 56% | 17% | 3.0e-13 |
| Enterocloster | Lachnospiraceae | +3.68 | 1.32 | 0.33 | 100% | 88% | 3.1e-21 |

### Top 15 depleted genera (110 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Alistipes_A_871400 | Rikenellaceae | -8.72 | 0.34 | 2.94 | 40% | 95% | 7.0e-21 |
| Hominicoprocola | Oscillospiraceae | -8.57 | 0.02 | 0.78 | 10% | 76% | 2.2e-18 |
| Ruminococcus_E | Acutalibacteraceae | -7.86 | 0.17 | 1.09 | 17% | 75% | 1.2e-15 |
| CAG-269 | CAG-508 | -7.71 | 0.01 | 0.80 | 8% | 68% | 8.2e-16 |
| Vescimonas | Oscillospiraceae | -7.49 | 0.05 | 1.14 | 35% | 85% | 1.8e-18 |
| SFMI01 | Aristaeellaceae | -7.05 | 0.03 | 1.11 | 8% | 65% | 1.2e-13 |
| Eubacterium_F | Lachnospiraceae | -6.46 | 0.02 | 0.21 | 10% | 70% | 3.6e-14 |
| Ruminiclostridium_E | Ruminococcaceae | -6.46 | 0.00 | 0.63 | 10% | 63% | 2.6e-13 |
| Coprococcus_A_121497 | Lachnospiraceae | -5.87 | 0.00 | 0.56 | 4% | 51% | 2.2e-10 |
| Faecousia | Oscillospiraceae | -5.71 | 0.02 | 0.86 | 58% | 86% | 2.3e-18 |
| UBA5905 | Acutalibacteraceae | -5.26 | 0.00 | 0.06 | 4% | 60% | 2.8e-13 |
| Bilophila | Desulfovibrionaceae | -5.21 | 0.06 | 0.19 | 25% | 75% | 8.3e-10 |
| CAG-508 (unclassified genus) | CAG-508 | -5.15 | 0.00 | 0.43 | 6% | 49% | 2.2e-09 |
| Ruminococcaceae (unclassified genus) | Ruminococcaceae | -4.72 | 0.01 | 0.10 | 13% | 62% | 8.7e-11 |
| RUG13077 | CAG-272 | -4.69 | 0.00 | 0.08 | 0% | 48% | 2.1e-10 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 20.24 | 19.10 | 13.37 | 100% | +1.25 | 4.3e-05 |
| Bacteroides_H | Bacteroidaceae | 14.26 | 12.99 | 12.47 | 100% | +0.56 | 5.2e-02 |
| Faecalibacterium | Ruminococcaceae | 8.11 | 5.79 | 7.19 | 100% | +0.78 | 1.4e-01 |
| Agathobacter | Lachnospiraceae | 8.07 | 6.75 | 2.82 | 100% | +3.12 | 9.2e-16 |
| Blautia_A_141781 | Lachnospiraceae | 5.96 | 4.79 | 2.63 | 100% | +1.61 | 7.0e-16 |
| Dialister | Dialisteraceae | 3.24 | 1.89 | 0.98 | 98% | +6.12 | 5.1e-14 |
| Fusicatenibacter | Lachnospiraceae | 3.14 | 2.98 | 0.66 | 100% | +3.62 | 5.6e-24 |
| Bifidobacterium | Bifidobacteriaceae | 2.27 | 1.24 | 1.28 | 94% | +3.36 | 1.5e-08 |
| Anaerostipes | Lachnospiraceae | 2.21 | 2.17 | 0.68 | 100% | +2.68 | 1.7e-19 |
| Gemmiger_A | Ruminococcaceae | 2.06 | 1.57 | 2.04 | 96% | +0.71 | 1.8e-01 |

## PG12 - Alistipes_A_871400-Agathobacter type; markers 51-20, Wujia

n = 16 (0.1 % of the cohort). UPF % energy: not tested in step 29.

### Top 15 enriched genera (67 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| 51-20 | CAG-239 | +12.01 | 1.88 | 0.07 | 100% | 14% | 2.1e-27 |
| Wujia | Lachnospiraceae | +9.81 | 1.51 | 0.35 | 100% | 35% | 2.1e-11 |
| CAG-274 | CAG-274 | +8.07 | 0.15 | 0.04 | 100% | 23% | 1.5e-14 |
| Blautia_A_141780 | Lachnospiraceae | +7.87 | 0.40 | 0.08 | 100% | 41% | 2.5e-11 |
| Ruminococcus_C_58660 | Ruminococcaceae | +7.75 | 0.72 | 0.16 | 100% | 46% | 4.7e-10 |
| Oxalobacter | Burkholderiaceae_A | +7.49 | 0.15 | 0.02 | 100% | 29% | 4.4e-13 |
| Odoribacter | Marinifilaceae | +7.46 | 0.33 | 0.08 | 100% | 37% | 6.6e-10 |
| Anaerotignum | Anaerotignaceae | +7.35 | 0.23 | 0.09 | 100% | 38% | 9.9e-10 |
| Victivallis | Victivallaceae | +7.33 | 0.14 | 0.03 | 94% | 23% | 5.6e-13 |
| Parasutterella | Burkholderiaceae_A | +7.27 | 1.56 | 0.29 | 100% | 61% | 1.2e-09 |
| Butyricimonas | Marinifilaceae | +6.71 | 0.15 | 0.07 | 94% | 29% | 8.4e-08 |
| Fenollaria | Peptoniphilaceae | +6.71 | 0.67 | 0.21 | 88% | 36% | 2.2e-07 |
| Hominimerdicola | Ruminococcaceae | +6.55 | 0.91 | 0.39 | 100% | 59% | 2.4e-07 |
| Phascolarctobacterium_A_40086 | Acidaminococcaceae | +6.45 | 1.23 | 0.58 | 100% | 58% | 4.5e-06 |
| Acutalibacteraceae (unclassified genus) | Acutalibacteraceae | +6.16 | 0.38 | 0.11 | 100% | 58% | 3.1e-09 |

### Top 15 depleted genera (10 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Hominicoprocola | Oscillospiraceae | -8.42 | 0.00 | 0.78 | 12% | 76% | 1.3e-06 |
| SFMI01 | Aristaeellaceae | -7.36 | 0.00 | 1.11 | 6% | 65% | 2.1e-05 |
| Hominisplanchenecus_A | Lachnospiraceae | -5.48 | 0.00 | 0.13 | 6% | 59% | 1.7e-04 |
| Clostridium_T | Clostridiaceae | -5.28 | 0.05 | 0.36 | 19% | 68% | 1.1e-03 |
| Coprococcus_A_121497 | Lachnospiraceae | -5.20 | 0.00 | 0.56 | 12% | 51% | 2.0e-03 |
| Eubacterium_R | Acutalibacteraceae | -5.12 | 0.00 | 0.15 | 0% | 48% | 6.4e-04 |
| Sutterella | Burkholderiaceae_A | -4.80 | 0.00 | 0.25 | 0% | 43% | 1.7e-03 |
| Intestinibacter | Peptostreptococcaceae | -4.34 | 0.00 | 0.13 | 12% | 54% | 1.4e-03 |
| Desulfovibrio | Desulfovibrionaceae | -3.91 | 0.00 | 0.12 | 0% | 37% | 5.0e-03 |
| Coprobacter | Coprobacteraceae | -3.20 | 0.00 | 0.04 | 0% | 34% | 8.6e-03 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 18.56 | 17.07 | 13.39 | 100% | +1.39 | 1.2e-02 |
| Bacteroides_H | Bacteroidaceae | 15.69 | 17.12 | 12.47 | 100% | +1.09 | 1.2e-02 |
| Faecalibacterium | Ruminococcaceae | 5.80 | 4.05 | 7.19 | 100% | +0.51 | 9.0e-01 |
| Alistipes_A_871400 | Rikenellaceae | 4.11 | 4.02 | 2.93 | 100% | +1.93 | 3.1e-03 |
| Agathobacter | Lachnospiraceae | 3.38 | 2.88 | 2.84 | 100% | +2.16 | 8.1e-03 |
| Gemmiger_A | Ruminococcaceae | 3.18 | 3.21 | 2.04 | 100% | +2.16 | 1.9e-04 |
| Blautia_A_141781 | Lachnospiraceae | 2.70 | 2.58 | 2.64 | 100% | +0.64 | 1.1e-01 |
| Parabacteroides_B | Tannerellaceae | 2.62 | 2.28 | 2.35 | 100% | +1.53 | 2.7e-02 |
| Vescimonas | Oscillospiraceae | 2.47 | 2.43 | 1.14 | 100% | +3.69 | 7.2e-05 |
| 51-20 | CAG-239 | 1.88 | 1.78 | 0.07 | 100% | +12.01 | 2.1e-27 |

## PG13 - Agathobacter-Phocaeicola_A type; markers Phascolarctobacterium_A_39470, Paraprevotella

n = 22 (0.1 % of the cohort). UPF-neutral: OR Q4 vs Q1 0.34 (0.01-8.26), q_BH 1, CMH-protocol p 1, n 1.

### Top 15 enriched genera (49 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Phascolarctobacterium_A_39470 | Acidaminococcaceae | +12.15 | 2.39 | 0.10 | 100% | 14% | 2.6e-35 |
| Paraprevotella | Bacteroidaceae | +10.62 | 3.80 | 0.63 | 100% | 33% | 8.2e-16 |
| Holdemanella | Erysipelotrichaceae | +8.77 | 1.28 | 0.18 | 91% | 28% | 2.7e-14 |
| G11 | Lachnospiraceae | +6.21 | 0.19 | 0.14 | 91% | 34% | 1.2e-08 |
| Fimenecus | Acutalibacteraceae | +5.96 | 0.20 | 0.34 | 86% | 25% | 2.0e-08 |
| Coprococcus_A_121497 | Lachnospiraceae | +5.85 | 0.87 | 0.56 | 95% | 51% | 3.6e-05 |
| Ruminococcus_C_58660 | Ruminococcaceae | +5.45 | 0.41 | 0.16 | 91% | 46% | 4.1e-06 |
| UBA4285 | Lachnospiraceae | +5.22 | 0.03 | 0.01 | 73% | 11% | 8.8e-20 |
| Desulfonispora | Desulfonisporaceae | +5.09 | 0.13 | 0.05 | 95% | 48% | 2.8e-07 |
| Muricoprocola | Lachnospiraceae | +4.92 | 0.05 | 0.02 | 82% | 26% | 5.7e-09 |
| CAG-269 | CAG-508 | +4.88 | 1.84 | 0.80 | 100% | 68% | 7.5e-05 |
| Butyricimonas | Marinifilaceae | +4.87 | 0.10 | 0.07 | 82% | 29% | 6.1e-06 |
| Blautia_A_141780 | Lachnospiraceae | +4.76 | 0.21 | 0.08 | 82% | 41% | 5.8e-06 |
| Odoribacter | Marinifilaceae | +4.61 | 0.09 | 0.08 | 86% | 37% | 3.4e-04 |
| COE1 | Lachnospiraceae | +4.39 | 0.18 | 0.12 | 77% | 37% | 5.2e-05 |

### Top 15 depleted genera (25 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Phascolarctobacterium_A_40086 | Acidaminococcaceae | -6.91 | 0.00 | 0.58 | 0% | 58% | 2.2e-06 |
| Dialister | Dialisteraceae | -5.75 | 0.00 | 0.99 | 23% | 61% | 4.2e-05 |
| SFMI01 | Aristaeellaceae | -4.97 | 0.09 | 1.11 | 32% | 65% | 3.0e-04 |
| UMGS1071 | Acutalibacteraceae | -4.31 | 0.00 | 0.07 | 18% | 62% | 5.3e-05 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | -4.26 | 0.00 | 0.06 | 5% | 49% | 1.1e-04 |
| Eubacterium_J | Lachnospiraceae | -3.87 | 0.02 | 0.11 | 14% | 53% | 1.3e-03 |
| Limiplasma | Aristaeellaceae | -3.86 | 0.00 | 0.06 | 0% | 41% | 3.3e-04 |
| Angelakisella | Ruminococcaceae | -3.69 | 0.00 | 0.13 | 5% | 39% | 1.7e-03 |
| PeH17 | CAG-138 | -3.53 | 0.00 | 0.26 | 14% | 41% | 5.7e-03 |
| CAG-302 | UBA660 | -3.47 | 0.00 | 0.20 | 0% | 32% | 3.2e-03 |
| Collinsella | Coriobacteriaceae | -3.32 | 0.05 | 0.15 | 41% | 71% | 5.1e-03 |
| Corynebacterium | Mycobacteriaceae | -3.28 | 0.00 | 0.32 | 5% | 36% | 3.9e-03 |
| SFLA01 | CAG-382 | -3.27 | 0.00 | 0.04 | 0% | 35% | 1.5e-03 |
| CAG-177 | Acutalibacteraceae | -3.24 | 0.00 | 0.20 | 0% | 29% | 5.6e-03 |
| Christensenellaceae (unclassified genus) | Christensenellaceae | -3.21 | 0.00 | 0.03 | 18% | 53% | 8.6e-04 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 18.70 | 18.24 | 13.38 | 100% | +1.19 | 1.5e-02 |
| Bacteroides_H | Bacteroidaceae | 12.84 | 11.57 | 12.48 | 100% | +0.48 | 4.6e-01 |
| Faecalibacterium | Ruminococcaceae | 8.20 | 6.33 | 7.19 | 100% | +0.96 | 1.5e-01 |
| Agathobacter | Lachnospiraceae | 5.27 | 3.19 | 2.84 | 100% | +2.29 | 1.1e-03 |
| Prevotella | Bacteroidaceae | 4.39 | 1.24 | 5.90 | 100% | +3.16 | 2.1e-02 |
| Paraprevotella | Bacteroidaceae | 3.80 | 2.97 | 0.63 | 100% | +10.62 | 8.2e-16 |
| Lachnospira | Lachnospiraceae | 2.58 | 1.70 | 1.53 | 100% | +1.89 | 6.7e-04 |
| Ruminococcus_E | Acutalibacteraceae | 2.46 | 1.63 | 1.08 | 100% | +3.98 | 1.4e-03 |
| Phascolarctobacterium_A_39470 | Acidaminococcaceae | 2.39 | 1.23 | 0.10 | 100% | +12.15 | 2.6e-35 |
| Blautia_A_141781 | Lachnospiraceae | 2.37 | 1.92 | 2.64 | 100% | +0.28 | 7.3e-01 |

## PG14 - Phocaeicola_A-Alistipes_A_871400 type; markers Wujia, Fimenecus

n = 179 (1.2 % of the cohort). UPF-neutral: OR Q4 vs Q1 0.34 (0.01-8.26), q_BH 1, CMH-protocol p 1, n 1.

### Top 15 enriched genera (126 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Wujia | Lachnospiraceae | +10.67 | 4.27 | 0.30 | 97% | 34% | 2.3e-127 |
| Fimenecus | Acutalibacteraceae | +10.36 | 1.82 | 0.33 | 98% | 24% | 4.2e-135 |
| Porcipelethomonas | Ruminococcaceae | +10.16 | 1.02 | 0.13 | 100% | 27% | 7.1e-152 |
| Pseudoruminococcus | Acutalibacteraceae | +9.87 | 0.49 | 0.11 | 98% | 17% | 9.2e-192 |
| CAG-196 | Gastranaerophilaceae | +9.24 | 0.75 | 0.14 | 94% | 22% | 4.6e-146 |
| CAG-267 | CAG-239 | +8.89 | 0.47 | 0.19 | 92% | 17% | 5.8e-153 |
| Angelakisella | Ruminococcaceae | +8.23 | 0.66 | 0.12 | 99% | 38% | 9.0e-101 |
| Butyricicoccaceae (unclassified genus) | Butyricicoccaceae | +8.02 | 0.15 | 0.01 | 95% | 20% | 3.3e-173 |
| Limenecus | Gastranaerophilaceae | +7.84 | 0.22 | 0.01 | 84% | 9% | 1.0e-248 |
| Stercorousia | Gastranaerophilaceae | +7.63 | 0.34 | 0.08 | 86% | 15% | 6.8e-153 |
| Desulfovibrio | Desulfovibrionaceae | +7.35 | 0.33 | 0.12 | 98% | 37% | 3.3e-78 |
| Merdousia | CAG-312 | +7.32 | 0.12 | 0.01 | 82% | 11% | 4.9e-207 |
| Blautia_A_141780 | Lachnospiraceae | +6.77 | 0.25 | 0.08 | 97% | 40% | 3.1e-82 |
| Sutterella | Burkholderiaceae_A | +6.62 | 0.43 | 0.25 | 97% | 42% | 2.7e-52 |
| Oxalobacter | Burkholderiaceae_A | +6.51 | 0.08 | 0.02 | 96% | 29% | 2.8e-101 |

### Top 15 depleted genera (63 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Bifidobacterium | Bifidobacteriaceae | -7.04 | 0.01 | 1.30 | 30% | 79% | 2.8e-56 |
| Hominimerdicola | Ruminococcaceae | -6.32 | 0.02 | 0.39 | 3% | 59% | 8.5e-42 |
| Coprococcus_A_121497 | Lachnospiraceae | -5.66 | 0.01 | 0.56 | 7% | 51% | 2.5e-30 |
| Ruminococcus_C_58660 | Ruminococcaceae | -4.96 | 0.00 | 0.16 | 1% | 47% | 1.5e-30 |
| Oliverpabstia | Lachnospiraceae | -4.84 | 0.03 | 0.11 | 18% | 67% | 1.2e-28 |
| Intestinibacter | Peptostreptococcaceae | -4.71 | 0.00 | 0.13 | 9% | 54% | 4.8e-32 |
| CAG-508 (unclassified genus) | CAG-508 | -3.91 | 0.12 | 0.44 | 15% | 49% | 9.0e-17 |
| Paraprevotella | Bacteroidaceae | -3.78 | 0.02 | 0.64 | 5% | 33% | 1.8e-15 |
| Romboutsia_B | Peptostreptococcaceae | -3.74 | 0.03 | 0.34 | 51% | 76% | 1.2e-29 |
| Desulfonispora | Desulfonisporaceae | -3.72 | 0.00 | 0.05 | 8% | 48% | 9.4e-24 |
| Turicibacter | Turicibacteraceae | -3.69 | 0.00 | 0.07 | 1% | 41% | 2.0e-24 |
| Corynebacterium | Mycobacteriaceae | -3.47 | 0.00 | 0.32 | 3% | 36% | 1.7e-19 |
| CAG-302 | UBA660 | -3.42 | 0.00 | 0.20 | 1% | 32% | 1.2e-17 |
| CAG-273 | CAG-508 | -3.21 | 0.17 | 0.65 | 28% | 53% | 3.6e-11 |
| Fenollaria | Peptoniphilaceae | -3.15 | 0.00 | 0.21 | 6% | 37% | 4.2e-17 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Bacteroides_H | Bacteroidaceae | 10.81 | 9.66 | 12.50 | 100% | +0.44 | 4.7e-01 |
| Phocaeicola_A | Bacteroidaceae | 8.45 | 7.99 | 13.45 | 100% | +0.14 | 2.4e-05 |
| Alistipes_A_871400 | Rikenellaceae | 7.19 | 6.60 | 2.88 | 100% | +2.73 | 2.3e-61 |
| Lachnospira | Lachnospiraceae | 5.77 | 5.92 | 1.48 | 100% | +3.14 | 4.5e-72 |
| Faecalibacterium | Ruminococcaceae | 5.03 | 4.71 | 7.21 | 100% | +0.37 | 7.4e-02 |
| Wujia | Lachnospiraceae | 4.27 | 4.16 | 0.30 | 97% | +10.67 | 2.3e-127 |
| Akkermansia | Akkermansiaceae | 3.34 | 2.63 | 2.30 | 100% | +5.25 | 3.1e-40 |
| Vescimonas | Oscillospiraceae | 2.76 | 2.10 | 1.12 | 100% | +3.85 | 6.4e-46 |
| Prevotella | Bacteroidaceae | 2.75 | 1.06 | 5.94 | 99% | +3.15 | 5.7e-13 |
| Blautia_A_141781 | Lachnospiraceae | 2.64 | 2.35 | 2.64 | 100% | +0.52 | 8.3e-05 |

## PG15 - Phocaeicola_A-Lachnospira type; markers Wujia, Porcipelethomonas

n = 140 (0.9 % of the cohort). UPF-neutral: OR Q4 vs Q1 2.02 (0.18-22.32), q_BH 1, CMH-protocol p 1, n 3.

### Top 15 enriched genera (122 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Wujia | Lachnospiraceae | +9.75 | 2.45 | 0.33 | 96% | 35% | 6.9e-87 |
| Porcipelethomonas | Ruminococcaceae | +9.57 | 0.83 | 0.14 | 97% | 27% | 1.6e-106 |
| CAG-267 | CAG-239 | +9.51 | 0.81 | 0.19 | 92% | 17% | 2.2e-128 |
| Pseudoruminococcus | Acutalibacteraceae | +9.39 | 0.59 | 0.11 | 91% | 17% | 6.8e-130 |
| CAG-196 | Gastranaerophilaceae | +8.88 | 0.50 | 0.14 | 96% | 22% | 4.9e-113 |
| Angelakisella | Ruminococcaceae | +8.48 | 0.81 | 0.12 | 97% | 38% | 4.0e-86 |
| CAG-314 | CAG-314 | +8.18 | 0.20 | 0.06 | 93% | 18% | 5.1e-126 |
| CAG-138 (unclassified genus) | CAG-138 | +8.02 | 0.39 | 0.09 | 95% | 25% | 1.0e-92 |
| CAG-217 | Acutalibacteraceae | +8.00 | 0.27 | 0.05 | 94% | 24% | 5.0e-95 |
| Merdousia | CAG-312 | +7.67 | 0.12 | 0.01 | 86% | 11% | 8.3e-179 |
| Limenecus | Gastranaerophilaceae | +7.67 | 0.15 | 0.02 | 85% | 10% | 1.6e-197 |
| Scatocola | CAG-239 | +7.42 | 0.19 | 0.10 | 92% | 21% | 7.6e-95 |
| Ruminiclostridium_E | Ruminococcaceae | +7.37 | 3.12 | 0.60 | 100% | 63% | 1.1e-66 |
| Stercorousia | Gastranaerophilaceae | +7.15 | 0.13 | 0.08 | 86% | 15% | 3.6e-116 |
| Sutterella | Burkholderiaceae_A | +7.15 | 0.73 | 0.25 | 96% | 42% | 6.9e-53 |

### Top 15 depleted genera (70 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Bifidobacterium | Bifidobacteriaceae | -7.17 | 0.07 | 1.30 | 21% | 79% | 9.1e-37 |
| Hominimerdicola | Ruminococcaceae | -6.15 | 0.00 | 0.39 | 4% | 59% | 1.2e-31 |
| Coprococcus_A_121497 | Lachnospiraceae | -5.60 | 0.08 | 0.56 | 5% | 51% | 2.8e-23 |
| Intestinibacter | Peptostreptococcaceae | -5.16 | 0.00 | 0.13 | 2% | 54% | 7.9e-29 |
| Ruminococcus_C_58660 | Ruminococcaceae | -4.77 | 0.00 | 0.16 | 2% | 47% | 1.3e-22 |
| Oliverpabstia | Lachnospiraceae | -4.53 | 0.03 | 0.11 | 23% | 67% | 2.2e-23 |
| Romboutsia_B | Peptostreptococcaceae | -4.27 | 0.02 | 0.34 | 45% | 76% | 4.7e-28 |
| Clostridium_T | Clostridiaceae | -4.11 | 0.02 | 0.36 | 37% | 68% | 3.9e-21 |
| CAG-508 (unclassified genus) | CAG-508 | -4.09 | 0.11 | 0.44 | 16% | 49% | 2.6e-15 |
| Turicibacter | Turicibacteraceae | -3.59 | 0.00 | 0.07 | 2% | 41% | 1.9e-18 |
| Paraprevotella | Bacteroidaceae | -3.51 | 0.07 | 0.64 | 6% | 33% | 4.1e-11 |
| Odoribacter | Marinifilaceae | -3.25 | 0.05 | 0.08 | 6% | 37% | 1.9e-13 |
| Corynebacterium | Mycobacteriaceae | -3.17 | 0.00 | 0.32 | 6% | 36% | 3.8e-13 |
| CAG-302 | UBA660 | -3.14 | 0.00 | 0.20 | 4% | 32% | 3.8e-12 |
| Enterococcus_H | Enterococcaceae | -3.07 | 0.00 | 0.19 | 4% | 34% | 6.7e-13 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Bacteroides_H | Bacteroidaceae | 10.81 | 10.58 | 12.49 | 100% | +0.49 | 2.1e-01 |
| Phocaeicola_A | Bacteroidaceae | 8.80 | 8.52 | 13.43 | 100% | +0.21 | 2.4e-03 |
| Lachnospira | Lachnospiraceae | 7.75 | 7.89 | 1.47 | 100% | +3.66 | 2.5e-72 |
| Alistipes_A_871400 | Rikenellaceae | 6.36 | 5.75 | 2.90 | 100% | +2.57 | 9.4e-43 |
| Faecalibacterium | Ruminococcaceae | 4.60 | 4.10 | 7.21 | 100% | +0.24 | 2.5e-03 |
| Akkermansia | Akkermansiaceae | 3.17 | 2.28 | 2.31 | 100% | +5.34 | 1.8e-33 |
| Ruminiclostridium_E | Ruminococcaceae | 3.12 | 2.80 | 0.60 | 100% | +7.37 | 1.1e-66 |
| Acetatifactor | Lachnospiraceae | 2.74 | 2.72 | 0.81 | 99% | +4.46 | 1.1e-51 |
| Agathobacter | Lachnospiraceae | 2.74 | 2.62 | 2.84 | 99% | +1.49 | 4.1e-07 |
| Wujia | Lachnospiraceae | 2.45 | 2.05 | 0.33 | 96% | +9.75 | 6.9e-87 |

## PG16 - Paraprevotella-CAG-267 type; markers CAJLXD01, Huintestinicola / Prevotella-poor

n = 14 (0.1 % of the cohort). UPF % energy: not tested in step 29.

### Top 15 enriched genera (79 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| CAG-267 | CAG-239 | +13.66 | 6.60 | 0.19 | 100% | 18% | 2.2e-20 |
| Paraprevotella | Bacteroidaceae | +12.00 | 7.75 | 0.62 | 100% | 33% | 2.5e-13 |
| CAJLXD01 | CAG-239 | +11.27 | 1.16 | 0.17 | 100% | 18% | 1.9e-18 |
| Huintestinicola | Ruminococcaceae | +9.95 | 1.44 | 0.11 | 86% | 15% | 9.5e-16 |
| Wujia | Lachnospiraceae | +9.48 | 1.90 | 0.35 | 100% | 35% | 2.0e-09 |
| Butyrivibrio_A | Lachnospiraceae | +9.48 | 2.23 | 0.18 | 86% | 17% | 1.7e-13 |
| G11 | Lachnospiraceae | +9.41 | 1.13 | 0.14 | 100% | 34% | 5.7e-11 |
| COE1 | Lachnospiraceae | +9.20 | 1.64 | 0.12 | 93% | 37% | 4.0e-10 |
| Butyricimonas | Marinifilaceae | +8.55 | 0.33 | 0.07 | 100% | 29% | 2.1e-11 |
| Odoribacter | Marinifilaceae | +8.25 | 0.45 | 0.08 | 100% | 37% | 4.6e-11 |
| Tidjanibacter | Rikenellaceae | +8.21 | 0.26 | 0.11 | 93% | 21% | 1.3e-11 |
| Ruminococcus_C_59129 | Ruminococcaceae | +8.20 | 0.19 | 0.02 | 86% | 10% | 7.3e-22 |
| CAG-138 (unclassified genus) | CAG-138 | +7.84 | 0.26 | 0.09 | 100% | 26% | 1.0e-10 |
| Limenecus | Gastranaerophilaceae | +7.75 | 0.14 | 0.02 | 86% | 10% | 3.1e-21 |
| CAG-314 | CAG-314 | +7.61 | 0.24 | 0.06 | 86% | 19% | 8.5e-12 |

### Top 15 depleted genera (5 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Dialister | Dialisteraceae | -6.65 | 0.01 | 0.99 | 7% | 61% | 3.7e-04 |
| Prevotella | Bacteroidaceae | -6.58 | 0.02 | 5.91 | 43% | 80% | 8.7e-05 |
| Ruthenibacterium | Ruminococcaceae | -3.51 | 0.01 | 0.15 | 43% | 71% | 1.9e-03 |
| Bifidobacterium | Bifidobacteriaceae | -3.13 | 0.08 | 1.29 | 64% | 79% | 8.1e-03 |
| Collinsella | Coriobacteriaceae | -2.95 | 0.02 | 0.15 | 50% | 71% | 6.0e-03 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Bacteroides_H | Bacteroidaceae | 11.68 | 10.56 | 12.48 | 100% | +0.66 | 4.1e-01 |
| Paraprevotella | Bacteroidaceae | 7.75 | 6.79 | 0.62 | 100% | +12.00 | 2.5e-13 |
| CAG-267 | CAG-239 | 6.60 | 6.44 | 0.19 | 100% | +13.66 | 2.2e-20 |
| Phocaeicola_A | Bacteroidaceae | 6.08 | 5.14 | 13.40 | 100% | -0.37 | 2.4e-02 |
| Faecalibacterium | Ruminococcaceae | 5.63 | 5.45 | 7.19 | 100% | +0.63 | 8.8e-01 |
| Alistipes_A_871400 | Rikenellaceae | 4.72 | 3.86 | 2.93 | 100% | +2.21 | 3.8e-04 |
| Parabacteroides_B | Tannerellaceae | 3.68 | 3.65 | 2.35 | 100% | +2.03 | 5.2e-04 |
| SFMI01 | Aristaeellaceae | 3.22 | 3.72 | 1.11 | 100% | +6.83 | 4.2e-06 |
| Butyrivibrio_A | Lachnospiraceae | 2.23 | 0.51 | 0.18 | 86% | +9.48 | 1.7e-13 |
| Wujia | Lachnospiraceae | 1.90 | 1.13 | 0.35 | 100% | +9.48 | 2.0e-09 |

## PG17 - Parabacteroides_B-Phocaeicola_A type; markers Scatocola, CAG-177

n = 14 (0.1 % of the cohort). UPF % energy: not tested in step 29.

### Top 15 enriched genera (68 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Scatocola | CAG-239 | +10.62 | 2.63 | 0.10 | 93% | 21% | 3.9e-14 |
| CAG-177 | Acutalibacteraceae | +10.51 | 2.06 | 0.19 | 100% | 29% | 1.3e-12 |
| Fenollaria | Peptoniphilaceae | +9.80 | 2.00 | 0.21 | 100% | 36% | 4.4e-11 |
| Murdochiella | Peptoniphilaceae | +9.80 | 0.33 | 0.02 | 100% | 13% | 3.7e-25 |
| Campylobacter_B | Campylobacteraceae | +9.49 | 0.59 | 0.02 | 93% | 16% | 6.9e-18 |
| Lepagella | Muribaculaceae | +9.49 | 0.28 | 0.08 | 100% | 12% | 3.1e-24 |
| CAG-196 | Gastranaerophilaceae | +9.48 | 3.28 | 0.14 | 79% | 23% | 5.6e-10 |
| Butyricimonas | Marinifilaceae | +8.73 | 0.38 | 0.07 | 100% | 29% | 7.1e-12 |
| Corynebacterium | Mycobacteriaceae | +8.59 | 0.69 | 0.32 | 100% | 36% | 1.2e-09 |
| Ezakiella | Peptoniphilaceae | +8.56 | 0.42 | 0.06 | 93% | 23% | 8.6e-13 |
| Holdemanella | Erysipelotrichaceae | +8.43 | 0.33 | 0.19 | 100% | 28% | 5.7e-09 |
| S5-A14a | Anaerovoracaceae | +8.17 | 0.19 | 0.01 | 86% | 12% | 1.9e-20 |
| G11 | Lachnospiraceae | +8.14 | 1.47 | 0.14 | 93% | 34% | 1.7e-08 |
| Finegoldia | Peptoniphilaceae | +8.00 | 0.27 | 0.08 | 93% | 25% | 1.5e-11 |
| Anaerococcus | Peptoniphilaceae | +7.56 | 0.20 | 0.08 | 93% | 25% | 7.7e-11 |

### Top 15 depleted genera (4 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| CAG-269 | CAG-508 | -8.37 | 0.00 | 0.80 | 0% | 68% | 1.6e-05 |
| Phascolarctobacterium_A_40086 | Acidaminococcaceae | -6.41 | 0.00 | 0.58 | 7% | 58% | 4.2e-04 |
| CAG-273 | CAG-508 | -5.81 | 0.00 | 0.65 | 7% | 53% | 1.5e-03 |
| UBA5905 | Acutalibacteraceae | -3.38 | 0.01 | 0.06 | 29% | 60% | 5.5e-03 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 12.79 | 13.63 | 13.39 | 100% | +0.72 | 6.3e-01 |
| Bacteroides_H | Bacteroidaceae | 12.19 | 11.25 | 12.48 | 100% | +0.54 | 4.2e-01 |
| Faecalibacterium | Ruminococcaceae | 7.29 | 6.80 | 7.19 | 100% | +0.94 | 2.3e-01 |
| Prevotella | Bacteroidaceae | 6.65 | 1.12 | 5.90 | 100% | +3.46 | 3.5e-02 |
| Parabacteroides_B | Tannerellaceae | 3.87 | 3.30 | 2.35 | 100% | +1.99 | 1.6e-03 |
| Alistipes_A_871400 | Rikenellaceae | 3.68 | 3.73 | 2.93 | 100% | +1.82 | 1.2e-02 |
| CAG-196 | Gastranaerophilaceae | 3.28 | 2.23 | 0.14 | 79% | +9.48 | 5.6e-10 |
| Scatocola | CAG-239 | 2.63 | 1.85 | 0.10 | 93% | +10.62 | 3.9e-14 |
| Blautia_A_141781 | Lachnospiraceae | 2.61 | 2.75 | 2.64 | 100% | +0.60 | 1.5e-01 |
| Acetatifactor | Lachnospiraceae | 2.33 | 2.07 | 0.83 | 100% | +4.33 | 1.1e-05 |

## PG18 - Akkermansia-Lactobacillus type; markers UBA3282, Lepagella / Faecalibacterium-poor

n = 36 (0.2 % of the cohort). UPF-neutral: OR Q4 vs Q1 1.52 (0.25-9.09), q_BH 1, CMH-protocol p 0.99, n 5.

### Top 15 enriched genera (68 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Lactobacillus | Lactobacillaceae | +12.56 | 2.71 | 0.07 | 100% | 17% | 4.5e-54 |
| UBA3282 | Lachnospiraceae | +12.54 | 2.14 | 0.01 | 100% | 13% | 7.5e-68 |
| Lepagella | Muribaculaceae | +12.53 | 2.07 | 0.07 | 100% | 12% | 1.9e-70 |
| Muribaculaceae (unclassified genus) | Muribaculaceae | +11.92 | 1.12 | 0.06 | 100% | 12% | 3.4e-69 |
| Duncaniella | Muribaculaceae | +10.28 | 0.66 | 0.18 | 100% | 15% | 1.5e-48 |
| Lactococcus_A | Streptococcaceae | +9.46 | 0.84 | 0.04 | 92% | 18% | 2.0e-39 |
| Fimenecus | Acutalibacteraceae | +8.55 | 0.77 | 0.34 | 94% | 25% | 5.4e-21 |
| Acutalibacter | Acutalibacteraceae | +7.82 | 0.18 | 0.02 | 100% | 25% | 5.9e-32 |
| Enterenecus | Oscillospiraceae | +7.50 | 0.39 | 0.03 | 100% | 43% | 8.8e-25 |
| Turicibacter | Turicibacteraceae | +7.39 | 0.45 | 0.07 | 97% | 40% | 2.9e-21 |
| Oribacterium | Lachnospiraceae | +6.95 | 0.10 | 0.01 | 89% | 18% | 3.5e-34 |
| COE1 | Lachnospiraceae | +6.72 | 0.62 | 0.12 | 94% | 37% | 3.3e-15 |
| Schaedlerella | Lachnospiraceae | +6.68 | 0.27 | 0.02 | 89% | 32% | 2.2e-20 |
| Clostridium_T | Clostridiaceae | +6.53 | 2.37 | 0.36 | 100% | 68% | 1.6e-17 |
| Ruminococcus_C_59129 | Ruminococcaceae | +6.51 | 0.11 | 0.02 | 78% | 10% | 1.2e-40 |

### Top 15 depleted genera (5 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Odoribacter | Marinifilaceae | -3.61 | 0.00 | 0.08 | 3% | 37% | 4.9e-05 |
| Intestinibacter | Peptostreptococcaceae | -2.99 | 0.02 | 0.13 | 28% | 54% | 6.5e-04 |
| Butyricimonas | Marinifilaceae | -2.82 | 0.00 | 0.07 | 3% | 29% | 8.3e-04 |
| Roseburia_A | Lachnospiraceae | -1.50 | 0.28 | 0.88 | 92% | 88% | 3.7e-04 |
| Faecalibacterium | Ruminococcaceae | -1.13 | 4.13 | 7.20 | 97% | 98% | 2.1e-03 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 11.14 | 10.24 | 13.40 | 100% | +0.42 | 7.1e-01 |
| Bacteroides_H | Bacteroidaceae | 7.89 | 6.40 | 12.49 | 100% | -0.25 | 2.9e-02 |
| Faecalibacterium | Ruminococcaceae | 4.13 | 2.72 | 7.20 | 97% | -1.13 | 2.1e-03 |
| Akkermansia | Akkermansiaceae | 2.89 | 1.26 | 2.32 | 100% | +4.16 | 6.4e-05 |
| Lactobacillus | Lactobacillaceae | 2.71 | 2.28 | 0.07 | 100% | +12.56 | 4.5e-54 |
| Agathobacter | Lachnospiraceae | 2.67 | 0.68 | 2.84 | 100% | +0.10 | 4.1e-01 |
| Prevotella | Bacteroidaceae | 2.53 | 0.06 | 5.91 | 78% | -1.19 | 1.8e-01 |
| Clostridium_T | Clostridiaceae | 2.37 | 1.59 | 0.36 | 100% | +6.53 | 1.6e-17 |
| Gemmiger_A | Ruminococcaceae | 2.20 | 1.29 | 2.04 | 97% | +0.18 | 9.3e-01 |
| Blautia_A_141781 | Lachnospiraceae | 2.20 | 1.87 | 2.64 | 100% | -0.03 | 5.0e-01 |

## PG19 - Phocaeicola_A-Agathobacter type; markers Catenibacterium, Wujia / Akkermansia-poor

n = 8 (0.1 % of the cohort). UPF % energy: not tested in step 29.

### Top 15 enriched genera (29 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Catenibacterium | Coprobacillaceae | +10.96 | 1.72 | 0.13 | 88% | 12% | 7.7e-12 |
| Wujia | Lachnospiraceae | +10.10 | 2.17 | 0.35 | 100% | 35% | 1.6e-06 |
| Paraprevotella | Bacteroidaceae | +10.09 | 2.76 | 0.63 | 100% | 33% | 9.0e-06 |
| Holdemanella | Erysipelotrichaceae | +9.98 | 1.14 | 0.18 | 100% | 28% | 1.7e-07 |
| UBA660 (unclassified genus) | UBA660 | +8.16 | 0.89 | 0.08 | 88% | 32% | 7.7e-06 |
| CAG-274 | CAG-274 | +6.93 | 0.21 | 0.04 | 88% | 23% | 6.4e-06 |
| Butyrivibrio_A | Lachnospiraceae | +6.91 | 0.12 | 0.18 | 88% | 17% | 3.2e-07 |
| Anaerotignum | Anaerotignaceae | +6.86 | 0.26 | 0.09 | 100% | 38% | 9.8e-05 |
| Phascolarctobacterium_A_40086 | Acidaminococcaceae | +6.64 | 1.34 | 0.58 | 100% | 58% | 7.1e-04 |
| Fimenecus | Acutalibacteraceae | +6.50 | 0.29 | 0.34 | 88% | 25% | 4.8e-04 |
| Hominimerdicola | Ruminococcaceae | +6.35 | 0.86 | 0.39 | 100% | 59% | 6.3e-04 |
| Odoribacter | Marinifilaceae | +6.32 | 0.14 | 0.08 | 100% | 37% | 1.1e-03 |
| Roseburia_C | Lachnospiraceae | +6.21 | 0.24 | 0.20 | 88% | 33% | 9.8e-04 |
| Blautia_A_141780 | Lachnospiraceae | +5.56 | 0.12 | 0.08 | 100% | 41% | 2.9e-03 |
| Pararoseburia | Lachnospiraceae | +5.55 | 0.06 | 0.02 | 88% | 22% | 2.8e-05 |

### Top 15 depleted genera (4 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Barnesiella_B | Barnesiellaceae | -7.55 | 0.00 | 0.69 | 12% | 67% | 3.2e-03 |
| Bariatricus | Lachnospiraceae | -6.59 | 0.03 | 0.17 | 12% | 77% | 4.7e-03 |
| Limivicinus | Oscillospiraceae | -6.14 | 0.02 | 0.49 | 25% | 74% | 5.2e-03 |
| Akkermansia | Akkermansiaceae | -5.46 | 0.01 | 2.32 | 50% | 74% | 9.8e-03 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 27.13 | 26.20 | 13.39 | 100% | +1.97 | 2.0e-03 |
| Faecalibacterium | Ruminococcaceae | 13.65 | 16.33 | 7.18 | 100% | +1.36 | 3.2e-02 |
| Agathobacter | Lachnospiraceae | 8.04 | 7.48 | 2.84 | 100% | +3.24 | 1.5e-03 |
| Bacteroides_H | Bacteroidaceae | 6.91 | 6.50 | 12.48 | 100% | -0.10 | 2.7e-01 |
| Paraprevotella | Bacteroidaceae | 2.76 | 1.71 | 0.63 | 100% | +10.09 | 9.0e-06 |
| Parabacteroides_B | Tannerellaceae | 2.60 | 2.70 | 2.35 | 100% | +1.55 | 1.0e-01 |
| Ruminococcus_E | Acutalibacteraceae | 2.21 | 2.22 | 1.08 | 100% | +4.89 | 1.1e-03 |
| Wujia | Lachnospiraceae | 2.17 | 2.41 | 0.35 | 100% | +10.10 | 1.6e-06 |
| Gemmiger_A | Ruminococcaceae | 1.87 | 1.73 | 2.04 | 100% | +1.24 | 4.0e-01 |
| Alistipes_A_871400 | Rikenellaceae | 1.75 | 1.43 | 2.93 | 100% | +0.69 | 7.4e-01 |
