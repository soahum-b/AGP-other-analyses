# Step 30 - UPF as a continuous PERMANOVA term (vegan::adonis2, 999 permutations, seed 20261213, by = margin)

Cohort: noabx-all. Metadata rows 15,478; with UPF % energy 3,570; with HEI total 4,198; with both 3,570; with both, a protocol and a known collection year (the sample set of every model here) **3,566** (protocol V4 2,248, V5 1,018, mexico-V5 300; UPF Q4 892).

Models (each term adjusted for all others): A `~ upf_pct_energy + ffq_protocol + year_bin + bloom_pct + log10_depth`; B `~ upf_q4 + ...` (Q4 vs Q1-Q3, quartiles within protocol); C `~ hei_total + ...`.

Distance matrices: steps 19/20/22 are not run in this sensitivity branch, so the four rarefied-table matrices are not available; only Bray-Curtis on log2(ppm + 1) of the step-26 genus table (step-23 feature set: genera with prevalence >= 10% + other).

## Diet term: marginal R2 and p

| metric | A: upf_pct_energy R2 (p) | B: upf_q4 R2 (p) | C: hei_total R2 (p) | whole model A R2 (p) |
|---|---|---|---|---|
| genus_bray_log2ppm | 0.568% (0.001) | 0.445% (0.001) | 0.619% (0.001) | 8.62% (0.001) |

## Model A_upf_continuous: all marginal terms

| metric | term | df | R2 | F | p |
|---|---|---|---|---|---|
| genus_bray_log2ppm | upf_pct_energy | 1 | 0.568% | 22.09 | 0.001 |
| genus_bray_log2ppm | ffq_protocol | 2 | 0.485% | 9.42 | 0.001 |
| genus_bray_log2ppm | year_bin | 9 | 1.292% | 5.58 | 0.001 |
| genus_bray_log2ppm | bloom_pct | 1 | 0.644% | 25.04 | 0.001 |
| genus_bray_log2ppm | log10_depth | 1 | 1.710% | 66.46 | 0.001 |

## Model B_upf_q4_vs_rest: all marginal terms

| metric | term | df | R2 | F | p |
|---|---|---|---|---|---|
| genus_bray_log2ppm | upf_q4 | 1 | 0.445% | 17.27 | 0.001 |
| genus_bray_log2ppm | ffq_protocol | 2 | 0.504% | 9.77 | 0.001 |
| genus_bray_log2ppm | year_bin | 9 | 1.294% | 5.58 | 0.001 |
| genus_bray_log2ppm | bloom_pct | 1 | 0.644% | 24.97 | 0.001 |
| genus_bray_log2ppm | log10_depth | 1 | 1.705% | 66.16 | 0.001 |

## Model C_hei_continuous: all marginal terms

| metric | term | df | R2 | F | p |
|---|---|---|---|---|---|
| genus_bray_log2ppm | hei_total | 1 | 0.619% | 24.05 | 0.001 |
| genus_bray_log2ppm | ffq_protocol | 2 | 0.552% | 10.72 | 0.001 |
| genus_bray_log2ppm | year_bin | 9 | 1.285% | 5.55 | 0.001 |
| genus_bray_log2ppm | bloom_pct | 1 | 0.641% | 24.92 | 0.001 |
| genus_bray_log2ppm | log10_depth | 1 | 1.718% | 66.80 | 0.001 |

## Whole models

| metric | model | df | R2 | F | p |
|---|---|---|---|---|---|
| genus_bray_log2ppm | A_upf_continuous | 14 | 8.62% | 23.91 | 0.001 |
| genus_bray_log2ppm | B_upf_q4_vs_rest | 14 | 8.49% | 23.54 | 0.001 |
| genus_bray_log2ppm | C_hei_continuous | 14 | 8.67% | 24.06 | 0.001 |

R2 is the share of the distance variation attributable to the term after the other terms (marginal). The diet terms are compared with the technical covariates in the same model (figure). Nothing here is causal: it is the size of the diet-composition association in respondents after protocol, era, bloom and depth adjustment.

## Outputs

- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-30-upf-continuous-permanova/permanova_upf_all.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-30-upf-continuous-permanova/model_input.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-30-upf-continuous-permanova/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-30-upf-continuous-permanova/permanova_upf_r2.png
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-30-upf-continuous-permanova/commands.sh
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-30-upf-continuous-permanova/permanova_genus_bray_log2ppm_A_upf_continuous.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-30-upf-continuous-permanova/permanova_genus_bray_log2ppm_B_upf_q4_vs_rest.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-30-upf-continuous-permanova/permanova_genus_bray_log2ppm_C_hei_continuous.csv
