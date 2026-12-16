# Step 6.2 - enzyme microbiotypes with K extended to 16 (cohort primary)

Why: step 6 returned K* = K_MAX = 8 for the core matrix under both criteria. Here the step-6 fits (K = 1..8, reused unchanged and verified to reproduce the step-6 labels) are extended to K = 9..16 with the same dmn(M, k, seed = 20261211 + k) call for the core (5 ECs), broad (26 ECs) and LPS (10 ECs) matrices; K selection with both criteria on the step-6 selection / hold-out halves (1,183 / 1,272 UPF respondents). Matrix = scoreable ECs only: core 5 of 10 (3.2.1.111, 3.2.1.217, 3.2.1.49, 3.2.1.63, 4.2.2.15 absent from PICRUSt2), LPS 10 of 11 (LpxT absent).

## K* per matrix and criterion

| matrix | criterion | K* (step 6) | best V sel | V sel | p sel | adj p sel | V hold-out | p hold-out | adj p hold-out | Laplace-best K |
|---|---|---|---|---|---|---|---|---|---|---|
| core | four_quartile | **14** (8) | 0.107 | 0.107 | 0.41 |  | 0.104 | 0.37 |  | 9 |
| core | q1_vs_q4 | **9** (8) | 0.152 | 0.146 | 0.13 | 0.027 | 0.087 | 0.78 | 0.59 | 9 |
| broad | four_quartile | **13** (6) | 0.110 | 0.104 | 0.37 |  | 0.104 | 0.25 |  | 16 |
| broad | q1_vs_q4 | **15** (8) | 0.172 | 0.159 | 0.39 |  | 0.189 | 0.063 |  | 16 |
| lps | four_quartile | **14** (4) | 0.112 | 0.101 | 0.58 |  | 0.100 | 0.51 |  | 15 |
| lps | q1_vs_q4 | **15** (8) | 0.162 | 0.162 | 0.35 | 0.21 | 0.145 | 0.49 | 0.69 | 15 |

## Does V plateau?

| matrix | criterion | best V (K) | K at 90 % | K within 1 SE | dV/dK K2-8 | dV/dK K9-16 | V sel K8 -> K16 | hold-out V K8 -> K16 | best hold-out K | K with hold-out p < 0.05 | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| core | four_quartile | 0.107 (14) | 14 | 8 | +0.0087 | +0.0019 | 0.090 -> 0.104 | 0.051 -> 0.095 | 14 | - | plateau: V stops rising after K = 8 (dV/dK over 9-16 = +0.0019 per K; selection-half gain K8->K16 +0.014 < hold-out |V16-V8| 0.044) |
| core | q1_vs_q4 | 0.152 (14) | 9 | 8 | +0.0148 | +0.0010 | 0.125 -> 0.151 | 0.079 -> 0.134 | 14 | - | plateau: V stops rising after K = 8 (dV/dK over 9-16 = +0.0010 per K; selection-half gain K8->K16 +0.026 < hold-out |V16-V8| 0.055) |
| broad | four_quartile | 0.110 (16) | 13 | 10 | +0.0059 | +0.0036 | 0.077 -> 0.110 | 0.082 -> 0.108 | 15 | 12;15 | no plateau: V still rising at K = 16 (dV/dK over 9-16 = +0.0036 per K; selection-half gain K8->K16 +0.033 >= hold-out |V16-V8| 0.026) |
| broad | q1_vs_q4 | 0.172 (16) | 15 | 12 | +0.0121 | +0.0087 | 0.115 -> 0.172 | 0.142 -> 0.169 | 12 | 5;7;9;10;11;12 | no plateau: V still rising at K = 16 (dV/dK over 9-16 = +0.0087 per K; selection-half gain K8->K16 +0.057 >= hold-out |V16-V8| 0.027) |
| lps | four_quartile | 0.112 (16) | 14 | 9 | +0.0027 | +0.0044 | 0.081 -> 0.112 | 0.079 -> 0.107 | 16 | - | no plateau: V still rising at K = 16 (dV/dK over 9-16 = +0.0044 per K; selection-half gain K8->K16 +0.031 >= hold-out |V16-V8| 0.029) |
| lps | q1_vs_q4 | 0.162 (15) | 15 | 10 | +0.0078 | +0.0059 | 0.115 -> 0.161 | 0.138 -> 0.157 | 16 | 7 | no plateau: V still rising at K = 16 (dV/dK over 9-16 = +0.0059 per K; selection-half gain K8->K16 +0.047 >= hold-out |V16-V8| 0.019) |

## mucin core (5 scoreable ECs): every K

| K | Laplace | BIC | components | V 4Q sel | V 4Q hold | p 4Q hold | adj p 4Q hold | V Q1Q4 sel | V Q1Q4 hold | p Q1Q4 hold | adj p Q1Q4 hold | chosen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 293,307 | 293,308 | 1 | 0.000 | 0.000 | 1 |  | 0.000 | 0.000 | 1 |  |  |
| 2 | 283,657 | 283,652 | 2 | 0.034 | 0.057 | 0.24 | 0.29 | 0.010 | 0.066 | 0.095 | 0.094 |  |
| 3 | 281,581 | 281,570 | 3 | 0.050 | 0.023 | 0.97 | 0.98 | 0.046 | 0.017 | 0.91 | 0.87 |  |
| 4 | 280,722 | 280,702 | 4 | 0.036 | 0.037 | 0.83 | 0.91 | 0.071 | 0.068 | 0.39 | 0.48 |  |
| 5 | 280,175 | 280,147 | 5 | 0.048 | 0.044 | 0.83 | 0.79 | 0.080 | 0.062 | 0.65 | 0.69 |  |
| 6 | 279,817 | 279,779 | 6 | 0.062 | 0.052 | 0.81 | 0.79 | 0.054 | 0.051 | 0.89 | 0.9 |  |
| 7 | 279,772 | 279,725 | 7 | 0.076 | 0.053 | 0.91 | 0.91 | 0.088 | 0.074 | 0.75 | 0.71 |  |
| 8 | 279,665 | 279,614 | 8 | 0.090 | 0.051 | 0.98 | 0.92 | 0.125 | 0.079 | 0.78 | 0.65 |  |
| 9 | 279,471 | 279,410 | 9 | 0.090 | 0.067 | 0.83 |  | 0.146 | 0.087 | 0.78 | 0.59 | q1_vs_q4 |
| 10 | 279,495 | 279,426 | 10 | 0.096 | 0.072 | 0.84 |  | 0.134 | 0.092 | 0.8 | 0.67 |  |
| 11 | 279,518 | 279,438 | 11 | 0.092 | 0.075 | 0.86 |  | 0.140 | 0.092 | 0.86 | 0.72 |  |
| 12 | 279,481 | 279,395 | 12 | 0.096 | 0.086 | 0.69 |  | 0.122 | 0.115 | 0.68 | 0.35 |  |
| 13 | 279,588 | 279,493 | 13 | 0.092 | 0.092 | 0.64 |  | 0.132 | 0.119 | 0.71 |  |  |
| 14 | 279,628 | 279,524 | 14 | 0.107 | 0.104 | 0.37 |  | 0.152 | 0.141 | 0.48 |  | four_quartile |
| 15 | 279,611 | 279,500 | 15 | 0.100 | 0.103 | 0.55 |  | 0.134 | 0.116 | 0.81 | 0.42 |  |
| 16 | 279,680 | 279,561 | 16 | 0.104 | 0.095 | 0.87 |  | 0.151 | 0.134 | 0.72 | 0.24 |  |

## mucin broad (26 scoreable core + host-glycan ECs): every K

| K | Laplace | BIC | components | V 4Q sel | V 4Q hold | p 4Q hold | adj p 4Q hold | V Q1Q4 sel | V Q1Q4 hold | p Q1Q4 hold | adj p Q1Q4 hold | chosen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1,363,971 | 1,364,008 | 1 | 0.000 | 0.000 | 1 |  | 0.000 | 0.000 | 1 |  |  |
| 2 | 1,336,963 | 1,337,013 | 2 | 0.037 | 0.042 | 0.53 | 0.72 | 0.045 | 0.044 | 0.27 | 0.32 |  |
| 3 | 1,322,061 | 1,322,124 | 3 | 0.052 | 0.026 | 0.94 | 0.93 | 0.023 | 0.031 | 0.73 | 0.7 |  |
| 4 | 1,315,468 | 1,315,535 | 4 | 0.052 | 0.038 | 0.79 | 0.89 | 0.053 | 0.054 | 0.59 | 0.56 |  |
| 5 | 1,311,031 | 1,311,113 | 5 | 0.059 | 0.067 | 0.14 | 0.3 | 0.075 | 0.138 | 0.017 | 0.05 |  |
| 6 | 1,306,958 | 1,307,045 | 6 | 0.070 | 0.066 | 0.35 | 0.59 | 0.085 | 0.127 | 0.068 | 0.18 |  |
| 7 | 1,304,384 | 1,304,492 | 7 | 0.066 | 0.079 | 0.15 | 0.18 | 0.072 | 0.142 | 0.046 | 0.08 |  |
| 8 | 1,302,688 | 1,302,800 | 8 | 0.077 | 0.082 | 0.22 |  | 0.115 | 0.142 | 0.075 | 0.15 |  |
| 9 | 1,301,594 | 1,301,722 | 9 | 0.079 | 0.094 | 0.085 |  | 0.103 | 0.171 | 0.017 | 0.048 |  |
| 10 | 1,299,711 | 1,299,834 | 10 | 0.091 | 0.101 | 0.066 |  | 0.123 | 0.179 | 0.015 |  |  |
| 11 | 1,298,653 | 1,298,771 | 11 | 0.099 | 0.097 | 0.21 |  | 0.128 | 0.177 | 0.029 |  |  |
| 12 | 1,296,373 | 1,296,484 | 12 | 0.090 | 0.121 | 0.007 |  | 0.134 | 0.195 | 0.012 |  |  |
| 13 | 1,295,503 | 1,295,621 | 13 | 0.104 | 0.104 | 0.25 |  | 0.148 | 0.170 | 0.11 |  | four_quartile |
| 14 | 1,294,797 | 1,294,900 | 14 | 0.106 | 0.105 | 0.35 |  | 0.149 | 0.164 | 0.19 |  |  |
| 15 | 1,294,024 | 1,294,147 | 15 | 0.101 | 0.127 | 0.028 |  | 0.159 | 0.189 | 0.063 |  | q1_vs_q4 |
| 16 | 1,293,085 | 1,293,188 | 16 | 0.110 | 0.108 | 0.49 |  | 0.172 | 0.169 | 0.25 |  |  |

## lipid A / LPS (10 scoreable Lpx ECs): every K

| K | Laplace | BIC | components | V 4Q sel | V 4Q hold | p 4Q hold | adj p 4Q hold | V Q1Q4 sel | V Q1Q4 hold | p Q1Q4 hold | adj p Q1Q4 hold | chosen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 584,301 | 584,298 | 1 | 0.000 | 0.000 | 1 |  | 0.000 | 0.000 | 1 |  |  |
| 2 | 551,376 | 551,356 | 2 | 0.063 | 0.045 | 0.47 | 0.45 | 0.063 | 0.005 | 0.91 | 0.75 |  |
| 3 | 544,503 | 544,458 | 3 | 0.056 | 0.049 | 0.42 | 0.32 | 0.069 | 0.015 | 0.93 | 0.89 |  |
| 4 | 541,174 | 541,105 | 4 | 0.076 | 0.054 | 0.26 | 0.21 | 0.093 | 0.042 | 0.77 | 0.91 |  |
| 5 | 539,206 | 539,115 | 5 | 0.073 | 0.053 | 0.54 | 0.51 | 0.079 | 0.058 | 0.71 | 0.8 |  |
| 6 | 537,692 | 537,582 | 6 | 0.068 | 0.056 | 0.69 | 0.63 | 0.102 | 0.076 | 0.59 | 0.44 |  |
| 7 | 534,651 | 534,515 | 7 | 0.071 | 0.086 | 0.058 | 0.04 | 0.096 | 0.146 | 0.034 | 0.011 |  |
| 8 | 533,547 | 533,391 | 8 | 0.081 | 0.079 | 0.31 |  | 0.115 | 0.138 | 0.096 | 0.027 |  |
| 9 | 532,049 | 531,865 | 9 | 0.091 | 0.093 | 0.1 |  | 0.117 | 0.152 | 0.063 | 0.016 |  |
| 10 | 531,035 | 530,826 | 10 | 0.076 | 0.090 | 0.28 |  | 0.128 | 0.152 | 0.098 | 0.014 |  |
| 11 | 530,065 | 529,834 | 11 | 0.080 | 0.096 | 0.25 |  | 0.120 | 0.139 | 0.26 | 0.14 |  |
| 12 | 529,257 | 529,011 | 12 | 0.085 | 0.090 | 0.56 |  | 0.142 | 0.135 | 0.4 | 0.19 |  |
| 13 | 529,016 | 528,737 | 13 | 0.090 | 0.085 | 0.84 |  | 0.135 | 0.124 | 0.63 | 0.86 |  |
| 14 | 528,151 | 527,867 | 14 | 0.101 | 0.100 | 0.51 |  | 0.128 | 0.145 | 0.42 |  | four_quartile |
| 15 | 527,750 | 527,442 | 15 | 0.107 | 0.105 | 0.46 |  | 0.162 | 0.145 | 0.49 | 0.69 | q1_vs_q4 |
| 16 | 527,807 | 527,480 | 16 | 0.112 | 0.107 | 0.52 |  | 0.161 | 0.157 | 0.4 |  |  |

## Components at the extended K*

### mucin core (5 scoreable ECs), K* = 14 (four_quartile); components ordered by median score

| component | n | % | median mucin_core_score | mean Bacteroides_H share | median posterior | % posterior < 0.8 | % UPF-low / neutral | top genera |
|---|---|---|---|---|---|---|---|---|
| EM14 | 41 | 0.4 | 1,708 | 3% | 0.999 | 12.2 | 7 / 93 | Stenotrophomonas_A_615274 33%; Acinetobacter 9%; Escherichia 7% |
| EM10 | 297 | 3.3 | 2,695 | 12% | 0.968 | 24.9 | 28 / 72 | Bacteroides_H_857956 12%; Stenotrophomonas_A_615274 7%; Prevotella 6% |
| EM6 | 454 | 5.0 | 3,835 | 14% | 0.683 | 75.6 | 37 / 63 | Bacteroides_H_857956 14%; Akkermansia 10%; Prevotella 7% |
| EM7 | 439 | 4.8 | 5,044 | 29% | 0.533 | 98.2 | 41 / 59 | Bacteroides_H_857956 29%; Phocaeicola_A 13%; Parabacteroides_B_862066 6% |
| EM5 | 453 | 5.0 | 5,424 | 24% | 0.482 | 100.0 | 24 / 76 | Bacteroides_H_857956 24%; Phocaeicola_A 14%; Prevotella 10% |
| EM9 | 435 | 4.8 | 6,543 | 19% | 0.829 | 45.3 | 10 / 90 | Prevotella 35%; Bacteroides_H_857956 19%; Phocaeicola_A 8% |
| EM13 | 194 | 2.1 | 6,811 | 22% | 0.900 | 39.7 | 11 / 89 | Prevotella 26%; Bacteroides_H_857956 22%; Phocaeicola_A 18% |
| EM2 | 1,962 | 21.5 | 7,312 | 39% | 0.672 | 76.4 | 36 / 64 | Bacteroides_H_857956 39%; Phocaeicola_A 15%; Akkermansia 7% |
| EM4 | 735 | 8.1 | 7,586 | 37% | 0.570 | 98.2 | 18 / 82 | Bacteroides_H_857956 37%; Phocaeicola_A 22%; Prevotella 6% |
| EM8 | 441 | 4.8 | 8,201 | 24% | 0.709 | 61.9 | 39 / 61 | Akkermansia 31%; Bacteroides_H_857956 24%; Phocaeicola_A 7% |
| EM12 | 77 | 0.8 | 8,915 | 50% | 0.378 | 100.0 | 30 / 70 | Bacteroides_H_857956 50%; Phocaeicola_A 13%; Prevotella 7% |
| EM1 | 2,389 | 26.2 | 9,201 | 53% | 0.766 | 57.6 | 17 / 83 | Bacteroides_H_857956 53%; Phocaeicola_A 19%; Parabacteroides_B_862066 5% |
| EM11 | 302 | 3.3 | 10,144 | 42% | 0.709 | 66.9 | 16 / 84 | Bacteroides_H_857956 42%; Phocaeicola_A 31%; Paraprevotella 5% |
| EM3 | 908 | 9.9 | 12,427 | 72% | 0.873 | 38.2 | 7 / 93 | Bacteroides_H_857956 72%; Phocaeicola_A 13%; Parabacteroides_B_862066 3% |

### mucin core (5 scoreable ECs), K* = 9 (q1_vs_q4); components ordered by median score

| component | n | % | median mucin_core_score | mean Bacteroides_H share | median posterior | % posterior < 0.8 | % UPF-low / neutral | top genera |
|---|---|---|---|---|---|---|---|---|
| EM9 | 52 | 0.6 | 1,709 | 4% | 0.999 | 15.4 | 10 / 90 | Stenotrophomonas_A_615274 35%; Acinetobacter 9%; Pseudomonas_E_647464 8% |
| EM6 | 423 | 4.6 | 2,933 | 13% | 0.982 | 22.2 | 32 / 68 | Bacteroides_H_857956 13%; Prevotella 7%; Blautia_A_141781 6% |
| EM3 | 1,237 | 13.6 | 5,299 | 22% | 0.816 | 46.5 | 37 / 63 | Bacteroides_H_857956 22%; Akkermansia 15%; Phocaeicola_A 9% |
| EM8 | 248 | 2.7 | 6,495 | 22% | 0.862 | 42.3 | 13 / 87 | Prevotella 24%; Bacteroides_H_857956 22%; Phocaeicola_A 18% |
| EM7 | 439 | 4.8 | 6,630 | 19% | 0.840 | 43.5 | 10 / 90 | Prevotella 35%; Bacteroides_H_857956 19%; Phocaeicola_A 8% |
| EM1 | 2,477 | 27.1 | 7,120 | 38% | 0.784 | 54.0 | 35 / 65 | Bacteroides_H_857956 38%; Phocaeicola_A 15%; Akkermansia 6% |
| EM5 | 904 | 9.9 | 8,522 | 39% | 0.763 | 58.2 | 17 / 83 | Bacteroides_H_857956 39%; Phocaeicola_A 26%; Prevotella 6% |
| EM2 | 2,379 | 26.1 | 9,084 | 53% | 0.778 | 54.9 | 18 / 82 | Bacteroides_H_857956 53%; Phocaeicola_A 19%; Parabacteroides_B_862066 5% |
| EM4 | 968 | 10.6 | 12,334 | 72% | 0.882 | 37.1 | 7 / 93 | Bacteroides_H_857956 72%; Phocaeicola_A 13%; Parabacteroides_B_862066 3% |

### mucin broad (26 scoreable core + host-glycan ECs), K* = 13 (four_quartile); components ordered by median score

| component | n | % | median mucin_broad_score | mean Bacteroides_H share | median posterior | % posterior < 0.8 | % UPF-low / neutral | top genera |
|---|---|---|---|---|---|---|---|---|
| EM12 | 412 | 4.5 | 6,188 | 11% | 1.000 | 6.8 | 23 / 77 | Bacteroides_H_857956 11%; Stenotrophomonas_A_615274 10%; Prevotella 7% |
| EM8 | 576 | 6.3 | 8,854 | 11% | 0.999 | 11.5 | 29 / 71 | Bacteroides_H_857956 11%; Blautia_A_141781 10%; Agathobacter_164117 7% |
| EM4 | 852 | 9.3 | 10,855 | 20% | 0.978 | 18.4 | 45 / 55 | Bacteroides_H_857956 20%; Phocaeicola_A 9%; Blautia_A_141781 5% |
| EM9 | 511 | 5.6 | 11,350 | 33% | 0.974 | 23.9 | 10 / 90 | Bacteroides_H_857956 33%; Phocaeicola_A 10%; Agathobacter_164117 8% |
| EM3 | 876 | 9.6 | 12,222 | 20% | 0.984 | 19.3 | 23 / 77 | Bacteroides_H_857956 20%; Prevotella 18%; Phocaeicola_A 16% |
| EM1 | 1,601 | 17.5 | 13,506 | 35% | 0.974 | 20.9 | 36 / 64 | Bacteroides_H_857956 35%; Phocaeicola_A 15%; Parabacteroides_B_862066 5% |
| EM7 | 602 | 6.6 | 14,157 | 47% | 0.979 | 21.9 | 17 / 83 | Bacteroides_H_857956 47%; Phocaeicola_A 11%; Blautia_A_141781 4% |
| EM2 | 1,064 | 11.7 | 16,884 | 56% | 0.979 | 20.0 | 19 / 81 | Bacteroides_H_857956 56%; Phocaeicola_A 11%; Parabacteroides_B_862066 5% |
| EM5 | 797 | 8.7 | 17,445 | 37% | 0.969 | 24.5 | 18 / 82 | Bacteroides_H_857956 37%; Phocaeicola_A 31%; Parabacteroides_B_862066 6% |
| EM11 | 466 | 5.1 | 18,265 | 29% | 1.000 | 9.4 | 27 / 73 | Akkermansia 34%; Bacteroides_H_857956 29%; Phocaeicola_A 8% |
| EM10 | 465 | 5.1 | 18,571 | 60% | 0.992 | 13.5 | 11 / 89 | Bacteroides_H_857956 60%; Phocaeicola_A 14%; Parabacteroides_B_862066 4% |
| EM13 | 246 | 2.7 | 19,317 | 68% | 1.000 | 9.3 | 9 / 91 | Bacteroides_H_857956 68%; Phocaeicola_A 11%; Parabacteroides_B_862066 3% |
| EM6 | 659 | 7.2 | 21,711 | 72% | 0.999 | 12.9 | 9 / 91 | Bacteroides_H_857956 72%; Phocaeicola_A 9%; Parabacteroides_B_862066 4% |

### mucin broad (26 scoreable core + host-glycan ECs), K* = 15 (q1_vs_q4); components ordered by median score

| component | n | % | median mucin_broad_score | mean Bacteroides_H share | median posterior | % posterior < 0.8 | % UPF-low / neutral | top genera |
|---|---|---|---|---|---|---|---|---|
| EM14 | 388 | 4.3 | 5,962 | 11% | 1.000 | 6.7 | 23 / 77 | Bacteroides_H_857956 11%; Stenotrophomonas_A_615274 11%; Prevotella 7% |
| EM7 | 503 | 5.5 | 8,655 | 9% | 0.999 | 13.5 | 32 / 68 | Blautia_A_141781 10%; Bacteroides_H_857956 9%; Agathobacter_164117 6% |
| EM11 | 400 | 4.4 | 10,524 | 27% | 0.980 | 21.0 | 8 / 92 | Bacteroides_H_857956 27%; Agathobacter_164117 10%; Phocaeicola_A 10% |
| EM3 | 872 | 9.6 | 10,950 | 21% | 0.978 | 20.4 | 44 / 56 | Bacteroides_H_857956 21%; Phocaeicola_A 9%; Blautia_A_141781 5% |
| EM4 | 854 | 9.4 | 12,230 | 20% | 0.983 | 20.6 | 22 / 78 | Bacteroides_H_857956 20%; Prevotella 18%; Phocaeicola_A 15% |
| EM5 | 866 | 9.5 | 13,208 | 41% | 0.957 | 24.1 | 24 / 76 | Bacteroides_H_857956 41%; Phocaeicola_A 11%; Blautia_A_141781 5% |
| EM2 | 1,045 | 11.4 | 13,345 | 29% | 0.947 | 27.8 | 40 / 60 | Bacteroides_H_857956 29%; Phocaeicola_A 17%; Parabacteroides_B_862066 6% |
| EM13 | 399 | 4.4 | 14,445 | 50% | 0.990 | 18.5 | 19 / 81 | Bacteroides_H_857956 50%; Phocaeicola_A 11%; Parabacteroides_B_862066 4% |
| EM1 | 1,088 | 11.9 | 15,983 | 50% | 0.955 | 24.3 | 22 / 78 | Bacteroides_H_857956 50%; Phocaeicola_A 13%; Parabacteroides_B_862066 5% |
| EM6 | 723 | 7.9 | 17,943 | 39% | 0.969 | 25.4 | 17 / 83 | Bacteroides_H_857956 39%; Phocaeicola_A 30%; Parabacteroides_B_862066 6% |
| EM12 | 403 | 4.4 | 18,785 | 28% | 1.000 | 12.7 | 25 / 75 | Akkermansia 37%; Bacteroides_H_857956 28%; Phocaeicola_A 7% |
| EM9 | 460 | 5.0 | 18,884 | 60% | 0.992 | 17.6 | 10 / 90 | Bacteroides_H_857956 60%; Phocaeicola_A 14%; Parabacteroides_B_862066 4% |
| EM8 | 499 | 5.5 | 19,318 | 68% | 0.967 | 23.0 | 13 / 87 | Bacteroides_H_857956 68%; Phocaeicola_A 9%; Parabacteroides_B_862066 4% |
| EM15 | 201 | 2.2 | 20,145 | 70% | 1.000 | 6.5 | 8 / 92 | Bacteroides_H_857956 70%; Phocaeicola_A 10%; Parabacteroides_B_862066 3% |
| EM10 | 426 | 4.7 | 22,463 | 73% | 0.993 | 18.8 | 9 / 91 | Bacteroides_H_857956 73%; Phocaeicola_A 9%; Parabacteroides_B_862066 4% |

### lipid A / LPS (10 scoreable Lpx ECs), K* = 14 (four_quartile); components ordered by median score

| component | n | % | median lps_score | mean Bacteroides_H share | median posterior | % posterior < 0.8 | % UPF-low / neutral | top genera |
|---|---|---|---|---|---|---|---|---|
| EM7 | 405 | 4.4 | 3,026 | 35% | 0.999 | 8.9 | 18 / 82 | Bacteroides_H_857956 35%; Phocaeicola_A 12%; Prevotella 6% |
| EM11 | 258 | 2.8 | 3,112 | 14% | 1.000 | 10.5 | 22 / 78 | Bacteroides_H_857956 14%; Dialister_37762 9%; Faecalibacillus 7% |
| EM4 | 1,026 | 11.2 | 4,168 | 39% | 0.982 | 19.9 | 21 / 79 | Bacteroides_H_857956 39%; Phocaeicola_A 14%; Prevotella 8% |
| EM9 | 295 | 3.2 | 4,956 | 16% | 0.990 | 15.3 | 30 / 70 | Akkermansia 23%; Dialister_37762 17%; Bacteroides_H_857956 16% |
| EM5 | 971 | 10.6 | 5,012 | 27% | 0.952 | 24.7 | 30 / 70 | Bacteroides_H_857956 27%; Prevotella 9%; Dialister_37762 8% |
| EM6 | 605 | 6.6 | 5,238 | 38% | 0.992 | 17.4 | 31 / 69 | Bacteroides_H_857956 38%; Phocaeicola_A 14%; Parabacteroides_B_862066 7% |
| EM2 | 1,446 | 15.8 | 5,386 | 44% | 0.932 | 29.6 | 16 / 84 | Bacteroides_H_857956 44%; Phocaeicola_A 16%; Prevotella 10% |
| EM1 | 1,538 | 16.9 | 5,403 | 35% | 0.914 | 31.2 | 29 / 71 | Bacteroides_H_857956 35%; Phocaeicola_A 11%; Alistipes_A_871400 10% |
| EM10 | 291 | 3.2 | 5,819 | 35% | 1.000 | 9.6 | 40 / 60 | Bacteroides_H_857956 35%; Phocaeicola_A 10%; Alistipes_A_871400 6% |
| EM8 | 353 | 3.9 | 5,943 | 31% | 0.996 | 15.3 | 29 / 71 | Bacteroides_H_857956 31%; Phocaeicola_A 10%; Alistipes_A_871400 9% |
| EM13 | 187 | 2.0 | 6,635 | 13% | 0.999 | 13.4 | 45 / 55 | Bacteroides_H_857956 13%; Pseudomonas_E_647464 13%; Pseudomonas_B_650326 9% |
| EM3 | 1,342 | 14.7 | 6,919 | 48% | 0.993 | 14.4 | 10 / 90 | Bacteroides_H_857956 48%; Phocaeicola_A 14%; Prevotella 12% |
| EM12 | 230 | 2.5 | 7,045 | 13% | 1.000 | 1.7 | 37 / 63 | Escherichia 20%; Bacteroides_H_857956 13%; Proteus 11% |
| EM14 | 180 | 2.0 | 8,086 | 8% | 1.000 | 7.8 | 42 / 58 | Acinetobacter 30%; Comamonas_F_589250 21%; Stenotrophomonas_A_615274 18% |

### lipid A / LPS (10 scoreable Lpx ECs), K* = 15 (q1_vs_q4); components ordered by median score

| component | n | % | median lps_score | mean Bacteroides_H share | median posterior | % posterior < 0.8 | % UPF-low / neutral | top genera |
|---|---|---|---|---|---|---|---|---|
| EM8 | 349 | 3.8 | 2,722 | 34% | 0.999 | 10.0 | 18 / 82 | Bacteroides_H_857956 34%; Phocaeicola_A 11%; Parabacteroides_B_862066 6% |
| EM12 | 262 | 2.9 | 4,021 | 12% | 1.000 | 11.1 | 23 / 77 | Bacteroides_H_857956 12%; Dialister_37762 8%; Faecalibacillus 7% |
| EM5 | 808 | 8.9 | 4,043 | 40% | 0.983 | 21.5 | 19 / 81 | Bacteroides_H_857956 40%; Phocaeicola_A 14%; Prevotella 7% |
| EM4 | 910 | 10.0 | 4,805 | 28% | 0.945 | 25.9 | 29 / 71 | Bacteroides_H_857956 28%; Dialister_37762 9%; Alistipes_A_871400 8% |
| EM9 | 337 | 3.7 | 4,965 | 18% | 0.993 | 15.4 | 33 / 67 | Akkermansia 21%; Bacteroides_H_857956 18%; Dialister_37762 16% |
| EM3 | 1,326 | 14.5 | 5,061 | 43% | 0.941 | 28.7 | 17 / 83 | Bacteroides_H_857956 43%; Phocaeicola_A 16%; Prevotella 9% |
| EM10 | 327 | 3.6 | 5,096 | 36% | 0.999 | 10.4 | 37 / 63 | Bacteroides_H_857956 36%; Phocaeicola_A 13%; Alistipes_A_871400 7% |
| EM6 | 662 | 7.3 | 5,257 | 40% | 0.948 | 28.7 | 30 / 70 | Bacteroides_H_857956 40%; Phocaeicola_A 14%; Alistipes_A_871400 7% |
| EM2 | 1,327 | 14.5 | 5,581 | 35% | 0.918 | 31.7 | 29 / 71 | Bacteroides_H_857956 35%; Phocaeicola_A 11%; Alistipes_A_871400 10% |
| EM14 | 158 | 1.7 | 5,793 | 23% | 0.992 | 25.3 | 22 / 78 | Prevotella 26%; Bacteroides_H_857956 23%; Phocaeicola_A 7% |
| EM7 | 353 | 3.9 | 5,834 | 30% | 0.998 | 13.9 | 30 / 70 | Bacteroides_H_857956 30%; Phocaeicola_A 10%; Alistipes_A_871400 9% |
| EM11 | 334 | 3.7 | 6,142 | 26% | 0.999 | 9.6 | 43 / 57 | Bacteroides_H_857956 26%; Phocaeicola_A 7%; Escherichia 6% |
| EM1 | 1,578 | 17.3 | 6,741 | 47% | 0.994 | 15.4 | 10 / 90 | Bacteroides_H_857956 47%; Phocaeicola_A 14%; Prevotella 13% |
| EM15 | 169 | 1.9 | 7,332 | 10% | 1.000 | 2.4 | 38 / 62 | Escherichia 23%; Proteus 12%; Hafnia_729497 10% |
| EM13 | 227 | 2.5 | 8,062 | 9% | 1.000 | 7.9 | 44 / 56 | Acinetobacter 27%; Comamonas_F_589250 20%; Stenotrophomonas_A_615274 18% |

## Continuum check (component_gradient.csv)

Per K the components are ordered by their median set score; `spearman_rank_vs_bacteroides_share` is the Spearman correlation of that rank with the component's mean Bacteroides_H share (components with n >= 30), `iqr_overlaps_next` whether adjacent components' score IQRs overlap.

| matrix | K | components (n >= 30) | rho(rank, Bacteroides_H share) | adjacent IQRs overlapping | mean posterior (weighted) |
|---|---|---|---|---|---|
| core | 2 | 2 of 2 |  | 1 of 1 | 0.956 |
| core | 4 | 4 of 4 | +1.00 | 2 of 3 | 0.842 |
| core | 8 | 8 of 8 | +0.95 | 4 of 7 | 0.760 |
| core | 12 | 12 of 12 | +0.86 | 9 of 11 | 0.715 |
| core | 16 | 15 of 16 | +0.78 | 14 of 15 | 0.631 |
| broad | 2 | 2 of 2 |  | 0 of 1 | 0.974 |
| broad | 4 | 4 of 4 | +1.00 | 1 of 3 | 0.950 |
| broad | 8 | 8 of 8 | +0.93 | 6 of 7 | 0.921 |
| broad | 12 | 12 of 12 | +0.83 | 11 of 11 | 0.907 |
| broad | 16 | 16 of 16 | +0.73 | 15 of 15 | 0.900 |
| lps | 2 | 2 of 2 |  | 1 of 1 | 0.983 |
| lps | 4 | 4 of 4 | +0.20 | 3 of 3 | 0.933 |
| lps | 8 | 8 of 8 | -0.40 | 7 of 7 | 0.907 |
| lps | 12 | 12 of 12 | -0.38 | 11 of 11 | 0.904 |
| lps | 16 | 16 of 16 | -0.14 | 15 of 15 | 0.882 |

## ARI against the genus clusterings (every K; K* marked)

| matrix | K | K* of | genus microbiotype | genus DMM K = 2 | genus DMM K = 4 | genus DMM K = 10 | Phenograph |
|---|---|---|---|---|---|---|---|
| core | 1 |  | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| core | 2 |  | 0.022 | 0.003 | 0.079 | 0.036 | 0.021 |
| core | 3 |  | 0.027 | 0.031 | 0.095 | 0.061 | 0.030 |
| core | 4 |  | 0.014 | 0.044 | 0.096 | 0.069 | 0.036 |
| core | 5 |  | 0.005 | 0.041 | 0.099 | 0.070 | 0.034 |
| core | 6 |  | 0.002 | 0.036 | 0.101 | 0.068 | 0.034 |
| core | 7 |  | 0.006 | 0.030 | 0.092 | 0.069 | 0.034 |
| core | 8 |  | 0.005 | 0.029 | 0.094 | 0.070 | 0.034 |
| core | 9 | q1_vs_q4 | 0.000 | 0.031 | 0.094 | 0.070 | 0.032 |
| core | 10 |  | 0.004 | 0.027 | 0.086 | 0.068 | 0.033 |
| core | 11 |  | 0.010 | 0.023 | 0.082 | 0.070 | 0.031 |
| core | 12 |  | 0.008 | 0.025 | 0.083 | 0.069 | 0.032 |
| core | 13 |  | 0.009 | 0.023 | 0.078 | 0.069 | 0.032 |
| core | 14 | four_quartile | 0.011 | 0.025 | 0.087 | 0.072 | 0.033 |
| core | 15 |  | 0.013 | 0.022 | 0.079 | 0.068 | 0.032 |
| core | 16 |  | 0.016 | 0.020 | 0.077 | 0.071 | 0.032 |
| broad | 1 |  | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| broad | 2 |  | 0.025 | 0.001 | 0.068 | 0.041 | 0.015 |
| broad | 3 |  | 0.017 | 0.084 | 0.109 | 0.085 | 0.045 |
| broad | 4 |  | 0.007 | 0.074 | 0.098 | 0.078 | 0.045 |
| broad | 5 |  | -0.008 | 0.061 | 0.086 | 0.070 | 0.041 |
| broad | 6 |  | -0.002 | 0.044 | 0.071 | 0.074 | 0.037 |
| broad | 7 |  | -0.001 | 0.041 | 0.070 | 0.074 | 0.037 |
| broad | 8 |  | 0.001 | 0.046 | 0.072 | 0.079 | 0.040 |
| broad | 9 |  | -0.002 | 0.032 | 0.064 | 0.073 | 0.034 |
| broad | 10 |  | -0.001 | 0.040 | 0.068 | 0.078 | 0.039 |
| broad | 11 |  | -0.001 | 0.039 | 0.067 | 0.076 | 0.039 |
| broad | 12 |  | 0.000 | 0.037 | 0.068 | 0.082 | 0.042 |
| broad | 13 | four_quartile | -0.002 | 0.038 | 0.068 | 0.081 | 0.043 |
| broad | 14 |  | 0.000 | 0.035 | 0.063 | 0.078 | 0.041 |
| broad | 15 | q1_vs_q4 | 0.000 | 0.031 | 0.061 | 0.079 | 0.039 |
| broad | 16 |  | 0.000 | 0.030 | 0.061 | 0.078 | 0.040 |
| lps | 1 |  | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| lps | 2 |  | 0.051 | 0.011 | 0.039 | 0.027 | 0.018 |
| lps | 3 |  | 0.022 | 0.025 | 0.052 | 0.039 | 0.022 |
| lps | 4 |  | 0.017 | 0.019 | 0.043 | 0.038 | 0.019 |
| lps | 5 |  | 0.017 | 0.020 | 0.043 | 0.043 | 0.022 |
| lps | 6 |  | 0.018 | 0.020 | 0.040 | 0.043 | 0.022 |
| lps | 7 |  | 0.018 | 0.020 | 0.041 | 0.040 | 0.021 |
| lps | 8 |  | 0.019 | 0.022 | 0.040 | 0.044 | 0.023 |
| lps | 9 |  | 0.021 | 0.018 | 0.035 | 0.042 | 0.022 |
| lps | 10 |  | 0.012 | 0.016 | 0.035 | 0.039 | 0.020 |
| lps | 11 |  | 0.013 | 0.015 | 0.033 | 0.040 | 0.021 |
| lps | 12 |  | 0.016 | 0.014 | 0.030 | 0.038 | 0.021 |
| lps | 13 |  | 0.014 | 0.014 | 0.030 | 0.039 | 0.020 |
| lps | 14 | four_quartile | 0.015 | 0.013 | 0.028 | 0.037 | 0.021 |
| lps | 15 | q1_vs_q4 | 0.018 | 0.013 | 0.026 | 0.038 | 0.021 |
| lps | 16 |  | 0.016 | 0.012 | 0.027 | 0.037 | 0.021 |

Codebook: 19 populated variables, 0 empty.

## Outputs

- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6.2-enzyme-microbiotypes-extended-K/dmm_<matrix>/ (fits K = 1..16; counts.tsv sample-level)
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6.2-enzyme-microbiotypes-extended-K/assignments_enzyme_all_K_extended.csv (+ _broad, _lps; sample-level, cluster only)
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6.2-enzyme-microbiotypes-extended-K/enzyme_microbiotypes_extended.csv (sample-level, cluster only)
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6.2-enzyme-microbiotypes-extended-K/k_selection_extended.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6.2-enzyme-microbiotypes-extended-K/k_star_extended.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6.2-enzyme-microbiotypes-extended-K/plateau_assessment.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6.2-enzyme-microbiotypes-extended-K/component_profiles_extended.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6.2-enzyme-microbiotypes-extended-K/component_gradient.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6.2-enzyme-microbiotypes-extended-K/crosstab_vs_genus_microbiotypes_extended.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6.2-enzyme-microbiotypes-extended-K/ari_vs_genus_clusterings_extended.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6.2-enzyme-microbiotypes-extended-K/k_selection_extended.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6.2-enzyme-microbiotypes-extended-K/tumap_enzyme_microbiotypes_extended.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6.2-enzyme-microbiotypes-extended-K/component_gradient.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6.2-enzyme-microbiotypes-extended-K/posterior_by_K.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6.2-enzyme-microbiotypes-extended-K/panels
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6.2-enzyme-microbiotypes-extended-K/variable_codebook.md
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6.2-enzyme-microbiotypes-extended-K/commands.sh
