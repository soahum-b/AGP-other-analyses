# Bugs list - phenograph (noabx cohort, n = 12,238 samples)

Per component: in-vs-out Mann-Whitney U on ppm, BH across all 272 genera x 10 components; discriminating = q < 0.01 and |log2FC| >= 1 (log2FC of the geometric mean of ppm + 1). 'mean % in/out' = mean relative abundance (% of reads) inside / outside the component; prev. = fraction of samples with the genus. UPF line: step 29, Q4 vs Q1 of UPF % energy (quartiles within FFQ protocol); direction given only when q_BH < 0.05 and CMH-on-protocol p < 0.05.

## Overview

| component | n | % of cohort | composition label | UPF % energy | n enriched / depleted | top 8 enriched, q < 0.01 (log2FC) |
|---|---|---|---|---|---|---|
| PG1 | 741 | 6.1 | Prevotella-Blautia_A_141781 type; markers Porphyromonas_A, Peptoniphilus_A | neutral (OR 0.97, q 0.91) | 80 / 6 | Porphyromonas_A (+3.64); Peptoniphilus_A (+3.51); Anaerococcus (+3.46); Finegoldia (+3.34); Corynebacterium (+3.29); Fenollaria (+3.21); Anaerotignum (+3.15); Ezakiella (+3.04) |
| PG2 | 1,674 | 13.7 | Bacteroides_H-Phocaeicola_A type; markers Anaerotruncus, UBA5905 / Prevotella-poor / Oscillospirales-rich | neutral (OR 1.17, q 0.47) | 54 / 30 | Anaerotruncus (+2.82); UBA5905 (+2.79); Negativibacillus (+2.67); Anaerovoracaceae (unclassified genus) (+2.62); Ruthenibacterium (+2.56); Christensenellaceae (unclassified genus) (+2.54); Anaeromassilibacillus (+2.52); Intestinimonas (+2.41) |
| PG3 | 1,089 | 8.9 | Acinetobacter-Stenotrophomonas_A type; markers Enterococcus_H, Pseudomonas_E / Phocaeicola_A-poor | neutral (OR 1.13, q 0.69) | 7 / 182 | Stenotrophomonas_A (+3.46); Enterococcus_H (+3.07); Acinetobacter (+2.98); Pseudomonas_E (+2.56); Pradoshia (+2.47); Escherichia (+1.99); Klebsiella (+1.49); Bifidobacterium (+0.41) |
| PG4 | 2,078 | 17.0 | Prevotella-Faecalibacterium type; markers Coprococcus_A_121497, CAG-273 / Akkermansia-poor | neutral (OR 0.76, q 0.073) | 38 / 62 | Prevotella (+4.38); Coprococcus_A_121497 (+4.11); CAG-273 (+3.40); Paraprevotella (+3.40); Hominicoprocola (+2.97); CAG-269 (+2.80); SFMI01 (+2.57); Ruminococcus_C_58660 (+2.52) |
| PG5 | 3,243 | 26.5 | Faecalibacterium-Prevotella type; markers PeH17, RUG13077 | depleted (OR 0.65, q 0.0015) | 180 / 2 | PeH17 (+6.87); RUG13077 (+6.34); SFMI01 (+6.29); CAG-273 (+5.98); Avispirillum (+5.74); Aristaeellaceae (unclassified genus) (+5.60); Angelakisella (+5.52); SFLA01 (+5.47) |
| PG6 | 2,559 | 20.9 | Phocaeicola_A-Bacteroides_H type; markers Ruminococcus_B, Enterocloster / Prevotella-poor / Lachnospirales-rich | enriched (OR 1.54, q 0.0015) | 13 / 147 | Ruminococcus_B (+3.15); Enterocloster (+1.80); Blautia_A_141780 (+1.78); Otoolea_134252 (+1.58); Lawsonibacter (+1.53); Thomasclavelia (+1.36); Anaerotignum (+1.33); Otoolea_135853 (+1.28) |
| PG7 | 557 | 4.6 | Faecalibacterium-Prevotella type; markers Peptoniphilus_A, Anaerococcus / Alistipes_A_871400-poor / Tissierellales-rich | neutral (OR 1.38, q 0.44) | 47 / 97 | Peptoniphilus_A (+9.08); Anaerococcus (+8.84); Finegoldia (+8.62); Porphyromonas_A (+8.02); Fenollaria (+7.74); Aedoeadaptatus (+6.88); Corynebacterium (+6.77); Ezakiella (+6.63) |
| PG8 | 227 | 1.9 | Akkermansia-Bacteroides_H type; markers Limiplasma, Intestinimonas / Faecalibacterium-poor | neutral (OR 2.06, q 0.17) | 59 / 64 | Limiplasma (+6.54); Akkermansia (+6.11); Intestinimonas (+5.84); Hungatella_A (+5.67); Ruthenibacterium (+5.59); PeH17 (+5.54); CAG-138 (unclassified genus) (+5.01); Clostridium_AQ (+4.26) |
| PG9 | 35 | 0.3 | Veillonella_A-Prevotella type; markers Rothia, Pauljensenia / Phocaeicola_A-poor | neutral (OR 2.04, q 0.64) | 14 / 175 | Rothia (+14.96); Veillonella_A (+12.50); Pauljensenia (+11.47); Fusobacterium_C (+11.13); Haemophilus_D (+10.68); Oribacterium (+9.82); Streptococcus (+8.72); Alloprevotella (+8.22) |
| PG10 | 35 | 0.3 | Akkermansia-Phocaeicola_A type; markers Lactobacillus, UBA3282 / Faecalibacterium-poor | neutral (OR 1.53, q 0.76) | 75 / 5 | Lactobacillus (+12.46); UBA3282 (+12.45); Lepagella (+12.32); Muribaculaceae (unclassified genus) (+11.82); Duncaniella (+10.22); Lactococcus_A (+9.67); Fimenecus (+9.08); UMGS1994 (+8.66) |

## PG1 - Prevotella-Blautia_A_141781 type; markers Porphyromonas_A, Peptoniphilus_A

n = 741 (6.1 % of the cohort). UPF-neutral: OR Q4 vs Q1 0.97 (0.61-1.53), q_BH 0.91, CMH-protocol p 0.99, n 76.

### Top 15 enriched genera (80 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Porphyromonas_A | Porphyromonadaceae | +3.64 | 0.24 | 0.09 | 68% | 30% | 2.8e-99 |
| Peptoniphilus_A | Peptoniphilaceae | +3.51 | 0.15 | 0.06 | 61% | 23% | 7.3e-117 |
| Anaerococcus | Peptoniphilaceae | +3.46 | 0.13 | 0.06 | 60% | 22% | 3.7e-116 |
| Finegoldia | Peptoniphilaceae | +3.34 | 0.18 | 0.07 | 58% | 23% | 3.5e-103 |
| Corynebacterium | Mycobacteriaceae | +3.29 | 0.71 | 0.31 | 67% | 35% | 1.1e-63 |
| Fenollaria | Peptoniphilaceae | +3.21 | 0.47 | 0.17 | 65% | 35% | 2.8e-66 |
| Anaerotignum | Anaerotignaceae | +3.15 | 0.15 | 0.09 | 69% | 36% | 1.1e-63 |
| Ezakiella | Peptoniphilaceae | +3.04 | 0.15 | 0.04 | 53% | 21% | 3.5e-94 |
| Odoribacter | Marinifilaceae | +2.44 | 0.16 | 0.08 | 60% | 36% | 1.5e-37 |
| Porcipelethomonas | Ruminococcaceae | +2.44 | 0.24 | 0.13 | 52% | 26% | 1.4e-44 |
| Evtepia | Oscillospiraceae | +2.33 | 0.07 | 0.04 | 82% | 58% | 6.0e-43 |
| Thomasclavelia | Coprobacillaceae | +2.28 | 0.13 | 0.07 | 73% | 50% | 3.2e-36 |
| Ruminococcus_B | Lachnospiraceae | +2.09 | 0.19 | 0.11 | 54% | 31% | 8.1e-34 |
| Ruthenibacterium | Ruminococcaceae | +2.06 | 0.22 | 0.14 | 89% | 69% | 7.3e-31 |
| Butyricimonas | Marinifilaceae | +2.06 | 0.11 | 0.06 | 51% | 28% | 1.0e-32 |

### Top 15 depleted genera (6 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Coprococcus_A_121497 | Lachnospiraceae | -1.63 | 0.23 | 0.61 | 48% | 54% | 2.8e-15 |
| UBA737 | Acutalibacteraceae | -1.34 | 0.02 | 0.05 | 28% | 37% | 3.0e-12 |
| Avispirillum | CAG-272 | -1.24 | 0.01 | 0.05 | 31% | 38% | 3.5e-11 |
| SFLA01 | CAG-382 | -1.20 | 0.02 | 0.04 | 28% | 36% | 1.3e-10 |
| RUG13077 | CAG-272 | -1.20 | 0.03 | 0.09 | 45% | 50% | 3.3e-11 |
| UBA660 (unclassified genus) | UBA660 | -1.17 | 0.06 | 0.09 | 25% | 33% | 1.4e-08 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 12.94 | 10.55 | 13.40 | 100% | +0.28 | 8.1e-01 |
| Bacteroides_H | Bacteroidaceae | 12.78 | 10.10 | 12.42 | 100% | +0.27 | 2.4e-02 |
| Faecalibacterium | Ruminococcaceae | 7.36 | 5.33 | 7.30 | 100% | +0.19 | 6.5e-01 |
| Prevotella | Bacteroidaceae | 4.01 | 0.41 | 6.25 | 92% | +1.60 | 1.5e-10 |
| Blautia_A_141781 | Lachnospiraceae | 3.62 | 2.53 | 2.52 | 100% | +0.62 | 2.3e-22 |
| Alistipes_A_871400 | Rikenellaceae | 2.98 | 1.93 | 2.91 | 99% | +0.63 | 3.1e-02 |
| Parabacteroides_B | Tannerellaceae | 2.81 | 1.95 | 2.34 | 99% | +0.84 | 9.1e-10 |
| Agathobacter | Lachnospiraceae | 2.72 | 1.09 | 2.81 | 96% | -0.01 | 1.1e-01 |
| Akkermansia | Akkermansiaceae | 2.56 | 0.24 | 2.20 | 86% | +1.29 | 6.5e-05 |
| Gemmiger_A | Ruminococcaceae | 2.31 | 1.33 | 2.01 | 96% | +0.33 | 4.1e-02 |

## PG2 - Bacteroides_H-Phocaeicola_A type; markers Anaerotruncus, UBA5905 / Prevotella-poor / Oscillospirales-rich

n = 1,674 (13.7 % of the cohort). UPF-neutral: OR Q4 vs Q1 1.17 (0.88-1.55), q_BH 0.47, CMH-protocol p 0.32, n 221.

### Top 15 enriched genera (54 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Anaerotruncus | Ruminococcaceae | +2.82 | 0.07 | 0.04 | 84% | 55% | 1.4e-128 |
| UBA5905 | Acutalibacteraceae | +2.79 | 0.11 | 0.06 | 85% | 57% | 5.0e-107 |
| Negativibacillus | Ruminococcaceae | +2.67 | 0.16 | 0.07 | 73% | 49% | 1.2e-95 |
| Anaerovoracaceae (unclassified genus) | Anaerovoracaceae | +2.62 | 0.16 | 0.08 | 91% | 66% | 1.2e-94 |
| Ruthenibacterium | Ruminococcaceae | +2.56 | 0.19 | 0.14 | 90% | 67% | 1.6e-107 |
| Christensenellaceae (unclassified genus) | Christensenellaceae | +2.54 | 0.05 | 0.03 | 77% | 49% | 9.1e-100 |
| Anaeromassilibacillus | Acutalibacteraceae | +2.52 | 0.04 | 0.02 | 57% | 30% | 3.8e-121 |
| Intestinimonas | Oscillospiraceae | +2.41 | 0.08 | 0.04 | 67% | 42% | 1.2e-89 |
| Enterenecus | Oscillospiraceae | +2.33 | 0.05 | 0.03 | 65% | 40% | 1.9e-91 |
| Eisenbergiella | Lachnospiraceae | +2.25 | 0.42 | 0.23 | 93% | 78% | 6.0e-97 |
| Holdemania | Erysipelotrichaceae | +2.24 | 0.04 | 0.02 | 70% | 46% | 6.1e-89 |
| UMGS1071 | Acutalibacteraceae | +2.23 | 0.10 | 0.06 | 79% | 58% | 1.4e-79 |
| Clostridium_A | Acutalibacteraceae | +2.09 | 0.06 | 0.03 | 57% | 35% | 3.7e-77 |
| Acutalibacteraceae (unclassified genus) | Acutalibacteraceae | +2.09 | 0.23 | 0.09 | 76% | 57% | 7.4e-60 |
| Monoglobus | Monoglobaceae | +2.07 | 0.08 | 0.03 | 47% | 27% | 8.0e-73 |

### Top 15 depleted genera (30 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Prevotella | Bacteroidaceae | -3.19 | 1.28 | 6.88 | 70% | 81% | 1.1e-108 |
| Paraprevotella | Bacteroidaceae | -2.94 | 0.28 | 0.72 | 15% | 38% | 1.7e-70 |
| CAG-273 | CAG-508 | -2.27 | 0.33 | 0.75 | 40% | 57% | 8.9e-43 |
| PeH17 | CAG-138 | -2.17 | 0.15 | 0.29 | 26% | 45% | 3.8e-47 |
| Holdemanella | Erysipelotrichaceae | -2.08 | 0.10 | 0.21 | 13% | 32% | 6.7e-51 |
| CAG-302 | UBA660 | -1.98 | 0.14 | 0.23 | 18% | 37% | 2.1e-44 |
| UBA660 (unclassified genus) | UBA660 | -1.80 | 0.04 | 0.10 | 18% | 35% | 1.6e-43 |
| Angelakisella | Ruminococcaceae | -1.79 | 0.06 | 0.13 | 27% | 42% | 5.9e-39 |
| CAG-177 | Acutalibacteraceae | -1.71 | 0.13 | 0.22 | 17% | 33% | 2.0e-34 |
| SFEL01 | CAG-138 | -1.67 | 0.02 | 0.10 | 6% | 22% | 8.1e-53 |
| Onthocola_B | UBA660 | -1.56 | 0.01 | 0.06 | 2% | 17% | 5.5e-56 |
| CAG-138 (unclassified genus) | CAG-138 | -1.44 | 0.04 | 0.09 | 13% | 27% | 2.1e-35 |
| Sutterella | Burkholderiaceae_A | -1.42 | 0.15 | 0.26 | 32% | 44% | 7.5e-21 |
| Phascolarctobacterium_A_39470 | Acidaminococcaceae | -1.39 | 0.03 | 0.12 | 5% | 17% | 3.0e-39 |
| QALR01 | CAG-272 | -1.36 | 0.00 | 0.06 | 2% | 16% | 2.6e-51 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Bacteroides_H | Bacteroidaceae | 14.60 | 12.72 | 12.10 | 100% | +0.71 | 8.5e-48 |
| Phocaeicola_A | Bacteroidaceae | 14.52 | 13.20 | 13.19 | 98% | +0.41 | 4.1e-19 |
| Faecalibacterium | Ruminococcaceae | 9.43 | 7.49 | 6.96 | 100% | +0.85 | 1.5e-50 |
| Agathobacter | Lachnospiraceae | 3.74 | 2.05 | 2.66 | 96% | +0.93 | 4.3e-33 |
| Alistipes_A_871400 | Rikenellaceae | 3.69 | 2.60 | 2.79 | 99% | +1.16 | 1.4e-45 |
| Blautia_A_141781 | Lachnospiraceae | 2.98 | 2.34 | 2.53 | 100% | +0.60 | 7.9e-42 |
| Gemmiger_A | Ruminococcaceae | 2.79 | 1.92 | 1.91 | 96% | +1.00 | 1.9e-61 |
| Parabacteroides_B | Tannerellaceae | 2.52 | 1.80 | 2.35 | 95% | +0.21 | 7.0e-08 |
| Akkermansia | Akkermansiaceae | 2.52 | 0.45 | 2.17 | 83% | +1.59 | 8.2e-25 |
| Lachnospira | Lachnospiraceae | 1.71 | 1.20 | 1.33 | 99% | +0.99 | 1.6e-35 |

## PG3 - Acinetobacter-Stenotrophomonas_A type; markers Enterococcus_H, Pseudomonas_E / Phocaeicola_A-poor

n = 1,089 (8.9 % of the cohort). UPF-neutral: OR Q4 vs Q1 1.13 (0.76-1.66), q_BH 0.69, CMH-protocol p 0.63, n 109.

### Top 15 enriched genera (7 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Stenotrophomonas_A | Xanthomonadaceae | +3.46 | 4.28 | 0.08 | 28% | 8% | 1.7e-113 |
| Enterococcus_H | Enterococcaceae | +3.07 | 0.94 | 0.13 | 55% | 34% | 1.5e-71 |
| Acinetobacter | Moraxellaceae | +2.98 | 4.80 | 0.16 | 32% | 16% | 2.6e-56 |
| Pseudomonas_E | Pseudomonadaceae | +2.56 | 1.71 | 0.09 | 32% | 16% | 8.9e-56 |
| Pradoshia | EAG3 | +2.47 | 0.88 | 0.14 | 35% | 18% | 6.7e-50 |
| Escherichia | Enterobacteriaceae_A | +1.99 | 2.34 | 0.33 | 51% | 38% | 1.1e-30 |
| Klebsiella | Enterobacteriaceae_A | +1.49 | 0.31 | 0.07 | 29% | 15% | 1.3e-38 |

### Top 15 depleted genera (182 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Acetatifactor | Lachnospiraceae | -6.86 | 0.10 | 0.88 | 37% | 89% | 2.8e-301 |
| Dysosmobacter | Oscillospiraceae | -6.66 | 0.10 | 0.47 | 44% | 96% | 0.0e+00 |
| Porcincola | Lachnospiraceae | -6.34 | 0.01 | 0.13 | 13% | 76% | 1.6e-295 |
| Alitiscatomonas | Lachnospiraceae | -6.30 | 0.06 | 0.25 | 34% | 90% | 1.3e-283 |
| Oscillospiraceae (unclassified genus) | Oscillospiraceae | -5.79 | 0.03 | 0.13 | 26% | 83% | 1.1e-247 |
| Roseburia_A | Lachnospiraceae | -5.69 | 0.18 | 0.93 | 51% | 92% | 2.3e-234 |
| Lawsonibacter | Oscillospiraceae | -5.37 | 0.13 | 0.33 | 48% | 94% | 5.8e-208 |
| Anaerovoracaceae (unclassified genus) | Anaerovoracaceae | -5.23 | 0.03 | 0.10 | 20% | 75% | 2.3e-203 |
| Coprococcus_A_187866 | Lachnospiraceae | -5.16 | 0.04 | 0.15 | 35% | 85% | 2.2e-204 |
| Faecousia | Oscillospiraceae | -5.08 | 0.23 | 0.95 | 55% | 90% | 1.7e-200 |
| Brotaphodocola | Lachnospiraceae | -4.97 | 0.06 | 0.16 | 34% | 82% | 1.2e-177 |
| Hominicoprocola | Oscillospiraceae | -4.93 | 0.19 | 0.86 | 47% | 80% | 2.8e-180 |
| Butyribacter | Lachnospiraceae | -4.83 | 0.02 | 0.14 | 19% | 67% | 1.1e-174 |
| Eubacterium_F | Lachnospiraceae | -4.78 | 0.07 | 0.23 | 31% | 74% | 9.9e-150 |
| Eisenbergiella | Lachnospiraceae | -4.74 | 0.10 | 0.27 | 40% | 84% | 1.8e-154 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Bacteroides_H | Bacteroidaceae | 10.83 | 5.76 | 12.60 | 98% | -1.15 | 1.2e-30 |
| Phocaeicola_A | Bacteroidaceae | 9.81 | 4.15 | 13.72 | 96% | -1.73 | 1.5e-66 |
| Acinetobacter | Moraxellaceae | 4.80 | 0.00 | 0.16 | 32% | +2.98 | 2.6e-56 |
| Stenotrophomonas_A | Xanthomonadaceae | 4.28 | 0.00 | 0.08 | 28% | +3.46 | 1.7e-113 |
| Faecalibacterium | Ruminococcaceae | 3.00 | 1.37 | 7.72 | 91% | -2.94 | 1.2e-200 |
| Blautia_A_141781 | Lachnospiraceae | 2.68 | 1.19 | 2.58 | 96% | -1.18 | 2.1e-33 |
| Bifidobacterium | Bifidobacteriaceae | 2.64 | 0.31 | 0.86 | 75% | +0.41 | 4.9e-09 |
| Escherichia | Enterobacteriaceae_A | 2.34 | 0.01 | 0.33 | 51% | +1.99 | 1.1e-30 |
| Prevotella | Bacteroidaceae | 2.27 | 0.03 | 6.49 | 57% | -3.76 | 4.2e-67 |
| Gemmiger_A | Ruminococcaceae | 2.26 | 0.74 | 2.01 | 87% | -1.40 | 3.1e-18 |

## PG4 - Prevotella-Faecalibacterium type; markers Coprococcus_A_121497, CAG-273 / Akkermansia-poor

n = 2,078 (17.0 % of the cohort). UPF-neutral: OR Q4 vs Q1 0.76 (0.60-0.96), q_BH 0.073, CMH-protocol p 0.024, n 373.

### Top 15 enriched genera (38 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Prevotella | Bacteroidaceae | +4.38 | 18.17 | 3.65 | 91% | 77% | 3.1e-228 |
| Coprococcus_A_121497 | Lachnospiraceae | +4.11 | 0.85 | 0.54 | 81% | 48% | 2.9e-143 |
| CAG-273 | CAG-508 | +3.40 | 1.04 | 0.62 | 77% | 50% | 5.9e-99 |
| Paraprevotella | Bacteroidaceae | +3.40 | 1.10 | 0.57 | 56% | 31% | 2.1e-107 |
| Hominicoprocola | Oscillospiraceae | +2.97 | 0.90 | 0.78 | 97% | 73% | 2.9e-40 |
| CAG-269 | CAG-508 | +2.80 | 1.11 | 0.77 | 87% | 67% | 1.9e-72 |
| SFMI01 | Aristaeellaceae | +2.57 | 1.39 | 1.13 | 84% | 63% | 7.4e-52 |
| Ruminococcus_C_58660 | Ruminococcaceae | +2.52 | 0.22 | 0.15 | 65% | 43% | 2.4e-73 |
| Wujia | Lachnospiraceae | +2.50 | 0.45 | 0.25 | 52% | 31% | 4.1e-78 |
| Holdemanella | Erysipelotrichaceae | +2.38 | 0.26 | 0.19 | 47% | 26% | 1.3e-74 |
| Alloprevotella | Bacteroidaceae | +2.08 | 0.73 | 0.13 | 26% | 14% | 3.8e-53 |
| Limivicinus | Oscillospiraceae | +2.04 | 0.52 | 0.51 | 91% | 71% | 1.3e-25 |
| Angelakisella | Ruminococcaceae | +1.96 | 0.17 | 0.11 | 54% | 37% | 2.7e-52 |
| Haemophilus_D | Pasteurellaceae | +1.91 | 0.29 | 0.17 | 63% | 48% | 6.5e-61 |
| Vescimonas | Oscillospiraceae | +1.85 | 1.20 | 1.15 | 98% | 83% | 6.5e-21 |

### Top 15 depleted genera (62 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Thomasclavelia | Coprobacillaceae | -3.42 | 0.01 | 0.08 | 22% | 57% | 5.6e-192 |
| Ruthenibacterium | Ruminococcaceae | -3.39 | 0.04 | 0.17 | 44% | 76% | 2.8e-190 |
| Holdemania | Erysipelotrichaceae | -2.90 | 0.01 | 0.03 | 21% | 54% | 1.2e-159 |
| Anaerotignum | Anaerotignaceae | -2.74 | 0.02 | 0.11 | 16% | 43% | 4.6e-115 |
| Ruminococcus_B | Lachnospiraceae | -2.73 | 0.01 | 0.14 | 9% | 37% | 3.2e-136 |
| Acutalibacteraceae (unclassified genus) | Acutalibacteraceae | -2.67 | 0.03 | 0.13 | 37% | 64% | 1.5e-114 |
| Intestinimonas | Oscillospiraceae | -2.64 | 0.01 | 0.06 | 22% | 50% | 8.0e-125 |
| UMGS1071 | Acutalibacteraceae | -2.63 | 0.03 | 0.07 | 39% | 65% | 2.7e-110 |
| Negativibacillus | Ruminococcaceae | -2.63 | 0.03 | 0.10 | 31% | 56% | 4.7e-108 |
| Evtepia | Oscillospiraceae | -2.32 | 0.02 | 0.05 | 39% | 63% | 7.1e-102 |
| Anaerotignaceae (unclassified genus) | Anaerotignaceae | -2.24 | 0.02 | 0.05 | 36% | 59% | 2.9e-95 |
| Enterenecus | Oscillospiraceae | -2.14 | 0.01 | 0.03 | 23% | 48% | 1.5e-87 |
| Anaeromassilibacillus | Acutalibacteraceae | -2.11 | 0.01 | 0.02 | 13% | 38% | 4.9e-100 |
| Odoribacter | Marinifilaceae | -2.03 | 0.04 | 0.09 | 22% | 40% | 1.5e-62 |
| Lawsonibacter | Oscillospiraceae | -2.01 | 0.11 | 0.35 | 83% | 91% | 6.0e-224 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Prevotella | Bacteroidaceae | 18.17 | 5.17 | 3.65 | 91% | +4.38 | 3.1e-228 |
| Phocaeicola_A | Bacteroidaceae | 10.72 | 7.66 | 13.92 | 100% | -0.37 | 1.6e-35 |
| Bacteroides_H | Bacteroidaceae | 8.99 | 5.92 | 13.14 | 100% | -0.81 | 1.8e-77 |
| Faecalibacterium | Ruminococcaceae | 6.36 | 4.60 | 7.49 | 100% | +0.26 | 1.9e-07 |
| Alistipes_A_871400 | Rikenellaceae | 2.81 | 1.64 | 2.93 | 97% | -0.04 | 3.2e-04 |
| Agathobacter | Lachnospiraceae | 2.45 | 1.14 | 2.88 | 98% | +0.46 | 3.7e-01 |
| Blautia_A_141781 | Lachnospiraceae | 1.84 | 1.32 | 2.74 | 100% | -0.45 | 1.2e-72 |
| Parabacteroides_B | Tannerellaceae | 1.76 | 1.13 | 2.49 | 98% | -0.09 | 1.4e-29 |
| Gemmiger_A | Ruminococcaceae | 1.53 | 0.95 | 2.13 | 100% | +0.40 | 2.9e-16 |
| SFMI01 | Aristaeellaceae | 1.39 | 0.28 | 1.13 | 84% | +2.57 | 7.4e-52 |

## PG5 - Faecalibacterium-Prevotella type; markers PeH17, RUG13077

n = 3,243 (26.5 % of the cohort). UPF-low (Q4 depleted): OR Q4 vs Q1 0.65 (0.52-0.82), q_BH 0.0015, CMH-protocol p 0.00022, n 416.

### Top 15 enriched genera (180 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| PeH17 | CAG-138 | +6.87 | 0.62 | 0.14 | 85% | 27% | 0.0e+00 |
| RUG13077 | CAG-272 | +6.34 | 0.20 | 0.04 | 93% | 34% | 0.0e+00 |
| SFMI01 | Aristaeellaceae | +6.29 | 2.43 | 0.72 | 96% | 56% | 0.0e+00 |
| CAG-273 | CAG-508 | +5.98 | 1.34 | 0.45 | 87% | 43% | 0.0e+00 |
| Avispirillum | CAG-272 | +5.74 | 0.11 | 0.02 | 80% | 22% | 0.0e+00 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | +5.60 | 0.14 | 0.04 | 90% | 36% | 0.0e+00 |
| Angelakisella | Ruminococcaceae | +5.52 | 0.29 | 0.06 | 76% | 27% | 0.0e+00 |
| SFLA01 | CAG-382 | +5.47 | 0.09 | 0.02 | 77% | 21% | 0.0e+00 |
| Limivicinus | Oscillospiraceae | +5.22 | 1.03 | 0.33 | 99% | 66% | 0.0e+00 |
| CAG-138 (unclassified genus) | CAG-138 | +5.09 | 0.22 | 0.04 | 62% | 12% | 0.0e+00 |
| CAG-302 | UBA660 | +5.03 | 0.43 | 0.14 | 67% | 23% | 0.0e+00 |
| CAG-508 (unclassified genus) | CAG-508 | +5.01 | 0.89 | 0.34 | 83% | 42% | 0.0e+00 |
| Coprococcus_A_121497 | Lachnospiraceae | +5.00 | 1.05 | 0.42 | 81% | 43% | 0.0e+00 |
| Ruminiclostridium_E | Ruminococcaceae | +4.96 | 1.09 | 0.43 | 92% | 54% | 0.0e+00 |
| UBA737 | Acutalibacteraceae | +4.88 | 0.12 | 0.03 | 72% | 23% | 0.0e+00 |

### Top 15 depleted genera (2 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | -2.04 | 0.04 | 0.15 | 20% | 37% | 2.2e-96 |
| Otoolea_134252 | Lachnospiraceae | -1.28 | 0.00 | 0.02 | 9% | 22% | 9.8e-69 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 9.63 | 8.07 | 14.72 | 100% | -0.01 | 1.0e-61 |
| Bacteroides_H | Bacteroidaceae | 8.47 | 6.93 | 13.87 | 100% | -0.30 | 2.3e-92 |
| Faecalibacterium | Ruminococcaceae | 8.16 | 6.77 | 6.99 | 100% | +0.97 | 6.6e-61 |
| Prevotella | Bacteroidaceae | 5.20 | 0.47 | 6.44 | 89% | +1.98 | 2.4e-52 |
| Alistipes_A_871400 | Rikenellaceae | 3.31 | 2.33 | 2.77 | 100% | +1.43 | 4.4e-65 |
| Agathobacter | Lachnospiraceae | 2.44 | 1.29 | 2.94 | 98% | +0.63 | 9.6e-02 |
| SFMI01 | Aristaeellaceae | 2.43 | 1.16 | 0.72 | 96% | +6.29 | 0.0e+00 |
| Akkermansia | Akkermansiaceae | 2.26 | 0.62 | 2.21 | 91% | +3.26 | 4.7e-140 |
| Blautia_A_141781 | Lachnospiraceae | 2.25 | 1.82 | 2.71 | 100% | +0.17 | 2.8e-01 |
| Vescimonas | Oscillospiraceae | 2.19 | 1.57 | 0.79 | 99% | +4.03 | 0.0e+00 |

## PG6 - Phocaeicola_A-Bacteroides_H type; markers Ruminococcus_B, Enterocloster / Prevotella-poor / Lachnospirales-rich

n = 2,559 (20.9 % of the cohort). UPF-high (Q4 enriched): OR Q4 vs Q1 1.54 (1.22-1.95), q_BH 0.0015, CMH-protocol p 0.00035, n 366.

### Top 15 enriched genera (13 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | +3.15 | 0.23 | 0.09 | 55% | 27% | 1.3e-202 |
| Enterocloster | Lachnospiraceae | +1.80 | 0.59 | 0.25 | 94% | 86% | 6.5e-162 |
| Blautia_A_141780 | Lachnospiraceae | +1.78 | 0.11 | 0.06 | 53% | 37% | 2.0e-62 |
| Otoolea_134252 | Lachnospiraceae | +1.58 | 0.03 | 0.01 | 32% | 15% | 2.8e-89 |
| Lawsonibacter | Oscillospiraceae | +1.53 | 0.52 | 0.25 | 95% | 89% | 2.9e-140 |
| Thomasclavelia | Coprobacillaceae | +1.36 | 0.10 | 0.06 | 60% | 49% | 8.6e-43 |
| Anaerotignum | Anaerotignaceae | +1.33 | 0.16 | 0.07 | 46% | 36% | 2.8e-34 |
| Otoolea_135853 | Lachnospiraceae | +1.28 | 0.05 | 0.01 | 27% | 14% | 6.2e-56 |
| Bacteroides_H | Bacteroidaceae | +1.20 | 19.69 | 10.52 | 100% | 99% | 1.5e-274 |
| Alitiscatomonas | Lachnospiraceae | +1.15 | 0.32 | 0.21 | 90% | 83% | 7.1e-55 |
| Faecalimonas | Lachnospiraceae | +1.14 | 0.14 | 0.09 | 32% | 23% | 2.6e-29 |
| Holdemania | Erysipelotrichaceae | +1.10 | 0.04 | 0.02 | 56% | 47% | 1.1e-41 |
| Eggerthella | Eggerthellaceae | +1.02 | 0.02 | 0.01 | 28% | 17% | 6.4e-41 |

### Top 15 depleted genera (147 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| SFMI01 | Aristaeellaceae | -6.79 | 0.16 | 1.44 | 26% | 77% | 0.0e+00 |
| CAG-273 | CAG-508 | -6.16 | 0.09 | 0.85 | 16% | 65% | 0.0e+00 |
| Limivicinus | Oscillospiraceae | -5.94 | 0.09 | 0.62 | 39% | 84% | 0.0e+00 |
| Coprococcus_A_121497 | Lachnospiraceae | -5.88 | 0.11 | 0.72 | 16% | 63% | 0.0e+00 |
| CAG-269 | CAG-508 | -5.40 | 0.33 | 0.96 | 37% | 79% | 8.5e-304 |
| Hominicoprocola | Oscillospiraceae | -5.37 | 0.36 | 0.92 | 46% | 85% | 0.0e+00 |
| PeH17 | CAG-138 | -5.35 | 0.01 | 0.33 | 5% | 53% | 0.0e+00 |
| RUG13077 | CAG-272 | -5.06 | 0.01 | 0.10 | 9% | 60% | 0.0e+00 |
| Faecousia | Oscillospiraceae | -4.88 | 0.19 | 1.07 | 65% | 92% | 0.0e+00 |
| Vescimonas | Oscillospiraceae | -4.63 | 0.30 | 1.38 | 65% | 91% | 0.0e+00 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | -4.61 | 0.01 | 0.08 | 12% | 60% | 0.0e+00 |
| CAG-508 (unclassified genus) | CAG-508 | -4.59 | 0.09 | 0.59 | 23% | 61% | 2.7e-254 |
| Ruminiclostridium_E | Ruminococcaceae | -4.55 | 0.24 | 0.70 | 34% | 72% | 6.2e-244 |
| Angelakisella | Ruminococcaceae | -4.46 | 0.01 | 0.15 | 6% | 49% | 0.0e+00 |
| Onthenecus | Aristaeellaceae | -4.22 | 0.10 | 0.24 | 48% | 85% | 1.1e-280 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 21.40 | 19.76 | 11.25 | 97% | +0.94 | 3.7e-259 |
| Bacteroides_H | Bacteroidaceae | 19.69 | 17.23 | 10.52 | 100% | +1.20 | 1.5e-274 |
| Faecalibacterium | Ruminococcaceae | 7.69 | 5.38 | 7.20 | 98% | -0.12 | 9.5e-01 |
| Agathobacter | Lachnospiraceae | 3.38 | 1.54 | 2.65 | 92% | +0.05 | 4.6e-08 |
| Parabacteroides_B | Tannerellaceae | 3.25 | 2.13 | 2.14 | 92% | +0.00 | 2.1e-46 |
| Prevotella | Bacteroidaceae | 3.07 | 0.04 | 6.92 | 67% | -3.42 | 7.7e-152 |
| Blautia_A_141781 | Lachnospiraceae | 2.93 | 2.09 | 2.50 | 100% | +0.40 | 2.0e-17 |
| Alistipes_A_871400 | Rikenellaceae | 2.77 | 1.56 | 2.95 | 92% | -0.77 | 3.0e-10 |
| Gemmiger_A | Ruminococcaceae | 1.73 | 0.88 | 2.11 | 86% | -1.78 | 2.6e-45 |
| Akkermansia | Akkermansiaceae | 1.69 | 0.02 | 2.36 | 57% | -3.04 | 1.4e-97 |

## PG7 - Faecalibacterium-Prevotella type; markers Peptoniphilus_A, Anaerococcus / Alistipes_A_871400-poor / Tissierellales-rich

n = 557 (4.6 % of the cohort). UPF-neutral: OR Q4 vs Q1 1.38 (0.85-2.23), q_BH 0.44, CMH-protocol p 0.24, n 70.

### Top 15 enriched genera (47 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Peptoniphilus_A | Peptoniphilaceae | +9.08 | 0.92 | 0.02 | 96% | 22% | 0.0e+00 |
| Anaerococcus | Peptoniphilaceae | +8.84 | 0.88 | 0.02 | 94% | 21% | 0.0e+00 |
| Finegoldia | Peptoniphilaceae | +8.62 | 1.14 | 0.03 | 92% | 22% | 0.0e+00 |
| Porphyromonas_A | Porphyromonadaceae | +8.02 | 1.05 | 0.05 | 93% | 30% | 0.0e+00 |
| Fenollaria | Peptoniphilaceae | +7.74 | 2.13 | 0.10 | 89% | 34% | 1.9e-248 |
| Aedoeadaptatus | Peptoniphilaceae | +6.88 | 0.21 | 0.00 | 76% | 9% | 0.0e+00 |
| Corynebacterium | Mycobacteriaceae | +6.77 | 1.58 | 0.27 | 88% | 35% | 3.2e-185 |
| Ezakiella | Peptoniphilaceae | +6.63 | 0.51 | 0.02 | 77% | 20% | 4.1e-273 |
| Murdochiella | Peptoniphilaceae | +6.19 | 0.27 | 0.01 | 70% | 10% | 0.0e+00 |
| S5-A14a | Anaerovoracaceae | +5.57 | 0.14 | 0.00 | 65% | 9% | 0.0e+00 |
| Campylobacter_B | Campylobacteraceae | +5.15 | 0.26 | 0.01 | 63% | 14% | 2.6e-235 |
| Varibaculum | Actinomycetaceae | +4.89 | 0.20 | 0.01 | 58% | 11% | 6.8e-264 |
| Dialister | Dialisteraceae | +4.55 | 1.35 | 0.94 | 94% | 58% | 2.5e-55 |
| Peptoniphilus_B | Peptoniphilaceae | +4.24 | 0.20 | 0.01 | 48% | 8% | 2.5e-224 |
| Prevotella | Bacteroidaceae | +3.63 | 7.22 | 6.06 | 99% | 79% | 9.7e-45 |

### Top 15 depleted genera (97 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| CAG-508 (unclassified genus) | CAG-508 | -4.42 | 0.07 | 0.50 | 18% | 54% | 1.4e-62 |
| CAG-269 | CAG-508 | -4.02 | 0.29 | 0.85 | 43% | 71% | 9.8e-52 |
| SFMI01 | Aristaeellaceae | -3.86 | 0.23 | 1.22 | 42% | 67% | 5.7e-48 |
| Ruminiclostridium_E | Ruminococcaceae | -3.76 | 0.13 | 0.63 | 37% | 65% | 1.3e-49 |
| RUG13077 | CAG-272 | -3.73 | 0.01 | 0.09 | 15% | 51% | 1.9e-64 |
| PeH17 | CAG-138 | -3.68 | 0.02 | 0.28 | 13% | 44% | 2.1e-49 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | -3.29 | 0.01 | 0.06 | 19% | 52% | 1.8e-54 |
| CAG-273 | CAG-508 | -3.27 | 0.15 | 0.72 | 33% | 56% | 1.0e-34 |
| Angelakisella | Ruminococcaceae | -3.23 | 0.01 | 0.13 | 11% | 41% | 8.9e-46 |
| CAG-302 | UBA660 | -3.17 | 0.02 | 0.23 | 8% | 36% | 1.5e-41 |
| SFLA01 | CAG-382 | -3.06 | 0.00 | 0.04 | 5% | 37% | 6.5e-53 |
| Avispirillum | CAG-272 | -2.95 | 0.01 | 0.05 | 8% | 39% | 1.3e-47 |
| Akkermansia | Akkermansiaceae | -2.93 | 0.85 | 2.29 | 60% | 75% | 2.8e-33 |
| Faecousia | Oscillospiraceae | -2.90 | 0.20 | 0.92 | 76% | 87% | 1.5e-74 |
| Limiplasma | Aristaeellaceae | -2.74 | 0.01 | 0.06 | 16% | 43% | 1.7e-40 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 13.33 | 11.47 | 13.38 | 99% | +0.12 | 3.4e-01 |
| Bacteroides_H | Bacteroidaceae | 11.12 | 8.35 | 12.50 | 100% | -0.08 | 1.4e-02 |
| Faecalibacterium | Ruminococcaceae | 8.96 | 7.66 | 7.22 | 98% | +0.39 | 5.3e-11 |
| Prevotella | Bacteroidaceae | 7.22 | 1.05 | 6.06 | 99% | +3.63 | 9.7e-45 |
| Agathobacter | Lachnospiraceae | 4.44 | 2.94 | 2.73 | 95% | +1.15 | 1.5e-28 |
| Blautia_A_141781 | Lachnospiraceae | 3.94 | 3.24 | 2.53 | 99% | +0.74 | 1.9e-45 |
| Gemmiger_A | Ruminococcaceae | 2.28 | 1.41 | 2.02 | 94% | +0.14 | 8.3e-03 |
| Fenollaria | Peptoniphilaceae | 2.13 | 0.31 | 0.10 | 89% | +7.74 | 1.9e-248 |
| Parabacteroides_B | Tannerellaceae | 1.93 | 1.07 | 2.39 | 93% | -0.65 | 2.2e-08 |
| Alistipes_A_871400 | Rikenellaceae | 1.77 | 1.07 | 2.96 | 94% | -1.02 | 1.1e-24 |

## PG8 - Akkermansia-Bacteroides_H type; markers Limiplasma, Intestinimonas / Faecalibacterium-poor

n = 227 (1.9 % of the cohort). UPF-neutral: OR Q4 vs Q1 2.06 (0.96-4.44), q_BH 0.17, CMH-protocol p 0.089, n 30.

### Top 15 enriched genera (59 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Limiplasma | Aristaeellaceae | +6.54 | 0.43 | 0.05 | 92% | 41% | 7.5e-98 |
| Akkermansia | Akkermansiaceae | +6.11 | 18.44 | 1.91 | 92% | 74% | 2.9e-70 |
| Intestinimonas | Oscillospiraceae | +5.84 | 0.37 | 0.04 | 90% | 45% | 6.2e-83 |
| Hungatella_A | Lachnospiraceae | +5.67 | 0.56 | 0.03 | 69% | 22% | 6.9e-83 |
| Ruthenibacterium | Ruminococcaceae | +5.59 | 1.29 | 0.12 | 98% | 70% | 6.0e-90 |
| PeH17 | CAG-138 | +5.54 | 1.49 | 0.24 | 76% | 42% | 5.4e-51 |
| CAG-138 (unclassified genus) | CAG-138 | +5.01 | 0.50 | 0.08 | 67% | 25% | 1.1e-56 |
| Clostridium_AQ | Erysipelotrichaceae | +4.26 | 0.17 | 0.01 | 55% | 15% | 6.8e-70 |
| Fimivivens | Ruminococcaceae | +4.25 | 0.06 | 0.01 | 59% | 16% | 1.5e-79 |
| Desulfovibrio | Desulfovibrionaceae | +3.69 | 0.33 | 0.12 | 66% | 37% | 2.1e-26 |
| SFLA01 | CAG-382 | +3.68 | 0.10 | 0.04 | 70% | 35% | 2.1e-33 |
| Dielma | Erysipelotrichaceae | +3.51 | 0.13 | 0.01 | 48% | 15% | 5.5e-48 |
| DSM-8532 (unclassified genus) |  | +3.35 | 0.07 | 0.01 | 50% | 17% | 1.0e-43 |
| Ruminococcaceae (unclassified genus) | Ruminococcaceae | +3.33 | 0.42 | 0.10 | 88% | 62% | 2.2e-27 |
| Aphodomorpha | CAG-138 | +3.31 | 0.42 | 0.05 | 39% | 11% | 2.7e-40 |

### Top 15 depleted genera (64 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Brotaphodocola | Lachnospiraceae | -5.89 | 0.02 | 0.15 | 25% | 79% | 1.3e-63 |
| Agathobacter | Lachnospiraceae | -5.56 | 0.25 | 2.86 | 70% | 94% | 5.7e-75 |
| Clostridium_R | Lachnospiraceae | -5.08 | 0.02 | 0.16 | 30% | 75% | 1.1e-49 |
| Hominilimicola | UBA1381 | -4.98 | 0.03 | 0.22 | 44% | 84% | 7.6e-56 |
| Butyribacter | Lachnospiraceae | -4.66 | 0.01 | 0.13 | 19% | 64% | 1.4e-39 |
| Alitiscatomonas | Lachnospiraceae | -4.42 | 0.06 | 0.23 | 53% | 85% | 2.1e-52 |
| Agathobaculum | Butyricicoccaceae | -4.32 | 0.03 | 0.21 | 54% | 86% | 6.8e-55 |
| Acetatifactor | Lachnospiraceae | -4.07 | 0.15 | 0.82 | 62% | 85% | 4.7e-39 |
| Fusicatenibacter | Lachnospiraceae | -3.99 | 0.18 | 0.65 | 72% | 93% | 3.6e-56 |
| UBA3402 | Lachnospiraceae | -3.96 | 0.02 | 0.06 | 17% | 59% | 1.9e-33 |
| Roseburia_A | Lachnospiraceae | -3.80 | 0.25 | 0.87 | 68% | 89% | 8.2e-37 |
| Porcincola | Lachnospiraceae | -3.79 | 0.03 | 0.12 | 38% | 71% | 1.1e-32 |
| Haemophilus_D | Pasteurellaceae | -3.62 | 0.01 | 0.20 | 17% | 51% | 6.7e-26 |
| Lachnospira | Lachnospiraceae | -3.51 | 0.33 | 1.40 | 83% | 96% | 5.5e-56 |
| Oliverpabstia | Lachnospiraceae | -3.46 | 0.03 | 0.11 | 37% | 69% | 2.3e-26 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Akkermansia | Akkermansiaceae | 18.44 | 11.96 | 1.91 | 92% | +6.11 | 2.9e-70 |
| Bacteroides_H | Bacteroidaceae | 15.63 | 12.47 | 12.38 | 100% | +0.61 | 3.2e-05 |
| Phocaeicola_A | Bacteroidaceae | 13.25 | 10.98 | 13.38 | 100% | +0.56 | 2.2e-01 |
| Parabacteroides_B | Tannerellaceae | 3.92 | 2.67 | 2.34 | 99% | +1.22 | 6.7e-13 |
| Alistipes_A_871400 | Rikenellaceae | 3.36 | 2.00 | 2.90 | 100% | +0.78 | 6.8e-02 |
| Vescimonas | Oscillospiraceae | 1.92 | 1.30 | 1.14 | 94% | +2.00 | 5.8e-16 |
| Faecousia | Oscillospiraceae | 1.88 | 1.42 | 0.86 | 99% | +3.15 | 5.1e-43 |
| Mediterraneibacter_A_155507 | Lachnospiraceae | 1.59 | 0.63 | 0.61 | 95% | +0.97 | 9.4e-09 |
| PeH17 | CAG-138 | 1.49 | 0.67 | 0.24 | 76% | +5.54 | 5.4e-51 |
| Faecalibacterium | Ruminococcaceae | 1.47 | 0.89 | 7.41 | 96% | -2.85 | 7.4e-74 |

## PG9 - Veillonella_A-Prevotella type; markers Rothia, Pauljensenia / Phocaeicola_A-poor

n = 35 (0.3 % of the cohort). UPF-neutral: OR Q4 vs Q1 2.04 (0.37-11.19), q_BH 0.64, CMH-protocol p 0.67, n 6.

### Top 15 enriched genera (14 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Rothia | Micrococcaceae | +14.96 | 11.33 | 0.00 | 100% | 11% | 8.6e-76 |
| Veillonella_A | Veillonellaceae | +12.50 | 13.32 | 0.07 | 100% | 43% | 6.8e-29 |
| Pauljensenia | Actinomycetaceae | +11.47 | 1.65 | 0.01 | 97% | 18% | 6.1e-47 |
| Fusobacterium_C | Fusobacteriaceae | +11.13 | 3.91 | 0.01 | 89% | 11% | 2.0e-57 |
| Haemophilus_D | Pasteurellaceae | +10.68 | 10.91 | 0.16 | 100% | 50% | 1.3e-24 |
| Oribacterium | Lachnospiraceae | +9.82 | 1.03 | 0.01 | 89% | 18% | 4.5e-38 |
| Streptococcus | Streptococcaceae | +8.72 | 10.90 | 0.23 | 100% | 74% | 6.0e-24 |
| Alloprevotella | Bacteroidaceae | +8.22 | 0.77 | 0.23 | 83% | 16% | 2.8e-28 |
| Acetitomaculum | Lachnospiraceae | +7.36 | 0.38 | 0.00 | 71% | 11% | 2.9e-37 |
| Porphyromonas_A | Porphyromonadaceae | +7.12 | 0.73 | 0.10 | 86% | 33% | 5.8e-17 |
| Prevotella | Bacteroidaceae | +4.90 | 11.93 | 6.10 | 94% | 80% | 1.7e-07 |
| Catonella | Lachnospiraceae | +3.93 | 0.07 | 0.01 | 71% | 34% | 3.7e-09 |
| Corynebacterium | Mycobacteriaceae | +3.45 | 1.04 | 0.33 | 74% | 37% | 1.5e-04 |
| UMGS1994 | CAG-508 | +2.97 | 0.06 | 0.05 | 43% | 11% | 5.4e-09 |

### Top 15 depleted genera (175 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Faecalibacterium | Ruminococcaceae | -14.31 | 0.01 | 7.32 | 11% | 98% | 2.9e-23 |
| Bacteroides_H | Bacteroidaceae | -13.97 | 0.02 | 12.47 | 26% | 100% | 8.7e-24 |
| Phocaeicola_A | Bacteroidaceae | -13.93 | 0.02 | 13.41 | 26% | 99% | 3.8e-23 |
| Blautia_A_141781 | Lachnospiraceae | -13.09 | 0.01 | 2.60 | 11% | 100% | 1.1e-23 |
| Alistipes_A_871400 | Rikenellaceae | -12.62 | 0.01 | 2.92 | 9% | 96% | 8.9e-22 |
| Parabacteroides_B | Tannerellaceae | -12.60 | 0.01 | 2.38 | 6% | 95% | 9.0e-22 |
| Gemmiger_A | Ruminococcaceae | -12.23 | 0.01 | 2.03 | 6% | 95% | 4.3e-21 |
| Lachnospira | Lachnospiraceae | -12.17 | 0.00 | 1.38 | 3% | 96% | 4.2e-22 |
| Agathobacter | Lachnospiraceae | -12.17 | 0.00 | 2.81 | 9% | 94% | 2.5e-21 |
| Dorea_A | Lachnospiraceae | -10.75 | 0.01 | 0.58 | 9% | 97% | 5.0e-22 |
| Anaerobutyricum | Lachnospiraceae | -10.70 | 0.00 | 0.43 | 0% | 94% | 1.5e-21 |
| Dysosmobacter | Oscillospiraceae | -10.54 | 0.00 | 0.44 | 0% | 91% | 2.2e-20 |
| Fusicatenibacter | Lachnospiraceae | -10.40 | 0.01 | 0.64 | 6% | 93% | 3.3e-20 |
| Roseburia_A | Lachnospiraceae | -10.35 | 0.00 | 0.87 | 3% | 89% | 3.8e-19 |
| Faecousia | Oscillospiraceae | -10.32 | 0.00 | 0.89 | 3% | 87% | 2.2e-18 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Veillonella_A | Veillonellaceae | 13.32 | 12.62 | 0.07 | 100% | +12.50 | 6.8e-29 |
| Prevotella | Bacteroidaceae | 11.93 | 9.90 | 6.10 | 94% | +4.90 | 1.7e-07 |
| Rothia | Micrococcaceae | 11.33 | 5.58 | 0.00 | 100% | +14.96 | 8.6e-76 |
| Haemophilus_D | Pasteurellaceae | 10.91 | 7.38 | 0.16 | 100% | +10.68 | 1.3e-24 |
| Streptococcus | Streptococcaceae | 10.90 | 7.08 | 0.23 | 100% | +8.72 | 6.0e-24 |
| Fusobacterium_C | Fusobacteriaceae | 3.91 | 1.01 | 0.01 | 89% | +11.13 | 2.0e-57 |
| Stenotrophomonas_A | Xanthomonadaceae | 2.17 | 0.00 | 0.45 | 6% | -0.15 | 4.6e-01 |
| Acinetobacter | Moraxellaceae | 2.06 | 0.00 | 0.57 | 29% | +1.56 | 8.0e-02 |
| Pauljensenia | Actinomycetaceae | 1.65 | 0.78 | 0.01 | 97% | +11.47 | 6.1e-47 |
| Corynebacterium | Mycobacteriaceae | 1.04 | 0.03 | 0.33 | 74% | +3.45 | 1.5e-04 |

## PG10 - Akkermansia-Phocaeicola_A type; markers Lactobacillus, UBA3282 / Faecalibacterium-poor

n = 35 (0.3 % of the cohort). UPF-neutral: OR Q4 vs Q1 1.53 (0.26-9.19), q_BH 0.76, CMH-protocol p 0.99, n 5.

### Top 15 enriched genera (75 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Lactobacillus | Lactobacillaceae | +12.46 | 2.74 | 0.06 | 100% | 17% | 6.4e-52 |
| UBA3282 | Lachnospiraceae | +12.45 | 2.14 | 0.01 | 100% | 13% | 2.7e-65 |
| Lepagella | Muribaculaceae | +12.32 | 1.87 | 0.08 | 100% | 13% | 5.4e-64 |
| Muribaculaceae (unclassified genus) | Muribaculaceae | +11.82 | 1.11 | 0.06 | 100% | 13% | 2.0e-63 |
| Duncaniella | Muribaculaceae | +10.22 | 0.64 | 0.18 | 100% | 15% | 6.9e-48 |
| Lactococcus_A | Streptococcaceae | +9.67 | 0.82 | 0.04 | 94% | 18% | 4.3e-40 |
| Fimenecus | Acutalibacteraceae | +9.08 | 0.96 | 0.32 | 97% | 24% | 1.3e-23 |
| UMGS1994 | CAG-508 | +8.66 | 0.35 | 0.05 | 89% | 11% | 4.9e-51 |
| Cryptobacteroides | UBA932 | +8.56 | 0.19 | 0.11 | 94% | 10% | 2.0e-57 |
| Acutalibacter | Acutalibacteraceae | +7.83 | 0.17 | 0.02 | 100% | 25% | 3.3e-31 |
| Enterenecus | Oscillospiraceae | +7.56 | 0.39 | 0.03 | 100% | 43% | 1.0e-24 |
| Turicibacter | Turicibacteraceae | +7.33 | 0.46 | 0.07 | 97% | 41% | 1.6e-20 |
| Schaedlerella | Lachnospiraceae | +7.03 | 0.23 | 0.02 | 94% | 33% | 1.7e-22 |
| Oribacterium | Lachnospiraceae | +6.89 | 0.10 | 0.01 | 89% | 18% | 2.8e-33 |
| COE1 | Lachnospiraceae | +6.85 | 0.65 | 0.11 | 94% | 38% | 1.4e-15 |

### Top 15 depleted genera (5 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Odoribacter | Marinifilaceae | -3.60 | 0.00 | 0.08 | 3% | 37% | 4.4e-05 |
| Butyricimonas | Marinifilaceae | -2.88 | 0.00 | 0.07 | 3% | 30% | 6.3e-04 |
| Intestinibacter | Peptostreptococcaceae | -2.48 | 0.04 | 0.12 | 31% | 53% | 4.5e-03 |
| Roseburia_A | Lachnospiraceae | -1.17 | 0.34 | 0.86 | 91% | 88% | 4.0e-03 |
| Faecalibacterium | Ruminococcaceae | -1.06 | 4.22 | 7.31 | 97% | 98% | 3.6e-03 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 10.88 | 10.22 | 13.38 | 100% | +0.34 | 5.7e-01 |
| Bacteroides_H | Bacteroidaceae | 7.55 | 5.74 | 12.45 | 100% | -0.35 | 1.3e-02 |
| Faecalibacterium | Ruminococcaceae | 4.22 | 3.26 | 7.31 | 97% | -1.06 | 3.6e-03 |
| Akkermansia | Akkermansiaceae | 2.88 | 1.20 | 2.22 | 100% | +4.02 | 1.3e-04 |
| Agathobacter | Lachnospiraceae | 2.85 | 0.70 | 2.81 | 100% | +0.23 | 6.6e-01 |
| Prevotella | Bacteroidaceae | 2.79 | 0.07 | 6.12 | 83% | -0.37 | 5.0e-01 |
| Lactobacillus | Lactobacillaceae | 2.74 | 2.28 | 0.06 | 100% | +12.46 | 6.4e-52 |
| Clostridium_T | Clostridiaceae | 2.38 | 1.58 | 0.35 | 100% | +6.43 | 1.5e-16 |
| Blautia_A_141781 | Lachnospiraceae | 2.36 | 2.06 | 2.59 | 100% | +0.11 | 9.0e-01 |
| Gemmiger_A | Ruminococcaceae | 2.26 | 1.19 | 2.03 | 97% | +0.18 | 9.6e-01 |
