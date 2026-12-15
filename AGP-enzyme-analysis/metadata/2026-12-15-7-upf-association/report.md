# Step 7 - UPF association of the enzyme microbiotypes and enzyme scores (cohort primary)

Samples: 9,127; respondents with all four within-protocol quartiles: UPF % energy 2,455, UPF % food weight 2,455, UPF % food weight, no beverages 2,455, HEI-2010 total 2,455. Clusterings: core K = 2..8; K* clusterings core_K8 (four_quartile+q1_vs_q4), broad_K6 (four_quartile), broad_K8 (q1_vs_q4), lps_K4 (four_quartile), lps_K8 (q1_vs_q4). Scoreable ECs only (step 3): core 5 of 10, LPS 10 of 11.
Step-29 machinery (imported): Fisher OR with Woolf CI, Wilson CI, BH across the clusters of a clustering, CMH on protocol / year bin with Breslow-Day; survival = q_BH < 0.05 and CMH-on-protocol p < 0.05. Step-29.2 machinery: Cochran-Armitage trend over Q1-Q4, logistic odds per quartile step, Q4-vs-rest / Q1-vs-rest OR (BH each). Clusters with n < 30 are uninformative.

## UPF % energy: global tests

| clustering | K* of | n Q1+Q4 | chi2 Q4 vs Q1 | p | V | n Q1-Q4 | chi2 four quartiles | df | p | V | clusters | n >= 30 | BH < 0.05 | + CMH protocol | trend q < 0.05 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| core_K2 |  | 1,228 | 1.8 | 0.18 | 0.038 | 2,455 | 4.1 | 3 | 0.25 | 0.041 | 2 | 2 | 0 | 0 | 0 |
| core_K3 |  | 1,228 | 1.2 | 0.55 | 0.031 | 2,455 | 3.2 | 6 | 0.79 | 0.025 | 3 | 3 | 0 | 0 | 0 |
| core_K4 |  | 1,228 | 5.1 | 0.17 | 0.064 | 2,455 | 7.0 | 9 | 0.63 | 0.031 | 4 | 4 | 0 | 0 | 0 |
| core_K5 |  | 1,228 | 4.9 | 0.29 | 0.063 | 2,455 | 10.5 | 12 | 0.58 | 0.038 | 5 | 5 | 0 | 0 | 0 |
| core_K6 |  | 1,228 | 2.8 | 0.73 | 0.048 | 2,455 | 16.7 | 15 | 0.34 | 0.048 | 6 | 5 | 0 | 0 | 0 |
| core_K7 |  | 1,228 | 5.8 | 0.45 | 0.069 | 2,455 | 13.5 | 18 | 0.76 | 0.043 | 7 | 6 | 0 | 0 | 0 |
| core_K8 | four_quartile;q1_vs_q4 | 1,228 | 8.3 | 0.3 | 0.082 | 2,455 | 17.4 | 21 | 0.69 | 0.049 | 8 | 7 | 0 | 0 | 0 |
| broad_K6 | four_quartile | 1,228 | 12.6 | 0.027 | 0.101 | 2,455 | 21.7 | 15 | 0.12 | 0.054 | 6 | 6 | 1 | 1 | 1 |
| broad_K8 | q1_vs_q4 | 1,228 | 16.9 | 0.018 | 0.117 | 2,455 | 28.4 | 21 | 0.13 | 0.062 | 8 | 8 | 1 | 1 | 1 |
| lps_K4 | four_quartile | 1,228 | 4.7 | 0.2 | 0.062 | 2,455 | 18.9 | 9 | 0.026 | 0.051 | 4 | 4 | 0 | 0 | 0 |
| lps_K8 | q1_vs_q4 | 1,228 | 13.0 | 0.072 | 0.103 | 2,455 | 25.6 | 21 | 0.22 | 0.059 | 8 | 8 | 0 | 0 | 0 |

## UPF % food weight: global tests

| clustering | K* of | n Q1+Q4 | chi2 Q4 vs Q1 | p | V | n Q1-Q4 | chi2 four quartiles | df | p | V | clusters | n >= 30 | BH < 0.05 | + CMH protocol | trend q < 0.05 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| core_K2 |  | 1,231 | 0.0 | 0.83 | 0.006 | 2,455 | 0.1 | 3 | 0.99 | 0.007 | 2 | 2 | 0 | 0 | 0 |
| core_K3 |  | 1,231 | 1.0 | 0.61 | 0.028 | 2,455 | 2.7 | 6 | 0.85 | 0.023 | 3 | 3 | 0 | 0 | 0 |
| core_K4 |  | 1,231 | 1.0 | 0.81 | 0.028 | 2,455 | 6.0 | 9 | 0.74 | 0.029 | 4 | 4 | 0 | 0 | 0 |
| core_K5 |  | 1,231 | 2.6 | 0.63 | 0.046 | 2,455 | 11.4 | 12 | 0.49 | 0.039 | 5 | 5 | 0 | 0 | 0 |
| core_K6 |  | 1,231 | 2.2 | 0.82 | 0.042 | 2,455 | 14.5 | 15 | 0.49 | 0.044 | 6 | 5 | 0 | 0 | 0 |
| core_K7 |  | 1,231 | 2.3 | 0.89 | 0.043 | 2,455 | 14.9 | 18 | 0.67 | 0.045 | 7 | 6 | 0 | 0 | 0 |
| core_K8 | four_quartile;q1_vs_q4 | 1,231 | 5.1 | 0.64 | 0.065 | 2,455 | 16.5 | 21 | 0.74 | 0.047 | 8 | 7 | 0 | 0 | 0 |
| broad_K6 | four_quartile | 1,231 | 13.3 | 0.021 | 0.104 | 2,455 | 27.4 | 15 | 0.026 | 0.061 | 6 | 6 | 1 | 1 | 1 |
| broad_K8 | q1_vs_q4 | 1,231 | 13.9 | 0.052 | 0.106 | 2,455 | 25.9 | 21 | 0.21 | 0.059 | 8 | 8 | 1 | 1 | 1 |
| lps_K4 | four_quartile | 1,231 | 5.9 | 0.12 | 0.069 | 2,455 | 14.2 | 9 | 0.11 | 0.044 | 4 | 4 | 0 | 0 | 0 |
| lps_K8 | q1_vs_q4 | 1,231 | 10.7 | 0.15 | 0.093 | 2,455 | 25.4 | 21 | 0.23 | 0.059 | 8 | 8 | 0 | 0 | 0 |

## UPF % food weight, no beverages: global tests

| clustering | K* of | n Q1+Q4 | chi2 Q4 vs Q1 | p | V | n Q1-Q4 | chi2 four quartiles | df | p | V | clusters | n >= 30 | BH < 0.05 | + CMH protocol | trend q < 0.05 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| core_K2 |  | 1,228 | 0.5 | 0.47 | 0.021 | 2,455 | 0.8 | 3 | 0.86 | 0.018 | 2 | 2 | 0 | 0 | 0 |
| core_K3 |  | 1,228 | 1.8 | 0.41 | 0.038 | 2,455 | 6.1 | 6 | 0.42 | 0.035 | 3 | 3 | 0 | 0 | 0 |
| core_K4 |  | 1,228 | 0.9 | 0.82 | 0.028 | 2,455 | 3.4 | 9 | 0.95 | 0.021 | 4 | 4 | 0 | 0 | 0 |
| core_K5 |  | 1,228 | 1.0 | 0.91 | 0.028 | 2,455 | 5.4 | 12 | 0.94 | 0.027 | 5 | 5 | 0 | 0 | 0 |
| core_K6 |  | 1,228 | 1.2 | 0.94 | 0.032 | 2,455 | 7.0 | 15 | 0.96 | 0.031 | 6 | 5 | 0 | 0 | 0 |
| core_K7 |  | 1,228 | 3.3 | 0.77 | 0.052 | 2,455 | 12.2 | 18 | 0.84 | 0.041 | 7 | 6 | 0 | 0 | 0 |
| core_K8 | four_quartile;q1_vs_q4 | 1,228 | 4.9 | 0.67 | 0.063 | 2,455 | 15.4 | 21 | 0.8 | 0.046 | 8 | 7 | 0 | 0 | 0 |
| broad_K6 | four_quartile | 1,228 | 18.0 | 0.003 | 0.121 | 2,455 | 31.8 | 15 | 0.0068 | 0.066 | 6 | 6 | 1 | 1 | 1 |
| broad_K8 | q1_vs_q4 | 1,228 | 16.9 | 0.018 | 0.117 | 2,455 | 32.4 | 21 | 0.054 | 0.066 | 8 | 8 | 0 | 0 | 1 |
| lps_K4 | four_quartile | 1,228 | 3.0 | 0.39 | 0.050 | 2,455 | 4.7 | 9 | 0.86 | 0.025 | 4 | 4 | 0 | 0 | 0 |
| lps_K8 | q1_vs_q4 | 1,228 | 9.2 | 0.24 | 0.087 | 2,455 | 15.5 | 21 | 0.8 | 0.046 | 8 | 8 | 0 | 0 | 0 |

## HEI-2010 total: global tests

| clustering | K* of | n Q1+Q4 | chi2 Q4 vs Q1 | p | V | n Q1-Q4 | chi2 four quartiles | df | p | V | clusters | n >= 30 | BH < 0.05 | + CMH protocol | trend q < 0.05 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| core_K2 |  | 1,229 | 4.8 | 0.029 | 0.062 | 2,455 | 8.1 | 3 | 0.044 | 0.057 | 2 | 2 | 2 | 2 | 2 |
| core_K3 |  | 1,229 | 5.0 | 0.083 | 0.064 | 2,455 | 14.8 | 6 | 0.022 | 0.055 | 3 | 3 | 0 | 0 | 1 |
| core_K4 |  | 1,229 | 4.3 | 0.23 | 0.059 | 2,455 | 11.0 | 9 | 0.28 | 0.039 | 4 | 4 | 0 | 0 | 0 |
| core_K5 |  | 1,229 | 5.1 | 0.28 | 0.064 | 2,455 | 11.2 | 12 | 0.51 | 0.039 | 5 | 5 | 0 | 0 | 0 |
| core_K6 |  | 1,229 | 10.4 | 0.064 | 0.092 | 2,455 | 22.4 | 15 | 0.099 | 0.055 | 6 | 5 | 0 | 0 | 0 |
| core_K7 |  | 1,229 | 5.9 | 0.43 | 0.069 | 2,455 | 20.4 | 18 | 0.31 | 0.053 | 7 | 6 | 0 | 0 | 0 |
| core_K8 | four_quartile;q1_vs_q4 | 1,229 | 6.9 | 0.43 | 0.075 | 2,455 | 27.4 | 21 | 0.16 | 0.061 | 8 | 7 | 0 | 0 | 0 |
| broad_K6 | four_quartile | 1,229 | 23.9 | 0.00023 | 0.139 | 2,455 | 36.7 | 15 | 0.0014 | 0.071 | 6 | 6 | 2 | 2 | 2 |
| broad_K8 | q1_vs_q4 | 1,229 | 27.8 | 0.00024 | 0.150 | 2,455 | 40.3 | 21 | 0.0069 | 0.074 | 8 | 8 | 2 | 2 | 4 |
| lps_K4 | four_quartile | 1,229 | 7.9 | 0.048 | 0.080 | 2,455 | 12.5 | 9 | 0.19 | 0.041 | 4 | 4 | 1 | 1 | 1 |
| lps_K8 | q1_vs_q4 | 1,229 | 13.6 | 0.059 | 0.105 | 2,455 | 22.5 | 21 | 0.37 | 0.055 | 8 | 8 | 1 | 1 | 1 |

## Clusters surviving BH and protocol-stratified CMH (Q4 vs Q1, n >= 30)

| contrast | clustering | cluster | n | Q4 share (95% CI) | Q1 share | OR (95% CI) | Fisher p | q_BH | CMH OR protocol (p) | Breslow-Day p | CMH OR year (p) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| upf_energy | broad_K6 | EM6 | 98 | 65.3% (55.5-74.0) | 34.7% | 2.01 (1.30-3.09) | 0.0015 | 0.009 | 2.03 (0.0017) | 0.51 | 1.96 (0.0031) |
| upf_energy | broad_K8 | EM7 | 88 | 64.8% (54.4-73.9) | 35.2% | 1.94 (1.24-3.06) | 0.0039 | 0.031 | 1.97 (0.0046) | 0.81 | 1.91 (0.0073) |
| upf_weight | broad_K6 | EM6 | 93 | 65.6% (55.5-74.5) | 34.4% | 2.06 (1.32-3.21) | 0.0012 | 0.0071 | 2.07 (0.0017) | 0.73 | 1.99 (0.0034) |
| upf_weight | broad_K8 | EM7 | 86 | 65.1% (54.6-74.3) | 34.9% | 2.01 (1.27-3.17) | 0.0025 | 0.02 | 2.01 (0.0036) | 0.9 | 1.94 (0.007) |
| upf_weight_excl_beverages | broad_K6 | EM6 | 104 | 64.4% (54.9-73.0) | 35.6% | 1.92 (1.27-2.92) | 0.002 | 0.012 | 1.97 (0.0022) | 0.9 | 1.90 (0.0035) |
| hei | core_K2 | EM1 | 971 | 48.3% (45.2-51.4) | 51.7% | 0.73 (0.55-0.96) | 0.025 | 0.025 | 0.72 (0.027) | 0.97 | 0.71 (0.021) |
| hei | core_K2 | EM2 | 258 | 56.2% (50.1-62.1) | 43.8% | 1.37 (1.04-1.81) | 0.025 | 0.025 | 1.38 (0.027) | 0.97 | 1.41 (0.021) |
| hei | broad_K6 | EM2 | 256 | 59.0% (52.9-64.8) | 41.0% | 1.58 (1.20-2.09) | 0.0012 | 0.0037 | 1.61 (0.0012) | 0.82 | 1.65 (0.00059) |
| hei | broad_K6 | EM6 | 92 | 31.5% (22.9-41.6) | 68.5% | 0.43 (0.28-0.68) | 0.0003 | 0.0018 | 0.43 (0.00034) | 0.92 | 0.44 (0.00077) |
| hei | broad_K8 | EM2 | 205 | 58.0% (51.2-64.6) | 42.0% | 1.48 (1.09-2.00) | 0.012 | 0.046 | 1.49 (0.013) | 0.1 | 1.50 (0.012) |
| hei | broad_K8 | EM7 | 88 | 31.8% (23.0-42.1) | 68.2% | 0.44 (0.28-0.70) | 0.00054 | 0.0043 | 0.44 (0.00061) | 0.63 | 0.45 (0.0011) |
| hei | lps_K4 | EM2 | 459 | 44.9% (40.4-49.5) | 55.1% | 0.72 (0.57-0.91) | 0.0067 | 0.027 | 0.71 (0.0056) | 0.17 | 0.69 (0.0033) |
| hei | lps_K8 | EM1 | 347 | 43.2% (38.1-48.5) | 56.8% | 0.69 (0.53-0.88) | 0.0035 | 0.028 | 0.67 (0.0027) | 0.42 | 0.65 (0.0017) |

## Clusters with a significant Cochran-Armitage trend across Q1-Q4 (q_BH < 0.05, n >= 30)

| contrast | clustering | cluster | n | % Q1 / Q2 / Q3 / Q4 | trend z | trend p | q_BH | odds per quartile step (95% CI) | Q4-vs-rest OR (q) | Q1-vs-rest OR (q) |
|---|---|---|---|---|---|---|---|---|---|---|
| upf_energy | broad_K6 | EM6 | 192 | 18 / 22 / 27 / 33 | +3.42 | 0.00062 | 0.0037 | 1.26 (1.10-1.44) | 1.57 (0.041) | 0.62 (0.09) |
| upf_energy | broad_K8 | EM7 | 180 | 17 / 22 / 29 / 32 | +3.17 | 0.0015 | 0.012 | 1.25 (1.09-1.43) | 1.44 (0.16) | 0.60 (0.077) |
| upf_weight | broad_K6 | EM6 | 192 | 17 / 24 / 27 / 32 | +3.20 | 0.0014 | 0.0084 | 1.24 (1.09-1.42) | 1.46 (0.14) | 0.57 (0.02) |
| upf_weight | broad_K8 | EM7 | 180 | 17 / 26 / 26 / 31 | +2.80 | 0.0051 | 0.041 | 1.22 (1.06-1.40) | 1.41 (0.28) | 0.57 (0.035) |
| upf_weight_excl_beverages | broad_K6 | EM6 | 192 | 19 / 19 / 27 / 35 | +3.62 | 0.0003 | 0.0018 | 1.28 (1.12-1.46) | 1.69 (0.0076) | 0.69 (0.34) |
| upf_weight_excl_beverages | broad_K8 | EM7 | 180 | 19 / 21 / 28 / 33 | +3.10 | 0.0019 | 0.016 | 1.24 (1.08-1.43) | 1.52 (0.068) | 0.68 (0.39) |
| hei | core_K2 | EM1 | 1971 | 25 / 26 / 25 / 24 | -2.33 | 0.02 | 0.02 | 0.90 (0.82-0.98) | 0.73 (0.0059) | 1.12 (0.35) |
| hei | core_K2 | EM2 | 484 | 23 / 23 / 24 / 30 | +2.33 | 0.02 | 0.02 | 1.11 (1.02-1.22) | 1.37 (0.0059) | 0.89 (0.35) |
| hei | core_K3 | EM1 | 1256 | 25 / 27 / 25 / 22 | -2.41 | 0.016 | 0.048 | 0.92 (0.85-0.98) | 0.74 (0.0046) | 1.02 (0.92) |
| hei | broad_K6 | EM2 | 491 | 21 / 21 / 26 / 31 | +3.70 | 0.00022 | 0.0013 | 1.18 (1.08-1.29) | 1.44 (0.004) | 0.78 (0.11) |
| hei | broad_K6 | EM6 | 192 | 33 / 26 / 27 / 15 | -3.35 | 0.00082 | 0.0025 | 0.80 (0.70-0.91) | 0.51 (0.004) | 1.51 (0.071) |
| hei | broad_K8 | EM2 | 410 | 21 / 24 / 26 / 29 | +2.54 | 0.011 | 0.033 | 1.13 (1.03-1.24) | 1.28 (0.18) | 0.76 (0.16) |
| hei | broad_K8 | EM4 | 311 | 23 / 21 / 28 / 29 | +2.32 | 0.02 | 0.04 | 1.13 (1.02-1.26) | 1.28 (0.18) | 0.85 (0.39) |
| hei | broad_K8 | EM5 | 336 | 28 / 29 / 21 / 22 | -2.50 | 0.012 | 0.033 | 0.88 (0.79-0.97) | 0.81 (0.25) | 1.21 (0.3) |
| hei | broad_K8 | EM7 | 180 | 33 / 24 / 27 / 16 | -3.17 | 0.0015 | 0.012 | 0.80 (0.70-0.92) | 0.53 (0.014) | 1.55 (0.076) |
| hei | lps_K4 | EM2 | 897 | 28 / 26 / 23 / 23 | -3.17 | 0.0015 | 0.0061 | 0.89 (0.82-0.96) | 0.84 (0.23) | 1.30 (0.027) |
| hei | lps_K8 | EM1 | 685 | 29 / 26 / 24 / 22 | -3.13 | 0.0018 | 0.014 | 0.88 (0.81-0.95) | 0.79 (0.23) | 1.31 (0.075) |

## K* clusterings, UPF % energy: every cluster

| clustering | cluster | n (Q1-Q4) | % Q1 / Q2 / Q3 / Q4 | Q4 vs Q1 OR (95% CI) | q_BH | CMH p protocol | trend z | trend q | Q4-vs-rest OR | Q1-vs-rest OR |
|---|---|---|---|---|---|---|---|---|---|---|
| core_K8 | EM1 | 665 | 25 / 25 / 25 / 25 | 0.98 (0.76-1.26) | 0.9 | 0.93 | -0.14 | 0.94 | 0.98 | 1.01 |
| core_K8 | EM2 | 633 | 25 / 25 / 24 / 26 | 1.03 (0.80-1.33) | 0.9 | 0.88 | +0.10 | 0.94 | 1.06 | 1.02 |
| core_K8 | EM3 | 290 | 26 / 26 / 21 / 27 | 1.09 (0.78-1.53) | 0.89 | 0.68 | +0.08 | 0.94 | 1.15 | 1.02 |
| core_K8 | EM4 | 250 | 27 / 22 / 29 / 22 | 0.83 (0.57-1.20) | 0.69 | 0.38 | -0.41 | 0.94 | 0.86 | 1.10 |
| core_K8 | EM5 | 289 | 24 / 27 / 28 / 21 | 0.87 (0.60-1.25) | 0.74 | 0.5 | -0.62 | 0.94 | 0.79 | 0.95 |
| core_K8 | EM6 | 256 | 21 / 26 / 24 / 28 | 1.36 (0.94-1.98) | 0.58 | 0.12 | +1.43 | 0.54 | 1.21 | 0.80 |
| core_K8 | EM7 | 63 | 33 / 21 / 27 / 19 | 0.57 (0.28-1.17) | 0.58 | 0.16 | -1.28 | 0.54 | 0.70 | 1.51 |
| core_K8 | EM8 | 9 | 11 / 22 / 22 / 44 | 4.06 (0.45-36.42) | 0.58 | 0.37 | +1.36 | 0.54 | 2.42 | 0.37 |
| broad_K6 | EM1 | 622 | 25 / 24 / 24 / 26 | 1.08 (0.84-1.40) | 0.81 | 0.58 | +0.62 | 0.6 | 1.10 | 0.98 |
| broad_K6 | EM2 | 491 | 26 / 26 / 25 / 22 | 0.81 (0.61-1.08) | 0.51 | 0.18 | -1.45 | 0.31 | 0.83 | 1.09 |
| broad_K6 | EM3 | 541 | 25 / 26 / 25 / 23 | 0.94 (0.71-1.23) | 0.81 | 0.68 | -0.52 | 0.6 | 0.91 | 0.99 |
| broad_K6 | EM4 | 441 | 26 / 27 / 24 / 23 | 0.85 (0.63-1.13) | 0.59 | 0.29 | -1.43 | 0.31 | 0.86 | 1.08 |
| broad_K6 | EM5 | 168 | 28 / 18 / 26 / 29 | 1.03 (0.68-1.57) | 0.92 | 0.96 | +0.63 | 0.6 | 1.22 | 1.17 |
| broad_K6 | EM6 | 192 | 18 / 22 / 27 / 33 | 2.01 (1.30-3.09) | 0.009 | 0.0017 | +3.42 | 0.0037 | 1.57 | 0.62 |
| broad_K8 | EM1 | 511 | 27 / 24 / 25 / 23 | 0.84 (0.64-1.11) | 0.44 | 0.23 | -1.03 | 0.52 | 0.90 | 1.13 |
| broad_K8 | EM2 | 410 | 26 / 28 / 25 / 21 | 0.81 (0.60-1.10) | 0.44 | 0.21 | -1.50 | 0.35 | 0.80 | 1.05 |
| broad_K8 | EM3 | 374 | 26 / 27 / 22 / 25 | 0.96 (0.71-1.31) | 0.81 | 0.87 | -0.72 | 0.63 | 1.02 | 1.07 |
| broad_K8 | EM4 | 311 | 28 / 23 / 24 / 24 | 0.83 (0.59-1.15) | 0.44 | 0.31 | -0.98 | 0.52 | 0.93 | 1.20 |
| broad_K8 | EM5 | 336 | 22 / 27 / 26 / 25 | 1.14 (0.81-1.59) | 0.6 | 0.51 | +0.56 | 0.66 | 0.99 | 0.84 |
| broad_K8 | EM6 | 217 | 21 / 24 / 24 / 31 | 1.53 (1.03-2.27) | 0.15 | 0.042 | +2.13 | 0.13 | 1.39 | 0.79 |
| broad_K8 | EM7 | 180 | 17 / 22 / 29 / 32 | 1.94 (1.24-3.06) | 0.031 | 0.0046 | +3.17 | 0.012 | 1.44 | 0.60 |
| broad_K8 | EM8 | 116 | 30 / 18 / 27 / 25 | 0.83 (0.50-1.37) | 0.6 | 0.55 | -0.29 | 0.77 | 1.01 | 1.30 |
| lps_K4 | EM1 | 753 | 24 / 23 / 29 / 24 | 1.01 (0.79-1.29) | 0.95 | 0.95 | +1.02 | 0.31 | 0.97 | 0.95 |
| lps_K4 | EM2 | 897 | 25 / 28 / 23 / 24 | 0.94 (0.74-1.19) | 0.85 | 0.62 | -1.17 | 0.31 | 0.93 | 1.01 |
| lps_K4 | EM3 | 496 | 22 / 26 / 25 / 27 | 1.29 (0.98-1.71) | 0.28 | 0.083 | +1.59 | 0.22 | 1.17 | 0.83 |
| lps_K4 | EM4 | 309 | 31 / 23 / 21 / 25 | 0.78 (0.57-1.08) | 0.28 | 0.16 | -1.63 | 0.22 | 1.00 | 1.41 |
| lps_K8 | EM1 | 685 | 25 / 26 / 24 / 25 | 1.01 (0.79-1.30) | 0.95 | 0.98 | -0.17 | 0.91 | 0.98 | 0.97 |
| lps_K8 | EM2 | 540 | 24 / 26 / 26 / 23 | 0.96 (0.73-1.27) | 0.95 | 0.84 | -0.19 | 0.91 | 0.90 | 0.94 |
| lps_K8 | EM3 | 331 | 24 / 27 / 23 / 26 | 1.08 (0.78-1.51) | 0.9 | 0.69 | +0.11 | 0.91 | 1.05 | 0.94 |
| lps_K8 | EM4 | 354 | 27 / 23 / 25 / 25 | 0.89 (0.65-1.22) | 0.85 | 0.52 | -0.43 | 0.91 | 0.98 | 1.15 |
| lps_K8 | EM5 | 182 | 30 / 21 / 24 / 26 | 0.87 (0.58-1.31) | 0.85 | 0.58 | -0.49 | 0.91 | 1.05 | 1.28 |
| lps_K8 | EM6 | 181 | 19 / 21 / 29 / 30 | 1.64 (1.06-2.55) | 0.11 | 0.029 | +2.65 | 0.05 | 1.35 | 0.70 |
| lps_K8 | EM7 | 111 | 21 / 30 / 23 / 27 | 1.33 (0.77-2.32) | 0.85 | 0.38 | +0.61 | 0.91 | 1.12 | 0.77 |
| lps_K8 | EM8 | 71 | 39 / 21 / 23 / 17 | 0.42 (0.21-0.84) | 0.11 | 0.016 | -2.49 | 0.05 | 0.61 | 1.98 |

## Scores vs diet (pooled: OLS with protocol, year bin, bloom %, log10 depth, sample NSTI; HC3; BH over the pooled tests)

| score | exposure | n | Spearman rho (p) | adjusted slope per 10 units (95% CI) | p | q_BH | std beta | unadjusted slope per 10 |
|---|---|---|---|---|---|---|---|---|
| mucin_core_score | upf_pct_energy | 2,455 | +0.100 (6.7e-07) | +29.6 (-68.7 to +127.9) | 0.55 | 0.68 | +0.012 | +256.8 |
| mucin_core_score | upf_pct_grams | 2,455 | +0.087 (1.5e-05) | +107.8 (-68.8 to +284.4) | 0.23 | 0.56 | +0.028 | +385.4 |
| mucin_core_score | upf_pct_grams_excl_beverages | 2,455 | +0.075 (0.00018) | +4.6 (-120.0 to +129.3) | 0.94 | 0.94 | +0.001 | +227.7 |
| mucin_core_score | hei_total | 2,576 | -0.074 (0.00016) | -200.1 (-316.6 to -83.7) | 0.00076 | 0.006 | -0.064 | -205.5 |
| mucin_broad_score | upf_pct_energy | 2,455 | +0.109 (6.7e-08) | +68.6 (-71.7 to +209.0) | 0.34 | 0.56 | +0.020 | +408.6 |
| mucin_broad_score | upf_pct_grams | 2,455 | +0.101 (6e-07) | +189.3 (-57.8 to +436.4) | 0.13 | 0.43 | +0.034 | +618.9 |
| mucin_broad_score | upf_pct_grams_excl_beverages | 2,455 | +0.087 (1.6e-05) | +45.6 (-131.3 to +222.5) | 0.61 | 0.7 | +0.010 | +390.5 |
| mucin_broad_score | hei_total | 2,576 | -0.083 (2.7e-05) | -322.5 (-487.2 to -157.8) | 0.00012 | 0.002 | -0.072 | -352.5 |
| mucin_sulfatase_score | upf_pct_energy | 2,455 | +0.097 (1.4e-06) | +3.9 (-6.2 to +14.1) | 0.45 | 0.6 | +0.015 | +27.5 |
| mucin_sulfatase_score | upf_pct_grams | 2,455 | +0.089 (9.5e-06) | +8.4 (-8.4 to +25.3) | 0.33 | 0.56 | +0.020 | +37.4 |
| mucin_sulfatase_score | upf_pct_grams_excl_beverages | 2,455 | +0.072 (0.00038) | -0.5 (-13.2 to +12.2) | 0.94 | 0.94 | -0.002 | +22.0 |
| mucin_sulfatase_score | hei_total | 2,576 | -0.065 (0.00098) | -16.5 (-28.2 to -4.8) | 0.0056 | 0.03 | -0.050 | -18.8 |
| lps_score | upf_pct_energy | 2,455 | +0.136 (1.5e-11) | +33.2 (-27.9 to +94.4) | 0.29 | 0.56 | +0.023 | +197.1 |
| lps_score | upf_pct_grams | 2,455 | +0.131 (7.2e-11) | +40.2 (-58.1 to +138.5) | 0.42 | 0.6 | +0.017 | +272.1 |
| lps_score | upf_pct_grams_excl_beverages | 2,455 | +0.122 (1.3e-09) | +39.3 (-42.8 to +121.5) | 0.35 | 0.56 | +0.020 | +206.8 |
| lps_score | hei_total | 2,576 | -0.057 (0.0036) | -56.4 (-127.5 to +14.7) | 0.12 | 0.43 | -0.030 | -79.6 |

### Within protocol (Spearman rho; adjusted slope per 10 units, q_BH within scope)

| score | exposure | V4 | V5 | mexico-V5 |
|---|---|---|---|---|
| mucin_core_score | upf_pct_energy | rho +0.009; +11.0 (q = 0.91; n = 1,583) | rho +0.050; +65.4 (q = 0.99; n = 687) | rho +0.033; -14.8 (q = 0.97; n = 185) |
| mucin_core_score | upf_pct_grams | rho -0.007; +139.4 (q = 0.67; n = 1,583) | rho +0.024; +105.9 (q = 0.99; n = 687) | rho +0.092; +151.9 (q = 0.88; n = 185) |
| mucin_core_score | upf_pct_grams_excl_beverages | rho +0.017; +10.1 (q = 0.91; n = 1,583) | rho +0.015; -24.0 (q = 1; n = 687) | rho +0.091; +98.0 (q = 0.92; n = 185) |
| mucin_core_score | hei_total | rho -0.119; -260.3 (q = 0.0061; n = 1,583) | rho -0.059; -79.8 (q = 0.99; n = 687) | rho -0.058; -114.8 (q = 0.88; n = 185) |
| mucin_broad_score | upf_pct_energy | rho +0.015; +42.6 (q = 0.79; n = 1,583) | rho +0.063; +119.6 (q = 0.99; n = 687) | rho +0.020; -8.7 (q = 0.97; n = 185) |
| mucin_broad_score | upf_pct_grams | rho +0.006; +261.4 (q = 0.59; n = 1,583) | rho +0.039; +171.3 (q = 0.99; n = 687) | rho +0.069; +212.5 (q = 0.88; n = 185) |
| mucin_broad_score | upf_pct_grams_excl_beverages | rho +0.027; +61.9 (q = 0.79; n = 1,583) | rho +0.029; -0.2 (q = 1; n = 687) | rho +0.079; +147.6 (q = 0.92; n = 185) |
| mucin_broad_score | hei_total | rho -0.119; -388.3 (q = 0.0061; n = 1,583) | rho -0.089; -243.1 (q = 0.99; n = 687) | rho -0.027; -66.2 (q = 0.97; n = 185) |
| mucin_sulfatase_score | upf_pct_energy | rho +0.012; +4.5 (q = 0.74; n = 1,583) | rho +0.045; +3.0 (q = 1; n = 687) | rho +0.060; -1.5 (q = 0.97; n = 185) |
| mucin_sulfatase_score | upf_pct_grams | rho +0.001; +13.1 (q = 0.67; n = 1,583) | rho +0.040; +7.0 (q = 0.99; n = 687) | rho +0.139; +17.5 (q = 0.88; n = 185) |
| mucin_sulfatase_score | upf_pct_grams_excl_beverages | rho +0.021; +3.2 (q = 0.8; n = 1,583) | rho +0.002; -9.4 (q = 0.99; n = 687) | rho +0.122; +15.2 (q = 0.88; n = 185) |
| mucin_sulfatase_score | hei_total | rho -0.104; -20.5 (q = 0.039; n = 1,583) | rho -0.047; -5.6 (q = 0.99; n = 687) | rho -0.108; -16.3 (q = 0.88; n = 185) |
| lps_score | upf_pct_energy | rho +0.022; +24.6 (q = 0.74; n = 1,583) | rho +0.006; +4.5 (q = 1; n = 687) | rho +0.109; +231.9 (q = 0.84; n = 185) |
| lps_score | upf_pct_grams | rho +0.013; +58.5 (q = 0.7; n = 1,583) | rho -0.022; +6.7 (q = 1; n = 687) | rho +0.087; +189.7 (q = 0.88; n = 185) |
| lps_score | upf_pct_grams_excl_beverages | rho +0.036; +58.1 (q = 0.67; n = 1,583) | rho +0.006; -37.9 (q = 0.99; n = 687) | rho +0.110; +269.9 (q = 0.84; n = 185) |
| lps_score | hei_total | rho -0.077; -84.0 (q = 0.23; n = 1,583) | rho -0.011; +0.8 (q = 1; n = 687) | rho -0.049; -43.0 (q = 0.97; n = 185) |

## Per-EC effects (pooled adjusted OLS of log2(ppm + 1); BH across the ECs of each exposure)

| EC | tier | gene / name | exposure | n | Spearman rho | slope per 10 (95% CI) | q_BH |
|---|---|---|---|---|---|---|---|
| 3.2.1.18 | core | Exo-alpha-sialidase | upf_pct_energy | 2,455 | +0.102 | +0.010 (-0.015 to +0.035) | 0.79 |
| 3.2.1.18 | core | Exo-alpha-sialidase | hei_total | 2,576 | -0.061 | -0.037 (-0.068 to -0.007) | 0.051 |
| 3.2.1.50 | core | Alpha-N-acetylglucosaminidase | upf_pct_energy | 2,455 | +0.066 | -0.010 (-0.050 to +0.030) | 0.79 |
| 3.2.1.50 | core | Alpha-N-acetylglucosaminidase | hei_total | 2,576 | -0.053 | -0.063 (-0.110 to -0.017) | 0.028 |
| 3.2.1.51 | core | Alpha-L-fucosidase | upf_pct_energy | 2,455 | +0.098 | -0.003 (-0.028 to +0.022) | 0.88 |
| 3.2.1.51 | core | Alpha-L-fucosidase | hei_total | 2,576 | -0.074 | -0.040 (-0.070 to -0.011) | 0.028 |
| 3.2.1.52 | core | Beta-N-acetylhexosaminidase | upf_pct_energy | 2,455 | +0.101 | +0.004 (-0.011 to +0.019) | 0.79 |
| 3.2.1.52 | core | Beta-N-acetylhexosaminidase | hei_total | 2,576 | -0.070 | -0.032 (-0.050 to -0.014) | 0.0091 |
| 3.2.1.97 | core | Endo-alpha-N-acetylgalactosaminidase | upf_pct_energy | 2,455 | -0.045 | -0.001 (-0.057 to +0.055) | 0.97 |
| 3.2.1.97 | core | Endo-alpha-N-acetylgalactosaminidase | hei_total | 2,576 | -0.022 | -0.041 (-0.110 to +0.028) | 0.28 |
| 2.3.1.129 | lps | LpxA | upf_pct_energy | 2,455 | +0.140 | +0.008 (-0.014 to +0.029) | 0.79 |
| 2.3.1.129 | lps | LpxA | hei_total | 2,576 | -0.062 | -0.021 (-0.044 to +0.002) | 0.13 |
| 2.4.1.182 | lps | LpxB | upf_pct_energy | 2,455 | +0.147 | +0.009 (-0.010 to +0.029) | 0.79 |
| 2.4.1.182 | lps | LpxB | hei_total | 2,576 | -0.059 | -0.018 (-0.040 to +0.004) | 0.14 |
| 3.5.1.108 | lps | LpxC | upf_pct_energy | 2,455 | +0.149 | +0.011 (-0.008 to +0.029) | 0.79 |
| 3.5.1.108 | lps | LpxC | hei_total | 2,576 | -0.060 | -0.017 (-0.037 to +0.004) | 0.14 |
| 2.3.1.191 | lps | LpxD | upf_pct_energy | 2,455 | +0.146 | +0.008 (-0.011 to +0.028) | 0.79 |
| 2.3.1.191 | lps | LpxD | hei_total | 2,576 | -0.062 | -0.022 (-0.043 to -0.000) | 0.092 |
| 3.6.1.54 | lps | LpxH | upf_pct_energy | 2,455 | +0.117 | +0.005 (-0.019 to +0.029) | 0.79 |
| 3.6.1.54 | lps | LpxH | hei_total | 2,576 | -0.062 | -0.027 (-0.053 to -0.000) | 0.092 |
| 2.7.1.130 | lps | LpxK | upf_pct_energy | 2,455 | +0.149 | +0.005 (-0.016 to +0.026) | 0.79 |
| 2.7.1.130 | lps | LpxK | hei_total | 2,576 | -0.059 | -0.017 (-0.040 to +0.005) | 0.17 |
| 2.4.99.12 | lps | WaaA (KdtA) | upf_pct_energy | 2,455 | +0.146 | +0.006 (-0.014 to +0.026) | 0.79 |
| 2.4.99.12 | lps | WaaA (KdtA) | hei_total | 2,576 | -0.053 | -0.012 (-0.034 to +0.010) | 0.32 |
| 2.3.1.241 | lps | LpxL (HtrB) | upf_pct_energy | 2,455 | +0.084 | +0.010 (-0.010 to +0.030) | 0.79 |
| 2.3.1.241 | lps | LpxL (HtrB) | hei_total | 2,576 | -0.047 | -0.023 (-0.046 to -0.000) | 0.092 |
| 2.3.1.243 | lps | LpxM (MsbB) | upf_pct_energy | 2,455 | -0.054 | +0.015 (-0.033 to +0.063) | 0.79 |
| 2.3.1.243 | lps | LpxM (MsbB) | hei_total | 2,576 | +0.033 | +0.083 (+0.024 to +0.141) | 0.028 |
| 2.3.1.242 | lps | LpxP | upf_pct_energy | 2,455 | -0.193 | -0.074 (-0.125 to -0.023) | 0.069 |
| 2.3.1.242 | lps | LpxP | hei_total | 2,576 | +0.032 | -0.005 (-0.068 to +0.059) | 0.89 |

Codebook: 23 populated variables, 0 empty.

## Outputs

- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/enrichment_per_cluster.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/trend_per_cluster.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/global_tests.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/score_vs_diet.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/ec_vs_diet.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/forest_q4_vs_q1_upf_energy.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/forest_two_tails_upf_energy.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/composition_upf_energy.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/tumap_enriched_clusters_upf_energy.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/forest_q4_vs_q1_upf_weight.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/forest_two_tails_upf_weight.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/composition_upf_weight.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/tumap_enriched_clusters_upf_weight.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/forest_q4_vs_q1_upf_weight_excl_beverages.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/forest_two_tails_upf_weight_excl_beverages.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/composition_upf_weight_excl_beverages.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/tumap_enriched_clusters_upf_weight_excl_beverages.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/forest_q4_vs_q1_hei.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/forest_two_tails_hei.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/composition_hei.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/tumap_enriched_clusters_hei.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/forest_composition_upf_energy_coreAllK.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/score_vs_upf_energy.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/score_vs_hei.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/ec_forest.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/panels
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/variable_codebook.md
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/commands.sh
