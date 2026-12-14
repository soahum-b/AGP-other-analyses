# Bugs list - dmm_K10 (noabx-all cohort, n = 15,478 samples)

Per component: in-vs-out Mann-Whitney U on ppm, BH across all 268 genera x 10 components; discriminating = q < 0.01 and |log2FC| >= 1 (log2FC of the geometric mean of ppm + 1). 'mean % in/out' = mean relative abundance (% of reads) inside / outside the component; prev. = fraction of samples with the genus. UPF line: step 29, Q4 vs Q1 of UPF % energy (quartiles within FFQ protocol); direction given only when q_BH < 0.05 and CMH-on-protocol p < 0.05.

## Overview

| component | n | % of cohort | composition label | UPF % energy | n enriched / depleted | top 8 enriched, q < 0.01 (log2FC) |
|---|---|---|---|---|---|---|
| MT1 | 2,224 | 14.4 | Phocaeicola_A-Bacteroides_H type; markers Merdimmobilis, Eubacterium_F / Prevotella-poor | neutral (OR 0.80, q 0.21) | 41 / 24 | Merdimmobilis (+2.12); Eubacterium_F (+2.11); Acetatifactor (+2.08); Parasutterella (+2.01); Phocaeicola_A (+1.92); Roseburia_A (+1.89); Alistipes_A_871400 (+1.88); Hominicoprocola (+1.85) |
| MT2 | 2,132 | 13.8 | Phocaeicola_A-Bacteroides_H type; markers PeH17, SFLA01 | depleted (OR 0.46, q 4.9e-07) | 157 / 4 | PeH17 (+7.13); SFLA01 (+6.19); Angelakisella (+6.15); SFMI01 (+6.12); RUG13077 (+6.02); Avispirillum (+5.97); CAG-138 (unclassified genus) (+5.94); Ruminiclostridium_E (+5.42) |
| MT3 | 2,059 | 13.3 | Phocaeicola_A-Bacteroides_H type; markers Ruminococcus_B, Enterocloster / Prevotella-poor / Lachnospirales-rich | enriched (OR 2.10, q 4e-07) | 11 / 136 | Ruminococcus_B (+3.20); Phocaeicola_A (+2.16); Enterocloster (+1.67); Bacteroides_H (+1.44); Otoolea_134252 (+1.37); Alitiscatomonas (+1.32); Otoolea_135853 (+1.21); Lawsonibacter (+1.20) |
| MT4 | 1,745 | 11.3 | Faecalibacterium-Phocaeicola_A type; markers Coprococcus_A_121497, Ruminococcus_C_58660 / Lachnospirales-rich | neutral (OR 1.18, q 0.42) | 92 / 8 | Coprococcus_A_121497 (+4.53); Ruminococcus_C_58660 (+4.41); Hominimerdicola (+3.86); Hominisplanchenecus_A (+3.85); Eubacterium_F (+3.46); Hominicoprocola (+3.42); Butyribacter (+3.37); Ruminococcus_E (+3.28) |
| MT5 | 1,515 | 9.8 | Bacteroides_H-Phocaeicola_A type (not distinctive); markers CAG-269, Pradoshia / Agathobacter-poor | neutral (OR 0.73, q 0.21) | 18 / 90 | CAG-269 (+2.94); Pradoshia (+2.92); SFMI01 (+2.76); CAG-273 (+2.75); Enterococcus_H (+2.40); CAG-508 (unclassified genus) (+2.15); CAG-302 (+2.05); Escherichia (+1.83) |
| MT6 | 1,390 | 9.0 | Bacteroides_H-Blautia_A_141781 type; markers Ruminococcus_B, Thomasclavelia / Phocaeicola_A-poor | neutral (OR 1.18, q 0.42) | 59 / 89 | Ruminococcus_B (+4.37); Thomasclavelia (+3.88); Ruthenibacterium (+3.76); Eggerthella (+3.69); Otoolea_134252 (+3.54); Hungatella_A (+3.23); Holdemania (+3.21); Clostridium_AP (+2.79) |
| MT7 | 1,300 | 8.4 | Bacteroides_H-Akkermansia type; markers Limiplasma, Aristaeellaceae (unclassified genus) / Agathobacter-poor / Oscillospirales-rich | neutral (OR 1.35, q 0.21) | 115 / 19 | Limiplasma (+5.66); Akkermansia (+4.91); Aristaeellaceae (unclassified genus) (+4.84); Intestinimonas (+4.78); CAG-138 (unclassified genus) (+4.22); UBA5905 (+3.94); Ruthenibacterium (+3.93); PeH17 (+3.77) |
| MT8 | 1,123 | 7.3 | Bifidobacterium-Acinetobacter type; markers Ruminococcus_B, Pseudomonas_E / Phocaeicola_A-poor | neutral (OR 1.21, q 0.42) | 7 / 189 | Acinetobacter (+2.01); Ruminococcus_B (+1.73); Pseudomonas_E (+1.73); Enterococcus_H (+1.40); Veillonella_A (+1.08); Pauljensenia (+1.06); Rothia (+1.02); Streptococcus (+0.95) |
| MT9 | 1,126 | 7.3 | Prevotella-Faecalibacterium type; markers CAG-273, PeH17 / Phocaeicola_A-poor | neutral (OR 0.78, q 0.21) | 119 / 18 | Prevotella (+7.58); CAG-273 (+6.25); PeH17 (+5.92); CAG-177 (+5.74); Angelakisella (+5.70); Coprococcus_A_121497 (+5.57); CAG-302 (+5.41); QALR01 (+5.33) |
| MT10 | 864 | 5.6 | Prevotella-Agathobacter type; markers Sutterella, Ruminococcus_C_58660 / Bacteroides_H-poor | neutral (OR 1.07, q 0.77) | 24 / 76 | Prevotella (+9.32); Sutterella (+3.50); Ruminococcus_C_58660 (+3.48); Paraprevotella (+3.30); Holdemanella (+3.03); Coprococcus_A_121497 (+2.86); Wujia (+2.78); Catenibacterium (+2.72) |

## MT1 - Phocaeicola_A-Bacteroides_H type; markers Merdimmobilis, Eubacterium_F / Prevotella-poor

n = 2,224 (14.4 % of the cohort). UPF-neutral: OR Q4 vs Q1 0.80 (0.62-1.05), q_BH 0.21, CMH-protocol p 0.12, n 257.

### Top 15 enriched genera (41 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Merdimmobilis | Ruminococcaceae | +2.12 | 0.06 | 0.04 | 73% | 51% | 4.7e-88 |
| Eubacterium_F | Lachnospiraceae | +2.11 | 0.29 | 0.20 | 85% | 67% | 1.4e-62 |
| Acetatifactor | Lachnospiraceae | +2.08 | 1.19 | 0.77 | 95% | 82% | 7.1e-73 |
| Parasutterella | Burkholderiaceae_A | +2.01 | 0.48 | 0.26 | 74% | 59% | 3.0e-62 |
| Phocaeicola_A | Bacteroidaceae | +1.92 | 22.20 | 11.92 | 100% | 98% | 0.0e+00 |
| Roseburia_A | Lachnospiraceae | +1.89 | 1.15 | 0.83 | 97% | 86% | 1.1e-82 |
| Alistipes_A_871400 | Rikenellaceae | +1.88 | 4.14 | 2.73 | 100% | 94% | 5.6e-175 |
| Hominicoprocola | Oscillospiraceae | +1.85 | 0.91 | 0.75 | 88% | 74% | 1.1e-33 |
| Hominimerdicola | Ruminococcaceae | +1.85 | 0.55 | 0.36 | 70% | 57% | 1.8e-50 |
| Clostridium_R | Lachnospiraceae | +1.74 | 0.20 | 0.16 | 86% | 72% | 1.7e-55 |
| Porcincola | Lachnospiraceae | +1.70 | 0.13 | 0.12 | 84% | 67% | 5.4e-41 |
| Phascolarctobacterium_A_40086 | Acidaminococcaceae | +1.68 | 0.74 | 0.55 | 68% | 56% | 3.2e-38 |
| Alitiscatomonas | Lachnospiraceae | +1.65 | 0.28 | 0.23 | 95% | 82% | 1.8e-53 |
| UBA5905 | Acutalibacteraceae | +1.58 | 0.07 | 0.06 | 75% | 57% | 3.2e-37 |
| Bilophila | Desulfovibrionaceae | +1.57 | 0.23 | 0.19 | 85% | 73% | 1.8e-57 |

### Top 15 depleted genera (24 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Prevotella | Bacteroidaceae | -2.62 | 0.97 | 6.73 | 73% | 81% | 3.1e-105 |
| Dialister | Dialisteraceae | -1.93 | 0.59 | 1.06 | 50% | 63% | 3.3e-41 |
| PeH17 | CAG-138 | -1.92 | 0.08 | 0.29 | 29% | 43% | 2.8e-51 |
| CAG-273 | CAG-508 | -1.77 | 0.30 | 0.71 | 43% | 54% | 5.4e-39 |
| CAG-138 (unclassified genus) | CAG-138 | -1.75 | 0.01 | 0.10 | 12% | 28% | 4.0e-61 |
| Angelakisella | Ruminococcaceae | -1.67 | 0.06 | 0.14 | 27% | 41% | 6.0e-44 |
| UBA660 (unclassified genus) | UBA660 | -1.62 | 0.04 | 0.09 | 19% | 34% | 3.3e-47 |
| CAG-302 | UBA660 | -1.53 | 0.09 | 0.22 | 20% | 34% | 2.1e-36 |
| CAG-177 | Acutalibacteraceae | -1.51 | 0.11 | 0.21 | 18% | 31% | 2.7e-35 |
| SFEL01 | CAG-138 | -1.37 | 0.02 | 0.10 | 8% | 20% | 8.2e-45 |
| UBA737 | Acutalibacteraceae | -1.34 | 0.02 | 0.05 | 24% | 36% | 5.6e-38 |
| Onthocola_B | UBA660 | -1.30 | 0.00 | 0.05 | 4% | 16% | 3.8e-52 |
| CAG-313 | CAG-313 | -1.28 | 0.04 | 0.11 | 16% | 27% | 4.5e-34 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | -1.27 | 0.02 | 0.07 | 41% | 50% | 9.2e-41 |
| RUG13038 | UBA660 | -1.25 | 0.04 | 0.08 | 10% | 22% | 6.0e-39 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 22.20 | 21.03 | 11.92 | 100% | +1.92 | 0.0e+00 |
| Bacteroides_H | Bacteroidaceae | 19.02 | 17.54 | 11.38 | 100% | +1.48 | 0.0e+00 |
| Faecalibacterium | Ruminococcaceae | 7.51 | 6.20 | 7.13 | 100% | +0.84 | 8.1e-23 |
| Alistipes_A_871400 | Rikenellaceae | 4.14 | 3.21 | 2.73 | 100% | +1.88 | 5.6e-175 |
| Parabacteroides_B | Tannerellaceae | 3.05 | 2.39 | 2.24 | 98% | +1.36 | 7.6e-128 |
| Agathobacter | Lachnospiraceae | 2.54 | 1.53 | 2.89 | 97% | +0.73 | 1.4e-07 |
| Blautia_A_141781 | Lachnospiraceae | 2.25 | 1.86 | 2.70 | 100% | +0.18 | 4.5e-01 |
| Gemmiger_A | Ruminococcaceae | 1.86 | 1.33 | 2.08 | 99% | +0.85 | 3.7e-07 |
| Lachnospira | Lachnospiraceae | 1.67 | 1.22 | 1.50 | 99% | +1.12 | 1.3e-39 |
| Akkermansia | Akkermansiaceae | 1.32 | 0.23 | 2.48 | 80% | +0.53 | 6.7e-02 |

## MT2 - Phocaeicola_A-Bacteroides_H type; markers PeH17, SFLA01

n = 2,132 (13.8 % of the cohort). UPF-low (Q4 depleted): OR Q4 vs Q1 0.46 (0.35-0.62), q_BH 4.9e-07, CMH-protocol p 1.1e-07, n 238.

### Top 15 enriched genera (157 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| PeH17 | CAG-138 | +7.13 | 0.65 | 0.19 | 92% | 33% | 0.0e+00 |
| SFLA01 | CAG-382 | +6.19 | 0.11 | 0.03 | 88% | 27% | 0.0e+00 |
| Angelakisella | Ruminococcaceae | +6.15 | 0.40 | 0.08 | 82% | 32% | 0.0e+00 |
| SFMI01 | Aristaeellaceae | +6.12 | 2.90 | 0.82 | 97% | 60% | 0.0e+00 |
| RUG13077 | CAG-272 | +6.02 | 0.21 | 0.06 | 95% | 41% | 0.0e+00 |
| Avispirillum | CAG-272 | +5.97 | 0.13 | 0.03 | 87% | 29% | 0.0e+00 |
| CAG-138 (unclassified genus) | CAG-138 | +5.94 | 0.30 | 0.06 | 74% | 18% | 0.0e+00 |
| Ruminiclostridium_E | Ruminococcaceae | +5.42 | 1.48 | 0.49 | 95% | 58% | 0.0e+00 |
| UBA660 (unclassified genus) | UBA660 | +5.39 | 0.21 | 0.06 | 76% | 25% | 0.0e+00 |
| CAG-273 | CAG-508 | +5.39 | 1.23 | 0.56 | 86% | 47% | 0.0e+00 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | +5.38 | 0.14 | 0.05 | 93% | 42% | 0.0e+00 |
| CAG-313 | CAG-313 | +5.29 | 0.25 | 0.07 | 70% | 19% | 0.0e+00 |
| Limivicinus | Oscillospiraceae | +4.96 | 1.07 | 0.39 | 100% | 69% | 0.0e+00 |
| CAG-269 | CAG-508 | +4.95 | 1.20 | 0.73 | 98% | 63% | 3.2e-281 |
| CAG-314 | CAG-314 | +4.69 | 0.18 | 0.04 | 58% | 12% | 0.0e+00 |

### Top 15 depleted genera (4 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | -2.17 | 0.03 | 0.14 | 17% | 36% | 1.1e-83 |
| Bifidobacterium | Bifidobacteriaceae | -1.53 | 0.46 | 1.42 | 72% | 80% | 1.6e-41 |
| Otoolea_134252 | Lachnospiraceae | -1.26 | 0.00 | 0.02 | 9% | 22% | 2.8e-48 |
| Eggerthella | Eggerthellaceae | -1.14 | 0.00 | 0.01 | 11% | 22% | 3.8e-41 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 10.57 | 9.43 | 13.84 | 100% | +0.47 | 3.9e-07 |
| Bacteroides_H | Bacteroidaceae | 9.52 | 8.61 | 12.95 | 100% | +0.19 | 1.4e-09 |
| Faecalibacterium | Ruminococcaceae | 7.63 | 6.28 | 7.12 | 100% | +0.91 | 3.5e-32 |
| Alistipes_A_871400 | Rikenellaceae | 4.15 | 3.27 | 2.74 | 100% | +1.90 | 8.4e-166 |
| SFMI01 | Aristaeellaceae | 2.90 | 1.56 | 0.82 | 97% | +6.12 | 0.0e+00 |
| Akkermansia | Akkermansiaceae | 2.39 | 1.16 | 2.30 | 95% | +3.93 | 2.4e-186 |
| Lachnospira | Lachnospiraceae | 2.39 | 1.44 | 1.39 | 100% | +1.57 | 2.6e-103 |
| Vescimonas | Oscillospiraceae | 2.37 | 1.89 | 0.94 | 100% | +4.02 | 0.0e+00 |
| Parabacteroides_B | Tannerellaceae | 2.16 | 1.75 | 2.38 | 100% | +1.04 | 2.2e-13 |
| Blautia_A_141781 | Lachnospiraceae | 2.15 | 1.86 | 2.72 | 100% | +0.15 | 1.8e-02 |

## MT3 - Phocaeicola_A-Bacteroides_H type; markers Ruminococcus_B, Enterocloster / Prevotella-poor / Lachnospirales-rich

n = 2,059 (13.3 % of the cohort). UPF-high (Q4 enriched): OR Q4 vs Q1 2.10 (1.60-2.74), q_BH 4e-07, CMH-protocol p 5e-08, n 272.

### Top 15 enriched genera (11 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | +3.20 | 0.20 | 0.12 | 60% | 30% | 7.1e-184 |
| Phocaeicola_A | Bacteroidaceae | +2.16 | 26.86 | 11.33 | 100% | 98% | 0.0e+00 |
| Enterocloster | Lachnospiraceae | +1.67 | 0.57 | 0.30 | 94% | 87% | 8.5e-131 |
| Bacteroides_H | Bacteroidaceae | +1.44 | 20.40 | 11.26 | 100% | 99% | 2.8e-294 |
| Otoolea_134252 | Lachnospiraceae | +1.37 | 0.03 | 0.02 | 34% | 18% | 8.1e-60 |
| Alitiscatomonas | Lachnospiraceae | +1.32 | 0.34 | 0.22 | 91% | 83% | 3.0e-55 |
| Otoolea_135853 | Lachnospiraceae | +1.21 | 0.03 | 0.02 | 28% | 16% | 3.2e-47 |
| Lawsonibacter | Oscillospiraceae | +1.20 | 0.45 | 0.29 | 94% | 89% | 5.0e-74 |
| Agathobacter | Lachnospiraceae | +1.12 | 3.97 | 2.67 | 96% | 93% | 2.3e-51 |
| Blautia_A_141780 | Lachnospiraceae | +1.04 | 0.10 | 0.08 | 50% | 40% | 8.1e-19 |
| Eggerthella | Eggerthellaceae | +1.01 | 0.01 | 0.01 | 31% | 19% | 2.7e-36 |

### Top 15 depleted genera (136 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| SFMI01 | Aristaeellaceae | -6.89 | 0.07 | 1.27 | 19% | 72% | 0.0e+00 |
| Limivicinus | Oscillospiraceae | -6.07 | 0.06 | 0.55 | 33% | 80% | 0.0e+00 |
| Faecousia | Oscillospiraceae | -5.85 | 0.08 | 0.98 | 56% | 90% | 0.0e+00 |
| Hominicoprocola | Oscillospiraceae | -5.73 | 0.22 | 0.86 | 40% | 81% | 0.0e+00 |
| CAG-269 | CAG-508 | -5.62 | 0.25 | 0.88 | 31% | 74% | 2.1e-288 |
| CAG-273 | CAG-508 | -5.58 | 0.07 | 0.74 | 14% | 58% | 3.2e-291 |
| Ruminiclostridium_E | Ruminococcaceae | -5.27 | 0.09 | 0.70 | 27% | 69% | 1.1e-292 |
| Coprococcus_A_121497 | Lachnospiraceae | -5.25 | 0.10 | 0.63 | 15% | 56% | 4.1e-259 |
| Vescimonas | Oscillospiraceae | -5.08 | 0.16 | 1.29 | 60% | 88% | 0.0e+00 |
| PeH17 | CAG-138 | -5.08 | 0.00 | 0.30 | 2% | 47% | 0.0e+00 |
| RUG13077 | CAG-272 | -5.00 | 0.00 | 0.09 | 4% | 55% | 0.0e+00 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | -4.85 | 0.00 | 0.07 | 5% | 56% | 0.0e+00 |
| CAG-508 (unclassified genus) | CAG-508 | -4.73 | 0.04 | 0.49 | 14% | 54% | 1.4e-243 |
| Angelakisella | Ruminococcaceae | -4.39 | 0.00 | 0.15 | 2% | 44% | 6.7e-274 |
| Eubacterium_J | Lachnospiraceae | -4.29 | 0.02 | 0.12 | 16% | 59% | 1.9e-265 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 26.86 | 25.35 | 11.33 | 100% | +2.16 | 0.0e+00 |
| Bacteroides_H | Bacteroidaceae | 20.40 | 18.14 | 11.26 | 100% | +1.44 | 2.8e-294 |
| Faecalibacterium | Ruminococcaceae | 7.88 | 5.95 | 7.08 | 99% | +0.53 | 1.0e-09 |
| Agathobacter | Lachnospiraceae | 3.97 | 2.22 | 2.67 | 96% | +1.12 | 2.3e-51 |
| Parabacteroides_B | Tannerellaceae | 3.10 | 2.08 | 2.24 | 93% | +0.34 | 5.1e-37 |
| Blautia_A_141781 | Lachnospiraceae | 2.87 | 2.22 | 2.60 | 100% | +0.42 | 9.0e-18 |
| Alistipes_A_871400 | Rikenellaceae | 2.19 | 1.28 | 3.05 | 91% | -1.03 | 7.9e-37 |
| Lachnospira | Lachnospiraceae | 1.66 | 0.99 | 1.51 | 96% | +0.28 | 5.5e-05 |
| Gemmiger_A | Ruminococcaceae | 1.62 | 0.93 | 2.11 | 89% | -1.07 | 2.9e-28 |
| Prevotella | Bacteroidaceae | 1.34 | 0.06 | 6.60 | 73% | -2.55 | 6.0e-91 |

## MT4 - Faecalibacterium-Phocaeicola_A type; markers Coprococcus_A_121497, Ruminococcus_C_58660 / Lachnospirales-rich

n = 1,745 (11.3 % of the cohort). UPF-neutral: OR Q4 vs Q1 1.18 (0.87-1.61), q_BH 0.42, CMH-protocol p 0.31, n 183.

### Top 15 enriched genera (92 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Coprococcus_A_121497 | Lachnospiraceae | +4.53 | 1.32 | 0.46 | 78% | 47% | 2.0e-203 |
| Ruminococcus_C_58660 | Ruminococcaceae | +4.41 | 0.44 | 0.13 | 76% | 42% | 2.0e-245 |
| Hominimerdicola | Ruminococcaceae | +3.86 | 0.83 | 0.33 | 84% | 55% | 6.7e-168 |
| Hominisplanchenecus_A | Lachnospiraceae | +3.85 | 0.29 | 0.11 | 86% | 56% | 1.0e-228 |
| Eubacterium_F | Lachnospiraceae | +3.46 | 0.38 | 0.19 | 93% | 66% | 2.0e-178 |
| Hominicoprocola | Oscillospiraceae | +3.42 | 1.20 | 0.72 | 96% | 73% | 7.7e-126 |
| Butyribacter | Lachnospiraceae | +3.37 | 0.29 | 0.11 | 86% | 59% | 3.1e-175 |
| Ruminococcus_E | Acutalibacteraceae | +3.28 | 2.11 | 0.95 | 91% | 73% | 1.8e-180 |
| Limivivens | Lachnospiraceae | +3.28 | 0.08 | 0.04 | 86% | 54% | 3.9e-203 |
| SFMI01 | Aristaeellaceae | +3.22 | 1.74 | 1.03 | 85% | 62% | 2.1e-94 |
| UBA3402 | Lachnospiraceae | +3.01 | 0.09 | 0.05 | 83% | 53% | 4.4e-148 |
| Agathobacter | Lachnospiraceae | +2.95 | 6.35 | 2.40 | 100% | 93% | 0.0e+00 |
| Porcincola | Lachnospiraceae | +2.93 | 0.20 | 0.11 | 91% | 67% | 9.8e-166 |
| Bariatricus | Lachnospiraceae | +2.85 | 0.29 | 0.15 | 95% | 75% | 4.5e-206 |
| Eubacterium_G | Lachnospiraceae | +2.83 | 0.24 | 0.12 | 95% | 74% | 9.1e-171 |

### Top 15 depleted genera (8 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| CAG-138 (unclassified genus) | CAG-138 | -1.51 | 0.01 | 0.10 | 15% | 27% | 1.0e-35 |
| CAG-314 | CAG-314 | -1.27 | 0.01 | 0.06 | 8% | 20% | 2.0e-34 |
| CAG-313 | CAG-313 | -1.19 | 0.03 | 0.10 | 17% | 27% | 3.5e-23 |
| Desulfovibrio | Desulfovibrionaceae | -1.13 | 0.08 | 0.12 | 29% | 38% | 7.7e-17 |
| Porcipelethomonas | Ruminococcaceae | -1.08 | 0.11 | 0.15 | 19% | 28% | 2.2e-16 |
| Pradoshia | EAG3 | -1.07 | 0.05 | 0.21 | 11% | 19% | 5.4e-19 |
| Otoolea_134252 | Lachnospiraceae | -1.06 | 0.00 | 0.02 | 11% | 22% | 1.4e-29 |
| Escherichia | Enterobacteriaceae_A | -1.03 | 0.08 | 0.52 | 31% | 39% | 4.4e-16 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Faecalibacterium | Ruminococcaceae | 13.51 | 12.04 | 6.39 | 100% | +1.91 | 0.0e+00 |
| Phocaeicola_A | Bacteroidaceae | 10.76 | 9.61 | 13.73 | 100% | +0.36 | 1.6e-05 |
| Bacteroides_H | Bacteroidaceae | 8.18 | 7.10 | 13.02 | 100% | -0.14 | 2.0e-43 |
| Agathobacter | Lachnospiraceae | 6.35 | 4.77 | 2.40 | 100% | +2.95 | 0.0e+00 |
| Blautia_A_141781 | Lachnospiraceae | 3.59 | 3.01 | 2.52 | 100% | +0.98 | 2.9e-157 |
| Gemmiger_A | Ruminococcaceae | 3.35 | 2.58 | 1.88 | 100% | +2.11 | 3.3e-219 |
| Lachnospira | Lachnospiraceae | 2.23 | 1.70 | 1.44 | 100% | +1.73 | 3.5e-143 |
| Alistipes_A_871400 | Rikenellaceae | 2.21 | 1.68 | 3.02 | 100% | +0.64 | 2.2e-03 |
| Prevotella | Bacteroidaceae | 2.21 | 0.22 | 6.37 | 87% | +0.48 | 7.1e-02 |
| Ruminococcus_E | Acutalibacteraceae | 2.11 | 1.28 | 0.95 | 91% | +3.28 | 1.8e-180 |

## MT5 - Bacteroides_H-Phocaeicola_A type (not distinctive); markers CAG-269, Pradoshia / Agathobacter-poor

n = 1,515 (9.8 % of the cohort). UPF-neutral: OR Q4 vs Q1 0.73 (0.52-1.01), q_BH 0.21, CMH-protocol p 0.071, n 153.

### Top 15 enriched genera (18 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| CAG-269 | CAG-508 | +2.94 | 1.64 | 0.71 | 85% | 66% | 2.5e-78 |
| Pradoshia | EAG3 | +2.92 | 0.69 | 0.14 | 38% | 16% | 2.1e-111 |
| SFMI01 | Aristaeellaceae | +2.76 | 1.86 | 1.03 | 81% | 63% | 5.0e-63 |
| CAG-273 | CAG-508 | +2.75 | 1.31 | 0.58 | 70% | 51% | 2.3e-59 |
| Enterococcus_H | Enterococcaceae | +2.40 | 0.47 | 0.16 | 50% | 32% | 5.2e-65 |
| CAG-508 (unclassified genus) | CAG-508 | +2.15 | 0.97 | 0.37 | 62% | 47% | 1.5e-41 |
| CAG-302 | UBA660 | +2.05 | 0.50 | 0.17 | 45% | 30% | 6.2e-44 |
| Escherichia | Enterobacteriaceae_A | +1.83 | 1.42 | 0.37 | 49% | 37% | 2.4e-38 |
| Pseudomonas_E | Pseudomonadaceae | +1.60 | 0.70 | 0.18 | 27% | 16% | 7.5e-36 |
| Acinetobacter | Moraxellaceae | +1.58 | 2.03 | 0.39 | 25% | 16% | 6.1e-25 |
| Coprococcus_A_121497 | Lachnospiraceae | +1.55 | 0.52 | 0.56 | 65% | 49% | 1.2e-11 |
| Clostridium_T | Clostridiaceae | +1.51 | 0.80 | 0.31 | 74% | 67% | 8.3e-38 |
| Vescimonas | Oscillospiraceae | +1.49 | 1.22 | 1.13 | 95% | 83% | 6.4e-13 |
| UBA660 (unclassified genus) | UBA660 | +1.28 | 0.15 | 0.08 | 42% | 31% | 3.1e-21 |
| RUG13038 | UBA660 | +1.25 | 0.20 | 0.06 | 29% | 20% | 2.0e-21 |

### Top 15 depleted genera (90 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Alitiscatomonas | Lachnospiraceae | -4.50 | 0.08 | 0.25 | 51% | 88% | 1.7e-257 |
| Enterocloster | Lachnospiraceae | -4.45 | 0.11 | 0.36 | 56% | 91% | 1.3e-252 |
| Porcincola | Lachnospiraceae | -4.29 | 0.04 | 0.13 | 33% | 74% | 2.7e-205 |
| Brotaphodocola | Lachnospiraceae | -4.05 | 0.06 | 0.16 | 44% | 82% | 5.8e-187 |
| Lawsonibacter | Oscillospiraceae | -3.95 | 0.10 | 0.33 | 63% | 92% | 6.6e-245 |
| Anaerotignaceae (unclassified genus) | Anaerotignaceae | -3.68 | 0.01 | 0.04 | 17% | 58% | 2.5e-173 |
| Roseburia_A | Lachnospiraceae | -3.19 | 0.30 | 0.94 | 70% | 90% | 2.5e-149 |
| Merdimmobilis | Ruminococcaceae | -3.11 | 0.02 | 0.04 | 23% | 58% | 2.2e-115 |
| Laedolimicola | Lachnospiraceae | -3.07 | 0.02 | 0.04 | 24% | 59% | 3.5e-115 |
| Oscillospiraceae (unclassified genus) | Oscillospiraceae | -3.03 | 0.06 | 0.12 | 52% | 80% | 8.9e-113 |
| Sutterella | Burkholderiaceae_A | -2.98 | 0.06 | 0.27 | 21% | 45% | 8.2e-84 |
| Clostridium_R | Lachnospiraceae | -2.98 | 0.08 | 0.17 | 51% | 76% | 3.6e-113 |
| Dysosmobacter | Oscillospiraceae | -2.97 | 0.20 | 0.46 | 73% | 92% | 1.2e-182 |
| Eisenbergiella | Lachnospiraceae | -2.95 | 0.12 | 0.28 | 57% | 83% | 6.0e-94 |
| Negativibacillus | Ruminococcaceae | -2.88 | 0.03 | 0.09 | 24% | 54% | 6.2e-94 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Bacteroides_H | Bacteroidaceae | 9.94 | 6.92 | 12.75 | 100% | -0.41 | 9.1e-30 |
| Phocaeicola_A | Bacteroidaceae | 8.41 | 5.74 | 13.93 | 99% | -0.79 | 1.3e-82 |
| Faecalibacterium | Ruminococcaceae | 4.33 | 2.81 | 7.50 | 99% | -0.73 | 5.4e-101 |
| Akkermansia | Akkermansiaceae | 3.13 | 0.24 | 2.23 | 74% | +0.27 | 4.3e-02 |
| Prevotella | Bacteroidaceae | 2.93 | 0.19 | 6.22 | 74% | -0.76 | 4.9e-03 |
| Alistipes_A_871400 | Rikenellaceae | 2.83 | 1.63 | 2.95 | 97% | +0.17 | 1.9e-02 |
| Gemmiger_A | Ruminococcaceae | 2.61 | 1.32 | 1.98 | 98% | +0.74 | 4.6e-05 |
| Blautia_A_141781 | Lachnospiraceae | 2.24 | 1.46 | 2.68 | 100% | -0.43 | 1.0e-30 |
| Parabacteroides_B | Tannerellaceae | 2.13 | 1.18 | 2.38 | 96% | -0.18 | 4.2e-11 |
| Acinetobacter | Moraxellaceae | 2.03 | 0.00 | 0.39 | 25% | +1.58 | 6.1e-25 |

## MT6 - Bacteroides_H-Blautia_A_141781 type; markers Ruminococcus_B, Thomasclavelia / Phocaeicola_A-poor

n = 1,390 (9.0 % of the cohort). UPF-neutral: OR Q4 vs Q1 1.18 (0.83-1.67), q_BH 0.42, CMH-protocol p 0.4, n 138.

### Top 15 enriched genera (59 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | +4.37 | 0.42 | 0.10 | 69% | 30% | 3.0e-230 |
| Thomasclavelia | Coprobacillaceae | +3.88 | 0.24 | 0.06 | 83% | 51% | 9.7e-213 |
| Ruthenibacterium | Ruminococcaceae | +3.76 | 0.43 | 0.12 | 94% | 68% | 6.0e-237 |
| Eggerthella | Eggerthellaceae | +3.69 | 0.04 | 0.01 | 57% | 17% | 1.3e-305 |
| Otoolea_134252 | Lachnospiraceae | +3.54 | 0.06 | 0.01 | 55% | 17% | 6.5e-264 |
| Hungatella_A | Lachnospiraceae | +3.23 | 0.18 | 0.03 | 55% | 22% | 2.4e-182 |
| Holdemania | Erysipelotrichaceae | +3.21 | 0.07 | 0.02 | 77% | 46% | 2.3e-178 |
| Clostridium_AP | Lachnospiraceae | +2.79 | 0.04 | 0.01 | 39% | 9% | 2.4e-256 |
| Clostridium_AQ | Erysipelotrichaceae | +2.75 | 0.06 | 0.01 | 45% | 14% | 8.0e-193 |
| Stoquefichus | Coprobacillaceae | +2.69 | 0.07 | 0.01 | 42% | 14% | 2.4e-166 |
| Anaerotignum | Anaerotignaceae | +2.66 | 0.30 | 0.07 | 56% | 36% | 6.7e-81 |
| Blautia_A_141780 | Lachnospiraceae | +2.56 | 0.20 | 0.07 | 63% | 39% | 3.6e-75 |
| UMGS1071 | Acutalibacteraceae | +2.53 | 0.13 | 0.06 | 82% | 60% | 3.5e-95 |
| Sellimonas | Lachnospiraceae | +2.52 | 0.05 | 0.01 | 43% | 17% | 2.7e-135 |
| Longicatena | Erysipelotrichaceae | +2.48 | 0.08 | 0.01 | 35% | 10% | 5.6e-168 |

### Top 15 depleted genera (89 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Hominicoprocola | Oscillospiraceae | -5.66 | 0.30 | 0.82 | 38% | 79% | 5.9e-208 |
| SFMI01 | Aristaeellaceae | -5.30 | 0.14 | 1.20 | 31% | 68% | 1.5e-199 |
| CAG-273 | CAG-508 | -4.84 | 0.12 | 0.70 | 18% | 56% | 3.4e-159 |
| Coprococcus_A_121497 | Lachnospiraceae | -4.69 | 0.13 | 0.60 | 17% | 54% | 1.9e-147 |
| CAG-269 | CAG-508 | -4.42 | 0.42 | 0.84 | 38% | 71% | 6.7e-131 |
| PeH17 | CAG-138 | -4.16 | 0.04 | 0.28 | 8% | 45% | 3.2e-148 |
| Limivicinus | Oscillospiraceae | -4.11 | 0.21 | 0.51 | 45% | 76% | 2.4e-148 |
| RUG13077 | CAG-272 | -4.06 | 0.01 | 0.09 | 11% | 52% | 5.8e-175 |
| Barnesiella_B | Barnesiellaceae | -3.85 | 0.44 | 0.71 | 39% | 69% | 3.7e-89 |
| Angelakisella | Ruminococcaceae | -3.46 | 0.01 | 0.14 | 11% | 41% | 7.8e-122 |
| Onthenecus | Aristaeellaceae | -3.35 | 0.13 | 0.21 | 49% | 79% | 5.9e-101 |
| CAG-302 | UBA660 | -3.28 | 0.05 | 0.22 | 4% | 34% | 2.2e-110 |
| Vescimonas | Oscillospiraceae | -3.23 | 0.51 | 1.20 | 67% | 86% | 1.8e-114 |
| Avispirillum | CAG-272 | -3.14 | 0.00 | 0.05 | 7% | 40% | 1.8e-127 |
| SFLA01 | CAG-382 | -3.10 | 0.00 | 0.04 | 5% | 38% | 1.1e-128 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Bacteroides_H | Bacteroidaceae | 15.60 | 11.31 | 12.17 | 99% | +0.25 | 2.3e-12 |
| Phocaeicola_A | Bacteroidaceae | 9.35 | 6.37 | 13.79 | 94% | -1.68 | 1.0e-53 |
| Faecalibacterium | Ruminococcaceae | 7.97 | 5.18 | 7.11 | 96% | -0.43 | 1.2e-01 |
| Blautia_A_141781 | Lachnospiraceae | 4.66 | 3.26 | 2.44 | 100% | +0.96 | 7.9e-107 |
| Akkermansia | Akkermansiaceae | 4.21 | 0.18 | 2.13 | 71% | +0.00 | 1.1e-01 |
| Agathobacter | Lachnospiraceae | 3.48 | 1.15 | 2.78 | 88% | -0.80 | 3.5e-02 |
| Parabacteroides_B | Tannerellaceae | 2.85 | 1.51 | 2.30 | 87% | -1.08 | 7.7e-02 |
| Gemmiger_A | Ruminococcaceae | 2.77 | 1.23 | 1.97 | 84% | -1.27 | 4.9e-01 |
| Alistipes_A_871400 | Rikenellaceae | 2.74 | 1.22 | 2.95 | 92% | -0.89 | 7.5e-20 |
| Prevotella | Bacteroidaceae | 1.86 | 0.08 | 6.30 | 75% | -1.60 | 4.4e-24 |

## MT7 - Bacteroides_H-Akkermansia type; markers Limiplasma, Aristaeellaceae (unclassified genus) / Agathobacter-poor / Oscillospirales-rich

n = 1,300 (8.4 % of the cohort). UPF-neutral: OR Q4 vs Q1 1.35 (0.97-1.90), q_BH 0.21, CMH-protocol p 0.095, n 150.

### Top 15 enriched genera (115 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Limiplasma | Aristaeellaceae | +5.66 | 0.27 | 0.04 | 86% | 37% | 0.0e+00 |
| Akkermansia | Akkermansiaceae | +4.91 | 7.58 | 1.83 | 94% | 72% | 1.5e-224 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | +4.84 | 0.18 | 0.05 | 90% | 45% | 2.4e-279 |
| Intestinimonas | Oscillospiraceae | +4.78 | 0.19 | 0.04 | 85% | 42% | 6.4e-300 |
| CAG-138 (unclassified genus) | CAG-138 | +4.22 | 0.39 | 0.06 | 60% | 22% | 1.1e-219 |
| UBA5905 | Acutalibacteraceae | +3.94 | 0.15 | 0.05 | 92% | 57% | 6.0e-220 |
| Ruthenibacterium | Ruminococcaceae | +3.93 | 0.49 | 0.12 | 95% | 68% | 7.3e-245 |
| PeH17 | CAG-138 | +3.77 | 0.92 | 0.20 | 66% | 39% | 3.4e-122 |
| Ruminococcaceae (unclassified genus) | Ruminococcaceae | +3.73 | 0.24 | 0.09 | 91% | 59% | 2.6e-177 |
| DSM-8532 (unclassified genus) |  | +3.60 | 0.07 | 0.01 | 50% | 14% | 6.3e-277 |
| SFLA01 | CAG-382 | +3.59 | 0.09 | 0.03 | 68% | 32% | 3.0e-169 |
| Aphodomorpha | CAG-138 | +3.55 | 0.33 | 0.03 | 41% | 8% | 5.1e-299 |
| Faecousia | Oscillospiraceae | +3.55 | 1.93 | 0.76 | 100% | 84% | 3.2e-241 |
| Porcipelethomonas | Ruminococcaceae | +3.45 | 0.37 | 0.12 | 55% | 25% | 2.4e-125 |
| Anaerotruncus | Ruminococcaceae | +3.40 | 0.11 | 0.04 | 88% | 56% | 4.9e-176 |

### Top 15 depleted genera (19 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Haemophilus_D | Pasteurellaceae | -2.41 | 0.02 | 0.22 | 33% | 52% | 4.7e-64 |
| Agathobacter | Lachnospiraceae | -2.03 | 1.30 | 2.98 | 90% | 94% | 3.2e-106 |
| Veillonella_A | Veillonellaceae | -1.97 | 0.02 | 0.14 | 28% | 46% | 9.8e-49 |
| Brotaphodocola | Lachnospiraceae | -1.85 | 0.11 | 0.16 | 66% | 79% | 9.4e-60 |
| Hominisplanchenecus_A | Lachnospiraceae | -1.81 | 0.07 | 0.14 | 48% | 60% | 1.2e-41 |
| Clostridium_R | Lachnospiraceae | -1.72 | 0.09 | 0.17 | 64% | 75% | 1.1e-54 |
| UBA3402 | Lachnospiraceae | -1.62 | 0.03 | 0.06 | 44% | 58% | 1.8e-39 |
| Butyribacter | Lachnospiraceae | -1.37 | 0.06 | 0.14 | 55% | 63% | 1.4e-27 |
| Alitiscatomonas | Lachnospiraceae | -1.36 | 0.13 | 0.25 | 79% | 84% | 7.3e-65 |
| Porcincola | Lachnospiraceae | -1.34 | 0.08 | 0.12 | 63% | 70% | 3.3e-42 |
| Eubacterium_I | Lachnospiraceae | -1.26 | 0.04 | 0.06 | 44% | 55% | 4.3e-21 |
| Limivivens | Lachnospiraceae | -1.23 | 0.03 | 0.05 | 49% | 59% | 3.1e-27 |
| Roseburia_A | Lachnospiraceae | -1.21 | 0.41 | 0.92 | 88% | 88% | 5.9e-59 |
| Fusicatenibacter | Lachnospiraceae | -1.20 | 0.40 | 0.69 | 89% | 93% | 2.0e-50 |
| Coprococcus_A_121497 | Lachnospiraceae | -1.20 | 0.31 | 0.58 | 46% | 51% | 9.5e-14 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Bacteroides_H | Bacteroidaceae | 13.24 | 10.81 | 12.41 | 100% | +0.51 | 1.4e-09 |
| Phocaeicola_A | Bacteroidaceae | 10.54 | 8.60 | 13.65 | 99% | -0.06 | 2.8e-11 |
| Akkermansia | Akkermansiaceae | 7.58 | 3.04 | 1.83 | 94% | +4.91 | 1.5e-224 |
| Alistipes_A_871400 | Rikenellaceae | 5.02 | 3.39 | 2.74 | 100% | +1.78 | 3.1e-97 |
| Faecalibacterium | Ruminococcaceae | 3.73 | 2.51 | 7.50 | 99% | -0.92 | 4.6e-122 |
| Parabacteroides_B | Tannerellaceae | 3.07 | 2.21 | 2.29 | 97% | +1.01 | 1.2e-42 |
| Vescimonas | Oscillospiraceae | 2.44 | 1.51 | 1.02 | 93% | +2.38 | 8.3e-114 |
| Blautia_A_141781 | Lachnospiraceae | 2.24 | 1.56 | 2.67 | 100% | -0.22 | 3.2e-14 |
| Gemmiger_A | Ruminococcaceae | 1.97 | 1.19 | 2.05 | 96% | +0.11 | 2.6e-01 |
| Faecousia | Oscillospiraceae | 1.93 | 1.39 | 0.76 | 100% | +3.55 | 3.2e-241 |

## MT8 - Bifidobacterium-Acinetobacter type; markers Ruminococcus_B, Pseudomonas_E / Phocaeicola_A-poor

n = 1,123 (7.3 % of the cohort). UPF-neutral: OR Q4 vs Q1 1.21 (0.83-1.76), q_BH 0.42, CMH-protocol p 0.37, n 118.

### Top 15 enriched genera (7 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Acinetobacter | Moraxellaceae | +2.01 | 3.72 | 0.31 | 27% | 16% | 2.4e-28 |
| Ruminococcus_B | Lachnospiraceae | +1.73 | 0.39 | 0.11 | 42% | 33% | 2.4e-25 |
| Pseudomonas_E | Pseudomonadaceae | +1.73 | 1.67 | 0.12 | 26% | 16% | 4.1e-24 |
| Enterococcus_H | Enterococcaceae | +1.40 | 0.67 | 0.15 | 41% | 33% | 1.8e-15 |
| Veillonella_A | Veillonellaceae | +1.08 | 1.11 | 0.06 | 44% | 44% | 2.7e-08 |
| Pauljensenia | Actinomycetaceae | +1.06 | 0.10 | 0.01 | 25% | 18% | 3.7e-14 |
| Rothia | Micrococcaceae | +1.02 | 0.58 | 0.01 | 17% | 11% | 4.7e-12 |

### Top 15 depleted genera (189 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Faecousia | Oscillospiraceae | -8.61 | 0.05 | 0.92 | 25% | 90% | 0.0e+00 |
| Hominicoprocola | Oscillospiraceae | -7.97 | 0.05 | 0.83 | 21% | 80% | 0.0e+00 |
| Vescimonas | Oscillospiraceae | -7.51 | 0.09 | 1.22 | 36% | 88% | 0.0e+00 |
| Acetatifactor | Lachnospiraceae | -7.41 | 0.15 | 0.89 | 30% | 88% | 0.0e+00 |
| Limivicinus | Oscillospiraceae | -7.20 | 0.04 | 0.52 | 19% | 78% | 0.0e+00 |
| Dysosmobacter | Oscillospiraceae | -7.19 | 0.09 | 0.46 | 38% | 94% | 0.0e+00 |
| Eubacterium_F | Lachnospiraceae | -6.70 | 0.02 | 0.23 | 12% | 74% | 8.1e-295 |
| Onthenecus | Aristaeellaceae | -6.51 | 0.03 | 0.22 | 21% | 80% | 3.0e-291 |
| Oscillospiraceae (unclassified genus) | Oscillospiraceae | -6.39 | 0.02 | 0.13 | 18% | 82% | 0.0e+00 |
| SFMI01 | Aristaeellaceae | -6.35 | 0.06 | 1.19 | 20% | 68% | 3.5e-217 |
| Alistipes_A_871400 | Rikenellaceae | -6.30 | 0.93 | 3.09 | 63% | 97% | 0.0e+00 |
| Porcincola | Lachnospiraceae | -6.29 | 0.01 | 0.13 | 13% | 74% | 3.4e-303 |
| Anaerovoracaceae (unclassified genus) | Anaerovoracaceae | -6.22 | 0.01 | 0.09 | 9% | 73% | 0.0e+00 |
| Ruminiclostridium_E | Ruminococcaceae | -6.21 | 0.03 | 0.67 | 15% | 67% | 1.1e-225 |
| Barnesiella_B | Barnesiellaceae | -6.05 | 0.13 | 0.73 | 24% | 70% | 1.1e-200 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Bacteroides_H | Bacteroidaceae | 11.53 | 3.61 | 12.55 | 91% | -2.57 | 1.0e-58 |
| Phocaeicola_A | Bacteroidaceae | 9.35 | 2.02 | 13.71 | 87% | -3.61 | 2.0e-120 |
| Bifidobacterium | Bifidobacteriaceae | 4.99 | 0.23 | 1.00 | 74% | +0.27 | 5.9e-05 |
| Prevotella | Bacteroidaceae | 4.69 | 0.04 | 5.99 | 60% | -2.96 | 2.4e-44 |
| Acinetobacter | Moraxellaceae | 3.72 | 0.00 | 0.31 | 27% | +2.01 | 2.4e-28 |
| Faecalibacterium | Ruminococcaceae | 2.95 | 0.55 | 7.52 | 79% | -5.12 | 3.8e-275 |
| Blautia_A_141781 | Lachnospiraceae | 2.58 | 0.86 | 2.64 | 88% | -2.46 | 1.1e-71 |
| Akkermansia | Akkermansiaceae | 2.54 | 0.00 | 2.30 | 46% | -4.01 | 1.2e-82 |
| Escherichia | Enterobacteriaceae_A | 1.97 | 0.00 | 0.36 | 41% | +0.86 | 6.5e-06 |
| Parabacteroides_B | Tannerellaceae | 1.89 | 0.26 | 2.39 | 72% | -4.22 | 1.2e-134 |

## MT9 - Prevotella-Faecalibacterium type; markers CAG-273, PeH17 / Phocaeicola_A-poor

n = 1,126 (7.3 % of the cohort). UPF-neutral: OR Q4 vs Q1 0.78 (0.57-1.07), q_BH 0.21, CMH-protocol p 0.15, n 172.

### Top 15 enriched genera (119 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Prevotella | Bacteroidaceae | +7.58 | 18.71 | 4.90 | 100% | 78% | 0.0e+00 |
| CAG-273 | CAG-508 | +6.25 | 1.42 | 0.59 | 95% | 49% | 1.8e-234 |
| PeH17 | CAG-138 | +5.92 | 0.49 | 0.24 | 89% | 38% | 2.0e-249 |
| CAG-177 | Acutalibacteraceae | +5.74 | 0.53 | 0.17 | 74% | 25% | 2.2e-271 |
| Angelakisella | Ruminococcaceae | +5.70 | 0.33 | 0.11 | 85% | 35% | 1.3e-267 |
| Coprococcus_A_121497 | Lachnospiraceae | +5.57 | 1.17 | 0.51 | 89% | 48% | 1.9e-181 |
| CAG-302 | UBA660 | +5.41 | 0.44 | 0.18 | 75% | 28% | 5.1e-242 |
| QALR01 | CAG-272 | +5.33 | 0.34 | 0.02 | 58% | 10% | 0.0e+00 |
| CAG-508 (unclassified genus) | CAG-508 | +5.25 | 0.86 | 0.40 | 87% | 46% | 1.2e-184 |
| RUG13077 | CAG-272 | +5.19 | 0.23 | 0.07 | 91% | 45% | 1.1e-259 |
| Avispirillum | CAG-272 | +5.04 | 0.12 | 0.04 | 83% | 33% | 2.5e-274 |
| UBA737 | Acutalibacteraceae | +5.02 | 0.15 | 0.04 | 79% | 31% | 3.0e-279 |
| SFMI01 | Aristaeellaceae | +5.01 | 1.53 | 1.08 | 98% | 62% | 3.3e-146 |
| Paraprevotella | Bacteroidaceae | +4.93 | 0.99 | 0.60 | 68% | 30% | 1.6e-139 |
| UBA660 (unclassified genus) | UBA660 | +4.87 | 0.23 | 0.07 | 73% | 29% | 2.4e-227 |

### Top 15 depleted genera (18 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Thomasclavelia | Coprobacillaceae | -2.78 | 0.01 | 0.08 | 29% | 56% | 4.4e-83 |
| UMGS1071 | Acutalibacteraceae | -2.67 | 0.02 | 0.07 | 38% | 64% | 1.7e-74 |
| Ruminococcus_B | Lachnospiraceae | -2.54 | 0.02 | 0.14 | 10% | 36% | 3.1e-68 |
| Phascolarctobacterium_A_40086 | Acidaminococcaceae | -1.67 | 0.37 | 0.59 | 49% | 59% | 1.0e-19 |
| Hungatella_A | Lachnospiraceae | -1.66 | 0.00 | 0.05 | 8% | 26% | 3.0e-42 |
| Eggerthella | Eggerthellaceae | -1.64 | 0.00 | 0.01 | 3% | 22% | 8.6e-53 |
| Ruthenibacterium | Ruminococcaceae | -1.63 | 0.04 | 0.16 | 62% | 71% | 3.8e-48 |
| Otoolea_134252 | Lachnospiraceae | -1.61 | 0.00 | 0.02 | 3% | 22% | 1.3e-49 |
| Bacteroides_H | Bacteroidaceae | -1.52 | 3.96 | 13.15 | 100% | 99% | 1.5e-249 |
| Holdemania | Erysipelotrichaceae | -1.44 | 0.01 | 0.03 | 37% | 50% | 6.4e-33 |
| Clostridium_AQ | Erysipelotrichaceae | -1.19 | 0.00 | 0.02 | 5% | 18% | 4.7e-32 |
| Otoolea_135853 | Lachnospiraceae | -1.19 | 0.00 | 0.02 | 6% | 19% | 2.1e-29 |
| Dielma | Erysipelotrichaceae | -1.13 | 0.00 | 0.01 | 5% | 18% | 8.2e-30 |
| Emergencia | Anaerovoracaceae | -1.12 | 0.00 | 0.01 | 7% | 20% | 3.4e-26 |
| Stoquefichus | Coprobacillaceae | -1.10 | 0.00 | 0.02 | 6% | 18% | 6.9e-27 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Prevotella | Bacteroidaceae | 18.71 | 16.66 | 4.90 | 100% | +7.58 | 0.0e+00 |
| Faecalibacterium | Ruminococcaceae | 7.66 | 6.48 | 7.15 | 100% | +0.83 | 1.8e-15 |
| Phocaeicola_A | Bacteroidaceae | 5.60 | 4.29 | 14.00 | 100% | -1.03 | 3.7e-147 |
| Bacteroides_H | Bacteroidaceae | 3.96 | 3.11 | 13.15 | 100% | -1.52 | 1.5e-249 |
| Agathobacter | Lachnospiraceae | 2.13 | 1.15 | 2.90 | 98% | +0.50 | 2.4e-01 |
| Vescimonas | Oscillospiraceae | 2.12 | 1.55 | 1.06 | 100% | +3.43 | 1.4e-165 |
| Blautia_A_141781 | Lachnospiraceae | 1.97 | 1.58 | 2.69 | 100% | -0.10 | 2.1e-14 |
| Alistipes_A_871400 | Rikenellaceae | 1.93 | 1.33 | 3.01 | 98% | -0.02 | 1.5e-20 |
| Faecousia | Oscillospiraceae | 1.68 | 1.25 | 0.79 | 100% | +3.46 | 6.2e-199 |
| SFMI01 | Aristaeellaceae | 1.53 | 0.74 | 1.08 | 98% | +5.01 | 3.3e-146 |

## MT10 - Prevotella-Agathobacter type; markers Sutterella, Ruminococcus_C_58660 / Bacteroides_H-poor

n = 864 (5.6 % of the cohort). UPF-neutral: OR Q4 vs Q1 1.07 (0.73-1.56), q_BH 0.77, CMH-protocol p 0.79, n 113.

### Top 15 enriched genera (24 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Prevotella | Bacteroidaceae | +9.32 | 51.06 | 3.23 | 100% | 79% | 0.0e+00 |
| Sutterella | Burkholderiaceae_A | +3.50 | 0.45 | 0.24 | 70% | 41% | 8.0e-68 |
| Ruminococcus_C_58660 | Ruminococcaceae | +3.48 | 0.23 | 0.16 | 77% | 44% | 1.5e-64 |
| Paraprevotella | Bacteroidaceae | +3.30 | 0.75 | 0.62 | 58% | 32% | 1.1e-48 |
| Holdemanella | Erysipelotrichaceae | +3.03 | 0.23 | 0.18 | 55% | 26% | 3.2e-62 |
| Coprococcus_A_121497 | Lachnospiraceae | +2.86 | 0.62 | 0.55 | 74% | 49% | 9.3e-32 |
| Wujia | Lachnospiraceae | +2.78 | 0.41 | 0.35 | 59% | 34% | 1.1e-45 |
| Catenibacterium | Coprobacillaceae | +2.72 | 0.35 | 0.12 | 33% | 11% | 3.1e-78 |
| Alloprevotella | Bacteroidaceae | +2.71 | 1.23 | 0.16 | 30% | 14% | 6.8e-47 |
| Haemophilus_D | Pasteurellaceae | +2.50 | 0.27 | 0.20 | 72% | 50% | 9.9e-47 |
| Phascolarctobacterium_A_39470 | Acidaminococcaceae | +2.06 | 0.22 | 0.09 | 30% | 14% | 9.7e-44 |
| CAG-177 | Acutalibacteraceae | +2.02 | 0.25 | 0.19 | 47% | 28% | 6.7e-29 |
| Acetatifactor | Lachnospiraceae | +1.62 | 0.81 | 0.83 | 96% | 83% | 3.1e-14 |
| Roseburia_C | Lachnospiraceae | +1.53 | 0.21 | 0.20 | 48% | 32% | 2.1e-18 |
| Porcincola | Lachnospiraceae | +1.45 | 0.11 | 0.12 | 85% | 69% | 4.5e-07 |

### Top 15 depleted genera (76 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruthenibacterium | Ruminococcaceae | -3.48 | 0.02 | 0.16 | 42% | 72% | 1.9e-110 |
| Thomasclavelia | Coprobacillaceae | -3.24 | 0.01 | 0.08 | 23% | 55% | 8.2e-85 |
| Akkermansia | Akkermansiaceae | -2.83 | 0.34 | 2.43 | 63% | 75% | 1.4e-53 |
| Intestinimonas | Oscillospiraceae | -2.82 | 0.01 | 0.05 | 18% | 47% | 1.8e-70 |
| Acutalibacteraceae (unclassified genus) | Acutalibacteraceae | -2.77 | 0.02 | 0.11 | 33% | 60% | 1.5e-65 |
| UBA5905 | Acutalibacteraceae | -2.66 | 0.02 | 0.06 | 37% | 61% | 7.3e-68 |
| UMGS1071 | Acutalibacteraceae | -2.63 | 0.02 | 0.07 | 39% | 63% | 6.5e-65 |
| Enterenecus | Oscillospiraceae | -2.41 | 0.01 | 0.03 | 19% | 45% | 1.9e-56 |
| Holdemania | Erysipelotrichaceae | -2.41 | 0.01 | 0.03 | 25% | 51% | 1.5e-59 |
| Ruminococcus_B | Lachnospiraceae | -2.22 | 0.01 | 0.14 | 14% | 35% | 1.2e-40 |
| Monoglobus | Monoglobaceae | -2.18 | 0.00 | 0.04 | 7% | 30% | 2.1e-48 |
| Phascolarctobacterium_A_40086 | Acidaminococcaceae | -2.16 | 0.35 | 0.59 | 44% | 59% | 2.5e-25 |
| Christensenellales (unclassified genus) |  | -2.10 | 0.02 | 0.06 | 33% | 53% | 1.8e-41 |
| Anaeromassilibacillus | Acutalibacteraceae | -2.05 | 0.00 | 0.02 | 11% | 34% | 2.6e-47 |
| Bacteroides_H | Bacteroidaceae | -1.95 | 3.34 | 13.02 | 100% | 99% | 1.1e-233 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Prevotella | Bacteroidaceae | 51.06 | 50.26 | 3.23 | 100% | +9.32 | 0.0e+00 |
| Phocaeicola_A | Bacteroidaceae | 5.87 | 4.33 | 13.84 | 100% | -0.98 | 1.3e-102 |
| Faecalibacterium | Ruminococcaceae | 4.72 | 3.41 | 7.33 | 100% | -0.09 | 1.1e-27 |
| Bacteroides_H | Bacteroidaceae | 3.34 | 2.38 | 13.02 | 100% | -1.95 | 1.1e-233 |
| Agathobacter | Lachnospiraceae | 1.81 | 0.96 | 2.90 | 99% | +0.31 | 5.9e-05 |
| Blautia_A_141781 | Lachnospiraceae | 1.39 | 1.08 | 2.71 | 100% | -0.73 | 7.8e-80 |
| Dialister | Dialisteraceae | 1.36 | 0.25 | 0.97 | 68% | +1.27 | 3.1e-10 |
| Alistipes_A_871400 | Rikenellaceae | 1.32 | 0.78 | 3.03 | 96% | -1.07 | 1.4e-70 |
| Alloprevotella | Bacteroidaceae | 1.23 | 0.00 | 0.16 | 30% | +2.71 | 6.8e-47 |
| Parabacteroides_B | Tannerellaceae | 1.20 | 0.83 | 2.42 | 99% | -0.32 | 3.5e-51 |
