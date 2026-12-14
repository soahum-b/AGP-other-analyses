# Bugs list - dmm_K4 (primary cohort, n = 9,127 samples)

Per component: in-vs-out Mann-Whitney U on ppm, BH across all 276 genera x 4 components; discriminating = q < 0.01 and |log2FC| >= 1 (log2FC of the geometric mean of ppm + 1). 'mean % in/out' = mean relative abundance (% of reads) inside / outside the component; prev. = fraction of samples with the genus. UPF line: step 29, Q4 vs Q1 of UPF % energy (quartiles within FFQ protocol); direction given only when q_BH < 0.05 and CMH-on-protocol p < 0.05.

## Overview

| component | n | % of cohort | composition label | UPF % energy | n enriched / depleted | top 8 enriched, q < 0.01 (log2FC) |
|---|---|---|---|---|---|---|
| MT1 | 3,137 | 34.4 | Phocaeicola_A-Bacteroides_H type; markers PeH17, SFMI01 | depleted (OR 0.63, q 0.00077) | 159 / 2 | PeH17 (+6.77); SFMI01 (+6.40); RUG13077 (+5.97); CAG-273 (+5.62); Aristaeellaceae (unclassified genus) (+5.38); Avispirillum (+5.36); SFLA01 (+5.34); Limivicinus (+5.16) |
| MT2 | 2,928 | 32.1 | Phocaeicola_A-Bacteroides_H type; markers Merdimmobilis, Holdemania / Prevotella-poor | neutral (OR 1.28, q 0.065) | 38 / 69 | Merdimmobilis (+2.26); Holdemania (+1.83); Hominimerdicola (+1.81); Roseburia_A (+1.80); Phocaeicola_A (+1.73); Alitiscatomonas (+1.67); Clostridium_R (+1.65); Hominilimicola (+1.63) |
| MT3 | 2,023 | 22.2 | Bacteroides_H-Blautia_A_141781 type (not distinctive); markers Ruminococcus_B, Eggerthella / Phocaeicola_A-poor | neutral (OR 1.37, q 0.053) | 5 / 191 | Ruminococcus_B (+1.97); Stenotrophomonas_A (+1.37); Acinetobacter (+1.21); Pseudomonas_E (+1.14); Eggerthella (+1.04); Otoolea_134252 (+0.97); Faecalimonas (+0.69); Hungatella_A (+0.66) |
| MT4 | 1,039 | 11.4 | Prevotella-Faecalibacterium type; markers Paraprevotella, Coprococcus_A_121497 / Phocaeicola_A-poor | neutral (OR 0.97, q 0.86) | 78 / 34 | Prevotella (+9.06); Paraprevotella (+4.51); Coprococcus_A_121497 (+4.46); Holdemanella (+4.15); Wujia (+3.95); CAG-177 (+3.83); CAG-273 (+3.79); Alloprevotella (+3.50) |

## MT1 - Phocaeicola_A-Bacteroides_H type; markers PeH17, SFMI01

n = 3,137 (34.4 % of the cohort). UPF-low (Q4 depleted): OR Q4 vs Q1 0.63 (0.50-0.80), q_BH 0.00077, CMH-protocol p 0.00019, n 423.

### Top 15 enriched genera (159 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| PeH17 | CAG-138 | +6.77 | 0.66 | 0.09 | 81% | 26% | 0.0e+00 |
| SFMI01 | Aristaeellaceae | +6.40 | 2.62 | 0.58 | 95% | 55% | 0.0e+00 |
| RUG13077 | CAG-272 | +5.97 | 0.19 | 0.04 | 88% | 33% | 0.0e+00 |
| CAG-273 | CAG-508 | +5.62 | 1.34 | 0.40 | 84% | 43% | 0.0e+00 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | +5.38 | 0.14 | 0.03 | 86% | 35% | 0.0e+00 |
| Avispirillum | CAG-272 | +5.36 | 0.10 | 0.02 | 75% | 21% | 0.0e+00 |
| SFLA01 | CAG-382 | +5.34 | 0.09 | 0.01 | 73% | 19% | 0.0e+00 |
| Limivicinus | Oscillospiraceae | +5.16 | 1.00 | 0.30 | 98% | 65% | 0.0e+00 |
| Angelakisella | Ruminococcaceae | +5.14 | 0.27 | 0.06 | 72% | 26% | 0.0e+00 |
| CAG-138 (unclassified genus) | CAG-138 | +4.91 | 0.22 | 0.02 | 58% | 11% | 0.0e+00 |
| CAG-508 (unclassified genus) | CAG-508 | +4.90 | 0.90 | 0.30 | 81% | 42% | 9.3e-301 |
| Ruminiclostridium_E | Ruminococcaceae | +4.78 | 1.10 | 0.39 | 89% | 54% | 7.7e-307 |
| CAG-313 | CAG-313 | +4.77 | 0.25 | 0.04 | 58% | 12% | 0.0e+00 |
| Limiplasma | Aristaeellaceae | +4.70 | 0.12 | 0.03 | 75% | 28% | 0.0e+00 |
| CAG-302 | UBA660 | +4.47 | 0.40 | 0.14 | 63% | 23% | 4.3e-300 |

### Top 15 depleted genera (2 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | -1.84 | 0.04 | 0.15 | 20% | 36% | 1.1e-72 |
| Otoolea_134252 | Lachnospiraceae | -1.05 | 0.00 | 0.02 | 10% | 21% | 1.2e-42 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 10.34 | 8.79 | 14.66 | 100% | +0.11 | 2.6e-31 |
| Bacteroides_H | Bacteroidaceae | 9.37 | 7.80 | 13.46 | 100% | +0.00 | 2.0e-27 |
| Faecalibacterium | Ruminococcaceae | 7.69 | 6.28 | 7.25 | 100% | +0.62 | 1.4e-15 |
| Alistipes_A_871400 | Rikenellaceae | 3.62 | 2.57 | 2.55 | 100% | +1.68 | 1.5e-111 |
| Akkermansia | Akkermansiaceae | 2.96 | 0.76 | 1.95 | 91% | +3.73 | 8.5e-179 |
| SFMI01 | Aristaeellaceae | 2.62 | 1.27 | 0.58 | 95% | +6.40 | 0.0e+00 |
| Agathobacter | Lachnospiraceae | 2.41 | 1.15 | 3.05 | 97% | +0.23 | 6.0e-04 |
| Blautia_A_141781 | Lachnospiraceae | 2.26 | 1.78 | 2.72 | 100% | +0.07 | 5.2e-03 |
| Vescimonas | Oscillospiraceae | 2.20 | 1.56 | 0.70 | 99% | +3.98 | 0.0e+00 |
| Gemmiger_A | Ruminococcaceae | 2.18 | 1.53 | 1.97 | 100% | +1.31 | 1.8e-43 |

## MT2 - Phocaeicola_A-Bacteroides_H type; markers Merdimmobilis, Holdemania / Prevotella-poor

n = 2,928 (32.1 % of the cohort). UPF-neutral: OR Q4 vs Q1 1.28 (1.01-1.63), q_BH 0.065, CMH-protocol p 0.05, n 385.

### Top 15 enriched genera (38 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Merdimmobilis | Ruminococcaceae | +2.26 | 0.06 | 0.03 | 70% | 47% | 1.3e-111 |
| Holdemania | Erysipelotrichaceae | +1.83 | 0.04 | 0.02 | 62% | 43% | 1.6e-86 |
| Hominimerdicola | Ruminococcaceae | +1.81 | 0.62 | 0.29 | 68% | 57% | 6.1e-58 |
| Roseburia_A | Lachnospiraceae | +1.80 | 1.21 | 0.68 | 95% | 86% | 1.2e-99 |
| Phocaeicola_A | Bacteroidaceae | +1.73 | 18.90 | 10.47 | 100% | 98% | 0.0e+00 |
| Alitiscatomonas | Lachnospiraceae | +1.67 | 0.31 | 0.20 | 92% | 82% | 1.4e-101 |
| Clostridium_R | Lachnospiraceae | +1.65 | 0.22 | 0.13 | 83% | 72% | 1.1e-93 |
| Hominilimicola | UBA1381 | +1.63 | 0.28 | 0.19 | 92% | 80% | 5.1e-72 |
| Enterocloster | Lachnospiraceae | +1.63 | 0.36 | 0.26 | 94% | 84% | 4.0e-118 |
| Lawsonibacter | Oscillospiraceae | +1.62 | 0.40 | 0.25 | 96% | 87% | 2.2e-117 |
| Thomasclavelia | Coprobacillaceae | +1.61 | 0.07 | 0.06 | 63% | 46% | 5.9e-51 |
| Eisenbergiella | Lachnospiraceae | +1.61 | 0.33 | 0.22 | 89% | 77% | 5.8e-63 |
| UMGS1071 | Acutalibacteraceae | +1.59 | 0.08 | 0.06 | 71% | 56% | 1.1e-48 |
| Butyribacter | Lachnospiraceae | +1.58 | 0.19 | 0.11 | 73% | 60% | 1.1e-49 |
| Eubacterium_G | Lachnospiraceae | +1.58 | 0.18 | 0.13 | 86% | 73% | 6.0e-58 |

### Top 15 depleted genera (69 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| PeH17 | CAG-138 | -4.50 | 0.06 | 0.39 | 19% | 57% | 1.9e-267 |
| CAG-273 | CAG-508 | -3.91 | 0.28 | 0.93 | 38% | 66% | 4.0e-173 |
| Angelakisella | Ruminococcaceae | -3.59 | 0.03 | 0.18 | 20% | 52% | 1.4e-201 |
| CAG-302 | UBA660 | -3.37 | 0.10 | 0.29 | 16% | 46% | 4.6e-164 |
| Avispirillum | CAG-272 | -3.31 | 0.01 | 0.07 | 17% | 50% | 1.1e-217 |
| RUG13077 | CAG-272 | -3.29 | 0.03 | 0.12 | 32% | 61% | 2.0e-202 |
| SFLA01 | CAG-382 | -3.20 | 0.01 | 0.06 | 16% | 48% | 3.5e-210 |
| SFMI01 | Aristaeellaceae | -3.12 | 0.65 | 1.58 | 56% | 75% | 3.2e-123 |
| UBA660 (unclassified genus) | UBA660 | -3.11 | 0.04 | 0.13 | 15% | 44% | 1.5e-166 |
| CAG-138 (unclassified genus) | CAG-138 | -3.05 | 0.01 | 0.13 | 7% | 36% | 1.6e-198 |
| CAG-313 | CAG-313 | -3.00 | 0.02 | 0.15 | 9% | 37% | 1.1e-179 |
| CAG-508 (unclassified genus) | CAG-508 | -2.98 | 0.20 | 0.65 | 40% | 62% | 2.2e-113 |
| CAG-177 | Acutalibacteraceae | -2.94 | 0.09 | 0.26 | 14% | 40% | 2.3e-132 |
| UBA737 | Acutalibacteraceae | -2.94 | 0.02 | 0.07 | 18% | 47% | 7.6e-172 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | -2.78 | 0.02 | 0.09 | 35% | 60% | 1.4e-160 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 18.90 | 17.28 | 10.47 | 100% | +1.73 | 0.0e+00 |
| Bacteroides_H | Bacteroidaceae | 16.29 | 14.57 | 10.06 | 100% | +1.35 | 9.0e-278 |
| Faecalibacterium | Ruminococcaceae | 9.14 | 7.24 | 6.58 | 100% | +1.01 | 2.5e-89 |
| Agathobacter | Lachnospiraceae | 3.92 | 2.20 | 2.31 | 97% | +1.43 | 4.1e-105 |
| Alistipes_A_871400 | Rikenellaceae | 3.31 | 2.35 | 2.74 | 99% | +1.16 | 8.3e-48 |
| Blautia_A_141781 | Lachnospiraceae | 2.94 | 2.31 | 2.38 | 100% | +0.68 | 1.8e-80 |
| Parabacteroides_B | Tannerellaceae | 2.76 | 2.01 | 2.12 | 96% | +0.75 | 6.5e-68 |
| Gemmiger_A | Ruminococcaceae | 2.29 | 1.60 | 1.92 | 97% | +0.76 | 2.2e-39 |
| Lachnospira | Lachnospiraceae | 1.74 | 1.20 | 1.25 | 99% | +1.13 | 4.1e-63 |
| Akkermansia | Akkermansiaceae | 1.57 | 0.12 | 2.64 | 73% | -0.90 | 4.0e-15 |

## MT3 - Bacteroides_H-Blautia_A_141781 type (not distinctive); markers Ruminococcus_B, Eggerthella / Phocaeicola_A-poor

n = 2,023 (22.2 % of the cohort). UPF-neutral: OR Q4 vs Q1 1.37 (1.04-1.80), q_BH 0.053, CMH-protocol p 0.031, n 265.

### Top 15 enriched genera (5 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | +1.97 | 0.30 | 0.06 | 42% | 28% | 1.7e-57 |
| Stenotrophomonas_A | Xanthomonadaceae | +1.37 | 1.86 | 0.09 | 16% | 9% | 2.5e-24 |
| Acinetobacter | Moraxellaceae | +1.21 | 2.20 | 0.13 | 22% | 17% | 2.6e-12 |
| Pseudomonas_E | Pseudomonadaceae | +1.14 | 0.85 | 0.07 | 22% | 16% | 8.8e-17 |
| Eggerthella | Eggerthellaceae | +1.04 | 0.02 | 0.01 | 26% | 16% | 3.6e-31 |

### Top 15 depleted genera (191 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Hominicoprocola | Oscillospiraceae | -6.45 | 0.22 | 1.01 | 44% | 89% | 0.0e+00 |
| Faecousia | Oscillospiraceae | -6.23 | 0.24 | 1.12 | 56% | 97% | 0.0e+00 |
| Limivicinus | Oscillospiraceae | -5.99 | 0.15 | 0.65 | 40% | 87% | 0.0e+00 |
| SFMI01 | Aristaeellaceae | -5.72 | 0.34 | 1.55 | 37% | 78% | 4.1e-273 |
| Eubacterium_F | Lachnospiraceae | -5.67 | 0.08 | 0.26 | 33% | 84% | 0.0e+00 |
| Vescimonas | Oscillospiraceae | -5.28 | 0.40 | 1.44 | 62% | 94% | 0.0e+00 |
| Ruminiclostridium_E | Ruminococcaceae | -5.17 | 0.19 | 0.76 | 33% | 75% | 5.5e-247 |
| Porcincola | Lachnospiraceae | -5.08 | 0.04 | 0.15 | 35% | 82% | 0.0e+00 |
| Acetatifactor | Lachnospiraceae | -5.05 | 0.32 | 0.98 | 58% | 93% | 0.0e+00 |
| Coprococcus_A_121497 | Lachnospiraceae | -5.03 | 0.13 | 0.77 | 27% | 64% | 1.3e-224 |
| RUG13077 | CAG-272 | -5.00 | 0.01 | 0.11 | 13% | 63% | 0.0e+00 |
| Anaerovoracaceae (unclassified genus) | Anaerovoracaceae | -4.81 | 0.05 | 0.11 | 34% | 82% | 1.2e-290 |
| Onthenecus | Aristaeellaceae | -4.79 | 0.10 | 0.25 | 46% | 88% | 3.1e-276 |
| Oscillospiraceae (unclassified genus) | Oscillospiraceae | -4.70 | 0.05 | 0.15 | 45% | 89% | 0.0e+00 |
| CAG-273 | CAG-508 | -4.63 | 0.35 | 0.83 | 29% | 65% | 5.7e-179 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Bacteroides_H | Bacteroidaceae | 14.47 | 9.11 | 11.37 | 98% | -0.59 | 6.4e-01 |
| Phocaeicola_A | Bacteroidaceae | 13.14 | 7.05 | 13.19 | 95% | -1.63 | 1.5e-27 |
| Faecalibacterium | Ruminococcaceae | 4.89 | 2.19 | 8.12 | 94% | -2.25 | 1.7e-203 |
| Prevotella | Bacteroidaceae | 4.67 | 0.06 | 6.58 | 69% | -2.38 | 2.7e-48 |
| Akkermansia | Akkermansiaceae | 3.21 | 0.03 | 2.04 | 58% | -2.67 | 9.2e-50 |
| Blautia_A_141781 | Lachnospiraceae | 2.90 | 1.52 | 2.46 | 97% | -0.73 | 4.6e-17 |
| Parabacteroides_B | Tannerellaceae | 2.51 | 1.07 | 2.27 | 87% | -1.81 | 1.0e-32 |
| Agathobacter | Lachnospiraceae | 2.31 | 0.57 | 2.97 | 85% | -2.33 | 3.1e-80 |
| Acinetobacter | Moraxellaceae | 2.20 | 0.00 | 0.13 | 22% | +1.21 | 2.6e-12 |
| Alistipes_A_871400 | Rikenellaceae | 1.99 | 0.63 | 3.18 | 85% | -3.14 | 2.3e-183 |

## MT4 - Prevotella-Faecalibacterium type; markers Paraprevotella, Coprococcus_A_121497 / Phocaeicola_A-poor

n = 1,039 (11.4 % of the cohort). UPF-neutral: OR Q4 vs Q1 0.97 (0.69-1.35), q_BH 0.86, CMH-protocol p 0.94, n 155.

### Top 15 enriched genera (78 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Prevotella | Bacteroidaceae | +9.06 | 34.95 | 2.45 | 100% | 77% | 0.0e+00 |
| Paraprevotella | Bacteroidaceae | +4.51 | 0.92 | 0.63 | 67% | 32% | 1.0e-96 |
| Coprococcus_A_121497 | Lachnospiraceae | +4.46 | 1.00 | 0.58 | 86% | 52% | 1.8e-97 |
| Holdemanella | Erysipelotrichaceae | +4.15 | 0.31 | 0.18 | 63% | 26% | 3.6e-123 |
| Wujia | Lachnospiraceae | +3.95 | 0.50 | 0.26 | 66% | 32% | 2.4e-104 |
| CAG-177 | Acutalibacteraceae | +3.83 | 0.37 | 0.18 | 62% | 28% | 7.4e-104 |
| CAG-273 | CAG-508 | +3.79 | 0.85 | 0.71 | 85% | 54% | 2.3e-62 |
| Alloprevotella | Bacteroidaceae | +3.50 | 1.03 | 0.14 | 36% | 14% | 8.6e-95 |
| Angelakisella | Ruminococcaceae | +3.33 | 0.20 | 0.12 | 69% | 38% | 2.6e-78 |
| Ruminococcus_C_58660 | Ruminococcaceae | +3.30 | 0.25 | 0.16 | 74% | 45% | 1.9e-69 |
| QALR01 | CAG-272 | +3.21 | 0.20 | 0.03 | 41% | 12% | 2.1e-145 |
| Sutterella | Burkholderiaceae_A | +3.21 | 0.33 | 0.22 | 68% | 40% | 1.1e-64 |
| Catenibacterium | Coprobacillaceae | +3.15 | 0.41 | 0.10 | 35% | 10% | 1.7e-113 |
| Hominicoprocola | Oscillospiraceae | +3.09 | 1.00 | 0.81 | 99% | 76% | 3.9e-37 |
| CAG-302 | UBA660 | +2.80 | 0.26 | 0.22 | 61% | 33% | 1.8e-52 |

### Top 15 depleted genera (34 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Thomasclavelia | Coprobacillaceae | -3.16 | 0.01 | 0.07 | 24% | 55% | 7.2e-94 |
| Ruthenibacterium | Ruminococcaceae | -2.93 | 0.02 | 0.16 | 49% | 73% | 1.9e-98 |
| UMGS1071 | Acutalibacteraceae | -2.64 | 0.02 | 0.07 | 38% | 63% | 8.4e-67 |
| Ruminococcus_B | Lachnospiraceae | -2.38 | 0.01 | 0.12 | 10% | 34% | 4.0e-58 |
| Phascolarctobacterium_A_40086 | Acidaminococcaceae | -2.26 | 0.35 | 0.62 | 46% | 61% | 1.9e-30 |
| Holdemania | Erysipelotrichaceae | -2.22 | 0.01 | 0.03 | 28% | 51% | 1.1e-59 |
| Intestinimonas | Oscillospiraceae | -2.19 | 0.01 | 0.05 | 28% | 49% | 2.4e-51 |
| Bacteroides_H | Bacteroidaceae | -1.91 | 3.55 | 13.15 | 100% | 99% | 9.9e-275 |
| Akkermansia | Akkermansiaceae | -1.83 | 0.57 | 2.52 | 70% | 76% | 5.4e-31 |
| Hungatella_A | Lachnospiraceae | -1.69 | 0.00 | 0.04 | 6% | 25% | 2.2e-43 |
| Parasutterella | Burkholderiaceae_A | -1.55 | 0.09 | 0.30 | 56% | 63% | 1.4e-27 |
| Anaeromassilibacillus | Acutalibacteraceae | -1.47 | 0.01 | 0.02 | 20% | 35% | 6.9e-28 |
| Monoglobus | Monoglobaceae | -1.46 | 0.01 | 0.04 | 18% | 32% | 2.0e-24 |
| Otoolea_134252 | Lachnospiraceae | -1.43 | 0.00 | 0.02 | 3% | 20% | 7.8e-39 |
| Negativibacillus | Ruminococcaceae | -1.43 | 0.03 | 0.08 | 41% | 53% | 4.1e-22 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Prevotella | Bacteroidaceae | 34.95 | 31.38 | 2.45 | 100% | +9.06 | 0.0e+00 |
| Faecalibacterium | Ruminococcaceae | 6.52 | 5.06 | 7.52 | 100% | +0.29 | 1.1e-01 |
| Phocaeicola_A | Bacteroidaceae | 5.69 | 4.26 | 14.14 | 100% | -1.19 | 1.8e-147 |
| Bacteroides_H | Bacteroidaceae | 3.55 | 2.57 | 13.15 | 100% | -1.91 | 9.9e-275 |
| Agathobacter | Lachnospiraceae | 2.01 | 1.12 | 2.93 | 99% | +0.38 | 5.3e-02 |
| Blautia_A_141781 | Lachnospiraceae | 1.74 | 1.31 | 2.66 | 100% | -0.39 | 1.2e-36 |
| Alistipes_A_871400 | Rikenellaceae | 1.53 | 0.98 | 3.10 | 97% | -0.91 | 3.8e-66 |
| Parabacteroides_B | Tannerellaceae | 1.31 | 0.94 | 2.46 | 99% | -0.26 | 2.5e-48 |
| Vescimonas | Oscillospiraceae | 1.30 | 0.76 | 1.20 | 99% | +1.92 | 6.1e-20 |
| Dialister | Dialisteraceae | 1.29 | 0.20 | 0.91 | 68% | +1.44 | 4.7e-14 |
