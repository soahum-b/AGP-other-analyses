# Bugs list - dmm_K10 (noabx cohort, n = 12,238 samples)

Per component: in-vs-out Mann-Whitney U on ppm, BH across all 272 genera x 10 components; discriminating = q < 0.01 and |log2FC| >= 1 (log2FC of the geometric mean of ppm + 1). 'mean % in/out' = mean relative abundance (% of reads) inside / outside the component; prev. = fraction of samples with the genus. UPF line: step 29, Q4 vs Q1 of UPF % energy (quartiles within FFQ protocol); direction given only when q_BH < 0.05 and CMH-on-protocol p < 0.05.

## Overview

| component | n | % of cohort | composition label | UPF % energy | n enriched / depleted | top 8 enriched, q < 0.01 (log2FC) |
|---|---|---|---|---|---|---|
| MT1 | 1,690 | 13.8 | Phocaeicola_A-Bacteroides_H type; markers Eubacterium_F, Acetatifactor / Prevotella-poor | neutral (OR 0.78, q 0.18) | 37 / 25 | Eubacterium_F (+2.22); Acetatifactor (+2.16); Hominicoprocola (+2.12); Parasutterella (+1.91); Barnesiella_B (+1.86); Alistipes_A_871400 (+1.86); Alistipes_A_871404 (+1.85); Phocaeicola_A (+1.84) |
| MT2 | 1,636 | 13.4 | Phocaeicola_A-Bacteroides_H type; markers Ruminococcus_B, Enterocloster / Prevotella-poor / Lachnospirales-rich | enriched (OR 1.82, q 6.9e-05) | 10 / 140 | Ruminococcus_B (+3.01); Phocaeicola_A (+2.11); Enterocloster (+1.59); Bacteroides_H (+1.43); Blautia_A_141780 (+1.32); Alitiscatomonas (+1.25); Otoolea_134252 (+1.20); Otoolea_135853 (+1.18) |
| MT3 | 1,629 | 13.3 | Phocaeicola_A-Faecalibacterium type; markers PeH17, SFMI01 | depleted (OR 0.48, q 7.7e-06) | 167 / 3 | PeH17 (+7.36); SFMI01 (+6.86); RUG13077 (+6.21); Avispirillum (+6.12); CAG-273 (+6.10); SFLA01 (+5.84); Angelakisella (+5.77); CAG-138 (unclassified genus) (+5.69) |
| MT4 | 1,487 | 12.2 | Faecalibacterium-Phocaeicola_A type; markers Ruminococcus_C_58660, Hominimerdicola / Lachnospirales-rich | neutral (OR 1.31, q 0.18) | 89 / 12 | Ruminococcus_C_58660 (+4.01); Hominimerdicola (+3.80); Hominisplanchenecus_A (+3.76); Coprococcus_A_121497 (+3.53); Butyribacter (+3.34); Limivivens (+3.25); Eubacterium_F (+3.21); Porcincola (+3.09) |
| MT5 | 1,210 | 9.9 | Akkermansia-Bacteroides_H type; markers CAG-269, CAG-273 / Agathobacter-poor | depleted (OR 0.62, q 0.038) | 19 / 86 | CAG-269 (+2.94); CAG-273 (+2.88); SFMI01 (+2.77); Pradoshia (+2.62); CAG-508 (unclassified genus) (+2.31); CAG-302 (+2.22); Enterococcus_H (+2.12); Escherichia (+1.64) |
| MT6 | 1,065 | 8.7 | Bacteroides_H-Akkermansia type; markers Limiplasma, Intestinimonas / Agathobacter-poor / Oscillospirales-rich | neutral (OR 1.47, q 0.076) | 110 / 13 | Limiplasma (+5.53); Intestinimonas (+4.94); Aristaeellaceae (unclassified genus) (+4.81); Akkermansia (+4.78); CAG-138 (unclassified genus) (+4.42); Porcipelethomonas (+4.13); DSM-8532 (unclassified genus) (+3.93); Aphodomorpha (+3.93) |
| MT7 | 1,065 | 8.7 | Bacteroides_H-Blautia_A_141781 type; markers Ruminococcus_B, Ruthenibacterium / Phocaeicola_A-poor | neutral (OR 1.07, q 0.79) | 58 / 101 | Ruminococcus_B (+4.64); Ruthenibacterium (+4.11); Thomasclavelia (+4.08); Otoolea_134252 (+3.86); Eggerthella (+3.59); Hungatella_A (+3.46); Holdemania (+3.38); Anaerotignum (+3.24) |
| MT8 | 883 | 7.2 | Acinetobacter-Stenotrophomonas_A type; markers Pseudomonas_E, Ruminococcus_B / Phocaeicola_A-poor | neutral (OR 1.35, q 0.18) | 5 / 193 | Stenotrophomonas_A (+2.40); Acinetobacter (+2.22); Pseudomonas_E (+1.84); Ruminococcus_B (+1.45); Enterococcus_H (+1.44); Faecalimonas (+0.98); Escherichia (+0.97); Klebsiella (+0.88) |
| MT9 | 883 | 7.2 | Prevotella-Faecalibacterium type; markers CAG-273, Angelakisella / Phocaeicola_A-poor | neutral (OR 0.85, q 0.49) | 121 / 18 | Prevotella (+7.85); CAG-273 (+5.82); Angelakisella (+5.71); PeH17 (+5.62); QALR01 (+5.45); CAG-177 (+5.44); Coprococcus_A_121497 (+4.99); RUG13077 (+4.94) |
| MT10 | 690 | 5.6 | Prevotella-Agathobacter type; markers Sutterella, Ruminococcus_C_58660 / Phocaeicola_A-poor | neutral (OR 1.04, q 0.84) | 24 / 82 | Prevotella (+9.30); Sutterella (+3.50); Ruminococcus_C_58660 (+3.34); Paraprevotella (+3.22); Holdemanella (+2.95); Wujia (+2.87); Alloprevotella (+2.87); Coprococcus_A_121497 (+2.78) |

## MT1 - Phocaeicola_A-Bacteroides_H type; markers Eubacterium_F, Acetatifactor / Prevotella-poor

n = 1,690 (13.8 % of the cohort). UPF-neutral: OR Q4 vs Q1 0.78 (0.60-1.03), q_BH 0.18, CMH-protocol p 0.093, n 239.

### Top 15 enriched genera (37 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Eubacterium_F | Lachnospiraceae | +2.22 | 0.30 | 0.20 | 86% | 68% | 5.4e-57 |
| Acetatifactor | Lachnospiraceae | +2.16 | 1.26 | 0.74 | 96% | 83% | 1.1e-69 |
| Hominicoprocola | Oscillospiraceae | +2.12 | 0.95 | 0.78 | 90% | 75% | 1.4e-36 |
| Parasutterella | Burkholderiaceae_A | +1.91 | 0.44 | 0.26 | 73% | 59% | 2.9e-43 |
| Barnesiella_B | Barnesiellaceae | +1.86 | 1.06 | 0.63 | 76% | 66% | 2.1e-54 |
| Alistipes_A_871400 | Rikenellaceae | +1.86 | 4.37 | 2.68 | 100% | 95% | 3.7e-159 |
| Alistipes_A_871404 | Rikenellaceae | +1.85 | 0.15 | 0.12 | 77% | 61% | 8.7e-47 |
| Phocaeicola_A | Bacteroidaceae | +1.84 | 22.03 | 11.99 | 100% | 98% | 0.0e+00 |
| Merdimmobilis | Ruminococcaceae | +1.74 | 0.05 | 0.04 | 70% | 52% | 2.1e-45 |
| Phascolarctobacterium_A_40086 | Acidaminococcaceae | +1.71 | 0.74 | 0.57 | 69% | 57% | 2.0e-27 |
| Clostridium_R | Lachnospiraceae | +1.67 | 0.19 | 0.15 | 87% | 72% | 9.1e-37 |
| Roseburia_A | Lachnospiraceae | +1.66 | 1.04 | 0.83 | 97% | 87% | 1.0e-43 |
| Hominimerdicola | Ruminococcaceae | +1.61 | 0.51 | 0.37 | 70% | 58% | 2.8e-29 |
| Porcincola | Lachnospiraceae | +1.57 | 0.13 | 0.12 | 84% | 68% | 8.3e-26 |
| Butyribacter | Lachnospiraceae | +1.54 | 0.17 | 0.12 | 75% | 61% | 3.8e-31 |

### Top 15 depleted genera (25 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Prevotella | Bacteroidaceae | -2.82 | 1.01 | 6.93 | 72% | 81% | 3.4e-87 |
| Dialister | Dialisteraceae | -2.10 | 0.54 | 1.03 | 47% | 62% | 5.2e-37 |
| Corynebacterium | Mycobacteriaceae | -1.53 | 0.08 | 0.37 | 26% | 39% | 5.6e-28 |
| CAG-138 (unclassified genus) | CAG-138 | -1.51 | 0.01 | 0.10 | 14% | 27% | 1.9e-35 |
| CAG-177 | Acutalibacteraceae | -1.50 | 0.12 | 0.22 | 20% | 32% | 4.8e-26 |
| Finegoldia | Peptoniphilaceae | -1.45 | 0.01 | 0.09 | 13% | 27% | 4.1e-39 |
| Peptoniphilus_A | Peptoniphilaceae | -1.44 | 0.01 | 0.08 | 13% | 27% | 2.6e-39 |
| Anaerococcus | Peptoniphilaceae | -1.37 | 0.01 | 0.07 | 13% | 26% | 2.6e-35 |
| Fenollaria | Peptoniphilaceae | -1.34 | 0.02 | 0.21 | 28% | 38% | 9.4e-24 |
| CAG-302 | UBA660 | -1.32 | 0.10 | 0.24 | 25% | 36% | 2.8e-20 |
| UBA660 (unclassified genus) | UBA660 | -1.30 | 0.04 | 0.10 | 23% | 35% | 1.1e-23 |
| SFEL01 | CAG-138 | -1.30 | 0.02 | 0.10 | 10% | 21% | 1.5e-29 |
| Onthocola_B | UBA660 | -1.28 | 0.01 | 0.06 | 5% | 17% | 2.6e-36 |
| PeH17 | CAG-138 | -1.28 | 0.10 | 0.29 | 36% | 44% | 3.1e-19 |
| Bifidobacterium | Bifidobacteriaceae | -1.26 | 0.47 | 1.11 | 74% | 80% | 1.2e-28 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 22.03 | 20.69 | 11.99 | 100% | +1.84 | 0.0e+00 |
| Bacteroides_H | Bacteroidaceae | 18.85 | 17.29 | 11.41 | 100% | +1.42 | 4.2e-262 |
| Faecalibacterium | Ruminococcaceae | 7.16 | 5.99 | 7.32 | 100% | +0.67 | 1.7e-07 |
| Alistipes_A_871400 | Rikenellaceae | 4.37 | 3.35 | 2.68 | 100% | +1.86 | 3.7e-159 |
| Parabacteroides_B | Tannerellaceae | 3.03 | 2.35 | 2.26 | 98% | +1.24 | 3.8e-90 |
| Agathobacter | Lachnospiraceae | 2.33 | 1.39 | 2.88 | 97% | +0.49 | 1.9e-02 |
| Blautia_A_141781 | Lachnospiraceae | 2.12 | 1.76 | 2.67 | 100% | +0.07 | 5.1e-03 |
| Gemmiger_A | Ruminococcaceae | 1.81 | 1.30 | 2.06 | 99% | +0.78 | 1.2e-03 |
| Lachnospira | Lachnospiraceae | 1.59 | 1.17 | 1.34 | 99% | +1.08 | 8.2e-32 |
| Akkermansia | Akkermansiaceae | 1.34 | 0.31 | 2.36 | 82% | +0.99 | 1.8e-06 |

## MT2 - Phocaeicola_A-Bacteroides_H type; markers Ruminococcus_B, Enterocloster / Prevotella-poor / Lachnospirales-rich

n = 1,636 (13.4 % of the cohort). UPF-high (Q4 enriched): OR Q4 vs Q1 1.82 (1.39-2.39), q_BH 6.9e-05, CMH-protocol p 1.6e-05, n 258.

### Top 15 enriched genera (10 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | +3.01 | 0.18 | 0.11 | 58% | 29% | 6.0e-135 |
| Phocaeicola_A | Bacteroidaceae | +2.11 | 26.88 | 11.29 | 100% | 98% | 0.0e+00 |
| Enterocloster | Lachnospiraceae | +1.59 | 0.54 | 0.29 | 94% | 87% | 1.3e-93 |
| Bacteroides_H | Bacteroidaceae | +1.43 | 20.56 | 11.19 | 100% | 99% | 5.8e-246 |
| Blautia_A_141780 | Lachnospiraceae | +1.32 | 0.09 | 0.07 | 51% | 38% | 1.0e-24 |
| Alitiscatomonas | Lachnospiraceae | +1.25 | 0.32 | 0.22 | 91% | 84% | 4.6e-39 |
| Otoolea_134252 | Lachnospiraceae | +1.20 | 0.02 | 0.01 | 30% | 17% | 7.3e-40 |
| Otoolea_135853 | Lachnospiraceae | +1.18 | 0.03 | 0.02 | 27% | 15% | 2.2e-37 |
| Lawsonibacter | Oscillospiraceae | +1.13 | 0.44 | 0.29 | 94% | 89% | 3.6e-55 |
| Agathobacter | Lachnospiraceae | +1.01 | 3.81 | 2.65 | 96% | 94% | 4.0e-35 |

### Top 15 depleted genera (140 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| SFMI01 | Aristaeellaceae | -6.95 | 0.08 | 1.34 | 21% | 73% | 0.0e+00 |
| Limivicinus | Oscillospiraceae | -6.12 | 0.07 | 0.58 | 34% | 81% | 0.0e+00 |
| CAG-273 | CAG-508 | -5.83 | 0.07 | 0.79 | 15% | 61% | 3.3e-250 |
| CAG-269 | CAG-508 | -5.72 | 0.28 | 0.91 | 32% | 76% | 1.5e-235 |
| Faecousia | Oscillospiraceae | -5.67 | 0.08 | 1.01 | 59% | 91% | 0.0e+00 |
| Hominicoprocola | Oscillospiraceae | -5.61 | 0.23 | 0.89 | 43% | 82% | 1.8e-270 |
| Coprococcus_A_121497 | Lachnospiraceae | -5.59 | 0.09 | 0.67 | 15% | 59% | 9.4e-230 |
| PeH17 | CAG-138 | -5.21 | 0.00 | 0.31 | 2% | 49% | 1.4e-256 |
| Ruminiclostridium_E | Ruminococcaceae | -5.21 | 0.09 | 0.69 | 28% | 69% | 1.3e-232 |
| RUG13077 | CAG-272 | -5.11 | 0.00 | 0.10 | 5% | 56% | 3.4e-299 |
| CAG-508 (unclassified genus) | CAG-508 | -4.95 | 0.05 | 0.55 | 17% | 58% | 1.8e-205 |
| Vescimonas | Oscillospiraceae | -4.94 | 0.17 | 1.31 | 62% | 89% | 0.0e+00 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | -4.89 | 0.00 | 0.07 | 6% | 57% | 7.9e-294 |
| Angelakisella | Ruminococcaceae | -4.48 | 0.00 | 0.14 | 2% | 46% | 2.5e-226 |
| Onthenecus | Aristaeellaceae | -4.22 | 0.07 | 0.23 | 47% | 82% | 1.5e-229 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 26.88 | 25.46 | 11.29 | 100% | +2.11 | 0.0e+00 |
| Bacteroides_H | Bacteroidaceae | 20.56 | 18.62 | 11.19 | 100% | +1.43 | 5.8e-246 |
| Faecalibacterium | Ruminococcaceae | 7.82 | 5.80 | 7.22 | 100% | +0.48 | 5.2e-05 |
| Agathobacter | Lachnospiraceae | 3.81 | 2.02 | 2.65 | 96% | +1.01 | 4.0e-35 |
| Parabacteroides_B | Tannerellaceae | 3.26 | 2.27 | 2.23 | 94% | +0.48 | 9.3e-47 |
| Blautia_A_141781 | Lachnospiraceae | 2.75 | 2.13 | 2.57 | 100% | +0.36 | 1.5e-11 |
| Alistipes_A_871400 | Rikenellaceae | 2.43 | 1.44 | 2.98 | 93% | -0.64 | 1.1e-12 |
| Gemmiger_A | Ruminococcaceae | 1.62 | 0.92 | 2.09 | 90% | -1.03 | 9.9e-23 |
| Lachnospira | Lachnospiraceae | 1.55 | 0.93 | 1.35 | 96% | +0.30 | 6.5e-05 |
| Prevotella | Bacteroidaceae | 1.49 | 0.05 | 6.83 | 73% | -2.57 | 1.5e-71 |

## MT3 - Phocaeicola_A-Faecalibacterium type; markers PeH17, SFMI01

n = 1,629 (13.3 % of the cohort). UPF-low (Q4 depleted): OR Q4 vs Q1 0.48 (0.35-0.64), q_BH 7.7e-06, CMH-protocol p 8.1e-07, n 221.

### Top 15 enriched genera (167 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| PeH17 | CAG-138 | +7.36 | 0.73 | 0.20 | 94% | 35% | 0.0e+00 |
| SFMI01 | Aristaeellaceae | +6.86 | 3.46 | 0.82 | 99% | 61% | 0.0e+00 |
| RUG13077 | CAG-272 | +6.21 | 0.25 | 0.06 | 96% | 42% | 0.0e+00 |
| Avispirillum | CAG-272 | +6.12 | 0.15 | 0.03 | 89% | 30% | 0.0e+00 |
| CAG-273 | CAG-508 | +6.10 | 1.45 | 0.57 | 92% | 49% | 0.0e+00 |
| SFLA01 | CAG-382 | +5.84 | 0.12 | 0.03 | 86% | 28% | 0.0e+00 |
| Angelakisella | Ruminococcaceae | +5.77 | 0.34 | 0.09 | 83% | 33% | 0.0e+00 |
| CAG-138 (unclassified genus) | CAG-138 | +5.69 | 0.26 | 0.06 | 73% | 18% | 0.0e+00 |
| UBA660 (unclassified genus) | UBA660 | +5.46 | 0.24 | 0.07 | 76% | 26% | 0.0e+00 |
| CAG-313 | CAG-313 | +5.41 | 0.27 | 0.08 | 71% | 20% | 0.0e+00 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | +5.38 | 0.16 | 0.05 | 93% | 44% | 0.0e+00 |
| Coprococcus_A_121497 | Lachnospiraceae | +5.27 | 1.15 | 0.50 | 88% | 48% | 1.7e-217 |
| CAG-302 | UBA660 | +5.22 | 0.43 | 0.19 | 75% | 28% | 1.3e-293 |
| UBA737 | Acutalibacteraceae | +5.17 | 0.15 | 0.04 | 79% | 30% | 0.0e+00 |
| CAG-508 (unclassified genus) | CAG-508 | +5.01 | 0.96 | 0.41 | 87% | 47% | 3.0e-222 |

### Top 15 depleted genera (3 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | -1.92 | 0.04 | 0.13 | 18% | 35% | 9.1e-52 |
| Otoolea_134252 | Lachnospiraceae | -1.38 | 0.00 | 0.02 | 6% | 21% | 2.7e-49 |
| Eggerthella | Eggerthellaceae | -1.00 | 0.00 | 0.01 | 10% | 20% | 8.3e-26 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 10.14 | 8.96 | 13.87 | 100% | +0.25 | 1.2e-12 |
| Bacteroides_H | Bacteroidaceae | 8.40 | 7.42 | 13.06 | 100% | -0.12 | 4.5e-32 |
| Faecalibacterium | Ruminococcaceae | 8.35 | 7.04 | 7.14 | 100% | +0.96 | 6.4e-43 |
| SFMI01 | Aristaeellaceae | 3.46 | 2.36 | 0.82 | 99% | +6.86 | 0.0e+00 |
| Alistipes_A_871400 | Rikenellaceae | 3.45 | 2.63 | 2.83 | 100% | +1.42 | 2.0e-53 |
| Vescimonas | Oscillospiraceae | 2.48 | 1.97 | 0.95 | 100% | +3.90 | 0.0e+00 |
| Akkermansia | Akkermansiaceae | 2.20 | 0.83 | 2.22 | 93% | +3.42 | 4.4e-102 |
| Blautia_A_141781 | Lachnospiraceae | 2.12 | 1.76 | 2.66 | 100% | +0.10 | 1.4e-02 |
| Agathobacter | Lachnospiraceae | 2.12 | 1.21 | 2.91 | 99% | +0.58 | 9.9e-01 |
| Gemmiger_A | Ruminococcaceae | 2.08 | 1.57 | 2.02 | 100% | +1.33 | 9.2e-33 |

## MT4 - Faecalibacterium-Phocaeicola_A type; markers Ruminococcus_C_58660, Hominimerdicola / Lachnospirales-rich

n = 1,487 (12.2 % of the cohort). UPF-neutral: OR Q4 vs Q1 1.31 (0.95-1.79), q_BH 0.18, CMH-protocol p 0.11, n 173.

### Top 15 enriched genera (89 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_C_58660 | Ruminococcaceae | +4.01 | 0.43 | 0.13 | 73% | 43% | 1.2e-174 |
| Hominimerdicola | Ruminococcaceae | +3.80 | 0.88 | 0.32 | 83% | 56% | 3.3e-142 |
| Hominisplanchenecus_A | Lachnospiraceae | +3.76 | 0.29 | 0.11 | 85% | 56% | 2.2e-188 |
| Coprococcus_A_121497 | Lachnospiraceae | +3.53 | 1.25 | 0.50 | 74% | 51% | 1.4e-110 |
| Butyribacter | Lachnospiraceae | +3.34 | 0.29 | 0.11 | 86% | 60% | 3.5e-150 |
| Limivivens | Lachnospiraceae | +3.25 | 0.08 | 0.04 | 85% | 53% | 3.4e-168 |
| Eubacterium_F | Lachnospiraceae | +3.21 | 0.38 | 0.19 | 92% | 67% | 6.8e-136 |
| Porcincola | Lachnospiraceae | +3.09 | 0.21 | 0.11 | 92% | 67% | 1.3e-163 |
| Hominicoprocola | Oscillospiraceae | +3.08 | 1.20 | 0.75 | 95% | 75% | 1.1e-89 |
| Agathobacter | Lachnospiraceae | +2.99 | 6.36 | 2.32 | 100% | 93% | 0.0e+00 |
| Bariatricus | Lachnospiraceae | +2.85 | 0.30 | 0.15 | 96% | 76% | 4.0e-175 |
| Clostridium_R | Lachnospiraceae | +2.82 | 0.26 | 0.15 | 93% | 72% | 6.7e-136 |
| UBA3402 | Lachnospiraceae | +2.82 | 0.09 | 0.05 | 83% | 55% | 6.5e-110 |
| Eisenbergiella | Lachnospiraceae | +2.81 | 0.45 | 0.23 | 96% | 78% | 3.5e-153 |
| Ruminococcus_E | Acutalibacteraceae | +2.76 | 2.01 | 0.96 | 89% | 74% | 1.3e-114 |

### Top 15 depleted genera (12 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| CAG-138 (unclassified genus) | CAG-138 | -1.74 | 0.01 | 0.09 | 12% | 27% | 6.2e-42 |
| CAG-313 | CAG-313 | -1.49 | 0.03 | 0.11 | 15% | 28% | 6.0e-30 |
| SFEL01 | CAG-138 | -1.43 | 0.02 | 0.10 | 8% | 21% | 4.7e-32 |
| CAG-314 | CAG-314 | -1.34 | 0.01 | 0.06 | 7% | 20% | 7.1e-34 |
| Pradoshia | EAG3 | -1.34 | 0.05 | 0.23 | 10% | 21% | 2.2e-24 |
| Desulfovibrio | Desulfovibrionaceae | -1.28 | 0.08 | 0.13 | 28% | 39% | 3.4e-18 |
| Escherichia | Enterobacteriaceae_A | -1.22 | 0.09 | 0.57 | 31% | 41% | 2.4e-18 |
| QALR01 | CAG-272 | -1.21 | 0.00 | 0.06 | 4% | 15% | 9.3e-35 |
| SFLA01 | CAG-382 | -1.21 | 0.01 | 0.04 | 28% | 37% | 2.4e-23 |
| Onthocola_B | UBA660 | -1.20 | 0.01 | 0.06 | 6% | 17% | 1.5e-28 |
| UBA1259 | Borkfalkiaceae | -1.16 | 0.00 | 0.04 | 10% | 21% | 3.0e-27 |
| PeH17 | CAG-138 | -1.13 | 0.11 | 0.29 | 37% | 43% | 7.4e-14 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Faecalibacterium | Ruminococcaceae | 13.84 | 12.33 | 6.40 | 100% | +1.91 | 0.0e+00 |
| Phocaeicola_A | Bacteroidaceae | 10.97 | 10.09 | 13.71 | 100% | +0.36 | 5.4e-03 |
| Bacteroides_H | Bacteroidaceae | 8.52 | 7.30 | 12.98 | 100% | -0.10 | 3.1e-25 |
| Agathobacter | Lachnospiraceae | 6.36 | 4.80 | 2.32 | 100% | +2.99 | 0.0e+00 |
| Blautia_A_141781 | Lachnospiraceae | 3.55 | 2.96 | 2.46 | 100% | +0.98 | 1.5e-138 |
| Gemmiger_A | Ruminococcaceae | 3.32 | 2.55 | 1.85 | 100% | +2.05 | 8.3e-178 |
| Lachnospira | Lachnospiraceae | 2.28 | 1.74 | 1.25 | 100% | +1.83 | 1.9e-154 |
| Alistipes_A_871400 | Rikenellaceae | 2.22 | 1.67 | 3.01 | 99% | +0.53 | 4.0e-03 |
| Prevotella | Bacteroidaceae | 2.20 | 0.21 | 6.65 | 87% | +0.35 | 5.6e-01 |
| Ruminococcus_E | Acutalibacteraceae | 2.01 | 1.19 | 0.96 | 89% | +2.76 | 1.3e-114 |

## MT5 - Akkermansia-Bacteroides_H type; markers CAG-269, CAG-273 / Agathobacter-poor

n = 1,210 (9.9 % of the cohort). UPF-low (Q4 depleted): OR Q4 vs Q1 0.62 (0.43-0.89), q_BH 0.038, CMH-protocol p 0.012, n 134.

### Top 15 enriched genera (19 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| CAG-269 | CAG-508 | +2.94 | 1.69 | 0.73 | 87% | 68% | 1.5e-64 |
| CAG-273 | CAG-508 | +2.88 | 1.48 | 0.60 | 72% | 53% | 3.8e-53 |
| SFMI01 | Aristaeellaceae | +2.77 | 1.92 | 1.09 | 82% | 64% | 1.1e-49 |
| Pradoshia | EAG3 | +2.62 | 0.66 | 0.16 | 37% | 18% | 8.0e-68 |
| CAG-508 (unclassified genus) | CAG-508 | +2.31 | 1.11 | 0.41 | 67% | 51% | 1.0e-37 |
| CAG-302 | UBA660 | +2.22 | 0.57 | 0.18 | 49% | 33% | 1.0e-39 |
| Enterococcus_H | Enterococcaceae | +2.12 | 0.50 | 0.17 | 50% | 35% | 7.1e-40 |
| Escherichia | Enterobacteriaceae_A | +1.64 | 1.43 | 0.41 | 49% | 38% | 1.9e-24 |
| Vescimonas | Oscillospiraceae | +1.54 | 1.32 | 1.14 | 96% | 85% | 3.1e-14 |
| Pseudomonas_E | Pseudomonadaceae | +1.52 | 0.57 | 0.20 | 27% | 17% | 6.4e-26 |
| Clostridium_T | Clostridiaceae | +1.51 | 0.80 | 0.30 | 75% | 67% | 7.9e-31 |
| Stenotrophomonas_A | Xanthomonadaceae | +1.49 | 1.23 | 0.37 | 19% | 9% | 1.6e-28 |
| Coprococcus_A_121497 | Lachnospiraceae | +1.48 | 0.56 | 0.59 | 67% | 52% | 7.1e-08 |
| UBA660 (unclassified genus) | UBA660 | +1.43 | 0.16 | 0.08 | 43% | 32% | 1.2e-20 |
| RUG13038 | UBA660 | +1.41 | 0.20 | 0.06 | 30% | 20% | 1.5e-22 |

### Top 15 depleted genera (86 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Alitiscatomonas | Lachnospiraceae | -4.38 | 0.08 | 0.25 | 52% | 88% | 8.9e-201 |
| Enterocloster | Lachnospiraceae | -4.30 | 0.12 | 0.34 | 56% | 91% | 4.0e-182 |
| Porcincola | Lachnospiraceae | -4.15 | 0.04 | 0.13 | 35% | 74% | 7.5e-157 |
| Brotaphodocola | Lachnospiraceae | -4.01 | 0.07 | 0.16 | 44% | 82% | 2.2e-143 |
| Lawsonibacter | Oscillospiraceae | -3.73 | 0.10 | 0.33 | 65% | 93% | 3.3e-191 |
| Anaerotignaceae (unclassified genus) | Anaerotignaceae | -3.66 | 0.01 | 0.05 | 19% | 59% | 2.4e-137 |
| Laedolimicola | Lachnospiraceae | -3.09 | 0.02 | 0.05 | 25% | 60% | 2.3e-91 |
| Merdimmobilis | Ruminococcaceae | -3.03 | 0.02 | 0.04 | 24% | 58% | 2.4e-88 |
| Clostridium_R | Lachnospiraceae | -3.03 | 0.08 | 0.17 | 50% | 77% | 3.4e-89 |
| Oscillospiraceae (unclassified genus) | Oscillospiraceae | -2.99 | 0.06 | 0.13 | 53% | 81% | 7.7e-91 |
| Roseburia_A | Lachnospiraceae | -2.97 | 0.31 | 0.92 | 72% | 90% | 1.6e-106 |
| Negativibacillus | Ruminococcaceae | -2.91 | 0.03 | 0.09 | 25% | 55% | 1.7e-76 |
| Dysosmobacter | Oscillospiraceae | -2.80 | 0.21 | 0.46 | 75% | 93% | 5.4e-140 |
| Sutterella | Burkholderiaceae_A | -2.79 | 0.07 | 0.26 | 21% | 45% | 9.1e-60 |
| Eisenbergiella | Lachnospiraceae | -2.75 | 0.12 | 0.27 | 59% | 83% | 2.7e-68 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Bacteroides_H | Bacteroidaceae | 9.73 | 6.90 | 12.74 | 100% | -0.47 | 5.4e-25 |
| Phocaeicola_A | Bacteroidaceae | 8.14 | 5.58 | 13.95 | 99% | -0.91 | 2.8e-75 |
| Faecalibacterium | Ruminococcaceae | 4.35 | 2.80 | 7.63 | 100% | -0.77 | 4.1e-85 |
| Akkermansia | Akkermansiaceae | 3.38 | 0.28 | 2.09 | 76% | +0.66 | 6.4e-05 |
| Prevotella | Bacteroidaceae | 2.96 | 0.21 | 6.46 | 76% | -0.44 | 2.6e-01 |
| Alistipes_A_871400 | Rikenellaceae | 2.83 | 1.61 | 2.92 | 97% | +0.05 | 2.3e-02 |
| Gemmiger_A | Ruminococcaceae | 2.47 | 1.28 | 1.98 | 98% | +0.65 | 4.8e-03 |
| Blautia_A_141781 | Lachnospiraceae | 2.21 | 1.39 | 2.63 | 100% | -0.47 | 6.6e-26 |
| Parabacteroides_B | Tannerellaceae | 2.12 | 1.16 | 2.40 | 96% | -0.29 | 3.8e-11 |
| Acinetobacter | Moraxellaceae | 1.93 | 0.00 | 0.43 | 24% | +1.37 | 1.2e-14 |

## MT6 - Bacteroides_H-Akkermansia type; markers Limiplasma, Intestinimonas / Agathobacter-poor / Oscillospirales-rich

n = 1,065 (8.7 % of the cohort). UPF-neutral: OR Q4 vs Q1 1.47 (1.04-2.07), q_BH 0.076, CMH-protocol p 0.036, n 146.

### Top 15 enriched genera (110 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Limiplasma | Aristaeellaceae | +5.53 | 0.24 | 0.04 | 87% | 38% | 7.8e-304 |
| Intestinimonas | Oscillospiraceae | +4.94 | 0.19 | 0.04 | 86% | 42% | 2.6e-260 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | +4.81 | 0.17 | 0.05 | 91% | 46% | 5.8e-228 |
| Akkermansia | Akkermansiaceae | +4.78 | 6.79 | 1.78 | 94% | 72% | 7.5e-176 |
| CAG-138 (unclassified genus) | CAG-138 | +4.42 | 0.39 | 0.06 | 62% | 22% | 1.2e-200 |
| Porcipelethomonas | Ruminococcaceae | +4.13 | 0.41 | 0.11 | 60% | 24% | 3.0e-147 |
| DSM-8532 (unclassified genus) |  | +3.93 | 0.08 | 0.01 | 54% | 14% | 5.4e-261 |
| Aphodomorpha | CAG-138 | +3.93 | 0.33 | 0.03 | 45% | 9% | 2.8e-282 |
| SFLA01 | CAG-382 | +3.91 | 0.10 | 0.03 | 71% | 32% | 4.5e-161 |
| UBA5905 | Acutalibacteraceae | +3.83 | 0.14 | 0.06 | 93% | 58% | 1.3e-169 |
| Ruthenibacterium | Ruminococcaceae | +3.79 | 0.44 | 0.12 | 94% | 68% | 1.4e-181 |
| PeH17 | CAG-138 | +3.78 | 0.88 | 0.21 | 68% | 40% | 5.7e-100 |
| Ruminococcaceae (unclassified genus) | Ruminococcaceae | +3.71 | 0.24 | 0.10 | 92% | 60% | 3.4e-144 |
| Negativibacillus | Ruminococcaceae | +3.62 | 0.20 | 0.07 | 82% | 49% | 5.1e-125 |
| Anaerotruncus | Ruminococcaceae | +3.48 | 0.11 | 0.04 | 89% | 56% | 1.3e-150 |

### Top 15 depleted genera (13 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Haemophilus_D | Pasteurellaceae | -2.39 | 0.02 | 0.21 | 33% | 52% | 2.9e-51 |
| Agathobacter | Lachnospiraceae | -1.93 | 1.35 | 2.95 | 90% | 94% | 5.1e-80 |
| Veillonella_A | Veillonellaceae | -1.92 | 0.01 | 0.12 | 27% | 44% | 3.8e-39 |
| Coprococcus_A_121497 | Lachnospiraceae | -1.61 | 0.31 | 0.62 | 45% | 54% | 3.1e-18 |
| Hominisplanchenecus_A | Lachnospiraceae | -1.53 | 0.08 | 0.14 | 50% | 60% | 4.0e-25 |
| Brotaphodocola | Lachnospiraceae | -1.43 | 0.12 | 0.15 | 69% | 79% | 2.4e-31 |
| Bifidobacterium | Bifidobacteriaceae | -1.40 | 0.66 | 1.06 | 71% | 80% | 8.9e-17 |
| Ruminococcus_C_58660 | Ruminococcaceae | -1.38 | 0.08 | 0.17 | 39% | 48% | 6.7e-17 |
| Clostridium_R | Lachnospiraceae | -1.38 | 0.10 | 0.16 | 67% | 75% | 2.7e-30 |
| UBA3402 | Lachnospiraceae | -1.31 | 0.04 | 0.06 | 48% | 59% | 6.7e-23 |
| Roseburia_A | Lachnospiraceae | -1.03 | 0.44 | 0.90 | 89% | 88% | 3.6e-38 |
| Butyribacter | Lachnospiraceae | -1.03 | 0.07 | 0.14 | 57% | 63% | 3.2e-14 |
| Limivivens | Lachnospiraceae | -1.03 | 0.03 | 0.04 | 50% | 58% | 3.2e-16 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Bacteroides_H | Bacteroidaceae | 13.49 | 11.20 | 12.34 | 100% | +0.56 | 3.2e-13 |
| Phocaeicola_A | Bacteroidaceae | 10.62 | 8.86 | 13.64 | 99% | -0.00 | 1.3e-07 |
| Akkermansia | Akkermansiaceae | 6.79 | 2.61 | 1.78 | 94% | +4.78 | 7.5e-176 |
| Alistipes_A_871400 | Rikenellaceae | 4.95 | 3.40 | 2.72 | 100% | +1.73 | 1.5e-86 |
| Faecalibacterium | Ruminococcaceae | 4.20 | 2.89 | 7.60 | 99% | -0.75 | 1.8e-72 |
| Parabacteroides_B | Tannerellaceae | 3.16 | 2.32 | 2.29 | 98% | +1.09 | 4.8e-43 |
| Vescimonas | Oscillospiraceae | 2.37 | 1.46 | 1.04 | 94% | +2.31 | 9.7e-90 |
| Blautia_A_141781 | Lachnospiraceae | 2.30 | 1.62 | 2.62 | 100% | -0.12 | 3.5e-06 |
| Gemmiger_A | Ruminococcaceae | 1.98 | 1.24 | 2.03 | 97% | +0.26 | 1.0e+00 |
| Faecousia | Oscillospiraceae | 1.94 | 1.39 | 0.78 | 100% | +3.43 | 1.1e-194 |

## MT7 - Bacteroides_H-Blautia_A_141781 type; markers Ruminococcus_B, Ruthenibacterium / Phocaeicola_A-poor

n = 1,065 (8.7 % of the cohort). UPF-neutral: OR Q4 vs Q1 1.07 (0.75-1.54), q_BH 0.79, CMH-protocol p 0.79, n 127.

### Top 15 enriched genera (58 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | +4.64 | 0.42 | 0.09 | 70% | 29% | 1.8e-205 |
| Ruthenibacterium | Ruminococcaceae | +4.11 | 0.47 | 0.11 | 96% | 68% | 2.3e-219 |
| Thomasclavelia | Coprobacillaceae | +4.08 | 0.23 | 0.05 | 82% | 48% | 5.0e-180 |
| Otoolea_134252 | Lachnospiraceae | +3.86 | 0.07 | 0.01 | 56% | 15% | 8.4e-258 |
| Eggerthella | Eggerthellaceae | +3.59 | 0.04 | 0.01 | 55% | 16% | 5.0e-237 |
| Hungatella_A | Lachnospiraceae | +3.46 | 0.16 | 0.03 | 57% | 20% | 5.0e-174 |
| Holdemania | Erysipelotrichaceae | +3.38 | 0.07 | 0.02 | 78% | 46% | 6.0e-153 |
| Anaerotignum | Anaerotignaceae | +3.24 | 0.34 | 0.07 | 61% | 36% | 4.2e-91 |
| Stoquefichus | Coprobacillaceae | +2.97 | 0.08 | 0.01 | 45% | 15% | 6.0e-153 |
| Blautia_A_141780 | Lachnospiraceae | +2.95 | 0.18 | 0.06 | 66% | 38% | 4.4e-80 |
| Acutalibacteraceae (unclassified genus) | Acutalibacteraceae | +2.86 | 0.45 | 0.08 | 78% | 57% | 1.3e-85 |
| Clostridium_AP | Lachnospiraceae | +2.86 | 0.04 | 0.00 | 39% | 8% | 8.6e-226 |
| Clostridium_AQ | Erysipelotrichaceae | +2.82 | 0.06 | 0.01 | 45% | 13% | 1.2e-163 |
| UMGS1071 | Acutalibacteraceae | +2.80 | 0.14 | 0.06 | 83% | 59% | 4.5e-88 |
| Longicatena | Erysipelotrichaceae | +2.64 | 0.08 | 0.01 | 35% | 9% | 9.7e-152 |

### Top 15 depleted genera (101 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Hominicoprocola | Oscillospiraceae | -5.97 | 0.29 | 0.85 | 37% | 81% | 3.0e-177 |
| Coprococcus_A_121497 | Lachnospiraceae | -5.37 | 0.09 | 0.64 | 15% | 57% | 1.9e-145 |
| SFMI01 | Aristaeellaceae | -5.35 | 0.14 | 1.27 | 33% | 69% | 7.1e-158 |
| CAG-273 | CAG-508 | -5.34 | 0.11 | 0.74 | 17% | 58% | 8.0e-146 |
| CAG-269 | CAG-508 | -4.59 | 0.35 | 0.87 | 39% | 73% | 1.7e-112 |
| Limivicinus | Oscillospiraceae | -4.31 | 0.22 | 0.54 | 45% | 78% | 5.3e-124 |
| PeH17 | CAG-138 | -4.30 | 0.04 | 0.29 | 8% | 46% | 3.0e-120 |
| RUG13077 | CAG-272 | -4.09 | 0.01 | 0.09 | 12% | 53% | 1.5e-133 |
| Barnesiella_B | Barnesiellaceae | -3.72 | 0.47 | 0.71 | 40% | 70% | 2.4e-61 |
| CAG-302 | UBA660 | -3.61 | 0.06 | 0.23 | 5% | 37% | 4.7e-97 |
| Onthenecus | Aristaeellaceae | -3.54 | 0.13 | 0.22 | 48% | 80% | 2.1e-84 |
| Angelakisella | Ruminococcaceae | -3.42 | 0.01 | 0.13 | 12% | 42% | 1.8e-92 |
| Vescimonas | Oscillospiraceae | -3.21 | 0.56 | 1.21 | 68% | 87% | 9.5e-86 |
| Avispirillum | CAG-272 | -3.19 | 0.00 | 0.05 | 7% | 41% | 2.4e-100 |
| Hominisplanchenecus_A | Lachnospiraceae | -3.05 | 0.09 | 0.14 | 32% | 62% | 2.6e-59 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Bacteroides_H | Bacteroidaceae | 16.83 | 13.24 | 12.02 | 99% | +0.46 | 7.1e-25 |
| Phocaeicola_A | Bacteroidaceae | 10.33 | 7.74 | 13.66 | 94% | -1.47 | 8.9e-24 |
| Faecalibacterium | Ruminococcaceae | 7.71 | 4.85 | 7.26 | 96% | -0.58 | 1.3e-03 |
| Blautia_A_141781 | Lachnospiraceae | 4.49 | 3.14 | 2.41 | 100% | +0.88 | 2.0e-74 |
| Akkermansia | Akkermansiaceae | 4.35 | 0.23 | 2.02 | 72% | +0.36 | 2.7e-04 |
| Agathobacter | Lachnospiraceae | 3.12 | 0.97 | 2.78 | 87% | -1.18 | 2.0e-05 |
| Parabacteroides_B | Tannerellaceae | 3.09 | 1.72 | 2.30 | 88% | -0.90 | 1.7e-01 |
| Alistipes_A_871400 | Rikenellaceae | 3.00 | 1.41 | 2.90 | 93% | -0.69 | 6.6e-07 |
| Gemmiger_A | Ruminococcaceae | 2.42 | 0.96 | 1.99 | 80% | -2.04 | 3.8e-07 |
| Prevotella | Bacteroidaceae | 1.73 | 0.08 | 6.53 | 74% | -1.84 | 6.0e-24 |

## MT8 - Acinetobacter-Stenotrophomonas_A type; markers Pseudomonas_E, Ruminococcus_B / Phocaeicola_A-poor

n = 883 (7.2 % of the cohort). UPF-neutral: OR Q4 vs Q1 1.35 (0.92-1.97), q_BH 0.18, CMH-protocol p 0.15, n 117.

### Top 15 enriched genera (5 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Stenotrophomonas_A | Xanthomonadaceae | +2.40 | 4.08 | 0.17 | 22% | 9% | 6.6e-39 |
| Acinetobacter | Moraxellaceae | +2.22 | 4.10 | 0.30 | 29% | 17% | 5.8e-26 |
| Pseudomonas_E | Pseudomonadaceae | +1.84 | 1.88 | 0.11 | 27% | 17% | 4.6e-21 |
| Ruminococcus_B | Lachnospiraceae | +1.45 | 0.32 | 0.10 | 40% | 32% | 9.1e-15 |
| Enterococcus_H | Enterococcaceae | +1.44 | 0.77 | 0.16 | 43% | 36% | 5.9e-13 |

### Top 15 depleted genera (193 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Faecousia | Oscillospiraceae | -8.32 | 0.05 | 0.95 | 29% | 91% | 0.0e+00 |
| Hominicoprocola | Oscillospiraceae | -7.61 | 0.07 | 0.86 | 26% | 81% | 2.9e-260 |
| Acetatifactor | Lachnospiraceae | -7.19 | 0.13 | 0.86 | 33% | 88% | 1.0e-260 |
| Vescimonas | Oscillospiraceae | -7.05 | 0.10 | 1.24 | 41% | 89% | 3.3e-269 |
| Dysosmobacter | Oscillospiraceae | -6.83 | 0.10 | 0.46 | 42% | 95% | 4.4e-294 |
| Limivicinus | Oscillospiraceae | -6.76 | 0.05 | 0.55 | 24% | 79% | 2.8e-225 |
| Eubacterium_F | Lachnospiraceae | -6.53 | 0.02 | 0.23 | 15% | 75% | 1.8e-220 |
| Oscillospiraceae (unclassified genus) | Oscillospiraceae | -6.30 | 0.02 | 0.13 | 21% | 83% | 1.8e-248 |
| SFMI01 | Aristaeellaceae | -6.26 | 0.08 | 1.26 | 22% | 70% | 3.1e-166 |
| Anaerovoracaceae (unclassified genus) | Anaerovoracaceae | -6.22 | 0.01 | 0.10 | 11% | 74% | 1.1e-244 |
| Porcincola | Lachnospiraceae | -6.13 | 0.01 | 0.13 | 15% | 74% | 1.2e-233 |
| Onthenecus | Aristaeellaceae | -5.94 | 0.05 | 0.22 | 28% | 81% | 5.2e-197 |
| Ruminiclostridium_E | Ruminococcaceae | -5.93 | 0.04 | 0.65 | 18% | 67% | 9.9e-167 |
| Barnesiella_B | Barnesiellaceae | -5.78 | 0.15 | 0.73 | 26% | 70% | 2.7e-147 |
| Coprococcus_A_187866 | Lachnospiraceae | -5.71 | 0.04 | 0.14 | 30% | 85% | 2.9e-209 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Bacteroides_H | Bacteroidaceae | 12.02 | 4.44 | 12.47 | 94% | -2.02 | 1.1e-35 |
| Phocaeicola_A | Bacteroidaceae | 9.56 | 2.67 | 13.67 | 90% | -3.08 | 5.6e-84 |
| Prevotella | Bacteroidaceae | 4.92 | 0.04 | 6.21 | 60% | -2.96 | 5.3e-34 |
| Acinetobacter | Moraxellaceae | 4.10 | 0.00 | 0.30 | 29% | +2.22 | 5.8e-26 |
| Stenotrophomonas_A | Xanthomonadaceae | 4.08 | 0.00 | 0.17 | 22% | +2.40 | 6.6e-39 |
| Faecalibacterium | Ruminococcaceae | 2.70 | 0.61 | 7.66 | 82% | -4.73 | 1.3e-221 |
| Bifidobacterium | Bifidobacteriaceae | 2.61 | 0.18 | 0.90 | 72% | -0.24 | 4.7e-01 |
| Blautia_A_141781 | Lachnospiraceae | 2.60 | 0.95 | 2.59 | 91% | -2.00 | 2.7e-46 |
| Escherichia | Enterobacteriaceae_A | 2.32 | 0.00 | 0.37 | 43% | +0.97 | 1.2e-05 |
| Akkermansia | Akkermansiaceae | 2.25 | 0.00 | 2.22 | 45% | -4.10 | 8.4e-70 |

## MT9 - Prevotella-Faecalibacterium type; markers CAG-273, Angelakisella / Phocaeicola_A-poor

n = 883 (7.2 % of the cohort). UPF-neutral: OR Q4 vs Q1 0.85 (0.61-1.20), q_BH 0.49, CMH-protocol p 0.44, n 148.

### Top 15 enriched genera (121 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Prevotella | Bacteroidaceae | +7.85 | 21.00 | 4.96 | 100% | 78% | 0.0e+00 |
| CAG-273 | CAG-508 | +5.82 | 1.34 | 0.64 | 94% | 52% | 9.3e-157 |
| Angelakisella | Ruminococcaceae | +5.71 | 0.33 | 0.11 | 86% | 36% | 4.0e-214 |
| PeH17 | CAG-138 | +5.62 | 0.46 | 0.25 | 88% | 39% | 6.4e-174 |
| QALR01 | CAG-272 | +5.45 | 0.36 | 0.03 | 60% | 10% | 0.0e+00 |
| CAG-177 | Acutalibacteraceae | +5.44 | 0.50 | 0.18 | 74% | 27% | 9.2e-186 |
| Coprococcus_A_121497 | Lachnospiraceae | +4.99 | 1.11 | 0.55 | 88% | 51% | 2.5e-112 |
| RUG13077 | CAG-272 | +4.94 | 0.23 | 0.07 | 91% | 46% | 7.4e-178 |
| Avispirillum | CAG-272 | +4.89 | 0.11 | 0.04 | 83% | 34% | 7.1e-200 |
| CAG-302 | UBA660 | +4.82 | 0.40 | 0.20 | 74% | 31% | 8.8e-144 |
| UBA737 | Acutalibacteraceae | +4.82 | 0.14 | 0.04 | 79% | 33% | 1.1e-193 |
| Paraprevotella | Bacteroidaceae | +4.72 | 0.97 | 0.63 | 69% | 33% | 6.3e-97 |
| CAG-508 (unclassified genus) | CAG-508 | +4.69 | 0.82 | 0.46 | 87% | 50% | 6.2e-114 |
| Holdemanella | Erysipelotrichaceae | +4.66 | 0.40 | 0.18 | 67% | 27% | 5.0e-138 |
| UBA660 (unclassified genus) | UBA660 | +4.52 | 0.22 | 0.08 | 72% | 30% | 1.0e-150 |

### Top 15 depleted genera (18 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Thomasclavelia | Coprobacillaceae | -2.72 | 0.01 | 0.07 | 27% | 53% | 7.4e-63 |
| UMGS1071 | Acutalibacteraceae | -2.66 | 0.02 | 0.07 | 37% | 63% | 2.5e-59 |
| Ruminococcus_B | Lachnospiraceae | -2.42 | 0.01 | 0.13 | 10% | 34% | 3.7e-51 |
| Phascolarctobacterium_A_40086 | Acidaminococcaceae | -1.89 | 0.37 | 0.62 | 47% | 59% | 2.9e-19 |
| Ruthenibacterium | Ruminococcaceae | -1.81 | 0.03 | 0.15 | 60% | 71% | 7.9e-45 |
| Bacteroides_H | Bacteroidaceae | -1.59 | 3.86 | 13.11 | 100% | 99% | 1.2e-201 |
| Holdemania | Erysipelotrichaceae | -1.53 | 0.01 | 0.03 | 36% | 50% | 3.6e-29 |
| Hungatella_A | Lachnospiraceae | -1.53 | 0.00 | 0.04 | 8% | 24% | 1.2e-30 |
| Eggerthella | Eggerthellaceae | -1.49 | 0.00 | 0.01 | 3% | 20% | 1.2e-36 |
| Otoolea_134252 | Lachnospiraceae | -1.48 | 0.00 | 0.02 | 3% | 20% | 1.7e-35 |
| Otoolea_135853 | Lachnospiraceae | -1.16 | 0.00 | 0.02 | 5% | 18% | 1.7e-22 |
| Emergencia | Anaerovoracaceae | -1.13 | 0.00 | 0.01 | 7% | 19% | 1.4e-20 |
| Stoquefichus | Coprobacillaceae | -1.11 | 0.00 | 0.02 | 6% | 18% | 4.9e-21 |
| Clostridium_AQ | Erysipelotrichaceae | -1.09 | 0.00 | 0.02 | 5% | 17% | 1.3e-22 |
| Phocaeicola_A | Bacteroidaceae | -1.05 | 5.57 | 13.98 | 100% | 98% | 1.7e-119 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Prevotella | Bacteroidaceae | 21.00 | 18.79 | 4.96 | 100% | +7.85 | 0.0e+00 |
| Faecalibacterium | Ruminococcaceae | 7.61 | 6.55 | 7.28 | 100% | +0.74 | 8.8e-10 |
| Phocaeicola_A | Bacteroidaceae | 5.57 | 4.22 | 13.98 | 100% | -1.05 | 1.7e-119 |
| Bacteroides_H | Bacteroidaceae | 3.86 | 2.98 | 13.11 | 100% | -1.59 | 1.2e-201 |
| Agathobacter | Lachnospiraceae | 2.08 | 1.10 | 2.86 | 99% | +0.46 | 3.2e-01 |
| Vescimonas | Oscillospiraceae | 1.96 | 1.45 | 1.09 | 100% | +3.15 | 2.3e-111 |
| Blautia_A_141781 | Lachnospiraceae | 1.93 | 1.50 | 2.64 | 100% | -0.15 | 2.5e-12 |
| Alistipes_A_871400 | Rikenellaceae | 1.83 | 1.22 | 2.99 | 98% | -0.28 | 2.1e-22 |
| Faecousia | Oscillospiraceae | 1.59 | 1.17 | 0.83 | 100% | +3.22 | 1.6e-138 |
| Parabacteroides_B | Tannerellaceae | 1.44 | 1.02 | 2.44 | 100% | +0.04 | 4.5e-25 |

## MT10 - Prevotella-Agathobacter type; markers Sutterella, Ruminococcus_C_58660 / Phocaeicola_A-poor

n = 690 (5.6 % of the cohort). UPF-neutral: OR Q4 vs Q1 1.04 (0.71-1.53), q_BH 0.84, CMH-protocol p 0.89, n 109.

### Top 15 enriched genera (24 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Prevotella | Bacteroidaceae | +9.30 | 50.66 | 3.45 | 100% | 79% | 0.0e+00 |
| Sutterella | Burkholderiaceae_A | +3.50 | 0.46 | 0.23 | 69% | 41% | 3.6e-56 |
| Ruminococcus_C_58660 | Ruminococcaceae | +3.34 | 0.23 | 0.16 | 76% | 45% | 1.3e-48 |
| Paraprevotella | Bacteroidaceae | +3.22 | 0.78 | 0.65 | 59% | 34% | 1.5e-35 |
| Holdemanella | Erysipelotrichaceae | +2.95 | 0.24 | 0.20 | 56% | 28% | 5.0e-45 |
| Wujia | Lachnospiraceae | +2.87 | 0.41 | 0.28 | 59% | 33% | 5.1e-41 |
| Alloprevotella | Bacteroidaceae | +2.87 | 1.26 | 0.18 | 32% | 15% | 1.5e-40 |
| Coprococcus_A_121497 | Lachnospiraceae | +2.78 | 0.65 | 0.59 | 76% | 52% | 2.6e-23 |
| Catenibacterium | Coprobacillaceae | +2.77 | 0.39 | 0.13 | 34% | 12% | 3.7e-61 |
| Haemophilus_D | Pasteurellaceae | +2.55 | 0.28 | 0.19 | 72% | 49% | 4.6e-39 |
| Phascolarctobacterium_A_39470 | Acidaminococcaceae | +2.08 | 0.23 | 0.10 | 32% | 15% | 4.8e-34 |
| CAG-177 | Acutalibacteraceae | +1.94 | 0.27 | 0.20 | 48% | 30% | 9.2e-21 |
| Acetatifactor | Lachnospiraceae | +1.62 | 0.82 | 0.81 | 96% | 84% | 1.2e-12 |
| Dialister | Dialisteraceae | +1.59 | 1.39 | 0.94 | 69% | 59% | 3.5e-12 |
| Porcincola | Lachnospiraceae | +1.43 | 0.11 | 0.12 | 85% | 69% | 5.8e-06 |

### Top 15 depleted genera (82 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruthenibacterium | Ruminococcaceae | -3.60 | 0.02 | 0.15 | 41% | 72% | 9.1e-91 |
| Thomasclavelia | Coprobacillaceae | -3.16 | 0.01 | 0.07 | 22% | 53% | 1.1e-65 |
| Acutalibacteraceae (unclassified genus) | Acutalibacteraceae | -2.81 | 0.02 | 0.12 | 34% | 61% | 1.4e-54 |
| Intestinimonas | Oscillospiraceae | -2.80 | 0.01 | 0.05 | 18% | 47% | 5.1e-56 |
| UBA5905 | Acutalibacteraceae | -2.78 | 0.02 | 0.07 | 38% | 63% | 2.8e-59 |
| Akkermansia | Akkermansiaceae | -2.69 | 0.35 | 2.33 | 63% | 75% | 3.2e-39 |
| UMGS1071 | Acutalibacteraceae | -2.61 | 0.02 | 0.07 | 38% | 62% | 6.6e-50 |
| Phascolarctobacterium_A_40086 | Acidaminococcaceae | -2.53 | 0.35 | 0.61 | 41% | 59% | 5.9e-26 |
| Holdemania | Erysipelotrichaceae | -2.41 | 0.01 | 0.03 | 24% | 50% | 1.5e-47 |
| Enterenecus | Oscillospiraceae | -2.37 | 0.01 | 0.03 | 19% | 45% | 7.1e-44 |
| Monoglobus | Monoglobaceae | -2.21 | 0.00 | 0.04 | 7% | 31% | 2.9e-39 |
| Christensenellales (unclassified genus) |  | -2.12 | 0.02 | 0.06 | 32% | 53% | 2.6e-33 |
| Anaeromassilibacillus | Acutalibacteraceae | -2.11 | 0.00 | 0.02 | 11% | 35% | 2.4e-39 |
| Limiplasma | Aristaeellaceae | -2.10 | 0.01 | 0.06 | 24% | 43% | 1.1e-30 |
| Anaerotruncus | Ruminococcaceae | -2.08 | 0.02 | 0.04 | 40% | 60% | 1.4e-37 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Prevotella | Bacteroidaceae | 50.66 | 50.09 | 3.45 | 100% | +9.30 | 0.0e+00 |
| Phocaeicola_A | Bacteroidaceae | 5.98 | 4.27 | 13.82 | 100% | -1.05 | 1.6e-82 |
| Faecalibacterium | Ruminococcaceae | 4.68 | 3.41 | 7.46 | 100% | -0.17 | 2.2e-24 |
| Bacteroides_H | Bacteroidaceae | 3.34 | 2.41 | 12.98 | 100% | -2.00 | 4.4e-186 |
| Agathobacter | Lachnospiraceae | 1.79 | 0.93 | 2.87 | 99% | +0.28 | 9.0e-04 |
| Dialister | Dialisteraceae | 1.39 | 0.27 | 0.94 | 69% | +1.59 | 3.5e-12 |
| Blautia_A_141781 | Lachnospiraceae | 1.38 | 1.05 | 2.66 | 100% | -0.75 | 7.4e-61 |
| Alistipes_A_871400 | Rikenellaceae | 1.29 | 0.74 | 3.01 | 95% | -1.26 | 7.0e-60 |
| Alloprevotella | Bacteroidaceae | 1.26 | 0.00 | 0.18 | 32% | +2.87 | 1.5e-40 |
| Parabacteroides_B | Tannerellaceae | 1.23 | 0.83 | 2.44 | 99% | -0.40 | 3.7e-40 |
