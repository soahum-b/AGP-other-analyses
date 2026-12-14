# Step 30 - UPF as a continuous PERMANOVA term (vegan::adonis2, 999 permutations, seed 20261213, by = margin)

Cohort: noabx. Metadata rows 12,238; with UPF % energy 3,340; with HEI total 3,484; with both 3,340; with both, a protocol and a known collection year (the sample set of every model here) **3,338** (protocol V4 2,066, V5 975, mexico-V5 297; UPF Q4 827).

Models (each term adjusted for all others): A `~ upf_pct_energy + ffq_protocol + year_bin + bloom_pct + log10_depth`; B `~ upf_q4 + ...` (Q4 vs Q1-Q3, quartiles within protocol); C `~ hei_total + ...`.

Distance matrices: steps 19/20/22 are not run in this sensitivity branch, so the four rarefied-table matrices are not available; only Bray-Curtis on log2(ppm + 1) of the step-26 genus table (step-23 feature set: genera with prevalence >= 10% + other).

## Diet term: marginal R2 and p

| metric | A: upf_pct_energy R2 (p) | B: upf_q4 R2 (p) | C: hei_total R2 (p) | whole model A R2 (p) |
|---|---|---|---|---|
| genus_bray_log2ppm | 0.522% (0.001) | 0.391% (0.001) | 0.596% (0.001) | 8.70% (0.001) |

## Model A_upf_continuous: all marginal terms

| metric | term | df | R2 | F | p |
|---|---|---|---|---|---|
| genus_bray_log2ppm | upf_pct_energy | 1 | 0.522% | 18.98 | 0.001 |
| genus_bray_log2ppm | ffq_protocol | 2 | 0.492% | 8.95 | 0.001 |
| genus_bray_log2ppm | year_bin | 9 | 1.270% | 5.13 | 0.001 |
| genus_bray_log2ppm | bloom_pct | 1 | 0.618% | 22.48 | 0.001 |
| genus_bray_log2ppm | log10_depth | 1 | 1.728% | 62.90 | 0.001 |

## Model B_upf_q4_vs_rest: all marginal terms

| metric | term | df | R2 | F | p |
|---|---|---|---|---|---|
| genus_bray_log2ppm | upf_q4 | 1 | 0.391% | 14.20 | 0.001 |
| genus_bray_log2ppm | ffq_protocol | 2 | 0.503% | 9.14 | 0.001 |
| genus_bray_log2ppm | year_bin | 9 | 1.274% | 5.14 | 0.001 |
| genus_bray_log2ppm | bloom_pct | 1 | 0.617% | 22.42 | 0.001 |
| genus_bray_log2ppm | log10_depth | 1 | 1.722% | 62.57 | 0.001 |

## Model C_hei_continuous: all marginal terms

| metric | term | df | R2 | F | p |
|---|---|---|---|---|---|
| genus_bray_log2ppm | hei_total | 1 | 0.596% | 21.70 | 0.001 |
| genus_bray_log2ppm | ffq_protocol | 2 | 0.556% | 10.12 | 0.001 |
| genus_bray_log2ppm | year_bin | 9 | 1.258% | 5.09 | 0.001 |
| genus_bray_log2ppm | bloom_pct | 1 | 0.614% | 22.36 | 0.001 |
| genus_bray_log2ppm | log10_depth | 1 | 1.731% | 63.04 | 0.001 |

## Whole models

| metric | model | df | R2 | F | p |
|---|---|---|---|---|---|
| genus_bray_log2ppm | A_upf_continuous | 14 | 8.70% | 22.62 | 0.001 |
| genus_bray_log2ppm | B_upf_q4_vs_rest | 14 | 8.57% | 22.25 | 0.001 |
| genus_bray_log2ppm | C_hei_continuous | 14 | 8.78% | 22.83 | 0.001 |

R2 is the share of the distance variation attributable to the term after the other terms (marginal). The diet terms are compared with the technical covariates in the same model (figure). Nothing here is causal: it is the size of the diet-composition association in respondents after protocol, era, bloom and depth adjustment.

## Outputs

- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-30-upf-continuous-permanova/permanova_upf_all.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-30-upf-continuous-permanova/model_input.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-30-upf-continuous-permanova/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-30-upf-continuous-permanova/permanova_upf_r2.png
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-30-upf-continuous-permanova/commands.sh
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-30-upf-continuous-permanova/permanova_genus_bray_log2ppm_A_upf_continuous.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-30-upf-continuous-permanova/permanova_genus_bray_log2ppm_B_upf_q4_vs_rest.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-30-upf-continuous-permanova/permanova_genus_bray_log2ppm_C_hei_continuous.csv
