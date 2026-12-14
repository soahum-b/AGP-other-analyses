# Step 33 - enterosignatures (NMF, k = 5) on the genus relative abundances, primary cohort

Samples 9,127; genera 276 (step-23 feature set; the pooled `other` - mean 5.4% of genus-level reads - is left out). sklearn NMF, init nndsvd, coordinate descent, Frobenius loss, max_iter 2000, seed 20261211; converged in 401 iterations; reconstruction error 15.0588, explained 80.0% of the squared abundance; per-sample cosine fit median 0.926 (p10 0.615). k = 5 follows Frioux et al. 2023; the error curve for k = 2..8 is in `nmf_fit_by_k.csv` (k=2 63.7%, k=3 70.8%, k=4 76.6%, k=5 80.0%, k=6 82.3%, k=7 83.9%, k=8 85.4%).

## The five signatures

| signature | published match | top genera (loading) | median weight | dominant in | mean cosine fit of its dominant samples |
|---|---|---|---|---|---|
| ES-Phocaeicola_A | ES-Bact | Phocaeicola_A (0.70), Alistipes_A (0.03), Parabacteroides_B (0.03), Lachnospira (0.02), Paraprevotella (0.01), Roseburia_A (0.01) | 0.179 | 1,377 (15.1%) | 0.915 |
| ES-Prevotella | ES-Prev | Prevotella (0.70), Alloprevotella (0.02), Dialister (0.02), Paraprevotella (0.01), Vescimonas (0.01), Parabacteroides_B (0.01) | 0.005 | 977 (10.7%) | 0.937 |
| ES-Bacteroides_H | ES-Bact | Bacteroides_H (0.57), Alistipes_A (0.06), Parabacteroides_B (0.05), Blautia_A (0.02), Gemmiger_A (0.01), Barnesiella_B (0.01) | 0.203 | 1,853 (20.3%) | 0.883 |
| ES-Faecalibacterium | ES-Firm | Faecalibacterium (0.23), Agathobacter (0.08), Blautia_A (0.05), Gemmiger_A (0.04), SFMI01 (0.03), Lachnospira (0.02) | 0.357 | 4,433 (48.6%) | 0.810 |
| ES-Akkermansia | - | Akkermansia (0.43), Alistipes_A (0.05), Vescimonas (0.03), Parabacteroides_B (0.02), Faecousia (0.02), Gemmiger_A (0.02) | 0.020 | 487 (5.3%) | 0.798 |

Signatures are named by their top genus and matched to the published five (ES-Bact, ES-Firm, ES-Prev, ES-Bifi, ES-Esch) by marker genera; an unmatched signature is an AGP-specific one. No ES-Esch: g__Escherichia is in the feature set but after the step-16 removal of the Escherichia bloom ASV it averages 0.49% of genus-level reads (rank 37 of 276); its largest loading is 0.010 on ES-Akkermansia. Greengenes2 splits the former Bacteroides into Phocaeicola_A and Bacteroides_H, so ES-Bact can split in two.

## Diet (pooled respondents, protocol as covariate in the adjusted model; n = 2,455 max)

| exposure | signature | n | Spearman rho (p, q) | adjusted slope per 10 units (95% CI), p, q |
|---|---|---|---|---|
| UPF % energy | ES-Phocaeicola_A | 2,455 | +0.018 (0.38, 0.48) | -0.0005 (-0.0054 to +0.0044), p = 0.84, q = 0.99 |
| UPF % energy | ES-Prevotella | 2,455 | -0.011 (0.57, 0.57) | -0.0023 (-0.0088 to +0.0043), p = 0.5, q = 0.99 |
| UPF % energy | ES-Bacteroides_H | 2,455 | +0.037 (0.067, 0.11) | +0.0028 (-0.0025 to +0.0082), p = 0.29, q = 0.99 |
| UPF % energy | ES-Faecalibacterium | 2,455 | -0.066 (0.0011, 0.0027) | +0.0000 (-0.0069 to +0.0070), p = 0.99, q = 0.99 |
| UPF % energy | ES-Akkermansia | 2,455 | -0.070 (0.0005, 0.0025) | -0.0001 (-0.0039 to +0.0037), p = 0.95, q = 0.99 |
| UPF % food weight | ES-Phocaeicola_A | 2,455 | -0.012 (0.55, 0.63) | - |
| UPF % food weight | ES-Prevotella | 2,455 | +0.013 (0.52, 0.63) | - |
| UPF % food weight | ES-Bacteroides_H | 2,455 | +0.010 (0.63, 0.63) | - |
| UPF % food weight | ES-Faecalibacterium | 2,455 | -0.062 (0.0021, 0.0053) | - |
| UPF % food weight | ES-Akkermansia | 2,455 | -0.102 (3.7e-07, 1.8e-06) | - |
| UPF % food weight, no beverages | ES-Phocaeicola_A | 2,455 | -0.004 (0.85, 0.85) | - |
| UPF % food weight, no beverages | ES-Prevotella | 2,455 | +0.013 (0.51, 0.84) | - |
| UPF % food weight, no beverages | ES-Bacteroides_H | 2,455 | +0.007 (0.73, 0.85) | - |
| UPF % food weight, no beverages | ES-Faecalibacterium | 2,455 | -0.042 (0.039, 0.099) | - |
| UPF % food weight, no beverages | ES-Akkermansia | 2,455 | -0.099 (1e-06, 5e-06) | - |
| HEI-2010 total | ES-Phocaeicola_A | 2,455 | -0.023 (0.26, 0.32) | -0.0102 (-0.0163 to -0.0041), p = 0.001, q = 0.005 |
| HEI-2010 total | ES-Prevotella | 2,455 | +0.000 (0.99, 0.99) | +0.0086 (+0.0008 to +0.0164), p = 0.031, q = 0.038 |
| HEI-2010 total | ES-Bacteroides_H | 2,455 | -0.045 (0.026, 0.066) | -0.0092 (-0.0159 to -0.0026), p = 0.0065, q = 0.011 |
| HEI-2010 total | ES-Faecalibacterium | 2,455 | +0.032 (0.11, 0.19) | +0.0131 (+0.0044 to +0.0219), p = 0.0032, q = 0.008 |
| HEI-2010 total | ES-Akkermansia | 2,455 | +0.061 (0.0026, 0.013) | -0.0022 (-0.0070 to +0.0025), p = 0.35, q = 0.35 |

Read the pooled Spearman against the adjusted slope and the within-protocol table below: a pooled correlation that is not matched by a within-protocol correlation or by the adjusted slope is the instrument effect (UPF medians differ between the VioScreen protocols, step 14.2; the protocols also differ in era and composition, step 22), not a diet-signature association.

## Diet, Spearman within protocol

| exposure | signature | V4 rho (p) | V5 rho (p) | mexico-V5 rho (p) |
|---|---|---|---|---|
| UPF % energy | ES-Phocaeicola_A | -0.041 (0.11) | +0.044 (0.25) | +0.120 (0.1) |
| UPF % energy | ES-Prevotella | -0.017 (0.49) | -0.055 (0.15) | -0.026 (0.73) |
| UPF % energy | ES-Bacteroides_H | +0.003 (0.91) | +0.038 (0.32) | -0.103 (0.16) |
| UPF % energy | ES-Faecalibacterium | -0.006 (0.82) | -0.002 (0.95) | +0.038 (0.61) |
| UPF % energy | ES-Akkermansia | -0.012 (0.63) | +0.007 (0.86) | -0.228 (0.0018) |
| UPF % food weight | ES-Phocaeicola_A | -0.054 (0.032) | +0.007 (0.86) | +0.126 (0.087) |
| UPF % food weight | ES-Prevotella | -0.013 (0.59) | -0.028 (0.46) | +0.021 (0.78) |
| UPF % food weight | ES-Bacteroides_H | -0.023 (0.37) | +0.025 (0.51) | -0.073 (0.33) |
| UPF % food weight | ES-Faecalibacterium | +0.003 (0.92) | -0.004 (0.91) | -0.075 (0.31) |
| UPF % food weight | ES-Akkermansia | -0.047 (0.061) | -0.005 (0.89) | -0.143 (0.053) |
| UPF % food weight, no beverages | ES-Phocaeicola_A | -0.036 (0.15) | +0.032 (0.4) | +0.189 (0.01) |
| UPF % food weight, no beverages | ES-Prevotella | -0.009 (0.72) | -0.018 (0.64) | -0.052 (0.48) |
| UPF % food weight, no beverages | ES-Bacteroides_H | +0.003 (0.9) | -0.013 (0.73) | -0.050 (0.5) |
| UPF % food weight, no beverages | ES-Faecalibacterium | -0.010 (0.7) | +0.016 (0.68) | +0.013 (0.86) |
| UPF % food weight, no beverages | ES-Akkermansia | -0.047 (0.062) | -0.017 (0.65) | -0.239 (0.001) |
| HEI-2010 total | ES-Phocaeicola_A | -0.099 (7.9e-05) | -0.003 (0.95) | +0.088 (0.23) |
| HEI-2010 total | ES-Prevotella | +0.015 (0.55) | +0.060 (0.12) | -0.073 (0.33) |
| HEI-2010 total | ES-Bacteroides_H | -0.085 (0.00068) | -0.064 (0.093) | +0.110 (0.13) |
| HEI-2010 total | ES-Faecalibacterium | +0.090 (0.00035) | +0.002 (0.96) | +0.111 (0.13) |
| HEI-2010 total | ES-Akkermansia | +0.035 (0.17) | +0.010 (0.79) | +0.273 (0.00017) |

## DMM components (step 25 assignments)

### DMM K = 4 (n = 9,127)

| signature | Kruskal-Wallis H | p | epsilon2 | highest component | median MT1 | median MT2 | median MT3 | median MT4 |
|---|---|---|---|---|---|---|---|---|
| ES-Phocaeicola_A | 1432.8 | 2.2e-310 | 0.157 | MT2 | 0.167 | 0.252 | 0.166 | 0.068 |
| ES-Prevotella | 3089.9 | 0 | 0.338 | MT4 | 0.008 | 0.002 | 0.003 | 0.507 |
| ES-Bacteroides_H | 1797.8 | 0 | 0.197 | MT2 | 0.192 | 0.265 | 0.249 | 0.050 |
| ES-Faecalibacterium | 734.9 | 5.7e-159 | 0.080 | MT1 | 0.442 | 0.368 | 0.215 | 0.266 |
| ES-Akkermansia | 1394.7 | 4.1e-302 | 0.153 | MT1 | 0.049 | 0.006 | 0.015 | 0.006 |

### DMM K = 10 (n = 9,127)

| signature | Kruskal-Wallis H | p | epsilon2 | highest component | median MT1 | median MT2 | median MT3 | median MT4 | median MT5 | median MT6 | median MT7 | median MT8 | median MT9 | median MT10 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ES-Phocaeicola_A | 2755.2 | 0 | 0.301 | MT3 | 0.300 | 0.171 | 0.340 | 0.146 | 0.148 | 0.180 | 0.110 | 0.078 | 0.145 | 0.059 |
| ES-Prevotella | 3708.8 | 0 | 0.406 | MT10 | 0.001 | 0.008 | 0.000 | 0.005 | 0.010 | 0.005 | 0.003 | 0.359 | 0.006 | 0.708 |
| ES-Bacteroides_H | 2686.8 | 0 | 0.294 | MT1 | 0.303 | 0.179 | 0.301 | 0.138 | 0.227 | 0.280 | 0.230 | 0.068 | 0.212 | 0.038 |
| ES-Faecalibacterium | 2528.0 | 0 | 0.276 | MT4 | 0.303 | 0.488 | 0.248 | 0.628 | 0.307 | 0.237 | 0.434 | 0.385 | 0.183 | 0.135 |
| ES-Akkermansia | 2824.6 | 0 | 0.309 | MT6 | 0.014 | 0.052 | 0.000 | 0.006 | 0.051 | 0.123 | 0.022 | 0.018 | 0.027 | 0.000 |

Figures: `tumap_signature_weights.png`, `signature_top_genera.png`, `signature_weights_by_dmm.png`.

## Outputs

- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-33-enterosignatures/sample_signature_weights.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-33-enterosignatures/signature_genus_loadings.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-33-enterosignatures/signature_top_genera.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-33-enterosignatures/nmf_fit_by_k.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-33-enterosignatures/signature_vs_diet.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-33-enterosignatures/signature_vs_dmm.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-33-enterosignatures/tumap_signature_weights.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-33-enterosignatures/signature_top_genera.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-33-enterosignatures/signature_weights_by_dmm.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-33-enterosignatures/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-33-enterosignatures/commands.sh
