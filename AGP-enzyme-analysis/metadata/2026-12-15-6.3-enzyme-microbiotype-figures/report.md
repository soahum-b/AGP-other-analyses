# Step 2026-12-15-6.3-enzyme-microbiotype-figures: individual figures of the enzyme microbiotypes

Figure-only step run on 2026-12-15 12:41 (cohort primary). No statistic is computed or recomputed: component labels and posteriors come from step 6.2 (K <= 8 identical to step 6), the UPF tests on the cards are quoted from steps 7 / 7.2, and the medians / shares / quartile percentages are descriptive summaries of the saved sample-level tables. Matrix = scoreable ECs only: core 5 of 10 (3.2.1.111, 3.2.1.217, 3.2.1.49, 3.2.1.63, 4.2.2.15 absent from PICRUSt2), LPS 10 of 11 (LpxT absent).

## What was drawn

- 16 maps `tumap_<matrix>_K<k>`: all samples on the step-26 t-UMAP coloured by DMM component, boxed labels EM1..EMk at the component medians (push-apart repulsion, leader line to the median), legend outside with n per component, footnote 'scoreable ECs only'.
- 128 cards `card_<matrix>_K<k>_EM<j>` (2 x 2): (i) t-UMAP highlight with n and median posterior; (ii) EC profile, median ppm per scoreable set EC, component vs cohort (paired bars, log axis when the medians span > 50-fold); (iii) the 10 genera contributing most to the set's copies in the component (mean per-sample share) vs cohort; (iv) UPF % energy quartile composition of the component's respondents vs all respondents (dashed), with the step-7 / 7.2 Q4-vs-Q1 OR, q_BH, CMH-on-protocol p and trend z in the title.
- 512 single panels under `panels/` (4 per card; `panels/README.md`). Component colours are shared between map and cards (EMj = PALETTE[j - 1]).
- K per matrix: core 2 (fixed K), 4 (fixed K), 8 (step-6 K* four quartile + step-6 K* q1 vs q4), 9 (step-6.2 K* q1 vs q4), 14 (step-6.2 K* four quartile); broad 2 (fixed K), 4 (fixed K), 6 (step-6 K* four quartile), 8 (step-6 K* q1 vs q4), 13 (step-6.2 K* four quartile), 15 (step-6.2 K* q1 vs q4); lps 2 (fixed K), 4 (step-6 K* four quartile), 8 (step-6 K* q1 vs q4), 14 (step-6.2 K* four quartile), 15 (step-6.2 K* q1 vs q4).
- UPF % energy tests exist (steps 7 / 7.2) for broad_K6, broad_K8, broad_K13, broad_K15, core_K2, core_K3, core_K4, core_K5, core_K6, core_K7, core_K8, core_K9, core_K10, core_K11, core_K12, core_K13, core_K14, core_K15, core_K16, lps_K4, lps_K8, lps_K14, lps_K15; the cards of broad_K2, broad_K4, lps_K2 show the quartile composition from the sample labels and say 'not tested'.

## Figures

| figure | matrix | K | criteria | component | n | median posterior | UPF test source |
|---|---|---|---|---|---|---|---|
| tumap_core_K2.png | core | 2 | fixed K | - | 9,127 | - | - |
| card_core_K2_EM1.png | core | 2 | fixed K | EM1 | 7,161 | 0.99 | step 7 |
| card_core_K2_EM2.png | core | 2 | fixed K | EM2 | 1,966 | 1.00 | step 7 |
| tumap_core_K4.png | core | 4 | fixed K | - | 9,127 | - | - |
| card_core_K4_EM1.png | core | 4 | fixed K | EM1 | 3,290 | 0.83 | step 7 |
| card_core_K4_EM2.png | core | 4 | fixed K | EM2 | 2,604 | 0.96 | step 7 |
| card_core_K4_EM3.png | core | 4 | fixed K | EM3 | 2,881 | 0.92 | step 7 |
| card_core_K4_EM4.png | core | 4 | fixed K | EM4 | 352 | 1.00 | step 7 |
| tumap_core_K8.png | core | 8 | step-6 K* four quartile, step-6 K* q1 vs q4 | - | 9,127 | - | - |
| card_core_K8_EM1.png | core | 8 | step-6 K* four quartile, step-6 K* q1 vs q4 | EM1 | 2,518 | 0.75 | step 7 |
| card_core_K8_EM2.png | core | 8 | step-6 K* four quartile, step-6 K* q1 vs q4 | EM2 | 2,356 | 0.78 | step 7 |
| card_core_K8_EM3.png | core | 8 | step-6 K* four quartile, step-6 K* q1 vs q4 | EM3 | 1,145 | 0.74 | step 7 |
| card_core_K8_EM4.png | core | 8 | step-6 K* four quartile, step-6 K* q1 vs q4 | EM4 | 926 | 0.82 | step 7 |
| card_core_K8_EM5.png | core | 8 | step-6 K* four quartile, step-6 K* q1 vs q4 | EM5 | 938 | 0.85 | step 7 |
| card_core_K8_EM6.png | core | 8 | step-6 K* four quartile, step-6 K* q1 vs q4 | EM6 | 879 | 0.87 | step 7 |
| card_core_K8_EM7.png | core | 8 | step-6 K* four quartile, step-6 K* q1 vs q4 | EM7 | 324 | 0.97 | step 7 |
| card_core_K8_EM8.png | core | 8 | step-6 K* four quartile, step-6 K* q1 vs q4 | EM8 | 41 | 1.00 | step 7 |
| tumap_core_K9.png | core | 9 | step-6.2 K* q1 vs q4 | - | 9,127 | - | - |
| card_core_K9_EM1.png | core | 9 | step-6.2 K* q1 vs q4 | EM1 | 2,477 | 0.78 | step 7.2 |
| card_core_K9_EM2.png | core | 9 | step-6.2 K* q1 vs q4 | EM2 | 2,379 | 0.78 | step 7.2 |
| card_core_K9_EM3.png | core | 9 | step-6.2 K* q1 vs q4 | EM3 | 1,237 | 0.82 | step 7.2 |
| card_core_K9_EM4.png | core | 9 | step-6.2 K* q1 vs q4 | EM4 | 968 | 0.88 | step 7.2 |
| card_core_K9_EM5.png | core | 9 | step-6.2 K* q1 vs q4 | EM5 | 904 | 0.76 | step 7.2 |
| card_core_K9_EM6.png | core | 9 | step-6.2 K* q1 vs q4 | EM6 | 423 | 0.98 | step 7.2 |
| card_core_K9_EM7.png | core | 9 | step-6.2 K* q1 vs q4 | EM7 | 439 | 0.84 | step 7.2 |
| card_core_K9_EM8.png | core | 9 | step-6.2 K* q1 vs q4 | EM8 | 248 | 0.86 | step 7.2 |
| card_core_K9_EM9.png | core | 9 | step-6.2 K* q1 vs q4 | EM9 | 52 | 1.00 | step 7.2 |
| tumap_core_K14.png | core | 14 | step-6.2 K* four quartile | - | 9,127 | - | - |
| card_core_K14_EM1.png | core | 14 | step-6.2 K* four quartile | EM1 | 2,389 | 0.77 | step 7.2 |
| card_core_K14_EM2.png | core | 14 | step-6.2 K* four quartile | EM2 | 1,962 | 0.67 | step 7.2 |
| card_core_K14_EM3.png | core | 14 | step-6.2 K* four quartile | EM3 | 908 | 0.87 | step 7.2 |
| card_core_K14_EM4.png | core | 14 | step-6.2 K* four quartile | EM4 | 735 | 0.57 | step 7.2 |
| card_core_K14_EM5.png | core | 14 | step-6.2 K* four quartile | EM5 | 453 | 0.48 | step 7.2 |
| card_core_K14_EM6.png | core | 14 | step-6.2 K* four quartile | EM6 | 454 | 0.68 | step 7.2 |
| card_core_K14_EM7.png | core | 14 | step-6.2 K* four quartile | EM7 | 439 | 0.53 | step 7.2 |
| card_core_K14_EM8.png | core | 14 | step-6.2 K* four quartile | EM8 | 441 | 0.71 | step 7.2 |
| card_core_K14_EM9.png | core | 14 | step-6.2 K* four quartile | EM9 | 435 | 0.83 | step 7.2 |
| card_core_K14_EM10.png | core | 14 | step-6.2 K* four quartile | EM10 | 297 | 0.97 | step 7.2 |
| card_core_K14_EM11.png | core | 14 | step-6.2 K* four quartile | EM11 | 302 | 0.71 | step 7.2 |
| card_core_K14_EM12.png | core | 14 | step-6.2 K* four quartile | EM12 | 77 | 0.38 | step 7.2 |
| card_core_K14_EM13.png | core | 14 | step-6.2 K* four quartile | EM13 | 194 | 0.90 | step 7.2 |
| card_core_K14_EM14.png | core | 14 | step-6.2 K* four quartile | EM14 | 41 | 1.00 | step 7.2 |
| tumap_broad_K2.png | broad | 2 | fixed K | - | 9,127 | - | - |
| card_broad_K2_EM1.png | broad | 2 | fixed K | EM1 | 5,994 | 1.00 | sample labels (untested) |
| card_broad_K2_EM2.png | broad | 2 | fixed K | EM2 | 3,133 | 1.00 | sample labels (untested) |
| tumap_broad_K4.png | broad | 4 | fixed K | - | 9,127 | - | - |
| card_broad_K4_EM1.png | broad | 4 | fixed K | EM1 | 3,513 | 1.00 | sample labels (untested) |
| card_broad_K4_EM2.png | broad | 4 | fixed K | EM2 | 2,546 | 1.00 | sample labels (untested) |
| card_broad_K4_EM3.png | broad | 4 | fixed K | EM3 | 1,840 | 1.00 | sample labels (untested) |
| card_broad_K4_EM4.png | broad | 4 | fixed K | EM4 | 1,228 | 1.00 | sample labels (untested) |
| tumap_broad_K6.png | broad | 6 | step-6 K* four quartile | - | 9,127 | - | - |
| card_broad_K6_EM1.png | broad | 6 | step-6 K* four quartile | EM1 | 2,358 | 0.99 | step 7 |
| card_broad_K6_EM2.png | broad | 6 | step-6 K* four quartile | EM2 | 1,838 | 1.00 | step 7 |
| card_broad_K6_EM3.png | broad | 6 | step-6 K* four quartile | EM3 | 1,778 | 1.00 | step 7 |
| card_broad_K6_EM4.png | broad | 6 | step-6 K* four quartile | EM4 | 1,729 | 0.99 | step 7 |
| card_broad_K6_EM5.png | broad | 6 | step-6 K* four quartile | EM5 | 763 | 1.00 | step 7 |
| card_broad_K6_EM6.png | broad | 6 | step-6 K* four quartile | EM6 | 661 | 1.00 | step 7 |
| tumap_broad_K8.png | broad | 8 | step-6 K* q1 vs q4 | - | 9,127 | - | - |
| card_broad_K8_EM1.png | broad | 8 | step-6 K* q1 vs q4 | EM1 | 1,773 | 0.98 | step 7 |
| card_broad_K8_EM2.png | broad | 8 | step-6 K* q1 vs q4 | EM2 | 1,555 | 0.98 | step 7 |
| card_broad_K8_EM3.png | broad | 8 | step-6 K* q1 vs q4 | EM3 | 1,441 | 1.00 | step 7 |
| card_broad_K8_EM4.png | broad | 8 | step-6 K* q1 vs q4 | EM4 | 1,170 | 1.00 | step 7 |
| card_broad_K8_EM5.png | broad | 8 | step-6 K* q1 vs q4 | EM5 | 1,138 | 1.00 | step 7 |
| card_broad_K8_EM6.png | broad | 8 | step-6 K* q1 vs q4 | EM6 | 846 | 0.98 | step 7 |
| card_broad_K8_EM7.png | broad | 8 | step-6 K* q1 vs q4 | EM7 | 622 | 1.00 | step 7 |
| card_broad_K8_EM8.png | broad | 8 | step-6 K* q1 vs q4 | EM8 | 582 | 1.00 | step 7 |
| tumap_broad_K13.png | broad | 13 | step-6.2 K* four quartile | - | 9,127 | - | - |
| card_broad_K13_EM1.png | broad | 13 | step-6.2 K* four quartile | EM1 | 1,601 | 0.97 | step 7.2 |
| card_broad_K13_EM2.png | broad | 13 | step-6.2 K* four quartile | EM2 | 1,064 | 0.98 | step 7.2 |
| card_broad_K13_EM3.png | broad | 13 | step-6.2 K* four quartile | EM3 | 876 | 0.98 | step 7.2 |
| card_broad_K13_EM4.png | broad | 13 | step-6.2 K* four quartile | EM4 | 852 | 0.98 | step 7.2 |
| card_broad_K13_EM5.png | broad | 13 | step-6.2 K* four quartile | EM5 | 797 | 0.97 | step 7.2 |
| card_broad_K13_EM6.png | broad | 13 | step-6.2 K* four quartile | EM6 | 659 | 1.00 | step 7.2 |
| card_broad_K13_EM7.png | broad | 13 | step-6.2 K* four quartile | EM7 | 602 | 0.98 | step 7.2 |
| card_broad_K13_EM8.png | broad | 13 | step-6.2 K* four quartile | EM8 | 576 | 1.00 | step 7.2 |
| card_broad_K13_EM9.png | broad | 13 | step-6.2 K* four quartile | EM9 | 511 | 0.97 | step 7.2 |
| card_broad_K13_EM10.png | broad | 13 | step-6.2 K* four quartile | EM10 | 465 | 0.99 | step 7.2 |
| card_broad_K13_EM11.png | broad | 13 | step-6.2 K* four quartile | EM11 | 466 | 1.00 | step 7.2 |
| card_broad_K13_EM12.png | broad | 13 | step-6.2 K* four quartile | EM12 | 412 | 1.00 | step 7.2 |
| card_broad_K13_EM13.png | broad | 13 | step-6.2 K* four quartile | EM13 | 246 | 1.00 | step 7.2 |
| tumap_broad_K15.png | broad | 15 | step-6.2 K* q1 vs q4 | - | 9,127 | - | - |
| card_broad_K15_EM1.png | broad | 15 | step-6.2 K* q1 vs q4 | EM1 | 1,088 | 0.96 | step 7.2 |
| card_broad_K15_EM2.png | broad | 15 | step-6.2 K* q1 vs q4 | EM2 | 1,045 | 0.95 | step 7.2 |
| card_broad_K15_EM3.png | broad | 15 | step-6.2 K* q1 vs q4 | EM3 | 872 | 0.98 | step 7.2 |
| card_broad_K15_EM4.png | broad | 15 | step-6.2 K* q1 vs q4 | EM4 | 854 | 0.98 | step 7.2 |
| card_broad_K15_EM5.png | broad | 15 | step-6.2 K* q1 vs q4 | EM5 | 866 | 0.96 | step 7.2 |
| card_broad_K15_EM6.png | broad | 15 | step-6.2 K* q1 vs q4 | EM6 | 723 | 0.97 | step 7.2 |
| card_broad_K15_EM7.png | broad | 15 | step-6.2 K* q1 vs q4 | EM7 | 503 | 1.00 | step 7.2 |
| card_broad_K15_EM8.png | broad | 15 | step-6.2 K* q1 vs q4 | EM8 | 499 | 0.97 | step 7.2 |
| card_broad_K15_EM9.png | broad | 15 | step-6.2 K* q1 vs q4 | EM9 | 460 | 0.99 | step 7.2 |
| card_broad_K15_EM10.png | broad | 15 | step-6.2 K* q1 vs q4 | EM10 | 426 | 0.99 | step 7.2 |
| card_broad_K15_EM11.png | broad | 15 | step-6.2 K* q1 vs q4 | EM11 | 400 | 0.98 | step 7.2 |
| card_broad_K15_EM12.png | broad | 15 | step-6.2 K* q1 vs q4 | EM12 | 403 | 1.00 | step 7.2 |
| card_broad_K15_EM13.png | broad | 15 | step-6.2 K* q1 vs q4 | EM13 | 399 | 0.99 | step 7.2 |
| card_broad_K15_EM14.png | broad | 15 | step-6.2 K* q1 vs q4 | EM14 | 388 | 1.00 | step 7.2 |
| card_broad_K15_EM15.png | broad | 15 | step-6.2 K* q1 vs q4 | EM15 | 201 | 1.00 | step 7.2 |
| tumap_lps_K2.png | lps | 2 | fixed K | - | 9,127 | - | - |
| card_lps_K2_EM1.png | lps | 2 | fixed K | EM1 | 6,478 | 1.00 | sample labels (untested) |
| card_lps_K2_EM2.png | lps | 2 | fixed K | EM2 | 2,649 | 1.00 | sample labels (untested) |
| tumap_lps_K4.png | lps | 4 | step-6 K* four quartile | - | 9,127 | - | - |
| card_lps_K4_EM1.png | lps | 4 | step-6 K* four quartile | EM1 | 2,859 | 0.99 | step 7 |
| card_lps_K4_EM2.png | lps | 4 | step-6 K* four quartile | EM2 | 2,839 | 1.00 | step 7 |
| card_lps_K4_EM3.png | lps | 4 | step-6 K* four quartile | EM3 | 2,065 | 0.97 | step 7 |
| card_lps_K4_EM4.png | lps | 4 | step-6 K* four quartile | EM4 | 1,364 | 1.00 | step 7 |
| tumap_lps_K8.png | lps | 8 | step-6 K* q1 vs q4 | - | 9,127 | - | - |
| card_lps_K8_EM1.png | lps | 8 | step-6 K* q1 vs q4 | EM1 | 2,124 | 1.00 | step 7 |
| card_lps_K8_EM2.png | lps | 8 | step-6 K* q1 vs q4 | EM2 | 2,012 | 0.93 | step 7 |
| card_lps_K8_EM3.png | lps | 8 | step-6 K* q1 vs q4 | EM3 | 1,449 | 0.97 | step 7 |
| card_lps_K8_EM4.png | lps | 8 | step-6 K* q1 vs q4 | EM4 | 1,213 | 0.97 | step 7 |
| card_lps_K8_EM5.png | lps | 8 | step-6 K* q1 vs q4 | EM5 | 777 | 1.00 | step 7 |
| card_lps_K8_EM6.png | lps | 8 | step-6 K* q1 vs q4 | EM6 | 694 | 0.99 | step 7 |
| card_lps_K8_EM7.png | lps | 8 | step-6 K* q1 vs q4 | EM7 | 534 | 1.00 | step 7 |
| card_lps_K8_EM8.png | lps | 8 | step-6 K* q1 vs q4 | EM8 | 324 | 1.00 | step 7 |
| tumap_lps_K14.png | lps | 14 | step-6.2 K* four quartile | - | 9,127 | - | - |
| card_lps_K14_EM1.png | lps | 14 | step-6.2 K* four quartile | EM1 | 1,538 | 0.91 | step 7.2 |
| card_lps_K14_EM2.png | lps | 14 | step-6.2 K* four quartile | EM2 | 1,446 | 0.93 | step 7.2 |
| card_lps_K14_EM3.png | lps | 14 | step-6.2 K* four quartile | EM3 | 1,342 | 0.99 | step 7.2 |
| card_lps_K14_EM4.png | lps | 14 | step-6.2 K* four quartile | EM4 | 1,026 | 0.98 | step 7.2 |
| card_lps_K14_EM5.png | lps | 14 | step-6.2 K* four quartile | EM5 | 971 | 0.95 | step 7.2 |
| card_lps_K14_EM6.png | lps | 14 | step-6.2 K* four quartile | EM6 | 605 | 0.99 | step 7.2 |
| card_lps_K14_EM7.png | lps | 14 | step-6.2 K* four quartile | EM7 | 405 | 1.00 | step 7.2 |
| card_lps_K14_EM8.png | lps | 14 | step-6.2 K* four quartile | EM8 | 353 | 1.00 | step 7.2 |
| card_lps_K14_EM9.png | lps | 14 | step-6.2 K* four quartile | EM9 | 295 | 0.99 | step 7.2 |
| card_lps_K14_EM10.png | lps | 14 | step-6.2 K* four quartile | EM10 | 291 | 1.00 | step 7.2 |
| card_lps_K14_EM11.png | lps | 14 | step-6.2 K* four quartile | EM11 | 258 | 1.00 | step 7.2 |
| card_lps_K14_EM12.png | lps | 14 | step-6.2 K* four quartile | EM12 | 230 | 1.00 | step 7.2 |
| card_lps_K14_EM13.png | lps | 14 | step-6.2 K* four quartile | EM13 | 187 | 1.00 | step 7.2 |
| card_lps_K14_EM14.png | lps | 14 | step-6.2 K* four quartile | EM14 | 180 | 1.00 | step 7.2 |
| tumap_lps_K15.png | lps | 15 | step-6.2 K* q1 vs q4 | - | 9,127 | - | - |
| card_lps_K15_EM1.png | lps | 15 | step-6.2 K* q1 vs q4 | EM1 | 1,578 | 0.99 | step 7.2 |
| card_lps_K15_EM2.png | lps | 15 | step-6.2 K* q1 vs q4 | EM2 | 1,327 | 0.92 | step 7.2 |
| card_lps_K15_EM3.png | lps | 15 | step-6.2 K* q1 vs q4 | EM3 | 1,326 | 0.94 | step 7.2 |
| card_lps_K15_EM4.png | lps | 15 | step-6.2 K* q1 vs q4 | EM4 | 910 | 0.94 | step 7.2 |
| card_lps_K15_EM5.png | lps | 15 | step-6.2 K* q1 vs q4 | EM5 | 808 | 0.98 | step 7.2 |
| card_lps_K15_EM6.png | lps | 15 | step-6.2 K* q1 vs q4 | EM6 | 662 | 0.95 | step 7.2 |
| card_lps_K15_EM7.png | lps | 15 | step-6.2 K* q1 vs q4 | EM7 | 353 | 1.00 | step 7.2 |
| card_lps_K15_EM8.png | lps | 15 | step-6.2 K* q1 vs q4 | EM8 | 349 | 1.00 | step 7.2 |
| card_lps_K15_EM9.png | lps | 15 | step-6.2 K* q1 vs q4 | EM9 | 337 | 0.99 | step 7.2 |
| card_lps_K15_EM10.png | lps | 15 | step-6.2 K* q1 vs q4 | EM10 | 327 | 1.00 | step 7.2 |
| card_lps_K15_EM11.png | lps | 15 | step-6.2 K* q1 vs q4 | EM11 | 334 | 1.00 | step 7.2 |
| card_lps_K15_EM12.png | lps | 15 | step-6.2 K* q1 vs q4 | EM12 | 262 | 1.00 | step 7.2 |
| card_lps_K15_EM13.png | lps | 15 | step-6.2 K* q1 vs q4 | EM13 | 227 | 1.00 | step 7.2 |
| card_lps_K15_EM14.png | lps | 15 | step-6.2 K* q1 vs q4 | EM14 | 158 | 0.99 | step 7.2 |
| card_lps_K15_EM15.png | lps | 15 | step-6.2 K* q1 vs q4 | EM15 | 169 | 1.00 | step 7.2 |

## Panel coverage of steps 4, 5, 6, 6.2, 7, 7.2 (checked, not redrawn)

Every combined figure of the earlier steps already has one stand-alone panel per subplot under `metadata/<step>/panels/` (with `README.md`); single-axis figures have none. This step wrote nothing outside its own folder; `nonfigure_md5.csv` records the md5 of every non-figure output of those steps at run time.

| step | combined figures (.png) | with panels | panels | README |
|---|---|---|---|---|
| 2026-12-15-4-enzyme-profiles | 6 | 5 | 17 | yes |
| 2026-12-15-5-pathways | 1 | 1 | 3 | yes |
| 2026-12-15-6-enzyme-microbiotypes | 4 | 4 | 21 | yes |
| 2026-12-15-6.2-enzyme-microbiotypes-extended-K | 4 | 4 | 18 | yes |
| 2026-12-15-7-upf-association | 20 | 20 | 104 | yes |
| 2026-12-15-7.2-upf-association-extended-K | 21 | 21 | 163 | yes |

Figures without panels (single-axis): 2026-12-15-4-enzyme-profiles/nsti_histogram.

## Outputs

- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6.3-enzyme-microbiotype-figures/tumap_<matrix>_K<k>.{png,svg,pdf}
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6.3-enzyme-microbiotype-figures/card_<matrix>_K<k>_EM<j>.{png,svg,pdf}
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6.3-enzyme-microbiotype-figures/panels/ (+ README.md)
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6.3-enzyme-microbiotype-figures/figure_index.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6.3-enzyme-microbiotype-figures/panel_coverage.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6.3-enzyme-microbiotype-figures/nonfigure_md5.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6.3-enzyme-microbiotype-figures/report.md
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6.3-enzyme-microbiotype-figures/notes_for_docs.md
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-6.3-enzyme-microbiotype-figures/commands.sh
