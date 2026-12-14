# Bugs list - dmm_K2 (noabx-all cohort, n = 15,478 samples)

Per component: in-vs-out Mann-Whitney U on ppm, BH across all 268 genera x 2 components; discriminating = q < 0.01 and |log2FC| >= 1 (log2FC of the geometric mean of ppm + 1). 'mean % in/out' = mean relative abundance (% of reads) inside / outside the component; prev. = fraction of samples with the genus. UPF line: step 29, Q4 vs Q1 of UPF % energy (quartiles within FFQ protocol); direction given only when q_BH < 0.05 and CMH-on-protocol p < 0.05.

## Overview

| component | n | % of cohort | composition label | UPF % energy | n enriched / depleted | top 8 enriched, q < 0.01 (log2FC) |
|---|---|---|---|---|---|---|
| MT1 | 8,487 | 54.8 | Phocaeicola_A-Bacteroides_H type; markers SFMI01, Limivicinus / Oscillospirales-rich | depleted (OR 0.60, q 7.6e-08) | 176 / 3 | SFMI01 (+7.22); Limivicinus (+6.60); Hominicoprocola (+6.49); PeH17 (+6.43); RUG13077 (+6.41); CAG-273 (+6.03); Faecousia (+5.93); Ruminiclostridium_E (+5.88) |
| MT2 | 6,991 | 45.2 | Phocaeicola_A-Bacteroides_H type (not distinctive); markers Ruminococcus_B, Otoolea_134252 / Faecalibacterium-poor | enriched (OR 1.67, q 7.6e-08) | 3 / 176 | Ruminococcus_B (+2.64); Otoolea_134252 (+1.39); Eggerthella (+1.32); Clostridium_AP (+0.83); Otoolea_135853 (+0.76); Hungatella_A (+0.74); Clostridium_AQ (+0.60); Faecalimonas (+0.60) |

## MT1 - Phocaeicola_A-Bacteroides_H type; markers SFMI01, Limivicinus / Oscillospirales-rich

n = 8,487 (54.8 % of the cohort). UPF-low (Q4 depleted): OR Q4 vs Q1 0.60 (0.49-0.72), q_BH 7.6e-08, CMH-protocol p 7.4e-08, n 998.

### Top 15 enriched genera (176 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| SFMI01 | Aristaeellaceae | +7.22 | 1.79 | 0.29 | 88% | 36% | 0.0e+00 |
| Limivicinus | Oscillospiraceae | +6.60 | 0.76 | 0.15 | 95% | 47% | 0.0e+00 |
| Hominicoprocola | Oscillospiraceae | +6.49 | 1.15 | 0.32 | 95% | 51% | 0.0e+00 |
| PeH17 | CAG-138 | +6.43 | 0.44 | 0.03 | 67% | 11% | 0.0e+00 |
| RUG13077 | CAG-272 | +6.41 | 0.13 | 0.01 | 77% | 13% | 0.0e+00 |
| CAG-273 | CAG-508 | +6.03 | 0.99 | 0.23 | 74% | 27% | 0.0e+00 |
| Faecousia | Oscillospiraceae | +5.93 | 1.37 | 0.24 | 100% | 68% | 0.0e+00 |
| Ruminiclostridium_E | Ruminococcaceae | +5.88 | 0.96 | 0.22 | 83% | 38% | 0.0e+00 |
| CAG-269 | CAG-508 | +5.64 | 1.04 | 0.50 | 87% | 45% | 0.0e+00 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | +5.59 | 0.10 | 0.01 | 75% | 17% | 0.0e+00 |
| Vescimonas | Oscillospiraceae | +5.47 | 1.77 | 0.37 | 98% | 68% | 0.0e+00 |
| Angelakisella | Ruminococcaceae | +5.43 | 0.22 | 0.02 | 61% | 11% | 0.0e+00 |
| Coprococcus_A_121497 | Lachnospiraceae | +5.42 | 0.85 | 0.20 | 70% | 28% | 0.0e+00 |
| Avispirillum | CAG-272 | +5.26 | 0.07 | 0.01 | 62% | 7% | 0.0e+00 |
| Eubacterium_F | Lachnospiraceae | +5.07 | 0.29 | 0.12 | 90% | 45% | 0.0e+00 |

### Top 15 depleted genera (3 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | -2.64 | 0.04 | 0.23 | 24% | 46% | 1.9e-250 |
| Otoolea_134252 | Lachnospiraceae | -1.39 | 0.01 | 0.03 | 14% | 28% | 1.0e-119 |
| Eggerthella | Eggerthellaceae | -1.32 | 0.00 | 0.02 | 15% | 28% | 1.7e-114 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 11.46 | 9.54 | 15.74 | 100% | +0.55 | 1.0e-26 |
| Bacteroides_H | Bacteroidaceae | 10.27 | 8.46 | 15.16 | 100% | +0.09 | 1.9e-62 |
| Faecalibacterium | Ruminococcaceae | 7.85 | 6.28 | 6.39 | 100% | +1.44 | 2.3e-143 |
| Prevotella | Bacteroidaceae | 5.56 | 0.34 | 6.32 | 85% | +2.09 | 4.7e-101 |
| Alistipes_A_871400 | Rikenellaceae | 3.49 | 2.47 | 2.26 | 100% | +2.48 | 0.0e+00 |
| Agathobacter | Lachnospiraceae | 2.76 | 1.47 | 2.95 | 97% | +1.18 | 5.8e-26 |
| Blautia_A_141781 | Lachnospiraceae | 2.40 | 1.93 | 2.92 | 100% | +0.36 | 2.0e-01 |
| Akkermansia | Akkermansiaceae | 2.33 | 0.48 | 2.30 | 86% | +3.70 | 4.1e-278 |
| Parabacteroides_B | Tannerellaceae | 2.20 | 1.63 | 2.54 | 99% | +1.38 | 2.3e-21 |
| Gemmiger_A | Ruminococcaceae | 2.12 | 1.46 | 1.95 | 99% | +2.10 | 2.6e-149 |

## MT2 - Phocaeicola_A-Bacteroides_H type (not distinctive); markers Ruminococcus_B, Otoolea_134252 / Faecalibacterium-poor

n = 6,991 (45.2 % of the cohort). UPF-high (Q4 enriched): OR Q4 vs Q1 1.67 (1.39-2.02), q_BH 7.6e-08, CMH-protocol p 7.4e-08, n 796.

### Top 15 enriched genera (3 discriminating genera enriched in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| Ruminococcus_B | Lachnospiraceae | +2.64 | 0.23 | 0.04 | 46% | 24% | 1.9e-250 |
| Otoolea_134252 | Lachnospiraceae | +1.39 | 0.03 | 0.01 | 28% | 14% | 1.0e-119 |
| Eggerthella | Eggerthellaceae | +1.32 | 0.02 | 0.00 | 28% | 15% | 1.7e-114 |

### Top 15 depleted genera (176 discriminating genera depleted in total)

| genus | family | log2FC | mean % in | mean % out | prev. in | prev. out | q_BH |
|---|---|---|---|---|---|---|---|
| SFMI01 | Aristaeellaceae | -7.22 | 0.29 | 1.79 | 36% | 88% | 0.0e+00 |
| Limivicinus | Oscillospiraceae | -6.60 | 0.15 | 0.76 | 47% | 95% | 0.0e+00 |
| Hominicoprocola | Oscillospiraceae | -6.49 | 0.32 | 1.15 | 51% | 95% | 0.0e+00 |
| PeH17 | CAG-138 | -6.43 | 0.03 | 0.44 | 11% | 67% | 0.0e+00 |
| RUG13077 | CAG-272 | -6.41 | 0.01 | 0.13 | 13% | 77% | 0.0e+00 |
| CAG-273 | CAG-508 | -6.03 | 0.23 | 0.99 | 27% | 74% | 0.0e+00 |
| Faecousia | Oscillospiraceae | -5.93 | 0.24 | 1.37 | 68% | 100% | 0.0e+00 |
| Ruminiclostridium_E | Ruminococcaceae | -5.88 | 0.22 | 0.96 | 38% | 83% | 0.0e+00 |
| CAG-269 | CAG-508 | -5.64 | 0.50 | 1.04 | 45% | 87% | 0.0e+00 |
| Aristaeellaceae (unclassified genus) | Aristaeellaceae | -5.59 | 0.01 | 0.10 | 17% | 75% | 0.0e+00 |
| Vescimonas | Oscillospiraceae | -5.47 | 0.37 | 1.77 | 68% | 98% | 0.0e+00 |
| Angelakisella | Ruminococcaceae | -5.43 | 0.02 | 0.22 | 11% | 61% | 0.0e+00 |
| Coprococcus_A_121497 | Lachnospiraceae | -5.42 | 0.20 | 0.85 | 28% | 70% | 0.0e+00 |
| Avispirillum | CAG-272 | -5.26 | 0.01 | 0.07 | 7% | 62% | 0.0e+00 |
| Eubacterium_F | Lachnospiraceae | -5.07 | 0.12 | 0.29 | 45% | 90% | 0.0e+00 |

### 10 most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)

| genus | family | mean % in | median % in | mean % out | prev. in | log2FC | q_BH |
|---|---|---|---|---|---|---|---|
| Phocaeicola_A | Bacteroidaceae | 15.74 | 12.47 | 11.46 | 96% | -0.55 | 1.0e-26 |
| Bacteroides_H | Bacteroidaceae | 15.16 | 11.87 | 10.27 | 98% | -0.09 | 1.9e-62 |
| Faecalibacterium | Ruminococcaceae | 6.39 | 4.02 | 7.85 | 95% | -1.44 | 2.3e-143 |
| Prevotella | Bacteroidaceae | 6.32 | 0.08 | 5.56 | 73% | -2.09 | 4.7e-101 |
| Agathobacter | Lachnospiraceae | 2.95 | 1.07 | 2.76 | 89% | -1.18 | 5.8e-26 |
| Blautia_A_141781 | Lachnospiraceae | 2.92 | 1.91 | 2.40 | 98% | -0.36 | 2.0e-01 |
| Parabacteroides_B | Tannerellaceae | 2.54 | 1.40 | 2.20 | 90% | -1.38 | 2.3e-21 |
| Akkermansia | Akkermansiaceae | 2.30 | 0.03 | 2.33 | 60% | -3.70 | 4.1e-278 |
| Alistipes_A_871400 | Rikenellaceae | 2.26 | 1.06 | 3.49 | 89% | -2.48 | 0.0e+00 |
| Gemmiger_A | Ruminococcaceae | 1.95 | 0.86 | 2.12 | 87% | -2.10 | 2.6e-149 |
