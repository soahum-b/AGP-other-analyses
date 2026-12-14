# Step 31 - alpha diversity (1,250 reads) vs UPF and HEI-2010, primary cohort

Cohort rows 9,127; FFQ respondents with at least one exposure 2,455 (V4 1,583, V5 687, mexico-V5 185); with UPF % energy 2,455, UPF % weight 2,455, UPF % weight excl. beverages 2,455, HEI total 2,455.

Spearman is unadjusted. OLS: `alpha ~ exposure + C(year_bin) + bloom_pct + log10_depth` (+ `C(ffq_protocol)` pooled), HC3 robust SE; slope per 10 units of the exposure; BH over the 16 tests of each stratum. Alpha column names are those of step 20 (`observed_features_d1250`, `shannon_d1250`, `pielou_evenness_d1250`, `faith_pd_d1250`).

## Pooled (protocol as covariate)

| alpha metric | exposure | n | Spearman rho (p) | adjusted slope per 10 units (95% CI) | p | q_BH | std beta |
|---|---|---|---|---|---|---|---|
| observed ASVs | UPF % energy | 2,455 | -0.173 (7.3e-18) | -3.19 (-4.42 to -1.96) | 3.6e-07 | 5.8e-06 | -0.106 |
| observed ASVs | UPF % food weight | 2,455 | -0.167 (9.5e-17) | -4.87 (-6.86 to -2.88) | 1.6e-06 | 8.5e-06 | -0.100 |
| observed ASVs | UPF % food weight, no beverages | 2,455 | -0.160 (1.8e-15) | -4.27 (-5.97 to -2.57) | 8.2e-07 | 6.6e-06 | -0.107 |
| observed ASVs | HEI-2010 total | 2,455 | +0.041 (0.043) | +2.38 (+0.922 to +3.84) | 0.0014 | 0.002 | +0.062 |
| Shannon | UPF % energy | 2,455 | -0.136 (1.3e-11) | -0.0492 (-0.0774 to -0.0211) | 0.0006 | 0.00096 | -0.073 |
| Shannon | UPF % food weight | 2,455 | -0.138 (7.6e-12) | -0.0885 (-0.134 to -0.0429) | 0.00014 | 0.00033 | -0.081 |
| Shannon | UPF % food weight, no beverages | 2,455 | -0.126 (4e-10) | -0.0682 (-0.107 to -0.0295) | 0.00055 | 0.00096 | -0.076 |
| Shannon | HEI-2010 total | 2,455 | +0.040 (0.047) | +0.0419 (+0.00654 to +0.0773) | 0.02 | 0.025 | +0.048 |
| Pielou evenness | UPF % energy | 2,455 | -0.104 (2.5e-07) | -0.00326 (-0.00625 to -0.000267) | 0.033 | 0.035 | -0.046 |
| Pielou evenness | UPF % food weight | 2,455 | -0.109 (6.1e-08) | -0.00665 (-0.0114 to -0.00187) | 0.0064 | 0.0086 | -0.058 |
| Pielou evenness | UPF % food weight, no beverages | 2,455 | -0.096 (2e-06) | -0.00472 (-0.00877 to -0.000673) | 0.022 | 0.025 | -0.051 |
| Pielou evenness | HEI-2010 total | 2,455 | +0.039 (0.055) | +0.00308 (-0.000737 to +0.0069) | 0.11 | 0.11 | +0.034 |
| Faith's PD | UPF % energy | 2,455 | -0.137 (9e-12) | -86.2 (-127 to -45) | 4.2e-05 | 0.00011 | -0.086 |
| Faith's PD | UPF % food weight | 2,455 | -0.130 (8.8e-11) | -145 (-212 to -76.6) | 3e-05 | 9.7e-05 | -0.089 |
| Faith's PD | UPF % food weight, no beverages | 2,455 | -0.131 (8.3e-11) | -125 (-181 to -67.8) | 1.7e-05 | 6.7e-05 | -0.094 |
| Faith's PD | HEI-2010 total | 2,455 | +0.048 (0.017) | +90 (+40.5 to +140) | 0.00037 | 0.00074 | +0.070 |

## Within protocol V4

| alpha metric | exposure | n | Spearman rho (p) | adjusted slope per 10 units (95% CI) | p | q_BH | std beta |
|---|---|---|---|---|---|---|---|
| observed ASVs | UPF % energy | 1,583 | -0.099 (7.5e-05) | -3.49 (-5.06 to -1.92) | 1.3e-05 | 6.9e-05 | -0.107 |
| observed ASVs | UPF % food weight | 1,583 | -0.094 (0.00019) | -6.33 (-9.62 to -3.05) | 0.00015 | 0.00049 | -0.106 |
| observed ASVs | UPF % food weight, no beverages | 1,583 | -0.103 (3.8e-05) | -5.37 (-7.55 to -3.18) | 1.5e-06 | 2.4e-05 | -0.124 |
| observed ASVs | HEI-2010 total | 1,583 | +0.060 (0.017) | +2.52 (+0.597 to +4.44) | 0.01 | 0.013 | +0.063 |
| Shannon | UPF % energy | 1,583 | -0.078 (0.0018) | -0.0601 (-0.0956 to -0.0246) | 0.0009 | 0.0016 | -0.084 |
| Shannon | UPF % food weight | 1,583 | -0.084 (0.00083) | -0.131 (-0.204 to -0.0575) | 0.00047 | 0.00093 | -0.099 |
| Shannon | UPF % food weight, no beverages | 1,583 | -0.090 (0.00036) | -0.103 (-0.153 to -0.0532) | 5.3e-05 | 0.00021 | -0.108 |
| Shannon | HEI-2010 total | 1,583 | +0.067 (0.0075) | +0.0448 (-0.000951 to +0.0906) | 0.055 | 0.059 | +0.051 |
| Pielou evenness | UPF % energy | 1,583 | -0.061 (0.015) | -0.00452 (-0.00838 to -0.000659) | 0.022 | 0.025 | -0.060 |
| Pielou evenness | UPF % food weight | 1,583 | -0.073 (0.0039) | -0.011 (-0.0187 to -0.00327) | 0.0052 | 0.007 | -0.079 |
| Pielou evenness | UPF % food weight, no beverages | 1,583 | -0.075 (0.0027) | -0.00857 (-0.014 to -0.00317) | 0.0019 | 0.003 | -0.085 |
| Pielou evenness | HEI-2010 total | 1,583 | +0.071 (0.005) | +0.0036 (-0.00141 to +0.00861) | 0.16 | 0.16 | +0.038 |
| Faith's PD | UPF % energy | 1,583 | -0.076 (0.0024) | -93.3 (-145 to -41.5) | 0.00041 | 0.00093 | -0.087 |
| Faith's PD | UPF % food weight | 1,583 | -0.071 (0.0047) | -197 (-304 to -89.8) | 0.00031 | 0.00083 | -0.100 |
| Faith's PD | UPF % food weight, no beverages | 1,583 | -0.086 (0.00061) | -161 (-232 to -89.8) | 9.3e-06 | 6.9e-05 | -0.113 |
| Faith's PD | HEI-2010 total | 1,583 | +0.075 (0.0027) | +98.7 (+35.5 to +162) | 0.0022 | 0.0032 | +0.074 |

## Within protocol V5

| alpha metric | exposure | n | Spearman rho (p) | adjusted slope per 10 units (95% CI) | p | q_BH | std beta |
|---|---|---|---|---|---|---|---|
| observed ASVs | UPF % energy | 687 | -0.073 (0.055) | -1.99 (-4.11 to +0.131) | 0.066 | 0.53 | -0.077 |
| observed ASVs | UPF % food weight | 687 | -0.069 (0.072) | -2.79 (-5.57 to -0.0185) | 0.048 | 0.53 | -0.074 |
| observed ASVs | UPF % food weight, no beverages | 687 | -0.069 (0.071) | -1.58 (-4.41 to +1.25) | 0.27 | 0.7 | -0.049 |
| observed ASVs | HEI-2010 total | 687 | +0.039 (0.31) | +1.2 (-1.25 to +3.66) | 0.34 | 0.7 | +0.038 |
| Shannon | UPF % energy | 687 | -0.023 (0.55) | -0.0155 (-0.0658 to +0.0348) | 0.55 | 0.79 | -0.023 |
| Shannon | UPF % food weight | 687 | -0.025 (0.51) | -0.034 (-0.105 to +0.0374) | 0.35 | 0.7 | -0.035 |
| Shannon | UPF % food weight, no beverages | 687 | -0.013 (0.74) | +0.00146 (-0.0632 to +0.0661) | 0.96 | 0.97 | +0.002 |
| Shannon | HEI-2010 total | 687 | +0.011 (0.76) | +0.0161 (-0.047 to +0.0793) | 0.62 | 0.82 | +0.020 |
| Pielou evenness | UPF % energy | 687 | +0.003 (0.95) | +0.000461 (-0.00466 to +0.00559) | 0.86 | 0.97 | +0.007 |
| Pielou evenness | UPF % food weight | 687 | -0.002 (0.95) | -0.00106 (-0.00847 to +0.00634) | 0.78 | 0.96 | -0.010 |
| Pielou evenness | UPF % food weight, no beverages | 687 | +0.019 (0.63) | +0.00252 (-0.00394 to +0.00898) | 0.44 | 0.71 | +0.029 |
| Pielou evenness | HEI-2010 total | 687 | -0.003 (0.93) | +0.000143 (-0.00647 to +0.00676) | 0.97 | 0.97 | +0.002 |
| Faith's PD | UPF % energy | 687 | -0.056 (0.15) | -52.4 (-126 to +21.5) | 0.16 | 0.7 | -0.056 |
| Faith's PD | UPF % food weight | 687 | -0.048 (0.21) | -70.1 (-174 to +33.7) | 0.19 | 0.7 | -0.052 |
| Faith's PD | UPF % food weight, no beverages | 687 | -0.055 (0.15) | -40.3 (-138 to +57.7) | 0.42 | 0.71 | -0.035 |
| Faith's PD | HEI-2010 total | 687 | +0.046 (0.23) | +52.7 (-37.2 to +143) | 0.25 | 0.7 | +0.046 |

## Within protocol mexico-V5

| alpha metric | exposure | n | Spearman rho (p) | adjusted slope per 10 units (95% CI) | p | q_BH | std beta |
|---|---|---|---|---|---|---|---|
| observed ASVs | UPF % energy | 185 | -0.146 (0.047) | -5.36 (-10.4 to -0.291) | 0.038 | 0.068 | -0.168 |
| observed ASVs | UPF % food weight | 185 | -0.124 (0.093) | -5.93 (-11.2 to -0.672) | 0.027 | 0.062 | -0.166 |
| observed ASVs | UPF % food weight, no beverages | 185 | -0.171 (0.02) | -8.31 (-14.3 to -2.31) | 0.0067 | 0.053 | -0.210 |
| observed ASVs | HEI-2010 total | 185 | +0.193 (0.0085) | +7.08 (+2.04 to +12.1) | 0.0059 | 0.053 | +0.197 |
| Shannon | UPF % energy | 185 | -0.158 (0.032) | -0.103 (-0.211 to +0.00456) | 0.06 | 0.081 | -0.156 |
| Shannon | UPF % food weight | 185 | -0.143 (0.053) | -0.107 (-0.205 to -0.00985) | 0.031 | 0.062 | -0.145 |
| Shannon | UPF % food weight, no beverages | 185 | -0.141 (0.056) | -0.126 (-0.251 to -0.0015) | 0.047 | 0.074 | -0.153 |
| Shannon | HEI-2010 total | 185 | +0.218 (0.0028) | +0.143 (+0.0288 to +0.257) | 0.014 | 0.062 | +0.191 |
| Pielou evenness | UPF % energy | 185 | -0.146 (0.047) | -0.00934 (-0.0208 to +0.00217) | 0.11 | 0.12 | -0.136 |
| Pielou evenness | UPF % food weight | 185 | -0.144 (0.05) | -0.00855 (-0.0183 to +0.00124) | 0.087 | 0.099 | -0.111 |
| Pielou evenness | UPF % food weight, no beverages | 185 | -0.115 (0.12) | -0.00932 (-0.0222 to +0.00355) | 0.16 | 0.16 | -0.109 |
| Pielou evenness | HEI-2010 total | 185 | +0.222 (0.0024) | +0.0124 (-3.16e-05 to +0.0249) | 0.051 | 0.074 | +0.160 |
| Faith's PD | UPF % energy | 185 | -0.133 (0.072) | -159 (-332 to +12.8) | 0.07 | 0.086 | -0.149 |
| Faith's PD | UPF % food weight | 185 | -0.122 (0.098) | -198 (-372 to -24) | 0.026 | 0.062 | -0.165 |
| Faith's PD | UPF % food weight, no beverages | 185 | -0.150 (0.042) | -244 (-450 to -37.8) | 0.02 | 0.062 | -0.184 |
| Faith's PD | HEI-2010 total | 185 | +0.166 (0.024) | +201 (+32.2 to +369) | 0.02 | 0.062 | +0.166 |

## Pooled associations with q_BH < 0.05: 15

- observed ASVs vs UPF % energy: slope -3.19 per 10 units (95% CI -4.42 to -1.96), p = 3.6e-07, q = 5.8e-06, rho = -0.173
- observed ASVs vs UPF % food weight: slope -4.87 per 10 units (95% CI -6.86 to -2.88), p = 1.6e-06, q = 8.5e-06, rho = -0.167
- observed ASVs vs UPF % food weight, no beverages: slope -4.27 per 10 units (95% CI -5.97 to -2.57), p = 8.2e-07, q = 6.6e-06, rho = -0.160
- observed ASVs vs HEI-2010 total: slope +2.38 per 10 units (95% CI +0.922 to +3.84), p = 0.0014, q = 0.002, rho = +0.041
- Shannon vs UPF % energy: slope -0.0492 per 10 units (95% CI -0.0774 to -0.0211), p = 0.0006, q = 0.00096, rho = -0.136
- Shannon vs UPF % food weight: slope -0.0885 per 10 units (95% CI -0.134 to -0.0429), p = 0.00014, q = 0.00033, rho = -0.138
- Shannon vs UPF % food weight, no beverages: slope -0.0682 per 10 units (95% CI -0.107 to -0.0295), p = 0.00055, q = 0.00096, rho = -0.126
- Shannon vs HEI-2010 total: slope +0.0419 per 10 units (95% CI +0.00654 to +0.0773), p = 0.02, q = 0.025, rho = +0.040
- Pielou evenness vs UPF % energy: slope -0.00326 per 10 units (95% CI -0.00625 to -0.000267), p = 0.033, q = 0.035, rho = -0.104
- Pielou evenness vs UPF % food weight: slope -0.00665 per 10 units (95% CI -0.0114 to -0.00187), p = 0.0064, q = 0.0086, rho = -0.109
- Pielou evenness vs UPF % food weight, no beverages: slope -0.00472 per 10 units (95% CI -0.00877 to -0.000673), p = 0.022, q = 0.025, rho = -0.096
- Faith's PD vs UPF % energy: slope -86.2 per 10 units (95% CI -127 to -45), p = 4.2e-05, q = 0.00011, rho = -0.137
- Faith's PD vs UPF % food weight: slope -145 per 10 units (95% CI -212 to -76.6), p = 3e-05, q = 9.7e-05, rho = -0.130
- Faith's PD vs UPF % food weight, no beverages: slope -125 per 10 units (95% CI -181 to -67.8), p = 1.7e-05, q = 6.7e-05, rho = -0.131
- Faith's PD vs HEI-2010 total: slope +90 per 10 units (95% CI +40.5 to +140), p = 0.00037, q = 0.00074, rho = +0.048

Figures: `alpha_vs_upf.png` (4 panels, UPF % energy), `alpha_vs_diet_heatmap.png` (standardised betas, every exposure and stratum).

Sensitivity branches: steps 19/20 are not run there, so this step is primary-only (no branch report).

## Outputs

- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-31-alpha-diversity-vs-upf/alpha_vs_diet.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-31-alpha-diversity-vs-upf/alpha_vs_diet_input.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-31-alpha-diversity-vs-upf/alpha_vs_upf.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-31-alpha-diversity-vs-upf/alpha_vs_diet_heatmap.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-31-alpha-diversity-vs-upf/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-31-alpha-diversity-vs-upf/commands.sh
