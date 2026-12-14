# notes_for_docs - step 2026-12-13-30-upf-continuous-permanova (primary + noabx + noabx-all)

All numbers are copied from the three `.../2026-12-13-30-upf-continuous-permanova/report.md` files [30].

## README step row

| `2026-12-13-30-upf-continuous-permanova` | vegan::adonis2 (R 4.5.0, 999 permutations, seed 20261213, `by = "margin"` + whole model) of community distance on diet with the technical covariates: A `~ upf_pct_energy + ffq_protocol + year_bin + bloom_pct + log10_depth`, B `~ upf_q4 (Q4 vs Q1-Q3, quartiles within protocol) + ...`, C `~ hei_total + ...`; one sample set (respondents with UPF % energy, HEI total, protocol and a known collection year); primary: the four step-20 matrices (step-22 TSV exports reused) plus Bray-Curtis on the step-26 log2(ppm + 1) genus table; branches: the genus-table Bray-Curtis only (steps 19/20/22 not run there); SLURM job (`--write-sbatch`, 8 CPU / 48 GB; primary job 12504218, 1 h 32 m, 8.1 GB; branch jobs 12504356 / 12504359); `--report-only` rebuilds figure and report from existing CSVs | step-24.2 table, step-22 `*_distance_matrix.tsv` (or step-20 `.qza`), step-26 `genus_ppm.csv`, `permanova_upf.R` | `permanova_upf_all.csv`, `permanova_<metric>_<model>.csv`, `model_input.csv`, `permanova_upf_r2.png`, codebook, report |

## Participant-flow / results row

| 30 UPF as a continuous PERMANOVA term (2,455 respondents: V4 1,583 / V5 687 / mexico-V5 185; Q4 612): marginal R2 of UPF % energy 0.253% unweighted UniFrac, 0.134% weighted UniFrac (p 0.011), 0.182% Bray-Curtis, 0.164% Jaccard, 0.462% genus-table Bray-Curtis (all other p = 0.001); Q4-vs-rest 0.194 / 0.076 (p 0.077) / 0.145 / 0.121 / 0.337%; HEI total 0.314 / 0.270 (p 0.002) / 0.214 / 0.189 / 0.555%; in the same models year_bin 0.64-1.65%, ffq_protocol 0.26-1.85%, bloom 0.20-0.72%, log depth 0.09-1.95%; whole model A 4.08 / 10.03 / 3.17 / 2.16 / 8.94% | 9,127 | 9,127 |

Sensitivity branches (genus-table Bray-Curtis): noabx 3,338 respondents - UPF % energy 0.525%, Q4 0.388%, HEI 0.596% (all p 0.001; whole model A 8.70%; year_bin 1.27%, log depth 1.73%); noabx-all 3,566 respondents - 0.572%, 0.439%, 0.619% (all p 0.001; whole model 8.62%).

## Decisions rows

| 2026-12-13 | step 30 uses one sample set for all three models (respondents with UPF % energy AND HEI total AND a known year: 2,455 primary, 3,338 noabx, 3,566 noabx-all) | the R2 of the three diet terms are compared, so they must be measured on the same samples; the 121 HEI-only respondents (2019 scores without a protocol) are left out |
| 2026-12-13 | step 30 adds Bray-Curtis on the step-26 log2(ppm + 1) genus table as a fifth matrix in the primary cohort | the only matrix the sensitivity branches can compute; gives the branch numbers a primary counterpart |
| 2026-12-13 | step 30 reuses the step-22 TSV exports of the step-20 matrices instead of re-exporting | identical files; saves four `qiime tools export` calls |
| 2026-12-13 | `permanova_upf.R` computes the genus-table distance on the respondents only (vegdist after subsetting) | Bray-Curtis is pairwise, so subsetting before or after gives the same distances; the 9,127 x 9,127 matrix is never needed |

## METHODS paragraph

To size the diet signal without clustering, we ran PERMANOVA (vegan::adonis2, 999 permutations, marginal tests) of each step-20 distance matrix [20] and of Bray-Curtis distance on the log2(ppm + 1) genus table [26] on the UPF share of energy (continuous, and as top quartile within protocol vs the rest) or the HEI-2010 total, with FFQ protocol, collection-year bin, bloom share and log10 depth as covariates, among the respondents with both diet scores and a known collection year [30]. The sensitivity branches, which lack the rarefied-table matrices, were run on the genus-table distance.

## RESULTS paragraph

The UPF share of energy explained 0.13-0.25% of the between-sample distance on the rarefied-table metrics (unweighted UniFrac 0.253%, Bray-Curtis 0.182%, Jaccard 0.164%, all p = 0.001; weighted UniFrac 0.134%, p = 0.011) and 0.46% on the genus-table Bray-Curtis distance, after adjustment for protocol, era, bloom share and depth (2,455 respondents) [30]. The dichotomised top quartile explained less (0.08-0.34%; not significant on weighted UniFrac, p = 0.077) and the HEI-2010 total slightly more (0.19-0.56%). On every matrix the UPF term was smaller than collection-year bin (0.64-1.65%); protocol reached 1.85% on weighted UniFrac and depth 1.95% on the genus Bray-Curtis distance. The branches gave 0.53% (noabx) and 0.57% (noabx-all) for UPF on the genus-table distance (p = 0.001) [30].

## Branch README note (for the lead)

Steps 30, 32 and 33 were added to `sensitivity/noabx/scp/` and `sensitivity/noabx-all/scp/` as symlinked step folders exactly as `make_branch.py` builds them (relative links to `../../../../scp/<step>/<file>`); the two branch `README.md` step lists were not edited - re-running `python3 scp/lib/make_branch.py <name>` will regenerate them (it leaves existing links and outputs alone). Step 31 was not linked into the branches (primary-only; its script exits with a one-paragraph report if run under `AGP_COHORT != primary`).
