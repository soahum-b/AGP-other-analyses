# Cohort comparison step 2 - response by AGP microbiotype

Labelled patients (one earliest stool each): MDAnderson-16S 293 (193 R / 100 NR); MDAnderson-WGS 167 (106 R / 61 NR); PRIMM 161 (91 R / 70 NR); UPMC-adjuvant 62 (48 R / 14 NR); UPMC-advanced 135 (86 R / 49 NR). Strict-baseline sensitivity set: UPMC-adjuvant 3 (1 R); UPMC-advanced 15 (6 R).
OR with Woolf 95% CI (0.5 added to every cell when one is zero), Fisher exact p; DerSimonian-Laird random effects across cohorts (hand-coded; max |pooled log OR - metafor::rma(method='DL')| = 4.4e-15). A cohort enters a pooled estimate only when it has patients in both groups.

## UPF groupings of interest: is response enriched in UPF-depleted / UPF-low-like communities? (OR > 1 = yes)

`step29_K<k>`: the patient's primary-fit component is UPF-depleted vs UPF-enriched in AGP step 29 (point estimate; `_bh` = q_BH < 0.05 components only). `upf_label_noabx_K10`: the step-25 hard labels as read from step 1 (cohorts without patients in both groups show counts only). `upf_pole_*`: step-1 pole score dichotomised at 0.

| grouping | in vs out | UPMC-adjuvant OR (95% CI) R/n in vs out | UPMC-advanced OR (95% CI) R/n in vs out | PRIMM OR (95% CI) R/n in vs out | MDAnderson-16S OR (95% CI) R/n in vs out | MDAnderson-WGS OR (95% CI) R/n in vs out | pooled OR (95% CI) | p | k | tau2 | I2 | pooled, strict baseline |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| step29_K2 | UPF-depleted component (K=2, point estimate) vs UPF-enriched component | 2.47 (0.49-12.50) 14/16 vs 34/46, p=0.32 | 0.87 (0.43-1.78) 34/55 vs 52/80, p=0.72 | 0.94 (0.50-1.77) 39/70 vs 52/91, p=0.87 | 1.59 (0.87-2.91) 50/68 vs 143/225, p=0.15 | 1.35 (0.70-2.60) 44/65 vs 62/102, p=0.41 | 1.21 (0.88-1.66) | 0.24 | 5 | 0.00 | 0% | 0.10 (0.01-1.29), k=1 |
| step29_K4 | UPF-depleted component (K=4, point estimate) vs UPF-enriched component | 1.09 (0.26-4.62) 11/14 vs 37/48, p=1 | 1.19 (0.52-2.72) 22/33 vs 64/102, p=0.84 | 1.21 (0.65-2.27) 46/78 vs 45/83, p=0.63 | 1.28 (0.68-2.39) 40/57 vs 153/236, p=0.53 | 0.95 (0.45-1.97) 25/40 vs 81/127, p=1 | 1.16 (0.83-1.62) | 0.39 | 5 | 0.00 | 0% | 0.40 (0.03-5.15), k=1 |
| step29_K4_bh | UPF-depleted component (K=4, q_BH<0.05) vs UPF-enriched component (q_BH<0.05) | - (11/13 vs 0/0) | - (19/30 vs 0/0) | - (43/73 vs 0/0) | - (35/48 vs 0/0) | - (25/35 vs 0/0) | - | | 0 | |  | - |
| step29_K10 | UPF-depleted component (K=10, point estimate) vs UPF-enriched component | 0.66 (0.16-2.74) 34/45 vs 14/17, p=0.74 | 0.81 (0.39-1.69) 52/84 vs 34/51, p=0.71 | 1.66 (0.88-3.13) 58/94 vs 33/67, p=0.15 | 0.79 (0.48-1.29) 70/112 vs 123/181, p=0.38 | 1.71 (0.90-3.22) 61/88 vs 45/79, p=0.11 | 1.10 (0.74-1.63) | 0.63 | 5 | 0.07 | 37% | 2.61 (0.40-17.14), k=2 |
| step29_K10_bh | UPF-depleted component (K=10, q_BH<0.05) vs UPF-enriched component (q_BH<0.05) | not in cohort | not in cohort | - (2/2 vs 0/0) | 2.02 (0.22-18.23) 5/6 vs 57/80, p=1 | - (0/0 vs 9/15) | 2.02 (0.22-18.23) | 0.53 | 1 | 0.00 | 0% | - |
| upf_label_noabx_K10 | UPF-low (noabx K=10 MT3+MT5, step-25 labels as read) vs UPF-high (MT2) | - (1/1 vs 0/0) | not in cohort | - (5/8 vs 0/0) | 0.57 (0.12-2.78) 4/7 vs 49/70, p=0.67 | - (0/0 vs 6/9) | 0.57 (0.12-2.78) | 0.49 | 1 | 0.00 | 0% | - |
| upf_pole_noabx | UPF-low-like (pole score <= 0, noabx fit) vs UPF-high-like (> 0) | 2.20 (0.54-8.96) 18/21 vs 30/41, p=0.35 | 0.96 (0.47-1.95) 36/57 vs 50/78, p=1 | 1.36 (0.73-2.56) 55/92 vs 36/69, p=0.34 | 1.59 (0.87-2.91) 50/68 vs 143/225, p=0.15 | 1.08 (0.57-2.07) 42/65 vs 64/102, p=0.87 | 1.29 (0.94-1.76) | 0.11 | 5 | 0.00 | 0% | 0.50 (0.06-4.15), k=1 |
| upf_pole_jsd_noabx | UPF-low-like (JSD pole <= 0, noabx fit) vs UPF-high-like (> 0) | 1.38 (0.26-7.31) 9/11 vs 39/51, p=1 | 0.94 (0.38-2.34) 15/24 vs 71/111, p=1 | 1.07 (0.56-2.02) 56/98 vs 35/63, p=0.87 | 1.12 (0.59-2.11) 36/53 vs 157/240, p=0.87 | 0.75 (0.25-2.27) 8/14 vs 98/153, p=0.77 | 1.03 (0.71-1.50) | 0.86 | 5 | 0.00 | 0% | 0.90 (0.08-9.68), k=2 |
| upf_pole_primary | UPF-depleted-like (pole score <= 0, primary fit) vs UPF-enriched-like (> 0) | 1.67 (0.40-6.86) 15/18 vs 33/44, p=0.74 | 1.13 (0.55-2.32) 34/52 vs 52/83, p=0.85 | 1.38 (0.74-2.58) 54/90 vs 37/71, p=0.34 | 1.71 (0.92-3.15) 50/67 vs 143/226, p=0.11 | 1.03 (0.54-1.99) 39/61 vs 67/106, p=1 | 1.32 (0.96-1.82) | 0.083 | 5 | 0.00 | 0% | 0.25 (0.03-2.24), k=1 |

### Continuous pole score (logistic regression, OR per within-cohort SD towards the UPF-low / UPF-depleted pole)

| score | cohort | n | OR per SD (95% CI) | p | tau2 | I2 |
|---|---|---|---|---|---|---|
| upf_pole_noabx | UPMC-adjuvant | 62 | 2.05 (1.03-4.09) | 0.04 |  |  |
| upf_pole_noabx | UPMC-advanced | 135 | 1.10 (0.77-1.55) | 0.61 |  |  |
| upf_pole_noabx | PRIMM | 161 | 1.26 (0.91-1.73) | 0.16 |  |  |
| upf_pole_noabx | MDAnderson-16S | 293 | 1.22 (0.96-1.57) | 0.11 |  |  |
| upf_pole_noabx | MDAnderson-WGS | 167 | 1.17 (0.85-1.60) | 0.35 |  |  |
| upf_pole_noabx | pooled (DL) | 818 | 1.22 (1.06-1.42) | 0.0073 | 0.00 | 0% |
| upf_pole_jsd_noabx | UPMC-adjuvant | 62 | 0.85 (0.46-1.57) | 0.6 |  |  |
| upf_pole_jsd_noabx | UPMC-advanced | 135 | 1.24 (0.87-1.76) | 0.24 |  |  |
| upf_pole_jsd_noabx | PRIMM | 161 | 0.93 (0.68-1.27) | 0.64 |  |  |
| upf_pole_jsd_noabx | MDAnderson-16S | 293 | 0.94 (0.74-1.20) | 0.64 |  |  |
| upf_pole_jsd_noabx | MDAnderson-WGS | 167 | 0.79 (0.58-1.09) | 0.15 |  |  |
| upf_pole_jsd_noabx | pooled (DL) | 818 | 0.94 (0.82-1.09) | 0.44 | 0.00 | 0% |
| upf_pole_primary | UPMC-adjuvant | 62 | 2.04 (1.03-4.05) | 0.042 |  |  |
| upf_pole_primary | UPMC-advanced | 135 | 1.09 (0.77-1.55) | 0.62 |  |  |
| upf_pole_primary | PRIMM | 161 | 1.25 (0.91-1.72) | 0.17 |  |  |
| upf_pole_primary | MDAnderson-16S | 293 | 1.23 (0.96-1.57) | 0.11 |  |  |
| upf_pole_primary | MDAnderson-WGS | 167 | 1.17 (0.85-1.61) | 0.34 |  |  |
| upf_pole_primary | pooled (DL) | 818 | 1.22 (1.05-1.42) | 0.0076 | 0.00 | 0% |

## Per component - primary fit, K = 2 (in component vs rest)

| grouping | in vs out | UPMC-adjuvant OR (95% CI) R/n in vs out | UPMC-advanced OR (95% CI) R/n in vs out | PRIMM OR (95% CI) R/n in vs out | MDAnderson-16S OR (95% CI) R/n in vs out | MDAnderson-WGS OR (95% CI) R/n in vs out | pooled OR (95% CI) | p | k | tau2 | I2 | pooled, strict baseline |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| primary_K2_MT1 | primary K=2 MT1 vs rest | 0.40 (0.08-2.05) 34/46 vs 14/16, p=0.32 | 1.15 (0.56-2.34) 52/80 vs 34/55, p=0.72 | 1.06 (0.57-1.99) 52/91 vs 39/70, p=0.87 | 0.63 (0.34-1.15) 143/225 vs 50/68, p=0.15 | 0.74 (0.38-1.42) 62/102 vs 44/65, p=0.41 | 0.83 (0.60-1.13) | 0.24 | 5 | 0.00 | 0% | 10.00 (0.78-128.78), k=1 |
| primary_K2_MT2 | primary K=2 MT2 vs rest | 2.47 (0.49-12.50) 14/16 vs 34/46, p=0.32 | 0.87 (0.43-1.78) 34/55 vs 52/80, p=0.72 | 0.94 (0.50-1.77) 39/70 vs 52/91, p=0.87 | 1.59 (0.87-2.91) 50/68 vs 143/225, p=0.15 | 1.35 (0.70-2.60) 44/65 vs 62/102, p=0.41 | 1.21 (0.88-1.66) | 0.24 | 5 | 0.00 | 0% | 0.10 (0.01-1.29), k=1 |

## Per component - primary fit, K = 4 (in component vs rest)

| grouping | in vs out | UPMC-adjuvant OR (95% CI) R/n in vs out | UPMC-advanced OR (95% CI) R/n in vs out | PRIMM OR (95% CI) R/n in vs out | MDAnderson-16S OR (95% CI) R/n in vs out | MDAnderson-WGS OR (95% CI) R/n in vs out | pooled OR (95% CI) | p | k | tau2 | I2 | pooled, strict baseline |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| primary_K4_MT1 | primary K=4 MT1 vs rest | 1.78 (0.35-9.21) 11/13 vs 37/49, p=0.71 | 0.98 (0.42-2.27) 19/30 vs 67/105, p=1 | 1.19 (0.64-2.24) 43/73 vs 48/88, p=0.63 | 1.48 (0.74-2.95) 35/48 vs 158/245, p=0.32 | 1.57 (0.70-3.55) 25/35 vs 81/132, p=0.33 | 1.31 (0.92-1.87) | 0.13 | 5 | 0.00 | 0% | 0.40 (0.03-5.15), k=1 |
| primary_K4_MT2 | primary K=4 MT2 vs rest | 1.96 (0.57-6.70) 25/30 vs 23/32, p=0.37 | 0.68 (0.33-1.37) 39/66 vs 47/69, p=0.29 | 1.00 (0.41-2.44) 13/23 vs 78/138, p=1 | 1.04 (0.63-1.71) 73/110 vs 120/183, p=0.9 | 1.56 (0.82-2.95) 67/99 vs 39/68, p=0.19 | 1.09 (0.80-1.48) | 0.59 | 5 | 0.00 | 0% | 1.51 (0.24-9.44), k=2 |
| primary_K4_MT3 | primary K=4 MT3 vs rest | 0.44 (0.13-1.54) 12/18 vs 36/44, p=0.31 | 1.42 (0.63-3.20) 25/36 vs 61/99, p=0.43 | 0.81 (0.43-1.55) 32/60 vs 59/101, p=0.62 | 0.83 (0.51-1.35) 80/126 vs 113/167, p=0.46 | 0.51 (0.23-1.16) 14/28 vs 92/139, p=0.13 | 0.80 (0.59-1.09) | 0.16 | 5 | 0.00 | 0% | 1.14 (0.16-8.36), k=2 |
| primary_K4_MT4 | primary K=4 MT4 vs rest | 0.09 (0.00-2.41) 0/1 vs 48/61, p=0.23 | 4.15 (0.21-82.03) 3/3 vs 83/132, p=0.55 | 1.16 (0.19-7.13) 3/5 vs 88/156, p=1 | 0.64 (0.17-2.43) 5/9 vs 188/284, p=0.5 | 0.05 (0.00-0.89) 0/5 vs 106/162, p=0.0058 | 0.53 (0.15-1.87) | 0.33 | 5 | 0.72 | 36% | - |

## Per component - primary fit, K = 8 (in component vs rest)

| grouping | in vs out | UPMC-adjuvant OR (95% CI) R/n in vs out | UPMC-advanced OR (95% CI) R/n in vs out | PRIMM OR (95% CI) R/n in vs out | MDAnderson-16S OR (95% CI) R/n in vs out | MDAnderson-WGS OR (95% CI) R/n in vs out | pooled OR (95% CI) | p | k | tau2 | I2 | pooled, strict baseline |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| primary_K8_MT1 | primary K=8 MT1 vs rest | 4.44 (0.24-83.70) 6/6 vs 42/56, p=0.32 | 1.00 (0.28-3.59) 7/11 vs 79/124, p=1 | - (0/0 vs 91/161) | 0.87 (0.53-1.43) 69/108 vs 124/185, p=0.61 | 0.98 (0.46-2.08) 24/38 vs 82/129, p=1 | 0.94 (0.63-1.39) | 0.75 | 4 | 0.00 | 0% | 5.18 (0.18-150.46), k=1 |
| primary_K8_MT2 | primary K=8 MT2 vs rest | 1.83 (0.45-7.51) 16/19 vs 32/43, p=0.52 | 0.82 (0.39-1.72) 26/43 vs 60/92, p=0.7 | 1.59 (0.46-5.51) 8/12 vs 83/149, p=0.55 | 1.37 (0.73-2.60) 40/56 vs 153/237, p=0.35 | 3.23 (1.59-6.56) 52/66 vs 54/101, p=0.00099 | 1.58 (0.94-2.66) | 0.085 | 5 | 0.15 | 44% | 1.67 (0.09-29.60), k=2 |
| primary_K8_MT3 | primary K=8 MT3 vs rest | 2.23 (0.11-45.79) 3/3 vs 45/59, p=1 | 1.14 (0.10-12.94) 2/3 vs 84/132, p=1 | 0.76 (0.15-3.89) 3/6 vs 88/155, p=1 | 3.25 (0.71-14.81) 12/14 vs 181/279, p=0.15 | 0.76 (0.16-3.51) 4/7 vs 102/160, p=0.71 | 1.30 (0.58-2.94) | 0.52 | 5 | 0.00 | 0% | 0.44 (0.02-12.54), k=1 |
| primary_K8_MT4 | primary K=8 MT4 vs rest | 0.67 (0.19-2.37) 13/18 vs 35/44, p=0.52 | 1.27 (0.58-2.77) 27/40 vs 59/95, p=0.7 | 1.09 (0.58-2.03) 50/87 vs 41/74, p=0.87 | 1.04 (0.52-2.08) 28/42 vs 165/251, p=1 | 0.46 (0.23-0.94) 22/44 vs 84/123, p=0.044 | 0.88 (0.60-1.28) | 0.5 | 5 | 0.03 | 18% | 4.00 (0.27-58.56), k=1 |
| primary_K8_MT5 | primary K=8 MT5 vs rest | 0.85 (0.19-3.67) 9/12 vs 39/50, p=1 | 0.91 (0.35-2.38) 13/21 vs 73/114, p=1 | 1.28 (0.62-2.63) 25/41 vs 66/120, p=0.59 | 1.57 (0.06-38.80) 1/1 vs 192/292, p=1 | 1.75 (0.07-43.60) 1/1 vs 105/166, p=1 | 1.11 (0.66-1.88) | 0.69 | 5 | 0.00 | 0% | 0.90 (0.08-9.68), k=2 |
| primary_K8_MT6 | primary K=8 MT6 vs rest | 0.13 (0.01-1.53) 1/3 vs 47/59, p=0.13 | 0.64 (0.20-2.01) 7/13 vs 79/122, p=0.55 | 0.36 (0.10-1.24) 4/12 vs 87/149, p=0.13 | 0.74 (0.41-1.34) 35/58 vs 158/235, p=0.35 | 0.28 (0.02-3.16) 1/3 vs 105/164, p=0.55 | 0.59 (0.37-0.94) | 0.027 | 5 | 0.00 | 0% | 0.27 (0.02-3.21), k=2 |
| primary_K8_MT7 | primary K=8 MT7 vs rest | - (0/0 vs 48/62) | - (0/0 vs 86/135) | - (0/0 vs 91/161) | 6.97 (0.39-124.96) 6/6 vs 187/287, p=0.098 | 1.75 (0.07-43.60) 1/1 vs 105/166, p=1 | 3.76 (0.44-32.23) | 0.23 | 2 | 0.00 | 0% | - |
| primary_K8_MT8 | primary K=8 MT8 vs rest | 0.09 (0.00-2.41) 0/1 vs 48/61, p=0.23 | 5.40 (0.28-102.45) 4/4 vs 82/131, p=0.3 | 0.38 (0.03-4.25) 1/3 vs 90/158, p=0.58 | 0.16 (0.03-0.83) 2/8 vs 191/285, p=0.021 | 0.09 (0.01-0.74) 1/7 vs 105/160, p=0.01 | 0.26 (0.07-0.92) | 0.036 | 5 | 0.65 | 31% | - |

## Per component - primary fit, K = 10 (in component vs rest)

| grouping | in vs out | UPMC-adjuvant OR (95% CI) R/n in vs out | UPMC-advanced OR (95% CI) R/n in vs out | PRIMM OR (95% CI) R/n in vs out | MDAnderson-16S OR (95% CI) R/n in vs out | MDAnderson-WGS OR (95% CI) R/n in vs out | pooled OR (95% CI) | p | k | tau2 | I2 | pooled, strict baseline |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| primary_K10_MT1 | primary K=10 MT1 vs rest | 1.78 (0.35-9.21) 11/13 vs 37/49, p=0.71 | 0.88 (0.32-2.44) 11/18 vs 75/117, p=0.8 | 7.25 (0.38-136.97) 4/4 vs 87/157, p=0.13 | 1.38 (0.69-2.76) 33/46 vs 160/247, p=0.4 | 2.54 (1.18-5.45) 38/49 vs 68/118, p=0.021 | 1.64 (1.06-2.54) | 0.027 | 5 | 0.00 | 0% | 1.40 (0.02-80.51), k=2 |
| primary_K10_MT2 | primary K=10 MT2 vs rest | - (0/0 vs 48/62) | - (0/0 vs 86/135) | 3.94 (0.19-83.37) 2/2 vs 89/159, p=0.51 | 2.63 (0.30-22.85) 5/6 vs 188/287, p=0.67 | - (0/0 vs 106/167) | 3.01 (0.52-17.57) | 0.22 | 2 | 0.00 | 0% | - |
| primary_K10_MT3 | primary K=10 MT3 vs rest | - (0/0 vs 48/62) | - (0/0 vs 86/135) | - (0/0 vs 91/161) | 1.40 (0.80-2.45) 57/80 vs 136/213, p=0.27 | 0.85 (0.29-2.52) 9/15 vs 97/152, p=0.78 | 1.26 (0.77-2.08) | 0.36 | 2 | 0.00 | 0% | - |
| primary_K10_MT4 | primary K=10 MT4 vs rest | 0.92 (0.04-23.72) 1/1 vs 47/61, p=1 | 0.69 (0.18-2.72) 5/9 vs 81/126, p=0.72 | 0.65 (0.22-1.88) 7/15 vs 84/146, p=0.43 | 1.57 (0.06-38.80) 1/1 vs 192/292, p=1 | - (0/0 vs 106/167) | 0.71 (0.32-1.57) | 0.4 | 4 | 0.00 | 0% | 0.44 (0.02-12.54), k=1 |
| primary_K10_MT5 | primary K=10 MT5 vs rest | 0.92 (0.04-23.72) 1/1 vs 47/61, p=1 | - (0/0 vs 86/135) | 1.30 (0.30-5.63) 5/8 vs 86/153, p=1 | 0.17 (0.01-4.25) 0/1 vs 193/292, p=0.34 | - (0/0 vs 106/167) | 0.92 (0.27-3.14) | 0.89 | 3 | 0.00 | 0% | - |
| primary_K10_MT6 | primary K=10 MT6 vs rest | 4.83 (0.57-40.68) 13/14 vs 35/48, p=0.16 | 1.58 (0.70-3.56) 27/38 vs 59/97, p=0.32 | 0.77 (0.39-1.53) 25/48 vs 66/113, p=0.49 | 1.16 (0.61-2.18) 37/54 vs 156/239, p=0.75 | 0.66 (0.35-1.27) 35/61 vs 71/106, p=0.24 | 1.01 (0.67-1.54) | 0.95 | 5 | 0.06 | 29% | 1.75 (0.17-17.69), k=1 |
| primary_K10_MT7 | primary K=10 MT7 vs rest | 0.63 (0.19-2.11) 22/30 vs 26/32, p=0.55 | 0.72 (0.36-1.47) 37/62 vs 49/73, p=0.38 | 1.25 (0.67-2.34) 44/74 vs 47/87, p=0.53 | 0.59 (0.31-1.10) 26/47 vs 167/246, p=0.13 | 1.26 (0.55-2.89) 21/31 vs 85/136, p=0.68 | 0.86 (0.62-1.20) | 0.37 | 5 | 0.00 | 1% | 2.34 (0.13-41.06), k=2 |
| primary_K10_MT8 | primary K=10 MT8 vs rest | - (0/0 vs 48/62) | - (0/0 vs 86/135) | 0.76 (0.10-5.56) 2/4 vs 89/157, p=1 | 4.77 (0.25-89.55) 4/4 vs 189/289, p=0.3 | 0.57 (0.04-9.30) 1/2 vs 105/165, p=1 | 1.09 (0.26-4.48) | 0.91 | 3 | 0.00 | 0% | - |
| primary_K10_MT9 | primary K=10 MT9 vs rest | 0.05 (0.00-1.14) 0/2 vs 48/60, p=0.048 | 0.56 (0.08-4.10) 2/4 vs 84/131, p=0.62 | 0.25 (0.03-2.44) 1/4 vs 90/157, p=0.32 | 0.77 (0.40-1.48) 28/46 vs 165/247, p=0.5 | 0.28 (0.02-3.16) 1/3 vs 105/164, p=0.55 | 0.61 (0.34-1.07) | 0.084 | 5 | 0.00 | 0% | 0.27 (0.02-3.21), k=2 |
| primary_K10_MT10 | primary K=10 MT10 vs rest | 0.09 (0.00-2.41) 0/1 vs 48/61, p=0.23 | 5.40 (0.28-102.45) 4/4 vs 82/131, p=0.3 | 0.77 (0.05-12.48) 1/2 vs 90/159, p=1 | 0.16 (0.03-0.83) 2/8 vs 191/285, p=0.021 | 0.11 (0.01-0.94) 1/6 vs 105/161, p=0.025 | 0.30 (0.08-1.15) | 0.079 | 5 | 0.76 | 33% | - |

## Per component - noabx fit, K = 2 (in component vs rest)

| grouping | in vs out | UPMC-adjuvant OR (95% CI) R/n in vs out | UPMC-advanced OR (95% CI) R/n in vs out | PRIMM OR (95% CI) R/n in vs out | MDAnderson-16S OR (95% CI) R/n in vs out | MDAnderson-WGS OR (95% CI) R/n in vs out | pooled OR (95% CI) | p | k | tau2 | I2 | pooled, strict baseline |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| noabx_K2_MT1 | noabx K=2 MT1 vs rest | 0.51 (0.14-1.87) 27/37 vs 21/25, p=0.37 | 1.04 (0.51-2.12) 50/78 vs 36/57, p=1 | 1.10 (0.59-2.06) 49/85 vs 42/76, p=0.87 | 0.57 (0.32-1.01) 134/214 vs 59/79, p=0.071 | 1.05 (0.56-1.98) 57/89 vs 49/78, p=0.87 | 0.86 (0.63-1.17) | 0.33 | 5 | 0.00 | 0% | 3.74 (0.55-25.29), k=2 |
| noabx_K2_MT2 | noabx K=2 MT2 vs rest | 1.94 (0.53-7.08) 21/25 vs 27/37, p=0.37 | 0.96 (0.47-1.95) 36/57 vs 50/78, p=1 | 0.91 (0.49-1.69) 42/76 vs 49/85, p=0.87 | 1.76 (0.99-3.14) 59/79 vs 134/214, p=0.071 | 0.95 (0.50-1.78) 49/78 vs 57/89, p=0.87 | 1.17 (0.86-1.58) | 0.33 | 5 | 0.00 | 0% | 0.27 (0.04-1.81), k=2 |

## Per component - noabx fit, K = 4 (in component vs rest)

| grouping | in vs out | UPMC-adjuvant OR (95% CI) R/n in vs out | UPMC-advanced OR (95% CI) R/n in vs out | PRIMM OR (95% CI) R/n in vs out | MDAnderson-16S OR (95% CI) R/n in vs out | MDAnderson-WGS OR (95% CI) R/n in vs out | pooled OR (95% CI) | p | k | tau2 | I2 | pooled, strict baseline |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| noabx_K4_MT1 | noabx K=4 MT1 vs rest | 1.67 (0.40-6.86) 15/18 vs 33/44, p=0.74 | 1.07 (0.52-2.22) 33/51 vs 53/84, p=1 | 1.39 (0.75-2.61) 53/88 vs 38/73, p=0.34 | 1.67 (0.88-3.19) 44/59 vs 149/234, p=0.13 | 1.20 (0.62-2.32) 41/62 vs 65/105, p=0.62 | 1.35 (0.98-1.86) | 0.067 | 5 | 0.00 | 0% | 0.40 (0.05-3.42), k=1 |
| noabx_K4_MT2 | noabx K=4 MT2 vs rest | 1.33 (0.40-4.43) 24/30 vs 24/32, p=0.76 | 0.59 (0.29-1.22) 28/50 vs 58/85, p=0.19 | 0.58 (0.22-1.55) 8/18 vs 83/143, p=0.32 | 1.06 (0.65-1.73) 84/126 vs 109/167, p=0.9 | 1.68 (0.89-3.17) 57/82 vs 49/85, p=0.15 | 0.99 (0.66-1.49) | 0.97 | 5 | 0.07 | 33% | 3.37 (0.48-23.61), k=2 |
| noabx_K4_MT3 | noabx K=4 MT3 vs rest | 0.58 (0.15-2.26) 9/13 vs 39/49, p=0.47 | 1.53 (0.64-3.65) 22/31 vs 64/104, p=0.4 | 0.86 (0.44-1.69) 27/50 vs 64/111, p=0.73 | 0.71 (0.43-1.17) 60/99 vs 133/194, p=0.19 | 0.42 (0.15-1.12) 8/18 vs 98/149, p=0.12 | 0.77 (0.55-1.10) | 0.15 | 5 | 0.01 | 6% | 0.55 (0.06-5.01), k=2 |
| noabx_K4_MT4 | noabx K=4 MT4 vs rest | 0.09 (0.00-2.41) 0/1 vs 48/61, p=0.23 | 4.15 (0.21-82.03) 3/3 vs 83/132, p=0.55 | 1.16 (0.19-7.13) 3/5 vs 88/156, p=1 | 0.64 (0.17-2.43) 5/9 vs 188/284, p=0.5 | 0.05 (0.00-0.89) 0/5 vs 106/162, p=0.0058 | 0.53 (0.15-1.87) | 0.33 | 5 | 0.72 | 36% | - |

## Per component - noabx fit, K = 8 (in component vs rest)

| grouping | in vs out | UPMC-adjuvant OR (95% CI) R/n in vs out | UPMC-advanced OR (95% CI) R/n in vs out | PRIMM OR (95% CI) R/n in vs out | MDAnderson-16S OR (95% CI) R/n in vs out | MDAnderson-WGS OR (95% CI) R/n in vs out | pooled OR (95% CI) | p | k | tau2 | I2 | pooled, strict baseline |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| noabx_K8_MT1 | noabx K=8 MT1 vs rest | 1.56 (0.07-34.37) 2/2 vs 46/60, p=1 | 3.60 (0.42-30.82) 6/7 vs 80/128, p=0.42 | - (0/0 vs 91/161) | 1.03 (0.62-1.71) 69/104 vs 124/189, p=1 | 1.03 (0.42-2.49) 16/25 vs 90/142, p=1 | 1.09 (0.71-1.67) | 0.68 | 4 | 0.00 | 0% | 5.18 (0.18-150.46), k=1 |
| noabx_K8_MT2 | noabx K=8 MT2 vs rest | 3.67 (0.19-70.44) 5/5 vs 43/57, p=0.58 | 0.85 (0.14-5.27) 3/5 vs 83/130, p=1 | 0.76 (0.15-3.89) 3/6 vs 88/155, p=1 | 3.83 (0.85-17.21) 14/16 vs 179/277, p=0.1 | 1.48 (0.44-4.95) 10/14 vs 96/153, p=0.58 | 1.57 (0.76-3.23) | 0.22 | 5 | 0.00 | 0% | 0.23 (0.01-5.74), k=1 |
| noabx_K8_MT3 | noabx K=8 MT3 vs rest | 2.00 (0.39-10.24) 12/14 vs 36/48, p=0.49 | 0.86 (0.34-2.17) 14/23 vs 72/112, p=0.81 | 0.56 (0.12-2.60) 3/7 vs 88/154, p=0.47 | 1.36 (0.73-2.53) 42/59 vs 151/234, p=0.36 | 2.05 (1.06-3.98) 51/70 vs 55/97, p=0.036 | 1.39 (0.95-2.04) | 0.089 | 5 | 0.00 | 0% | 1.54 (0.05-47.69), k=2 |
| noabx_K8_MT4 | noabx K=8 MT4 vs rest | 0.66 (0.19-2.25) 26/35 vs 22/27, p=0.56 | 1.19 (0.58-2.41) 51/78 vs 35/57, p=0.72 | 1.90 (0.87-4.16) 77/129 vs 14/32, p=0.11 | 0.69 (0.37-1.29) 30/51 vs 163/242, p=0.26 | 0.59 (0.29-1.18) 25/46 vs 81/121, p=0.15 | 0.91 (0.59-1.41) | 0.68 | 5 | 0.09 | 39% | 3.04 (0.07-129.92), k=2 |
| noabx_K8_MT5 | noabx K=8 MT5 vs rest | 2.23 (0.11-45.79) 3/3 vs 45/59, p=1 | 0.44 (0.13-1.53) 5/11 vs 81/124, p=0.21 | 0.76 (0.21-2.72) 5/10 vs 86/151, p=0.75 | 1.57 (0.06-38.80) 1/1 vs 192/292, p=1 | 1.75 (0.07-43.60) 1/1 vs 105/166, p=1 | 0.72 (0.32-1.60) | 0.42 | 5 | 0.00 | 0% | 0.44 (0.02-12.54), k=1 |
| noabx_K8_MT6 | noabx K=8 MT6 vs rest | 0.05 (0.00-1.14) 0/2 vs 48/60, p=0.048 | 0.41 (0.09-1.90) 3/7 vs 83/128, p=0.26 | 0.37 (0.07-2.09) 2/6 vs 89/155, p=0.4 | 0.78 (0.42-1.48) 30/49 vs 163/244, p=0.51 | 0.28 (0.02-3.16) 1/3 vs 105/164, p=0.55 | 0.59 (0.34-1.01) | 0.055 | 5 | 0.00 | 0% | 0.27 (0.02-3.21), k=2 |
| noabx_K8_MT7 | noabx K=8 MT7 vs rest | - (0/0 vs 48/62) | - (0/0 vs 86/135) | - (0/0 vs 91/161) | 5.86 (0.32-107.14) 5/5 vs 188/288, p=0.17 | 1.75 (0.07-43.60) 1/1 vs 105/166, p=1 | 3.40 (0.39-29.40) | 0.27 | 2 | 0.00 | 0% | - |
| noabx_K8_MT8 | noabx K=8 MT8 vs rest | 0.09 (0.00-2.41) 0/1 vs 48/61, p=0.23 | 5.40 (0.28-102.45) 4/4 vs 82/131, p=0.3 | 0.38 (0.03-4.25) 1/3 vs 90/158, p=0.58 | 0.16 (0.03-0.83) 2/8 vs 191/285, p=0.021 | 0.09 (0.01-0.74) 1/7 vs 105/160, p=0.01 | 0.26 (0.07-0.92) | 0.036 | 5 | 0.65 | 31% | - |

## Per component - noabx fit, K = 10 (in component vs rest)

| grouping | in vs out | UPMC-adjuvant OR (95% CI) R/n in vs out | UPMC-advanced OR (95% CI) R/n in vs out | PRIMM OR (95% CI) R/n in vs out | MDAnderson-16S OR (95% CI) R/n in vs out | MDAnderson-WGS OR (95% CI) R/n in vs out | pooled OR (95% CI) | p | k | tau2 | I2 | pooled, strict baseline |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| noabx_K10_MT1 | noabx K=10 MT1 vs rest | 1.78 (0.35-9.21) 11/13 vs 37/49, p=0.71 | 1.05 (0.36-3.04) 11/17 vs 75/118, p=1 | 7.25 (0.38-136.97) 4/4 vs 87/157, p=0.13 | 1.21 (0.62-2.35) 34/49 vs 159/244, p=0.62 | 2.28 (1.08-4.81) 38/50 vs 68/117, p=0.035 | 1.56 (1.01-2.39) | 0.043 | 5 | 0.00 | 0% | 1.40 (0.02-80.51), k=2 |
| noabx_K10_MT2 | noabx K=10 MT2 vs rest | - (0/0 vs 48/62) | - (0/0 vs 86/135) | - (0/0 vs 91/161) | 1.28 (0.72-2.29) 49/70 vs 144/223, p=0.47 | 1.16 (0.28-4.81) 6/9 vs 100/158, p=1 | 1.26 (0.74-2.16) | 0.4 | 2 | 0.00 | 0% | - |
| noabx_K10_MT3 | noabx K=10 MT3 vs rest | - (0/0 vs 48/62) | - (0/0 vs 86/135) | - (0/0 vs 91/161) | 1.04 (0.19-5.76) 4/6 vs 189/287, p=1 | - (0/0 vs 106/167) | 1.04 (0.19-5.76) | 0.97 | 1 | 0.00 | 0% | - |
| noabx_K10_MT4 | noabx K=10 MT4 vs rest | 0.92 (0.04-23.72) 1/1 vs 47/61, p=1 | 0.43 (0.11-1.68) 4/9 vs 82/126, p=0.28 | 0.24 (0.05-1.23) 2/8 vs 89/153, p=0.079 | 1.57 (0.06-38.80) 1/1 vs 192/292, p=1 | - (0/0 vs 106/167) | 0.42 (0.16-1.09) | 0.075 | 4 | 0.00 | 0% | 0.44 (0.02-12.54), k=1 |
| noabx_K10_MT5 | noabx K=10 MT5 vs rest | 0.92 (0.04-23.72) 1/1 vs 47/61, p=1 | - (0/0 vs 86/135) | 1.30 (0.30-5.63) 5/8 vs 86/153, p=1 | 0.17 (0.01-4.25) 0/1 vs 193/292, p=0.34 | - (0/0 vs 106/167) | 0.92 (0.27-3.14) | 0.89 | 3 | 0.00 | 0% | - |
| noabx_K10_MT6 | noabx K=10 MT6 vs rest | 5.35 (0.64-44.91) 14/15 vs 34/47, p=0.16 | 1.34 (0.63-2.87) 30/44 vs 56/91, p=0.57 | 1.18 (0.63-2.21) 40/68 vs 51/93, p=0.63 | 1.64 (0.83-3.25) 38/51 vs 155/242, p=0.19 | 0.71 (0.37-1.36) 35/60 vs 71/107, p=0.32 | 1.21 (0.81-1.80) | 0.35 | 5 | 0.05 | 24% | 1.00 (0.11-8.95), k=1 |
| noabx_K10_MT7 | noabx K=10 MT7 vs rest | 0.58 (0.18-1.94) 21/29 vs 27/33, p=0.54 | 0.84 (0.41-1.71) 35/57 vs 51/78, p=0.72 | 1.04 (0.55-1.97) 36/63 vs 55/98, p=1 | 0.64 (0.36-1.15) 34/59 vs 159/234, p=0.17 | 1.08 (0.50-2.32) 24/37 vs 82/130, p=1 | 0.83 (0.61-1.15) | 0.27 | 5 | 0.00 | 0% | 3.04 (0.07-129.92), k=2 |
| noabx_K10_MT8 | noabx K=10 MT8 vs rest | 0.05 (0.00-1.14) 0/2 vs 48/60, p=0.048 | 0.56 (0.08-4.10) 2/4 vs 84/131, p=0.62 | 0.25 (0.03-2.44) 1/4 vs 90/157, p=0.32 | 0.79 (0.41-1.54) 27/44 vs 166/249, p=0.5 | 0.28 (0.02-3.16) 1/3 vs 105/164, p=0.55 | 0.60 (0.33-1.10) | 0.098 | 5 | 0.01 | 1% | 0.27 (0.02-3.21), k=2 |
| noabx_K10_MT9 | noabx K=10 MT9 vs rest | - (0/0 vs 48/62) | 1.74 (0.07-43.46) 1/1 vs 85/134, p=1 | 0.76 (0.10-5.56) 2/4 vs 89/157, p=1 | 4.77 (0.25-89.55) 4/4 vs 189/289, p=0.3 | 0.57 (0.04-9.30) 1/2 vs 105/165, p=1 | 1.17 (0.32-4.29) | 0.81 | 4 | 0.00 | 0% | - |
| noabx_K10_MT10 | noabx K=10 MT10 vs rest | 0.09 (0.00-2.41) 0/1 vs 48/61, p=0.23 | 4.15 (0.21-82.03) 3/3 vs 83/132, p=0.55 | 0.77 (0.05-12.48) 1/2 vs 90/159, p=1 | 0.16 (0.03-0.83) 2/8 vs 191/285, p=0.021 | 0.11 (0.01-0.94) 1/6 vs 105/161, p=0.025 | 0.28 (0.08-0.96) | 0.043 | 5 | 0.47 | 24% | - |

## Comparison with McCulloch et al. 2022 superclusters

McCulloch pooled responder ORs: Favorable 1 2.75, Favorable 2 1.19, Unfavorable 1 0.75, Unfavorable 2 0.70. Below, the pooled ORs of this step for every component with k >= 2 cohorts, ranked; the comparison is qualitative (different cohorts, taxonomy, clustering, and here the structure is AGP-defined and transferred).

| grouping | pooled OR (95% CI) | p | k | n in group | nearest McCulloch class by OR |
|---|---|---|---|---|---|
| primary_K8_MT7 | 3.76 (0.44-32.23) | 0.23 | 2 | 7 | Favorable 1 (2.75) |
| noabx_K8_MT7 | 3.40 (0.39-29.40) | 0.27 | 2 | 6 | Favorable 1 (2.75) |
| primary_K10_MT2 | 3.01 (0.52-17.57) | 0.22 | 2 | 8 | Favorable 1 (2.75) |
| primary_K10_MT1 | 1.64 (1.06-2.54) | 0.027 | 5 | 130 | Favorable 2 (1.19) |
| primary_K8_MT2 | 1.58 (0.94-2.66) | 0.085 | 5 | 196 | Favorable 2 (1.19) |
| noabx_K8_MT2 | 1.57 (0.76-3.23) | 0.22 | 5 | 46 | Favorable 2 (1.19) |
| noabx_K10_MT1 | 1.56 (1.01-2.39) | 0.043 | 5 | 133 | Favorable 2 (1.19) |
| noabx_K8_MT3 | 1.39 (0.95-2.04) | 0.089 | 5 | 173 | Favorable 2 (1.19) |
| noabx_K4_MT1 | 1.35 (0.98-1.86) | 0.067 | 5 | 278 | Favorable 2 (1.19) |
| primary_K4_MT1 | 1.31 (0.92-1.87) | 0.13 | 5 | 199 | Favorable 2 (1.19) |
| primary_K8_MT3 | 1.30 (0.58-2.94) | 0.52 | 5 | 33 | Favorable 2 (1.19) |
| primary_K10_MT3 | 1.26 (0.77-2.08) | 0.36 | 2 | 95 | Favorable 2 (1.19) |
| noabx_K10_MT2 | 1.26 (0.74-2.16) | 0.4 | 2 | 79 | Favorable 2 (1.19) |
| primary_K2_MT2 | 1.21 (0.88-1.66) | 0.24 | 5 | 274 | Favorable 2 (1.19) |
| noabx_K10_MT6 | 1.21 (0.81-1.80) | 0.35 | 5 | 238 | Favorable 2 (1.19) |
| noabx_K10_MT9 | 1.17 (0.32-4.29) | 0.81 | 4 | 11 | Favorable 2 (1.19) |
| noabx_K2_MT2 | 1.17 (0.86-1.58) | 0.33 | 5 | 315 | Favorable 2 (1.19) |
| primary_K8_MT5 | 1.11 (0.66-1.88) | 0.69 | 5 | 76 | Favorable 2 (1.19) |
| noabx_K8_MT1 | 1.09 (0.71-1.67) | 0.68 | 4 | 138 | Favorable 2 (1.19) |
| primary_K4_MT2 | 1.09 (0.80-1.48) | 0.59 | 5 | 328 | Favorable 2 (1.19) |
| primary_K10_MT8 | 1.09 (0.26-4.48) | 0.91 | 3 | 10 | Favorable 2 (1.19) |
| primary_K10_MT6 | 1.01 (0.67-1.54) | 0.95 | 5 | 215 | Favorable 2 (1.19) |
| noabx_K4_MT2 | 0.99 (0.66-1.49) | 0.97 | 5 | 306 | Favorable 2 (1.19) |
| primary_K8_MT1 | 0.94 (0.63-1.39) | 0.75 | 4 | 163 | Unfavorable 1 (0.75) |
| primary_K10_MT5 | 0.92 (0.27-3.14) | 0.89 | 3 | 10 | Unfavorable 1 (0.75) |
| noabx_K10_MT5 | 0.92 (0.27-3.14) | 0.89 | 3 | 10 | Unfavorable 1 (0.75) |
| noabx_K8_MT4 | 0.91 (0.59-1.41) | 0.68 | 5 | 339 | Unfavorable 1 (0.75) |
| primary_K8_MT4 | 0.88 (0.60-1.28) | 0.5 | 5 | 231 | Unfavorable 1 (0.75) |
| primary_K10_MT7 | 0.86 (0.62-1.20) | 0.37 | 5 | 244 | Unfavorable 1 (0.75) |
| noabx_K2_MT1 | 0.86 (0.63-1.17) | 0.33 | 5 | 503 | Unfavorable 1 (0.75) |
| noabx_K10_MT7 | 0.83 (0.61-1.15) | 0.27 | 5 | 245 | Unfavorable 1 (0.75) |
| primary_K2_MT1 | 0.83 (0.60-1.13) | 0.24 | 5 | 544 | Unfavorable 1 (0.75) |
| primary_K4_MT3 | 0.80 (0.59-1.09) | 0.16 | 5 | 268 | Unfavorable 1 (0.75) |
| noabx_K4_MT3 | 0.77 (0.55-1.10) | 0.15 | 5 | 211 | Unfavorable 1 (0.75) |
| noabx_K8_MT5 | 0.72 (0.32-1.60) | 0.42 | 5 | 26 | Unfavorable 2 (0.70) |
| primary_K10_MT4 | 0.71 (0.32-1.57) | 0.4 | 4 | 26 | Unfavorable 2 (0.70) |
| primary_K10_MT9 | 0.61 (0.34-1.07) | 0.084 | 5 | 59 | Unfavorable 2 (0.70) |
| noabx_K10_MT8 | 0.60 (0.33-1.10) | 0.098 | 5 | 57 | Unfavorable 2 (0.70) |
| primary_K8_MT6 | 0.59 (0.37-0.94) | 0.027 | 5 | 89 | Unfavorable 2 (0.70) |
| noabx_K8_MT6 | 0.59 (0.34-1.01) | 0.055 | 5 | 67 | Unfavorable 2 (0.70) |
| primary_K4_MT4 | 0.53 (0.15-1.87) | 0.33 | 5 | 23 | Unfavorable 2 (0.70) |
| noabx_K4_MT4 | 0.53 (0.15-1.87) | 0.33 | 5 | 23 | Unfavorable 2 (0.70) |
| noabx_K10_MT4 | 0.42 (0.16-1.09) | 0.075 | 4 | 19 | Unfavorable 2 (0.70) |
| primary_K10_MT10 | 0.30 (0.08-1.15) | 0.079 | 5 | 21 | Unfavorable 2 (0.70) |
| noabx_K10_MT10 | 0.28 (0.08-0.96) | 0.043 | 5 | 20 | Unfavorable 2 (0.70) |
| primary_K8_MT8 | 0.26 (0.07-0.92) | 0.036 | 5 | 23 | Unfavorable 2 (0.70) |
| noabx_K8_MT8 | 0.26 (0.07-0.92) | 0.036 | 5 | 23 | Unfavorable 2 (0.70) |

## PFS (Cox proportional hazards, in-group vs out-group; cohorts with PFS - PRIMM deposited none; MDAnderson-16S and -WGS share 191 patients and are not independent)

| grouping | cohort | n | n in | events | HR in vs out (95% CI) | p | k | I2 |
|---|---|---|---|---|---|---|---|---|
| primary_K2_MT1 | UPMC-adjuvant | 66 | 48 | 16 | 0.93 (0.30-2.90) | 0.9 |  |  |
| primary_K2_MT1 | UPMC-advanced | 140 | 83 | 58 | 0.76 (0.45-1.28) | 0.3 |  |  |
| primary_K2_MT1 | MDAnderson-16S | 163 | 123 | 86 | 1.13 (0.68-1.89) | 0.63 |  |  |
| primary_K2_MT1 | MDAnderson-WGS | 115 | 65 | 62 | 1.06 (0.64-1.75) | 0.83 |  |  |
| primary_K2_MT1 | pooled (DL) | 484 |  |  | 0.97 (0.73-1.29) | 0.83 | 4 | 0% |
| primary_K2_MT2 | UPMC-adjuvant | 66 | 18 | 16 | 1.08 (0.34-3.37) | 0.9 |  |  |
| primary_K2_MT2 | UPMC-advanced | 140 | 57 | 58 | 1.32 (0.78-2.23) | 0.3 |  |  |
| primary_K2_MT2 | MDAnderson-16S | 163 | 40 | 86 | 0.88 (0.53-1.47) | 0.63 |  |  |
| primary_K2_MT2 | MDAnderson-WGS | 115 | 50 | 62 | 0.95 (0.57-1.57) | 0.83 |  |  |
| primary_K2_MT2 | pooled (DL) | 484 |  |  | 1.03 (0.77-1.37) | 0.83 | 4 | 0% |
| primary_K4_MT1 | UPMC-adjuvant | 66 | 14 | 16 | 1.16 (0.37-3.61) | 0.8 |  |  |
| primary_K4_MT1 | UPMC-advanced | 140 | 31 | 58 | 1.04 (0.56-1.92) | 0.91 |  |  |
| primary_K4_MT1 | MDAnderson-16S | 163 | 27 | 86 | 1.14 (0.65-1.99) | 0.65 |  |  |
| primary_K4_MT1 | MDAnderson-WGS | 115 | 25 | 62 | 0.93 (0.50-1.72) | 0.82 |  |  |
| primary_K4_MT1 | pooled (DL) | 484 |  |  | 1.05 (0.75-1.46) | 0.78 | 4 | 0% |
| primary_K4_MT2 | UPMC-adjuvant | 66 | 33 | 16 | 0.66 (0.23-1.91) | 0.44 |  |  |
| primary_K4_MT2 | UPMC-advanced | 140 | 67 | 58 | 1.29 (0.77-2.16) | 0.33 |  |  |
| primary_K4_MT2 | MDAnderson-16S | 163 | 55 | 86 | 0.91 (0.58-1.43) | 0.7 |  |  |
| primary_K4_MT2 | MDAnderson-WGS | 115 | 70 | 62 | 0.82 (0.50-1.36) | 0.45 |  |  |
| primary_K4_MT2 | pooled (DL) | 484 |  |  | 0.96 (0.73-1.25) | 0.74 | 4 | 0% |
| primary_K4_MT3 | UPMC-adjuvant | 66 | 18 | 16 | 1.34 (0.49-3.64) | 0.57 |  |  |
| primary_K4_MT3 | UPMC-advanced | 140 | 39 | 58 | 0.79 (0.44-1.42) | 0.43 |  |  |
| primary_K4_MT3 | MDAnderson-16S | 163 | 76 | 86 | 1.03 (0.68-1.58) | 0.88 |  |  |
| primary_K4_MT3 | MDAnderson-WGS | 115 | 17 | 62 | 1.22 (0.62-2.41) | 0.56 |  |  |
| primary_K4_MT3 | pooled (DL) | 484 |  |  | 1.02 (0.76-1.37) | 0.9 | 4 | 0% |
| primary_K4_MT4 | MDAnderson-16S | 163 | 5 | 86 | 0.79 (0.19-3.22) | 0.74 |  |  |
| primary_K4_MT4 | pooled (DL) | 163 |  |  | 0.79 (0.19-3.22) | 0.74 | 1 | 0% |
| noabx_K2_MT1 | UPMC-adjuvant | 66 | 40 | 16 | 0.79 (0.28-2.20) | 0.65 |  |  |
| noabx_K2_MT1 | UPMC-advanced | 140 | 81 | 58 | 0.83 (0.49-1.40) | 0.49 |  |  |
| noabx_K2_MT1 | MDAnderson-16S | 163 | 116 | 86 | 1.31 (0.80-2.14) | 0.28 |  |  |
| noabx_K2_MT1 | MDAnderson-WGS | 115 | 58 | 62 | 0.92 (0.56-1.52) | 0.75 |  |  |
| noabx_K2_MT1 | pooled (DL) | 484 |  |  | 0.99 (0.75-1.31) | 0.95 | 4 | 0% |
| noabx_K2_MT2 | UPMC-adjuvant | 66 | 26 | 16 | 1.26 (0.45-3.51) | 0.65 |  |  |
| noabx_K2_MT2 | UPMC-advanced | 140 | 59 | 58 | 1.20 (0.71-2.03) | 0.49 |  |  |
| noabx_K2_MT2 | MDAnderson-16S | 163 | 47 | 86 | 0.76 (0.47-1.25) | 0.28 |  |  |
| noabx_K2_MT2 | MDAnderson-WGS | 115 | 57 | 62 | 1.09 (0.66-1.79) | 0.75 |  |  |
| noabx_K2_MT2 | pooled (DL) | 484 |  |  | 1.01 (0.76-1.34) | 0.95 | 4 | 0% |
| noabx_K4_MT1 | UPMC-adjuvant | 66 | 18 | 16 | 0.98 (0.34-2.82) | 0.97 |  |  |
| noabx_K4_MT1 | UPMC-advanced | 140 | 53 | 58 | 1.03 (0.61-1.76) | 0.9 |  |  |
| noabx_K4_MT1 | MDAnderson-16S | 163 | 36 | 86 | 0.93 (0.55-1.57) | 0.79 |  |  |
| noabx_K4_MT1 | MDAnderson-WGS | 115 | 47 | 62 | 0.87 (0.52-1.47) | 0.61 |  |  |
| noabx_K4_MT1 | pooled (DL) | 484 |  |  | 0.95 (0.71-1.26) | 0.71 | 4 | 0% |
| noabx_K4_MT2 | UPMC-adjuvant | 66 | 34 | 16 | 0.78 (0.28-2.16) | 0.63 |  |  |
| noabx_K4_MT2 | UPMC-advanced | 140 | 51 | 58 | 1.26 (0.75-2.14) | 0.39 |  |  |
| noabx_K4_MT2 | MDAnderson-16S | 163 | 60 | 86 | 0.97 (0.63-1.50) | 0.89 |  |  |
| noabx_K4_MT2 | MDAnderson-WGS | 115 | 54 | 62 | 0.89 (0.54-1.46) | 0.64 |  |  |
| noabx_K4_MT2 | pooled (DL) | 484 |  |  | 1.00 (0.76-1.31) | 0.98 | 4 | 0% |
| noabx_K4_MT3 | UPMC-adjuvant | 66 | 13 | 16 | 1.38 (0.47-4.00) | 0.56 |  |  |
| noabx_K4_MT3 | UPMC-advanced | 140 | 33 | 58 | 0.80 (0.43-1.50) | 0.49 |  |  |
| noabx_K4_MT3 | MDAnderson-16S | 163 | 62 | 86 | 1.11 (0.72-1.71) | 0.63 |  |  |
| noabx_K4_MT3 | MDAnderson-WGS | 115 | 11 | 62 | 1.38 (0.63-3.03) | 0.42 |  |  |
| noabx_K4_MT3 | pooled (DL) | 484 |  |  | 1.08 (0.79-1.47) | 0.63 | 4 | 0% |
| noabx_K4_MT4 | MDAnderson-16S | 163 | 5 | 86 | 0.79 (0.19-3.22) | 0.74 |  |  |
| noabx_K4_MT4 | pooled (DL) | 163 |  |  | 0.79 (0.19-3.22) | 0.74 | 1 | 0% |
| step29_K2 | UPMC-adjuvant | 66 | 18 | 16 | 1.08 (0.34-3.37) | 0.9 |  |  |
| step29_K2 | UPMC-advanced | 140 | 57 | 58 | 1.32 (0.78-2.23) | 0.3 |  |  |
| step29_K2 | MDAnderson-16S | 163 | 40 | 86 | 0.88 (0.53-1.47) | 0.63 |  |  |
| step29_K2 | MDAnderson-WGS | 115 | 50 | 62 | 0.95 (0.57-1.57) | 0.83 |  |  |
| step29_K2 | pooled (DL) | 484 |  |  | 1.03 (0.77-1.37) | 0.83 | 4 | 0% |
| step29_K2_bh | UPMC-adjuvant | 66 | 18 | 16 | 1.08 (0.34-3.37) | 0.9 |  |  |
| step29_K2_bh | UPMC-advanced | 140 | 57 | 58 | 1.32 (0.78-2.23) | 0.3 |  |  |
| step29_K2_bh | MDAnderson-16S | 163 | 40 | 86 | 0.88 (0.53-1.47) | 0.63 |  |  |
| step29_K2_bh | MDAnderson-WGS | 115 | 50 | 62 | 0.95 (0.57-1.57) | 0.83 |  |  |
| step29_K2_bh | pooled (DL) | 484 |  |  | 1.03 (0.77-1.37) | 0.83 | 4 | 0% |
| step29_K4 | UPMC-adjuvant | 66 | 15 | 16 | 1.16 (0.37-3.61) | 0.8 |  |  |
| step29_K4 | UPMC-advanced | 140 | 34 | 58 | 0.91 (0.49-1.70) | 0.78 |  |  |
| step29_K4 | MDAnderson-16S | 163 | 32 | 86 | 1.08 (0.64-1.84) | 0.78 |  |  |
| step29_K4 | MDAnderson-WGS | 115 | 28 | 62 | 1.12 (0.63-1.98) | 0.69 |  |  |
| step29_K4 | pooled (DL) | 484 |  |  | 1.05 (0.77-1.44) | 0.76 | 4 | 0% |
| step29_K10 | UPMC-adjuvant | 66 | 48 | 16 | 0.68 (0.23-1.96) | 0.47 |  |  |
| step29_K10 | UPMC-advanced | 140 | 87 | 58 | 0.95 (0.56-1.63) | 0.86 |  |  |
| step29_K10 | MDAnderson-16S | 163 | 58 | 86 | 1.31 (0.85-2.01) | 0.22 |  |  |
| step29_K10 | MDAnderson-WGS | 115 | 59 | 62 | 0.82 (0.49-1.34) | 0.42 |  |  |
| step29_K10 | pooled (DL) | 484 |  |  | 1.01 (0.77-1.32) | 0.95 | 4 | 0% |
| step29_K10_bh | MDAnderson-16S | 53 | 5 | 26 | 0.32 (0.04-2.37) | 0.27 |  |  |
| step29_K10_bh | pooled (DL) | 53 |  |  | 0.32 (0.04-2.37) | 0.27 | 1 | 0% |
| upf_pole_noabx | UPMC-adjuvant | 66 | 22 | 16 | 0.72 (0.25-2.08) | 0.54 |  |  |
| upf_pole_noabx | UPMC-advanced | 140 | 59 | 58 | 1.23 (0.73-2.06) | 0.44 |  |  |
| upf_pole_noabx | MDAnderson-16S | 163 | 43 | 86 | 0.92 (0.56-1.51) | 0.75 |  |  |
| upf_pole_noabx | MDAnderson-WGS | 115 | 50 | 62 | 0.92 (0.55-1.53) | 0.74 |  |  |
| upf_pole_noabx | pooled (DL) | 484 |  |  | 0.98 (0.74-1.30) | 0.91 | 4 | 0% |
| upf_pole_jsd_noabx | UPMC-adjuvant | 66 | 11 | 16 | 0.81 (0.23-2.85) | 0.74 |  |  |
| upf_pole_jsd_noabx | UPMC-advanced | 140 | 25 | 58 | 1.08 (0.57-2.04) | 0.81 |  |  |
| upf_pole_jsd_noabx | MDAnderson-16S | 163 | 31 | 86 | 1.35 (0.81-2.25) | 0.25 |  |  |
| upf_pole_jsd_noabx | MDAnderson-WGS | 115 | 11 | 62 | 1.20 (0.54-2.63) | 0.65 |  |  |
| upf_pole_jsd_noabx | pooled (DL) | 484 |  |  | 1.19 (0.85-1.68) | 0.31 | 4 | 0% |
| upf_pole_primary | UPMC-adjuvant | 66 | 19 | 16 | 1.07 (0.37-3.10) | 0.89 |  |  |
| upf_pole_primary | UPMC-advanced | 140 | 54 | 58 | 1.14 (0.67-1.93) | 0.62 |  |  |
| upf_pole_primary | MDAnderson-16S | 163 | 42 | 86 | 0.87 (0.53-1.44) | 0.59 |  |  |
| upf_pole_primary | MDAnderson-WGS | 115 | 48 | 62 | 1.00 (0.60-1.67) | 1 |  |  |
| upf_pole_primary | pooled (DL) | 484 |  |  | 1.00 (0.75-1.33) | 1 | 4 | 0% |
| upf_label_noabx_K10 | MDAnderson-16S | 49 | 7 | 23 | 1.00 (0.30-3.38) | 1 |  |  |
| upf_label_noabx_K10 | pooled (DL) | 49 |  |  | 1.00 (0.30-3.38) | 1 | 1 | 0% |

![UPF groupings](fig_forest_upf_groupings.png)

![primary K2](fig_forest_components_primary_K2.png)

![primary K4](fig_forest_components_primary_K4.png)

![primary K10](fig_forest_components_primary_K10.png)

![noabx K10](fig_forest_components_noabx_K10.png)

Components with no labelled patient in any cohort (primary K = 10 MT3, noabx K = 10 MT2/MT3) have no row and no panel; primary K = 10 MT2 holds 2 PRIMM patients only.

Caveats: the strict-baseline set is tiny outside MD Anderson, so its pooled estimates are at best directional. Response definitions differ between cohorts (UPMC PI-adjudicated responder, PRIMM deposited clinical response, MD Anderson deposited response). MDAnderson-16S and MDAnderson-WGS contain the same 191 patients measured by two assays: pooled estimates that include both count those patients twice (see step 4 for the assay calibration and cohort-set comparison). In the shotgun cohorts the noabx K = 10 components MT2 (UPF-high) and MT3 contain no patient (the primary-fit pair holds 2 PRIMM patients in MT2, none in MT3), so the step-25 UPF-high/UPF-low contrast is formed only where both groups are populated (see its row) and the pole score is a model-based proxy elsewhere.

## Outputs
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-2-response-by-microbiotype/or_per_cohort.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-2-response-by-microbiotype/meta_random_effects.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-2-response-by-microbiotype/pole_logistic.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-2-response-by-microbiotype/pfs_cox.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-2-response-by-microbiotype/fig_forest_upf_groupings.png
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-2-response-by-microbiotype/fig_forest_components_primary_K2.png
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-2-response-by-microbiotype/fig_forest_components_primary_K4.png
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-2-response-by-microbiotype/fig_forest_components_primary_K10.png
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-2-response-by-microbiotype/fig_forest_components_noabx_K10.png
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-2-response-by-microbiotype/variable_codebook.md
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-2-response-by-microbiotype/variable_codebook.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-2-response-by-microbiotype/commands.sh
