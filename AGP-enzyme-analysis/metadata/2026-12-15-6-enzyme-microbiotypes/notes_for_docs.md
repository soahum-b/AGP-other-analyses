# notes_for_docs - 2026-12-15-6-enzyme-microbiotypes (cohort primary)

## README step row

| 6 | enzyme microbiotypes | `scp/2026-12-15-6-enzyme-microbiotypes/main.py`, `dmm_enzyme.R` | step-4 profiles / scores / genus matrices, AGP steps 25 / 26 | `metadata/2026-12-15-6-enzyme-microbiotypes/k_selection.csv`, `k_star.csv` (core K* = 8 four-quartile / 8 Q1-vs-Q4; broad 6 / 8; LPS 4 / 8), `enzyme_microbiotypes.csv` (cluster only), `component_profiles.csv`, `crosstab_vs_genus_microbiotypes.csv`, `ari_vs_genus_clusterings.csv`, 4 figures + panels |

## Decisions rows

| DMM on rounded copies of the scoreable set ECs; no prevalence filter / 'other' pool | the matrix is a pre-specified set of 5-26 ECs; zero-total features dropped, zero-total samples unassigned |
| K selection: four-quartile Cramer's V (primary) with the step-25 Q1-vs-Q4 V as sensitivity; 90%-of-best rule on a random half, reported on the other half | PLAN.md section 5; both reported because the criteria can disagree |
| random half drawn with numpy default_rng(20261211) over all UPF respondents | same seed value as step 25, but the split is not R's sample() and covers Q2 / Q3 too; the Q1-vs-Q4 criterion uses the Q1 + Q4 members of the same halves |
| adjusted test adds sample NSTI to the step-25 covariates | an enzyme-UPF association that tracks NSTI would be a reference-coverage artefact (PLAN.md section 3) |
| sensitivity branches not run | no PICRUSt2 run for noabx / noabx-all |

## METHODS paragraph

Enzyme microbiotypes. Dirichlet-multinomial mixtures (R 4.5.0, DirichletMultinomial, seeds as the genus microbiotypes) were fitted for K = 1-8 to the rounded per-sample copies of the 5 scoreable core mucin-degradation ECs (primary matrix), of the 26 scoreable core + host-glycan ECs (broad variant) and of the 10 scoreable Lpx / WaaA ECs (secondary). K was chosen on the 2,455 UPF respondents split at random into a selection half (n = 1,183) and a hold-out half (n = 1,272): the primary criterion was Cramer's V of component x UPF quartile over all four within-protocol quartiles, the sensitivity criterion the step-25 V of component x (Q1 vs Q4); K* was the smallest K reaching 90% of the best selection-half V, and the hold-out V, chi-square p and a multinomial likelihood-ratio p adjusted for FFQ protocol, collection-year bin, bloom %, log10 depth and sample NSTI are reported. Components were characterised by their median EC relative abundances, scores, dominant contributing genera (step 4) and cross-tabulated (adjusted Rand index) against the genus microbiotypes, the genus DMM components at K = 2 / 4 / 10 and the Phenograph clusters.

## RESULTS paragraph

For the core matrix the four-quartile criterion chose K* = 8 (selection V = 0.090, hold-out V = 0.051, hold-out adjusted p = 0.92) and the Q1-vs-Q4 criterion K* = 8 (hold-out V = 0.079, adjusted p = 0.65); the Laplace minimum was at K = 8. For the broad matrix K* = 6 / 8 and for the LPS matrix K* = 4 / 8 (hold-out V 0.054 / 0.138). The core enzyme microbiotypes at the four-quartile K* agreed only weakly with the genus clusterings (ARI vs genus microbiotype 0.005, vs DMM K = 4 0.094, vs DMM K = 10 0.070, vs Phenograph 0.034). Component sizes and EC profiles: component_profiles.csv.

## Not run

Sensitivity branches noabx / noabx-all (no PICRUSt2 run).
