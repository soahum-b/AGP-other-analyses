# Cohort comparison step 1 - assignment of the melanoma cohorts to the AGP reference (DMM posteriors, t-UMAP projection)

Cohorts placed: UPMC-adjuvant (67 patients), UPMC-advanced (140 patients), PRIMM (161 patients), MDAnderson-16S (481 patients), MDAnderson-WGS (192 patients). One sample per patient (earliest stool, step-6 representative run); all patients, response labels as each source defines them; `baseline_strict` kept as a flag.

Note: MDAnderson-16S: `baseline_strict` not in its step-6 table (one deposited stool per patient, no dates) - treated as missing / not assessable, not as 0; the cohort is absent from the strict-baseline sensitivity set
Note: MDAnderson-WGS: `baseline_strict` not in its step-6 table (one deposited stool per patient, no dates) - treated as missing / not assessable, not as 0; the cohort is absent from the strict-baseline sensitivity set

References (nothing refit): **primary** = AGP-analysis step 23 DMM (276 lineages + other; AGP n = 9,127; AGP median genus depth 11,925); **noabx** = AGP-analysis/sensitivity/noabx step 23 DMM (272 lineages + other; AGP n = 12,238; AGP median genus depth 11,948).
Posteriors: `DirichletMultinomial::predict` on counts rescaled to the AGP median depth (primary) and on native counts (sensitivity); K = 2, 4, 8, 10. t-UMAP: `uwot::umap_transform` of log2(ppm + 1) on the primary feature set onto the step-26 model.

## Reads captured by the AGP feature set

| cohort | reference | n | features in reference | present in cohort table | absent | captured fraction median (min-max) | AGP captured median | median genus reads |
|---|---|---|---|---|---|---|---|---|
| UPMC-adjuvant | primary | 67 | 276 | 254 | 22 (g__;g__;g__;g__;g__;g__;g__;g__;g__;g__;g__Clostridium_R_135822;g__;g__;g__;g__;g__;g__;g__;g__;g__;g__Paludihabitans;g__) | 0.962 (0.526-0.987) | 0.985 | 26,057,346 |
| UPMC-adjuvant | noabx | 67 | 272 | 250 | 22 (g__;g__;g__;g__;g__;g__;g__;g__;g__;g__;g__Paludihabitans;g__Clostridium_R_135822;g__;g__;g__;g__;g__;g__;g__;g__;g__;g__) | 0.961 (0.526-0.987) | 0.984 | 26,057,346 |
| UPMC-advanced | primary | 140 | 276 | 254 | 22 (g__;g__;g__;g__;g__;g__;g__;g__;g__;g__;g__Clostridium_R_135822;g__;g__;g__;g__;g__;g__;g__;g__;g__;g__Paludihabitans;g__) | 0.957 (0.566-0.991) | 0.985 | 25,801,636 |
| UPMC-advanced | noabx | 140 | 272 | 250 | 22 (g__;g__;g__;g__;g__;g__;g__;g__;g__;g__;g__Paludihabitans;g__Clostridium_R_135822;g__;g__;g__;g__;g__;g__;g__;g__;g__;g__) | 0.957 (0.566-0.991) | 0.984 | 25,801,636 |
| PRIMM | primary | 161 | 276 | 254 | 22 (g__;g__;g__;g__;g__;g__;g__;g__;g__;g__;g__Clostridium_R_135822;g__;g__;g__;g__;g__;g__;g__;g__;g__;g__Paludihabitans;g__) | 0.960 (0.375-0.981) | 0.985 | 24,152,892 |
| PRIMM | noabx | 161 | 272 | 250 | 22 (g__;g__;g__;g__;g__;g__;g__;g__;g__;g__;g__Paludihabitans;g__Clostridium_R_135822;g__;g__;g__;g__;g__;g__;g__;g__;g__;g__) | 0.959 (0.375-0.981) | 0.984 | 24,152,892 |
| MDAnderson-16S | primary | 481 | 276 | 276 | 0 | 0.994 (0.526-1.000) | 0.985 | 24,355 |
| MDAnderson-16S | noabx | 481 | 272 | 272 | 0 | 0.994 (0.526-1.000) | 0.984 | 24,355 |
| MDAnderson-WGS | primary | 192 | 276 | 254 | 22 (g__;g__;g__;g__;g__;g__;g__;g__;g__;g__;g__Clostridium_R_135822;g__;g__;g__;g__;g__;g__;g__;g__;g__;g__Paludihabitans;g__) | 0.962 (0.623-0.988) | 0.985 | 13,299,244 |
| MDAnderson-WGS | noabx | 192 | 272 | 250 | 22 (g__;g__;g__;g__;g__;g__;g__;g__;g__;g__;g__Paludihabitans;g__Clostridium_R_135822;g__;g__;g__;g__;g__;g__;g__;g__;g__;g__) | 0.962 (0.623-0.988) | 0.984 | 13,299,244 |

## Robustness of the assignment (primary = argmax posterior on counts rescaled to the AGP depth)

Agreement of the primary assignment with: the argmax on native-depth counts; the modal component over 25 multinomial re-draws at the AGP depth (stability = share of draws agreeing with the mode); the nearest component by Jensen-Shannon distance to the component's expected proportions. posterior_max is ~1 for nearly every sample at either depth, so `intermediate` (< 0.8) says little here.

| cohort | reference | K | n | vs native | vs multinomial modal | vs JSD nearest | native vs JSD | stability median (n < 0.8) | posterior_max median rescaled / native | intermediate rescaled / native |
|---|---|---|---|---|---|---|---|---|---|---|
| UPMC-adjuvant | primary | 2 | 67 | 0.37 | 0.96 | 0.73 | 0.10 | 1.00 (6) | 1.000 / 1.000 | 1 / 0 |
| UPMC-adjuvant | primary | 4 | 67 | 0.40 | 0.91 | 0.67 | 0.18 | 1.00 (9) | 1.000 / 1.000 | 1 / 2 |
| UPMC-adjuvant | primary | 8 | 67 | 0.69 | 0.93 | 0.28 | 0.06 | 1.00 (12) | 1.000 / 1.000 | 7 / 5 |
| UPMC-adjuvant | primary | 10 | 67 | 0.27 | 0.91 | 0.12 | 0.03 | 1.00 (8) | 1.000 / 1.000 | 3 / 3 |
| UPMC-adjuvant | noabx | 2 | 67 | 0.48 | 0.94 | 0.60 | 0.07 | 1.00 (9) | 1.000 / 1.000 | 2 / 1 |
| UPMC-adjuvant | noabx | 4 | 67 | 0.34 | 0.99 | 0.60 | 0.07 | 1.00 (3) | 1.000 / 1.000 | 3 / 1 |
| UPMC-adjuvant | noabx | 8 | 67 | 0.67 | 0.94 | 0.12 | 0.03 | 1.00 (7) | 1.000 / 1.000 | 4 / 4 |
| UPMC-adjuvant | noabx | 10 | 67 | 0.34 | 0.96 | 0.09 | 0.03 | 1.00 (5) | 1.000 / 1.000 | 4 / 2 |
| UPMC-advanced | primary | 2 | 140 | 0.56 | 0.95 | 0.59 | 0.16 | 1.00 (10) | 1.000 / 1.000 | 4 / 2 |
| UPMC-advanced | primary | 4 | 140 | 0.38 | 0.97 | 0.64 | 0.18 | 1.00 (15) | 1.000 / 1.000 | 7 / 3 |
| UPMC-advanced | primary | 8 | 140 | 0.67 | 0.94 | 0.34 | 0.13 | 1.00 (23) | 1.000 / 1.000 | 9 / 13 |
| UPMC-advanced | primary | 10 | 140 | 0.46 | 0.91 | 0.14 | 0.06 | 1.00 (21) | 1.000 / 1.000 | 8 / 6 |
| UPMC-advanced | noabx | 2 | 140 | 0.56 | 0.98 | 0.59 | 0.15 | 1.00 (4) | 1.000 / 1.000 | 2 / 3 |
| UPMC-advanced | noabx | 4 | 140 | 0.45 | 0.91 | 0.51 | 0.10 | 1.00 (14) | 1.000 / 1.000 | 8 / 4 |
| UPMC-advanced | noabx | 8 | 140 | 0.67 | 0.97 | 0.19 | 0.04 | 1.00 (23) | 1.000 / 1.000 | 16 / 10 |
| UPMC-advanced | noabx | 10 | 140 | 0.44 | 0.99 | 0.14 | 0.05 | 1.00 (18) | 1.000 / 1.000 | 9 / 3 |
| PRIMM | primary | 2 | 161 | 0.50 | 0.95 | 0.61 | 0.12 | 1.00 (18) | 1.000 / 1.000 | 6 / 1 |
| PRIMM | primary | 4 | 161 | 0.52 | 0.92 | 0.52 | 0.09 | 1.00 (15) | 1.000 / 1.000 | 4 / 0 |
| PRIMM | primary | 8 | 161 | 0.64 | 0.92 | 0.28 | 0.10 | 1.00 (25) | 1.000 / 1.000 | 8 / 10 |
| PRIMM | primary | 10 | 161 | 0.37 | 0.91 | 0.15 | 0.08 | 1.00 (31) | 1.000 / 1.000 | 19 / 7 |
| PRIMM | noabx | 2 | 161 | 0.53 | 0.98 | 0.59 | 0.12 | 1.00 (12) | 1.000 / 1.000 | 9 / 1 |
| PRIMM | noabx | 4 | 161 | 0.59 | 0.94 | 0.44 | 0.08 | 1.00 (12) | 1.000 / 1.000 | 6 / 1 |
| PRIMM | noabx | 8 | 161 | 0.74 | 0.99 | 0.17 | 0.05 | 1.00 (12) | 1.000 / 1.000 | 7 / 7 |
| PRIMM | noabx | 10 | 161 | 0.47 | 0.93 | 0.12 | 0.05 | 1.00 (26) | 1.000 / 1.000 | 10 / 3 |
| MDAnderson-16S | primary | 2 | 481 | 0.98 | 0.96 | 0.92 | 0.92 | 1.00 (10) | 1.000 / 1.000 | 10 / 9 |
| MDAnderson-16S | primary | 4 | 481 | 0.95 | 0.93 | 0.54 | 0.52 | 1.00 (19) | 1.000 / 1.000 | 17 / 15 |
| MDAnderson-16S | primary | 8 | 481 | 0.95 | 0.94 | 0.62 | 0.60 | 1.00 (27) | 1.000 / 1.000 | 17 / 18 |
| MDAnderson-16S | primary | 10 | 481 | 0.94 | 0.94 | 0.50 | 0.48 | 1.00 (37) | 1.000 / 1.000 | 31 / 24 |
| MDAnderson-16S | noabx | 2 | 481 | 0.98 | 0.97 | 0.91 | 0.89 | 1.00 (14) | 1.000 / 1.000 | 4 / 11 |
| MDAnderson-16S | noabx | 4 | 481 | 0.95 | 0.95 | 0.59 | 0.59 | 1.00 (24) | 1.000 / 1.000 | 15 / 13 |
| MDAnderson-16S | noabx | 8 | 481 | 0.93 | 0.94 | 0.46 | 0.43 | 1.00 (21) | 1.000 / 1.000 | 33 / 20 |
| MDAnderson-16S | noabx | 10 | 481 | 0.95 | 0.93 | 0.46 | 0.46 | 1.00 (22) | 1.000 / 1.000 | 33 / 21 |
| MDAnderson-WGS | primary | 2 | 192 | 0.47 | 0.97 | 0.70 | 0.17 | 1.00 (3) | 1.000 / 1.000 | 6 / 3 |
| MDAnderson-WGS | primary | 4 | 192 | 0.38 | 0.95 | 0.66 | 0.31 | 1.00 (14) | 1.000 / 1.000 | 4 / 12 |
| MDAnderson-WGS | primary | 8 | 192 | 0.56 | 0.91 | 0.49 | 0.15 | 1.00 (39) | 1.000 / 1.000 | 22 / 13 |
| MDAnderson-WGS | primary | 10 | 192 | 0.39 | 0.91 | 0.26 | 0.08 | 1.00 (37) | 1.000 / 1.000 | 19 / 6 |
| MDAnderson-WGS | noabx | 2 | 192 | 0.54 | 0.94 | 0.62 | 0.16 | 1.00 (16) | 1.000 / 1.000 | 3 / 2 |
| MDAnderson-WGS | noabx | 4 | 192 | 0.44 | 0.93 | 0.57 | 0.19 | 1.00 (22) | 1.000 / 1.000 | 5 / 5 |
| MDAnderson-WGS | noabx | 8 | 192 | 0.43 | 0.88 | 0.54 | 0.13 | 1.00 (32) | 1.000 / 1.000 | 14 / 15 |
| MDAnderson-WGS | noabx | 10 | 192 | 0.35 | 0.92 | 0.26 | 0.06 | 1.00 (30) | 1.000 / 1.000 | 14 / 2 |

## UPF-pole score (continuous substitute for the empty UPF-high / UPF-low grouping)

`upf_pole_noabx` = NLE(MT3) - NLE(MT2) under the noabx K = 10 fit (> 0: the UPF-high prototype explains the profile better than the UPF-low one); `upf_pole_jsd_noabx` its Jensen-Shannon twin; `upf_pole_primary` = NLE(MT2) - NLE(MT3) under the primary K = 10 fit (> 0: nearer the step-29 UPF-enriched MT3 than the UPF-depleted MT2).

| cohort | n | nearer UPF-high (NLE) | nearer UPF-high (JSD) | sign agreement NLE vs JSD | Spearman NLE vs JSD | nearer UPF-enriched (primary) | Spearman noabx vs primary | pole_noabx median (IQR) |
|---|---|---|---|---|---|---|---|---|
| UPMC-adjuvant | 67 | 65.7% | 83.6% | 0.76 | 0.45 | 70.1% | 1.00 | 23.5 (-8.5 to 50.6) |
| UPMC-advanced | 140 | 57.9% | 82.1% | 0.63 | 0.42 | 61.4% | 1.00 | 10.7 (-22.8 to 49.6) |
| PRIMM | 161 | 42.9% | 39.1% | 0.65 | 0.50 | 44.1% | 1.00 | -15.4 (-51.9 to 22.2) |
| MDAnderson-16S | 481 | 76.3% | 84.2% | 0.84 | 0.69 | 77.3% | 1.00 | 95.1 (8.1 to 159.8) |
| MDAnderson-WGS | 192 | 63.5% | 91.7% | 0.70 | 0.67 | 65.6% | 1.00 | 28.6 (-24.2 to 72.1) |

## Component shares - primary reference (% of cohort; AGP share in brackets; R / NR = responders / non-responders in the component; chi2 = goodness of fit to the AGP shares)

| K = 2 | MT1 | MT2 | chi2 GoF p |
|---|---|---|---|
| step-29 UPF direction (BH < 0.05) | UPF-enriched | UPF-depleted | |
| AGP | 50.4 (n = 4,600) | 49.6 (n = 4,527) | |
| UPMC-adjuvant | 73.1 (50.4) 34R/12NR | 26.9 (49.6) 14R/2NR | 0.0002 |
| UPMC-advanced | 59.3 (50.4) 52R/28NR | 40.7 (49.6) 34R/21NR | 0.035 |
| PRIMM | 56.5 (50.4) 52R/39NR | 43.5 (49.6) 39R/31NR | 0.12 |
| MDAnderson-16S | 76.7 (50.4) 143R/82NR | 23.3 (49.6) 50R/18NR | 8e-31 |
| MDAnderson-WGS | 63.0 (50.4) 62R/40NR | 37.0 (49.6) 44R/21NR | 0.00047 |

| K = 4 | MT1 | MT2 | MT3 | MT4 | chi2 GoF p |
|---|---|---|---|---|---|
| step-29 UPF direction (BH < 0.05) | UPF-depleted | n.s. | n.s. | n.s. | |
| AGP | 34.4 (n = 3,137) | 32.1 (n = 2,928) | 22.2 (n = 2,023) | 11.4 (n = 1,039) | |
| UPMC-adjuvant | 20.9 (34.4) 11R/2NR | 50.7 (32.1) 25R/5NR | 26.9 (22.2) 12R/6NR | 1.5 (11.4) 0R/1NR | 0.00063 |
| UPMC-advanced | 22.1 (34.4) 19R/11NR | 47.9 (32.1) 39R/27NR | 27.9 (22.2) 25R/11NR | 2.1 (11.4) 3R/0NR | 1.8e-06 |
| PRIMM | 45.3 (34.4) 43R/30NR | 14.3 (32.1) 13R/10NR | 37.3 (22.2) 32R/28NR | 3.1 (11.4) 3R/2NR | 2.4e-10 |
| MDAnderson-16S | 15.8 (34.4) 35R/13NR | 39.3 (32.1) 73R/37NR | 42.0 (22.2) 80R/46NR | 2.9 (11.4) 5R/4NR | 5.4e-37 |
| MDAnderson-WGS | 19.8 (34.4) 25R/10NR | 59.4 (32.1) 67R/32NR | 17.2 (22.2) 14R/14NR | 3.6 (11.4) 0R/5NR | 8.1e-15 |

| K = 8 | MT1 | MT2 | MT3 | MT4 | MT5 | MT6 | MT7 | MT8 | chi2 GoF p |
|---|---|---|---|---|---|---|---|---|---|
| step-29 UPF direction (BH < 0.05) | n.s. | n.s. | n.s. | n.s. | n.s. | n.s. | n.s. | n.s. | |
| AGP | 17.1 (n = 1,564) | 16.6 (n = 1,515) | 15.9 (n = 1,452) | 13.2 (n = 1,204) | 12.7 (n = 1,160) | 10.5 (n = 955) | 8.1 (n = 735) | 5.9 (n = 542) | |
| UPMC-adjuvant | 10.4 (17.1) 6R/0NR | 32.8 (16.6) 16R/3NR | 4.5 (15.9) 3R/0NR | 28.4 (13.2) 13R/5NR | 17.9 (12.7) 9R/3NR | 4.5 (10.5) 1R/2NR | 0.0 (8.1) 0R/0NR | 1.5 (5.9) 0R/1NR | 8.4e-07 |
| UPMC-advanced | 8.6 (17.1) 7R/4NR | 31.4 (16.6) 26R/17NR | 2.9 (15.9) 2R/1NR | 28.6 (13.2) 27R/13NR | 15.0 (12.7) 13R/8NR | 10.7 (10.5) 7R/6NR | 0.0 (8.1) 0R/0NR | 2.9 (5.9) 4R/0NR | 2.5e-14 |
| PRIMM | 0.0 (17.1) 0R/0NR | 7.5 (16.6) 8R/4NR | 3.7 (15.9) 3R/3NR | 54.0 (13.2) 50R/37NR | 25.5 (12.7) 25R/16NR | 7.5 (10.5) 4R/8NR | 0.0 (8.1) 0R/0NR | 1.9 (5.9) 1R/2NR | 1.3e-59 |
| MDAnderson-16S | 37.2 (17.1) 69R/39NR | 18.9 (16.6) 40R/16NR | 5.4 (15.9) 12R/2NR | 12.9 (13.2) 28R/14NR | 0.4 (12.7) 1R/0NR | 20.2 (10.5) 35R/23NR | 1.9 (8.1) 6R/0NR | 3.1 (5.9) 2R/6NR | 3.2e-56 |
| MDAnderson-WGS | 22.9 (17.1) 24R/14NR | 39.1 (16.6) 52R/14NR | 4.2 (15.9) 4R/3NR | 26.0 (13.2) 22R/22NR | 0.5 (12.7) 1R/0NR | 1.6 (10.5) 1R/2NR | 0.5 (8.1) 1R/0NR | 5.2 (5.9) 1R/6NR | 7.6e-30 |

| K = 10 | MT1 | MT2 | MT3 | MT4 | MT5 | MT6 | MT7 | MT8 | MT9 | MT10 | chi2 GoF p |
|---|---|---|---|---|---|---|---|---|---|---|---|
| step-29 UPF direction (BH < 0.05) | n.s. | UPF-depleted | UPF-enriched | n.s. | n.s. | n.s. | n.s. | n.s. | n.s. | n.s. | |
| AGP | 13.9 (n = 1,265) | 13.8 (n = 1,263) | 12.8 (n = 1,168) | 12.0 (n = 1,098) | 10.0 (n = 916) | 9.0 (n = 823) | 8.7 (n = 792) | 7.7 (n = 703) | 6.6 (n = 604) | 5.4 (n = 495) | |
| UPMC-adjuvant | 19.4 (13.9) 11R/2NR | 0.0 (13.8) 0R/0NR | 0.0 (12.8) 0R/0NR | 3.0 (12.0) 1R/0NR | 1.5 (10.0) 1R/0NR | 22.4 (9.0) 13R/1NR | 49.3 (8.7) 22R/8NR | 0.0 (7.7) 0R/0NR | 3.0 (6.6) 0R/2NR | 1.5 (5.4) 0R/1NR | 1.6e-33 |
| UPMC-advanced | 12.9 (13.9) 11R/7NR | 0.0 (13.8) 0R/0NR | 0.0 (12.8) 0R/0NR | 6.4 (12.0) 5R/4NR | 0.0 (10.0) 0R/0NR | 28.6 (9.0) 27R/11NR | 46.4 (8.7) 37R/25NR | 0.0 (7.7) 0R/0NR | 2.9 (6.6) 2R/2NR | 2.9 (5.4) 4R/0NR | 4.9e-72 |
| PRIMM | 2.5 (13.9) 4R/0NR | 1.2 (13.8) 2R/0NR | 0.0 (12.8) 0R/0NR | 9.3 (12.0) 7R/8NR | 5.0 (10.0) 5R/3NR | 29.8 (9.0) 25R/23NR | 46.0 (8.7) 44R/30NR | 2.5 (7.7) 2R/2NR | 2.5 (6.6) 1R/3NR | 1.2 (5.4) 1R/1NR | 1.4e-82 |
| MDAnderson-16S | 15.8 (13.9) 33R/13NR | 2.9 (13.8) 5R/1NR | 27.2 (12.8) 57R/23NR | 0.4 (12.0) 1R/0NR | 0.2 (10.0) 0R/1NR | 17.5 (9.0) 37R/17NR | 15.2 (8.7) 26R/21NR | 1.0 (7.7) 4R/0NR | 16.6 (6.6) 28R/18NR | 3.1 (5.4) 2R/6NR | 4.5e-78 |
| MDAnderson-WGS | 31.2 (13.9) 38R/11NR | 0.0 (13.8) 0R/0NR | 7.8 (12.8) 9R/6NR | 0.0 (12.0) 0R/0NR | 0.0 (10.0) 0R/0NR | 35.9 (9.0) 35R/26NR | 18.2 (8.7) 21R/10NR | 1.0 (7.7) 1R/1NR | 1.6 (6.6) 1R/2NR | 4.2 (5.4) 1R/5NR | 5e-61 |


## Component shares - noabx reference (% of cohort; AGP share in brackets; R / NR = responders / non-responders in the component; chi2 = goodness of fit to the AGP shares)

| K = 2 | MT1 | MT2 | chi2 GoF p |
|---|---|---|---|
| AGP | 50.1 (n = 6,136) | 49.9 (n = 6,102) | |
| UPMC-adjuvant | 59.7 (50.1) 27R/10NR | 40.3 (49.9) 21R/4NR | 0.12 |
| UPMC-advanced | 57.9 (50.1) 50R/28NR | 42.1 (49.9) 36R/21NR | 0.068 |
| PRIMM | 52.8 (50.1) 49R/36NR | 47.2 (49.9) 42R/34NR | 0.5 |
| MDAnderson-16S | 73.8 (50.1) 134R/80NR | 26.2 (49.9) 59R/20NR | 3e-25 |
| MDAnderson-WGS | 54.2 (50.1) 57R/32NR | 45.8 (49.9) 49R/29NR | 0.26 |

| K = 4 | MT1 | MT2 | MT3 | MT4 | chi2 GoF p |
|---|---|---|---|---|---|
| AGP | 38.2 (n = 4,678) | 31.6 (n = 3,871) | 19.2 (n = 2,349) | 10.9 (n = 1,340) | |
| UPMC-adjuvant | 28.4 (38.2) 15R/3NR | 50.7 (31.6) 24R/6NR | 19.4 (19.2) 9R/4NR | 1.5 (10.9) 0R/1NR | 0.0019 |
| UPMC-advanced | 37.9 (38.2) 33R/18NR | 36.4 (31.6) 28R/22NR | 23.6 (19.2) 22R/9NR | 2.1 (10.9) 3R/0NR | 0.0063 |
| PRIMM | 54.7 (38.2) 53R/35NR | 11.2 (31.6) 8R/10NR | 31.1 (19.2) 27R/23NR | 3.1 (10.9) 3R/2NR | 1.4e-11 |
| MDAnderson-16S | 20.0 (38.2) 44R/15NR | 43.2 (31.6) 84R/42NR | 33.9 (19.2) 60R/39NR | 2.9 (10.9) 5R/4NR | 3.2e-31 |
| MDAnderson-WGS | 34.4 (38.2) 41R/21NR | 51.0 (31.6) 57R/25NR | 10.9 (19.2) 8R/10NR | 3.6 (10.9) 0R/5NR | 1.2e-08 |

| K = 8 | MT1 | MT2 | MT3 | MT4 | MT5 | MT6 | MT7 | MT8 | chi2 GoF p |
|---|---|---|---|---|---|---|---|---|---|
| AGP | 16.7 (n = 2,048) | 15.9 (n = 1,950) | 14.9 (n = 1,826) | 13.8 (n = 1,687) | 13.6 (n = 1,659) | 11.0 (n = 1,348) | 7.8 (n = 959) | 6.2 (n = 761) | |
| UPMC-adjuvant | 4.5 (16.7) 2R/0NR | 7.5 (15.9) 5R/0NR | 22.4 (14.9) 12R/2NR | 55.2 (13.8) 26R/9NR | 6.0 (13.6) 3R/0NR | 3.0 (11.0) 0R/2NR | 0.0 (7.8) 0R/0NR | 1.5 (6.2) 0R/1NR | 1.2e-20 |
| UPMC-advanced | 5.0 (16.7) 6R/1NR | 4.3 (15.9) 3R/2NR | 17.1 (14.9) 14R/9NR | 57.9 (13.8) 51R/27NR | 7.9 (13.6) 5R/6NR | 5.0 (11.0) 3R/4NR | 0.0 (7.8) 0R/0NR | 2.9 (6.2) 4R/0NR | 1e-48 |
| PRIMM | 0.0 (16.7) 0R/0NR | 3.7 (15.9) 3R/3NR | 4.3 (14.9) 3R/4NR | 80.1 (13.8) 77R/52NR | 6.2 (13.6) 5R/5NR | 3.7 (11.0) 2R/4NR | 0.0 (7.8) 0R/0NR | 1.9 (6.2) 1R/2NR | 2.7e-125 |
| MDAnderson-16S | 34.7 (16.7) 69R/35NR | 6.2 (15.9) 14R/2NR | 19.8 (14.9) 42R/17NR | 15.0 (13.8) 30R/21NR | 1.0 (13.6) 1R/0NR | 18.3 (11.0) 30R/19NR | 1.9 (7.8) 5R/0NR | 3.1 (6.2) 2R/6NR | 1.3e-47 |
| MDAnderson-WGS | 13.5 (16.7) 16R/9NR | 8.3 (15.9) 10R/4NR | 43.2 (14.9) 51R/19NR | 27.6 (13.8) 25R/21NR | 0.5 (13.6) 1R/0NR | 1.6 (11.0) 1R/2NR | 0.5 (7.8) 1R/0NR | 4.7 (6.2) 1R/6NR | 7.9e-38 |

| K = 10 | MT1 | MT2 | MT3 | MT4 | MT5 | MT6 | MT7 | MT8 | MT9 | MT10 | chi2 GoF p |
|---|---|---|---|---|---|---|---|---|---|---|---|
| step-25 label | neutral | UPF-high | UPF-low | neutral | UPF-low | neutral | neutral | neutral | neutral | neutral | |
| AGP | 13.8 (n = 1,690) | 13.4 (n = 1,636) | 13.3 (n = 1,629) | 12.2 (n = 1,487) | 9.9 (n = 1,210) | 8.7 (n = 1,065) | 8.7 (n = 1,065) | 7.2 (n = 883) | 7.2 (n = 883) | 5.6 (n = 690) | |
| UPMC-adjuvant | 19.4 (13.8) 11R/2NR | 0.0 (13.4) 0R/0NR | 0.0 (13.3) 0R/0NR | 3.0 (12.2) 1R/0NR | 1.5 (9.9) 1R/0NR | 25.4 (8.7) 14R/1NR | 46.3 (8.7) 21R/8NR | 3.0 (7.2) 0R/2NR | 0.0 (7.2) 0R/0NR | 1.5 (5.6) 0R/1NR | 2.2e-31 |
| UPMC-advanced | 12.1 (13.8) 11R/6NR | 0.0 (13.4) 0R/0NR | 0.0 (13.3) 0R/0NR | 6.4 (12.2) 4R/5NR | 0.0 (9.9) 0R/0NR | 32.9 (8.7) 30R/14NR | 42.9 (8.7) 35R/22NR | 2.9 (7.2) 2R/2NR | 0.7 (7.2) 1R/0NR | 2.1 (5.6) 3R/0NR | 2.7e-70 |
| PRIMM | 2.5 (13.8) 4R/0NR | 0.0 (13.4) 0R/0NR | 0.0 (13.3) 0R/0NR | 5.0 (12.2) 2R/6NR | 5.0 (9.9) 5R/3NR | 42.2 (8.7) 40R/28NR | 39.1 (8.7) 36R/27NR | 2.5 (7.2) 1R/3NR | 2.5 (7.2) 2R/2NR | 1.2 (5.6) 1R/1NR | 3.7e-94 |
| MDAnderson-16S | 16.2 (13.8) 34R/15NR | 23.9 (13.4) 49R/21NR | 3.1 (13.3) 4R/2NR | 0.4 (12.2) 1R/0NR | 0.2 (9.9) 0R/1NR | 16.2 (8.7) 38R/13NR | 20.2 (8.7) 34R/25NR | 15.4 (7.2) 27R/17NR | 1.2 (7.2) 4R/0NR | 3.1 (5.6) 2R/6NR | 1.9e-71 |
| MDAnderson-WGS | 31.8 (13.8) 38R/12NR | 4.7 (13.4) 6R/3NR | 0.0 (13.3) 0R/0NR | 0.0 (12.2) 0R/0NR | 0.0 (9.9) 0R/0NR | 34.4 (8.7) 35R/25NR | 22.4 (8.7) 24R/13NR | 1.6 (7.2) 1R/2NR | 1.0 (7.2) 1R/1NR | 4.2 (5.6) 1R/5NR | 1.3e-65 |

## UPF-high / UPF-low / neutral (noabx step-25 labels at K = 10, read from `/ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-11-25-diet-aligned-microbiotypes/resolve/merge_map.csv`, file modified 2026-12-13 20:22: UPF-high = MT2, UPF-low = MT3+MT5)

| cohort | UPF-high (MT2) | UPF-low (MT3+MT5) | neutral | AGP noabx: UPF-high / UPF-low |
|---|---|---|---|---|
| UPMC-adjuvant | 0 (0.0%) | 1 (1.5%) | 66 (98.5%) | 13.4% / 23.2% |
| UPMC-advanced | 0 (0.0%) | 0 (0.0%) | 140 (100.0%) | 13.4% / 23.2% |
| PRIMM | 0 (0.0%) | 8 (5.0%) | 153 (95.0%) | 13.4% / 23.2% |
| MDAnderson-16S | 115 (23.9%) | 16 (3.3%) | 350 (72.8%) | 13.4% / 23.2% |
| MDAnderson-WGS | 9 (4.7%) | 0 (0.0%) | 183 (95.3%) | 13.4% / 23.2% |

Patients in the UPF-high component(s): UPMC-adjuvant 0, UPMC-advanced 0, PRIMM 0, MDAnderson-16S 115, MDAnderson-WGS 9; in the UPF-low component(s): UPMC-adjuvant 1, UPMC-advanced 0, PRIMM 8, MDAnderson-16S 16, MDAnderson-WGS 0. The step-25 UPF-low vs UPF-high contrast can be formed in MDAnderson-16S only (step 2 reports it as read). The UPF-pole score is built from the MT2 / MT3 prototypes, the two components with the largest and smallest Q4:Q1 odds in AGP, whatever further components the step-25 merge map labels; step 2 also tests the step-29 directions.

![t-UMAP](fig_tumap_cohorts.png)

![shares](fig_component_shares.png)

Reading guide: a shotgun cohort whose captured fraction is far below AGP's, or whose composition differs from AGP at every K, is not evidence against the microbiotypes - the detection profiles of 16S V4 and WoLr2 shotgun differ (see the project README); the posteriors give the best-matching AGP component per patient and are used as a grouping variable in step 2, not as a claim that the cohort reproduces the AGP structure.

## Outputs
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-1-assign-to-agp-reference/assignments_<cohort>.csv (patient-level; cluster only)
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-1-assign-to-agp-reference/assignments_all_cohorts.csv (cluster only)
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-1-assign-to-agp-reference/tumap_cohorts.csv (cluster only)
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-1-assign-to-agp-reference/component_shares.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-1-assign-to-agp-reference/capture_fraction.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-1-assign-to-agp-reference/depth_sensitivity.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-1-assign-to-agp-reference/composition_vs_agp_chisq.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-1-assign-to-agp-reference/upf_pole_summary.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-1-assign-to-agp-reference/fig_tumap_cohorts.png
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-1-assign-to-agp-reference/fig_component_shares.png
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-1-assign-to-agp-reference/variable_codebook.md
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-1-assign-to-agp-reference/variable_codebook.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-1-assign-to-agp-reference/commands.sh
