# notes_for_docs - cohort-comparison step 5 (2026-12-15-5-assign-to-enzyme-microbiotypes)

Numbers from `metadata/2026-12-15-5-assign-to-enzyme-microbiotypes/report.md` and CSVs.

## README step row

| step | decision / action | output |
|---|---|---|
| `2026-12-15-5-assign-to-enzyme-microbiotypes` | genus-level EC copy numbers learned on AGP (2,925 GG2 genera; abundance-weighted mean of PICRUSt2 EC_predicted over the genus's ASVs), cohort EC vectors = genus shares x copies (MD Anderson 16S divided by the genus 16S copy number first), scaled to the AGP median set total and assigned to the step-6 / 6.2 enzyme DMM fits by the Dirichlet-multinomial posterior (formula reproduces the AGP labels at 99.6-100.0 %); calibration on AGP itself (genome path / 16S path) and on the 191 MD Anderson same-stool pairs; verdicts: core_K2 usable with caution, core_K4 usable with caution, core_K8 usable with caution, core_K14 needs calibration, broad_K6 usable with caution, broad_K8 usable with caution, broad_K13 usable with caution, lps_K4 trusted, lps_K14 usable with caution | `genus_ec_copies.csv`, `component_shares_by_cohort.csv`, `coverage_by_cohort.csv`, `calibration_agreement.csv`, `ec_displacement.csv`, `trusted_K.csv`, figures, report, codebook |

## Decisions rows

| date | decision | reason |
|---|---|---|
| 2026-12-15 | Genus = 6-rank GG2 lineage (qiime taxa collapse level 6), the key shared by the AGP step-21 table and every cohort's step-4 table | the only level at which 16S-ASV predictions and shotgun / other-16S tables meet |
| 2026-12-15 | Cohort set vectors scaled to the AGP median set total before the DM posterior | the DM posterior sharpens with depth; the step-1 'rescaled' convention |
| 2026-12-15 | Verdict rule for which K to carry into the response tests: trusted (genome >= 90 %, 16S >= 80 %, pairs >= 70 %, kappa >= 0.5), usable with caution (all >= 60 %), needs calibration | as the genus project did (K = 2 / 4 trusted, K >= 8 needing calibration), made explicit |
| 2026-12-15 | broad K = 8 assigned in addition to K = 6 / 13 | the step-7 UPF-enriched components are broad K6 EM6 and broad K8 EM7 (step 6 grouping test) |

## METHODS paragraph

Enzyme microbiotypes in the melanoma cohorts. Because the enzyme microbiotypes were fitted on PICRUSt2 EC counts of AGP 16S ASVs, the cohorts were placed through genus-level EC copy numbers: for each of 2,925 Greengenes2 genera the abundance-weighted mean copy number per genome of every scoreable mucin-core, host-glycan and LPS EC was computed over AGP's normalised ASV abundances (ASV count / predicted 16S copies, NSTI <= 2) and EC_predicted, together with the genus's effective 16S copy number and total EC copies. A cohort sample's EC vector was its genus composition (read shares for the shotgun cohorts; 16S reads divided by the genus copy number for MD Anderson 16S) times these copy numbers (median coverage UPMC-adjuvant 99.4 %, UPMC-advanced 99.5 %, PRIMM 99.7 %, MDAnderson-16S 100.0 %, MDAnderson-WGS 99.0 %), scaled to the AGP median set total and assigned to the saved Dirichlet-multinomial fits by the posterior P(k | x) proportional to pi_k Gamma(A_k) / Gamma(n + A_k) prod_j Gamma(x_j + alpha_kj) / Gamma(alpha_kj), which reproduced the AGP samples' own labels from their ASV-level counts (99.6-100.0 %). The genus-level shortcut was calibrated on AGP itself (ASV table aggregated to genus: agreement core_K2 94 %, core_K4 82 %, core_K8 72 %, core_K14 66 %, broad_K6 78 %, broad_K8 74 %, broad_K13 68 %, lps_K4 96 %, lps_K14 93 %; step-21 genus reads / copy number: 93 %, 78 %, 67 %, 62 %, 74 %, 70 %, 62 %, 89 %, 82 %) and on the {len(P)} MD Anderson stools sequenced by both assays (91 %, 80 %, 61 %, 59 %, 72 %, 77 %, 61 %, 75 %, 62 %).

