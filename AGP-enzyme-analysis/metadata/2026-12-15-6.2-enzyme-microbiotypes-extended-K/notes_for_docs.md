# notes_for_docs - 2026-12-15-6.2-enzyme-microbiotypes-extended-K (cohort primary)

## README step row

| 6.2 | enzyme microbiotypes, K extended to 16 | `scp/2026-12-15-6.2-enzyme-microbiotypes-extended-K/main.py`, `dmm_enzyme.R` (step-6 script + optional prior-fits argument) | step-6 fits K = 1..8 (reused), counts matrices and selection split; step-4 profiles | `metadata/2026-12-15-6.2-enzyme-microbiotypes-extended-K/k_selection_extended.csv`, `k_star_extended.csv` (core K* = 14 / 9, broad 13 / 15, LPS 14 / 15; four-quartile / Q1-vs-Q4), `plateau_assessment.csv`, `component_gradient.csv`, `enzyme_microbiotypes_extended.csv` (cluster only), 4 figures + panels |

## Decisions rows

| K = 1..8 fits reused from step 6, K = 9..16 fitted with the same seed scheme (seed + K) | the extension must not change the step-6 solutions; reuse verified label-for-label |
| K selection on the step-6 selection / hold-out halves (k_selection_split.csv) | the extended curve must be comparable with the step-6 curve point by point |
| plateau = dV/dK over K = 9..16 <= 0.0025 per K, or best V already reached within 1 SE at K <= 8 | a V gain smaller than its own sampling error is not a gain |
| continuum check = components ordered by median score, Bacteroides_H share along the ladder, IQR overlap of neighbours, posterior by K | the question is whether added components split a gradient or isolate distinct EC patterns |

## METHODS paragraph

Extended K. Because the step-6 rule stopped at the largest K tested, the Dirichlet-multinomial fits were extended to K = 1-16 (step-6 fits for K = 1-8 reused; K = 9-16 fitted with the same seeds) for the three matrices, and the K selection (four-quartile Cramer's V primary, Q1-vs-Q4 V sensitivity; smallest K reaching 90% of the best selection-half V) was repeated on the step-6 halves. A plateau was assessed from the slope of V over K = 9-16, the smallest K within one standard error of the best V, and the hold-out V and p per K. Whether the enzyme profile forms discrete types or a continuum was assessed by ordering each K's components by their median set score and recording the Bacteroides_H share, neighbour IQR overlap and assignment posteriors along that ladder.

## RESULTS paragraph

With K extended to 16 the core matrix gave K* = 14 (four-quartile; selection V 0.107, p 0.41; hold-out V 0.104, p 0.37) and 9 (Q1 vs Q4; hold-out V 0.087, p 0.78). Plateau: v stops rising after k = 8 (dv/dk over 9-16 = +0.0019 per k; selection-half gain k8->k16 +0.014 < hold-out |v16-v8| 0.044) (four-quartile); plateau: V stops rising after K = 8 (dV/dK over 9-16 = +0.0010 per K; selection-half gain K8->K16 +0.026 < hold-out |V16-V8| 0.055) (Q1 vs Q4). Broad K* = 13 / 15, LPS K* = 14 / 15. Hold-out p < 0.05 at any K: core none (four-quartile), none (Q1 vs Q4).

## Discrete types or a continuum?

At the core K* = 14 the components form a ladder of median mucin_core_score (EM14 1,708, EM10 2,695, EM6 3,835, EM7 5,044, EM5 5,424, EM9 6,543, EM13 6,811, EM2 7,312, EM4 7,586, EM8 8,201, EM12 8,915, EM1 9,201, EM11 10,144, EM3 12,427 ppm); the Spearman correlation of the ladder rank with the components' mean Bacteroides_H share is +0.90, adjacent components' score IQRs overlap in 13 of 13 neighbour pairs, and the sample-weighted mean max posterior falls from 0.76 at K = 8 to 0.63 at K = 16 (73 % of samples below 0.8 at K = 16). Read together with the Laplace curve (minimum at K = 9, flat beyond it) and the selection-half V (plateau: V stops rising after K = 8; the K* = 14 of the 90 %-rule sits on that flat stretch), this is the signature of a continuous gradient - mainly the Bacteroides_H / Phocaeicola share of the set's copies - cut into ever finer bins, not of discrete enzyme types; the small, high-posterior components (Prevotella-, Akkermansia- and Stenotrophomonas / Acinetobacter-dominated) are the only distinct patterns and they recur at every K. The 5-EC core matrix carries little information beyond that gradient, which is also why no K aligns with the UPF quartiles.

## Not run

Sensitivity branches noabx / noabx-all (no PICRUSt2 run).
