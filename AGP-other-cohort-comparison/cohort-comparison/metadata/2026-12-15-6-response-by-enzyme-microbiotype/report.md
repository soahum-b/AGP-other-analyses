# Cohort comparison step 6 - response by enzyme microbiotype and by inferred enzyme score

Labelled patients (all labelled set, one earliest stool each): UPMC-adjuvant 62 (48 R / 14 NR); UPMC-advanced 135 (86 R / 49 NR); PRIMM 161 (91 R / 70 NR); MDAnderson-16S 293 (193 R / 100 NR); MDAnderson-WGS 167 (106 R / 61 NR); strict-baseline set 18 patients.
Cohort sets: S1 = UPMC-adjuvant + UPMC-advanced + PRIMM + MDAnderson-16S (every patient once; the set to quote); ALL5 adds MDAnderson-WGS (the same 191 MD Anderson patients a second time; completeness only). Clusterings: core K = 2, 4, 8, 14; broad K = 6, 13; lps K = 4, 14. Step-5 verdicts: core_K2 usable with caution, core_K4 usable with caution, core_K8 usable with caution, core_K14 needs calibration, broad_K6 usable with caution, broad_K8 usable with caution, broad_K13 usable with caution, lps_K4 trusted, lps_K14 usable with caution. UPF-enriched enzyme clusters (step 7): broad_K6 EM6, broad_K8 EM7 (table check identical: True).
Metafor cross-check of the DL pooling: max |difference in pooled log OR| = 3.33e-15.

## Per-cohort tables with Fisher p < 0.05 (all labelled set; q_BH within clustering and cohort)

| grouping | cohort | R/n in | R/n out | OR (Woolf CI) | Fisher p | q_BH | step-5 verdict |
|---|---|---|---|---|---|---|---|
| core_K2_EM1 | UPMC-advanced | 49/86 | 37/49 | 0.43 (0.20-0.94) | 0.0405 | 0.041 | usable with caution |
| core_K2_EM2 | UPMC-advanced | 37/49 | 49/86 | 2.33 (1.07-5.07) | 0.0405 | 0.041 | usable with caution |
| core_K4_EM2 | MDAnderson-WGS | 6/18 | 100/149 | 0.25 (0.09-0.69) | 0.00819 | 0.033 | usable with caution |
| core_K8_EM4 | MDAnderson-16S | 7/18 | 186/275 | 0.30 (0.11-0.81) | 0.0192 | 0.15 | usable with caution |
| core_K8_EM4 | MDAnderson-WGS | 2/10 | 104/157 | 0.13 (0.03-0.62) | 0.00518 | 0.036 | usable with caution |
| core_K14_EM6 | MDAnderson-16S | 2/8 | 191/285 | 0.16 (0.03-0.83) | 0.0207 | 0.27 | needs calibration |
| core_K14_EM7 | PRIMM | 4/18 | 87/143 | 0.18 (0.06-0.59) | 0.00228 | 0.025 | needs calibration |
| core_K14_EM8 | PRIMM | 11/13 | 80/148 | 4.67 (1.00-21.83) | 0.0412 | 0.23 | needs calibration |
| core_K14_EM9 | MDAnderson-WGS | 1/6 | 105/161 | 0.11 (0.01-0.94) | 0.0249 | 0.27 | needs calibration |
| broad_K6_EM1 | MDAnderson-16S | 26/31 | 167/262 | 2.96 (1.10-7.96) | 0.0274 | 0.14 | usable with caution |
| broad_K13_EM2 | PRIMM | 6/6 | 85/155 | 10.72 (0.59-193.60) | 0.0362 | 0.42 | usable with caution |
| broad_K13_EM2 | MDAnderson-WGS | 19/21 | 87/146 | 6.44 (1.45-28.70) | 0.00654 | 0.072 | usable with caution |
| lps_K4_EM2 | MDAnderson-WGS | 67/95 | 39/72 | 2.02 (1.07-3.84) | 0.0354 | 0.13 | trusted |
| lps_K14_EM5 | MDAnderson-WGS | 0/3 | 106/164 | 0.08 (0.00-1.55) | 0.0472 | 0.57 | usable with caution |
| lps_K14_EM9 | MDAnderson-16S | 1/5 | 192/288 | 0.13 (0.01-1.13) | 0.0479 | 0.62 | usable with caution |
| lps_K14_EM12 | PRIMM | 17/44 | 74/117 | 0.37 (0.18-0.75) | 0.00716 | 0.086 | usable with caution |

## S1 pooled logistic regression (R ~ in group + cohort), all labelled set

| grouping | n | n in | OR (95 % CI) | p | q_BH within clustering | DL pooled OR (k) | I2 | step-5 verdict |
|---|---|---|---|---|---|---|---|---|
| core_K2_EM1 | 651 | 435 | 0.91 (0.62-1.35) | 0.646 | 0.65 | 0.94 (0.50-1.76) (k = 4) | 58 % | usable with caution |
| core_K2_EM2 | 651 | 216 | 1.10 (0.74-1.62) | 0.646 | 0.65 | 1.06 (0.57-1.99) (k = 4) | 58 % | usable with caution |
| core_K4_EM1 | 651 | 148 | 1.30 (0.88-1.94) | 0.189 | 0.57 | 1.30 (0.87-1.94) (k = 4) | 0 % | usable with caution |
| core_K4_EM2 | 651 | 191 | 0.87 (0.60-1.25) | 0.437 | 0.58 | 0.86 (0.60-1.24) (k = 4) | 0 % | usable with caution |
| core_K4_EM3 | 651 | 243 | 1.05 (0.72-1.52) | 0.807 | 0.81 | 1.04 (0.72-1.51) (k = 4) | 0 % | usable with caution |
| core_K4_EM4 | 651 | 69 | 0.74 (0.43-1.28) | 0.286 | 0.57 | 0.72 (0.35-1.46) (k = 4) | 23 % | usable with caution |
| core_K8_EM1 | 651 | 107 | 1.30 (0.83-2.03) | 0.255 | 0.66 | 1.29 (0.82-2.03) (k = 4) | 0 % | usable with caution |
| core_K8_EM2 | 651 | 189 | 0.84 (0.58-1.21) | 0.347 | 0.66 | 0.89 (0.51-1.56) (k = 4) | 43 % | usable with caution |
| core_K8_EM3 | 651 | 88 | 0.87 (0.54-1.40) | 0.57 | 0.66 | 0.87 (0.54-1.40) (k = 4) | 0 % | usable with caution |
| core_K8_EM4 | 651 | 94 | 0.97 (0.61-1.56) | 0.913 | 0.91 | 0.87 (0.35-2.18) (k = 4) | 71 % | usable with caution |
| core_K8_EM5 | 651 | 20 | 0.77 (0.31-1.93) | 0.577 | 0.66 | 0.51 (0.09-2.73) (k = 3) | 56 % | usable with caution |
| core_K8_EM6 | 651 | 84 | 1.65 (0.96-2.86) | 0.0704 | 0.56 | 1.62 (0.94-2.77) (k = 4) | 0 % | usable with caution |
| core_K8_EM7 | 651 | 66 | 0.84 (0.48-1.48) | 0.543 | 0.66 | 0.80 (0.45-1.43) (k = 4) | 0 % | usable with caution |
| core_K8_EM8 | 651 | 3 | 0.21 (0.02-2.46) | 0.216 | 0.66 | 0.30 (0.05-1.97) (k = 3) | 0 % | usable with caution |
| core_K14_EM1 | 651 | 188 | 0.89 (0.62-1.29) | 0.543 | 0.59 | 0.98 (0.53-1.81) (k = 4) | 50 % | needs calibration |
| core_K14_EM2 | 651 | 85 | 1.57 (0.94-2.61) | 0.0857 | 0.38 | 1.56 (0.94-2.61) (k = 4) | 0 % | needs calibration |
| core_K14_EM3 | 651 | 86 | 1.59 (0.93-2.71) | 0.0886 | 0.38 | 1.58 (0.93-2.70) (k = 4) | 0 % | needs calibration |
| core_K14_EM4 | 651 | 15 | 0.44 (0.15-1.24) | 0.119 | 0.39 | 0.45 (0.16-1.27) (k = 4) | 0 % | needs calibration |
| core_K14_EM5 | 651 | 21 | 0.67 (0.27-1.65) | 0.385 | 0.58 | 0.60 (0.23-1.55) (k = 4) | 0 % | needs calibration |
| core_K14_EM6 | 651 | 86 | 1.25 (0.76-2.08) | 0.381 | 0.58 | 1.07 (0.44-2.60) (k = 4) | 58 % | needs calibration |
| core_K14_EM7 | 651 | 30 | 0.40 (0.18-0.85) | 0.0174 | 0.23 | 0.46 (0.16-1.31) (k = 4) | 27 % | needs calibration |
| core_K14_EM8 | 651 | 35 | 1.35 (0.64-2.84) | 0.425 | 0.58 | 1.35 (0.36-5.07) (k = 3) | 52 % | needs calibration |
| core_K14_EM9 | 651 | 19 | 0.64 (0.25-1.60) | 0.339 | 0.58 | 0.54 (0.16-1.88) (k = 4) | 30 % | needs calibration |
| core_K14_EM10 | 651 | 67 | 0.87 (0.50-1.50) | 0.61 | 0.61 | 0.85 (0.48-1.49) (k = 4) | 0 % | needs calibration |
| core_K14_EM11 | 651 | 9 | 1.84 (0.38-9.05) | 0.451 | 0.58 | n.e. (< 3 cohorts) |  | needs calibration |
| core_K14_EM12 | 651 | 6 | 0.57 (0.11-2.85) | 0.491 | 0.58 | 0.60 (0.12-2.96) (k = 3) | 0 % | needs calibration |
| core_K14_EM13 | 651 | 1 | n.e. | | | n.e. (< 3 cohorts) |  | needs calibration |
| core_K14_EM14 | 651 | 3 | 0.21 (0.02-2.46) | 0.216 | 0.56 | 0.30 (0.05-1.97) (k = 3) | 0 % | needs calibration |
| broad_K6_EM1 | 651 | 82 | 1.62 (0.96-2.75) | 0.0715 | 0.36 | 1.57 (0.89-2.75) (k = 4) | 5 % | usable with caution |
| broad_K6_EM2 | 651 | 99 | 0.80 (0.50-1.27) | 0.346 | 0.69 | 0.80 (0.50-1.27) (k = 4) | 0 % | usable with caution |
| broad_K6_EM3 | 651 | 252 | 1.02 (0.70-1.49) | 0.912 | 0.91 | 1.02 (0.70-1.49) (k = 4) | 0 % | usable with caution |
| broad_K6_EM4 | 651 | 84 | 0.82 (0.51-1.32) | 0.411 | 0.69 | 0.82 (0.51-1.32) (k = 4) | 0 % | usable with caution |
| broad_K6_EM5 | 651 | 134 | 0.97 (0.63-1.50) | 0.908 | 0.91 | 0.92 (0.52-1.61) (k = 4) | 35 % | usable with caution |
| broad_K6_EM6 | 651 | 0 | n.e. | | | n.e. (< 3 cohorts) |  | usable with caution |
| broad_K13_EM1 | 651 | 49 | 1.42 (0.74-2.71) | 0.294 | 0.74 | 1.40 (0.73-2.70) (k = 4) | 0 % | usable with caution |
| broad_K13_EM2 | 651 | 88 | 1.38 (0.84-2.29) | 0.207 | 0.74 | 1.50 (0.55-4.05) (k = 4) | 55 % | usable with caution |
| broad_K13_EM3 | 651 | 23 | 1.03 (0.43-2.49) | 0.941 | 0.95 | 0.97 (0.40-2.38) (k = 4) | 0 % | usable with caution |
| broad_K13_EM4 | 651 | 25 | 0.71 (0.31-1.61) | 0.413 | 0.83 | 0.71 (0.29-1.73) (k = 4) | 0 % | usable with caution |
| broad_K13_EM5 | 651 | 93 | 0.64 (0.40-1.00) | 0.0524 | 0.63 | 0.64 (0.40-1.03) (k = 4) | 0 % | usable with caution |
| broad_K13_EM6 | 651 | 109 | 1.18 (0.73-1.89) | 0.499 | 0.85 | 1.17 (0.73-1.89) (k = 4) | 0 % | usable with caution |
| broad_K13_EM7 | 651 | 6 | 3.06 (0.35-26.55) | 0.309 | 0.74 | 1.50 (0.22-10.30) (k = 3) | 15 % | usable with caution |
| broad_K13_EM8 | 651 | 122 | 1.04 (0.66-1.61) | 0.879 | 0.95 | 1.03 (0.66-1.61) (k = 4) | 0 % | usable with caution |
| broad_K13_EM9 | 651 | 25 | 0.55 (0.24-1.25) | 0.154 | 0.74 | 0.49 (0.16-1.47) (k = 4) | 29 % | usable with caution |
| broad_K13_EM10 | 651 | 19 | 1.16 (0.43-3.14) | 0.767 | 0.95 | 1.12 (0.42-2.96) (k = 3) | 0 % | usable with caution |
| broad_K13_EM11 | 651 | 42 | 1.02 (0.53-1.97) | 0.955 | 0.95 | 0.95 (0.49-1.82) (k = 4) | 0 % | usable with caution |
| broad_K13_EM12 | 651 | 50 | 0.92 (0.50-1.71) | 0.797 | 0.95 | 0.85 (0.42-1.71) (k = 4) | 6 % | usable with caution |
| broad_K13_EM13 | 651 | 0 | n.e. | | | n.e. (< 3 cohorts) |  | usable with caution |
| lps_K4_EM1 | 651 | 145 | 0.86 (0.58-1.26) | 0.431 | 0.98 | 0.85 (0.58-1.26) (k = 4) | 0 % | trusted |
| lps_K4_EM2 | 651 | 212 | 1.12 (0.77-1.62) | 0.554 | 0.98 | 1.11 (0.76-1.62) (k = 4) | 2 % | trusted |
| lps_K4_EM3 | 651 | 61 | 1.05 (0.60-1.84) | 0.853 | 0.98 | 1.01 (0.55-1.86) (k = 4) | 9 % | trusted |
| lps_K4_EM4 | 651 | 233 | 1.00 (0.70-1.43) | 0.98 | 0.98 | 1.00 (0.70-1.43) (k = 4) | 0 % | trusted |
| lps_K14_EM1 | 651 | 61 | 0.95 (0.54-1.65) | 0.852 | 0.87 | 0.95 (0.54-1.66) (k = 4) | 0 % | usable with caution |
| lps_K14_EM2 | 651 | 60 | 1.05 (0.59-1.85) | 0.874 | 0.87 | 1.01 (0.56-1.80) (k = 4) | 0 % | usable with caution |
| lps_K14_EM3 | 651 | 136 | 1.17 (0.76-1.79) | 0.475 | 0.85 | 1.16 (0.75-1.78) (k = 4) | 0 % | usable with caution |
| lps_K14_EM4 | 651 | 19 | 0.88 (0.35-2.25) | 0.793 | 0.87 | 0.93 (0.25-3.51) (k = 3) | 31 % | usable with caution |
| lps_K14_EM5 | 651 | 26 | 1.39 (0.59-3.29) | 0.45 | 0.85 | 1.25 (0.54-2.93) (k = 4) | 0 % | usable with caution |
| lps_K14_EM6 | 651 | 73 | 0.63 (0.38-1.04) | 0.0688 | 0.41 | 0.63 (0.38-1.03) (k = 4) | 0 % | usable with caution |
| lps_K14_EM7 | 651 | 25 | 0.93 (0.41-2.14) | 0.866 | 0.87 | 0.87 (0.38-2.00) (k = 4) | 0 % | usable with caution |
| lps_K14_EM8 | 651 | 8 | 3.73 (0.45-30.72) | 0.222 | 0.67 | n.e. (< 3 cohorts) |  | usable with caution |
| lps_K14_EM9 | 651 | 21 | 1.31 (0.51-3.35) | 0.568 | 0.85 | 0.96 (0.18-5.11) (k = 4) | 54 % | usable with caution |
| lps_K14_EM10 | 651 | 78 | 1.42 (0.84-2.38) | 0.189 | 0.67 | 1.35 (0.76-2.40) (k = 4) | 11 % | usable with caution |
| lps_K14_EM11 | 651 | 52 | 1.22 (0.65-2.26) | 0.537 | 0.85 | 1.17 (0.63-2.18) (k = 4) | 0 % | usable with caution |
| lps_K14_EM12 | 651 | 88 | 0.60 (0.37-0.96) | 0.0343 | 0.41 | 0.63 (0.24-1.68) (k = 4) | 69 % | usable with caution |
| lps_K14_EM13 | 651 | 4 | n.e. | | | 1.81 (0.29-11.29) (k = 3) | 0 % | usable with caution |
| lps_K14_EM14 | 651 | 0 | n.e. | | | n.e. (< 3 cohorts) |  | usable with caution |
| upf_enriched_broad_K6_EM6 | 651 | 0 | n.e. | | | n.e. (< 3 cohorts) |  | n/a (two clusterings) |
| upf_enriched_broad_K8_EM7 | 651 | 0 | n.e. | | | n.e. (< 3 cohorts) |  | n/a (two clusterings) |
| upf_enriched_union | 651 | 0 | n.e. | | | n.e. (< 3 cohorts) |  | n/a (two clusterings) |

## Inferred scores by response

| score | cohort | n | median R | median NR | AUC (R higher) | Mann-Whitney p | OR per SD (95 % CI) | p |
|---|---|---|---|---|---|---|---|---|
| mucin_core_score | UPMC-adjuvant | 62 | 8,512 | 5,686 | 0.567 | 0.454 | 1.28 (0.69-2.38) | 0.433 |
| mucin_core_score | UPMC-advanced | 135 | 7,690 | 9,082 | 0.456 | 0.393 | 0.86 (0.60-1.23) | 0.408 |
| mucin_core_score | PRIMM | 161 | 4,069 | 3,894 | 0.560 | 0.191 | 1.23 (0.89-1.70) | 0.208 |
| mucin_core_score | MDAnderson-16S | 293 | 11,604 | 11,488 | 0.499 | 0.979 | 1.05 (0.83-1.34) | 0.667 |
| mucin_core_score | MDAnderson-WGS | 167 | 13,074 | 12,683 | 0.557 | 0.223 | 1.26 (0.92-1.72) | 0.151 |
| mucin_core_score | pooled S1 (logistic, cohort FE) | 651 | | | | | 1.07 (0.91-1.25) | 0.438 (DL 1.06, 0.90-1.25, k = 4, I2 0 %) |
| mucin_core_score | pooled ALL5 (logistic, cohort FE) | 818 | | | | | 1.10 (0.96-1.28) | 0.177 (DL 1.10, 0.95-1.28, k = 5, I2 0 %) |
| mucin_broad_score | UPMC-adjuvant | 62 | 14,554 | 11,688 | 0.560 | 0.506 | 1.27 (0.68-2.35) | 0.453 |
| mucin_broad_score | UPMC-advanced | 135 | 13,786 | 15,561 | 0.452 | 0.352 | 0.85 (0.59-1.21) | 0.354 |
| mucin_broad_score | PRIMM | 161 | 9,331 | 8,670 | 0.569 | 0.137 | 1.25 (0.90-1.73) | 0.179 |
| mucin_broad_score | MDAnderson-16S | 293 | 19,177 | 18,957 | 0.509 | 0.793 | 1.09 (0.86-1.39) | 0.489 |
| mucin_broad_score | MDAnderson-WGS | 167 | 21,149 | 20,302 | 0.564 | 0.171 | 1.29 (0.94-1.77) | 0.115 |
| mucin_broad_score | pooled S1 (logistic, cohort FE) | 651 | | | | | 1.08 (0.92-1.27) | 0.347 (DL 1.08, 0.92-1.27, k = 4, I2 0 %) |
| mucin_broad_score | pooled ALL5 (logistic, cohort FE) | 818 | | | | | 1.12 (0.97-1.30) | 0.119 (DL 1.12, 0.97-1.30, k = 5, I2 0 %) |
| lps_score | UPMC-adjuvant | 62 | 4,898 | 4,001 | 0.490 | 0.913 | 1.01 (0.55-1.83) | 0.986 |
| lps_score | UPMC-advanced | 135 | 5,094 | 4,408 | 0.507 | 0.898 | 1.01 (0.71-1.43) | 0.961 |
| lps_score | PRIMM | 161 | 2,542 | 2,874 | 0.452 | 0.301 | 0.86 (0.63-1.17) | 0.338 |
| lps_score | MDAnderson-16S | 293 | 7,196 | 7,479 | 0.424 | 0.0332 | 0.83 (0.64-1.07) | 0.152 |
| lps_score | MDAnderson-WGS | 167 | 7,845 | 8,204 | 0.425 | 0.107 | 0.89 (0.64-1.24) | 0.498 |
| lps_score | pooled S1 (logistic, cohort FE) | 651 | | | | | 0.89 (0.75-1.05) | 0.152 (DL 0.89, 0.75-1.05, k = 4, I2 0 %) |
| lps_score | pooled ALL5 (logistic, cohort FE) | 818 | | | | | 0.89 (0.77-1.03) | 0.113 (DL 0.89, 0.77-1.03, k = 5, I2 0 %) |

## Strict-baseline sensitivity: 18 patients; S1 pooled logistic estimable for 28 groupings; those with p < 0.05: none.

## Outputs

- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-6-response-by-enzyme-microbiotype/response_by_enzyme_component.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-6-response-by-enzyme-microbiotype/pooled_logistic_enzyme.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-6-response-by-enzyme-microbiotype/meta_random_effects_enzyme.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-6-response-by-enzyme-microbiotype/score_by_response.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-6-response-by-enzyme-microbiotype/fig_forest_enzyme_<clustering>.{png,svg,pdf}
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-6-response-by-enzyme-microbiotype/fig_forest_upf_enriched_enzyme
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-6-response-by-enzyme-microbiotype/fig_score_by_response
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-6-response-by-enzyme-microbiotype/fig_tumap_response_enzyme_<K*>
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-6-response-by-enzyme-microbiotype/panels
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-6-response-by-enzyme-microbiotype/variable_codebook.md / .csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-6-response-by-enzyme-microbiotype/commands.sh
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-15-6-response-by-enzyme-microbiotype/notes_for_docs.md

Run: 2026-12-15 17:17, 112 s, /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python.
