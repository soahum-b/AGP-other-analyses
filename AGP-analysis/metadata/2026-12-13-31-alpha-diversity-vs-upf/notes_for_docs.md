# notes_for_docs - step 2026-12-13-31-alpha-diversity-vs-upf (primary cohort only)

All numbers below are copied from `metadata/2026-12-13-31-alpha-diversity-vs-upf/report.md` [31].

## README step row

| `2026-12-13-31-alpha-diversity-vs-upf` | the four step-20 alpha metrics at 1,250 reads (observed ASVs, Shannon, Pielou evenness, Faith's PD) against UPF % energy, UPF % food weight (with / without beverages) and HEI-2010 total among FFQ respondents: Spearman (unadjusted) and OLS `alpha ~ exposure + year_bin + bloom_pct + log10_depth` (+ `ffq_protocol` pooled), HC3 SE, slope per 10 units, BH over the 16 tests per stratum; within protocol and pooled; **primary only** (steps 19/20 are not run in the branches); no exclusion | step-24.2 table (alpha columns from step 20) | `alpha_vs_diet.csv`, `alpha_vs_upf.png`, `alpha_vs_diet_heatmap.png`, codebook, report |

## Participant-flow / results row

| 31 alpha vs diet: 2,455 respondents (V4 1,583 / V5 687 / mexico-V5 185); pooled Spearman with UPF % energy: observed ASVs rho -0.173, Shannon -0.136, Pielou -0.104, Faith's PD -0.137 (all p <= 2.5e-7); adjusted slopes per 10 % of energy: observed ASVs -3.19 (95% CI -4.42 to -1.96; q 5.8e-6), Shannon -0.049 (-0.077 to -0.021; q 0.00096), Pielou -0.0033 (-0.0063 to -0.0003; q 0.035), Faith's PD -86 (-127 to -45; q 0.00011); HEI the mirror image but weaker (observed ASVs +2.38 per 10 points, q 0.002; Faith's PD +90, q 0.00074; Pielou q 0.11); 15 of 16 pooled tests q < 0.05; within protocol the UPF effect is present in V4 (std beta -0.06 to -0.12, q < 0.05) and mexico-V5 (std beta -0.11 to -0.21, n = 185, not significant after BH) but not V5 (std beta -0.08 to +0.03) | 9,127 | 9,127 |

## Decisions rows

| 2026-12-13 | step 31 uses the step-20 column names as they are (`pielou_evenness_d1250`, not `pielou_d1250`) | the metric name in the step-20 table is `pielou_evenness` |
| 2026-12-13 | step 31 is primary-only: its `main.py` writes a one-paragraph report and exits in a sensitivity branch (no step-20 alpha columns there) | branches skip steps 19/20/22 (make_branch.py) |

## METHODS paragraph

Alpha diversity (observed ASVs, Shannon, Pielou evenness and Faith's PD on the table rarefied to 1,250 reads [20]) was related to the UPF share of energy, the UPF share of food weight with and without beverages [14.2] and the HEI-2010 total [24.2] among FFQ respondents with Spearman correlation and with linear models adjusted for collection-year bin, bloom share and log10 depth (HC3 standard errors; FFQ protocol added as a factor in the pooled model), per protocol and pooled, with Benjamini-Hochberg correction over the 16 tests of each stratum [31].

## RESULTS paragraph

Every alpha metric fell with the UPF share of energy (2,455 respondents; Spearman rho -0.10 to -0.17, all p <= 2.5e-7) and the association survived adjustment for protocol, era, bloom share and depth: -3.19 observed ASVs (95% CI -4.42 to -1.96), -0.049 Shannon units and -86 Faith's PD units per 10 % of energy from UPF (q = 5.8e-6, 9.6e-4 and 1.1e-4), and -0.0033 Pielou units (q 0.035) [31]. The two weight-based UPF definitions gave the same picture (standardised betas -0.05 to -0.11), and HEI-2010 the mirror image at about half the size (observed ASVs +2.38 per 10 points, q 0.002; Pielou not significant). Within protocol the UPF effect was present in V4 and in the small mexico-V5 group but absent in V5 (standardised betas -0.08 to +0.03) [31].
