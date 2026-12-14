# Step 30 - UPF as a continuous PERMANOVA term (vegan::adonis2, 999 permutations, seed 20261213, by = margin)

Cohort: primary. Metadata rows 9,127; with UPF % energy 2,455; with HEI total 2,576; with both 2,455; with both, a protocol and a known collection year (the sample set of every model here) **2,455** (protocol V4 1,583, V5 687, mexico-V5 185; UPF Q4 612).

Models (each term adjusted for all others): A `~ upf_pct_energy + ffq_protocol + year_bin + bloom_pct + log10_depth`; B `~ upf_q4 + ...` (Q4 vs Q1-Q3, quartiles within protocol); C `~ hei_total + ...`.

Distance matrices: the four step-20 matrices (rarefied to 1,250 reads; TSV exports of step 22) and Bray-Curtis on log2(ppm + 1) of the step-26 genus table (step-23 feature set: genera with prevalence >= 10% + other).

## Diet term: marginal R2 and p

| metric | A: upf_pct_energy R2 (p) | B: upf_q4 R2 (p) | C: hei_total R2 (p) | whole model A R2 (p) |
|---|---|---|---|---|
| unweighted_unifrac | 0.253% (0.001) | 0.194% (0.001) | 0.314% (0.001) | 4.08% (0.001) |
| weighted_unifrac | 0.134% (0.011) | 0.076% (0.077) | 0.270% (0.002) | 10.03% (0.001) |
| bray_curtis | 0.182% (0.001) | 0.145% (0.001) | 0.214% (0.001) | 3.17% (0.001) |
| jaccard | 0.164% (0.001) | 0.121% (0.001) | 0.189% (0.001) | 2.16% (0.001) |
| genus_bray_log2ppm | 0.462% (0.001) | 0.337% (0.001) | 0.555% (0.001) | 8.94% (0.001) |

## Model A_upf_continuous: all marginal terms

| metric | term | df | R2 | F | p |
|---|---|---|---|---|---|
| unweighted_unifrac | upf_pct_energy | 1 | 0.253% | 6.43 | 0.001 |
| unweighted_unifrac | ffq_protocol | 2 | 0.323% | 4.11 | 0.001 |
| unweighted_unifrac | year_bin | 9 | 1.047% | 2.96 | 0.001 |
| unweighted_unifrac | bloom_pct | 1 | 0.427% | 10.87 | 0.001 |
| unweighted_unifrac | log10_depth | 1 | 0.180% | 4.58 | 0.001 |
| weighted_unifrac | upf_pct_energy | 1 | 0.134% | 3.62 | 0.011 |
| weighted_unifrac | ffq_protocol | 2 | 1.847% | 25.05 | 0.001 |
| weighted_unifrac | year_bin | 9 | 1.650% | 4.97 | 0.001 |
| weighted_unifrac | bloom_pct | 1 | 0.598% | 16.21 | 0.001 |
| weighted_unifrac | log10_depth | 1 | 0.140% | 3.81 | 0.007 |
| bray_curtis | upf_pct_energy | 1 | 0.182% | 4.59 | 0.001 |
| bray_curtis | ffq_protocol | 2 | 0.490% | 6.18 | 0.001 |
| bray_curtis | year_bin | 9 | 0.719% | 2.01 | 0.001 |
| bray_curtis | bloom_pct | 1 | 0.303% | 7.64 | 0.001 |
| bray_curtis | log10_depth | 1 | 0.105% | 2.64 | 0.001 |
| jaccard | upf_pct_energy | 1 | 0.164% | 4.10 | 0.001 |
| jaccard | ffq_protocol | 2 | 0.259% | 3.24 | 0.001 |
| jaccard | year_bin | 9 | 0.638% | 1.77 | 0.001 |
| jaccard | bloom_pct | 1 | 0.197% | 4.91 | 0.001 |
| jaccard | log10_depth | 1 | 0.094% | 2.35 | 0.001 |
| genus_bray_log2ppm | upf_pct_energy | 1 | 0.462% | 12.37 | 0.001 |
| genus_bray_log2ppm | ffq_protocol | 2 | 0.469% | 6.28 | 0.001 |
| genus_bray_log2ppm | year_bin | 9 | 1.409% | 4.19 | 0.001 |
| genus_bray_log2ppm | bloom_pct | 1 | 0.718% | 19.24 | 0.001 |
| genus_bray_log2ppm | log10_depth | 1 | 1.946% | 52.14 | 0.001 |

## Model B_upf_q4_vs_rest: all marginal terms

| metric | term | df | R2 | F | p |
|---|---|---|---|---|---|
| unweighted_unifrac | upf_q4 | 1 | 0.194% | 4.92 | 0.001 |
| unweighted_unifrac | ffq_protocol | 2 | 0.330% | 4.19 | 0.001 |
| unweighted_unifrac | year_bin | 9 | 1.045% | 2.95 | 0.001 |
| unweighted_unifrac | bloom_pct | 1 | 0.428% | 10.87 | 0.001 |
| unweighted_unifrac | log10_depth | 1 | 0.178% | 4.51 | 0.001 |
| weighted_unifrac | upf_q4 | 1 | 0.076% | 2.06 | 0.077 |
| weighted_unifrac | ffq_protocol | 2 | 1.854% | 25.13 | 0.001 |
| weighted_unifrac | year_bin | 9 | 1.657% | 4.99 | 0.001 |
| weighted_unifrac | bloom_pct | 1 | 0.597% | 16.17 | 0.001 |
| weighted_unifrac | log10_depth | 1 | 0.141% | 3.82 | 0.007 |
| bray_curtis | upf_q4 | 1 | 0.145% | 3.65 | 0.001 |
| bray_curtis | ffq_protocol | 2 | 0.491% | 6.19 | 0.001 |
| bray_curtis | year_bin | 9 | 0.718% | 2.01 | 0.001 |
| bray_curtis | bloom_pct | 1 | 0.304% | 7.66 | 0.001 |
| bray_curtis | log10_depth | 1 | 0.104% | 2.62 | 0.001 |
| jaccard | upf_q4 | 1 | 0.121% | 3.02 | 0.001 |
| jaccard | ffq_protocol | 2 | 0.262% | 3.27 | 0.001 |
| jaccard | year_bin | 9 | 0.638% | 1.77 | 0.001 |
| jaccard | bloom_pct | 1 | 0.197% | 4.91 | 0.001 |
| jaccard | log10_depth | 1 | 0.094% | 2.33 | 0.001 |
| genus_bray_log2ppm | upf_q4 | 1 | 0.337% | 9.02 | 0.001 |
| genus_bray_log2ppm | ffq_protocol | 2 | 0.483% | 6.46 | 0.001 |
| genus_bray_log2ppm | year_bin | 9 | 1.407% | 4.18 | 0.001 |
| genus_bray_log2ppm | bloom_pct | 1 | 0.718% | 19.22 | 0.001 |
| genus_bray_log2ppm | log10_depth | 1 | 1.939% | 51.88 | 0.001 |

## Model C_hei_continuous: all marginal terms

| metric | term | df | R2 | F | p |
|---|---|---|---|---|---|
| unweighted_unifrac | hei_total | 1 | 0.314% | 8.00 | 0.001 |
| unweighted_unifrac | ffq_protocol | 2 | 0.352% | 4.48 | 0.001 |
| unweighted_unifrac | year_bin | 9 | 1.043% | 2.95 | 0.001 |
| unweighted_unifrac | bloom_pct | 1 | 0.426% | 10.84 | 0.001 |
| unweighted_unifrac | log10_depth | 1 | 0.178% | 4.53 | 0.001 |
| weighted_unifrac | hei_total | 1 | 0.270% | 7.32 | 0.002 |
| weighted_unifrac | ffq_protocol | 2 | 1.934% | 26.27 | 0.001 |
| weighted_unifrac | year_bin | 9 | 1.652% | 4.99 | 0.001 |
| weighted_unifrac | bloom_pct | 1 | 0.593% | 16.11 | 0.001 |
| weighted_unifrac | log10_depth | 1 | 0.141% | 3.82 | 0.007 |
| bray_curtis | hei_total | 1 | 0.214% | 5.40 | 0.001 |
| bray_curtis | ffq_protocol | 2 | 0.515% | 6.49 | 0.001 |
| bray_curtis | year_bin | 9 | 0.712% | 1.99 | 0.001 |
| bray_curtis | bloom_pct | 1 | 0.300% | 7.56 | 0.001 |
| bray_curtis | log10_depth | 1 | 0.104% | 2.62 | 0.001 |
| jaccard | hei_total | 1 | 0.189% | 4.72 | 0.001 |
| jaccard | ffq_protocol | 2 | 0.273% | 3.40 | 0.001 |
| jaccard | year_bin | 9 | 0.635% | 1.76 | 0.001 |
| jaccard | bloom_pct | 1 | 0.195% | 4.88 | 0.001 |
| jaccard | log10_depth | 1 | 0.094% | 2.34 | 0.001 |
| genus_bray_log2ppm | hei_total | 1 | 0.555% | 14.90 | 0.001 |
| genus_bray_log2ppm | ffq_protocol | 2 | 0.518% | 6.95 | 0.001 |
| genus_bray_log2ppm | year_bin | 9 | 1.397% | 4.16 | 0.001 |
| genus_bray_log2ppm | bloom_pct | 1 | 0.715% | 19.19 | 0.001 |
| genus_bray_log2ppm | log10_depth | 1 | 1.939% | 52.02 | 0.001 |

## Whole models

| metric | model | df | R2 | F | p |
|---|---|---|---|---|---|
| unweighted_unifrac | A_upf_continuous | 14 | 4.08% | 7.41 | 0.001 |
| unweighted_unifrac | B_upf_q4_vs_rest | 14 | 4.02% | 7.30 | 0.001 |
| unweighted_unifrac | C_hei_continuous | 14 | 4.14% | 7.53 | 0.001 |
| weighted_unifrac | A_upf_continuous | 14 | 10.03% | 19.42 | 0.001 |
| weighted_unifrac | B_upf_q4_vs_rest | 14 | 9.97% | 19.30 | 0.001 |
| weighted_unifrac | C_hei_continuous | 14 | 10.16% | 19.71 | 0.001 |
| bray_curtis | A_upf_continuous | 14 | 3.17% | 5.71 | 0.001 |
| bray_curtis | B_upf_q4_vs_rest | 14 | 3.13% | 5.64 | 0.001 |
| bray_curtis | C_hei_continuous | 14 | 3.20% | 5.77 | 0.001 |
| jaccard | A_upf_continuous | 14 | 2.16% | 3.85 | 0.001 |
| jaccard | B_upf_q4_vs_rest | 14 | 2.12% | 3.77 | 0.001 |
| jaccard | C_hei_continuous | 14 | 2.19% | 3.90 | 0.001 |
| genus_bray_log2ppm | A_upf_continuous | 14 | 8.94% | 17.12 | 0.001 |
| genus_bray_log2ppm | B_upf_q4_vs_rest | 14 | 8.82% | 16.86 | 0.001 |
| genus_bray_log2ppm | C_hei_continuous | 14 | 9.04% | 17.32 | 0.001 |

R2 is the share of the distance variation attributable to the term after the other terms (marginal). The diet terms are compared with the technical covariates in the same model (figure). Nothing here is causal: it is the size of the diet-composition association in respondents after protocol, era, bloom and depth adjustment.

## Outputs

- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-30-upf-continuous-permanova/permanova_upf_all.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-30-upf-continuous-permanova/model_input.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-30-upf-continuous-permanova/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-30-upf-continuous-permanova/permanova_upf_r2.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-30-upf-continuous-permanova/commands.sh
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-30-upf-continuous-permanova/permanova_unweighted_unifrac_A_upf_continuous.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-30-upf-continuous-permanova/permanova_unweighted_unifrac_B_upf_q4_vs_rest.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-30-upf-continuous-permanova/permanova_unweighted_unifrac_C_hei_continuous.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-30-upf-continuous-permanova/permanova_weighted_unifrac_A_upf_continuous.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-30-upf-continuous-permanova/permanova_weighted_unifrac_B_upf_q4_vs_rest.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-30-upf-continuous-permanova/permanova_weighted_unifrac_C_hei_continuous.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-30-upf-continuous-permanova/permanova_bray_curtis_A_upf_continuous.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-30-upf-continuous-permanova/permanova_bray_curtis_B_upf_q4_vs_rest.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-30-upf-continuous-permanova/permanova_bray_curtis_C_hei_continuous.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-30-upf-continuous-permanova/permanova_jaccard_A_upf_continuous.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-30-upf-continuous-permanova/permanova_jaccard_B_upf_q4_vs_rest.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-30-upf-continuous-permanova/permanova_jaccard_C_hei_continuous.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-30-upf-continuous-permanova/permanova_genus_bray_log2ppm_A_upf_continuous.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-30-upf-continuous-permanova/permanova_genus_bray_log2ppm_B_upf_q4_vs_rest.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-30-upf-continuous-permanova/permanova_genus_bray_log2ppm_C_hei_continuous.csv
