# Cohort comparison step 5 - assignment of the melanoma cohorts to the AGP enzyme microbiotypes (genus-level EC inference + calibration)

Scoreable ECs only: core 5 of 10 (3.2.1.111, 3.2.1.217, 3.2.1.49, 3.2.1.63, 4.2.2.15 absent from PICRUSt2), LPS 10 of 11 (LpxT absent). Clusterings: core K = 2, 4, 8, 14; broad K = 6, 8, 13; lps K = 4, 14 (broad K = 8 added for the step-7 UPF-enriched grouping broad K8 EM7).

## (1) Genus EC copy numbers learned on AGP

- 2,925 GG2 genera (6-rank lineages) with an EC profile; 1,952 flagged low_support (< 5 ASVs or < 100 summed normalised reads). ASVs without a GG2 taxonomy carry 0.02 % of AGP's normalised abundance and enter no genus. 2,925 of the learned lineages are rows of the step-21 AGP genus table (3,002 rows).
- AGP median set totals used as the Dirichlet-multinomial depth: core 45,869 copies, broad 83,205 copies, lps 30,521 copies.
- Top genera by summed normalised abundance: Bacteroides_H_857956 (6,989 ASVs; core copies / genome 17.38, total EC 949, c_eff 1.00); Phocaeicola_A (4,372 ASVs; core copies / genome 19.82, total EC 956, c_eff 3.58); Agathobacter_164117 (1,999 ASVs; core copies / genome 0.00, total EC 747, c_eff 1.00); Blautia_A_141781 (8,838 ASVs; core copies / genome 3.95, total EC 878, c_eff 1.00); Prevotella (3,659 ASVs; core copies / genome 6.38, total EC 733, c_eff 2.78); Alistipes_A_871400 (2,170 ASVs; core copies / genome 4.13, total EC 621, c_eff 1.28); Parabacteroides_B_862066 (3,605 ASVs; core copies / genome 11.93, total EC 924, c_eff 1.28); Lachnospira (3,774 ASVs; core copies / genome 0.00, total EC 764, c_eff 1.00).

## (3) Formula validation on AGP's own ASV-level counts

| clustering | fit | n | agreement with step-6 / 6.2 labels | max abs. difference of the max posterior |
|---|---|---|---|---|
| core_K2 | step 6 (5 ECs) | 9,127 | 100.00 % | 5.5e-05 |
| core_K4 | step 6 (5 ECs) | 9,127 | 100.00 % | 5.3e-05 |
| core_K8 | step 6 (5 ECs) | 9,127 | 99.74 % | 0.011 |
| core_K14 | step 6.2 (5 ECs) | 9,127 | 99.65 % | 0.061 |
| broad_K6 | step 6 (24 ECs) | 9,127 | 100.00 % | 5.2e-05 |
| broad_K8 | step 6 (24 ECs) | 9,127 | 99.93 % | 0.016 |
| broad_K13 | step 6.2 (24 ECs) | 9,127 | 99.96 % | 0.0065 |
| lps_K4 | step 6 (10 ECs) | 9,127 | 100.00 % | 5.1e-05 |
| lps_K14 | step 6.2 (10 ECs) | 9,127 | 99.98 % | 0.0056 |
Step-6 and step-6.2 exports of the K <= 8 fits: max |alpha difference| = 0.

## (2) Coverage of the cohort genus tables

| cohort | assay | n | genera in table | with profile | coverage median (min-max) | low-support share median | pmax core_K2 | pmax core_K4 | pmax core_K8 | pmax core_K14 | pmax broad_K6 | pmax broad_K8 | pmax broad_K13 | pmax lps_K4 | pmax lps_K14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UPMC-adjuvant | shotgun | 67 | 6,338 | 2,255 | 0.994 (0.964-0.999) | 0.004 | 1.00 | 0.91 | 0.82 | 0.72 | 1.00 | 1.00 | 0.99 | 1.00 | 0.99 |
| UPMC-advanced | shotgun | 140 | 6,475 | 2,264 | 0.995 (0.946-0.999) | 0.004 | 1.00 | 0.92 | 0.74 | 0.71 | 1.00 | 1.00 | 0.98 | 1.00 | 1.00 |
| PRIMM | shotgun | 161 | 6,385 | 2,262 | 0.997 (0.898-0.999) | 0.004 | 1.00 | 0.93 | 0.77 | 0.71 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| MDAnderson-16S | 16S | 481 | 791 | 790 | 1.000 (1.000-1.000) | 0.000 | 1.00 | 0.93 | 0.80 | 0.76 | 1.00 | 1.00 | 0.98 | 1.00 | 1.00 |
| MDAnderson-WGS | shotgun | 192 | 6,316 | 2,258 | 0.990 (0.920-0.998) | 0.004 | 1.00 | 0.95 | 0.77 | 0.75 | 1.00 | 1.00 | 0.99 | 1.00 | 1.00 |

Inferred score medians (ppm of inferred total EC copies): UPMC-adjuvant core 7,864, broad 13,724, LPS 4,829; UPMC-advanced core 8,305, broad 14,671, LPS 4,952; PRIMM core 3,959, broad 8,816, LPS 2,722; MDAnderson-16S core 11,463, broad 18,729, LPS 7,263; MDAnderson-WGS core 13,085, broad 21,134, LPS 7,933.

## (3) Component shares per cohort (genus-based) next to AGP (ASV level)

### core_K2

| cohort | n | EM1 | EM2 |
|---|---|---|---|
| AGP (ASV level) | 9,127 | 78.5 % | 21.5 % |
| UPMC-adjuvant | 67 | 65.7 % (44) | 34.3 % (23) |
| UPMC-advanced | 140 | 63.6 % (89) | 36.4 % (51) |
| PRIMM | 161 | 32.3 % (52) | 67.7 % (109) |
| MDAnderson-16S | 481 | 89.2 % (429) | 10.8 % (52) |
| MDAnderson-WGS | 192 | 94.8 % (182) | 5.2 % (10) |

### core_K4

| cohort | n | EM1 | EM2 | EM3 | EM4 |
|---|---|---|---|---|---|
| AGP (ASV level) | 9,127 | 36.0 % | 28.5 % | 31.6 % | 3.9 % |
| UPMC-adjuvant | 67 | 16.4 % (11) | 31.3 % (21) | 41.8 % (28) | 10.4 % (7) |
| UPMC-advanced | 140 | 27.1 % (38) | 35.0 % (49) | 28.6 % (40) | 9.3 % (13) |
| PRIMM | 161 | 17.4 % (28) | 46.0 % (74) | 8.7 % (14) | 28.0 % (45) |
| MDAnderson-16S | 481 | 24.1 % (116) | 15.2 % (73) | 58.6 % (282) | 2.1 % (10) |
| MDAnderson-WGS | 192 | 19.8 % (38) | 11.5 % (22) | 68.2 % (131) | 0.5 % (1) |

### core_K8

| cohort | n | EM1 | EM2 | EM3 | EM4 | EM5 | EM6 | EM7 | EM8 |
|---|---|---|---|---|---|---|---|---|---|
| AGP (ASV level) | 9,127 | 27.6 % | 25.8 % | 12.5 % | 10.1 % | 10.3 % | 9.6 % | 3.5 % | 0.4 % |
| UPMC-adjuvant | 67 | 13.4 % (9) | 32.8 % (22) | 7.5 % (5) | 23.9 % (16) | 3.0 % (2) | 11.9 % (8) | 6.0 % (4) | 1.5 % (1) |
| UPMC-advanced | 140 | 17.1 % (24) | 33.6 % (47) | 9.3 % (13) | 24.3 % (34) | 4.3 % (6) | 5.0 % (7) | 5.7 % (8) | 0.7 % (1) |
| PRIMM | 161 | 14.3 % (23) | 10.6 % (17) | 26.1 % (42) | 17.4 % (28) | 0.0 % (0) | 0.6 % (1) | 31.1 % (50) | 0.0 % (0) |
| MDAnderson-16S | 481 | 16.6 % (80) | 39.7 % (191) | 8.5 % (41) | 6.0 % (29) | 4.0 % (19) | 23.5 % (113) | 1.5 % (7) | 0.2 % (1) |
| MDAnderson-WGS | 192 | 15.6 % (30) | 46.4 % (89) | 3.6 % (7) | 6.8 % (13) | 1.0 % (2) | 26.0 % (50) | 0.0 % (0) | 0.5 % (1) |

### core_K14

| cohort | n | EM1 | EM2 | EM3 | EM4 | EM5 | EM6 | EM7 | EM8 | EM9 | EM10 | EM11 | EM12 | EM13 | EM14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AGP (ASV level) | 9,127 | 26.2 % | 21.5 % | 9.9 % | 8.1 % | 5.0 % | 5.0 % | 4.8 % | 4.8 % | 4.8 % | 3.3 % | 3.3 % | 0.8 % | 2.1 % | 0.4 % |
| UPMC-adjuvant | 67 | 31.3 % (21) | 10.4 % (7) | 13.4 % (9) | 4.5 % (3) | 6.0 % (4) | 16.4 % (11) | 3.0 % (2) | 0.0 % (0) | 1.5 % (1) | 11.9 % (8) | 0.0 % (0) | 0.0 % (0) | 0.0 % (0) | 1.5 % (1) |
| UPMC-advanced | 140 | 33.6 % (47) | 12.1 % (17) | 5.7 % (8) | 5.0 % (7) | 5.7 % (8) | 19.3 % (27) | 2.9 % (4) | 1.4 % (2) | 2.9 % (4) | 8.6 % (12) | 0.0 % (0) | 1.4 % (2) | 0.7 % (1) | 0.7 % (1) |
| PRIMM | 161 | 10.6 % (17) | 9.9 % (16) | 1.2 % (2) | 0.6 % (1) | 1.9 % (3) | 25.5 % (41) | 11.2 % (18) | 8.1 % (13) | 3.7 % (6) | 26.7 % (43) | 0.0 % (0) | 0.6 % (1) | 0.0 % (0) | 0.0 % (0) |
| MDAnderson-16S | 481 | 39.5 % (190) | 14.8 % (71) | 23.7 % (114) | 1.7 % (8) | 1.7 % (8) | 2.9 % (14) | 1.7 % (8) | 5.4 % (26) | 3.3 % (16) | 1.9 % (9) | 1.9 % (9) | 1.5 % (7) | 0.0 % (0) | 0.2 % (1) |
| MDAnderson-WGS | 192 | 46.4 % (89) | 10.9 % (21) | 26.6 % (51) | 2.6 % (5) | 2.1 % (4) | 1.6 % (3) | 1.6 % (3) | 2.6 % (5) | 4.2 % (8) | 0.0 % (0) | 0.0 % (0) | 1.0 % (2) | 0.0 % (0) | 0.5 % (1) |

### broad_K6

| cohort | n | EM1 | EM2 | EM3 | EM4 | EM5 | EM6 |
|---|---|---|---|---|---|---|---|
| AGP (ASV level) | 9,127 | 25.8 % | 20.1 % | 19.5 % | 18.9 % | 8.4 % | 7.2 % |
| UPMC-adjuvant | 67 | 13.4 % (9) | 22.4 % (15) | 31.3 % (21) | 10.4 % (7) | 22.4 % (15) | 0.0 % (0) |
| UPMC-advanced | 140 | 23.6 % (33) | 17.1 % (24) | 27.1 % (38) | 9.3 % (13) | 22.9 % (32) | 0.0 % (0) |
| PRIMM | 161 | 8.1 % (13) | 29.8 % (48) | 8.1 % (13) | 8.7 % (14) | 45.3 % (73) | 0.0 % (0) |
| MDAnderson-16S | 481 | 12.1 % (58) | 3.5 % (17) | 62.2 % (299) | 17.0 % (82) | 5.0 % (24) | 0.2 % (1) |
| MDAnderson-WGS | 192 | 8.9 % (17) | 1.6 % (3) | 69.8 % (134) | 17.2 % (33) | 2.6 % (5) | 0.0 % (0) |

### broad_K8

| cohort | n | EM1 | EM2 | EM3 | EM4 | EM5 | EM6 | EM7 | EM8 |
|---|---|---|---|---|---|---|---|---|---|
| AGP (ASV level) | 9,127 | 19.4 % | 17.0 % | 15.8 % | 12.8 % | 12.5 % | 9.3 % | 6.8 % | 6.4 % |
| UPMC-adjuvant | 67 | 25.4 % (17) | 10.4 % (7) | 4.5 % (3) | 26.9 % (18) | 17.9 % (12) | 0.0 % (0) | 0.0 % (0) | 14.9 % (10) |
| UPMC-advanced | 140 | 31.4 % (44) | 6.4 % (9) | 10.0 % (14) | 20.0 % (28) | 14.3 % (20) | 2.1 % (3) | 0.0 % (0) | 15.7 % (22) |
| PRIMM | 161 | 8.1 % (13) | 8.1 % (13) | 8.7 % (14) | 31.7 % (51) | 5.6 % (9) | 2.5 % (4) | 0.0 % (0) | 35.4 % (57) |
| MDAnderson-16S | 481 | 23.5 % (113) | 4.0 % (19) | 14.8 % (71) | 2.9 % (14) | 49.9 % (240) | 1.2 % (6) | 0.2 % (1) | 3.5 % (17) |
| MDAnderson-WGS | 192 | 16.7 % (32) | 5.2 % (10) | 18.2 % (35) | 1.6 % (3) | 56.8 % (109) | 0.5 % (1) | 0.0 % (0) | 1.0 % (2) |

### broad_K13

| cohort | n | EM1 | EM2 | EM3 | EM4 | EM5 | EM6 | EM7 | EM8 | EM9 | EM10 | EM11 | EM12 | EM13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AGP (ASV level) | 9,127 | 17.5 % | 11.7 % | 9.6 % | 9.3 % | 8.7 % | 7.2 % | 6.6 % | 6.3 % | 5.6 % | 5.1 % | 5.1 % | 4.5 % | 2.7 % |
| UPMC-adjuvant | 67 | 9.0 % (6) | 17.9 % (12) | 4.5 % (3) | 6.0 % (4) | 13.4 % (9) | 11.9 % (8) | 0.0 % (0) | 28.4 % (19) | 4.5 % (3) | 0.0 % (0) | 1.5 % (1) | 3.0 % (2) | 0.0 % (0) |
| UPMC-advanced | 140 | 12.9 % (18) | 22.9 % (32) | 5.7 % (8) | 2.9 % (4) | 11.4 % (16) | 3.6 % (5) | 0.7 % (1) | 25.0 % (35) | 5.0 % (7) | 0.7 % (1) | 3.6 % (5) | 5.7 % (8) | 0.0 % (0) |
| PRIMM | 161 | 5.6 % (9) | 3.7 % (6) | 2.5 % (4) | 6.2 % (10) | 5.0 % (8) | 3.1 % (5) | 1.2 % (2) | 36.6 % (59) | 8.7 % (14) | 0.6 % (1) | 5.6 % (9) | 21.1 % (34) | 0.0 % (0) |
| MDAnderson-16S | 481 | 6.4 % (31) | 15.0 % (72) | 3.1 % (15) | 2.5 % (12) | 20.2 % (97) | 32.6 % (157) | 1.2 % (6) | 2.9 % (14) | 0.2 % (1) | 6.0 % (29) | 7.3 % (35) | 2.5 % (12) | 0.0 % (0) |
| MDAnderson-WGS | 192 | 7.3 % (14) | 12.0 % (23) | 2.6 % (5) | 1.0 % (2) | 32.8 % (63) | 34.4 % (66) | 0.0 % (0) | 1.6 % (3) | 0.5 % (1) | 1.6 % (3) | 5.2 % (10) | 1.0 % (2) | 0.0 % (0) |

### lps_K4

| cohort | n | EM1 | EM2 | EM3 | EM4 |
|---|---|---|---|---|---|
| AGP (ASV level) | 9,127 | 31.3 % | 31.1 % | 22.6 % | 14.9 % |
| UPMC-adjuvant | 67 | 11.9 % (8) | 46.3 % (31) | 3.0 % (2) | 38.8 % (26) |
| UPMC-advanced | 140 | 10.0 % (14) | 29.3 % (41) | 16.4 % (23) | 44.3 % (62) |
| PRIMM | 161 | 27.3 % (44) | 6.8 % (11) | 10.6 % (17) | 55.3 % (89) |
| MDAnderson-16S | 481 | 26.0 % (125) | 48.4 % (233) | 7.7 % (37) | 17.9 % (86) |
| MDAnderson-WGS | 192 | 19.3 % (37) | 57.8 % (111) | 2.6 % (5) | 20.3 % (39) |

### lps_K14

| cohort | n | EM1 | EM2 | EM3 | EM4 | EM5 | EM6 | EM7 | EM8 | EM9 | EM10 | EM11 | EM12 | EM13 | EM14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AGP (ASV level) | 9,127 | 16.9 % | 15.8 % | 14.7 % | 11.2 % | 10.6 % | 6.6 % | 4.4 % | 3.9 % | 3.2 % | 3.2 % | 2.8 % | 2.5 % | 2.0 % | 2.0 % |
| UPMC-adjuvant | 67 | 10.4 % (7) | 13.4 % (9) | 28.4 % (19) | 0.0 % (0) | 3.0 % (2) | 4.5 % (3) | 3.0 % (2) | 0.0 % (0) | 1.5 % (1) | 6.0 % (4) | 13.4 % (9) | 14.9 % (10) | 1.5 % (1) | 0.0 % (0) |
| UPMC-advanced | 140 | 9.3 % (13) | 14.3 % (20) | 13.6 % (19) | 4.3 % (6) | 1.4 % (2) | 10.7 % (15) | 2.9 % (4) | 0.0 % (0) | 2.1 % (3) | 15.7 % (22) | 11.4 % (16) | 14.3 % (20) | 0.0 % (0) | 0.0 % (0) |
| PRIMM | 161 | 5.6 % (9) | 3.7 % (6) | 3.1 % (5) | 5.6 % (9) | 7.5 % (12) | 7.5 % (12) | 8.1 % (13) | 0.0 % (0) | 7.5 % (12) | 10.6 % (17) | 13.0 % (21) | 27.3 % (44) | 0.6 % (1) | 0.0 % (0) |
| MDAnderson-16S | 481 | 11.9 % (57) | 9.8 % (47) | 34.9 % (168) | 2.3 % (11) | 3.1 % (15) | 14.3 % (69) | 1.7 % (8) | 2.5 % (12) | 1.5 % (7) | 10.6 % (51) | 2.3 % (11) | 4.4 % (21) | 0.8 % (4) | 0.0 % (0) |
| MDAnderson-WGS | 192 | 4.2 % (8) | 5.7 % (11) | 47.4 % (91) | 0.5 % (1) | 1.6 % (3) | 19.3 % (37) | 1.6 % (3) | 1.0 % (2) | 0.5 % (1) | 14.6 % (28) | 0.5 % (1) | 3.1 % (6) | 0.0 % (0) | 0.0 % (0) |

## (4) Calibration

| calibration | clustering | n | agreement | kappa | chance agreement | Spearman of the matrix score (genus-based vs ASV-level / 16S vs WGS) |
|---|---|---|---|---|---|---|
| AGP genome path (normalised ASVs by genus) | core_K2 | 9,127 | 94.1 % | 0.816 | 67.7 % | 0.978 |
| AGP genome path (normalised ASVs by genus) | core_K4 | 9,127 | 81.6 % | 0.732 | 31.5 % | 0.978 |
| AGP genome path (normalised ASVs by genus) | core_K8 | 9,127 | 72.0 % | 0.651 | 19.8 % | 0.978 |
| AGP genome path (normalised ASVs by genus) | core_K14 | 9,127 | 66.3 % | 0.602 | 15.5 % | 0.978 |
| AGP genome path (normalised ASVs by genus) | broad_K6 | 9,127 | 78.4 % | 0.728 | 20.8 % | 0.984 |
| AGP genome path (normalised ASVs by genus) | broad_K8 | 9,127 | 73.8 % | 0.693 | 14.6 % | 0.984 |
| AGP genome path (normalised ASVs by genus) | broad_K13 | 9,127 | 67.7 % | 0.642 | 9.7 % | 0.984 |
| AGP genome path (normalised ASVs by genus) | lps_K4 | 9,127 | 95.9 % | 0.944 | 26.8 % | 0.998 |
| AGP genome path (normalised ASVs by genus) | lps_K14 | 9,127 | 93.0 % | 0.921 | 11.2 % | 0.998 |
| AGP 16S path (step-21 genus reads / c_eff) | core_K2 | 9,127 | 92.6 % | 0.775 | 67.3 % | 0.962 |
| AGP 16S path (step-21 genus reads / c_eff) | core_K4 | 9,127 | 78.2 % | 0.681 | 31.5 % | 0.962 |
| AGP 16S path (step-21 genus reads / c_eff) | core_K8 | 9,127 | 67.4 % | 0.593 | 19.8 % | 0.962 |
| AGP 16S path (step-21 genus reads / c_eff) | core_K14 | 9,127 | 61.6 % | 0.545 | 15.6 % | 0.962 |
| AGP 16S path (step-21 genus reads / c_eff) | broad_K6 | 9,127 | 74.4 % | 0.677 | 20.8 % | 0.967 |
| AGP 16S path (step-21 genus reads / c_eff) | broad_K8 | 9,127 | 70.2 % | 0.650 | 14.8 % | 0.967 |
| AGP 16S path (step-21 genus reads / c_eff) | broad_K13 | 9,127 | 62.3 % | 0.581 | 10.0 % | 0.967 |
| AGP 16S path (step-21 genus reads / c_eff) | lps_K4 | 9,127 | 88.5 % | 0.843 | 26.9 % | 0.968 |
| AGP 16S path (step-21 genus reads / c_eff) | lps_K14 | 9,127 | 82.5 % | 0.803 | 11.2 % | 0.968 |
| MD Anderson same-stool pairs (16S vs WGS) | core_K2 | 191 | 91.1 % | 0.475 | 83.0 % | 0.761 |
| MD Anderson same-stool pairs (16S vs WGS) | core_K4 | 191 | 80.1 % | 0.626 | 46.8 % | 0.761 |
| MD Anderson same-stool pairs (16S vs WGS) | core_K8 | 191 | 61.3 % | 0.469 | 27.1 % | 0.761 |
| MD Anderson same-stool pairs (16S vs WGS) | core_K14 | 191 | 58.6 % | 0.443 | 25.8 % | 0.761 |
| MD Anderson same-stool pairs (16S vs WGS) | broad_K6 | 191 | 72.3 % | 0.462 | 48.5 % | 0.807 |
| MD Anderson same-stool pairs (16S vs WGS) | broad_K8 | 191 | 77.0 % | 0.633 | 37.2 % | 0.807 |
| MD Anderson same-stool pairs (16S vs WGS) | broad_K13 | 191 | 61.3 % | 0.506 | 21.5 % | 0.807 |
| MD Anderson same-stool pairs (16S vs WGS) | lps_K4 | 191 | 74.9 % | 0.607 | 36.1 % | 0.879 |
| MD Anderson same-stool pairs (16S vs WGS) | lps_K14 | 191 | 62.3 % | 0.521 | 21.3 % | 0.879 |

### EC-profile displacement (genus-based vs ASV-level profile of the same AGP sample; random AGP pairs for scale)

| calibration | matrix | n | Bray-Curtis same sample median (q90) | Bray-Curtis random pair median | share of samples below the random median | Aitchison same median | Aitchison random median |
|---|---|---|---|---|---|---|---|
| AGP 16S path (step-21 genus reads / c_eff) | broad | 9,127 | 0.043 (0.082) | 0.152 | 99.0 % | 1.563 | 5.889 |
| AGP 16S path (step-21 genus reads / c_eff) | core | 9,127 | 0.017 (0.045) | 0.068 | 96.4 % | 0.545 | 1.777 |
| AGP 16S path (step-21 genus reads / c_eff) | lps | 9,127 | 0.005 (0.016) | 0.042 | 99.3 % | 0.322 | 2.871 |
| AGP genome path (normalised ASVs by genus) | broad | 9,127 | 0.039 (0.077) | 0.153 | 99.1 % | 1.468 | 5.946 |
| AGP genome path (normalised ASVs by genus) | core | 9,127 | 0.015 (0.042) | 0.068 | 96.8 % | 0.504 | 1.769 |
| AGP genome path (normalised ASVs by genus) | lps | 9,127 | 0.001 (0.006) | 0.043 | 99.5 % | 0.243 | 2.867 |

MD Anderson same-stool pairs used: 191 (step-4 pair list restricted to samples present in both enzyme assignment tables).

### Verdict per clustering (rule: trusted = AGP genome-path agreement >= 90 %, AGP 16S-path >= 80 %, pair agreement >= 70 %, all kappa >= 0.5; usable with caution = all three agreements >= 60 %; else needs calibration)

| clustering | AGP genome path | AGP 16S path | MD Anderson pairs | min kappa | verdict |
|---|---|---|---|---|---|
| core_K2 | 94.1 % | 92.6 % | 91.1 % | 0.475 | **usable with caution** |
| core_K4 | 81.6 % | 78.2 % | 80.1 % | 0.626 | **usable with caution** |
| core_K8 | 72.0 % | 67.4 % | 61.3 % | 0.469 | **usable with caution** |
| core_K14 | 66.3 % | 61.6 % | 58.6 % | 0.443 | **needs calibration** |
| broad_K6 | 78.4 % | 74.4 % | 72.3 % | 0.462 | **usable with caution** |
| broad_K8 | 73.8 % | 70.2 % | 77.0 % | 0.633 | **usable with caution** |
| broad_K13 | 67.7 % | 62.3 % | 61.3 % | 0.506 | **usable with caution** |
| lps_K4 | 95.9 % | 88.5 % | 74.9 % | 0.607 | **trusted** |
| lps_K14 | 93.0 % | 82.5 % | 62.3 % | 0.521 | **usable with caution** |

## Outputs

- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-5-assign-to-enzyme-microbiotypes/genus_ec_copies.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-5-assign-to-enzyme-microbiotypes/inferred_ec_<cohort>.csv (cluster only)
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-5-assign-to-enzyme-microbiotypes/enzyme_assignments_<cohort>.csv, enzyme_assignments_all_cohorts.csv (cluster only)
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-5-assign-to-enzyme-microbiotypes/component_shares_by_cohort.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-5-assign-to-enzyme-microbiotypes/coverage_by_cohort.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-5-assign-to-enzyme-microbiotypes/unmatched_genera.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-5-assign-to-enzyme-microbiotypes/validation_asv_level.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-5-assign-to-enzyme-microbiotypes/calibration_agreement.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-5-assign-to-enzyme-microbiotypes/ec_displacement.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-5-assign-to-enzyme-microbiotypes/trusted_K.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-5-assign-to-enzyme-microbiotypes/pairs_enzyme_assignments.csv, agp_genus_based_assignments.csv (cluster only)
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-5-assign-to-enzyme-microbiotypes/fig_tumap_enzyme_<clustering>.{png,svg,pdf}
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-5-assign-to-enzyme-microbiotypes/fig_component_shares_by_cohort
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-5-assign-to-enzyme-microbiotypes/fig_calibration_agreement
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-5-assign-to-enzyme-microbiotypes/fig_ec_displacement
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-5-assign-to-enzyme-microbiotypes/panels
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-5-assign-to-enzyme-microbiotypes/variable_codebook.md / .csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-5-assign-to-enzyme-microbiotypes/commands.sh
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-5-assign-to-enzyme-microbiotypes/notes_for_docs.md

Run: 2026-12-15 17:04, 313 s, /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python.
