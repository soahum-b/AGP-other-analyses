# Bugs list - dmm_K4 (noabx cohort, n = 12,238 samples)

Per component: in-vs-out Mann-Whitney U on ppm, BH across all 272 genera x 4 components; discriminating = q < 0.01 and |log2FC| >= 1 (log2FC of the geometric mean of ppm + 1). 'mean % in/out' = mean relative abundance (% of reads) inside / outside the component; prev. = fraction of samples with the genus. UPF line: step 29, Q4 vs Q1 of UPF % energy (quartiles within FFQ protocol); direction given only when q_BH < 0.05 and CMH-on-protocol p < 0.05.

## Overview

| component | n | % of cohort | composition label | UPF % energy | n enriched / depleted | top 8 enriched, q < 0.01 (log2FC) |
|---|---|---|---|---|---|---|
| MT1 | 4,678 | 38.2 | Phocaeicola_A-Bacteroides_H type; markers SFMI01, PeH17 / Oscillospirales-rich | depleted (OR 0.55, q 1.4e-08) | 161 / 2 | SFMI01 (+6.62); PeH17 (+6.40); RUG13077 (+5.95); CAG-273 (+5.62); Limivicinus (+5.43); Aristaeellaceae (unclassified genus) (+5.29); Ruminiclostridium_E (+5.02); Avispirillum (+5.01) |
| MT2 | 3,871 | 31.6 | Phocaeicola_A-Bacteroides_H type; markers Ruminococcus_B, Merdimmobilis / Prevotella-poor | enriched (OR 1.57, q 4.8e-05) | 30 / 86 | Ruminococcus_B (+2.25); Merdimmobilis (+2.03); Holdemania (+2.02); Phocaeicola_A (+1.85); Enterocloster (+1.85); Lawsonibacter (+1.81); Thomasclavelia (+1.78); Anaerotignum (+1.77) |
| MT3 | 2,349 | 19.2 | Bacteroides_H-Acinetobacter type (not distinctive); markers Ruminococcus_B / Phocaeicola_A-poor | enriched (OR 1.32, q 0.046) | 4 / 187 | Stenotrophomonas_A (+1.51); Ruminococcus_B (+1.44); Acinetobacter (+1.34); Pseudomonas_E (+1.19); Enterococcus_H (+0.78); Faecalimonas (+0.69); Eggerthella (+0.64); Escherichia (+0.64) |
| MT4 | 1,340 | 10.9 | Prevotella-Faecalibacterium type; markers Paraprevotella, Coprococcus_A_121497 / Phocaeicola_A-poor | neutral (OR 1.03, q 0.83) | 76 / 36 | Prevotella (+9.10); Paraprevotella (+4.51); Coprococcus_A_121497 (+4.51); Holdemanella (+4.12); Wujia (+4.05); CAG-273 (+3.99); CAG-177 (+3.95); Ruminococcus_C_58660 (+3.51) |

## MT1 - Phocaeicola_A-Bacteroides_H type; markers SFMI01, PeH17 / Oscillospirales-rich

n = 4,678 (38.2 % of the cohort). UPF-low (Q4 depleted): OR Q4 vs Q1 0.55 (0.45-0.67), q_BH 1.4e-08, CMH-protocol p 3.1e-09, n 636.

### Top 15 enriched genera (161 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| SFMI01 | Aristaeellaceae | +6.62 | 2.36 | 0.44 | 93% | 50% | 0.0e+00 |
| PeH17 | CAG-138 | +6.40 | 0.58 | 0.07 | 76% | 22% | 0.0e+00 |
| RUG13077 | CAG-272 | +5.95 | 0.16 | 0.04 | 85% | 28% | 0.0e+00 |
| CAG-273 | CAG-508 | +5.62 | 1.21 | 0.36 | 81% | 39% | 0.0e+00 |
| Limivicinus | Oscillospiraceae | +5.43 | 0.92 | 0.26 | 98% | 61% | 0.0e+00 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | +5.29 | 0.12 | 0.03 | 82% | 30% | 0.0e+00 |
| Ruminiclostridium_E | Ruminococcaceae | +5.02 | 1.04 | 0.34 | 87% | 49% | 0.0e+00 |
| Avispirillum | CAG-272 | +5.01 | 0.09 | 0.02 | 70% | 18% | 0.0e+00 |
| SFLA01 | CAG-382 | +4.93 | 0.08 | 0.01 | 67% | 16% | 0.0e+00 |
| Hominicoprocola | Oscillospiraceae | +4.87 | 1.24 | 0.54 | 97% | 65% | 0.0e+00 |
| Angelakisella | Ruminococcaceae | +4.85 | 0.24 | 0.05 | 67% | 23% | 0.0e+00 |
| CAG-269 | CAG-508 | +4.76 | 1.18 | 0.61 | 91% | 57% | 0.0e+00 |
| CAG-508 (unclassified genus) | CAG-508 | +4.74 | 0.83 | 0.27 | 77% | 38% | 0.0e+00 |
| Faecousia | Oscillospiraceae | +4.69 | 1.63 | 0.42 | 100% | 78% | 0.0e+00 |
| Coprococcus_A_121497 | Lachnospiraceae | +4.66 | 0.96 | 0.36 | 75% | 40% | 0.0e+00 |

### Top 15 depleted genera (2 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | -2.01 | 0.05 | 0.16 | 22% | 39% | 1.7e-115 |
| Otoolea_134252 | Lachnospiraceae | -1.08 | 0.01 | 0.02 | 12% | 23% | 8.3e-60 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 10.94 | 9.23 | 14.88 | 99% | +0.23 | 3.4e-26 |
| Bacteroides_H | Bacteroidaceae | 10.14 | 8.36 | 13.86 | 100% | +0.12 | 2.8e-20 |
| Faecalibacterium | Ruminococcaceae | 7.91 | 6.36 | 6.93 | 100% | +0.91 | 4.5e-48 |
| Alistipes_A_871400 | Rikenellaceae | 3.61 | 2.54 | 2.48 | 100% | +1.87 | 6.6e-183 |
| Akkermansia | Akkermansiaceae | 2.71 | 0.67 | 1.92 | 89% | +3.85 | 2.5e-256 |
| Agathobacter | Lachnospiraceae | 2.60 | 1.27 | 2.94 | 97% | +0.50 | 2.1e-01 |
| SFMI01 | Aristaeellaceae | 2.36 | 0.95 | 0.44 | 93% | +6.62 | 0.0e+00 |
| Blautia_A_141781 | Lachnospiraceae | 2.36 | 1.85 | 2.73 | 100% | +0.20 | 8.5e-01 |
| Gemmiger_A | Ruminococcaceae | 2.25 | 1.57 | 1.89 | 100% | +1.65 | 4.4e-103 |
| Parabacteroides_B | Tannerellaceae | 2.21 | 1.60 | 2.47 | 99% | +0.90 | 1.8e-08 |

## MT2 - Phocaeicola_A-Bacteroides_H type; markers Ruminococcus_B, Merdimmobilis / Prevotella-poor

n = 3,871 (31.6 % of the cohort). UPF-high (Q4 enriched): OR Q4 vs Q1 1.57 (1.28-1.94), q_BH 4.8e-05, CMH-protocol p 2.5e-05, n 524.

### Top 15 enriched genera (30 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | +2.25 | 0.13 | 0.11 | 49% | 25% | 4.5e-146 |
| Merdimmobilis | Ruminococcaceae | +2.03 | 0.06 | 0.03 | 69% | 48% | 1.7e-122 |
| Holdemania | Erysipelotrichaceae | +2.02 | 0.04 | 0.02 | 63% | 42% | 1.7e-143 |
| Phocaeicola_A | Bacteroidaceae | +1.85 | 20.04 | 10.29 | 100% | 98% | 0.0e+00 |
| Enterocloster | Lachnospiraceae | +1.85 | 0.44 | 0.27 | 95% | 85% | 1.2e-202 |
| Lawsonibacter | Oscillospiraceae | +1.81 | 0.46 | 0.24 | 96% | 87% | 8.2e-209 |
| Thomasclavelia | Coprobacillaceae | +1.78 | 0.08 | 0.06 | 63% | 46% | 3.2e-85 |
| Anaerotignum | Anaerotignaceae | +1.77 | 0.16 | 0.06 | 48% | 34% | 2.6e-78 |
| Alitiscatomonas | Lachnospiraceae | +1.77 | 0.31 | 0.19 | 93% | 81% | 1.7e-135 |
| UMGS1071 | Acutalibacteraceae | +1.62 | 0.08 | 0.06 | 72% | 56% | 5.6e-67 |
| Roseburia_A | Lachnospiraceae | +1.62 | 1.25 | 0.69 | 93% | 86% | 1.1e-109 |
| Ruthenibacterium | Ruminococcaceae | +1.50 | 0.17 | 0.13 | 79% | 66% | 1.3e-71 |
| Otoolea_134252 | Lachnospiraceae | +1.44 | 0.02 | 0.01 | 30% | 13% | 3.8e-109 |
| Blautia_A_141780 | Lachnospiraceae | +1.42 | 0.09 | 0.06 | 49% | 36% | 7.9e-53 |
| Bacteroides_H | Bacteroidaceae | +1.41 | 17.36 | 10.16 | 100% | 99% | 0.0e+00 |

### Top 15 depleted genera (86 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| PeH17 | CAG-138 | -5.13 | 0.03 | 0.38 | 12% | 57% | 0.0e+00 |
| CAG-273 | CAG-508 | -5.02 | 0.19 | 0.92 | 29% | 67% | 0.0e+00 |
| SFMI01 | Aristaeellaceae | -4.61 | 0.39 | 1.54 | 45% | 76% | 0.0e+00 |
| RUG13077 | CAG-272 | -4.21 | 0.02 | 0.12 | 22% | 62% | 0.0e+00 |
| Angelakisella | Ruminococcaceae | -4.17 | 0.02 | 0.17 | 14% | 52% | 0.0e+00 |
| CAG-302 | UBA660 | -3.87 | 0.07 | 0.29 | 11% | 46% | 3.0e-299 |
| Coprococcus_A_121497 | Lachnospiraceae | -3.78 | 0.32 | 0.71 | 33% | 63% | 3.6e-197 |
| Avispirillum | CAG-272 | -3.72 | 0.01 | 0.06 | 12% | 50% | 0.0e+00 |
| CAG-508 (unclassified genus) | CAG-508 | -3.55 | 0.16 | 0.63 | 34% | 62% | 4.6e-207 |
| SFLA01 | CAG-382 | -3.54 | 0.01 | 0.05 | 11% | 47% | 0.0e+00 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | -3.45 | 0.02 | 0.08 | 27% | 61% | 3.8e-303 |
| UBA660 (unclassified genus) | UBA660 | -3.37 | 0.02 | 0.12 | 11% | 43% | 3.0e-269 |
| CAG-177 | Acutalibacteraceae | -3.30 | 0.06 | 0.27 | 11% | 40% | 3.8e-224 |
| CAG-269 | CAG-508 | -3.24 | 0.57 | 0.95 | 54% | 78% | 1.2e-155 |
| UBA737 | Acutalibacteraceae | -3.22 | 0.01 | 0.07 | 14% | 47% | 9.8e-282 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 20.04 | 18.44 | 10.29 | 100% | +1.85 | 0.0e+00 |
| Bacteroides_H | Bacteroidaceae | 17.36 | 15.52 | 10.16 | 100% | +1.41 | 0.0e+00 |
| Faecalibacterium | Ruminococcaceae | 8.80 | 6.84 | 6.61 | 100% | +0.97 | 3.5e-80 |
| Agathobacter | Lachnospiraceae | 3.75 | 2.02 | 2.37 | 96% | +1.21 | 9.1e-94 |
| Alistipes_A_871400 | Rikenellaceae | 3.23 | 2.21 | 2.76 | 98% | +0.87 | 6.9e-34 |
| Blautia_A_141781 | Lachnospiraceae | 3.02 | 2.31 | 2.39 | 100% | +0.69 | 8.2e-98 |
| Parabacteroides_B | Tannerellaceae | 2.91 | 2.06 | 2.12 | 95% | +0.64 | 1.5e-87 |
| Gemmiger_A | Ruminococcaceae | 2.17 | 1.39 | 1.96 | 94% | +0.22 | 5.5e-13 |
| Lachnospira | Lachnospiraceae | 1.65 | 1.08 | 1.25 | 98% | +0.88 | 5.2e-45 |
| Akkermansia | Akkermansiaceae | 1.56 | 0.07 | 2.53 | 68% | -1.53 | 5.1e-40 |

## MT3 - Bacteroides_H-Acinetobacter type (not distinctive); markers Ruminococcus_B / Phocaeicola_A-poor

n = 2,349 (19.2 % of the cohort). UPF-high (Q4 enriched): OR Q4 vs Q1 1.32 (1.03-1.70), q_BH 0.046, CMH-protocol p 0.038, n 295.

### Top 15 enriched genera (4 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Stenotrophomonas_A | Xanthomonadaceae | +1.51 | 2.07 | 0.07 | 16% | 9% | 1.2e-34 |
| Ruminococcus_B | Lachnospiraceae | +1.44 | 0.30 | 0.07 | 40% | 31% | 1.1e-33 |
| Acinetobacter | Moraxellaceae | +1.34 | 2.45 | 0.13 | 23% | 17% | 1.4e-18 |
| Pseudomonas_E | Pseudomonadaceae | +1.19 | 0.93 | 0.07 | 23% | 16% | 9.0e-20 |

### Top 15 depleted genera (187 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Hominicoprocola | Oscillospiraceae | -6.22 | 0.19 | 0.95 | 42% | 85% | 0.0e+00 |
| Faecousia | Oscillospiraceae | -6.15 | 0.21 | 1.04 | 53% | 95% | 0.0e+00 |
| Limivicinus | Oscillospiraceae | -5.67 | 0.14 | 0.60 | 39% | 83% | 0.0e+00 |
| Acetatifactor | Lachnospiraceae | -5.59 | 0.28 | 0.94 | 52% | 92% | 0.0e+00 |
| Eubacterium_F | Lachnospiraceae | -5.57 | 0.07 | 0.25 | 30% | 80% | 0.0e+00 |
| Porcincola | Lachnospiraceae | -5.44 | 0.03 | 0.14 | 28% | 80% | 0.0e+00 |
| Vescimonas | Oscillospiraceae | -5.21 | 0.34 | 1.35 | 60% | 92% | 0.0e+00 |
| SFMI01 | Aristaeellaceae | -5.13 | 0.33 | 1.38 | 36% | 74% | 1.2e-265 |
| Ruminiclostridium_E | Ruminococcaceae | -5.06 | 0.17 | 0.71 | 31% | 72% | 9.8e-286 |
| Oscillospiraceae (unclassified genus) | Oscillospiraceae | -5.00 | 0.04 | 0.14 | 40% | 87% | 0.0e+00 |
| Anaerovoracaceae (unclassified genus) | Anaerovoracaceae | -4.89 | 0.04 | 0.11 | 29% | 79% | 0.0e+00 |
| Onthenecus | Aristaeellaceae | -4.71 | 0.09 | 0.24 | 44% | 85% | 0.0e+00 |
| Coprococcus_A_121497 | Lachnospiraceae | -4.65 | 0.11 | 0.70 | 25% | 60% | 2.1e-233 |
| RUG13077 | CAG-272 | -4.60 | 0.01 | 0.10 | 12% | 58% | 0.0e+00 |
| Dysosmobacter | Oscillospiraceae | -4.55 | 0.19 | 0.49 | 65% | 97% | 0.0e+00 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Bacteroides_H | Bacteroidaceae | 13.97 | 7.30 | 12.07 | 97% | -0.94 | 8.9e-13 |
| Phocaeicola_A | Bacteroidaceae | 11.66 | 5.09 | 13.78 | 93% | -2.19 | 2.0e-91 |
| Prevotella | Bacteroidaceae | 5.57 | 0.06 | 6.24 | 68% | -2.22 | 4.0e-48 |
| Faecalibacterium | Ruminococcaceae | 4.10 | 1.60 | 8.06 | 91% | -2.98 | 0.0e+00 |
| Akkermansia | Akkermansiaceae | 3.26 | 0.02 | 1.97 | 56% | -2.65 | 1.0e-62 |
| Blautia_A_141781 | Lachnospiraceae | 2.84 | 1.35 | 2.53 | 96% | -1.00 | 9.5e-40 |
| Acinetobacter | Moraxellaceae | 2.45 | 0.00 | 0.13 | 23% | +1.34 | 1.4e-18 |
| Parabacteroides_B | Tannerellaceae | 2.41 | 0.88 | 2.36 | 86% | -2.11 | 1.0e-64 |
| Stenotrophomonas_A | Xanthomonadaceae | 2.07 | 0.00 | 0.07 | 16% | +1.51 | 1.2e-34 |
| Agathobacter | Lachnospiraceae | 2.07 | 0.44 | 2.98 | 82% | -2.78 | 1.3e-137 |

## MT4 - Prevotella-Faecalibacterium type; markers Paraprevotella, Coprococcus_A_121497 / Phocaeicola_A-poor

n = 1,340 (10.9 % of the cohort). UPF-neutral: OR Q4 vs Q1 1.03 (0.78-1.37), q_BH 0.83, CMH-protocol p 0.8, n 217.

### Top 15 enriched genera (76 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Prevotella | Bacteroidaceae | +9.10 | 34.99 | 2.56 | 100% | 77% | 0.0e+00 |
| Paraprevotella | Bacteroidaceae | +4.51 | 0.94 | 0.62 | 66% | 31% | 6.5e-127 |
| Coprococcus_A_121497 | Lachnospiraceae | +4.51 | 0.92 | 0.55 | 84% | 50% | 1.3e-127 |
| Holdemanella | Erysipelotrichaceae | +4.12 | 0.32 | 0.18 | 62% | 25% | 1.7e-156 |
| Wujia | Lachnospiraceae | +4.05 | 0.53 | 0.26 | 65% | 31% | 1.3e-143 |
| CAG-273 | CAG-508 | +3.99 | 0.89 | 0.66 | 84% | 51% | 4.1e-93 |
| CAG-177 | Acutalibacteraceae | +3.95 | 0.40 | 0.18 | 61% | 27% | 3.1e-144 |
| Ruminococcus_C_58660 | Ruminococcaceae | +3.51 | 0.26 | 0.15 | 74% | 43% | 6.0e-103 |
| Alloprevotella | Bacteroidaceae | +3.45 | 1.00 | 0.14 | 36% | 14% | 7.0e-120 |
| Angelakisella | Ruminococcaceae | +3.30 | 0.20 | 0.11 | 67% | 36% | 5.1e-102 |
| Hominicoprocola | Oscillospiraceae | +3.27 | 0.98 | 0.78 | 99% | 74% | 4.8e-52 |
| Catenibacterium | Coprobacillaceae | +3.21 | 0.43 | 0.11 | 36% | 11% | 5.5e-150 |
| Sutterella | Burkholderiaceae_A | +3.12 | 0.34 | 0.23 | 66% | 39% | 4.1e-79 |
| QALR01 | CAG-272 | +3.03 | 0.24 | 0.03 | 38% | 11% | 5.2e-174 |
| CAG-302 | UBA660 | +2.82 | 0.25 | 0.21 | 59% | 32% | 1.3e-72 |

### Top 15 depleted genera (36 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Thomasclavelia | Coprobacillaceae | -3.25 | 0.01 | 0.08 | 23% | 55% | 6.2e-126 |
| Ruthenibacterium | Ruminococcaceae | -2.95 | 0.03 | 0.16 | 49% | 73% | 6.8e-128 |
| UMGS1071 | Acutalibacteraceae | -2.68 | 0.02 | 0.07 | 38% | 64% | 4.3e-89 |
| Ruminococcus_B | Lachnospiraceae | -2.41 | 0.01 | 0.13 | 11% | 35% | 8.0e-73 |
| Phascolarctobacterium_A_40086 | Acidaminococcaceae | -2.32 | 0.34 | 0.63 | 45% | 60% | 2.0e-41 |
| Holdemania | Erysipelotrichaceae | -2.22 | 0.01 | 0.03 | 29% | 51% | 1.4e-76 |
| Intestinimonas | Oscillospiraceae | -2.19 | 0.01 | 0.05 | 27% | 48% | 4.4e-66 |
| Bacteroides_H | Bacteroidaceae | -1.93 | 3.57 | 13.53 | 100% | 99% | 0.0e+00 |
| Hungatella_A | Lachnospiraceae | -1.73 | 0.00 | 0.04 | 6% | 25% | 1.4e-57 |
| Akkermansia | Akkermansiaceae | -1.71 | 0.60 | 2.42 | 70% | 75% | 6.5e-35 |
| Otoolea_134252 | Lachnospiraceae | -1.56 | 0.00 | 0.02 | 3% | 21% | 1.8e-56 |
| Anaerotignum | Anaerotignaceae | -1.54 | 0.03 | 0.10 | 26% | 40% | 2.0e-27 |
| Monoglobus | Monoglobaceae | -1.54 | 0.01 | 0.04 | 16% | 31% | 1.9e-34 |
| Parasutterella | Burkholderiaceae_A | -1.48 | 0.09 | 0.31 | 56% | 61% | 6.1e-32 |
| Eggerthella | Eggerthellaceae | -1.46 | 0.00 | 0.01 | 4% | 21% | 7.9e-53 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Prevotella | Bacteroidaceae | 34.99 | 31.61 | 2.56 | 100% | +9.10 | 0.0e+00 |
| Faecalibacterium | Ruminococcaceae | 6.46 | 5.00 | 7.40 | 100% | +0.39 | 1.7e-01 |
| Phocaeicola_A | Bacteroidaceae | 5.65 | 4.17 | 14.32 | 100% | -1.19 | 9.4e-189 |
| Bacteroides_H | Bacteroidaceae | 3.57 | 2.62 | 13.53 | 100% | -1.93 | 0.0e+00 |
| Agathobacter | Lachnospiraceae | 2.10 | 1.11 | 2.89 | 99% | +0.52 | 2.8e-01 |
| Blautia_A_141781 | Lachnospiraceae | 1.71 | 1.30 | 2.70 | 100% | -0.42 | 2.9e-50 |
| Alistipes_A_871400 | Rikenellaceae | 1.59 | 0.99 | 3.07 | 97% | -0.77 | 1.4e-70 |
| Dialister | Dialisteraceae | 1.35 | 0.22 | 0.92 | 67% | +1.43 | 5.3e-18 |
| Parabacteroides_B | Tannerellaceae | 1.31 | 0.92 | 2.50 | 99% | -0.24 | 3.8e-64 |
| Vescimonas | Oscillospiraceae | 1.23 | 0.70 | 1.15 | 99% | +2.07 | 7.5e-27 |
