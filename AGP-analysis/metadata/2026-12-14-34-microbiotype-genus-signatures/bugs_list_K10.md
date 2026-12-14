# Bugs list - dmm_K10 (primary cohort, n = 9,127 samples)

Per component: in-vs-out Mann-Whitney U on ppm, BH across all 276 genera x 10 components; discriminating = q < 0.01 and |log2FC| >= 1 (log2FC of the geometric mean of ppm + 1). 'mean % in/out' = mean relative abundance (% of reads) inside / outside the component; prev. = fraction of samples with the genus. UPF line: step 29, Q4 vs Q1 of UPF % energy (quartiles within FFQ protocol); direction given only when q_BH < 0.05 and CMH-on-protocol p < 0.05.

## Overview

| component | n | % of cohort | composition label | UPF % energy | n enriched / depleted | top 8 enriched, q < 0.01 (log2FC) |
|---|---|---|---|---|---|---|
| MT1 | 1,265 | 13.9 | Phocaeicola_A-Bacteroides_H type; markers Eubacterium_F, Acetatifactor / Prevotella-poor | neutral (OR 0.86, q 0.53) | 35 / 30 | Eubacterium_F (+2.15); Acetatifactor (+2.13); Hominicoprocola (+2.02); Parasutterella (+1.94); Merdimmobilis (+1.86); Roseburia_A (+1.77); Phocaeicola_A (+1.77); Porcincola (+1.75) |
| MT2 | 1,263 | 13.8 | Phocaeicola_A-Faecalibacterium type; markers PeH17, SFMI01 | depleted (OR 0.62, q 0.031) | 167 / 2 | PeH17 (+7.27); SFMI01 (+6.57); RUG13077 (+6.15); Avispirillum (+6.06); SFLA01 (+5.88); CAG-273 (+5.81); CAG-138 (unclassified genus) (+5.68); Angelakisella (+5.67) |
| MT3 | 1,168 | 12.8 | Phocaeicola_A-Bacteroides_H type; markers Ruminococcus_B, Otoolea_134252 / Prevotella-poor / Lachnospirales-rich | enriched (OR 1.60, q 0.031) | 10 / 150 | Ruminococcus_B (+3.11); Phocaeicola_A (+2.05); Bacteroides_H (+1.44); Otoolea_134252 (+1.42); Enterocloster (+1.42); Blautia_A_141780 (+1.32); Thomasclavelia (+1.24); Lawsonibacter (+1.19) |
| MT4 | 1,098 | 12.0 | Faecalibacterium-Phocaeicola_A type; markers Ruminococcus_C_58660, Coprococcus_A_121497 / Lachnospirales-rich | neutral (OR 1.46, q 0.11) | 89 / 11 | Ruminococcus_C_58660 (+4.21); Coprococcus_A_121497 (+3.92); Hominisplanchenecus_A (+3.85); Hominimerdicola (+3.72); Butyribacter (+3.27); Limivivens (+3.26); Eubacterium_F (+3.25); Ruminococcus_E (+3.11) |
| MT5 | 916 | 10.0 | Akkermansia-Bacteroides_H type; markers CAG-273, Pradoshia / Agathobacter-poor | neutral (OR 0.63, q 0.099) | 19 / 86 | CAG-273 (+2.96); Pradoshia (+2.76); SFMI01 (+2.72); CAG-269 (+2.70); CAG-302 (+2.39); CAG-508 (unclassified genus) (+2.33); Enterococcus_H (+2.14); Escherichia (+1.79) |
| MT6 | 823 | 9.0 | Bacteroides_H-Akkermansia type; markers Limiplasma, Intestinimonas / Prevotella-poor | neutral (OR 1.43, q 0.13) | 103 / 27 | Limiplasma (+5.39); Intestinimonas (+5.09); Akkermansia (+4.84); Aristaeellaceae (unclassified genus) (+4.57); CAG-138 (unclassified genus) (+4.33); Porcipelethomonas (+4.24); DSM-8532 (unclassified genus) (+4.02); SFLA01 (+3.92) |
| MT7 | 792 | 8.7 | Bacteroides_H-Faecalibacterium type; markers Ruminococcus_B, Thomasclavelia / Phocaeicola_A-poor | neutral (OR 0.98, q 1) | 62 / 94 | Ruminococcus_B (+4.20); Thomasclavelia (+4.10); Ruthenibacterium (+3.71); Holdemania (+3.57); Eggerthella (+3.47); Otoolea_134252 (+3.39); Hungatella_A (+3.20); Stoquefichus (+3.04) |
| MT8 | 703 | 7.7 | Prevotella-Faecalibacterium type; markers CAG-273, Angelakisella / Phocaeicola_A-poor | neutral (OR 0.81, q 0.48) | 119 / 20 | Prevotella (+7.84); CAG-273 (+5.71); Angelakisella (+5.69); QALR01 (+5.61); PeH17 (+5.60); CAG-177 (+5.43); Avispirillum (+4.98); Paraprevotella (+4.88) |
| MT9 | 604 | 6.6 | Stenotrophomonas_A-Acinetobacter type; markers Pseudomonas_E, Ruminococcus_B / Phocaeicola_A-poor | neutral (OR 1.09, q 0.9) | 6 / 197 | Stenotrophomonas_A (+2.77); Acinetobacter (+2.45); Pseudomonas_E (+2.18); Ruminococcus_B (+1.42); Enterococcus_H (+1.19); Escherichia (+1.12); Faecalimonas (+0.92); Pauljensenia (+0.83) |
| MT10 | 495 | 5.4 | Prevotella-Agathobacter type; markers Sutterella, Ruminococcus_C_58660 / Phocaeicola_A-poor | neutral (OR 0.93, q 0.9) | 20 / 79 | Prevotella (+9.22); Sutterella (+3.44); Ruminococcus_C_58660 (+3.19); Paraprevotella (+3.08); Holdemanella (+3.02); Coprococcus_A_121497 (+3.00); Alloprevotella (+2.91); Wujia (+2.66) |

## MT1 - Phocaeicola_A-Bacteroides_H type; markers Eubacterium_F, Acetatifactor / Prevotella-poor

n = 1,265 (13.9 % of the cohort). UPF-neutral: OR Q4 vs Q1 0.86 (0.62-1.19), q_BH 0.53, CMH-protocol p 0.4, n 174.

### Top 15 enriched genera (35 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Eubacterium_F | Lachnospiraceae | +2.15 | 0.32 | 0.21 | 88% | 70% | 9.3e-43 |
| Acetatifactor | Lachnospiraceae | +2.13 | 1.35 | 0.75 | 96% | 84% | 1.5e-57 |
| Hominicoprocola | Oscillospiraceae | +2.02 | 0.98 | 0.81 | 91% | 77% | 1.0e-26 |
| Parasutterella | Burkholderiaceae_A | +1.94 | 0.44 | 0.25 | 74% | 60% | 4.2e-34 |
| Merdimmobilis | Ruminococcaceae | +1.86 | 0.05 | 0.04 | 71% | 52% | 9.5e-41 |
| Roseburia_A | Lachnospiraceae | +1.77 | 1.11 | 0.81 | 97% | 87% | 7.7e-45 |
| Phocaeicola_A | Bacteroidaceae | +1.77 | 21.72 | 11.80 | 100% | 98% | 3.8e-246 |
| Porcincola | Lachnospiraceae | +1.75 | 0.14 | 0.13 | 86% | 69% | 4.4e-27 |
| Butyribacter | Lachnospiraceae | +1.73 | 0.18 | 0.13 | 77% | 62% | 5.2e-30 |
| Alistipes_A_871400 | Rikenellaceae | +1.73 | 4.18 | 2.72 | 100% | 95% | 2.6e-105 |
| Phascolarctobacterium_A_40086 | Acidaminococcaceae | +1.71 | 0.75 | 0.57 | 69% | 57% | 1.0e-21 |
| Clostridium_R | Lachnospiraceae | +1.71 | 0.20 | 0.15 | 88% | 73% | 2.0e-33 |
| Alistipes_A_871404 | Rikenellaceae | +1.70 | 0.14 | 0.12 | 77% | 62% | 2.5e-29 |
| Hominimerdicola | Ruminococcaceae | +1.62 | 0.55 | 0.37 | 71% | 59% | 4.4e-23 |
| Alitiscatomonas | Lachnospiraceae | +1.56 | 0.28 | 0.22 | 95% | 83% | 9.2e-34 |

### Top 15 depleted genera (30 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Prevotella | Bacteroidaceae | -2.69 | 1.12 | 6.96 | 73% | 81% | 2.4e-61 |
| Dialister | Dialisteraceae | -2.01 | 0.57 | 1.01 | 48% | 62% | 2.4e-25 |
| CAG-138 (unclassified genus) | CAG-138 | -1.76 | 0.01 | 0.10 | 13% | 29% | 2.9e-35 |
| CAG-177 | Acutalibacteraceae | -1.73 | 0.11 | 0.22 | 19% | 34% | 7.8e-26 |
| UBA660 (unclassified genus) | UBA660 | -1.60 | 0.04 | 0.11 | 23% | 37% | 1.1e-25 |
| CAG-273 | CAG-508 | -1.56 | 0.36 | 0.78 | 49% | 59% | 5.4e-19 |
| PeH17 | CAG-138 | -1.54 | 0.10 | 0.31 | 36% | 46% | 2.8e-20 |
| CAG-302 | UBA660 | -1.53 | 0.11 | 0.25 | 25% | 38% | 7.4e-20 |
| Onthocola_B | UBA660 | -1.48 | 0.01 | 0.07 | 5% | 19% | 9.6e-34 |
| SFEL01 | CAG-138 | -1.46 | 0.02 | 0.11 | 10% | 23% | 4.5e-27 |
| Corynebacterium | Mycobacteriaceae | -1.42 | 0.09 | 0.37 | 28% | 40% | 1.8e-18 |
| Angelakisella | Ruminococcaceae | -1.40 | 0.08 | 0.14 | 31% | 43% | 7.2e-18 |
| Finegoldia | Peptoniphilaceae | -1.39 | 0.01 | 0.08 | 13% | 27% | 6.8e-28 |
| Peptoniphilus_A | Peptoniphilaceae | -1.38 | 0.01 | 0.07 | 13% | 27% | 3.8e-28 |
| CAG-628 | UBA660 | -1.35 | 0.01 | 0.07 | 2% | 15% | 4.5e-34 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 21.72 | 20.36 | 11.80 | 100% | +1.77 | 3.8e-246 |
| Bacteroides_H | Bacteroidaceae | 18.14 | 16.66 | 11.08 | 100% | +1.39 | 6.1e-192 |
| Faecalibacterium | Ruminococcaceae | 7.60 | 6.21 | 7.37 | 100% | +0.64 | 2.9e-09 |
| Alistipes_A_871400 | Rikenellaceae | 4.18 | 3.24 | 2.72 | 100% | +1.73 | 2.6e-105 |
| Parabacteroides_B | Tannerellaceae | 2.91 | 2.31 | 2.23 | 98% | +1.09 | 1.4e-62 |
| Agathobacter | Lachnospiraceae | 2.53 | 1.54 | 2.87 | 97% | +0.64 | 1.3e-05 |
| Blautia_A_141781 | Lachnospiraceae | 2.15 | 1.82 | 2.62 | 100% | +0.11 | 3.5e-01 |
| Gemmiger_A | Ruminococcaceae | 1.84 | 1.35 | 2.07 | 99% | +0.72 | 1.2e-03 |
| Lachnospira | Lachnospiraceae | 1.70 | 1.23 | 1.36 | 100% | +1.06 | 2.2e-29 |
| Acetatifactor | Lachnospiraceae | 1.35 | 0.60 | 0.75 | 96% | +2.13 | 1.5e-57 |

## MT2 - Phocaeicola_A-Faecalibacterium type; markers PeH17, SFMI01

n = 1,263 (13.8 % of the cohort). UPF-low (Q4 depleted): OR Q4 vs Q1 0.62 (0.44-0.87), q_BH 0.031, CMH-protocol p 0.006, n 160.

### Top 15 enriched genera (167 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| PeH17 | CAG-138 | +7.27 | 0.75 | 0.21 | 95% | 37% | 0.0e+00 |
| SFMI01 | Aristaeellaceae | +6.57 | 3.60 | 0.90 | 100% | 64% | 0.0e+00 |
| RUG13077 | CAG-272 | +6.15 | 0.26 | 0.06 | 96% | 44% | 0.0e+00 |
| Avispirillum | CAG-272 | +6.06 | 0.15 | 0.03 | 90% | 32% | 0.0e+00 |
| SFLA01 | CAG-382 | +5.88 | 0.12 | 0.03 | 88% | 30% | 0.0e+00 |
| CAG-273 | CAG-508 | +5.81 | 1.46 | 0.61 | 93% | 52% | 4.1e-222 |
| CAG-138 (unclassified genus) | CAG-138 | +5.68 | 0.25 | 0.06 | 74% | 19% | 0.0e+00 |
| Angelakisella | Ruminococcaceae | +5.67 | 0.34 | 0.10 | 84% | 35% | 1.6e-278 |
| CAG-313 | CAG-313 | +5.52 | 0.29 | 0.08 | 73% | 21% | 0.0e+00 |
| UBA660 (unclassified genus) | UBA660 | +5.37 | 0.24 | 0.07 | 78% | 28% | 5.6e-272 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | +5.33 | 0.16 | 0.05 | 94% | 45% | 0.0e+00 |
| UBA737 | Acutalibacteraceae | +5.15 | 0.16 | 0.04 | 80% | 31% | 3.3e-290 |
| CAG-302 | UBA660 | +5.14 | 0.42 | 0.20 | 76% | 30% | 7.0e-211 |
| CAG-508 (unclassified genus) | CAG-508 | +5.00 | 1.02 | 0.43 | 89% | 50% | 2.7e-170 |
| Coprococcus_A_121497 | Lachnospiraceae | +4.97 | 1.16 | 0.54 | 88% | 51% | 1.5e-147 |

### Top 15 depleted genera (2 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | -1.68 | 0.04 | 0.12 | 19% | 33% | 4.7e-32 |
| Otoolea_134252 | Lachnospiraceae | -1.31 | 0.00 | 0.02 | 5% | 20% | 2.5e-36 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 9.90 | 8.71 | 13.70 | 100% | +0.15 | 1.2e-12 |
| Faecalibacterium | Ruminococcaceae | 8.26 | 7.04 | 7.27 | 100% | +0.81 | 1.0e-27 |
| Bacteroides_H | Bacteroidaceae | 8.25 | 7.27 | 12.67 | 100% | -0.13 | 2.6e-24 |
| SFMI01 | Aristaeellaceae | 3.60 | 2.56 | 0.90 | 100% | +6.57 | 0.0e+00 |
| Alistipes_A_871400 | Rikenellaceae | 3.45 | 2.68 | 2.84 | 100% | +1.36 | 4.4e-41 |
| Vescimonas | Oscillospiraceae | 2.54 | 2.00 | 1.00 | 100% | +3.68 | 6.7e-266 |
| Akkermansia | Akkermansiaceae | 2.27 | 0.87 | 2.30 | 93% | +3.29 | 1.3e-74 |
| Blautia_A_141781 | Lachnospiraceae | 2.11 | 1.76 | 2.63 | 100% | +0.07 | 2.0e-02 |
| Faecousia | Oscillospiraceae | 2.07 | 1.56 | 0.74 | 100% | +3.71 | 5.3e-308 |
| Agathobacter | Lachnospiraceae | 2.04 | 1.20 | 2.95 | 99% | +0.43 | 7.5e-02 |

## MT3 - Phocaeicola_A-Bacteroides_H type; markers Ruminococcus_B, Otoolea_134252 / Prevotella-poor / Lachnospirales-rich

n = 1,168 (12.8 % of the cohort). UPF-high (Q4 enriched): OR Q4 vs Q1 1.60 (1.15-2.22), q_BH 0.031, CMH-protocol p 0.0062, n 169.

### Top 15 enriched genera (10 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | +3.11 | 0.19 | 0.10 | 57% | 27% | 9.8e-107 |
| Phocaeicola_A | Bacteroidaceae | +2.05 | 26.83 | 11.17 | 100% | 98% | 0.0e+00 |
| Bacteroides_H | Bacteroidaceae | +1.44 | 20.51 | 10.82 | 100% | 99% | 1.1e-187 |
| Otoolea_134252 | Lachnospiraceae | +1.42 | 0.02 | 0.01 | 31% | 16% | 3.7e-41 |
| Enterocloster | Lachnospiraceae | +1.42 | 0.51 | 0.26 | 92% | 87% | 3.2e-59 |
| Blautia_A_141780 | Lachnospiraceae | +1.32 | 0.10 | 0.06 | 50% | 38% | 1.6e-18 |
| Thomasclavelia | Coprobacillaceae | +1.24 | 0.07 | 0.06 | 63% | 50% | 2.3e-16 |
| Lawsonibacter | Oscillospiraceae | +1.19 | 0.45 | 0.27 | 94% | 89% | 3.4e-48 |
| Alitiscatomonas | Lachnospiraceae | +1.07 | 0.32 | 0.22 | 90% | 84% | 1.1e-23 |
| Otoolea_135853 | Lachnospiraceae | +1.01 | 0.03 | 0.01 | 25% | 15% | 3.5e-21 |

### Top 15 depleted genera (150 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| SFMI01 | Aristaeellaceae | -7.14 | 0.08 | 1.45 | 22% | 76% | 1.3e-262 |
| Limivicinus | Oscillospiraceae | -6.50 | 0.08 | 0.61 | 32% | 83% | 1.2e-276 |
| CAG-273 | CAG-508 | -6.07 | 0.07 | 0.82 | 15% | 63% | 4.0e-192 |
| Coprococcus_A_121497 | Lachnospiraceae | -5.94 | 0.09 | 0.71 | 15% | 62% | 1.4e-182 |
| Faecousia | Oscillospiraceae | -5.90 | 0.09 | 1.05 | 59% | 92% | 0.0e+00 |
| Hominicoprocola | Oscillospiraceae | -5.86 | 0.24 | 0.92 | 43% | 84% | 2.7e-213 |
| CAG-269 | CAG-508 | -5.66 | 0.30 | 0.94 | 36% | 78% | 1.0e-169 |
| PeH17 | CAG-138 | -5.43 | 0.00 | 0.33 | 3% | 51% | 3.0e-193 |
| RUG13077 | CAG-272 | -5.41 | 0.00 | 0.10 | 4% | 58% | 2.5e-232 |
| Ruminiclostridium_E | Ruminococcaceae | -5.24 | 0.11 | 0.71 | 29% | 71% | 9.8e-166 |
| CAG-508 (unclassified genus) | CAG-508 | -5.17 | 0.06 | 0.58 | 18% | 61% | 4.4e-159 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | -5.12 | 0.00 | 0.07 | 5% | 59% | 3.6e-225 |
| Vescimonas | Oscillospiraceae | -4.87 | 0.19 | 1.36 | 64% | 91% | 2.4e-259 |
| Angelakisella | Ruminococcaceae | -4.64 | 0.00 | 0.15 | 3% | 47% | 3.3e-168 |
| Onthenecus | Aristaeellaceae | -4.43 | 0.07 | 0.24 | 47% | 83% | 7.0e-178 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 26.83 | 25.61 | 11.17 | 100% | +2.05 | 0.0e+00 |
| Bacteroides_H | Bacteroidaceae | 20.51 | 18.70 | 10.82 | 100% | +1.44 | 1.1e-187 |
| Faecalibacterium | Ruminococcaceae | 7.72 | 5.62 | 7.36 | 100% | +0.36 | 5.2e-02 |
| Agathobacter | Lachnospiraceae | 3.74 | 1.96 | 2.69 | 95% | +0.65 | 1.8e-16 |
| Parabacteroides_B | Tannerellaceae | 3.22 | 2.23 | 2.19 | 95% | +0.49 | 6.7e-33 |
| Blautia_A_141781 | Lachnospiraceae | 2.74 | 2.13 | 2.53 | 100% | +0.33 | 3.8e-08 |
| Alistipes_A_871400 | Rikenellaceae | 2.41 | 1.39 | 3.00 | 93% | -0.78 | 3.5e-12 |
| Gemmiger_A | Ruminococcaceae | 1.64 | 0.94 | 2.10 | 89% | -1.24 | 7.9e-18 |
| Lachnospira | Lachnospiraceae | 1.57 | 0.93 | 1.38 | 96% | +0.14 | 2.6e-02 |
| Prevotella | Bacteroidaceae | 1.42 | 0.05 | 6.85 | 71% | -2.89 | 2.0e-63 |

## MT4 - Faecalibacterium-Phocaeicola_A type; markers Ruminococcus_C_58660, Coprococcus_A_121497 / Lachnospirales-rich

n = 1,098 (12.0 % of the cohort). UPF-neutral: OR Q4 vs Q1 1.46 (1.02-2.09), q_BH 0.11, CMH-protocol p 0.045, n 136.

### Top 15 enriched genera (89 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_C_58660 | Ruminococcaceae | +4.21 | 0.45 | 0.13 | 76% | 44% | 1.6e-141 |
| Coprococcus_A_121497 | Lachnospiraceae | +3.92 | 1.34 | 0.53 | 79% | 53% | 5.1e-101 |
| Hominisplanchenecus_A | Lachnospiraceae | +3.85 | 0.29 | 0.11 | 87% | 57% | 3.3e-149 |
| Hominimerdicola | Ruminococcaceae | +3.72 | 0.84 | 0.33 | 84% | 57% | 5.0e-102 |
| Butyribacter | Lachnospiraceae | +3.27 | 0.29 | 0.11 | 87% | 61% | 8.0e-108 |
| Limivivens | Lachnospiraceae | +3.26 | 0.08 | 0.04 | 86% | 55% | 2.2e-127 |
| Eubacterium_F | Lachnospiraceae | +3.25 | 0.39 | 0.20 | 94% | 69% | 7.0e-108 |
| Ruminococcus_E | Acutalibacteraceae | +3.11 | 2.16 | 0.96 | 92% | 76% | 6.1e-111 |
| Hominicoprocola | Oscillospiraceae | +2.97 | 1.20 | 0.78 | 96% | 76% | 4.0e-61 |
| Agathobacter | Lachnospiraceae | +2.91 | 6.36 | 2.34 | 100% | 94% | 1.1e-231 |
| SFMI01 | Aristaeellaceae | +2.75 | 1.74 | 1.22 | 86% | 67% | 1.7e-41 |
| Porcincola | Lachnospiraceae | +2.74 | 0.20 | 0.12 | 91% | 69% | 1.2e-97 |
| Bariatricus | Lachnospiraceae | +2.74 | 0.29 | 0.15 | 96% | 77% | 8.3e-125 |
| UBA3402 | Lachnospiraceae | +2.73 | 0.09 | 0.05 | 84% | 57% | 3.5e-76 |
| Eisenbergiella | Lachnospiraceae | +2.73 | 0.43 | 0.23 | 96% | 79% | 8.7e-109 |

### Top 15 depleted genera (11 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| CAG-138 (unclassified genus) | CAG-138 | -1.72 | 0.01 | 0.10 | 14% | 28% | 9.4e-29 |
| CAG-313 | CAG-313 | -1.45 | 0.03 | 0.12 | 17% | 30% | 3.8e-20 |
| SFEL01 | CAG-138 | -1.43 | 0.01 | 0.11 | 10% | 22% | 1.0e-21 |
| Pradoshia | EAG3 | -1.40 | 0.06 | 0.25 | 11% | 22% | 1.2e-18 |
| Escherichia | Enterobacteriaceae_A | -1.28 | 0.09 | 0.54 | 31% | 41% | 1.6e-15 |
| CAG-314 | CAG-314 | -1.28 | 0.01 | 0.07 | 9% | 20% | 2.8e-21 |
| QALR01 | CAG-272 | -1.25 | 0.00 | 0.05 | 5% | 17% | 9.0e-26 |
| Onthocola_B | UBA660 | -1.19 | 0.01 | 0.07 | 8% | 18% | 1.1e-18 |
| SFLA01 | CAG-382 | -1.15 | 0.01 | 0.05 | 31% | 39% | 1.7e-16 |
| Desulfovibrio | Desulfovibrionaceae | -1.12 | 0.09 | 0.13 | 31% | 40% | 1.2e-10 |
| UBA1259 | Borkfalkiaceae | -1.08 | 0.01 | 0.04 | 12% | 22% | 5.0e-17 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Faecalibacterium | Ruminococcaceae | 13.34 | 11.87 | 6.59 | 100% | +1.71 | 2.0e-228 |
| Phocaeicola_A | Bacteroidaceae | 10.73 | 9.77 | 13.51 | 100% | +0.28 | 2.5e-03 |
| Bacteroides_H | Bacteroidaceae | 8.43 | 7.22 | 12.55 | 100% | -0.09 | 1.5e-17 |
| Agathobacter | Lachnospiraceae | 6.36 | 4.81 | 2.34 | 100% | +2.91 | 1.1e-231 |
| Blautia_A_141781 | Lachnospiraceae | 3.51 | 2.96 | 2.43 | 100% | +0.95 | 1.8e-106 |
| Gemmiger_A | Ruminococcaceae | 3.35 | 2.60 | 1.86 | 100% | +1.93 | 8.6e-136 |
| Prevotella | Bacteroidaceae | 2.41 | 0.23 | 6.67 | 88% | +0.57 | 1.5e-01 |
| Lachnospira | Lachnospiraceae | 2.21 | 1.73 | 1.30 | 100% | +1.68 | 6.0e-106 |
| Alistipes_A_871400 | Rikenellaceae | 2.20 | 1.66 | 3.02 | 99% | +0.47 | 5.6e-03 |
| Ruminococcus_E | Acutalibacteraceae | 2.16 | 1.31 | 0.96 | 92% | +3.11 | 6.1e-111 |

## MT5 - Akkermansia-Bacteroides_H type; markers CAG-273, Pradoshia / Agathobacter-poor

n = 916 (10.0 % of the cohort). UPF-neutral: OR Q4 vs Q1 0.63 (0.41-0.95), q_BH 0.099, CMH-protocol p 0.033, n 102.

### Top 15 enriched genera (19 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| CAG-273 | CAG-508 | +2.96 | 1.57 | 0.63 | 75% | 55% | 8.3e-43 |
| Pradoshia | EAG3 | +2.76 | 0.68 | 0.18 | 39% | 19% | 3.4e-54 |
| SFMI01 | Aristaeellaceae | +2.72 | 2.02 | 1.20 | 84% | 67% | 3.5e-37 |
| CAG-269 | CAG-508 | +2.70 | 1.71 | 0.77 | 88% | 71% | 1.3e-46 |
| CAG-302 | UBA660 | +2.39 | 0.57 | 0.19 | 52% | 35% | 9.0e-35 |
| CAG-508 (unclassified genus) | CAG-508 | +2.33 | 1.16 | 0.44 | 69% | 53% | 2.5e-29 |
| Enterococcus_H | Enterococcaceae | +2.14 | 0.48 | 0.17 | 50% | 34% | 3.2e-31 |
| Escherichia | Enterobacteriaceae_A | +1.79 | 1.27 | 0.40 | 51% | 38% | 4.7e-23 |
| Pseudomonas_E | Pseudomonadaceae | +1.58 | 0.63 | 0.20 | 28% | 16% | 4.2e-22 |
| UBA660 (unclassified genus) | UBA660 | +1.55 | 0.18 | 0.09 | 46% | 34% | 5.2e-18 |
| Stenotrophomonas_A | Xanthomonadaceae | +1.53 | 1.36 | 0.38 | 19% | 9% | 4.9e-22 |
| Acinetobacter | Moraxellaceae | +1.52 | 1.98 | 0.44 | 25% | 17% | 3.1e-14 |
| RUG13038 | UBA660 | +1.48 | 0.19 | 0.07 | 32% | 21% | 3.7e-18 |
| Vescimonas | Oscillospiraceae | +1.47 | 1.42 | 1.19 | 96% | 86% | 6.8e-11 |
| Clostridium_T | Clostridiaceae | +1.44 | 0.72 | 0.32 | 76% | 69% | 1.8e-22 |

### Top 15 depleted genera (86 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Alitiscatomonas | Lachnospiraceae | -4.43 | 0.08 | 0.25 | 52% | 89% | 3.6e-154 |
| Enterocloster | Lachnospiraceae | -4.38 | 0.09 | 0.31 | 55% | 91% | 1.0e-144 |
| Porcincola | Lachnospiraceae | -4.37 | 0.04 | 0.14 | 34% | 76% | 2.1e-131 |
| Brotaphodocola | Lachnospiraceae | -4.13 | 0.06 | 0.16 | 44% | 82% | 5.8e-115 |
| Anaerotignaceae (unclassified genus) | Anaerotignaceae | -3.78 | 0.01 | 0.04 | 18% | 60% | 3.7e-110 |
| Lawsonibacter | Oscillospiraceae | -3.77 | 0.10 | 0.32 | 65% | 93% | 1.8e-148 |
| Laedolimicola | Lachnospiraceae | -3.29 | 0.02 | 0.05 | 24% | 61% | 3.0e-78 |
| Merdimmobilis | Ruminococcaceae | -3.15 | 0.02 | 0.04 | 23% | 58% | 4.1e-72 |
| Roseburia_A | Lachnospiraceae | -3.07 | 0.29 | 0.91 | 72% | 91% | 1.2e-90 |
| Clostridium_R | Lachnospiraceae | -3.00 | 0.08 | 0.16 | 51% | 78% | 9.7e-71 |
| Negativibacillus | Ruminococcaceae | -2.93 | 0.02 | 0.08 | 24% | 54% | 1.3e-59 |
| Eisenbergiella | Lachnospiraceae | -2.92 | 0.12 | 0.27 | 58% | 83% | 9.9e-59 |
| Oscillospiraceae (unclassified genus) | Oscillospiraceae | -2.88 | 0.06 | 0.13 | 55% | 82% | 1.6e-66 |
| Butyribacter | Lachnospiraceae | -2.82 | 0.06 | 0.14 | 40% | 67% | 5.0e-53 |
| Dysosmobacter | Oscillospiraceae | -2.79 | 0.21 | 0.47 | 77% | 93% | 1.2e-115 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Bacteroides_H | Bacteroidaceae | 10.21 | 7.25 | 12.26 | 100% | -0.39 | 1.3e-11 |
| Phocaeicola_A | Bacteroidaceae | 8.62 | 5.90 | 13.69 | 99% | -0.80 | 1.1e-45 |
| Faecalibacterium | Ruminococcaceae | 4.28 | 2.66 | 7.75 | 100% | -0.91 | 1.3e-76 |
| Akkermansia | Akkermansiaceae | 3.42 | 0.29 | 2.17 | 75% | +0.43 | 8.7e-03 |
| Prevotella | Bacteroidaceae | 3.10 | 0.22 | 6.49 | 76% | -0.50 | 2.3e-01 |
| Alistipes_A_871400 | Rikenellaceae | 2.95 | 1.72 | 2.92 | 97% | +0.13 | 3.6e-01 |
| Gemmiger_A | Ruminococcaceae | 2.34 | 1.24 | 2.01 | 98% | +0.41 | 7.9e-01 |
| Parabacteroides_B | Tannerellaceae | 2.19 | 1.21 | 2.34 | 97% | -0.13 | 6.7e-05 |
| Blautia_A_141781 | Lachnospiraceae | 2.10 | 1.32 | 2.61 | 100% | -0.53 | 3.1e-25 |
| SFMI01 | Aristaeellaceae | 2.02 | 0.52 | 1.20 | 84% | +2.72 | 3.5e-37 |

## MT6 - Bacteroides_H-Akkermansia type; markers Limiplasma, Intestinimonas / Prevotella-poor

n = 823 (9.0 % of the cohort). UPF-neutral: OR Q4 vs Q1 1.43 (0.99-2.06), q_BH 0.13, CMH-protocol p 0.07, n 130.

### Top 15 enriched genera (103 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Limiplasma | Aristaeellaceae | +5.39 | 0.25 | 0.04 | 86% | 40% | 2.5e-220 |
| Intestinimonas | Oscillospiraceae | +5.09 | 0.20 | 0.03 | 87% | 43% | 1.8e-215 |
| Akkermansia | Akkermansiaceae | +4.84 | 7.10 | 1.82 | 95% | 74% | 4.9e-143 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | +4.57 | 0.17 | 0.06 | 90% | 48% | 1.8e-158 |
| CAG-138 (unclassified genus) | CAG-138 | +4.33 | 0.38 | 0.06 | 62% | 23% | 2.9e-142 |
| Porcipelethomonas | Ruminococcaceae | +4.24 | 0.41 | 0.11 | 61% | 25% | 1.8e-115 |
| DSM-8532 (unclassified genus) |  | +4.02 | 0.08 | 0.01 | 55% | 14% | 4.1e-203 |
| SFLA01 | CAG-382 | +3.92 | 0.10 | 0.04 | 73% | 34% | 2.9e-121 |
| Aphodomorpha | CAG-138 | +3.91 | 0.36 | 0.03 | 44% | 9% | 7.5e-197 |
| Ruthenibacterium | Ruminococcaceae | +3.81 | 0.47 | 0.11 | 94% | 68% | 1.9e-140 |
| UBA5905 | Acutalibacteraceae | +3.70 | 0.14 | 0.06 | 93% | 60% | 7.6e-126 |
| Negativibacillus | Ruminococcaceae | +3.62 | 0.18 | 0.07 | 81% | 48% | 1.9e-96 |
| Ruminococcaceae (unclassified genus) | Ruminococcaceae | +3.54 | 0.25 | 0.10 | 91% | 61% | 7.4e-103 |
| PeH17 | CAG-138 | +3.41 | 0.90 | 0.22 | 66% | 43% | 1.2e-63 |
| CAG-314 | CAG-314 | +3.40 | 0.26 | 0.04 | 49% | 16% | 1.2e-121 |

### Top 15 depleted genera (27 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Haemophilus_D | Pasteurellaceae | -2.55 | 0.02 | 0.20 | 32% | 53% | 9.5e-45 |
| Agathobacter | Lachnospiraceae | -2.12 | 1.22 | 2.99 | 90% | 95% | 4.0e-72 |
| Veillonella_A | Veillonellaceae | -1.93 | 0.01 | 0.11 | 26% | 44% | 5.1e-31 |
| Ruminococcus_C_58660 | Ruminococcaceae | -1.87 | 0.08 | 0.18 | 36% | 49% | 3.7e-22 |
| Coprococcus_A_121497 | Lachnospiraceae | -1.87 | 0.34 | 0.66 | 46% | 57% | 4.4e-18 |
| Hominisplanchenecus_A | Lachnospiraceae | -1.83 | 0.07 | 0.14 | 49% | 62% | 3.8e-27 |
| Clostridium_R | Lachnospiraceae | -1.56 | 0.09 | 0.16 | 66% | 76% | 8.1e-28 |
| Bifidobacterium | Bifidobacteriaceae | -1.53 | 0.57 | 1.01 | 72% | 80% | 6.6e-17 |
| Dialister | Dialisteraceae | -1.48 | 0.48 | 1.00 | 52% | 61% | 3.2e-12 |
| Brotaphodocola | Lachnospiraceae | -1.48 | 0.11 | 0.15 | 69% | 79% | 3.3e-26 |
| Limivivens | Lachnospiraceae | -1.46 | 0.02 | 0.04 | 46% | 60% | 4.8e-23 |
| UBA3402 | Lachnospiraceae | -1.31 | 0.04 | 0.06 | 50% | 61% | 1.4e-18 |
| Holdemanella | Erysipelotrichaceae | -1.28 | 0.13 | 0.20 | 20% | 31% | 2.6e-10 |
| Butyribacter | Lachnospiraceae | -1.21 | 0.07 | 0.14 | 57% | 65% | 9.3e-14 |
| Muricoprocola | Lachnospiraceae | -1.20 | 0.01 | 0.02 | 18% | 31% | 1.8e-15 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Bacteroides_H | Bacteroidaceae | 13.38 | 11.76 | 11.92 | 100% | +0.63 | 1.9e-15 |
| Phocaeicola_A | Bacteroidaceae | 11.60 | 9.67 | 13.33 | 100% | +0.29 | 3.3e-01 |
| Akkermansia | Akkermansiaceae | 7.10 | 2.74 | 1.82 | 95% | +4.84 | 4.9e-143 |
| Alistipes_A_871400 | Rikenellaceae | 5.09 | 3.56 | 2.71 | 100% | +1.79 | 1.6e-78 |
| Faecalibacterium | Ruminococcaceae | 4.27 | 2.95 | 7.71 | 99% | -0.83 | 1.8e-60 |
| Parabacteroides_B | Tannerellaceae | 3.25 | 2.41 | 2.23 | 98% | +1.22 | 5.8e-46 |
| Vescimonas | Oscillospiraceae | 2.24 | 1.45 | 1.11 | 94% | +1.97 | 8.7e-58 |
| Blautia_A_141781 | Lachnospiraceae | 2.11 | 1.50 | 2.60 | 100% | -0.25 | 1.4e-10 |
| Faecousia | Oscillospiraceae | 1.89 | 1.39 | 0.83 | 100% | +3.17 | 1.2e-136 |
| Gemmiger_A | Ruminococcaceae | 1.85 | 1.22 | 2.06 | 98% | +0.18 | 1.2e-01 |

## MT7 - Bacteroides_H-Faecalibacterium type; markers Ruminococcus_B, Thomasclavelia / Phocaeicola_A-poor

n = 792 (8.7 % of the cohort). UPF-neutral: OR Q4 vs Q1 0.98 (0.63-1.54), q_BH 1, CMH-protocol p 0.97, n 83.

### Top 15 enriched genera (62 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | +4.20 | 0.32 | 0.09 | 67% | 27% | 6.9e-136 |
| Thomasclavelia | Coprobacillaceae | +4.10 | 0.19 | 0.05 | 84% | 48% | 2.7e-138 |
| Ruthenibacterium | Ruminococcaceae | +3.71 | 0.37 | 0.12 | 95% | 68% | 7.6e-134 |
| Holdemania | Erysipelotrichaceae | +3.57 | 0.07 | 0.02 | 81% | 46% | 1.3e-124 |
| Eggerthella | Eggerthellaceae | +3.47 | 0.04 | 0.01 | 53% | 15% | 1.1e-172 |
| Otoolea_134252 | Lachnospiraceae | +3.39 | 0.06 | 0.01 | 51% | 15% | 5.7e-156 |
| Hungatella_A | Lachnospiraceae | +3.20 | 0.13 | 0.03 | 55% | 19% | 9.8e-120 |
| Stoquefichus | Coprobacillaceae | +3.04 | 0.06 | 0.01 | 46% | 14% | 2.1e-127 |
| Clostridium_A | Acutalibacteraceae | +2.89 | 0.10 | 0.03 | 62% | 34% | 2.6e-73 |
| Anaerotignum | Anaerotignaceae | +2.87 | 0.28 | 0.07 | 59% | 36% | 2.7e-55 |
| Acutalibacteraceae (unclassified genus) | Acutalibacteraceae | +2.79 | 0.43 | 0.08 | 79% | 58% | 1.6e-59 |
| UMGS1071 | Acutalibacteraceae | +2.65 | 0.13 | 0.06 | 82% | 59% | 1.4e-59 |
| Otoolea_135853 | Lachnospiraceae | +2.60 | 0.06 | 0.01 | 41% | 14% | 2.3e-94 |
| Emergencia | Anaerovoracaceae | +2.57 | 0.05 | 0.01 | 43% | 16% | 2.9e-87 |
| Blautia_A_141780 | Lachnospiraceae | +2.57 | 0.13 | 0.06 | 63% | 37% | 8.6e-47 |

### Top 15 depleted genera (94 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Hominicoprocola | Oscillospiraceae | -5.62 | 0.34 | 0.88 | 41% | 82% | 1.4e-119 |
| SFMI01 | Aristaeellaceae | -5.52 | 0.22 | 1.38 | 35% | 72% | 1.2e-123 |
| CAG-273 | CAG-508 | -5.38 | 0.12 | 0.78 | 19% | 61% | 7.3e-109 |
| Coprococcus_A_121497 | Lachnospiraceae | -5.22 | 0.18 | 0.67 | 19% | 60% | 6.0e-100 |
| PeH17 | CAG-138 | -4.67 | 0.04 | 0.31 | 8% | 48% | 3.2e-102 |
| CAG-269 | CAG-508 | -4.43 | 0.43 | 0.90 | 43% | 76% | 1.8e-77 |
| RUG13077 | CAG-272 | -4.11 | 0.02 | 0.10 | 14% | 55% | 1.1e-97 |
| Limivicinus | Oscillospiraceae | -3.97 | 0.26 | 0.57 | 50% | 79% | 9.7e-82 |
| Barnesiella_B | Barnesiellaceae | -3.82 | 0.45 | 0.73 | 41% | 71% | 2.1e-50 |
| CAG-302 | UBA660 | -3.80 | 0.07 | 0.24 | 5% | 40% | 1.2e-76 |
| Angelakisella | Ruminococcaceae | -3.78 | 0.01 | 0.14 | 10% | 45% | 4.2e-81 |
| Avispirillum | CAG-272 | -3.36 | 0.01 | 0.05 | 8% | 43% | 8.9e-80 |
| SFLA01 | CAG-382 | -3.22 | 0.00 | 0.05 | 7% | 41% | 1.6e-75 |
| Onthenecus | Aristaeellaceae | -3.19 | 0.14 | 0.22 | 53% | 81% | 2.3e-49 |
| CAG-177 | Acutalibacteraceae | -3.09 | 0.06 | 0.22 | 6% | 34% | 2.3e-54 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Bacteroides_H | Bacteroidaceae | 15.38 | 11.31 | 11.74 | 99% | +0.30 | 8.4e-10 |
| Phocaeicola_A | Bacteroidaceae | 9.42 | 7.18 | 13.53 | 94% | -1.55 | 1.8e-26 |
| Faecalibacterium | Ruminococcaceae | 9.27 | 6.16 | 7.23 | 98% | +0.04 | 7.2e-04 |
| Blautia_A_141781 | Lachnospiraceae | 4.62 | 3.26 | 2.36 | 100% | +1.01 | 1.6e-76 |
| Akkermansia | Akkermansiaceae | 3.80 | 0.23 | 2.16 | 74% | +0.19 | 5.6e-02 |
| Agathobacter | Lachnospiraceae | 3.76 | 1.63 | 2.74 | 91% | -0.30 | 3.4e-02 |
| Alistipes_A_871400 | Rikenellaceae | 2.98 | 1.38 | 2.92 | 93% | -0.76 | 1.2e-07 |
| Parabacteroides_B | Tannerellaceae | 2.95 | 1.64 | 2.27 | 88% | -1.08 | 9.7e-01 |
| Gemmiger_A | Ruminococcaceae | 2.75 | 1.38 | 1.97 | 85% | -1.20 | 3.8e-01 |
| Prevotella | Bacteroidaceae | 1.67 | 0.09 | 6.58 | 75% | -1.71 | 4.9e-16 |

## MT8 - Prevotella-Faecalibacterium type; markers CAG-273, Angelakisella / Phocaeicola_A-poor

n = 703 (7.7 % of the cohort). UPF-neutral: OR Q4 vs Q1 0.81 (0.55-1.18), q_BH 0.48, CMH-protocol p 0.32, n 118.

### Top 15 enriched genera (119 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Prevotella | Bacteroidaceae | +7.84 | 21.45 | 4.88 | 100% | 78% | 4.6e-289 |
| CAG-273 | CAG-508 | +5.71 | 1.36 | 0.67 | 96% | 54% | 6.7e-119 |
| Angelakisella | Ruminococcaceae | +5.69 | 0.33 | 0.11 | 87% | 38% | 1.7e-164 |
| QALR01 | CAG-272 | +5.61 | 0.33 | 0.03 | 62% | 11% | 0.0e+00 |
| PeH17 | CAG-138 | +5.60 | 0.48 | 0.27 | 90% | 41% | 1.8e-132 |
| CAG-177 | Acutalibacteraceae | +5.43 | 0.49 | 0.18 | 75% | 28% | 3.6e-145 |
| Avispirillum | CAG-272 | +4.98 | 0.12 | 0.04 | 85% | 36% | 6.0e-160 |
| Paraprevotella | Bacteroidaceae | +4.88 | 0.98 | 0.64 | 71% | 33% | 1.8e-80 |
| CAG-302 | UBA660 | +4.86 | 0.41 | 0.21 | 76% | 33% | 3.0e-111 |
| RUG13077 | CAG-272 | +4.85 | 0.24 | 0.08 | 92% | 48% | 3.6e-135 |
| UBA737 | Acutalibacteraceae | +4.83 | 0.15 | 0.05 | 80% | 35% | 1.7e-150 |
| Holdemanella | Erysipelotrichaceae | +4.78 | 0.40 | 0.18 | 68% | 27% | 5.1e-115 |
| Coprococcus_A_121497 | Lachnospiraceae | +4.74 | 1.12 | 0.59 | 89% | 53% | 1.2e-78 |
| CAG-508 (unclassified genus) | CAG-508 | +4.58 | 0.80 | 0.49 | 88% | 52% | 1.0e-85 |
| UBA660 (unclassified genus) | UBA660 | +4.54 | 0.22 | 0.09 | 74% | 32% | 6.2e-116 |

### Top 15 depleted genera (20 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| UMGS1071 | Acutalibacteraceae | -2.92 | 0.02 | 0.07 | 34% | 63% | 6.9e-55 |
| Thomasclavelia | Coprobacillaceae | -2.74 | 0.01 | 0.07 | 27% | 53% | 3.1e-51 |
| Ruminococcus_B | Lachnospiraceae | -2.33 | 0.01 | 0.12 | 9% | 33% | 5.0e-40 |
| Phascolarctobacterium_A_40086 | Acidaminococcaceae | -1.91 | 0.38 | 0.61 | 48% | 60% | 7.5e-16 |
| Ruthenibacterium | Ruminococcaceae | -1.89 | 0.03 | 0.15 | 59% | 71% | 8.0e-38 |
| Bacteroides_H | Bacteroidaceae | -1.62 | 3.76 | 12.75 | 100% | 99% | 3.0e-163 |
| Holdemania | Erysipelotrichaceae | -1.56 | 0.01 | 0.03 | 35% | 50% | 2.1e-24 |
| Hungatella_A | Lachnospiraceae | -1.47 | 0.00 | 0.04 | 8% | 24% | 4.0e-23 |
| Eggerthella | Eggerthellaceae | -1.46 | 0.00 | 0.01 | 2% | 20% | 5.4e-30 |
| Otoolea_134252 | Lachnospiraceae | -1.41 | 0.00 | 0.02 | 3% | 19% | 3.3e-27 |
| Merdimmobilis | Ruminococcaceae | -1.21 | 0.03 | 0.04 | 44% | 56% | 1.5e-12 |
| Emergencia | Anaerovoracaceae | -1.17 | 0.00 | 0.01 | 6% | 19% | 2.4e-18 |
| Intestinimonas | Oscillospiraceae | -1.13 | 0.01 | 0.05 | 40% | 47% | 1.4e-12 |
| Stoquefichus | Coprobacillaceae | -1.13 | 0.00 | 0.02 | 5% | 18% | 4.3e-18 |
| Phocaeicola_A | Bacteroidaceae | -1.13 | 5.50 | 13.82 | 100% | 99% | 1.3e-100 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Prevotella | Bacteroidaceae | 21.45 | 19.46 | 4.88 | 100% | +7.84 | 4.6e-289 |
| Faecalibacterium | Ruminococcaceae | 7.36 | 6.44 | 7.41 | 100% | +0.57 | 8.4e-05 |
| Phocaeicola_A | Bacteroidaceae | 5.50 | 4.20 | 13.82 | 100% | -1.13 | 1.3e-100 |
| Bacteroides_H | Bacteroidaceae | 3.76 | 2.90 | 12.75 | 100% | -1.62 | 3.0e-163 |
| Vescimonas | Oscillospiraceae | 2.04 | 1.49 | 1.14 | 100% | +2.95 | 1.0e-84 |
| Agathobacter | Lachnospiraceae | 1.97 | 1.07 | 2.90 | 99% | +0.36 | 5.7e-02 |
| Blautia_A_141781 | Lachnospiraceae | 1.86 | 1.45 | 2.62 | 100% | -0.21 | 2.4e-13 |
| Alistipes_A_871400 | Rikenellaceae | 1.77 | 1.20 | 3.02 | 98% | -0.46 | 8.8e-24 |
| Faecousia | Oscillospiraceae | 1.64 | 1.23 | 0.87 | 100% | +3.06 | 2.4e-107 |
| Parabacteroides_B | Tannerellaceae | 1.41 | 1.02 | 2.40 | 100% | -0.01 | 4.7e-21 |

## MT9 - Stenotrophomonas_A-Acinetobacter type; markers Pseudomonas_E, Ruminococcus_B / Phocaeicola_A-poor

n = 604 (6.6 % of the cohort). UPF-neutral: OR Q4 vs Q1 1.09 (0.70-1.72), q_BH 0.9, CMH-protocol p 0.79, n 81.

### Top 15 enriched genera (6 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Stenotrophomonas_A | Xanthomonadaceae | +2.77 | 4.66 | 0.19 | 24% | 9% | 6.4e-36 |
| Acinetobacter | Moraxellaceae | +2.45 | 4.59 | 0.31 | 30% | 17% | 4.6e-21 |
| Pseudomonas_E | Pseudomonadaceae | +2.18 | 2.10 | 0.12 | 30% | 16% | 1.6e-22 |
| Ruminococcus_B | Lachnospiraceae | +1.42 | 0.37 | 0.09 | 38% | 30% | 6.3e-10 |
| Enterococcus_H | Enterococcaceae | +1.19 | 0.73 | 0.16 | 41% | 36% | 1.4e-06 |
| Escherichia | Enterobacteriaceae_A | +1.12 | 2.28 | 0.36 | 45% | 39% | 1.8e-05 |

### Top 15 depleted genera (197 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Faecousia | Oscillospiraceae | -8.15 | 0.08 | 0.99 | 32% | 92% | 1.6e-228 |
| Hominicoprocola | Oscillospiraceae | -7.82 | 0.07 | 0.89 | 26% | 82% | 6.6e-189 |
| Acetatifactor | Lachnospiraceae | -7.12 | 0.10 | 0.89 | 36% | 89% | 3.9e-183 |
| Vescimonas | Oscillospiraceae | -7.00 | 0.12 | 1.29 | 44% | 90% | 1.8e-191 |
| Dysosmobacter | Oscillospiraceae | -6.70 | 0.11 | 0.47 | 44% | 95% | 2.5e-197 |
| Limivicinus | Oscillospiraceae | -6.70 | 0.06 | 0.58 | 26% | 80% | 4.6e-153 |
| Eubacterium_F | Lachnospiraceae | -6.70 | 0.03 | 0.24 | 15% | 76% | 9.9e-159 |
| Oscillospiraceae (unclassified genus) | Oscillospiraceae | -6.36 | 0.02 | 0.14 | 21% | 83% | 7.4e-178 |
| Porcincola | Lachnospiraceae | -6.33 | 0.01 | 0.14 | 14% | 76% | 1.5e-168 |
| SFMI01 | Aristaeellaceae | -6.25 | 0.10 | 1.36 | 26% | 72% | 1.3e-114 |
| Anaerovoracaceae (unclassified genus) | Anaerovoracaceae | -6.17 | 0.01 | 0.10 | 13% | 76% | 8.4e-165 |
| Barnesiella_B | Barnesiellaceae | -6.03 | 0.13 | 0.75 | 26% | 72% | 4.7e-110 |
| Ruminiclostridium_E | Ruminococcaceae | -5.94 | 0.05 | 0.68 | 20% | 69% | 6.9e-115 |
| Coprococcus_A_187866 | Lachnospiraceae | -5.70 | 0.05 | 0.14 | 30% | 85% | 8.2e-142 |
| Onthenecus | Aristaeellaceae | -5.66 | 0.06 | 0.22 | 32% | 82% | 1.5e-123 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Bacteroides_H | Bacteroidaceae | 10.94 | 4.26 | 12.13 | 94% | -2.03 | 8.9e-30 |
| Phocaeicola_A | Bacteroidaceae | 9.01 | 2.75 | 13.47 | 90% | -2.95 | 5.5e-60 |
| Stenotrophomonas_A | Xanthomonadaceae | 4.66 | 0.00 | 0.19 | 24% | +2.77 | 6.4e-36 |
| Acinetobacter | Moraxellaceae | 4.59 | 0.00 | 0.31 | 30% | +2.45 | 4.6e-21 |
| Prevotella | Bacteroidaceae | 4.43 | 0.05 | 6.28 | 61% | -2.83 | 4.7e-21 |
| Akkermansia | Akkermansiaceae | 2.90 | 0.01 | 2.25 | 50% | -3.46 | 1.2e-33 |
| Blautia_A_141781 | Lachnospiraceae | 2.60 | 0.95 | 2.56 | 92% | -1.96 | 6.0e-35 |
| Faecalibacterium | Ruminococcaceae | 2.54 | 0.68 | 7.75 | 85% | -4.45 | 2.5e-163 |
| Bifidobacterium | Bifidobacteriaceae | 2.48 | 0.18 | 0.86 | 74% | -0.12 | 3.0e-01 |
| Escherichia | Enterobacteriaceae_A | 2.28 | 0.00 | 0.36 | 45% | +1.12 | 1.8e-05 |

## MT10 - Prevotella-Agathobacter type; markers Sutterella, Ruminococcus_C_58660 / Phocaeicola_A-poor

n = 495 (5.4 % of the cohort). UPF-neutral: OR Q4 vs Q1 0.93 (0.58-1.48), q_BH 0.9, CMH-protocol p 0.85, n 75.

### Top 15 enriched genera (20 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Prevotella | Bacteroidaceae | +9.22 | 51.06 | 3.58 | 100% | 79% | 2.4e-296 |
| Sutterella | Burkholderiaceae_A | +3.44 | 0.44 | 0.22 | 69% | 41% | 1.6e-39 |
| Ruminococcus_C_58660 | Ruminococcaceae | +3.19 | 0.22 | 0.16 | 76% | 46% | 1.9e-31 |
| Paraprevotella | Bacteroidaceae | +3.08 | 0.78 | 0.66 | 59% | 35% | 2.8e-23 |
| Holdemanella | Erysipelotrichaceae | +3.02 | 0.23 | 0.19 | 57% | 28% | 5.6e-34 |
| Coprococcus_A_121497 | Lachnospiraceae | +3.00 | 0.71 | 0.62 | 80% | 55% | 2.9e-19 |
| Alloprevotella | Bacteroidaceae | +2.91 | 1.30 | 0.18 | 32% | 15% | 1.3e-29 |
| Wujia | Lachnospiraceae | +2.66 | 0.38 | 0.28 | 58% | 34% | 3.0e-25 |
| Catenibacterium | Coprobacillaceae | +2.54 | 0.34 | 0.13 | 32% | 12% | 4.1e-38 |
| Haemophilus_D | Pasteurellaceae | +2.47 | 0.24 | 0.18 | 72% | 50% | 6.5e-27 |
| Phascolarctobacterium_A_39470 | Acidaminococcaceae | +1.93 | 0.23 | 0.10 | 31% | 15% | 2.7e-21 |
| CAG-177 | Acutalibacteraceae | +1.85 | 0.25 | 0.20 | 48% | 31% | 6.6e-14 |
| Dialister | Dialisteraceae | +1.69 | 1.34 | 0.93 | 70% | 59% | 8.2e-10 |
| Acetatifactor | Lachnospiraceae | +1.38 | 0.80 | 0.84 | 96% | 85% | 9.1e-07 |
| Porcincola | Lachnospiraceae | +1.35 | 0.11 | 0.13 | 86% | 71% | 3.3e-04 |

### Top 15 depleted genera (79 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruthenibacterium | Ruminococcaceae | -3.69 | 0.02 | 0.15 | 39% | 72% | 1.2e-67 |
| Thomasclavelia | Coprobacillaceae | -3.12 | 0.01 | 0.07 | 22% | 53% | 1.6e-46 |
| Akkermansia | Akkermansiaceae | -3.01 | 0.32 | 2.41 | 62% | 76% | 4.1e-35 |
| Acutalibacteraceae (unclassified genus) | Acutalibacteraceae | -2.87 | 0.02 | 0.12 | 34% | 61% | 4.5e-41 |
| UBA5905 | Acutalibacteraceae | -2.81 | 0.02 | 0.07 | 39% | 64% | 3.0e-44 |
| Intestinimonas | Oscillospiraceae | -2.80 | 0.01 | 0.05 | 19% | 48% | 1.3e-40 |
| Holdemania | Erysipelotrichaceae | -2.49 | 0.01 | 0.03 | 23% | 50% | 7.2e-37 |
| UMGS1071 | Acutalibacteraceae | -2.45 | 0.02 | 0.07 | 40% | 62% | 9.2e-33 |
| Phascolarctobacterium_A_40086 | Acidaminococcaceae | -2.33 | 0.37 | 0.60 | 44% | 60% | 7.3e-17 |
| Enterenecus | Oscillospiraceae | -2.31 | 0.01 | 0.03 | 22% | 46% | 2.4e-30 |
| Anaerotruncus | Ruminococcaceae | -2.25 | 0.02 | 0.04 | 39% | 61% | 3.5e-30 |
| Limiplasma | Aristaeellaceae | -2.21 | 0.01 | 0.06 | 25% | 45% | 1.6e-24 |
| Monoglobus | Monoglobaceae | -2.19 | 0.01 | 0.04 | 8% | 31% | 3.6e-28 |
| Christensenellaceae (unclassified genus) | Christensenellaceae | -2.14 | 0.01 | 0.03 | 34% | 56% | 9.9e-29 |
| Negativibacillus | Ruminococcaceae | -2.13 | 0.02 | 0.08 | 33% | 52% | 1.3e-22 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Prevotella | Bacteroidaceae | 51.06 | 50.77 | 3.58 | 100% | +9.22 | 2.4e-296 |
| Phocaeicola_A | Bacteroidaceae | 6.00 | 4.35 | 13.59 | 100% | -1.07 | 5.0e-60 |
| Faecalibacterium | Ruminococcaceae | 4.82 | 3.55 | 7.55 | 100% | -0.24 | 1.4e-18 |
| Bacteroides_H | Bacteroidaceae | 3.35 | 2.29 | 12.56 | 100% | -1.97 | 5.3e-132 |
| Agathobacter | Lachnospiraceae | 1.73 | 0.98 | 2.89 | 99% | +0.26 | 2.6e-03 |
| Blautia_A_141781 | Lachnospiraceae | 1.43 | 1.10 | 2.62 | 100% | -0.69 | 5.6e-40 |
| Dialister | Dialisteraceae | 1.34 | 0.26 | 0.93 | 70% | +1.69 | 8.2e-10 |
| Alloprevotella | Bacteroidaceae | 1.30 | 0.00 | 0.18 | 32% | +2.91 | 1.3e-29 |
| Parabacteroides_B | Tannerellaceae | 1.23 | 0.83 | 2.39 | 99% | -0.44 | 9.8e-31 |
| Alistipes_A_871400 | Rikenellaceae | 1.21 | 0.67 | 3.02 | 96% | -1.36 | 8.3e-53 |
