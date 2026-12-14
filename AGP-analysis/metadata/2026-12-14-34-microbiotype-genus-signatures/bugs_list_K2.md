# Bugs list - dmm_K2 (primary cohort, n = 9,127 samples)

Per component: in-vs-out Mann-Whitney U on ppm, BH across all 276 genera x 2 components; discriminating = q < 0.01 and |log2FC| >= 1 (log2FC of the geometric mean of ppm + 1). 'mean % in/out' = mean relative abundance (% of reads) inside / outside the component; prev. = fraction of samples with the genus. UPF line: step 29, Q4 vs Q1 of UPF % energy (quartiles within FFQ protocol); direction given only when q_BH < 0.05 and CMH-on-protocol p < 0.05.

## Overview

| component | n | % of cohort | composition label | UPF % energy | n enriched / depleted | top 8 enriched, q < 0.01 (log2FC) |
|---|---|---|---|---|---|---|
| MT1 | 4,600 | 50.4 | Bacteroides_H-Phocaeicola_A type; markers Ruminococcus_B / Faecalibacterium-poor | enriched (OR 1.46, q 0.0011) | 3 / 178 | Ruminococcus_B (+2.30); Otoolea_134252 (+1.35); Eggerthella (+1.17); Otoolea_135853 (+0.93); Blautia_A_141780 (+0.77); Clostridium_AP (+0.77); Hungatella_A (+0.71); Thomasclavelia (+0.58) |
| MT2 | 4,527 | 49.6 | Phocaeicola_A-Faecalibacterium type; markers SFMI01, PeH17 / Oscillospirales-rich | depleted (OR 0.68, q 0.0011) | 178 / 3 | SFMI01 (+7.08); PeH17 (+7.01); RUG13077 (+6.59); CAG-273 (+6.31); Limivicinus (+6.16); Angelakisella (+5.82); Avispirillum (+5.73); Hominicoprocola (+5.72) |

## MT1 - Bacteroides_H-Phocaeicola_A type; markers Ruminococcus_B / Faecalibacterium-poor

n = 4,600 (50.4 % of the cohort). UPF-high (Q4 enriched): OR Q4 vs Q1 1.46 (1.17-1.83), q_BH 0.0011, CMH-protocol p 0.0011, n 603.

### Top 15 enriched genera (3 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | +2.30 | 0.18 | 0.04 | 41% | 21% | 2.7e-124 |
| Otoolea_134252 | Lachnospiraceae | +1.35 | 0.02 | 0.00 | 25% | 11% | 5.3e-77 |
| Eggerthella | Eggerthellaceae | +1.17 | 0.01 | 0.00 | 24% | 12% | 3.1e-59 |

### Top 15 depleted genera (178 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| SFMI01 | Aristaeellaceae | -7.08 | 0.41 | 2.16 | 45% | 93% | 0.0e+00 |
| PeH17 | CAG-138 | -7.01 | 0.06 | 0.52 | 15% | 75% | 0.0e+00 |
| RUG13077 | CAG-272 | -6.59 | 0.02 | 0.16 | 20% | 83% | 0.0e+00 |
| CAG-273 | CAG-508 | -6.31 | 0.32 | 1.14 | 33% | 81% | 0.0e+00 |
| Limivicinus | Oscillospiraceae | -6.16 | 0.21 | 0.88 | 55% | 98% | 0.0e+00 |
| Angelakisella | Ruminococcaceae | -5.82 | 0.03 | 0.24 | 15% | 69% | 0.0e+00 |
| Avispirillum | CAG-272 | -5.73 | 0.01 | 0.09 | 10% | 70% | 0.0e+00 |
| Hominicoprocola | Oscillospiraceae | -5.72 | 0.43 | 1.24 | 60% | 98% | 0.0e+00 |
| Coprococcus_A_121497 | Lachnospiraceae | -5.67 | 0.29 | 0.98 | 35% | 78% | 0.0e+00 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | -5.60 | 0.02 | 0.11 | 24% | 81% | 0.0e+00 |
| Ruminiclostridium_E | Ruminococcaceae | -5.44 | 0.30 | 0.97 | 45% | 87% | 0.0e+00 |
| SFLA01 | CAG-382 | -5.28 | 0.01 | 0.08 | 11% | 66% | 0.0e+00 |
| CAG-269 | CAG-508 | -5.23 | 0.61 | 1.12 | 54% | 92% | 0.0e+00 |
| CAG-508 (unclassified genus) | CAG-508 | -5.17 | 0.27 | 0.75 | 34% | 77% | 0.0e+00 |
| Faecousia | Oscillospiraceae | -5.09 | 0.34 | 1.53 | 76% | 100% | 0.0e+00 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 15.53 | 12.80 | 10.79 | 98% | -0.20 | 9.0e-39 |
| Bacteroides_H | Bacteroidaceae | 14.82 | 11.92 | 9.25 | 99% | +0.22 | 1.1e-76 |
| Faecalibacterium | Ruminococcaceae | 6.80 | 4.49 | 8.01 | 97% | -1.04 | 1.0e-66 |
| Prevotella | Bacteroidaceae | 6.24 | 0.09 | 6.07 | 74% | -2.18 | 2.0e-63 |
| Agathobacter | Lachnospiraceae | 3.04 | 1.19 | 2.61 | 92% | -0.81 | 2.7e-04 |
| Blautia_A_141781 | Lachnospiraceae | 2.85 | 1.91 | 2.27 | 99% | -0.14 | 8.2e-03 |
| Parabacteroides_B | Tannerellaceae | 2.59 | 1.56 | 2.06 | 92% | -0.94 | 2.6e-01 |
| Alistipes_A_871400 | Rikenellaceae | 2.58 | 1.35 | 3.26 | 92% | -1.74 | 1.3e-96 |
| Akkermansia | Akkermansiaceae | 2.33 | 0.06 | 2.27 | 64% | -3.17 | 3.3e-121 |
| Gemmiger_A | Ruminococcaceae | 2.01 | 1.02 | 2.07 | 91% | -1.60 | 2.8e-49 |

## MT2 - Phocaeicola_A-Faecalibacterium type; markers SFMI01, PeH17 / Oscillospirales-rich

n = 4,527 (49.6 % of the cohort). UPF-low (Q4 depleted): OR Q4 vs Q1 0.68 (0.55-0.86), q_BH 0.0011, CMH-protocol p 0.0011, n 625.

### Top 15 enriched genera (178 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| SFMI01 | Aristaeellaceae | +7.08 | 2.16 | 0.41 | 93% | 45% | 0.0e+00 |
| PeH17 | CAG-138 | +7.01 | 0.52 | 0.06 | 75% | 15% | 0.0e+00 |
| RUG13077 | CAG-272 | +6.59 | 0.16 | 0.02 | 83% | 20% | 0.0e+00 |
| CAG-273 | CAG-508 | +6.31 | 1.14 | 0.32 | 81% | 33% | 0.0e+00 |
| Limivicinus | Oscillospiraceae | +6.16 | 0.88 | 0.21 | 98% | 55% | 0.0e+00 |
| Angelakisella | Ruminococcaceae | +5.82 | 0.24 | 0.03 | 69% | 15% | 0.0e+00 |
| Avispirillum | CAG-272 | +5.73 | 0.09 | 0.01 | 70% | 10% | 0.0e+00 |
| Hominicoprocola | Oscillospiraceae | +5.72 | 1.24 | 0.43 | 98% | 60% | 0.0e+00 |
| Coprococcus_A_121497 | Lachnospiraceae | +5.67 | 0.98 | 0.29 | 78% | 35% | 0.0e+00 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | +5.60 | 0.11 | 0.02 | 81% | 24% | 0.0e+00 |
| Ruminiclostridium_E | Ruminococcaceae | +5.44 | 0.97 | 0.30 | 87% | 45% | 0.0e+00 |
| SFLA01 | CAG-382 | +5.28 | 0.08 | 0.01 | 66% | 11% | 0.0e+00 |
| CAG-269 | CAG-508 | +5.23 | 1.12 | 0.61 | 92% | 54% | 0.0e+00 |
| CAG-508 (unclassified genus) | CAG-508 | +5.17 | 0.75 | 0.27 | 77% | 34% | 0.0e+00 |
| Faecousia | Oscillospiraceae | +5.09 | 1.53 | 0.34 | 100% | 76% | 0.0e+00 |

### Top 15 depleted genera (3 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | -2.30 | 0.04 | 0.18 | 21% | 41% | 2.7e-124 |
| Otoolea_134252 | Lachnospiraceae | -1.35 | 0.00 | 0.02 | 11% | 25% | 5.3e-77 |
| Eggerthella | Eggerthellaceae | -1.17 | 0.00 | 0.01 | 12% | 24% | 3.1e-59 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 10.79 | 9.03 | 15.53 | 100% | +0.20 | 9.0e-39 |
| Bacteroides_H | Bacteroidaceae | 9.25 | 7.55 | 14.82 | 100% | -0.22 | 1.1e-76 |
| Faecalibacterium | Ruminococcaceae | 8.01 | 6.59 | 6.80 | 100% | +1.04 | 1.0e-66 |
| Prevotella | Bacteroidaceae | 6.07 | 0.40 | 6.24 | 86% | +2.18 | 2.0e-63 |
| Alistipes_A_871400 | Rikenellaceae | 3.26 | 2.31 | 2.58 | 100% | +1.74 | 1.3e-96 |
| Agathobacter | Lachnospiraceae | 2.61 | 1.36 | 3.04 | 98% | +0.81 | 2.7e-04 |
| Akkermansia | Akkermansiaceae | 2.27 | 0.51 | 2.33 | 87% | +3.17 | 3.3e-121 |
| Blautia_A_141781 | Lachnospiraceae | 2.27 | 1.80 | 2.85 | 100% | +0.14 | 8.2e-03 |
| SFMI01 | Aristaeellaceae | 2.16 | 0.83 | 0.41 | 93% | +7.08 | 0.0e+00 |
| Gemmiger_A | Ruminococcaceae | 2.07 | 1.45 | 2.01 | 100% | +1.60 | 2.8e-49 |
