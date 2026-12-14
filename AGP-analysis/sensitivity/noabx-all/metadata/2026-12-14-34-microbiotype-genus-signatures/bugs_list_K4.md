# Bugs list - dmm_K4 (noabx-all cohort, n = 15,478 samples)

Per component: in-vs-out Mann-Whitney U on ppm, BH across all 268 genera x 4 components; discriminating = q < 0.01 and |log2FC| >= 1 (log2FC of the geometric mean of ppm + 1). 'mean % in/out' = mean relative abundance (% of reads) inside / outside the component; prev. = fraction of samples with the genus. UPF line: step 29, Q4 vs Q1 of UPF % energy (quartiles within FFQ protocol); direction given only when q_BH < 0.05 and CMH-on-protocol p < 0.05.

## Overview

| component | n | % of cohort | composition label | UPF % energy | n enriched / depleted | top 8 enriched, q < 0.01 (log2FC) |
|---|---|---|---|---|---|---|
| MT1 | 5,824 | 37.6 | Phocaeicola_A-Bacteroides_H type; markers SFMI01, PeH17 / Oscillospirales-rich | depleted (OR 0.56, q 1.9e-08) | 160 / 2 | SFMI01 (+6.62); PeH17 (+6.52); RUG13077 (+6.08); Limivicinus (+5.62); CAG-273 (+5.51); Aristaeellaceae (unclassified genus) (+5.45); Ruminiclostridium_E (+5.23); Angelakisella (+5.20) |
| MT2 | 4,936 | 31.9 | Phocaeicola_A-Bacteroides_H type; markers Ruminococcus_B, Holdemania / Prevotella-poor / Lachnospirales-rich | enriched (OR 1.55, q 3.3e-05) | 33 / 83 | Ruminococcus_B (+2.31); Holdemania (+1.94); Merdimmobilis (+1.94); Phocaeicola_A (+1.94); Lawsonibacter (+1.84); Alitiscatomonas (+1.83); Enterocloster (+1.80); Anaerotignum (+1.79) |
| MT3 | 3,053 | 19.7 | Bifidobacterium-Acinetobacter type (not distinctive); markers Ruminococcus_B / Phocaeicola_A-poor | enriched (OR 1.31, q 0.04) | 3 / 183 | Ruminococcus_B (+1.66); Acinetobacter (+1.28); Pseudomonas_E (+1.17); Enterococcus_H (+1.00); Eggerthella (+0.96); Faecalimonas (+0.76); Escherichia (+0.73); Otoolea_134252 (+0.66) |
| MT4 | 1,665 | 10.8 | Prevotella-Faecalibacterium type; markers Coprococcus_A_121497, Paraprevotella / Phocaeicola_A-poor | neutral (OR 0.99, q 1) | 74 / 37 | Prevotella (+9.04); Coprococcus_A_121497 (+4.68); Paraprevotella (+4.57); Holdemanella (+4.21); CAG-273 (+3.97); CAG-177 (+3.90); Wujia (+3.79); Ruminococcus_C_58660 (+3.54) |

## MT1 - Phocaeicola_A-Bacteroides_H type; markers SFMI01, PeH17 / Oscillospirales-rich

n = 5,824 (37.6 % of the cohort). UPF-low (Q4 depleted): OR Q4 vs Q1 0.56 (0.46-0.68), q_BH 1.9e-08, CMH-protocol p 5.6e-09, n 673.

### Top 15 enriched genera (160 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| SFMI01 | Aristaeellaceae | +6.62 | 2.22 | 0.44 | 93% | 48% | 0.0e+00 |
| PeH17 | CAG-138 | +6.52 | 0.56 | 0.07 | 76% | 21% | 0.0e+00 |
| RUG13077 | CAG-272 | +6.08 | 0.15 | 0.03 | 85% | 26% | 0.0e+00 |
| Limivicinus | Oscillospiraceae | +5.62 | 0.89 | 0.24 | 98% | 59% | 0.0e+00 |
| CAG-273 | CAG-508 | +5.51 | 1.15 | 0.34 | 79% | 37% | 0.0e+00 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | +5.45 | 0.12 | 0.02 | 82% | 29% | 0.0e+00 |
| Ruminiclostridium_E | Ruminococcaceae | +5.23 | 1.10 | 0.34 | 87% | 48% | 0.0e+00 |
| Angelakisella | Ruminococcaceae | +5.20 | 0.26 | 0.05 | 68% | 21% | 0.0e+00 |
| SFLA01 | CAG-382 | +5.14 | 0.08 | 0.01 | 68% | 15% | 0.0e+00 |
| Avispirillum | CAG-272 | +5.14 | 0.09 | 0.01 | 70% | 17% | 0.0e+00 |
| Hominicoprocola | Oscillospiraceae | +5.10 | 1.21 | 0.51 | 97% | 63% | 0.0e+00 |
| Faecousia | Oscillospiraceae | +4.89 | 1.61 | 0.41 | 100% | 77% | 0.0e+00 |
| CAG-269 | CAG-508 | +4.89 | 1.15 | 0.59 | 90% | 55% | 0.0e+00 |
| Limiplasma | Aristaeellaceae | +4.80 | 0.11 | 0.03 | 72% | 23% | 0.0e+00 |
| CAG-138 (unclassified genus) | CAG-138 | +4.61 | 0.21 | 0.02 | 53% | 9% | 0.0e+00 |

### Top 15 depleted genera (2 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | -2.21 | 0.05 | 0.18 | 22% | 41% | 3.4e-169 |
| Otoolea_134252 | Lachnospiraceae | -1.10 | 0.01 | 0.02 | 14% | 25% | 3.8e-71 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 10.91 | 9.25 | 14.89 | 99% | +0.31 | 2.9e-30 |
| Bacteroides_H | Bacteroidaceae | 10.28 | 8.66 | 13.81 | 100% | +0.23 | 2.6e-19 |
| Faecalibacterium | Ruminococcaceae | 7.64 | 6.07 | 6.91 | 100% | +0.93 | 1.0e-45 |
| Alistipes_A_871400 | Rikenellaceae | 3.81 | 2.74 | 2.40 | 100% | +2.17 | 0.0e+00 |
| Akkermansia | Akkermansiaceae | 2.89 | 0.77 | 1.97 | 90% | +4.11 | 0.0e+00 |
| Agathobacter | Lachnospiraceae | 2.63 | 1.35 | 2.97 | 97% | +0.62 | 5.7e-03 |
| Blautia_A_141781 | Lachnospiraceae | 2.38 | 1.93 | 2.79 | 100% | +0.24 | 1.0e+00 |
| Parabacteroides_B | Tannerellaceae | 2.24 | 1.68 | 2.42 | 99% | +1.10 | 6.7e-23 |
| Gemmiger_A | Ruminococcaceae | 2.23 | 1.54 | 1.93 | 99% | +1.69 | 9.0e-122 |
| SFMI01 | Aristaeellaceae | 2.22 | 0.80 | 0.44 | 93% | +6.62 | 0.0e+00 |

## MT2 - Phocaeicola_A-Bacteroides_H type; markers Ruminococcus_B, Holdemania / Prevotella-poor / Lachnospirales-rich

n = 4,936 (31.9 % of the cohort). UPF-high (Q4 enriched): OR Q4 vs Q1 1.55 (1.27-1.90), q_BH 3.3e-05, CMH-protocol p 1.8e-05, n 573.

### Top 15 enriched genera (33 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | +2.31 | 0.14 | 0.12 | 50% | 26% | 8.3e-188 |
| Holdemania | Erysipelotrichaceae | +1.94 | 0.04 | 0.02 | 63% | 43% | 1.7e-166 |
| Merdimmobilis | Ruminococcaceae | +1.94 | 0.05 | 0.03 | 68% | 48% | 2.4e-139 |
| Phocaeicola_A | Bacteroidaceae | +1.94 | 20.14 | 10.23 | 100% | 97% | 0.0e+00 |
| Lawsonibacter | Oscillospiraceae | +1.84 | 0.46 | 0.24 | 96% | 86% | 6.6e-264 |
| Alitiscatomonas | Lachnospiraceae | +1.83 | 0.32 | 0.20 | 93% | 80% | 5.7e-168 |
| Enterocloster | Lachnospiraceae | +1.80 | 0.44 | 0.29 | 95% | 85% | 2.1e-242 |
| Anaerotignum | Anaerotignaceae | +1.79 | 0.15 | 0.06 | 47% | 33% | 5.9e-102 |
| Roseburia_A | Lachnospiraceae | +1.65 | 1.27 | 0.70 | 93% | 85% | 4.5e-136 |
| UMGS1071 | Acutalibacteraceae | +1.56 | 0.08 | 0.06 | 72% | 57% | 4.6e-79 |
| Thomasclavelia | Coprobacillaceae | +1.52 | 0.08 | 0.07 | 64% | 49% | 2.9e-77 |
| Anaerotignaceae (unclassified genus) | Anaerotignaceae | +1.51 | 0.06 | 0.03 | 64% | 49% | 2.6e-92 |
| Brotaphodocola | Lachnospiraceae | +1.48 | 0.20 | 0.13 | 86% | 74% | 1.7e-101 |
| Bacteroides_H | Bacteroidaceae | +1.46 | 17.43 | 10.16 | 100% | 99% | 0.0e+00 |
| Otoolea_134252 | Lachnospiraceae | +1.46 | 0.02 | 0.01 | 32% | 15% | 5.7e-132 |

### Top 15 depleted genera (83 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| PeH17 | CAG-138 | -5.04 | 0.04 | 0.36 | 12% | 55% | 0.0e+00 |
| CAG-273 | CAG-508 | -4.71 | 0.18 | 0.87 | 28% | 64% | 0.0e+00 |
| SFMI01 | Aristaeellaceae | -4.42 | 0.40 | 1.44 | 44% | 74% | 0.0e+00 |
| Angelakisella | Ruminococcaceae | -4.19 | 0.02 | 0.18 | 13% | 51% | 0.0e+00 |
| RUG13077 | CAG-272 | -4.07 | 0.02 | 0.11 | 22% | 61% | 0.0e+00 |
| Avispirillum | CAG-272 | -3.62 | 0.01 | 0.06 | 12% | 49% | 0.0e+00 |
| SFLA01 | CAG-382 | -3.54 | 0.01 | 0.05 | 10% | 47% | 0.0e+00 |
| CAG-302 | UBA660 | -3.54 | 0.06 | 0.27 | 10% | 42% | 0.0e+00 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | -3.45 | 0.02 | 0.08 | 26% | 60% | 0.0e+00 |
| Coprococcus_A_121497 | Lachnospiraceae | -3.39 | 0.31 | 0.67 | 33% | 59% | 5.7e-206 |
| UBA660 (unclassified genus) | UBA660 | -3.28 | 0.03 | 0.11 | 11% | 42% | 0.0e+00 |
| CAG-508 (unclassified genus) | CAG-508 | -3.23 | 0.15 | 0.56 | 31% | 57% | 7.4e-223 |
| CAG-177 | Acutalibacteraceae | -3.16 | 0.06 | 0.26 | 10% | 38% | 6.6e-271 |
| CAG-269 | CAG-508 | -3.14 | 0.55 | 0.91 | 53% | 75% | 1.7e-189 |
| CAG-138 (unclassified genus) | CAG-138 | -3.13 | 0.01 | 0.13 | 5% | 35% | 0.0e+00 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 20.14 | 18.72 | 10.23 | 100% | +1.94 | 0.0e+00 |
| Bacteroides_H | Bacteroidaceae | 17.43 | 15.57 | 10.16 | 100% | +1.46 | 0.0e+00 |
| Faecalibacterium | Ruminococcaceae | 8.72 | 6.85 | 6.47 | 100% | +1.05 | 2.3e-114 |
| Agathobacter | Lachnospiraceae | 3.77 | 2.06 | 2.41 | 96% | +1.23 | 2.0e-116 |
| Alistipes_A_871400 | Rikenellaceae | 3.16 | 2.14 | 2.83 | 97% | +0.87 | 2.4e-30 |
| Blautia_A_141781 | Lachnospiraceae | 3.07 | 2.38 | 2.44 | 100% | +0.73 | 4.6e-122 |
| Parabacteroides_B | Tannerellaceae | 2.84 | 2.00 | 2.13 | 95% | +0.69 | 1.1e-94 |
| Gemmiger_A | Ruminococcaceae | 2.18 | 1.40 | 1.98 | 95% | +0.40 | 2.4e-20 |
| Lachnospira | Lachnospiraceae | 1.72 | 1.12 | 1.44 | 98% | +0.91 | 8.7e-47 |
| Akkermansia | Akkermansiaceae | 1.58 | 0.07 | 2.66 | 68% | -1.68 | 1.7e-63 |

## MT3 - Bifidobacterium-Acinetobacter type (not distinctive); markers Ruminococcus_B / Phocaeicola_A-poor

n = 3,053 (19.7 % of the cohort). UPF-high (Q4 enriched): OR Q4 vs Q1 1.31 (1.03-1.68), q_BH 0.04, CMH-protocol p 0.034, n 316.

### Top 15 enriched genera (3 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | +1.66 | 0.33 | 0.08 | 42% | 32% | 3.9e-56 |
| Acinetobacter | Moraxellaceae | +1.28 | 2.25 | 0.14 | 22% | 16% | 2.5e-23 |
| Pseudomonas_E | Pseudomonadaceae | +1.17 | 0.88 | 0.08 | 22% | 16% | 3.5e-26 |

### Top 15 depleted genera (183 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Hominicoprocola | Oscillospiraceae | -6.57 | 0.16 | 0.93 | 39% | 85% | 0.0e+00 |
| Faecousia | Oscillospiraceae | -6.44 | 0.19 | 1.02 | 50% | 94% | 0.0e+00 |
| Limivicinus | Oscillospiraceae | -5.92 | 0.12 | 0.58 | 36% | 83% | 0.0e+00 |
| Acetatifactor | Lachnospiraceae | -5.83 | 0.27 | 0.97 | 50% | 92% | 0.0e+00 |
| Eubacterium_F | Lachnospiraceae | -5.75 | 0.06 | 0.25 | 28% | 80% | 0.0e+00 |
| Vescimonas | Oscillospiraceae | -5.56 | 0.29 | 1.34 | 56% | 91% | 0.0e+00 |
| Porcincola | Lachnospiraceae | -5.56 | 0.03 | 0.14 | 27% | 80% | 0.0e+00 |
| SFMI01 | Aristaeellaceae | -5.32 | 0.30 | 1.31 | 32% | 73% | 0.0e+00 |
| Ruminiclostridium_E | Ruminococcaceae | -5.29 | 0.17 | 0.73 | 28% | 72% | 0.0e+00 |
| Oscillospiraceae (unclassified genus) | Oscillospiraceae | -5.06 | 0.04 | 0.14 | 39% | 87% | 0.0e+00 |
| Anaerovoracaceae (unclassified genus) | Anaerovoracaceae | -5.01 | 0.04 | 0.10 | 27% | 79% | 0.0e+00 |
| Onthenecus | Aristaeellaceae | -5.00 | 0.08 | 0.23 | 41% | 85% | 0.0e+00 |
| Dysosmobacter | Oscillospiraceae | -4.84 | 0.19 | 0.49 | 62% | 97% | 0.0e+00 |
| RUG13077 | CAG-272 | -4.71 | 0.01 | 0.10 | 10% | 58% | 0.0e+00 |
| Barnesiella_B | Barnesiellaceae | -4.67 | 0.31 | 0.78 | 39% | 73% | 5.7e-296 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Bacteroides_H | Bacteroidaceae | 13.49 | 6.96 | 12.23 | 96% | -1.21 | 2.0e-27 |
| Phocaeicola_A | Bacteroidaceae | 11.43 | 4.49 | 13.87 | 92% | -2.45 | 3.0e-139 |
| Prevotella | Bacteroidaceae | 5.30 | 0.06 | 6.05 | 67% | -2.35 | 3.8e-70 |
| Faecalibacterium | Ruminococcaceae | 4.27 | 1.65 | 7.91 | 90% | -3.09 | 0.0e+00 |
| Akkermansia | Akkermansiaceae | 3.36 | 0.02 | 2.06 | 56% | -2.72 | 1.4e-83 |
| Bifidobacterium | Bifidobacteriaceae | 3.03 | 0.26 | 0.86 | 76% | +0.35 | 2.3e-11 |
| Blautia_A_141781 | Lachnospiraceae | 2.91 | 1.40 | 2.57 | 95% | -1.13 | 2.5e-49 |
| Parabacteroides_B | Tannerellaceae | 2.35 | 0.76 | 2.35 | 83% | -2.51 | 3.9e-110 |
| Acinetobacter | Moraxellaceae | 2.25 | 0.00 | 0.14 | 22% | +1.28 | 2.5e-23 |
| Agathobacter | Lachnospiraceae | 2.11 | 0.40 | 3.02 | 81% | -2.96 | 7.8e-188 |

## MT4 - Prevotella-Faecalibacterium type; markers Coprococcus_A_121497, Paraprevotella / Phocaeicola_A-poor

n = 1,665 (10.8 % of the cohort). UPF-neutral: OR Q4 vs Q1 0.99 (0.75-1.31), q_BH 1, CMH-protocol p 0.96, n 232.

### Top 15 enriched genera (74 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Prevotella | Bacteroidaceae | +9.04 | 34.48 | 2.46 | 100% | 78% | 0.0e+00 |
| Coprococcus_A_121497 | Lachnospiraceae | +4.68 | 0.92 | 0.51 | 83% | 47% | 3.8e-174 |
| Paraprevotella | Bacteroidaceae | +4.57 | 0.93 | 0.59 | 64% | 29% | 2.9e-169 |
| Holdemanella | Erysipelotrichaceae | +4.21 | 0.35 | 0.17 | 60% | 24% | 4.3e-212 |
| CAG-273 | CAG-508 | +3.97 | 0.87 | 0.62 | 82% | 49% | 2.6e-117 |
| CAG-177 | Acutalibacteraceae | +3.90 | 0.39 | 0.17 | 59% | 25% | 3.2e-181 |
| Wujia | Lachnospiraceae | +3.79 | 0.53 | 0.33 | 65% | 32% | 6.5e-150 |
| Ruminococcus_C_58660 | Ruminococcaceae | +3.54 | 0.26 | 0.15 | 74% | 43% | 4.3e-128 |
| Hominicoprocola | Oscillospiraceae | +3.44 | 0.97 | 0.75 | 99% | 73% | 2.2e-71 |
| Alloprevotella | Bacteroidaceae | +3.29 | 0.93 | 0.13 | 35% | 13% | 2.0e-146 |
| Catenibacterium | Coprobacillaceae | +3.21 | 0.42 | 0.10 | 35% | 10% | 1.5e-196 |
| Angelakisella | Ruminococcaceae | +3.06 | 0.19 | 0.12 | 65% | 36% | 3.7e-108 |
| Sutterella | Burkholderiaceae_A | +2.98 | 0.33 | 0.24 | 66% | 40% | 9.2e-86 |
| CAG-302 | UBA660 | +2.90 | 0.26 | 0.19 | 56% | 29% | 1.4e-101 |
| QALR01 | CAG-272 | +2.82 | 0.22 | 0.02 | 36% | 10% | 5.6e-197 |

### Top 15 depleted genera (37 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Thomasclavelia | Coprobacillaceae | -3.27 | 0.01 | 0.09 | 25% | 57% | 1.7e-156 |
| Ruthenibacterium | Ruminococcaceae | -2.84 | 0.03 | 0.16 | 51% | 73% | 3.3e-148 |
| UMGS1071 | Acutalibacteraceae | -2.74 | 0.02 | 0.07 | 38% | 65% | 1.4e-115 |
| Ruminococcus_B | Lachnospiraceae | -2.56 | 0.01 | 0.14 | 12% | 36% | 5.7e-97 |
| Phascolarctobacterium_A_40086 | Acidaminococcaceae | -2.17 | 0.33 | 0.61 | 45% | 60% | 7.5e-46 |
| Intestinimonas | Oscillospiraceae | -2.15 | 0.01 | 0.05 | 27% | 48% | 8.5e-79 |
| Holdemania | Erysipelotrichaceae | -2.13 | 0.01 | 0.03 | 30% | 52% | 1.3e-88 |
| Bacteroides_H | Bacteroidaceae | -1.87 | 3.65 | 13.54 | 100% | 99% | 0.0e+00 |
| Hungatella_A | Lachnospiraceae | -1.80 | 0.00 | 0.05 | 7% | 27% | 2.2e-70 |
| Akkermansia | Akkermansiaceae | -1.75 | 0.59 | 2.53 | 70% | 75% | 4.1e-46 |
| Otoolea_134252 | Lachnospiraceae | -1.71 | 0.00 | 0.02 | 3% | 23% | 6.7e-78 |
| Eggerthella | Eggerthellaceae | -1.62 | 0.00 | 0.01 | 4% | 23% | 3.5e-74 |
| Parasutterella | Burkholderiaceae_A | -1.62 | 0.09 | 0.32 | 55% | 62% | 1.1e-45 |
| Enterenecus | Oscillospiraceae | -1.53 | 0.01 | 0.03 | 31% | 45% | 8.1e-46 |
| Monoglobus | Monoglobaceae | -1.51 | 0.01 | 0.04 | 16% | 30% | 6.9e-42 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Prevotella | Bacteroidaceae | 34.48 | 30.81 | 2.46 | 100% | +9.04 | 0.0e+00 |
| Faecalibacterium | Ruminococcaceae | 6.41 | 4.91 | 7.28 | 100% | +0.45 | 2.2e-01 |
| Phocaeicola_A | Bacteroidaceae | 5.68 | 4.19 | 14.32 | 100% | -1.11 | 1.9e-225 |
| Bacteroides_H | Bacteroidaceae | 3.65 | 2.64 | 13.54 | 100% | -1.87 | 0.0e+00 |
| Agathobacter | Lachnospiraceae | 2.17 | 1.15 | 2.92 | 99% | +0.58 | 1.9e-01 |
| Blautia_A_141781 | Lachnospiraceae | 1.75 | 1.37 | 2.75 | 100% | -0.37 | 4.4e-60 |
| Alistipes_A_871400 | Rikenellaceae | 1.61 | 1.03 | 3.09 | 97% | -0.59 | 1.4e-78 |
| Dialister | Dialisteraceae | 1.43 | 0.25 | 0.94 | 68% | +1.31 | 1.2e-19 |
| Parabacteroides_B | Tannerellaceae | 1.32 | 0.94 | 2.48 | 99% | -0.11 | 3.0e-71 |
| Lachnospira | Lachnospiraceae | 1.24 | 0.89 | 1.56 | 99% | +0.51 | 6.0e-01 |
