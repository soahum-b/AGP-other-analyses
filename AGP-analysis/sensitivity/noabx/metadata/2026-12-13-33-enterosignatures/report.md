# Step 33 - enterosignatures (NMF, k = 5) on the genus relative abundances, noabx cohort

Samples 12,238; genera 272 (step-23 feature set; the pooled `other` - mean 5.6% of genus-level reads - is left out). sklearn NMF, init nndsvd, coordinate descent, Frobenius loss, max_iter 2000, seed 20261211; converged in 450 iterations; reconstruction error 17.6326, explained 80.2% of the squared abundance; per-sample cosine fit median 0.926 (p10 0.603). k = 5 follows Frioux et al. 2023; the error curve for k = 2..8 is in `nmf_fit_by_k.csv` (k=2 63.8%, k=3 71.2%, k=4 76.9%, k=5 80.2%, k=6 82.3%, k=7 83.9%, k=8 85.3%).

## The five signatures

| signature | published match | top genera (loading) | median weight | dominant in | mean cosine fit of its dominant samples |
|---|---|---|---|---|---|
| ES-Phocaeicola_A | ES-Bact | Phocaeicola_A (0.72), Alistipes_A (0.03), Parabacteroides_B (0.03), Lachnospira (0.01), Paraprevotella (0.01), Roseburia_A (0.01) | 0.178 | 1,840 (15.0%) | 0.919 |
| ES-Prevotella | ES-Prev | Prevotella (0.71), Alloprevotella (0.02), Dialister (0.02), Parabacteroides_B (0.01), Paraprevotella (0.01), Vescimonas (0.01) | 0.005 | 1,281 (10.5%) | 0.933 |
| ES-Bacteroides_H | ES-Bact | Bacteroides_H (0.58), Alistipes_A (0.05), Parabacteroides_B (0.05), Blautia_A (0.02), Gemmiger_A (0.01), Barnesiella_B (0.01) | 0.205 | 2,562 (20.9%) | 0.886 |
| ES-Faecalibacterium | ES-Firm | Faecalibacterium (0.23), Agathobacter (0.08), Blautia_A (0.05), Gemmiger_A (0.04), Lachnospira (0.02), SFMI01 (0.02) | 0.354 | 5,929 (48.4%) | 0.803 |
| ES-Akkermansia | - | Akkermansia (0.43), Alistipes_A (0.05), Vescimonas (0.03), Parabacteroides_B (0.02), Faecousia (0.02), Gemmiger_A (0.02) | 0.020 | 626 (5.1%) | 0.808 |

Signatures are named by their top genus and matched to the published five (ES-Bact, ES-Firm, ES-Prev, ES-Bifi, ES-Esch) by marker genera; an unmatched signature is an AGP-specific one. No ES-Esch: g__Escherichia is in the feature set but after the step-16 removal of the Escherichia bloom ASV it averages 0.51% of genus-level reads (rank 35 of 272); its largest loading is 0.011 on ES-Akkermansia. Greengenes2 splits the former Bacteroides into Phocaeicola_A and Bacteroides_H, so ES-Bact can split in two.

## Diet (pooled respondents, protocol as covariate in the adjusted model; n = 3,338 max)

| exposure | signature | n | Spearman rho (p, q) | adjusted slope per 10 units (95% CI), p, q |
|---|---|---|---|---|
| UPF % energy | ES-Phocaeicola_A | 3,338 | +0.023 (0.19, 0.23) | -0.0003 (-0.0044 to +0.0038), p = 0.88, q = 0.9 |
| UPF % energy | ES-Prevotella | 3,338 | -0.012 (0.47, 0.47) | -0.0016 (-0.0068 to +0.0036), p = 0.55, q = 0.9 |
| UPF % energy | ES-Bacteroides_H | 3,338 | +0.063 (0.00029, 0.00048) | +0.0061 (+0.0015 to +0.0107), p = 0.0093, q = 0.047 |
| UPF % energy | ES-Faecalibacterium | 3,338 | -0.097 (2.3e-08, 1.1e-07) | -0.0044 (-0.0100 to +0.0013), p = 0.13, q = 0.32 |
| UPF % energy | ES-Akkermansia | 3,338 | -0.077 (7.5e-06, 1.9e-05) | +0.0002 (-0.0031 to +0.0035), p = 0.9, q = 0.9 |
| UPF % food weight | ES-Phocaeicola_A | 3,338 | -0.004 (0.83, 0.83) | - |
| UPF % food weight | ES-Prevotella | 3,338 | +0.015 (0.39, 0.49) | - |
| UPF % food weight | ES-Bacteroides_H | 3,338 | +0.027 (0.12, 0.2) | - |
| UPF % food weight | ES-Faecalibacterium | 3,338 | -0.088 (3.4e-07, 8.6e-07) | - |
| UPF % food weight | ES-Akkermansia | 3,338 | -0.104 (2.1e-09, 1e-08) | - |
| UPF % food weight, no beverages | ES-Phocaeicola_A | 3,337 | +0.004 (0.84, 0.84) | - |
| UPF % food weight, no beverages | ES-Prevotella | 3,337 | +0.013 (0.44, 0.55) | - |
| UPF % food weight, no beverages | ES-Bacteroides_H | 3,337 | +0.028 (0.11, 0.18) | - |
| UPF % food weight, no beverages | ES-Faecalibacterium | 3,337 | -0.075 (1.6e-05, 4e-05) | - |
| UPF % food weight, no beverages | ES-Akkermansia | 3,337 | -0.094 (5.5e-08, 2.7e-07) | - |
| HEI-2010 total | ES-Phocaeicola_A | 3,338 | -0.001 (0.96, 0.96) | -0.0077 (-0.0129 to -0.0025), p = 0.0036, q = 0.006 |
| HEI-2010 total | ES-Prevotella | 3,338 | -0.009 (0.59, 0.74) | +0.0042 (-0.0023 to +0.0108), p = 0.21, q = 0.25 |
| HEI-2010 total | ES-Bacteroides_H | 3,338 | -0.031 (0.073, 0.12) | -0.0086 (-0.0142 to -0.0030), p = 0.0027, q = 0.006 |
| HEI-2010 total | ES-Faecalibacterium | 3,338 | +0.043 (0.012, 0.031) | +0.0145 (+0.0075 to +0.0215), p = 5.5e-05, q = 0.00028 |
| HEI-2010 total | ES-Akkermansia | 3,338 | +0.071 (3.7e-05, 0.00018) | -0.0024 (-0.0065 to +0.0017), p = 0.25, q = 0.25 |

Read the pooled Spearman against the adjusted slope and the within-protocol table below: a pooled correlation that is not matched by a within-protocol correlation or by the adjusted slope is the instrument effect (UPF medians differ between the VioScreen protocols, step 14.2; the protocols also differ in era and composition, step 22), not a diet-signature association.

## Diet, Spearman within protocol

| exposure | signature | V4 rho (p) | V5 rho (p) | mexico-V5 rho (p) |
|---|---|---|---|---|
| UPF % energy | ES-Phocaeicola_A | -0.027 (0.22) | +0.021 (0.51) | +0.101 (0.084) |
| UPF % energy | ES-Prevotella | -0.013 (0.56) | -0.064 (0.047) | +0.017 (0.77) |
| UPF % energy | ES-Bacteroides_H | +0.018 (0.42) | +0.058 (0.071) | -0.077 (0.18) |
| UPF % energy | ES-Faecalibacterium | -0.034 (0.12) | -0.016 (0.61) | -0.020 (0.73) |
| UPF % energy | ES-Akkermansia | -0.016 (0.46) | -0.033 (0.31) | -0.146 (0.012) |
| UPF % food weight | ES-Phocaeicola_A | -0.031 (0.16) | +0.002 (0.95) | +0.083 (0.15) |
| UPF % food weight | ES-Prevotella | -0.012 (0.6) | -0.034 (0.29) | +0.053 (0.36) |
| UPF % food weight | ES-Bacteroides_H | -0.016 (0.47) | +0.055 (0.084) | -0.087 (0.14) |
| UPF % food weight | ES-Faecalibacterium | -0.024 (0.28) | -0.031 (0.33) | -0.072 (0.21) |
| UPF % food weight | ES-Akkermansia | -0.046 (0.037) | -0.011 (0.73) | -0.134 (0.021) |
| UPF % food weight, no beverages | ES-Phocaeicola_A | -0.022 (0.31) | +0.016 (0.61) | +0.154 (0.0079) |
| UPF % food weight, no beverages | ES-Prevotella | -0.001 (0.97) | -0.030 (0.35) | -0.014 (0.81) |
| UPF % food weight, no beverages | ES-Bacteroides_H | +0.009 (0.67) | +0.011 (0.73) | -0.009 (0.87) |
| UPF % food weight, no beverages | ES-Faecalibacterium | -0.041 (0.062) | -0.001 (0.96) | -0.040 (0.5) |
| UPF % food weight, no beverages | ES-Akkermansia | -0.041 (0.06) | -0.027 (0.4) | -0.190 (0.001) |
| HEI-2010 total | ES-Phocaeicola_A | -0.084 (0.00014) | -0.000 (1) | +0.111 (0.057) |
| HEI-2010 total | ES-Prevotella | +0.018 (0.42) | +0.057 (0.076) | -0.123 (0.035) |
| HEI-2010 total | ES-Bacteroides_H | -0.075 (0.00062) | -0.057 (0.074) | +0.148 (0.011) |
| HEI-2010 total | ES-Faecalibacterium | +0.089 (5.3e-05) | +0.041 (0.2) | +0.131 (0.024) |
| HEI-2010 total | ES-Akkermansia | +0.038 (0.085) | +0.008 (0.81) | +0.273 (1.7e-06) |

## DMM components (step 25 assignments)

### DMM K = 4 (n = 12,238)

| signature | Kruskal-Wallis H | p | epsilon2 | highest component | median MT1 | median MT2 | median MT3 | median MT4 |
|---|---|---|---|---|---|---|---|---|
| ES-Phocaeicola_A | 2053.6 | 0 | 0.168 | MT2 | 0.169 | 0.257 | 0.137 | 0.065 |
| ES-Prevotella | 3969.7 | 0 | 0.324 | MT4 | 0.006 | 0.001 | 0.004 | 0.512 |
| ES-Bacteroides_H | 2351.4 | 0 | 0.192 | MT2 | 0.198 | 0.274 | 0.240 | 0.051 |
| ES-Faecalibacterium | 988.2 | 6.4e-214 | 0.081 | MT1 | 0.442 | 0.343 | 0.207 | 0.269 |
| ES-Akkermansia | 1787.7 | 0 | 0.146 | MT1 | 0.044 | 0.004 | 0.019 | 0.007 |

### DMM K = 10 (n = 12,238)

| signature | Kruskal-Wallis H | p | epsilon2 | highest component | median MT1 | median MT2 | median MT3 | median MT4 | median MT5 | median MT6 | median MT7 | median MT8 | median MT9 | median MT10 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ES-Phocaeicola_A | 3631.4 | 0 | 0.296 | MT2 | 0.301 | 0.330 | 0.172 | 0.145 | 0.139 | 0.166 | 0.123 | 0.125 | 0.078 | 0.058 |
| ES-Prevotella | 4821.2 | 0 | 0.394 | MT10 | 0.001 | 0.000 | 0.007 | 0.004 | 0.009 | 0.006 | 0.002 | 0.005 | 0.340 | 0.699 |
| ES-Bacteroides_H | 3673.6 | 0 | 0.300 | MT1 | 0.312 | 0.300 | 0.179 | 0.136 | 0.218 | 0.275 | 0.273 | 0.214 | 0.068 | 0.039 |
| ES-Faecalibacterium | 3294.7 | 0 | 0.269 | MT4 | 0.293 | 0.257 | 0.491 | 0.636 | 0.329 | 0.251 | 0.357 | 0.180 | 0.398 | 0.144 |
| ES-Akkermansia | 3774.7 | 0 | 0.308 | MT6 | 0.016 | 0.000 | 0.052 | 0.005 | 0.050 | 0.126 | 0.026 | 0.021 | 0.019 | 0.000 |

Figures: `tumap_signature_weights.png`, `signature_top_genera.png`, `signature_weights_by_dmm.png`.

## Outputs

- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-33-enterosignatures/sample_signature_weights.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-33-enterosignatures/signature_genus_loadings.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-33-enterosignatures/signature_top_genera.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-33-enterosignatures/nmf_fit_by_k.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-33-enterosignatures/signature_vs_diet.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-33-enterosignatures/signature_vs_dmm.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-33-enterosignatures/tumap_signature_weights.png
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-33-enterosignatures/signature_top_genera.png
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-33-enterosignatures/signature_weights_by_dmm.png
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-33-enterosignatures/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-33-enterosignatures/commands.sh
