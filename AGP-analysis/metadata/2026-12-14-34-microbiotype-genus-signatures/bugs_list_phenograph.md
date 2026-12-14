# Bugs list - phenograph (primary cohort, n = 9,127 samples)

Per component: in-vs-out Mann-Whitney U on ppm, BH across all 276 genera x 11 components; discriminating = q < 0.01 and |log2FC| >= 1 (log2FC of the geometric mean of ppm + 1). 'mean % in/out' = mean relative abundance (% of reads) inside / outside the component; prev. = fraction of samples with the genus. UPF line: step 29, Q4 vs Q1 of UPF % energy (quartiles within FFQ protocol); direction given only when q_BH < 0.05 and CMH-on-protocol p < 0.05.

## Overview

| component | n | % of cohort | composition label | UPF % energy | n enriched / depleted | top 8 enriched, q < 0.01 (log2FC) |
|---|---|---|---|---|---|---|
| PG1 | 2,091 | 22.9 | Prevotella-Faecalibacterium type; markers Coprococcus_A_121497, Hominicoprocola | neutral (OR 1.05, q 0.74) | 24 / 49 | Coprococcus_A_121497 (+3.39); Hominicoprocola (+2.88); Ruminococcus_C_58660 (+2.35); CAG-269 (+2.20); SFMI01 (+1.99); Hominisplanchenecus_A (+1.63); Limivicinus (+1.62); Vescimonas (+1.50) |
| PG2 | 626 | 6.9 | Acinetobacter-Stenotrophomonas_A type; markers Pseudomonas_E, Pradoshia / Phocaeicola_A-poor | neutral (OR 0.65, q 0.22) | 7 / 180 | Stenotrophomonas_A (+4.67); Acinetobacter (+4.26); Pseudomonas_E (+3.69); Pradoshia (+3.68); Escherichia (+2.78); Enterococcus_H (+2.66); Klebsiella (+1.65) |
| PG3 | 1,701 | 18.6 | Phocaeicola_A-Faecalibacterium type; markers SFMI01, PeH17 / Oscillospirales-rich | neutral (OR 0.78, q 0.22) | 144 / 2 | SFMI01 (+5.41); PeH17 (+4.77); Coprococcus_A_121497 (+4.68); RUG13077 (+4.56); CAG-273 (+4.20); Limivicinus (+4.09); Avispirillum (+4.07); CAG-269 (+3.96) |
| PG4 | 986 | 10.8 | Prevotella-Alistipes_A_871400 type; markers CAG-138 (unclassified genus), CAG-313 | neutral (OR 0.87, q 0.47) | 170 / 1 | CAG-138 (unclassified genus) (+7.03); CAG-313 (+6.98); PeH17 (+6.82); SFLA01 (+6.65); Aristaeellaceae (unclassified genus) (+6.28); RUG13077 (+6.13); CAG-314 (+6.12); Limiplasma (+5.62) |
| PG5 | 308 | 3.4 | Blautia_A_141781-Phocaeicola_A type; markers Anaerotignum, Evtepia | neutral (OR 0.52, q 0.22) | 81 / 7 | Anaerotignum (+3.53); Evtepia (+2.74); Fenollaria (+2.64); Porcipelethomonas (+2.60); Odoribacter (+2.59); Thomasclavelia (+2.56); Porphyromonas_A (+2.50); Holdemania (+2.46) |
| PG6 | 1,362 | 14.9 | Phocaeicola_A-Bacteroides_H type; markers Ruminococcus_B, Blautia_A_141780 / Prevotella-poor / Lachnospirales-rich | neutral (OR 1.51, q 0.052) | 9 / 167 | Ruminococcus_B (+3.75); Blautia_A_141780 (+1.73); Otoolea_134252 (+1.47); Thomasclavelia (+1.45); Faecalimonas (+1.32); Enterocloster (+1.30); Eggerthella (+1.27); Otoolea_135853 (+1.10) |
| PG7 | 488 | 5.3 | Faecalibacterium-Prevotella type; markers Peptoniphilus_A, Anaerococcus / Akkermansia-poor / Tissierellales-rich | neutral (OR 1.99, q 0.052) | 49 / 84 | Peptoniphilus_A (+9.21); Anaerococcus (+8.97); Finegoldia (+8.65); Porphyromonas_A (+7.92); Fenollaria (+7.90); Corynebacterium (+7.00); Aedoeadaptatus (+6.98); Ezakiella (+6.70) |
| PG8 | 1,029 | 11.3 | Bacteroides_H-Phocaeicola_A type; markers Holdemania, Ruthenibacterium / Prevotella-poor / Oscillospirales-rich | neutral (OR 1.25, q 0.45) | 55 / 76 | Holdemania (+3.54); Ruthenibacterium (+3.30); Thomasclavelia (+3.03); Ruminococcus_B (+2.99); Acutalibacteraceae (unclassified genus) (+2.96); Anaerotignum (+2.85); Negativibacillus (+2.83); Emergencia (+2.77) |
| PG9 | 335 | 3.7 | Prevotella-Faecalibacterium type; markers UBA1259, QALR01 / Phocaeicola_A-poor | neutral (OR 0.56, q 0.052) | 97 / 60 | UBA1259 (+6.65); QALR01 (+6.48); PeH17 (+6.05); Angelakisella (+5.43); Prevotella (+5.39); CAG-273 (+5.35); Onthocola_B (+5.33); Butyrivibrio_A (+5.23) |
| PG10 | 175 | 1.9 | Akkermansia-Bacteroides_H type; markers Limiplasma, Hungatella_A / Faecalibacterium-poor | neutral (OR 1.53, q 0.46) | 64 / 68 | Limiplasma (+6.64); Akkermansia (+6.37); Hungatella_A (+6.11); Ruthenibacterium (+6.03); Intestinimonas (+5.85); Clostridium_AQ (+4.76); PeH17 (+4.66); CAG-138 (unclassified genus) (+4.55) |
| PG11 | 26 | 0.3 | Veillonella_A-Rothia type; markers Pauljensenia, Haemophilus_D / Phocaeicola_A-poor | neutral (OR 3.04, q 0.46) | 15 / 153 | Rothia (+14.69); Veillonella_A (+12.50); Pauljensenia (+11.61); Haemophilus_D (+10.42); Fusobacterium_C (+10.13); Oribacterium (+9.89); Streptococcus (+9.03); Acetitomaculum (+7.41) |

## PG1 - Prevotella-Faecalibacterium type; markers Coprococcus_A_121497, Hominicoprocola

n = 2,091 (22.9 % of the cohort). UPF-neutral: OR Q4 vs Q1 1.05 (0.81-1.36), q_BH 0.74, CMH-protocol p 0.76, n 306.

### Top 15 enriched genera (24 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Coprococcus_A_121497 | Lachnospiraceae | +3.39 | 0.95 | 0.53 | 75% | 50% | 3.8e-100 |
| Hominicoprocola | Oscillospiraceae | +2.88 | 1.01 | 0.78 | 96% | 74% | 3.8e-52 |
| Ruminococcus_C_58660 | Ruminococcaceae | +2.35 | 0.25 | 0.14 | 63% | 44% | 5.2e-64 |
| CAG-269 | CAG-508 | +2.20 | 1.16 | 0.78 | 84% | 69% | 4.2e-49 |
| SFMI01 | Aristaeellaceae | +1.99 | 1.56 | 1.20 | 81% | 65% | 7.0e-31 |
| Hominisplanchenecus_A | Lachnospiraceae | +1.63 | 0.16 | 0.13 | 73% | 58% | 1.8e-31 |
| Limivicinus | Oscillospiraceae | +1.62 | 0.51 | 0.55 | 90% | 72% | 3.8e-08 |
| Vescimonas | Oscillospiraceae | +1.50 | 1.10 | 1.25 | 98% | 84% | 2.2e-05 |
| Eubacterium_F | Lachnospiraceae | +1.50 | 0.29 | 0.20 | 82% | 70% | 9.2e-31 |
| Barnesiella_B | Barnesiellaceae | +1.49 | 0.73 | 0.71 | 78% | 66% | 6.0e-15 |
| Acetatifactor | Lachnospiraceae | +1.49 | 0.99 | 0.79 | 93% | 83% | 5.5e-30 |
| Prevotella | Bacteroidaceae | +1.46 | 11.96 | 4.43 | 82% | 79% | 5.8e-26 |
| Onthenecus | Aristaeellaceae | +1.38 | 0.22 | 0.21 | 90% | 75% | 1.0e-08 |
| UBA3402 | Lachnospiraceae | +1.38 | 0.07 | 0.05 | 70% | 57% | 5.8e-34 |
| Ruminococcus_E | Acutalibacteraceae | +1.35 | 1.23 | 1.06 | 85% | 75% | 1.3e-12 |

### Top 15 depleted genera (49 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Acutalibacteraceae (unclassified genus) | Acutalibacteraceae | -2.33 | 0.03 | 0.13 | 43% | 65% | 3.6e-89 |
| Anaerotignum | Anaerotignaceae | -2.17 | 0.03 | 0.10 | 22% | 43% | 3.4e-69 |
| Thomasclavelia | Coprobacillaceae | -2.15 | 0.02 | 0.08 | 35% | 56% | 7.5e-76 |
| Ruminococcus_B | Lachnospiraceae | -2.04 | 0.02 | 0.14 | 15% | 36% | 3.1e-74 |
| CAG-138 (unclassified genus) | CAG-138 | -2.01 | 0.02 | 0.11 | 12% | 31% | 4.8e-71 |
| Intestinimonas | Oscillospiraceae | -1.91 | 0.02 | 0.06 | 31% | 51% | 1.8e-61 |
| Holdemania | Erysipelotrichaceae | -1.70 | 0.01 | 0.03 | 34% | 53% | 2.5e-53 |
| Anaerococcus | Peptoniphilaceae | -1.70 | 0.01 | 0.08 | 10% | 28% | 2.6e-63 |
| Finegoldia | Peptoniphilaceae | -1.67 | 0.01 | 0.09 | 12% | 29% | 1.6e-59 |
| Ruthenibacterium | Ruminococcaceae | -1.67 | 0.06 | 0.17 | 59% | 74% | 2.9e-45 |
| Anaerotignaceae (unclassified genus) | Anaerotignaceae | -1.61 | 0.02 | 0.05 | 43% | 59% | 3.4e-45 |
| Corynebacterium | Mycobacteriaceae | -1.60 | 0.16 | 0.38 | 26% | 42% | 6.3e-35 |
| Porphyromonas_A | Porphyromonadaceae | -1.59 | 0.02 | 0.12 | 21% | 36% | 4.8e-43 |
| Odoribacter | Marinifilaceae | -1.56 | 0.04 | 0.10 | 27% | 41% | 4.7e-35 |
| Fenollaria | Peptoniphilaceae | -1.55 | 0.04 | 0.24 | 26% | 40% | 3.5e-35 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 13.23 | 10.83 | 13.16 | 99% | +0.26 | 6.9e-02 |
| Prevotella | Bacteroidaceae | 11.96 | 0.35 | 4.43 | 82% | +1.46 | 5.8e-26 |
| Bacteroides_H | Bacteroidaceae | 10.92 | 8.68 | 12.39 | 100% | -0.06 | 1.8e-03 |
| Faecalibacterium | Ruminococcaceae | 7.85 | 6.04 | 7.27 | 100% | +0.57 | 4.2e-08 |
| Agathobacter | Lachnospiraceae | 3.22 | 1.62 | 2.71 | 98% | +0.98 | 8.0e-19 |
| Alistipes_A_871400 | Rikenellaceae | 2.89 | 1.95 | 2.93 | 98% | +0.46 | 6.7e-02 |
| Blautia_A_141781 | Lachnospiraceae | 2.30 | 1.75 | 2.64 | 100% | +0.04 | 4.8e-03 |
| Gemmiger_A | Ruminococcaceae | 2.18 | 1.39 | 2.00 | 99% | +0.89 | 2.2e-09 |
| Parabacteroides_B | Tannerellaceae | 1.99 | 1.37 | 2.43 | 97% | +0.07 | 9.7e-06 |
| Lachnospira | Lachnospiraceae | 1.57 | 1.06 | 1.36 | 99% | +0.90 | 3.5e-22 |

## PG2 - Acinetobacter-Stenotrophomonas_A type; markers Pseudomonas_E, Pradoshia / Phocaeicola_A-poor

n = 626 (6.9 % of the cohort). UPF-neutral: OR Q4 vs Q1 0.65 (0.39-1.09), q_BH 0.22, CMH-protocol p 0.12, n 63.

### Top 15 enriched genera (7 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Stenotrophomonas_A | Xanthomonadaceae | +4.67 | 5.80 | 0.09 | 36% | 8% | 3.2e-123 |
| Acinetobacter | Moraxellaceae | +4.26 | 6.52 | 0.16 | 40% | 16% | 7.5e-69 |
| Pseudomonas_E | Pseudomonadaceae | +3.69 | 2.21 | 0.10 | 41% | 16% | 2.6e-76 |
| Pradoshia | EAG3 | +3.68 | 1.12 | 0.16 | 45% | 19% | 1.5e-65 |
| Escherichia | Enterobacteriaceae_A | +2.78 | 2.42 | 0.34 | 57% | 38% | 1.4e-36 |
| Enterococcus_H | Enterococcaceae | +2.66 | 0.70 | 0.16 | 53% | 35% | 8.4e-34 |
| Klebsiella | Enterobacteriaceae_A | +1.65 | 0.42 | 0.06 | 30% | 15% | 2.9e-27 |

### Top 15 depleted genera (180 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Enterocloster | Lachnospiraceae | -6.63 | 0.06 | 0.31 | 33% | 92% | 1.4e-184 |
| Alitiscatomonas | Lachnospiraceae | -6.57 | 0.04 | 0.25 | 31% | 89% | 4.2e-184 |
| Porcincola | Lachnospiraceae | -6.57 | 0.01 | 0.14 | 11% | 76% | 2.0e-177 |
| Brotaphodocola | Lachnospiraceae | -6.03 | 0.03 | 0.16 | 24% | 83% | 1.3e-151 |
| Lawsonibacter | Oscillospiraceae | -5.93 | 0.07 | 0.31 | 43% | 94% | 1.2e-156 |
| Roseburia_A | Lachnospiraceae | -5.88 | 0.14 | 0.90 | 49% | 92% | 3.6e-149 |
| Dysosmobacter | Oscillospiraceae | -5.87 | 0.11 | 0.47 | 50% | 95% | 7.9e-180 |
| Acetatifactor | Lachnospiraceae | -5.78 | 0.15 | 0.89 | 46% | 89% | 4.7e-137 |
| Eisenbergiella | Lachnospiraceae | -5.41 | 0.07 | 0.27 | 35% | 84% | 8.9e-117 |
| Coprococcus_A_187866 | Lachnospiraceae | -5.24 | 0.03 | 0.14 | 35% | 85% | 2.8e-128 |
| Clostridium_R | Lachnospiraceae | -5.15 | 0.05 | 0.16 | 29% | 79% | 1.2e-109 |
| Oscillospiraceae (unclassified genus) | Oscillospiraceae | -5.15 | 0.05 | 0.13 | 31% | 83% | 4.0e-112 |
| Butyribacter | Lachnospiraceae | -5.02 | 0.02 | 0.14 | 18% | 68% | 1.3e-109 |
| Hominilimicola | UBA1381 | -4.96 | 0.08 | 0.23 | 42% | 87% | 6.3e-103 |
| Agathobaculum | Butyricicoccaceae | -4.90 | 0.08 | 0.22 | 45% | 89% | 7.5e-100 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Bacteroides_H | Bacteroidaceae | 10.38 | 5.69 | 12.18 | 99% | -0.88 | 3.3e-15 |
| Phocaeicola_A | Bacteroidaceae | 8.92 | 4.29 | 13.49 | 97% | -1.43 | 1.2e-41 |
| Acinetobacter | Moraxellaceae | 6.52 | 0.00 | 0.16 | 40% | +4.26 | 7.5e-69 |
| Stenotrophomonas_A | Xanthomonadaceae | 5.80 | 0.00 | 0.09 | 36% | +4.67 | 3.2e-123 |
| Akkermansia | Akkermansiaceae | 2.73 | 0.16 | 2.27 | 67% | -0.96 | 8.1e-04 |
| Faecalibacterium | Ruminococcaceae | 2.47 | 1.32 | 7.77 | 95% | -2.53 | 7.5e-145 |
| Escherichia | Enterobacteriaceae_A | 2.42 | 0.03 | 0.34 | 57% | +2.78 | 1.4e-36 |
| Alistipes_A_871400 | Rikenellaceae | 2.23 | 1.03 | 2.97 | 91% | -1.40 | 2.4e-20 |
| Pseudomonas_E | Pseudomonadaceae | 2.21 | 0.00 | 0.10 | 41% | +3.69 | 2.6e-76 |
| Prevotella | Bacteroidaceae | 2.10 | 0.04 | 6.45 | 58% | -3.47 | 2.1e-32 |

## PG3 - Phocaeicola_A-Faecalibacterium type; markers SFMI01, PeH17 / Oscillospirales-rich

n = 1,701 (18.6 % of the cohort). UPF-neutral: OR Q4 vs Q1 0.78 (0.58-1.05), q_BH 0.22, CMH-protocol p 0.12, n 202.

### Top 15 enriched genera (144 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| SFMI01 | Aristaeellaceae | +5.41 | 2.60 | 0.97 | 96% | 63% | 1.9e-260 |
| PeH17 | CAG-138 | +4.77 | 0.47 | 0.24 | 81% | 37% | 1.1e-198 |
| Coprococcus_A_121497 | Lachnospiraceae | +4.68 | 1.11 | 0.52 | 84% | 50% | 1.5e-171 |
| RUG13077 | CAG-272 | +4.56 | 0.14 | 0.08 | 89% | 43% | 5.6e-220 |
| CAG-273 | CAG-508 | +4.20 | 1.07 | 0.64 | 85% | 51% | 2.0e-124 |
| Limivicinus | Oscillospiraceae | +4.09 | 0.89 | 0.46 | 99% | 71% | 1.0e-195 |
| Avispirillum | CAG-272 | +4.07 | 0.09 | 0.04 | 75% | 32% | 3.7e-219 |
| CAG-269 | CAG-508 | +3.96 | 1.26 | 0.77 | 95% | 68% | 1.3e-138 |
| Hominicoprocola | Oscillospiraceae | +3.95 | 1.34 | 0.71 | 99% | 74% | 1.6e-195 |
| Angelakisella | Ruminococcaceae | +3.94 | 0.26 | 0.10 | 71% | 35% | 1.1e-169 |
| Ruminiclostridium_E | Ruminococcaceae | +3.88 | 1.03 | 0.54 | 90% | 60% | 3.5e-130 |
| CAG-302 | UBA660 | +3.70 | 0.42 | 0.18 | 63% | 30% | 3.2e-139 |
| UBA737 | Acutalibacteraceae | +3.59 | 0.10 | 0.04 | 69% | 31% | 4.9e-175 |
| Onthomonas | Oscillospiraceae | +3.54 | 0.06 | 0.03 | 81% | 42% | 1.0e-167 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | +3.51 | 0.08 | 0.06 | 84% | 45% | 9.5e-130 |

### Top 15 depleted genera (2 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | -1.57 | 0.03 | 0.13 | 20% | 33% | 7.0e-35 |
| Otoolea_134252 | Lachnospiraceae | -1.11 | 0.00 | 0.02 | 8% | 20% | 5.4e-32 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 10.75 | 9.14 | 13.73 | 100% | +0.21 | 5.1e-08 |
| Bacteroides_H | Bacteroidaceae | 8.99 | 7.45 | 12.76 | 100% | -0.09 | 1.4e-21 |
| Faecalibacterium | Ruminococcaceae | 8.69 | 7.11 | 7.11 | 100% | +0.87 | 5.0e-42 |
| Prevotella | Bacteroidaceae | 5.18 | 0.40 | 6.38 | 87% | +1.31 | 1.8e-13 |
| Alistipes_A_871400 | Rikenellaceae | 3.13 | 2.28 | 2.87 | 100% | +1.16 | 1.7e-22 |
| Agathobacter | Lachnospiraceae | 2.91 | 1.60 | 2.81 | 99% | +0.95 | 7.0e-12 |
| SFMI01 | Aristaeellaceae | 2.60 | 1.41 | 0.97 | 96% | +5.41 | 1.9e-260 |
| Blautia_A_141781 | Lachnospiraceae | 2.39 | 1.95 | 2.60 | 100% | +0.26 | 2.1e-03 |
| Gemmiger_A | Ruminococcaceae | 2.23 | 1.63 | 2.00 | 100% | +1.24 | 1.4e-33 |
| Akkermansia | Akkermansiaceae | 2.04 | 0.50 | 2.36 | 89% | +2.11 | 4.6e-30 |

## PG4 - Prevotella-Alistipes_A_871400 type; markers CAG-138 (unclassified genus), CAG-313

n = 986 (10.8 % of the cohort). UPF-neutral: OR Q4 vs Q1 0.87 (0.61-1.22), q_BH 0.47, CMH-protocol p 0.46, n 146.

### Top 15 enriched genera (170 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| CAG-138 (unclassified genus) | CAG-138 | +7.03 | 0.47 | 0.04 | 81% | 20% | 0.0e+00 |
| CAG-313 | CAG-313 | +6.98 | 0.41 | 0.07 | 85% | 21% | 0.0e+00 |
| PeH17 | CAG-138 | +6.82 | 0.88 | 0.21 | 91% | 39% | 1.2e-283 |
| SFLA01 | CAG-382 | +6.65 | 0.15 | 0.03 | 94% | 31% | 0.0e+00 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | +6.28 | 0.23 | 0.05 | 99% | 47% | 0.0e+00 |
| RUG13077 | CAG-272 | +6.13 | 0.28 | 0.07 | 97% | 46% | 0.0e+00 |
| CAG-314 | CAG-314 | +6.12 | 0.35 | 0.03 | 71% | 13% | 0.0e+00 |
| Limiplasma | Aristaeellaceae | +5.62 | 0.16 | 0.05 | 93% | 38% | 3.5e-271 |
| Avispirillum | CAG-272 | +5.62 | 0.14 | 0.04 | 88% | 34% | 1.6e-285 |
| Angelakisella | Ruminococcaceae | +5.14 | 0.32 | 0.11 | 83% | 37% | 1.3e-182 |
| CAG-273 | CAG-508 | +5.05 | 1.66 | 0.61 | 87% | 54% | 3.4e-148 |
| CAG-177 | Acutalibacteraceae | +4.98 | 0.49 | 0.17 | 70% | 27% | 3.3e-168 |
| UBA660 (unclassified genus) | UBA660 | +4.94 | 0.27 | 0.08 | 74% | 30% | 2.2e-189 |
| Aphodomorpha | CAG-138 | +4.91 | 0.33 | 0.02 | 54% | 7% | 0.0e+00 |
| SFEL01 | CAG-138 | +4.84 | 0.41 | 0.06 | 59% | 16% | 1.6e-226 |

### Top 15 depleted genera (1 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | -1.20 | 0.06 | 0.12 | 22% | 32% | 1.7e-13 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 8.87 | 7.28 | 13.70 | 100% | -0.15 | 1.2e-28 |
| Bacteroides_H | Bacteroidaceae | 8.09 | 6.18 | 12.54 | 100% | -0.35 | 2.6e-32 |
| Faecalibacterium | Ruminococcaceae | 7.10 | 6.07 | 7.44 | 100% | +0.36 | 4.4e-02 |
| Prevotella | Bacteroidaceae | 4.91 | 0.49 | 6.30 | 89% | +1.57 | 4.7e-13 |
| Alistipes_A_871400 | Rikenellaceae | 3.78 | 2.67 | 2.82 | 100% | +1.29 | 7.0e-30 |
| Akkermansia | Akkermansiaceae | 2.91 | 1.09 | 2.22 | 96% | +3.68 | 6.7e-77 |
| Vescimonas | Oscillospiraceae | 2.44 | 1.91 | 1.06 | 98% | +3.11 | 2.2e-162 |
| SFMI01 | Aristaeellaceae | 2.20 | 0.93 | 1.17 | 96% | +4.43 | 4.1e-99 |
| Faecousia | Oscillospiraceae | 2.20 | 1.72 | 0.77 | 100% | +3.71 | 1.9e-260 |
| Parabacteroides_B | Tannerellaceae | 2.15 | 1.56 | 2.35 | 99% | +0.60 | 2.1e-01 |

## PG5 - Blautia_A_141781-Phocaeicola_A type; markers Anaerotignum, Evtepia

n = 308 (3.4 % of the cohort). UPF-neutral: OR Q4 vs Q1 0.52 (0.25-1.09), q_BH 0.22, CMH-protocol p 0.11, n 32.

### Top 15 enriched genera (81 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Anaerotignum | Anaerotignaceae | +3.53 | 0.19 | 0.08 | 70% | 37% | 1.4e-35 |
| Evtepia | Oscillospiraceae | +2.74 | 0.09 | 0.04 | 86% | 59% | 7.3e-28 |
| Fenollaria | Peptoniphilaceae | +2.64 | 0.23 | 0.19 | 65% | 36% | 1.4e-21 |
| Porcipelethomonas | Ruminococcaceae | +2.60 | 0.24 | 0.14 | 55% | 27% | 6.9e-22 |
| Odoribacter | Marinifilaceae | +2.59 | 0.20 | 0.08 | 63% | 37% | 2.1e-18 |
| Thomasclavelia | Coprobacillaceae | +2.56 | 0.11 | 0.06 | 79% | 50% | 4.0e-19 |
| Porphyromonas_A | Porphyromonadaceae | +2.50 | 0.11 | 0.10 | 61% | 32% | 3.9e-23 |
| Holdemania | Erysipelotrichaceae | +2.46 | 0.04 | 0.03 | 76% | 48% | 9.3e-22 |
| Finegoldia | Peptoniphilaceae | +2.45 | 0.11 | 0.07 | 53% | 24% | 1.7e-27 |
| Corynebacterium | Mycobacteriaceae | +2.44 | 0.41 | 0.32 | 64% | 37% | 4.0e-17 |
| Anaerococcus | Peptoniphilaceae | +2.37 | 0.09 | 0.06 | 52% | 23% | 3.0e-28 |
| Peptoniphilus_A | Peptoniphilaceae | +2.30 | 0.08 | 0.06 | 52% | 24% | 1.0e-25 |
| Fimenecus | Acutalibacteraceae | +2.26 | 0.47 | 0.30 | 48% | 24% | 4.5e-18 |
| Ruminococcus_B | Lachnospiraceae | +2.21 | 0.08 | 0.11 | 56% | 30% | 7.4e-19 |
| Otoolea_134252 | Lachnospiraceae | +2.20 | 0.03 | 0.01 | 45% | 17% | 1.7e-34 |

### Top 15 depleted genera (7 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Coprococcus_A_121497 | Lachnospiraceae | -1.71 | 0.30 | 0.64 | 50% | 56% | 1.7e-07 |
| Terrisporobacter | Peptostreptococcaceae | -1.50 | 0.01 | 0.05 | 19% | 32% | 5.2e-08 |
| UBA737 | Acutalibacteraceae | -1.50 | 0.01 | 0.06 | 28% | 38% | 3.1e-07 |
| UBA660 (unclassified genus) | UBA660 | -1.08 | 0.04 | 0.10 | 30% | 35% | 8.5e-04 |
| SFLA01 | CAG-382 | -1.07 | 0.02 | 0.04 | 31% | 38% | 1.8e-04 |
| Ruminococcus_C_58660 | Ruminococcaceae | -1.05 | 0.09 | 0.17 | 45% | 48% | 6.1e-04 |
| Intestinibacter | Peptostreptococcaceae | -1.00 | 0.05 | 0.12 | 50% | 54% | 9.3e-05 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 12.96 | 10.86 | 13.18 | 99% | +0.31 | 4.8e-01 |
| Bacteroides_H | Bacteroidaceae | 12.41 | 10.68 | 12.04 | 100% | +0.35 | 2.9e-02 |
| Faecalibacterium | Ruminococcaceae | 7.64 | 5.82 | 7.39 | 100% | +0.12 | 9.5e-01 |
| Prevotella | Bacteroidaceae | 3.59 | 0.36 | 6.24 | 90% | +1.02 | 1.9e-02 |
| Blautia_A_141781 | Lachnospiraceae | 3.28 | 2.43 | 2.53 | 100% | +0.52 | 2.3e-08 |
| Alistipes_A_871400 | Rikenellaceae | 3.10 | 1.88 | 2.91 | 99% | +0.55 | 2.6e-01 |
| Parabacteroides_B | Tannerellaceae | 2.81 | 1.99 | 2.31 | 99% | +0.95 | 3.4e-07 |
| Akkermansia | Akkermansiaceae | 2.74 | 0.33 | 2.28 | 89% | +1.58 | 6.6e-04 |
| Agathobacter | Lachnospiraceae | 2.74 | 1.07 | 2.83 | 95% | -0.08 | 2.2e-01 |
| Gemmiger_A | Ruminococcaceae | 2.11 | 1.41 | 2.04 | 96% | +0.09 | 5.6e-01 |

## PG6 - Phocaeicola_A-Bacteroides_H type; markers Ruminococcus_B, Blautia_A_141780 / Prevotella-poor / Lachnospirales-rich

n = 1,362 (14.9 % of the cohort). UPF-neutral: OR Q4 vs Q1 1.51 (1.11-2.07), q_BH 0.052, CMH-protocol p 0.012, n 190.

### Top 15 enriched genera (9 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | +3.75 | 0.35 | 0.07 | 58% | 26% | 9.4e-164 |
| Blautia_A_141780 | Lachnospiraceae | +1.73 | 0.13 | 0.05 | 52% | 37% | 3.8e-35 |
| Otoolea_134252 | Lachnospiraceae | +1.47 | 0.04 | 0.01 | 30% | 16% | 2.5e-43 |
| Thomasclavelia | Coprobacillaceae | +1.45 | 0.11 | 0.06 | 61% | 50% | 4.2e-31 |
| Faecalimonas | Lachnospiraceae | +1.32 | 0.12 | 0.09 | 32% | 22% | 3.9e-23 |
| Enterocloster | Lachnospiraceae | +1.30 | 0.63 | 0.23 | 90% | 87% | 9.7e-64 |
| Eggerthella | Eggerthellaceae | +1.27 | 0.02 | 0.01 | 30% | 16% | 8.0e-37 |
| Otoolea_135853 | Lachnospiraceae | +1.10 | 0.04 | 0.01 | 24% | 14% | 3.0e-24 |
| Clostridium_AP | Lachnospiraceae | +1.06 | 0.02 | 0.00 | 19% | 8% | 2.1e-37 |

### Top 15 depleted genera (167 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| SFMI01 | Aristaeellaceae | -7.47 | 0.14 | 1.48 | 20% | 77% | 0.0e+00 |
| Limivicinus | Oscillospiraceae | -7.20 | 0.06 | 0.63 | 28% | 85% | 0.0e+00 |
| Faecousia | Oscillospiraceae | -6.96 | 0.11 | 1.07 | 49% | 95% | 0.0e+00 |
| Hominicoprocola | Oscillospiraceae | -6.80 | 0.22 | 0.94 | 36% | 86% | 1.1e-288 |
| CAG-273 | CAG-508 | -6.42 | 0.08 | 0.84 | 14% | 65% | 1.2e-241 |
| Coprococcus_A_121497 | Lachnospiraceae | -6.38 | 0.07 | 0.73 | 13% | 64% | 3.0e-238 |
| Vescimonas | Oscillospiraceae | -6.08 | 0.20 | 1.39 | 55% | 93% | 0.0e+00 |
| CAG-269 | CAG-508 | -6.03 | 0.34 | 0.95 | 33% | 80% | 1.6e-209 |
| PeH17 | CAG-138 | -5.52 | 0.00 | 0.33 | 3% | 52% | 2.3e-227 |
| RUG13077 | CAG-272 | -5.42 | 0.00 | 0.11 | 5% | 60% | 6.9e-264 |
| Ruminiclostridium_E | Ruminococcaceae | -5.28 | 0.17 | 0.71 | 28% | 72% | 5.7e-181 |
| CAG-508 (unclassified genus) | CAG-508 | -5.22 | 0.08 | 0.58 | 17% | 62% | 2.1e-181 |
| Onthenecus | Aristaeellaceae | -5.17 | 0.09 | 0.24 | 39% | 86% | 1.3e-211 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | -4.95 | 0.01 | 0.08 | 8% | 60% | 3.8e-239 |
| Eubacterium_F | Lachnospiraceae | -4.79 | 0.11 | 0.24 | 35% | 79% | 1.9e-166 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 21.03 | 19.54 | 11.80 | 96% | +0.43 | 2.7e-96 |
| Bacteroides_H | Bacteroidaceae | 19.07 | 16.37 | 10.83 | 99% | +0.81 | 9.1e-103 |
| Faecalibacterium | Ruminococcaceae | 7.12 | 4.74 | 7.45 | 96% | -0.69 | 6.8e-08 |
| Blautia_A_141781 | Lachnospiraceae | 3.45 | 2.22 | 2.40 | 100% | +0.47 | 8.6e-20 |
| Agathobacter | Lachnospiraceae | 3.30 | 1.58 | 2.74 | 90% | -0.32 | 3.1e-02 |
| Parabacteroides_B | Tannerellaceae | 3.14 | 1.87 | 2.18 | 89% | -0.70 | 3.7e-07 |
| Prevotella | Bacteroidaceae | 2.52 | 0.04 | 6.79 | 64% | -3.69 | 7.7e-94 |
| Alistipes_A_871400 | Rikenellaceae | 2.26 | 0.97 | 3.04 | 86% | -2.22 | 4.0e-54 |
| Gemmiger_A | Ruminococcaceae | 1.91 | 0.90 | 2.06 | 82% | -2.28 | 8.5e-26 |
| Bifidobacterium | Bifidobacteriaceae | 1.61 | 0.29 | 0.86 | 78% | +0.39 | 1.9e-06 |

## PG7 - Faecalibacterium-Prevotella type; markers Peptoniphilus_A, Anaerococcus / Akkermansia-poor / Tissierellales-rich

n = 488 (5.3 % of the cohort). UPF-neutral: OR Q4 vs Q1 1.99 (1.16-3.41), q_BH 0.052, CMH-protocol p 0.015, n 61.

### Top 15 enriched genera (49 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Peptoniphilus_A | Peptoniphilaceae | +9.21 | 0.83 | 0.02 | 97% | 21% | 0.0e+00 |
| Anaerococcus | Peptoniphilaceae | +8.97 | 0.80 | 0.02 | 94% | 20% | 0.0e+00 |
| Finegoldia | Peptoniphilaceae | +8.65 | 0.94 | 0.02 | 92% | 21% | 0.0e+00 |
| Porphyromonas_A | Porphyromonadaceae | +7.92 | 1.08 | 0.04 | 91% | 29% | 3.9e-263 |
| Fenollaria | Peptoniphilaceae | +7.90 | 2.20 | 0.08 | 89% | 34% | 1.7e-223 |
| Corynebacterium | Mycobacteriaceae | +7.00 | 1.68 | 0.25 | 89% | 35% | 2.4e-168 |
| Aedoeadaptatus | Peptoniphilaceae | +6.98 | 0.19 | 0.00 | 77% | 8% | 0.0e+00 |
| Ezakiella | Peptoniphilaceae | +6.70 | 0.52 | 0.02 | 77% | 20% | 1.2e-242 |
| Murdochiella | Peptoniphilaceae | +6.52 | 0.30 | 0.01 | 72% | 9% | 0.0e+00 |
| S5-A14a | Anaerovoracaceae | +5.82 | 0.15 | 0.00 | 66% | 8% | 0.0e+00 |
| Campylobacter_B | Campylobacteraceae | +5.10 | 0.26 | 0.01 | 62% | 14% | 1.1e-198 |
| Varibaculum | Actinomycetaceae | +4.99 | 0.21 | 0.01 | 59% | 10% | 1.5e-238 |
| Dialister | Dialisteraceae | +4.39 | 1.23 | 0.94 | 94% | 58% | 5.6e-43 |
| Peptoniphilus_B | Peptoniphilaceae | +4.37 | 0.20 | 0.00 | 49% | 8% | 2.6e-209 |
| Prevotella | Bacteroidaceae | +3.55 | 7.37 | 6.08 | 99% | 79% | 1.2e-36 |

### Top 15 depleted genera (84 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| CAG-508 (unclassified genus) | CAG-508 | -4.12 | 0.09 | 0.53 | 24% | 57% | 1.4e-48 |
| PeH17 | CAG-138 | -3.61 | 0.05 | 0.30 | 16% | 47% | 1.3e-40 |
| RUG13077 | CAG-272 | -3.46 | 0.01 | 0.10 | 21% | 53% | 2.1e-49 |
| CAG-269 | CAG-508 | -3.34 | 0.38 | 0.89 | 51% | 74% | 5.4e-34 |
| CAG-302 | UBA660 | -3.16 | 0.02 | 0.24 | 11% | 38% | 7.4e-35 |
| Angelakisella | Ruminococcaceae | -3.16 | 0.01 | 0.14 | 15% | 43% | 1.8e-37 |
| SFMI01 | Aristaeellaceae | -3.15 | 0.31 | 1.33 | 52% | 70% | 1.3e-31 |
| SFLA01 | CAG-382 | -2.97 | 0.00 | 0.04 | 9% | 39% | 1.9e-42 |
| Ruminiclostridium_E | Ruminococcaceae | -2.86 | 0.22 | 0.66 | 47% | 67% | 9.4e-28 |
| Avispirillum | CAG-272 | -2.85 | 0.01 | 0.05 | 12% | 41% | 9.8e-38 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | -2.81 | 0.02 | 0.07 | 27% | 54% | 5.5e-36 |
| CAG-273 | CAG-508 | -2.69 | 0.18 | 0.75 | 42% | 58% | 6.2e-23 |
| Limiplasma | Aristaeellaceae | -2.62 | 0.02 | 0.06 | 19% | 45% | 3.2e-32 |
| Akkermansia | Akkermansiaceae | -2.58 | 0.83 | 2.38 | 65% | 76% | 1.4e-25 |
| Limivicinus | Oscillospiraceae | -2.52 | 0.19 | 0.56 | 62% | 77% | 3.9e-33 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 12.53 | 10.63 | 13.21 | 99% | -0.06 | 6.0e-01 |
| Bacteroides_H | Bacteroidaceae | 10.07 | 7.84 | 12.17 | 100% | -0.21 | 1.6e-04 |
| Faecalibacterium | Ruminococcaceae | 9.16 | 7.90 | 7.30 | 99% | +0.46 | 4.4e-11 |
| Prevotella | Bacteroidaceae | 7.37 | 1.10 | 6.08 | 99% | +3.55 | 1.2e-36 |
| Agathobacter | Lachnospiraceae | 4.81 | 3.34 | 2.71 | 97% | +1.38 | 1.2e-30 |
| Blautia_A_141781 | Lachnospiraceae | 4.05 | 3.29 | 2.47 | 99% | +0.77 | 6.9e-44 |
| Gemmiger_A | Ruminococcaceae | 2.61 | 1.62 | 2.01 | 95% | +0.34 | 2.2e-05 |
| Fenollaria | Peptoniphilaceae | 2.20 | 0.36 | 0.08 | 89% | +7.90 | 1.7e-223 |
| Parabacteroides_B | Tannerellaceae | 1.90 | 1.20 | 2.35 | 95% | -0.45 | 1.0e-05 |
| Alistipes_A_871400 | Rikenellaceae | 1.77 | 1.10 | 2.99 | 95% | -0.92 | 7.9e-21 |

## PG8 - Bacteroides_H-Phocaeicola_A type; markers Holdemania, Ruthenibacterium / Prevotella-poor / Oscillospirales-rich

n = 1,029 (11.3 % of the cohort). UPF-neutral: OR Q4 vs Q1 1.25 (0.85-1.83), q_BH 0.45, CMH-protocol p 0.31, n 117.

### Top 15 enriched genera (55 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Holdemania | Erysipelotrichaceae | +3.54 | 0.06 | 0.02 | 81% | 45% | 3.1e-149 |
| Ruthenibacterium | Ruminococcaceae | +3.30 | 0.27 | 0.13 | 94% | 67% | 6.1e-123 |
| Thomasclavelia | Coprobacillaceae | +3.03 | 0.13 | 0.06 | 77% | 48% | 5.3e-87 |
| Ruminococcus_B | Lachnospiraceae | +2.99 | 0.14 | 0.11 | 58% | 27% | 8.3e-93 |
| Acutalibacteraceae (unclassified genus) | Acutalibacteraceae | +2.96 | 0.38 | 0.08 | 79% | 57% | 1.7e-90 |
| Anaerotignum | Anaerotignaceae | +2.85 | 0.23 | 0.07 | 59% | 35% | 5.9e-69 |
| Negativibacillus | Ruminococcaceae | +2.83 | 0.18 | 0.07 | 73% | 48% | 1.4e-71 |
| Emergencia | Anaerovoracaceae | +2.77 | 0.05 | 0.01 | 44% | 15% | 5.3e-131 |
| Intestinimonas | Oscillospiraceae | +2.77 | 0.10 | 0.04 | 70% | 44% | 1.8e-77 |
| Clostridium_A | Acutalibacteraceae | +2.72 | 0.08 | 0.03 | 61% | 34% | 4.7e-82 |
| Anaerotignaceae (unclassified genus) | Anaerotignaceae | +2.67 | 0.08 | 0.04 | 77% | 53% | 2.0e-83 |
| Anaeromassilibacillus | Acutalibacteraceae | +2.65 | 0.05 | 0.02 | 58% | 30% | 1.7e-85 |
| UMGS1071 | Acutalibacteraceae | +2.62 | 0.11 | 0.06 | 82% | 58% | 2.2e-68 |
| Otoolea_134252 | Lachnospiraceae | +2.49 | 0.03 | 0.01 | 43% | 14% | 1.7e-114 |
| Lawsonibacter | Oscillospiraceae | +2.43 | 0.64 | 0.25 | 99% | 89% | 1.5e-179 |

### Top 15 depleted genera (76 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| CAG-273 | CAG-508 | -5.49 | 0.14 | 0.80 | 19% | 62% | 2.8e-138 |
| SFMI01 | Aristaeellaceae | -5.12 | 0.19 | 1.42 | 39% | 73% | 6.4e-141 |
| Coprococcus_A_121497 | Lachnospiraceae | -5.11 | 0.16 | 0.69 | 20% | 61% | 4.0e-119 |
| PeH17 | CAG-138 | -4.41 | 0.06 | 0.31 | 10% | 49% | 2.1e-115 |
| CAG-269 | CAG-508 | -4.08 | 0.39 | 0.92 | 47% | 76% | 3.0e-88 |
| CAG-302 | UBA660 | -3.53 | 0.05 | 0.25 | 8% | 40% | 3.4e-83 |
| Angelakisella | Ruminococcaceae | -3.27 | 0.02 | 0.15 | 16% | 45% | 1.4e-77 |
| Prevotella | Bacteroidaceae | -3.24 | 0.93 | 6.82 | 71% | 81% | 2.3e-74 |
| RUG13077 | CAG-272 | -3.17 | 0.02 | 0.10 | 24% | 55% | 5.0e-77 |
| Hominicoprocola | Oscillospiraceae | -3.16 | 0.60 | 0.86 | 58% | 81% | 8.8e-44 |
| UBA660 (unclassified genus) | UBA660 | -3.03 | 0.03 | 0.11 | 9% | 38% | 2.5e-72 |
| Avispirillum | CAG-272 | -3.01 | 0.01 | 0.05 | 12% | 43% | 4.7e-82 |
| Barnesiella_B | Barnesiellaceae | -2.94 | 0.66 | 0.72 | 45% | 72% | 5.3e-27 |
| CAG-177 | Acutalibacteraceae | -2.91 | 0.07 | 0.22 | 8% | 34% | 1.1e-60 |
| Paraprevotella | Bacteroidaceae | -2.89 | 0.39 | 0.70 | 15% | 39% | 2.6e-42 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Bacteroides_H | Bacteroidaceae | 17.74 | 15.90 | 11.33 | 100% | +1.03 | 9.0e-89 |
| Phocaeicola_A | Bacteroidaceae | 16.66 | 15.21 | 12.74 | 98% | +0.56 | 7.7e-37 |
| Faecalibacterium | Ruminococcaceae | 8.87 | 6.46 | 7.22 | 99% | +0.45 | 3.5e-10 |
| Alistipes_A_871400 | Rikenellaceae | 3.82 | 2.65 | 2.81 | 97% | +0.82 | 1.0e-23 |
| Agathobacter | Lachnospiraceae | 3.46 | 1.72 | 2.75 | 94% | +0.19 | 3.8e-05 |
| Parabacteroides_B | Tannerellaceae | 3.17 | 2.31 | 2.22 | 93% | +0.28 | 1.8e-28 |
| Blautia_A_141781 | Lachnospiraceae | 3.16 | 2.40 | 2.48 | 100% | +0.60 | 3.7e-30 |
| Akkermansia | Akkermansiaceae | 2.92 | 0.36 | 2.22 | 79% | +0.76 | 6.6e-06 |
| Gemmiger_A | Ruminococcaceae | 2.36 | 1.46 | 2.00 | 93% | -0.03 | 4.1e-04 |
| Lachnospira | Lachnospiraceae | 1.45 | 0.98 | 1.40 | 98% | +0.25 | 9.6e-02 |

## PG9 - Prevotella-Faecalibacterium type; markers UBA1259, QALR01 / Phocaeicola_A-poor

n = 335 (3.7 % of the cohort). UPF-neutral: OR Q4 vs Q1 0.56 (0.36-0.89), q_BH 0.052, CMH-protocol p 0.012, n 87.

### Top 15 enriched genera (97 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| UBA1259 | Borkfalkiaceae | +6.65 | 0.32 | 0.02 | 77% | 19% | 2.6e-180 |
| QALR01 | CAG-272 | +6.48 | 0.59 | 0.03 | 68% | 13% | 9.7e-189 |
| PeH17 | CAG-138 | +6.05 | 0.61 | 0.27 | 92% | 43% | 4.1e-80 |
| Angelakisella | Ruminococcaceae | +5.43 | 0.29 | 0.13 | 90% | 40% | 5.5e-72 |
| Prevotella | Bacteroidaceae | +5.39 | 19.72 | 5.64 | 97% | 79% | 3.1e-65 |
| CAG-273 | CAG-508 | +5.35 | 1.39 | 0.70 | 95% | 56% | 2.6e-52 |
| Onthocola_B | UBA660 | +5.33 | 0.26 | 0.05 | 62% | 15% | 5.3e-119 |
| Butyrivibrio_A | Lachnospiraceae | +5.23 | 1.07 | 0.20 | 56% | 17% | 2.6e-81 |
| Alloprevotella | Bacteroidaceae | +5.23 | 1.34 | 0.20 | 50% | 15% | 3.8e-76 |
| Paraprevotella | Bacteroidaceae | +5.13 | 1.11 | 0.65 | 76% | 34% | 8.7e-45 |
| CAG-313 | CAG-313 | +5.10 | 0.58 | 0.09 | 69% | 26% | 2.1e-77 |
| RUG13077 | CAG-272 | +5.10 | 0.36 | 0.08 | 92% | 50% | 6.6e-79 |
| UBA660 (unclassified genus) | UBA660 | +5.10 | 0.25 | 0.09 | 79% | 33% | 4.2e-73 |
| Avispirillum | CAG-272 | +5.06 | 0.13 | 0.04 | 88% | 38% | 1.1e-81 |
| CAG-177 | Acutalibacteraceae | +4.98 | 0.48 | 0.19 | 74% | 30% | 7.4e-61 |

### Top 15 depleted genera (60 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Phascolarctobacterium_A_40086 | Acidaminococcaceae | -3.80 | 0.07 | 0.61 | 35% | 60% | 1.9e-31 |
| UMGS1071 | Acutalibacteraceae | -3.52 | 0.01 | 0.07 | 28% | 62% | 2.3e-41 |
| Thomasclavelia | Coprobacillaceae | -3.33 | 0.01 | 0.07 | 19% | 53% | 7.6e-37 |
| Ruthenibacterium | Ruminococcaceae | -3.19 | 0.03 | 0.15 | 44% | 71% | 2.5e-38 |
| Holdemania | Erysipelotrichaceae | -2.96 | 0.00 | 0.03 | 17% | 50% | 1.1e-34 |
| Odoribacter | Marinifilaceae | -2.77 | 0.01 | 0.09 | 13% | 39% | 9.3e-23 |
| Anaerotignum | Anaerotignaceae | -2.59 | 0.01 | 0.09 | 15% | 39% | 1.1e-20 |
| Faecalibacillus | Coprobacillaceae | -2.45 | 0.13 | 0.54 | 78% | 88% | 1.2e-44 |
| Merdimmobilis | Ruminococcaceae | -2.38 | 0.01 | 0.04 | 32% | 56% | 1.6e-22 |
| Ruminococcus_B | Lachnospiraceae | -2.33 | 0.01 | 0.11 | 7% | 32% | 5.3e-21 |
| Eisenbergiella | Lachnospiraceae | -2.10 | 0.08 | 0.26 | 71% | 81% | 8.9e-28 |
| Anaeromassilibacillus | Acutalibacteraceae | -2.04 | 0.00 | 0.02 | 11% | 34% | 4.8e-19 |
| Bacteroides_H | Bacteroidaceae | -1.87 | 5.28 | 12.31 | 99% | 99% | 2.5e-53 |
| Intestinimonas | Oscillospiraceae | -1.87 | 0.01 | 0.05 | 30% | 47% | 2.7e-14 |
| Negativibacillus | Ruminococcaceae | -1.79 | 0.03 | 0.08 | 36% | 52% | 5.8e-12 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Prevotella | Bacteroidaceae | 19.72 | 12.78 | 5.64 | 97% | +5.39 | 3.1e-65 |
| Faecalibacterium | Ruminococcaceae | 5.67 | 4.53 | 7.47 | 100% | +0.05 | 2.8e-04 |
| Phocaeicola_A | Bacteroidaceae | 5.66 | 2.98 | 13.46 | 100% | -1.69 | 1.3e-51 |
| Bacteroides_H | Bacteroidaceae | 5.28 | 2.92 | 12.31 | 99% | -1.87 | 2.5e-53 |
| Alistipes_A_871400 | Rikenellaceae | 2.28 | 0.95 | 2.95 | 95% | -1.11 | 1.8e-11 |
| Vescimonas | Oscillospiraceae | 1.72 | 0.93 | 1.19 | 100% | +2.35 | 1.1e-17 |
| Agathobacter | Lachnospiraceae | 1.68 | 0.81 | 2.87 | 99% | -0.05 | 3.6e-05 |
| Faecousia | Oscillospiraceae | 1.54 | 1.02 | 0.90 | 100% | +2.65 | 2.0e-33 |
| CAG-273 | CAG-508 | 1.39 | 0.69 | 0.70 | 95% | +5.35 | 2.6e-52 |
| Alloprevotella | Bacteroidaceae | 1.34 | 0.00 | 0.20 | 50% | +5.23 | 3.8e-76 |

## PG10 - Akkermansia-Bacteroides_H type; markers Limiplasma, Hungatella_A / Faecalibacterium-poor

n = 175 (1.9 % of the cohort). UPF-neutral: OR Q4 vs Q1 1.53 (0.62-3.76), q_BH 0.46, CMH-protocol p 0.49, n 20.

### Top 15 enriched genera (64 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Limiplasma | Aristaeellaceae | +6.64 | 0.46 | 0.05 | 94% | 43% | 3.6e-78 |
| Akkermansia | Akkermansiaceae | +6.37 | 19.09 | 1.97 | 94% | 75% | 2.1e-60 |
| Hungatella_A | Lachnospiraceae | +6.11 | 0.50 | 0.03 | 72% | 21% | 2.0e-76 |
| Ruthenibacterium | Ruminococcaceae | +6.03 | 1.39 | 0.12 | 99% | 70% | 1.0e-80 |
| Intestinimonas | Oscillospiraceae | +5.85 | 0.32 | 0.04 | 91% | 46% | 6.0e-66 |
| Clostridium_AQ | Erysipelotrichaceae | +4.76 | 0.20 | 0.01 | 58% | 15% | 1.6e-68 |
| PeH17 | CAG-138 | +4.66 | 1.40 | 0.26 | 73% | 44% | 9.5e-29 |
| CAG-138 (unclassified genus) | CAG-138 | +4.55 | 0.34 | 0.08 | 65% | 26% | 1.5e-36 |
| Dielma | Erysipelotrichaceae | +4.30 | 0.17 | 0.01 | 54% | 15% | 7.1e-56 |
| Fimivivens | Ruminococcaceae | +3.92 | 0.05 | 0.01 | 58% | 17% | 8.3e-52 |
| Massilistercora | Lachnospiraceae | +3.88 | 0.12 | 0.01 | 49% | 12% | 2.5e-54 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | +3.36 | 0.16 | 0.06 | 81% | 52% | 8.9e-22 |
| CAG-1024 | CAG-138 | +3.36 | 0.02 | 0.00 | 51% | 12% | 1.1e-55 |
| UMGS1071 | Acutalibacteraceae | +3.36 | 0.24 | 0.06 | 83% | 60% | 1.9e-29 |
| Otoolea_134252 | Lachnospiraceae | +3.23 | 0.06 | 0.01 | 50% | 17% | 1.7e-33 |

### Top 15 depleted genera (68 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Brotaphodocola | Lachnospiraceae | -6.17 | 0.01 | 0.15 | 23% | 80% | 3.8e-55 |
| Agathobacter | Lachnospiraceae | -5.45 | 0.27 | 2.88 | 74% | 95% | 2.8e-59 |
| Clostridium_R | Lachnospiraceae | -5.22 | 0.02 | 0.16 | 30% | 76% | 5.4e-41 |
| Hominilimicola | UBA1381 | -4.77 | 0.03 | 0.22 | 48% | 85% | 4.8e-44 |
| UBA3402 | Lachnospiraceae | -4.47 | 0.03 | 0.06 | 14% | 61% | 8.6e-32 |
| Butyribacter | Lachnospiraceae | -4.45 | 0.01 | 0.14 | 24% | 65% | 4.3e-29 |
| Agathobaculum | Butyricicoccaceae | -4.17 | 0.04 | 0.22 | 57% | 87% | 1.4e-41 |
| Alitiscatomonas | Lachnospiraceae | -4.14 | 0.04 | 0.24 | 58% | 86% | 4.6e-43 |
| Acetatifactor | Lachnospiraceae | -4.04 | 0.17 | 0.85 | 64% | 86% | 1.6e-31 |
| Porcincola | Lachnospiraceae | -4.02 | 0.02 | 0.13 | 38% | 72% | 8.0e-29 |
| Fusicatenibacter | Lachnospiraceae | -3.85 | 0.14 | 0.66 | 75% | 94% | 3.7e-44 |
| Eubacterium_F | Lachnospiraceae | -3.61 | 0.04 | 0.23 | 49% | 73% | 3.5e-26 |
| Eubacterium_G | Lachnospiraceae | -3.54 | 0.05 | 0.15 | 47% | 78% | 2.7e-23 |
| Lachnospira | Lachnospiraceae | -3.52 | 0.28 | 1.43 | 86% | 96% | 8.4e-51 |
| Oliverpabstia | Lachnospiraceae | -3.40 | 0.02 | 0.11 | 40% | 70% | 2.6e-22 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Akkermansia | Akkermansiaceae | 19.09 | 14.72 | 1.97 | 94% | +6.37 | 2.1e-60 |
| Bacteroides_H | Bacteroidaceae | 15.34 | 13.03 | 11.99 | 100% | +0.67 | 1.3e-05 |
| Phocaeicola_A | Bacteroidaceae | 12.55 | 10.56 | 13.19 | 99% | +0.38 | 5.0e-01 |
| Parabacteroides_B | Tannerellaceae | 3.81 | 2.67 | 2.30 | 99% | +1.19 | 3.1e-10 |
| Alistipes_A_871400 | Rikenellaceae | 3.28 | 1.82 | 2.91 | 99% | +0.69 | 2.6e-01 |
| Vescimonas | Oscillospiraceae | 2.00 | 1.43 | 1.20 | 96% | +2.12 | 1.1e-13 |
| Faecousia | Oscillospiraceae | 1.92 | 1.45 | 0.91 | 99% | +3.05 | 6.4e-33 |
| Mediterraneibacter_A_155507 | Lachnospiraceae | 1.72 | 0.68 | 0.60 | 97% | +1.33 | 3.6e-10 |
| Faecalimonas | Lachnospiraceae | 1.56 | 0.00 | 0.07 | 39% | +2.81 | 3.0e-10 |
| Faecalibacterium | Ruminococcaceae | 1.56 | 0.89 | 7.52 | 98% | -2.72 | 1.6e-57 |

## PG11 - Veillonella_A-Rothia type; markers Pauljensenia, Haemophilus_D / Phocaeicola_A-poor

n = 26 (0.3 % of the cohort). UPF-neutral: OR Q4 vs Q1 3.04 (0.32-29.30), q_BH 0.46, CMH-protocol p 0.61, n 4.

### Top 15 enriched genera (15 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Rothia | Micrococcaceae | +14.69 | 12.90 | 0.00 | 96% | 11% | 2.2e-53 |
| Veillonella_A | Veillonellaceae | +12.50 | 13.72 | 0.06 | 100% | 42% | 6.8e-22 |
| Pauljensenia | Actinomycetaceae | +11.61 | 1.94 | 0.01 | 96% | 18% | 1.7e-35 |
| Haemophilus_D | Pasteurellaceae | +10.42 | 9.32 | 0.16 | 100% | 51% | 3.3e-18 |
| Fusobacterium_C | Fusobacteriaceae | +10.13 | 2.79 | 0.01 | 85% | 11% | 6.6e-39 |
| Oribacterium | Lachnospiraceae | +9.89 | 1.14 | 0.01 | 88% | 18% | 2.1e-28 |
| Streptococcus | Streptococcaceae | +9.03 | 12.25 | 0.19 | 100% | 73% | 2.6e-18 |
| Acetitomaculum | Lachnospiraceae | +7.41 | 0.39 | 0.00 | 73% | 11% | 2.1e-28 |
| Alloprevotella | Bacteroidaceae | +6.75 | 0.57 | 0.24 | 73% | 16% | 2.1e-15 |
| Porphyromonas_A | Porphyromonadaceae | +6.13 | 0.55 | 0.10 | 81% | 32% | 2.6e-10 |
| CAG-793 | CAG-508 | +4.92 | 0.11 | 0.03 | 62% | 10% | 2.7e-17 |
| Prevotella | Bacteroidaceae | +3.85 | 11.29 | 6.14 | 88% | 80% | 2.6e-04 |
| Corynebacterium | Mycobacteriaceae | +3.23 | 0.53 | 0.33 | 77% | 38% | 1.9e-03 |
| Catonella | Lachnospiraceae | +3.17 | 0.06 | 0.01 | 65% | 35% | 6.1e-05 |
| UMGS1994 | CAG-508 | +2.09 | 0.04 | 0.05 | 35% | 11% | 5.3e-04 |

### Top 15 depleted genera (153 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Faecalibacterium | Ruminococcaceae | -14.12 | 0.01 | 7.42 | 15% | 99% | 9.2e-18 |
| Bacteroides_H | Bacteroidaceae | -13.61 | 0.02 | 12.09 | 31% | 100% | 5.3e-18 |
| Phocaeicola_A | Bacteroidaceae | -13.22 | 0.02 | 13.22 | 35% | 99% | 1.6e-17 |
| Blautia_A_141781 | Lachnospiraceae | -13.08 | 0.02 | 2.57 | 12% | 100% | 6.3e-18 |
| Alistipes_A_871400 | Rikenellaceae | -12.83 | 0.01 | 2.93 | 8% | 96% | 1.1e-16 |
| Parabacteroides_B | Tannerellaceae | -12.45 | 0.01 | 2.33 | 8% | 96% | 1.5e-16 |
| Gemmiger_A | Ruminococcaceae | -12.20 | 0.02 | 2.05 | 8% | 95% | 3.9e-16 |
| Agathobacter | Lachnospiraceae | -12.05 | 0.00 | 2.83 | 12% | 95% | 2.9e-16 |
| Lachnospira | Lachnospiraceae | -11.88 | 0.00 | 1.41 | 8% | 96% | 8.1e-17 |
| Dorea_A | Lachnospiraceae | -10.88 | 0.01 | 0.57 | 8% | 97% | 8.3e-17 |
| Anaerobutyricum | Lachnospiraceae | -10.77 | 0.00 | 0.43 | 0% | 95% | 1.7e-16 |
| Fusicatenibacter | Lachnospiraceae | -10.67 | 0.00 | 0.65 | 4% | 94% | 1.0e-15 |
| Dysosmobacter | Oscillospiraceae | -10.62 | 0.00 | 0.44 | 0% | 92% | 1.4e-15 |
| Faecousia | Oscillospiraceae | -10.51 | 0.00 | 0.93 | 4% | 88% | 2.5e-14 |
| Roseburia_A | Lachnospiraceae | -10.32 | 0.00 | 0.85 | 4% | 89% | 1.3e-14 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Veillonella_A | Veillonellaceae | 13.72 | 12.53 | 0.06 | 100% | +12.50 | 6.8e-22 |
| Rothia | Micrococcaceae | 12.90 | 6.70 | 0.00 | 96% | +14.69 | 2.2e-53 |
| Streptococcus | Streptococcaceae | 12.25 | 8.45 | 0.19 | 100% | +9.03 | 2.6e-18 |
| Prevotella | Bacteroidaceae | 11.29 | 9.80 | 6.14 | 88% | +3.85 | 2.6e-04 |
| Haemophilus_D | Pasteurellaceae | 9.32 | 5.92 | 0.16 | 100% | +10.42 | 3.3e-18 |
| Stenotrophomonas_A | Xanthomonadaceae | 2.92 | 0.00 | 0.47 | 8% | +0.14 | 7.6e-01 |
| Fusobacterium_C | Fusobacteriaceae | 2.79 | 0.42 | 0.01 | 85% | +10.13 | 6.6e-39 |
| Pauljensenia | Actinomycetaceae | 1.94 | 1.08 | 0.01 | 96% | +11.61 | 1.7e-35 |
| Oribacterium | Lachnospiraceae | 1.14 | 0.65 | 0.01 | 88% | +9.89 | 2.1e-28 |
| Staphylococcus | Staphylococcaceae | 0.60 | 0.00 | 0.08 | 35% | +1.01 | 2.8e-01 |
