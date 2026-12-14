# Step 33 - enterosignatures (NMF, k = 5) on the genus relative abundances, noabx-all cohort

Samples 15,478; genera 268 (step-23 feature set; the pooled `other` - mean 6.3% of genus-level reads - is left out). sklearn NMF, init nndsvd, coordinate descent, Frobenius loss, max_iter 2000, seed 20261211; converged in 539 iterations; reconstruction error 19.6040, explained 80.5% of the squared abundance; per-sample cosine fit median 0.926 (p10 0.608). k = 5 follows Frioux et al. 2023; the error curve for k = 2..8 is in `nmf_fit_by_k.csv` (k=2 63.9%, k=3 71.4%, k=4 77.0%, k=5 80.5%, k=6 82.4%, k=7 84.2%, k=8 85.6%).

## The five signatures

| signature | published match | top genera (loading) | median weight | dominant in | mean cosine fit of its dominant samples |
|---|---|---|---|---|---|
| ES-Phocaeicola_A | ES-Bact | Phocaeicola_A (0.72), Parabacteroides_B (0.03), Alistipes_A (0.03), Lachnospira (0.02), Roseburia_A (0.01), Paraprevotella (0.01) | 0.176 | 2,295 (14.8%) | 0.928 |
| ES-Prevotella | ES-Prev | Prevotella (0.72), Alloprevotella (0.02), Dialister (0.02), Parabacteroides_B (0.01), Paraprevotella (0.01), Vescimonas (0.01) | 0.005 | 1,544 (10.0%) | 0.927 |
| ES-Bacteroides_H | ES-Bact | Bacteroides_H (0.58), Alistipes_A (0.06), Parabacteroides_B (0.05), Blautia_A (0.02), Gemmiger_A (0.01), Barnesiella_B (0.01) | 0.210 | 3,272 (21.1%) | 0.895 |
| ES-Faecalibacterium | ES-Firm | Faecalibacterium (0.23), Agathobacter (0.08), Blautia_A (0.05), Gemmiger_A (0.04), Bifidobacterium (0.03), Lachnospira (0.03) | 0.356 | 7,536 (48.7%) | 0.799 |
| ES-Akkermansia | - | Akkermansia (0.43), Alistipes_A (0.05), Vescimonas (0.03), Parabacteroides_B (0.02), Faecousia (0.02), Gemmiger_A (0.02) | 0.020 | 831 (5.4%) | 0.826 |

Signatures are named by their top genus and matched to the published five (ES-Bact, ES-Firm, ES-Prev, ES-Bifi, ES-Esch) by marker genera; an unmatched signature is an AGP-specific one. No ES-Esch: g__Escherichia is in the feature set but after the step-16 removal of the Escherichia bloom ASV it averages 0.47% of genus-level reads (rank 36 of 268); its largest loading is 0.009 on ES-Akkermansia. Greengenes2 splits the former Bacteroides into Phocaeicola_A and Bacteroides_H, so ES-Bact can split in two.

## Diet (pooled respondents, protocol as covariate in the adjusted model; n = 3,566 max)

| exposure | signature | n | Spearman rho (p, q) | adjusted slope per 10 units (95% CI), p, q |
|---|---|---|---|---|
| UPF % energy | ES-Phocaeicola_A | 3,566 | +0.017 (0.3, 0.3) | -0.0010 (-0.0049 to +0.0029), p = 0.62, q = 0.76 |
| UPF % energy | ES-Prevotella | 3,566 | -0.021 (0.21, 0.26) | -0.0026 (-0.0076 to +0.0023), p = 0.29, q = 0.49 |
| UPF % energy | ES-Bacteroides_H | 3,566 | +0.073 (1.3e-05, 2.2e-05) | +0.0077 (+0.0032 to +0.0123), p = 0.00078, q = 0.0039 |
| UPF % energy | ES-Faecalibacterium | 3,566 | -0.097 (5.7e-09, 2.9e-08) | -0.0046 (-0.0101 to +0.0009), p = 0.1, q = 0.25 |
| UPF % energy | ES-Akkermansia | 3,566 | -0.076 (5.9e-06, 1.5e-05) | +0.0005 (-0.0027 to +0.0037), p = 0.76, q = 0.76 |
| UPF % food weight | ES-Phocaeicola_A | 3,566 | -0.012 (0.46, 0.56) | - |
| UPF % food weight | ES-Prevotella | 3,566 | +0.010 (0.56, 0.56) | - |
| UPF % food weight | ES-Bacteroides_H | 3,566 | +0.038 (0.025, 0.041) | - |
| UPF % food weight | ES-Faecalibacterium | 3,566 | -0.085 (4e-07, 9.9e-07) | - |
| UPF % food weight | ES-Akkermansia | 3,566 | -0.098 (4.5e-09, 2.3e-08) | - |
| UPF % food weight, no beverages | ES-Phocaeicola_A | 3,565 | -0.005 (0.76, 0.76) | - |
| UPF % food weight, no beverages | ES-Prevotella | 3,565 | +0.010 (0.55, 0.69) | - |
| UPF % food weight, no beverages | ES-Bacteroides_H | 3,565 | +0.034 (0.041, 0.069) | - |
| UPF % food weight, no beverages | ES-Faecalibacterium | 3,565 | -0.072 (1.6e-05, 4.1e-05) | - |
| UPF % food weight, no beverages | ES-Akkermansia | 3,565 | -0.092 (4.3e-08, 2.2e-07) | - |
| HEI-2010 total | ES-Phocaeicola_A | 3,566 | -0.004 (0.79, 0.92) | -0.0077 (-0.0127 to -0.0027), p = 0.0025, q = 0.0042 |
| HEI-2010 total | ES-Prevotella | 3,566 | +0.002 (0.92, 0.92) | +0.0055 (-0.0007 to +0.0117), p = 0.084, q = 0.1 |
| HEI-2010 total | ES-Bacteroides_H | 3,566 | -0.034 (0.042, 0.07) | -0.0100 (-0.0155 to -0.0044), p = 0.00042, q = 0.001 |
| HEI-2010 total | ES-Faecalibacterium | 3,566 | +0.041 (0.013, 0.033) | +0.0144 (+0.0076 to +0.0213), p = 3.8e-05, q = 0.00019 |
| HEI-2010 total | ES-Akkermansia | 3,566 | +0.066 (8.2e-05, 0.00041) | -0.0023 (-0.0062 to +0.0016), p = 0.25, q = 0.25 |

Read the pooled Spearman against the adjusted slope and the within-protocol table below: a pooled correlation that is not matched by a within-protocol correlation or by the adjusted slope is the instrument effect (UPF medians differ between the VioScreen protocols, step 14.2; the protocols also differ in era and composition, step 22), not a diet-signature association.

## Diet, Spearman within protocol

| exposure | signature | V4 rho (p) | V5 rho (p) | mexico-V5 rho (p) |
|---|---|---|---|---|
| UPF % energy | ES-Phocaeicola_A | -0.030 (0.16) | +0.017 (0.58) | +0.091 (0.12) |
| UPF % energy | ES-Prevotella | -0.028 (0.19) | -0.060 (0.057) | +0.003 (0.96) |
| UPF % energy | ES-Bacteroides_H | +0.037 (0.083) | +0.056 (0.075) | -0.068 (0.24) |
| UPF % energy | ES-Faecalibacterium | -0.038 (0.074) | -0.013 (0.68) | -0.001 (0.98) |
| UPF % energy | ES-Akkermansia | -0.017 (0.43) | -0.037 (0.24) | -0.167 (0.0037) |
| UPF % food weight | ES-Phocaeicola_A | -0.036 (0.091) | -0.004 (0.91) | +0.065 (0.26) |
| UPF % food weight | ES-Prevotella | -0.025 (0.23) | -0.029 (0.35) | +0.054 (0.35) |
| UPF % food weight | ES-Bacteroides_H | +0.009 (0.66) | +0.054 (0.083) | -0.099 (0.087) |
| UPF % food weight | ES-Faecalibacterium | -0.029 (0.16) | -0.019 (0.55) | -0.054 (0.35) |
| UPF % food weight | ES-Akkermansia | -0.041 (0.053) | -0.008 (0.8) | -0.142 (0.014) |
| UPF % food weight, no beverages | ES-Phocaeicola_A | -0.023 (0.27) | +0.009 (0.76) | +0.130 (0.024) |
| UPF % food weight, no beverages | ES-Prevotella | -0.013 (0.54) | -0.031 (0.33) | -0.016 (0.79) |
| UPF % food weight, no beverages | ES-Bacteroides_H | +0.026 (0.21) | +0.016 (0.6) | -0.022 (0.71) |
| UPF % food weight, no beverages | ES-Faecalibacterium | -0.044 (0.036) | +0.004 (0.91) | -0.017 (0.77) |
| UPF % food weight, no beverages | ES-Akkermansia | -0.035 (0.095) | -0.031 (0.32) | -0.201 (0.00045) |
| HEI-2010 total | ES-Phocaeicola_A | -0.086 (4.2e-05) | +0.010 (0.75) | +0.113 (0.051) |
| HEI-2010 total | ES-Prevotella | +0.031 (0.14) | +0.060 (0.054) | -0.122 (0.034) |
| HEI-2010 total | ES-Bacteroides_H | -0.073 (0.00052) | -0.063 (0.043) | +0.148 (0.01) |
| HEI-2010 total | ES-Faecalibacterium | +0.087 (3.7e-05) | +0.028 (0.37) | +0.131 (0.024) |
| HEI-2010 total | ES-Akkermansia | +0.030 (0.16) | +0.016 (0.62) | +0.279 (9.2e-07) |

## DMM components (step 25 assignments)

### DMM K = 4 (n = 15,478)

| signature | Kruskal-Wallis H | p | epsilon2 | highest component | median MT1 | median MT2 | median MT3 | median MT4 |
|---|---|---|---|---|---|---|---|---|
| ES-Phocaeicola_A | 2630.6 | 0 | 0.170 | MT2 | 0.168 | 0.259 | 0.123 | 0.066 |
| ES-Prevotella | 5017.2 | 0 | 0.324 | MT4 | 0.007 | 0.001 | 0.003 | 0.494 |
| ES-Bacteroides_H | 2814.6 | 0 | 0.182 | MT2 | 0.205 | 0.274 | 0.220 | 0.051 |
| ES-Faecalibacterium | 961.7 | 3.7e-208 | 0.062 | MT1 | 0.433 | 0.343 | 0.235 | 0.274 |
| ES-Akkermansia | 2393.9 | 0 | 0.155 | MT1 | 0.048 | 0.004 | 0.020 | 0.006 |

### DMM K = 10 (n = 15,478)

| signature | Kruskal-Wallis H | p | epsilon2 | highest component | median MT1 | median MT2 | median MT3 | median MT4 | median MT5 | median MT6 | median MT7 | median MT8 | median MT9 | median MT10 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ES-Phocaeicola_A | 4674.1 | 0 | 0.302 | MT3 | 0.295 | 0.177 | 0.327 | 0.141 | 0.139 | 0.102 | 0.161 | 0.102 | 0.080 | 0.058 |
| ES-Prevotella | 6022.5 | 0 | 0.389 | MT10 | 0.001 | 0.008 | 0.000 | 0.004 | 0.008 | 0.003 | 0.006 | 0.004 | 0.300 | 0.696 |
| ES-Bacteroides_H | 4351.3 | 0 | 0.281 | MT1 | 0.311 | 0.210 | 0.292 | 0.134 | 0.217 | 0.241 | 0.274 | 0.196 | 0.074 | 0.038 |
| ES-Faecalibacterium | 3822.8 | 0 | 0.247 | MT4 | 0.300 | 0.447 | 0.262 | 0.638 | 0.339 | 0.393 | 0.232 | 0.210 | 0.419 | 0.145 |
| ES-Akkermansia | 4883.3 | 0 | 0.315 | MT7 | 0.013 | 0.062 | 0.000 | 0.007 | 0.047 | 0.024 | 0.142 | 0.024 | 0.022 | 0.000 |

Figures: `tumap_signature_weights.png`, `signature_top_genera.png`, `signature_weights_by_dmm.png`.

## Outputs

- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-33-enterosignatures/sample_signature_weights.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-33-enterosignatures/signature_genus_loadings.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-33-enterosignatures/signature_top_genera.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-33-enterosignatures/nmf_fit_by_k.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-33-enterosignatures/signature_vs_diet.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-33-enterosignatures/signature_vs_dmm.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-33-enterosignatures/tumap_signature_weights.png
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-33-enterosignatures/signature_top_genera.png
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-33-enterosignatures/signature_weights_by_dmm.png
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-33-enterosignatures/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-33-enterosignatures/commands.sh
