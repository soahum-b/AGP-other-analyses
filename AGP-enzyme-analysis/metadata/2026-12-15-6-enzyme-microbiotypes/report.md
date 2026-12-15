# Step 6 - enzyme microbiotypes (DMM on the enzyme EC count matrices; cohort primary)

DMM (R 4.5.0 DirichletMultinomial, dmm_enzyme.R adapted from AGP step 23; seed 20261211 + K; K = 1..8) on the rounded per-sample copies of: core = 5 ECs, broad = 26 ECs, LPS = 10 ECs. Matrix = scoreable ECs only: core 5 of 10 (3.2.1.111, 3.2.1.217, 3.2.1.49, 3.2.1.63, 4.2.2.15 absent from PICRUSt2), LPS 10 of 11 (LpxT absent).

K selection on the UPF respondents (within-protocol UPF quartile, known year bin, covariates present): n = 2,455; selection half 1,183, hold-out half 1,272 (numpy default_rng(20261211)). Primary criterion: Cramer's V of component x quartile over Q1-Q4; sensitivity: V of component x (Q1 vs Q4) (step 25). Rule: smallest K > 1 with V >= 90% of the best selection-half V. Adjusted p: multinomial LR test of the quartile term with ffq_protocol, year bin, bloom %, log10 depth and sample NSTI.

## K* per matrix and criterion

| matrix | criterion | K* | best V (sel) | V sel | p sel | adj p sel | V hold-out | p hold-out | adj p hold-out | Laplace | Laplace-best K |
|---|---|---|---|---|---|---|---|---|---|---|---|
| core | four_quartile | **8** (= K_MAX) | 0.090 | 0.090 | 0.12 | 0.12 | 0.051 | 0.98 | 0.92 | 279,665 | 8 |
| core | q1_vs_q4 | **8** (= K_MAX) | 0.125 | 0.125 | 0.23 | 0.37 | 0.079 | 0.78 | 0.65 | 279,665 | 8 |
| broad | four_quartile | **6** | 0.077 | 0.070 | 0.31 | 0.56 | 0.066 | 0.35 | 0.59 | 1,306,958 | 8 |
| broad | q1_vs_q4 | **8** (= K_MAX) | 0.115 | 0.115 | 0.35 | 0.75 | 0.142 | 0.075 | 0.15 | 1,302,688 | 8 |
| lps | four_quartile | **4** | 0.081 | 0.076 | 0.014 | 0.0085 | 0.054 | 0.26 | 0.21 | 541,174 | 8 |
| lps | q1_vs_q4 | **8** (= K_MAX) | 0.115 | 0.115 | 0.36 | 0.22 | 0.138 | 0.096 | 0.027 | 533,547 | 8 |

K* = K_MAX (8) for: core / four_quartile, core / q1_vs_q4, broad / q1_vs_q4, lps / q1_vs_q4. Where K* sits at the boundary the selection-half V has not plateaued within K = 1..8 and the rule returns the largest K tested, not an optimum; the hold-out V and p (and the adjusted p) say whether the chosen solution carries any UPF signal at all. A selection-half chi-square p > 0.05 at every K means no K aligns with the quartiles.

## mucin core (5 scoreable ECs): every K

| K | Laplace | BIC | components | V 4Q sel | V 4Q hold | adj p 4Q sel | adj p 4Q hold | V Q1Q4 sel | V Q1Q4 hold | adj p Q1Q4 sel | adj p Q1Q4 hold | chosen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 293,307 | 293,308 | 1 | 0.000 | 0.000 |  |  | 0.000 | 0.000 |  |  |  |
| 2 | 283,657 | 283,652 | 2 | 0.034 | 0.057 | 0.71 | 0.29 | 0.010 | 0.066 | 0.91 | 0.094 |  |
| 3 | 281,581 | 281,570 | 3 | 0.050 | 0.023 | 0.5 | 0.98 | 0.046 | 0.017 | 0.77 | 0.87 |  |
| 4 | 280,722 | 280,702 | 4 | 0.036 | 0.037 | 0.93 | 0.91 | 0.071 | 0.068 | 0.38 | 0.48 |  |
| 5 | 280,175 | 280,147 | 5 | 0.048 | 0.044 | 0.74 | 0.79 | 0.080 | 0.062 | 0.48 | 0.69 |  |
| 6 | 279,817 | 279,779 | 6 | 0.062 | 0.052 | 0.32 | 0.79 | 0.054 | 0.051 | 0.59 | 0.9 |  |
| 7 | 279,772 | 279,725 | 7 | 0.076 | 0.053 | 0.26 | 0.91 | 0.088 | 0.074 | 0.39 | 0.71 |  |
| 8 | 279,665 | 279,614 | 8 | 0.090 | 0.051 | 0.12 | 0.92 | 0.125 | 0.079 | 0.37 | 0.65 | four_quartile, q1_vs_q4 |

## mucin broad (26 scoreable core + host-glycan ECs): every K

| K | Laplace | BIC | components | V 4Q sel | V 4Q hold | adj p 4Q sel | adj p 4Q hold | V Q1Q4 sel | V Q1Q4 hold | adj p Q1Q4 sel | adj p Q1Q4 hold | chosen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1,363,971 | 1,364,008 | 1 | 0.000 | 0.000 |  |  | 0.000 | 0.000 |  |  |  |
| 2 | 1,336,963 | 1,337,013 | 2 | 0.037 | 0.042 | 0.79 | 0.72 | 0.045 | 0.044 | 0.44 | 0.32 |  |
| 3 | 1,322,061 | 1,322,124 | 3 | 0.052 | 0.026 | 0.39 | 0.93 | 0.023 | 0.031 | 0.99 | 0.7 |  |
| 4 | 1,315,468 | 1,315,535 | 4 | 0.052 | 0.038 | 0.42 | 0.89 | 0.053 | 0.054 | 0.84 | 0.56 |  |
| 5 | 1,311,031 | 1,311,113 | 5 | 0.059 | 0.067 | 0.72 | 0.3 | 0.075 | 0.138 | 0.86 | 0.05 |  |
| 6 | 1,306,958 | 1,307,045 | 6 | 0.070 | 0.066 | 0.56 | 0.59 | 0.085 | 0.127 | 0.72 | 0.18 | four_quartile |
| 7 | 1,304,384 | 1,304,492 | 7 | 0.066 | 0.079 | 0.76 | 0.18 | 0.072 | 0.142 | 0.97 | 0.08 |  |
| 8 | 1,302,688 | 1,302,800 | 8 | 0.077 | 0.082 | 0.67 |  | 0.115 | 0.142 | 0.75 | 0.15 | q1_vs_q4 |

## lipid A / LPS (10 scoreable Lpx ECs): every K

| K | Laplace | BIC | components | V 4Q sel | V 4Q hold | adj p 4Q sel | adj p 4Q hold | V Q1Q4 sel | V Q1Q4 hold | adj p Q1Q4 sel | adj p Q1Q4 hold | chosen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 584,301 | 584,298 | 1 | 0.000 | 0.000 |  |  | 0.000 | 0.000 |  |  |  |
| 2 | 551,376 | 551,356 | 2 | 0.063 | 0.045 | 0.25 | 0.45 | 0.063 | 0.005 | 0.31 | 0.75 |  |
| 3 | 544,503 | 544,458 | 3 | 0.056 | 0.049 | 0.26 | 0.32 | 0.069 | 0.015 | 0.25 | 0.89 |  |
| 4 | 541,174 | 541,105 | 4 | 0.076 | 0.054 | 0.0085 | 0.21 | 0.093 | 0.042 | 0.098 | 0.91 | four_quartile |
| 5 | 539,206 | 539,115 | 5 | 0.073 | 0.053 | 0.057 | 0.51 | 0.079 | 0.058 | 0.26 | 0.8 |  |
| 6 | 537,692 | 537,582 | 6 | 0.068 | 0.056 | 0.17 | 0.63 | 0.102 | 0.076 | 0.17 | 0.44 |  |
| 7 | 534,651 | 534,515 | 7 | 0.071 | 0.086 | 0.31 | 0.04 | 0.096 | 0.146 | 0.26 | 0.011 |  |
| 8 | 533,547 | 533,391 | 8 | 0.081 | 0.079 | 0.2 |  | 0.115 | 0.138 | 0.22 | 0.027 | q1_vs_q4 |

## Components at K*

### mucin core (5 scoreable ECs), K* = 8 (four_quartile, q1_vs_q4)

| component | n | % | mean mucin_core_score | median posterior | % posterior < 0.8 | median NSTI | % UPF-low / neutral | top genera (mean per-sample share) | 3.2.1.18 | 3.2.1.50 | 3.2.1.51 | 3.2.1.52 | 3.2.1.97 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EM1 | 2,518 | 27.6 | 7,613 | 0.754 | 60.7 | 0.0271 | 33 / 67 | Bacteroides_H_857956 39%; Phocaeicola_A 16%; Parabacteroides_B_862066 6% | 527 | 398 | 3,164 | 3,098 | 7 |
| EM2 | 2,356 | 25.8 | 9,482 | 0.778 | 55.3 | 0.0225 | 17 / 83 | Bacteroides_H_857956 53%; Phocaeicola_A 19%; Parabacteroides_B_862066 5% | 580 | 637 | 4,287 | 3,736 | 4 |
| EM3 | 1,145 | 12.5 | 6,982 | 0.742 | 61.7 | 0.0309 | 41 / 59 | Bacteroides_H_857956 24%; Akkermansia 16%; Phocaeicola_A 9% | 515 | 221 | 2,250 | 2,649 | 8 |
| EM4 | 926 | 10.1 | 6,151 | 0.824 | 46.7 | 0.0251 | 17 / 83 | Prevotella 25%; Bacteroides_H_857956 18%; Phocaeicola_A 8% | 347 | 170 | 2,636 | 2,359 | 94 |
| EM5 | 938 | 10.3 | 8,545 | 0.851 | 42.6 | 0.0208 | 16 / 84 | Bacteroides_H_857956 37%; Phocaeicola_A 25%; Prevotella 8% | 505 | 404 | 4,265 | 3,045 | 3 |
| EM6 | 879 | 9.6 | 12,584 | 0.866 | 38.2 | 0.0236 | 7 / 93 | Bacteroides_H_857956 73%; Phocaeicola_A 12%; Parabacteroides_B_862066 3% | 722 | 1,050 | 6,007 | 4,700 | 2 |
| EM7 | 324 | 3.5 | 2,915 | 0.966 | 21.6 | 0.0249 | 33 / 67 | Bacteroides_H_857956 14%; Stenotrophomonas_A_615274 7%; Blautia_A_141781 5% | 117 | 43 | 690 | 1,758 | 8 |
| EM8 | 41 | 0.4 | 1,773 | 1.000 | 7.3 | 0.0176 | 7 / 93 | Stenotrophomonas_A_615274 33%; Acinetobacter 9%; Escherichia 7% | 10 | 5 | 81 | 1,559 | 1 |

### mucin broad (26 scoreable core + host-glycan ECs), K* = 6 (four_quartile)

| component | n | % | mean mucin_broad_score | median posterior | % posterior < 0.8 | median NSTI | % UPF-low / neutral | top genera (mean per-sample share) | 3.2.1.18 | 3.2.1.50 | 3.2.1.51 | 3.2.1.52 | 3.2.1.97 | 2.4.1.211 | ... |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EM1 | 2,358 | 25.8 | 13,985 | 0.994 | 14.6 | 0.0255 | 28 / 72 | Bacteroides_H_857956 41%; Phocaeicola_A 13%; Parabacteroides_B_862066 5% | 510 | 476 | 3,513 | 3,156 | 6 | 256 |  |
| EM2 | 1,838 | 20.1 | 10,627 | 1.000 | 8.5 | 0.0283 | 31 / 69 | Bacteroides_H_857956 20%; Phocaeicola_A 9%; Blautia_A_141781 6% | 373 | 212 | 2,287 | 2,285 | 10 | 337 |  |
| EM3 | 1,778 | 19.5 | 19,222 | 0.999 | 11.0 | 0.0241 | 14 / 86 | Bacteroides_H_857956 62%; Phocaeicola_A 13%; Parabacteroides_B_862066 4% | 711 | 888 | 5,414 | 4,520 | 3 | 141 |  |
| EM4 | 1,729 | 18.9 | 15,268 | 0.991 | 18.9 | 0.0245 | 27 / 73 | Bacteroides_H_857956 28%; Phocaeicola_A 20%; Akkermansia 10% | 648 | 489 | 3,995 | 3,778 | 6 | 148 |  |
| EM5 | 763 | 8.4 | 9,293 | 1.000 | 7.1 | 0.0232 | 24 / 76 | Bacteroides_H_857956 11%; Prevotella 11%; Akkermansia 6% | 206 | 66 | 1,175 | 1,934 | 12 | 127 |  |
| EM6 | 661 | 7.2 | 18,386 | 1.000 | 9.4 | 0.0179 | 9 / 91 | Bacteroides_H_857956 61%; Phocaeicola_A 13%; Parabacteroides_B_862066 4% | 670 | 543 | 4,575 | 3,699 | 3 | 181 |  |

### mucin broad (26 scoreable core + host-glycan ECs), K* = 8 (q1_vs_q4)

| component | n | % | mean mucin_broad_score | median posterior | % posterior < 0.8 | median NSTI | % UPF-low / neutral | top genera (mean per-sample share) | 3.2.1.18 | 3.2.1.50 | 3.2.1.51 | 3.2.1.52 | 3.2.1.97 | 2.4.1.211 | ... |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EM1 | 1,773 | 19.4 | 15,820 | 0.977 | 20.6 | 0.0254 | 25 / 75 | Bacteroides_H_857956 47%; Phocaeicola_A 15%; Parabacteroides_B_862066 5% | 604 | 628 | 4,263 | 3,750 | 5 | 195 |  |
| EM2 | 1,555 | 17.0 | 12,230 | 0.976 | 22.1 | 0.0303 | 41 / 59 | Bacteroides_H_857956 27%; Phocaeicola_A 13%; Parabacteroides_B_862066 5% | 468 | 335 | 2,935 | 2,830 | 8 | 254 |  |
| EM3 | 1,441 | 15.8 | 15,479 | 0.996 | 15.7 | 0.0231 | 23 / 77 | Bacteroides_H_857956 27%; Phocaeicola_A 19%; Akkermansia 11% | 656 | 483 | 4,107 | 3,821 | 6 | 139 |  |
| EM4 | 1,170 | 12.8 | 9,869 | 0.999 | 11.3 | 0.0278 | 27 / 73 | Bacteroides_H_857956 16%; Blautia_A_141781 8%; Phocaeicola_A 7% | 331 | 158 | 1,977 | 2,052 | 12 | 374 |  |
| EM5 | 1,138 | 12.5 | 20,466 | 0.999 | 12.7 | 0.0243 | 10 / 90 | Bacteroides_H_857956 67%; Phocaeicola_A 11%; Parabacteroides_B_862066 4% | 759 | 1,012 | 5,896 | 4,845 | 3 | 124 |  |
| EM6 | 846 | 9.3 | 13,514 | 0.978 | 20.4 | 0.0214 | 17 / 83 | Bacteroides_H_857956 45%; Phocaeicola_A 11%; Blautia_A_141781 5% | 461 | 433 | 3,286 | 2,881 | 5 | 353 |  |
| EM7 | 622 | 6.8 | 18,669 | 1.000 | 9.3 | 0.0179 | 9 / 91 | Bacteroides_H_857956 61%; Phocaeicola_A 13%; Parabacteroides_B_862066 4% | 682 | 558 | 4,727 | 3,786 | 3 | 169 |  |
| EM8 | 582 | 6.4 | 8,719 | 1.000 | 8.6 | 0.0229 | 23 / 77 | Bacteroides_H_857956 11%; Prevotella 10%; Stenotrophomonas_A_615274 7% | 179 | 54 | 1,017 | 1,930 | 11 | 97 |  |

### lipid A / LPS (10 scoreable Lpx ECs), K* = 4 (four_quartile)

| component | n | % | mean lps_score | median posterior | % posterior < 0.8 | median NSTI | % UPF-low / neutral | top genera (mean per-sample share) | 2.3.1.129 | 2.4.1.182 | 3.5.1.108 | 2.3.1.191 | 3.6.1.54 | 2.7.1.130 | ... |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EM1 | 2,859 | 31.3 | 5,049 | 0.991 | 13.9 | 0.0281 | 29 / 71 | Bacteroides_H_857956 31%; Phocaeicola_A 10%; Alistipes_A_871400 8% | 913 | 594 | 607 | 600 | 445 | 569 |  |
| EM2 | 2,839 | 31.1 | 6,259 | 0.998 | 10.0 | 0.0230 | 15 / 85 | Bacteroides_H_857956 45%; Phocaeicola_A 14%; Prevotella 10% | 1,284 | 720 | 724 | 723 | 658 | 706 |  |
| EM3 | 2,065 | 22.6 | 4,676 | 0.974 | 20.1 | 0.0228 | 23 / 77 | Bacteroides_H_857956 40%; Phocaeicola_A 15%; Prevotella 9% | 907 | 528 | 543 | 530 | 472 | 513 |  |
| EM4 | 1,364 | 14.9 | 5,499 | 1.000 | 7.7 | 0.0267 | 34 / 66 | Bacteroides_H_857956 18%; Phocaeicola_A 5%; Dialister_37762 5% | 840 | 656 | 664 | 663 | 503 | 638 |  |

### lipid A / LPS (10 scoreable Lpx ECs), K* = 8 (q1_vs_q4)

| component | n | % | mean lps_score | median posterior | % posterior < 0.8 | median NSTI | % UPF-low / neutral | top genera (mean per-sample share) | 2.3.1.129 | 2.4.1.182 | 3.5.1.108 | 2.3.1.191 | 3.6.1.54 | 2.7.1.130 | ... |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EM1 | 2,124 | 23.3 | 6,471 | 0.997 | 13.3 | 0.0223 | 12 / 88 | Bacteroides_H_857956 46%; Phocaeicola_A 14%; Prevotella 11% | 1,343 | 739 | 743 | 743 | 691 | 725 |  |
| EM2 | 2,012 | 22.0 | 5,216 | 0.928 | 28.4 | 0.0285 | 30 / 70 | Bacteroides_H_857956 34%; Phocaeicola_A 11%; Alistipes_A_871400 10% | 989 | 611 | 617 | 616 | 503 | 591 |  |
| EM3 | 1,449 | 15.9 | 4,809 | 0.965 | 23.2 | 0.0214 | 18 / 82 | Bacteroides_H_857956 42%; Phocaeicola_A 15%; Prevotella 9% | 943 | 534 | 550 | 537 | 493 | 523 |  |
| EM4 | 1,213 | 13.3 | 5,392 | 0.968 | 22.6 | 0.0294 | 29 / 71 | Bacteroides_H_857956 26%; Akkermansia 9%; Alistipes_A_871400 7% | 947 | 665 | 675 | 670 | 412 | 633 |  |
| EM5 | 777 | 8.5 | 5,344 | 1.000 | 7.9 | 0.0248 | 32 / 68 | Bacteroides_H_857956 14%; Acinetobacter 8%; Dialister_37762 7% | 824 | 665 | 677 | 680 | 363 | 644 |  |
| EM6 | 694 | 7.6 | 3,738 | 0.992 | 17.6 | 0.0209 | 19 / 81 | Bacteroides_H_857956 38%; Phocaeicola_A 14%; Prevotella 7% | 681 | 404 | 436 | 409 | 354 | 396 |  |
| EM7 | 534 | 5.9 | 5,287 | 0.998 | 11.6 | 0.0276 | 35 / 65 | Bacteroides_H_857956 37%; Phocaeicola_A 12%; Alistipes_A_871400 7% | 1,005 | 605 | 616 | 611 | 540 | 589 |  |
| EM8 | 324 | 3.5 | 6,313 | 1.000 | 3.4 | 0.0308 | 40 / 60 | Bacteroides_H_857956 17%; Escherichia 16%; Proteus 9% | 840 | 675 | 682 | 680 | 617 | 668 |  |

## Adjusted Rand index against the genus clusterings (every K; K* marked)

| matrix | K | K* of | genus microbiotype | genus DMM K = 2 | genus DMM K = 4 | genus DMM K = 10 | Phenograph |
|---|---|---|---|---|---|---|---|
| core | 1 |  | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| core | 2 |  | 0.022 | 0.003 | 0.079 | 0.036 | 0.021 |
| core | 3 |  | 0.027 | 0.031 | 0.095 | 0.061 | 0.030 |
| core | 4 |  | 0.014 | 0.044 | 0.096 | 0.069 | 0.036 |
| core | 5 |  | 0.005 | 0.041 | 0.099 | 0.070 | 0.034 |
| core | 6 |  | 0.002 | 0.036 | 0.101 | 0.068 | 0.034 |
| core | 7 |  | 0.006 | 0.030 | 0.092 | 0.069 | 0.034 |
| core | 8 | four_quartile;q1_vs_q4 | 0.005 | 0.029 | 0.094 | 0.070 | 0.034 |
| broad | 1 |  | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| broad | 2 |  | 0.025 | 0.001 | 0.068 | 0.041 | 0.015 |
| broad | 3 |  | 0.017 | 0.084 | 0.109 | 0.085 | 0.045 |
| broad | 4 |  | 0.007 | 0.074 | 0.098 | 0.078 | 0.045 |
| broad | 5 |  | -0.008 | 0.061 | 0.086 | 0.070 | 0.041 |
| broad | 6 | four_quartile | -0.002 | 0.044 | 0.071 | 0.074 | 0.037 |
| broad | 7 |  | -0.001 | 0.041 | 0.070 | 0.074 | 0.037 |
| broad | 8 | q1_vs_q4 | 0.001 | 0.046 | 0.072 | 0.079 | 0.040 |
| lps | 1 |  | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| lps | 2 |  | 0.051 | 0.011 | 0.039 | 0.027 | 0.018 |
| lps | 3 |  | 0.022 | 0.025 | 0.052 | 0.039 | 0.022 |
| lps | 4 | four_quartile | 0.017 | 0.019 | 0.043 | 0.038 | 0.019 |
| lps | 5 |  | 0.017 | 0.020 | 0.043 | 0.043 | 0.022 |
| lps | 6 |  | 0.018 | 0.020 | 0.040 | 0.043 | 0.022 |
| lps | 7 |  | 0.018 | 0.020 | 0.041 | 0.040 | 0.021 |
| lps | 8 | q1_vs_q4 | 0.019 | 0.022 | 0.040 | 0.044 | 0.023 |

ARI between the enzyme matrices at the four-quartile K*: core K8 vs broad_K6 = 0.147; core K8 vs lps_K4 = 0.063; broad K6 vs lps_K4 = 0.072; broad K6 vs core_K8 = 0.147; lps K4 vs broad_K6 = 0.072; lps K4 vs core_K8 = 0.063.

Codebook: 19 populated variables, 0 empty.

## Outputs

- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6-enzyme-microbiotypes/dmm_<matrix>/ (fits; counts.tsv sample-level)
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6-enzyme-microbiotypes/assignments_enzyme_all_K.csv (+ _broad, _lps; sample-level, cluster only)
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6-enzyme-microbiotypes/enzyme_microbiotypes.csv (sample-level, cluster only)
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6-enzyme-microbiotypes/k_selection_split.csv (sample-level, cluster only)
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6-enzyme-microbiotypes/k_selection.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6-enzyme-microbiotypes/k_star.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6-enzyme-microbiotypes/component_profiles.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6-enzyme-microbiotypes/crosstab_vs_genus_microbiotypes.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6-enzyme-microbiotypes/ari_vs_genus_clusterings.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6-enzyme-microbiotypes/k_selection.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6-enzyme-microbiotypes/tumap_enzyme_microbiotypes.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6-enzyme-microbiotypes/ec_profile_heatmap.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6-enzyme-microbiotypes/genus_microbiotype_composition.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6-enzyme-microbiotypes/panels
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6-enzyme-microbiotypes/variable_codebook.md
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6-enzyme-microbiotypes/commands.sh
