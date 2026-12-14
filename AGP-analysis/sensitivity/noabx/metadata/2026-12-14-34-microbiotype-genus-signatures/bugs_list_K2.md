# Bugs list - dmm_K2 (noabx cohort, n = 12,238 samples)

Per component: in-vs-out Mann-Whitney U on ppm, BH across all 272 genera x 2 components; discriminating = q < 0.01 and |log2FC| >= 1 (log2FC of the geometric mean of ppm + 1). 'mean % in/out' = mean relative abundance (% of reads) inside / outside the component; prev. = fraction of samples with the genus. UPF line: step 29, Q4 vs Q1 of UPF % energy (quartiles within FFQ protocol); direction given only when q_BH < 0.05 and CMH-on-protocol p < 0.05.

## Overview

| component | n | % of cohort | composition label | UPF % energy | n enriched / depleted | top 8 enriched, q < 0.01 (log2FC) |
|---|---|---|---|---|---|---|
| MT1 | 6,136 | 50.1 | Bacteroides_H-Phocaeicola_A type; markers Ruminococcus_B, Otoolea_134252 / Faecalibacterium-poor | enriched (OR 1.62, q 9.7e-07) | 3 / 175 | Ruminococcus_B (+2.45); Otoolea_134252 (+1.43); Eggerthella (+1.18); Otoolea_135853 (+0.89); Blautia_A_141780 (+0.80); Clostridium_AP (+0.77); Hungatella_A (+0.71); Faecalimonas (+0.60) |
| MT2 | 6,102 | 49.9 | Phocaeicola_A-Faecalibacterium type; markers SFMI01, PeH17 / Oscillospirales-rich | depleted (OR 0.62, q 9.7e-07) | 175 / 3 | SFMI01 (+7.22); PeH17 (+6.81); RUG13077 (+6.48); CAG-273 (+6.33); Limivicinus (+6.26); Hominicoprocola (+5.99); Coprococcus_A_121497 (+5.88); Ruminiclostridium_E (+5.60) |

## MT1 - Bacteroides_H-Phocaeicola_A type; markers Ruminococcus_B, Otoolea_134252 / Faecalibacterium-poor

n = 6,136 (50.1 % of the cohort). UPF-high (Q4 enriched): OR Q4 vs Q1 1.62 (1.34-1.97), q_BH 9.7e-07, CMH-protocol p 9.7e-07, n 815.

### Top 15 enriched genera (3 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | +2.45 | 0.19 | 0.04 | 43% | 22% | 3.3e-179 |
| Otoolea_134252 | Lachnospiraceae | +1.43 | 0.03 | 0.00 | 26% | 11% | 1.9e-109 |
| Eggerthella | Eggerthellaceae | +1.18 | 0.02 | 0.00 | 25% | 13% | 1.7e-77 |

### Top 15 depleted genera (175 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| SFMI01 | Aristaeellaceae | -7.22 | 0.33 | 2.02 | 41% | 91% | 0.0e+00 |
| PeH17 | CAG-138 | -6.81 | 0.05 | 0.49 | 13% | 72% | 0.0e+00 |
| RUG13077 | CAG-272 | -6.48 | 0.02 | 0.15 | 18% | 81% | 0.0e+00 |
| CAG-273 | CAG-508 | -6.33 | 0.29 | 1.10 | 31% | 79% | 0.0e+00 |
| Limivicinus | Oscillospiraceae | -6.26 | 0.18 | 0.84 | 53% | 97% | 0.0e+00 |
| Hominicoprocola | Oscillospiraceae | -5.99 | 0.39 | 1.22 | 57% | 97% | 0.0e+00 |
| Coprococcus_A_121497 | Lachnospiraceae | -5.88 | 0.24 | 0.94 | 31% | 76% | 0.0e+00 |
| Ruminiclostridium_E | Ruminococcaceae | -5.60 | 0.28 | 0.94 | 42% | 86% | 0.0e+00 |
| Angelakisella | Ruminococcaceae | -5.56 | 0.02 | 0.22 | 14% | 66% | 0.0e+00 |
| Avispirillum | CAG-272 | -5.55 | 0.01 | 0.08 | 9% | 67% | 0.0e+00 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | -5.53 | 0.02 | 0.11 | 22% | 78% | 0.0e+00 |
| CAG-269 | CAG-508 | -5.53 | 0.55 | 1.10 | 50% | 91% | 0.0e+00 |
| Faecousia | Oscillospiraceae | -5.41 | 0.30 | 1.47 | 73% | 100% | 0.0e+00 |
| CAG-508 (unclassified genus) | CAG-508 | -5.16 | 0.23 | 0.73 | 31% | 74% | 0.0e+00 |
| SFLA01 | CAG-382 | -5.14 | 0.01 | 0.07 | 9% | 63% | 0.0e+00 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 15.77 | 12.91 | 10.96 | 97% | -0.26 | 1.3e-46 |
| Bacteroides_H | Bacteroidaceae | 15.20 | 12.10 | 9.66 | 99% | +0.16 | 8.9e-90 |
| Faecalibacterium | Ruminococcaceae | 6.52 | 4.20 | 8.09 | 96% | -1.28 | 1.9e-114 |
| Prevotella | Bacteroidaceae | 6.39 | 0.08 | 5.83 | 74% | -2.09 | 7.8e-78 |
| Agathobacter | Lachnospiraceae | 2.94 | 1.10 | 2.68 | 91% | -0.95 | 7.4e-12 |
| Blautia_A_141781 | Lachnospiraceae | 2.86 | 1.89 | 2.32 | 99% | -0.22 | 2.1e-01 |
| Parabacteroides_B | Tannerellaceae | 2.63 | 1.53 | 2.11 | 91% | -1.01 | 1.1e-02 |
| Alistipes_A_871400 | Rikenellaceae | 2.52 | 1.28 | 3.30 | 91% | -1.90 | 5.6e-149 |
| Akkermansia | Akkermansiaceae | 2.22 | 0.04 | 2.22 | 62% | -3.38 | 2.5e-185 |
| Gemmiger_A | Ruminococcaceae | 1.94 | 0.92 | 2.11 | 89% | -1.88 | 3.5e-99 |

## MT2 - Phocaeicola_A-Faecalibacterium type; markers SFMI01, PeH17 / Oscillospirales-rich

n = 6,102 (49.9 % of the cohort). UPF-low (Q4 depleted): OR Q4 vs Q1 0.62 (0.51-0.75), q_BH 9.7e-07, CMH-protocol p 9.7e-07, n 857.

### Top 15 enriched genera (175 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| SFMI01 | Aristaeellaceae | +7.22 | 2.02 | 0.33 | 91% | 41% | 0.0e+00 |
| PeH17 | CAG-138 | +6.81 | 0.49 | 0.05 | 72% | 13% | 0.0e+00 |
| RUG13077 | CAG-272 | +6.48 | 0.15 | 0.02 | 81% | 18% | 0.0e+00 |
| CAG-273 | CAG-508 | +6.33 | 1.10 | 0.29 | 79% | 31% | 0.0e+00 |
| Limivicinus | Oscillospiraceae | +6.26 | 0.84 | 0.18 | 97% | 53% | 0.0e+00 |
| Hominicoprocola | Oscillospiraceae | +5.99 | 1.22 | 0.39 | 97% | 57% | 0.0e+00 |
| Coprococcus_A_121497 | Lachnospiraceae | +5.88 | 0.94 | 0.24 | 76% | 31% | 0.0e+00 |
| Ruminiclostridium_E | Ruminococcaceae | +5.60 | 0.94 | 0.28 | 86% | 42% | 0.0e+00 |
| Angelakisella | Ruminococcaceae | +5.56 | 0.22 | 0.02 | 66% | 14% | 0.0e+00 |
| Avispirillum | CAG-272 | +5.55 | 0.08 | 0.01 | 67% | 9% | 0.0e+00 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | +5.53 | 0.11 | 0.02 | 78% | 22% | 0.0e+00 |
| CAG-269 | CAG-508 | +5.53 | 1.10 | 0.55 | 91% | 50% | 0.0e+00 |
| Faecousia | Oscillospiraceae | +5.41 | 1.47 | 0.30 | 100% | 73% | 0.0e+00 |
| CAG-508 (unclassified genus) | CAG-508 | +5.16 | 0.73 | 0.23 | 74% | 31% | 0.0e+00 |
| SFLA01 | CAG-382 | +5.14 | 0.07 | 0.01 | 63% | 9% | 0.0e+00 |

### Top 15 depleted genera (3 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | -2.45 | 0.04 | 0.19 | 22% | 43% | 3.3e-179 |
| Otoolea_134252 | Lachnospiraceae | -1.43 | 0.00 | 0.03 | 11% | 26% | 1.9e-109 |
| Eggerthella | Eggerthellaceae | -1.18 | 0.00 | 0.02 | 13% | 25% | 1.7e-77 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 10.96 | 9.16 | 15.77 | 100% | +0.26 | 1.3e-46 |
| Bacteroides_H | Bacteroidaceae | 9.66 | 7.81 | 15.20 | 100% | -0.16 | 8.9e-90 |
| Faecalibacterium | Ruminococcaceae | 8.09 | 6.55 | 6.52 | 100% | +1.28 | 1.9e-114 |
| Prevotella | Bacteroidaceae | 5.83 | 0.36 | 6.39 | 86% | +2.09 | 7.8e-78 |
| Alistipes_A_871400 | Rikenellaceae | 3.30 | 2.32 | 2.52 | 100% | +1.90 | 5.6e-149 |
| Agathobacter | Lachnospiraceae | 2.68 | 1.37 | 2.94 | 97% | +0.95 | 7.4e-12 |
| Blautia_A_141781 | Lachnospiraceae | 2.32 | 1.82 | 2.86 | 100% | +0.22 | 2.1e-01 |
| Akkermansia | Akkermansiaceae | 2.22 | 0.46 | 2.22 | 86% | +3.38 | 2.5e-185 |
| Gemmiger_A | Ruminococcaceae | 2.11 | 1.47 | 1.94 | 100% | +1.88 | 3.5e-99 |
| Parabacteroides_B | Tannerellaceae | 2.11 | 1.54 | 2.63 | 99% | +1.01 | 1.1e-02 |
