# Step 32 - genus-level associations with UPF % energy and HEI-2010, primary cohort

Genera tested: 276 (step-23 feature set, prevalence >= 10%; of 3,002 level-6 lineages). Cohort samples 9,127. Respondents fitted: UPF 2,455, HEI 2,455.

Model per genus: `y ~ exposure + C(ffq_protocol) + C(year_bin) + bloom_pct + log10_depth`, HC3 SE; y = log2(ppm + 1) (primary) or CLR (sensitivity); effect per 10 % of energy (UPF) or 10 points (HEI); BH across genera. Hit = q_BH < 0.05. The fits are vectorised closed-form OLS with HC3 standard errors, checked against statsmodels on one genus per exposure x transform: upf_pct_energy/log2ppm: statsmodels OLS(HC3) on g__Phocaeicola_A beta -0.00179642 / se 0.00438418 = closed form -0.00179642 / 0.00438418; upf_pct_energy/clr: statsmodels OLS(HC3) on g__Phocaeicola_A beta 0.0016138 / se 0.00258873 = closed form 0.0016138 / 0.00258873; hei_total/log2ppm: statsmodels OLS(HC3) on g__Phocaeicola_A beta -0.0121589 / se 0.00485903 = closed form -0.0121589 / 0.00485903; hei_total/clr: statsmodels OLS(HC3) on g__Phocaeicola_A beta -0.00935653 / se 0.00289369 = closed form -0.00935653 / 0.00289369.

## Counts

| exposure | transform | n | q < 0.05 | higher with exposure | lower with exposure |
|---|---|---|---|---|---|
| upf_pct_energy | log2ppm | 2,455 | 97 | 23 | 74 |
| upf_pct_energy | clr | 2,455 | 110 | 59 | 51 |
| hei_total | log2ppm | 2,455 | 122 | 80 | 42 |
| hei_total | clr | 2,455 | 154 | 67 | 87 |

- UPF vs HEI (log2 ppm): Spearman of the per-genus effects rho = -0.594; genera significant for both 71, of which with opposite sign 68.
- log2 ppm vs CLR (UPF): Spearman of the effects rho = +0.985; significant on both transforms 74.
- Overlap with the step-26 microbiotype-defining genera: 263 of the 276 tested genera define a microbiotype (MWU q < 0.01, |log2FC| >= 1); 94 of the 97 UPF hits are among them (hypergeometric p = 0.27). With most tested genera defining some microbiotype this overlap test has little power; the informative comparison is per genus (last column of the tables).

## UPF % energy: top 20 genera higher with UPF (log2 ppm, q < 0.05)

| genus | effect per 10 units (95% CI) | p | q_BH | prevalence | mean ppm | CLR effect (q) | step-26 defining |
|---|---|---|---|---|---|---|---|
| g__Bifidobacterium_388775 | +0.572 (+0.420 to +0.724) | 2.1e-13 | 2.9e-11 | 79% | 9,714 | +0.286 (3.7e-15) | MT1-;MT4+;MT6- |
| g__Clostridium_A_51961 | +0.428 (+0.303 to +0.554) | 3e-11 | 1.5e-09 | 37% | 325 | +0.154 (4.1e-12) | MT10-;MT4+;MT5-;MT6+;MT7+;MT9- |
| g__Hominenteromicrobium | +0.409 (+0.274 to +0.544) | 3.2e-09 | 1.1e-07 | 59% | 677 | +0.179 (1.1e-13) | MT10-;MT2+;MT3-;MT4+;MT5-;MT6+;MT9- |
| g__Acutalibacter | +0.271 (+0.161 to +0.380) | 1.3e-06 | 1.8e-05 | 25% | 190 | +0.100 (8.3e-08) | MT10-;MT3-;MT5-;MT6+;MT7+;MT8-;MT9- |
| g__Eisenbergiella | +0.310 (+0.183 to +0.438) | 1.9e-06 | 2.5e-05 | 81% | 2,541 | +0.163 (3.1e-09) | MT10-;MT2+;MT4+;MT5-;MT7+;MT9- |
| g__Anaeromassilibacillus | +0.251 (+0.137 to +0.365) | 1.6e-05 | 0.00015 | 34% | 191 | +0.105 (4.3e-08) | MT10-;MT5-;MT6+;MT7+;MT9- |
| g__Acidaminococcus | +0.227 (+0.124 to +0.331) | 1.7e-05 | 0.00015 | 11% | 428 | +0.106 (4.6e-06) | - |
| g__Eubacterium_G_180878 | +0.269 (+0.141 to +0.396) | 3.7e-05 | 0.00031 | 77% | 1,455 | +0.146 (7e-09) | MT1+;MT2+;MT4+;MT5-;MT9- |
| g__Soleaferrea | +0.143 (+0.075 to +0.212) | 4.4e-05 | 0.00035 | 10% | 22 | +0.060 (3.5e-08) | MT6+ |
| g__Porphyromonas_A | +0.262 (+0.132 to +0.393) | 7.9e-05 | 0.00059 | 33% | 992 | +0.104 (7.4e-05) | MT1-;MT4+;MT5-;MT6+;MT7+ |
| g__Streptococcus | +0.273 (+0.137 to +0.409) | 8.2e-05 | 0.0006 | 73% | 2,212 | +0.123 (2.5e-05) | MT4+;MT7+ |
| g__Ruminococcus_B | +0.218 (+0.092 to +0.344) | 0.0007 | 0.0037 | 31% | 1,107 | +0.093 (0.00083) | MT10-;MT2-;MT3+;MT5-;MT7+;MT8-;MT9+ |
| g__Agathobacter_164117 | +0.201 (+0.082 to +0.320) | 0.00093 | 0.0047 | 95% | 28,261 | +0.136 (4.1e-05) | MT4+;MT5-;MT6-;MT9- |
| g__Dialister_37762 | +0.301 (+0.121 to +0.481) | 0.001 | 0.0051 | 60% | 9,524 | +0.164 (0.0002) | MT1-;MT10+;MT4+;MT6-;MT7+ |
| g__Longicatena | +0.145 (+0.058 to +0.232) | 0.0011 | 0.0051 | 11% | 122 | +0.068 (0.00023) | MT7+ |
| g__Otoolea_135853 | +0.143 (+0.054 to +0.232) | 0.0016 | 0.0069 | 16% | 154 | +0.063 (0.00031) | MT3+;MT5-;MT7+;MT8- |
| g__Anaerotruncus | +0.205 (+0.078 to +0.332) | 0.0016 | 0.0069 | 60% | 432 | +0.093 (5.9e-06) | MT10-;MT2+;MT3-;MT5-;MT6+;MT8+;MT9- |
| g__Romboutsia_B | +0.214 (+0.074 to +0.354) | 0.0028 | 0.011 | 77% | 3,278 | +0.133 (1.6e-05) | MT2+;MT3-;MT4+;MT8+;MT9- |
| g__Pauljensenia | +0.113 (+0.033 to +0.193) | 0.0057 | 0.02 | 18% | 124 | +0.055 (0.00038) | MT7+ |
| g__UMGS1071 | +0.187 (+0.053 to +0.322) | 0.0064 | 0.021 | 61% | 670 | +0.071 (0.0073) | MT10-;MT5-;MT6+;MT7+;MT8-;MT9- |

## UPF % energy: top 20 genera lower with UPF

| genus | effect per 10 units (95% CI) | p | q_BH | prevalence | mean ppm | CLR effect (q) | step-26 defining |
|---|---|---|---|---|---|---|---|
| g__G11 | -0.648 (-0.797 to -0.500) | 2e-17 | 5.5e-15 | 38% | 1,486 | -0.234 (2.1e-13) | MT10-;MT2+;MT3-;MT4+;MT6-;MT7-;MT8+;MT9- |
| g__Suilimivivens | -0.475 (-0.604 to -0.347) | 4.7e-13 | 4.4e-11 | 33% | 488 | -0.139 (1.3e-09) | MT2+;MT3-;MT7-;MT8+;MT9- |
| g__CAG-269 | -0.592 (-0.762 to -0.422) | 1.1e-11 | 7.3e-10 | 73% | 8,625 | -0.229 (3.1e-09) | MT2+;MT3-;MT4+;MT5+;MT7-;MT8+;MT9- |
| g__Jutongia | -0.439 (-0.568 to -0.310) | 3.3e-11 | 1.5e-09 | 26% | 515 | -0.140 (3.1e-08) | MT2+;MT3-;MT4+;MT7-;MT8+;MT9- |
| unclassified f__CAG-508 | -0.556 (-0.735 to -0.377) | 1.2e-09 | 4.8e-08 | 55% | 5,093 | -0.207 (1.3e-07) | MT10-;MT2+;MT3-;MT5+;MT6+;MT7-;MT8+;MT9- |
| g__Eubacterium_J | -0.444 (-0.593 to -0.295) | 5.9e-09 | 1.8e-07 | 56% | 1,197 | -0.155 (1.6e-08) | MT2+;MT3-;MT4+;MT5-;MT6+;MT8+;MT9- |
| g__Eubacterium_R | -0.470 (-0.630 to -0.310) | 8.9e-09 | 2.5e-07 | 51% | 1,611 | -0.137 (4e-05) | MT2+;MT3-;MT4+;MT7-;MT8+;MT9- |
| unclassified f__UBA660 | -0.441 (-0.591 to -0.290) | 1e-08 | 2.6e-07 | 35% | 968 | -0.137 (5.9e-06) | MT1-;MT2+;MT3-;MT5+;MT7-;MT8+;MT9- |
| g__Muricoprocola | -0.330 (-0.444 to -0.215) | 1.8e-08 | 4.1e-07 | 30% | 209 | -0.089 (4.7e-06) | MT2+;MT3-;MT4+;MT6-;MT7-;MT8+;MT9- |
| g__COE1 | -0.418 (-0.564 to -0.272) | 2.1e-08 | 4.4e-07 | 39% | 1,181 | -0.128 (3.9e-05) | MT2+;MT3-;MT5-;MT7-;MT8+;MT9- |
| g__Pararoseburia | -0.325 (-0.440 to -0.209) | 3.7e-08 | 7.3e-07 | 24% | 202 | -0.081 (0.00022) | MT10+;MT2+;MT3-;MT7-;MT8+;MT9- |
| g__UBA3402 | -0.364 (-0.497 to -0.231) | 8.7e-08 | 1.6e-06 | 60% | 589 | -0.115 (2.4e-06) | MT1+;MT10+;MT2+;MT3-;MT4+;MT5-;MT6-;MT7-;MT8+;MT9- |
| g__RUG13038 | -0.317 (-0.440 to -0.194) | 4.4e-07 | 7.3e-06 | 23% | 796 | -0.089 (0.00065) | MT1-;MT2+;MT3-;MT5+;MT6-;MT7-;MT8+;MT9- |
| g__Acetatifactor | -0.328 (-0.455 to -0.201) | 4.5e-07 | 7.3e-06 | 86% | 8,360 | -0.142 (4.6e-06) | MT1+;MT10+;MT2+;MT3-;MT4+;MT5-;MT7-;MT8+;MT9- |
| g__Angelakisella | -0.394 (-0.549 to -0.239) | 7e-07 | 1.1e-05 | 42% | 1,315 | -0.124 (6e-05) | MT1-;MT2+;MT3-;MT6+;MT7-;MT8+;MT9- |
| g__Limivicinus | -0.385 (-0.541 to -0.230) | 1.2e-06 | 1.8e-05 | 76% | 5,412 | -0.163 (5.2e-07) | MT2+;MT3-;MT4+;MT6+;MT7-;MT8+;MT9- |
| g__Anaerotardibacter | -0.318 (-0.448 to -0.187) | 2e-06 | 2.6e-05 | 54% | 492 | -0.085 (7.9e-05) | MT10-;MT2+;MT3-;MT4+;MT6+;MT7-;MT8+;MT9- |
| g__CAG-194 | -0.236 (-0.333 to -0.138) | 2.3e-06 | 2.7e-05 | 16% | 85 | -0.061 (0.0005) | MT2+;MT3-;MT9- |
| g__Oxalobacter | -0.284 (-0.405 to -0.164) | 4e-06 | 4.6e-05 | 32% | 217 | -0.070 (0.0005) | MT10-;MT2+;MT3-;MT6+;MT7-;MT8+;MT9- |
| g__UBA737 | -0.311 (-0.443 to -0.178) | 4.7e-06 | 5.2e-05 | 38% | 551 | -0.087 (0.0004) | MT1-;MT2+;MT3-;MT7-;MT8+;MT9- |

## HEI-2010: top 20 genera higher with HEI

| genus | effect per 10 units (95% CI) | p | q_BH | prevalence | mean ppm | CLR effect (q) | step-26 defining |
|---|---|---|---|---|---|---|---|
| g__CAG-269 | +0.893 (+0.687 to +1.099) | 3.4e-17 | 9.4e-15 | 73% | 8,625 | +0.378 (4.3e-17) | MT2+;MT3-;MT4+;MT5+;MT7-;MT8+;MT9- |
| g__Eubacterium_J | +0.717 (+0.542 to +0.891) | 1.3e-15 | 1.8e-13 | 56% | 1,197 | +0.222 (3.3e-12) | MT2+;MT3-;MT4+;MT5-;MT6+;MT8+;MT9- |
| g__Jutongia | +0.570 (+0.420 to +0.720) | 1.1e-13 | 9.8e-12 | 26% | 515 | +0.181 (1.1e-09) | MT2+;MT3-;MT4+;MT7-;MT8+;MT9- |
| g__Eubacterium_F | +0.676 (+0.498 to +0.854) | 1.4e-13 | 9.8e-12 | 72% | 2,221 | +0.239 (5.5e-12) | MT1+;MT10-;MT2+;MT3-;MT4+;MT5-;MT7-;MT8+;MT9- |
| g__Butyribacter | +0.619 (+0.447 to +0.791) | 2e-12 | 1.1e-10 | 64% | 1,347 | +0.208 (8.4e-10) | MT1+;MT2+;MT4+;MT5-;MT6-;MT8+;MT9- |
| g__Haemophilus_D_735815 | +0.615 (+0.441 to +0.790) | 5.3e-12 | 2.4e-10 | 51% | 1,834 | +0.217 (5e-09) | MT10+;MT4+;MT6-;MT7-;MT8+ |
| g__Muricoprocola | +0.461 (+0.326 to +0.596) | 2.8e-11 | 1.1e-09 | 30% | 209 | +0.118 (9.3e-08) | MT2+;MT3-;MT4+;MT6-;MT7-;MT8+;MT9- |
| g__Coprococcus_A_121497 | +0.694 (+0.476 to +0.911) | 4.7e-10 | 1.4e-08 | 56% | 6,293 | +0.269 (1.5e-08) | MT10+;MT2+;MT3-;MT4+;MT5+;MT6-;MT7-;MT8+;MT9- |
| g__Limivicinus | +0.598 (+0.409 to +0.788) | 7.3e-10 | 2e-08 | 76% | 5,412 | +0.234 (1.1e-09) | MT2+;MT3-;MT4+;MT6+;MT7-;MT8+;MT9- |
| g__Roseburia_D | +0.404 (+0.276 to +0.533) | 8.5e-10 | 2.1e-08 | 22% | 355 | +0.109 (4.9e-06) | MT2+;MT3-;MT4+;MT6-;MT7-;MT8+;MT9- |
| g__RUG13038 | +0.458 (+0.310 to +0.606) | 1.4e-09 | 3.1e-08 | 23% | 796 | +0.144 (2e-06) | MT1-;MT2+;MT3-;MT5+;MT6-;MT7-;MT8+;MT9- |
| g__G11 | +0.545 (+0.367 to +0.723) | 2.3e-09 | 5e-08 | 38% | 1,486 | +0.197 (2e-07) | MT10-;MT2+;MT3-;MT4+;MT6-;MT7-;MT8+;MT9- |
| unclassified f__Butyricicoccaceae | +0.339 (+0.226 to +0.452) | 4.9e-09 | 9.6e-08 | 22% | 136 | +0.087 (4.6e-06) | MT2+;MT3-;MT8+;MT9- |
| g__SFMI01 | +0.619 (+0.406 to +0.832) | 1.4e-08 | 2.5e-07 | 69% | 12,784 | +0.275 (5.2e-09) | MT2+;MT3-;MT4+;MT5+;MT7-;MT8+;MT9- |
| g__Veillonella_A | +0.416 (+0.262 to +0.569) | 1.2e-07 | 1.9e-06 | 43% | 979 | +0.122 (0.00014) | MT10+;MT4+;MT6- |
| g__CAG-194 | +0.298 (+0.187 to +0.409) | 1.6e-07 | 2.3e-06 | 16% | 85 | +0.081 (3e-05) | MT2+;MT3-;MT9- |
| g__CAG-273 | +0.590 (+0.365 to +0.815) | 3e-07 | 3.6e-06 | 57% | 7,240 | +0.238 (1.7e-06) | MT1-;MT2+;MT3-;MT4+;MT5+;MT7-;MT8+;MT9- |
| g__CAG-533 | +0.315 (+0.194 to +0.435) | 3.3e-07 | 3.8e-06 | 10% | 592 | +0.111 (1.3e-05) | MT2+;MT3-;MT7-;MT8+;MT9- |
| g__Pararoseburia | +0.352 (+0.216 to +0.488) | 4.1e-07 | 4.5e-06 | 24% | 202 | +0.092 (0.00032) | MT10+;MT2+;MT3-;MT7-;MT8+;MT9- |
| g__CAG-302 | +0.463 (+0.281 to +0.646) | 6.8e-07 | 7.2e-06 | 37% | 2,271 | +0.159 (2e-05) | MT1-;MT2+;MT3-;MT5+;MT7-;MT8+;MT9- |

## HEI-2010: top 20 genera lower with HEI

| genus | effect per 10 units (95% CI) | p | q_BH | prevalence | mean ppm | CLR effect (q) | step-26 defining |
|---|---|---|---|---|---|---|---|
| g__Negativibacillus | -0.588 (-0.767 to -0.409) | 1.5e-10 | 5.1e-09 | 51% | 784 | -0.241 (6.9e-13) | MT10-;MT2+;MT3-;MT5-;MT6+;MT7+;MT9- |
| g__Otoolea_134252 | -0.353 (-0.483 to -0.223) | 1.1e-07 | 1.8e-06 | 18% | 140 | -0.137 (1.3e-07) | MT10-;MT2-;MT3+;MT5-;MT6+;MT7+;MT8- |
| g__Ruminococcus_B | -0.443 (-0.608 to -0.277) | 1.6e-07 | 2.3e-06 | 31% | 1,107 | -0.175 (8.7e-07) | MT10-;MT2-;MT3+;MT5-;MT7+;MT8-;MT9+ |
| g__Longicatena | -0.304 (-0.418 to -0.190) | 1.7e-07 | 2.3e-06 | 11% | 122 | -0.119 (3.5e-07) | MT7+ |
| g__Ruthenibacterium | -0.455 (-0.627 to -0.283) | 2.3e-07 | 3e-06 | 70% | 1,434 | -0.213 (1.3e-09) | MT10-;MT5-;MT6+;MT7+;MT8-;MT9- |
| g__Anaerotignum_189125 | -0.426 (-0.588 to -0.265) | 2.4e-07 | 3e-06 | 38% | 842 | -0.161 (6.8e-07) | MT10-;MT5-;MT7+;MT9- |
| g__Mediterraneibacter_A_155507 | -0.288 (-0.402 to -0.175) | 7.1e-07 | 7.3e-06 | 94% | 6,198 | -0.183 (3.6e-10) | MT4+;MT5-;MT6+;MT7+;MT9- |
| g__Otoolea_135853 | -0.268 (-0.379 to -0.157) | 2.3e-06 | 2.1e-05 | 16% | 154 | -0.095 (1.3e-05) | MT3+;MT5-;MT7+;MT8- |
| g__Enterocloster | -0.288 (-0.408 to -0.169) | 2.4e-06 | 2.2e-05 | 87% | 2,913 | -0.155 (5.4e-08) | MT3+;MT4+;MT5-;MT7+;MT9- |
| g__Lawsonibacter | -0.277 (-0.397 to -0.157) | 6.5e-06 | 5.1e-05 | 90% | 2,964 | -0.164 (1e-09) | MT10-;MT3+;MT5-;MT6+;MT7+;MT9- |
| g__Holdemania | -0.346 (-0.497 to -0.196) | 7e-06 | 5.3e-05 | 49% | 262 | -0.133 (2.6e-07) | MT10-;MT5-;MT6+;MT7+;MT8-;MT9- |
| g__Porphyromonas_A | -0.346 (-0.510 to -0.183) | 3.4e-05 | 0.0002 | 33% | 992 | -0.152 (2.6e-06) | MT1-;MT4+;MT5-;MT6+;MT7+ |
| g__Eggerthella | -0.259 (-0.388 to -0.130) | 8.4e-05 | 0.00044 | 18% | 90 | -0.103 (2e-05) | MT10-;MT5-;MT7+;MT8- |
| g__Acutalibacter | -0.270 (-0.411 to -0.128) | 0.00019 | 0.00092 | 25% | 190 | -0.114 (5.6e-06) | MT10-;MT3-;MT5-;MT6+;MT7+;MT8-;MT9- |
| g__Evtepia | -0.293 (-0.448 to -0.138) | 0.00022 | 0.001 | 60% | 432 | -0.126 (9.8e-07) | MT10-;MT2+;MT3-;MT4+;MT5-;MT6+;MT7+;MT9- |
| g__Acidaminococcus | -0.257 (-0.394 to -0.120) | 0.00023 | 0.001 | 11% | 428 | -0.125 (5.1e-05) | - |
| g__Dielma | -0.203 (-0.317 to -0.090) | 0.00046 | 0.0021 | 15% | 106 | -0.084 (0.00012) | MT10-;MT6+;MT7+;MT8- |
| unclassified f__Acutalibacteraceae | -0.295 (-0.464 to -0.126) | 0.00061 | 0.0027 | 60% | 1,099 | -0.154 (2.8e-06) | MT10-;MT2+;MT3-;MT5-;MT6+;MT7+;MT9- |
| g__Collinsella | -0.298 (-0.468 to -0.127) | 0.00065 | 0.0028 | 71% | 1,445 | -0.133 (6.1e-05) | MT4+;MT8+;MT9- |
| g__Ventrisoma | -0.201 (-0.318 to -0.083) | 0.00081 | 0.0034 | 17% | 95 | -0.078 (0.00012) | MT10-;MT6+;MT7+;MT9- |

Figures: `volcano_upf_hei.png` (both exposures, step-26 defining genera outlined), `forest_top_hits.png` (UPF hits with the CLR estimate beside).

Effects are associations in respondents after protocol, era, bloom and depth adjustment; a per-10 % effect of 0.3 in log2 ppm is a 23% change in abundance per 10 % of energy.

## Outputs

- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-32-genus-upf-associations/genus_associations.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-32-genus-upf-associations/genus_associations_wide.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-32-genus-upf-associations/top_hits.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-32-genus-upf-associations/volcano_upf_hei.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-32-genus-upf-associations/forest_top_hits.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-32-genus-upf-associations/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-32-genus-upf-associations/commands.sh
