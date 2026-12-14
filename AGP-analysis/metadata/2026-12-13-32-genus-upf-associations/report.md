# Step 32 - genus-level associations with UPF % energy and HEI-2010, primary cohort

Genera tested: 276 (step-23 feature set, prevalence >= 10%; of 3,002 level-6 lineages). Cohort samples 9,127. Respondents fitted: UPF 2,455, HEI 2,455.

Model per genus: `y ~ exposure + C(ffq_protocol) + C(year_bin) + bloom_pct + log10_depth`, HC3 SE; y = log2(ppm + 1) (primary) or CLR (sensitivity); effect per 10 % of energy (UPF) or 10 points (HEI); BH across genera. Hit = q_BH < 0.05. The fits are vectorised closed-form OLS with HC3 standard errors, checked against statsmodels on one genus per exposure x transform: upf_pct_energy/log2ppm: statsmodels OLS(HC3) on g__Phocaeicola_A beta -0.00199835 / se 0.00439726 = closed form -0.00199835 / 0.00439726; upf_pct_energy/clr: statsmodels OLS(HC3) on g__Phocaeicola_A beta 0.00144092 / se 0.00259413 = closed form 0.00144092 / 0.00259413; hei_total/log2ppm: statsmodels OLS(HC3) on g__Phocaeicola_A beta -0.0121589 / se 0.00485903 = closed form -0.0121589 / 0.00485903; hei_total/clr: statsmodels OLS(HC3) on g__Phocaeicola_A beta -0.00935653 / se 0.00289369 = closed form -0.00935653 / 0.00289369.

## Counts

| exposure | transform | n | q < 0.05 | higher with exposure | lower with exposure |
|---|---|---|---|---|---|
| upf_pct_energy | log2ppm | 2,455 | 97 | 23 | 74 |
| upf_pct_energy | clr | 2,455 | 109 | 59 | 50 |
| hei_total | log2ppm | 2,455 | 122 | 80 | 42 |
| hei_total | clr | 2,455 | 154 | 67 | 87 |

- UPF vs HEI (log2 ppm): Spearman of the per-genus effects rho = -0.592; genera significant for both 70, of which with opposite sign 67.
- log2 ppm vs CLR (UPF): Spearman of the effects rho = +0.984; significant on both transforms 73.
- Overlap with the step-26 microbiotype-defining genera: 125 of the 276 tested genera define a microbiotype (MWU q < 0.01, |log2FC| >= 1); 56 of the 97 UPF hits are among them (hypergeometric p = 0.0017).

## UPF % energy: top 20 genera higher with UPF (log2 ppm, q < 0.05)

| genus | effect per 10 units (95% CI) | p | q_BH | prevalence | mean ppm | CLR effect (q) | step-26 defining |
|---|---|---|---|---|---|---|---|
| g__Bifidobacterium_388775 | +0.572 (+0.420 to +0.725) | 2.4e-13 | 3.3e-11 | 79% | 9,714 | +0.286 (5.2e-15) | - |
| g__Clostridium_A_51961 | +0.425 (+0.300 to +0.551) | 4.3e-11 | 2.4e-09 | 37% | 325 | +0.153 (7e-12) | - |
| g__Hominenteromicrobium | +0.412 (+0.276 to +0.547) | 3e-09 | 1e-07 | 59% | 677 | +0.179 (1.1e-13) | - |
| g__Acutalibacter | +0.272 (+0.162 to +0.382) | 1.2e-06 | 1.7e-05 | 25% | 190 | +0.100 (9.3e-08) | - |
| g__Eisenbergiella | +0.311 (+0.183 to +0.439) | 2e-06 | 2.5e-05 | 81% | 2,541 | +0.163 (3.3e-09) | - |
| g__Acidaminococcus | +0.228 (+0.125 to +0.332) | 1.6e-05 | 0.00015 | 11% | 428 | +0.106 (5e-06) | - |
| g__Anaeromassilibacillus | +0.249 (+0.135 to +0.363) | 2e-05 | 0.00018 | 34% | 191 | +0.103 (6.3e-08) | - |
| g__Eubacterium_G_180878 | +0.268 (+0.141 to +0.396) | 3.9e-05 | 0.00034 | 77% | 1,455 | +0.146 (8.7e-09) | - |
| g__Soleaferrea | +0.140 (+0.072 to +0.209) | 6.2e-05 | 0.00048 | 10% | 22 | +0.059 (6.3e-08) | - |
| g__Porphyromonas_A | +0.265 (+0.135 to +0.395) | 6.9e-05 | 0.00052 | 33% | 992 | +0.104 (6.6e-05) | - |
| g__Streptococcus | +0.274 (+0.138 to +0.411) | 8.3e-05 | 0.0006 | 73% | 2,212 | +0.123 (2.7e-05) | - |
| g__Ruminococcus_B | +0.222 (+0.095 to +0.348) | 0.0006 | 0.0033 | 31% | 1,107 | +0.094 (0.00075) | neutral+;UPF-low- |
| g__Agathobacter_164117 | +0.203 (+0.083 to +0.322) | 0.00089 | 0.0045 | 95% | 28,261 | +0.137 (4.3e-05) | - |
| g__Longicatena | +0.145 (+0.058 to +0.232) | 0.0011 | 0.0054 | 11% | 122 | +0.068 (0.00028) | - |
| g__Dialister_37762 | +0.297 (+0.116 to +0.477) | 0.0013 | 0.0062 | 60% | 9,524 | +0.162 (0.00028) | - |
| g__Anaerotruncus | +0.207 (+0.080 to +0.335) | 0.0014 | 0.0067 | 60% | 432 | +0.093 (5.2e-06) | - |
| g__Otoolea_135853 | +0.142 (+0.053 to +0.231) | 0.0017 | 0.0078 | 16% | 154 | +0.062 (0.00039) | neutral+;UPF-low- |
| g__Romboutsia_B | +0.213 (+0.072 to +0.354) | 0.003 | 0.012 | 77% | 3,278 | +0.132 (2e-05) | neutral-;UPF-low+ |
| g__UMGS1071 | +0.190 (+0.056 to +0.325) | 0.0057 | 0.019 | 61% | 670 | +0.072 (0.0069) | - |
| g__Pauljensenia | +0.111 (+0.030 to +0.191) | 0.0069 | 0.023 | 18% | 124 | +0.053 (0.0005) | - |

## UPF % energy: top 20 genera lower with UPF

| genus | effect per 10 units (95% CI) | p | q_BH | prevalence | mean ppm | CLR effect (q) | step-26 defining |
|---|---|---|---|---|---|---|---|
| g__G11 | -0.649 (-0.798 to -0.500) | 2.2e-17 | 6e-15 | 38% | 1,486 | -0.235 (1.6e-13) | neutral-;UPF-low+ |
| g__Suilimivivens | -0.474 (-0.603 to -0.346) | 6e-13 | 5.5e-11 | 33% | 488 | -0.139 (1.5e-09) | neutral-;UPF-low+ |
| g__CAG-269 | -0.592 (-0.762 to -0.421) | 1.3e-11 | 8.7e-10 | 73% | 8,625 | -0.229 (3.3e-09) | neutral-;UPF-low+ |
| g__Jutongia | -0.435 (-0.564 to -0.305) | 5.2e-11 | 2.4e-09 | 26% | 515 | -0.139 (4.4e-08) | neutral-;UPF-low+ |
| unclassified f__CAG-508 | -0.549 (-0.728 to -0.370) | 2.1e-09 | 8.3e-08 | 55% | 5,093 | -0.203 (2.4e-07) | neutral-;UPF-low+ |
| g__Eubacterium_J | -0.443 (-0.592 to -0.294) | 6.6e-09 | 2e-07 | 56% | 1,197 | -0.156 (1.7e-08) | neutral-;UPF-low+ |
| g__Eubacterium_R | -0.467 (-0.627 to -0.307) | 1.1e-08 | 3.2e-07 | 51% | 1,611 | -0.136 (4.6e-05) | neutral-;UPF-low+ |
| g__COE1 | -0.422 (-0.568 to -0.276) | 1.6e-08 | 3.9e-07 | 39% | 1,181 | -0.130 (2.9e-05) | neutral-;UPF-low+ |
| unclassified f__UBA660 | -0.435 (-0.585 to -0.284) | 1.7e-08 | 3.9e-07 | 35% | 968 | -0.134 (1e-05) | neutral-;UPF-low+ |
| g__Muricoprocola | -0.328 (-0.443 to -0.213) | 2.2e-08 | 4.6e-07 | 30% | 209 | -0.089 (5.2e-06) | neutral-;UPF-low+ |
| g__Pararoseburia | -0.320 (-0.436 to -0.205) | 5.9e-08 | 1.2e-06 | 24% | 202 | -0.080 (0.00028) | - |
| g__UBA3402 | -0.361 (-0.494 to -0.228) | 1.2e-07 | 2.1e-06 | 60% | 589 | -0.114 (3.1e-06) | - |
| g__RUG13038 | -0.321 (-0.444 to -0.199) | 3e-07 | 5.2e-06 | 23% | 796 | -0.091 (0.00045) | neutral-;UPF-low+ |
| g__Acetatifactor | -0.330 (-0.458 to -0.203) | 4.1e-07 | 6.7e-06 | 86% | 8,360 | -0.143 (3.7e-06) | - |
| g__Angelakisella | -0.393 (-0.549 to -0.237) | 7.9e-07 | 1.2e-05 | 42% | 1,315 | -0.124 (6.1e-05) | neutral-;UPF-low+ |
| g__Limivicinus | -0.387 (-0.543 to -0.231) | 1.2e-06 | 1.7e-05 | 76% | 5,412 | -0.164 (4.5e-07) | neutral-;UPF-low+ |
| g__CAG-194 | -0.238 (-0.335 to -0.140) | 1.9e-06 | 2.5e-05 | 16% | 85 | -0.062 (0.00039) | neutral-;UPF-low+ |
| g__Anaerotardibacter | -0.313 (-0.444 to -0.182) | 3e-06 | 3.6e-05 | 54% | 492 | -0.083 (0.00012) | neutral-;UPF-low+ |
| g__Oxalobacter | -0.285 (-0.406 to -0.164) | 4e-06 | 4.6e-05 | 32% | 217 | -0.071 (0.00045) | neutral-;UPF-low+ |
| g__Ruminococcus_C_59129 | -0.213 (-0.305 to -0.121) | 6e-06 | 6.6e-05 | 12% | 202 | -0.055 (0.0047) | neutral-;UPF-low+ |

## HEI-2010: top 20 genera higher with HEI

| genus | effect per 10 units (95% CI) | p | q_BH | prevalence | mean ppm | CLR effect (q) | step-26 defining |
|---|---|---|---|---|---|---|---|
| g__CAG-269 | +0.893 (+0.687 to +1.099) | 3.4e-17 | 9.4e-15 | 73% | 8,625 | +0.378 (4.3e-17) | neutral-;UPF-low+ |
| g__Eubacterium_J | +0.717 (+0.542 to +0.891) | 1.3e-15 | 1.8e-13 | 56% | 1,197 | +0.222 (3.3e-12) | neutral-;UPF-low+ |
| g__Jutongia | +0.570 (+0.420 to +0.720) | 1.1e-13 | 9.8e-12 | 26% | 515 | +0.181 (1.1e-09) | neutral-;UPF-low+ |
| g__Eubacterium_F | +0.676 (+0.498 to +0.854) | 1.4e-13 | 9.8e-12 | 72% | 2,221 | +0.239 (5.5e-12) | neutral-;UPF-low+ |
| g__Butyribacter | +0.619 (+0.447 to +0.791) | 2e-12 | 1.1e-10 | 64% | 1,347 | +0.208 (8.4e-10) | - |
| g__Haemophilus_D_735815 | +0.615 (+0.441 to +0.790) | 5.3e-12 | 2.4e-10 | 51% | 1,834 | +0.217 (5e-09) | - |
| g__Muricoprocola | +0.461 (+0.326 to +0.596) | 2.8e-11 | 1.1e-09 | 30% | 209 | +0.118 (9.3e-08) | neutral-;UPF-low+ |
| g__Coprococcus_A_121497 | +0.694 (+0.476 to +0.911) | 4.7e-10 | 1.4e-08 | 56% | 6,293 | +0.269 (1.5e-08) | neutral-;UPF-low+ |
| g__Limivicinus | +0.598 (+0.409 to +0.788) | 7.3e-10 | 2e-08 | 76% | 5,412 | +0.234 (1.1e-09) | neutral-;UPF-low+ |
| g__Roseburia_D | +0.404 (+0.276 to +0.533) | 8.5e-10 | 2.1e-08 | 22% | 355 | +0.109 (4.9e-06) | neutral-;UPF-low+ |
| g__RUG13038 | +0.458 (+0.310 to +0.606) | 1.4e-09 | 3.1e-08 | 23% | 796 | +0.144 (2e-06) | neutral-;UPF-low+ |
| g__G11 | +0.545 (+0.367 to +0.723) | 2.3e-09 | 5e-08 | 38% | 1,486 | +0.197 (2e-07) | neutral-;UPF-low+ |
| unclassified f__Butyricicoccaceae | +0.339 (+0.226 to +0.452) | 4.9e-09 | 9.6e-08 | 22% | 136 | +0.087 (4.6e-06) | - |
| g__SFMI01 | +0.619 (+0.406 to +0.832) | 1.4e-08 | 2.5e-07 | 69% | 12,784 | +0.275 (5.2e-09) | neutral-;UPF-low+ |
| g__Veillonella_A | +0.416 (+0.262 to +0.569) | 1.2e-07 | 1.9e-06 | 43% | 979 | +0.122 (0.00014) | - |
| g__CAG-194 | +0.298 (+0.187 to +0.409) | 1.6e-07 | 2.3e-06 | 16% | 85 | +0.081 (3e-05) | neutral-;UPF-low+ |
| g__CAG-273 | +0.590 (+0.365 to +0.815) | 3e-07 | 3.6e-06 | 57% | 7,240 | +0.238 (1.7e-06) | neutral-;UPF-low+ |
| g__CAG-533 | +0.315 (+0.194 to +0.435) | 3.3e-07 | 3.8e-06 | 10% | 592 | +0.111 (1.3e-05) | neutral-;UPF-low+ |
| g__Pararoseburia | +0.352 (+0.216 to +0.488) | 4.1e-07 | 4.5e-06 | 24% | 202 | +0.092 (0.00032) | - |
| g__CAG-302 | +0.463 (+0.281 to +0.646) | 6.8e-07 | 7.2e-06 | 37% | 2,271 | +0.159 (2e-05) | neutral-;UPF-low+ |

## HEI-2010: top 20 genera lower with HEI

| genus | effect per 10 units (95% CI) | p | q_BH | prevalence | mean ppm | CLR effect (q) | step-26 defining |
|---|---|---|---|---|---|---|---|
| g__Negativibacillus | -0.588 (-0.767 to -0.409) | 1.5e-10 | 5.1e-09 | 51% | 784 | -0.241 (6.9e-13) | - |
| g__Otoolea_134252 | -0.353 (-0.483 to -0.223) | 1.1e-07 | 1.8e-06 | 18% | 140 | -0.137 (1.3e-07) | neutral+;UPF-low- |
| g__Ruminococcus_B | -0.443 (-0.608 to -0.277) | 1.6e-07 | 2.3e-06 | 31% | 1,107 | -0.175 (8.7e-07) | neutral+;UPF-low- |
| g__Longicatena | -0.304 (-0.418 to -0.190) | 1.7e-07 | 2.3e-06 | 11% | 122 | -0.119 (3.5e-07) | - |
| g__Ruthenibacterium | -0.455 (-0.627 to -0.283) | 2.3e-07 | 3e-06 | 70% | 1,434 | -0.213 (1.3e-09) | - |
| g__Anaerotignum_189125 | -0.426 (-0.588 to -0.265) | 2.4e-07 | 3e-06 | 38% | 842 | -0.161 (6.8e-07) | - |
| g__Mediterraneibacter_A_155507 | -0.288 (-0.402 to -0.175) | 7.1e-07 | 7.3e-06 | 94% | 6,198 | -0.183 (3.6e-10) | - |
| g__Otoolea_135853 | -0.268 (-0.379 to -0.157) | 2.3e-06 | 2.1e-05 | 16% | 154 | -0.095 (1.3e-05) | neutral+;UPF-low- |
| g__Enterocloster | -0.288 (-0.408 to -0.169) | 2.4e-06 | 2.2e-05 | 87% | 2,913 | -0.155 (5.4e-08) | neutral+;UPF-low- |
| g__Lawsonibacter | -0.277 (-0.397 to -0.157) | 6.5e-06 | 5.1e-05 | 90% | 2,964 | -0.164 (1e-09) | neutral+;UPF-low- |
| g__Holdemania | -0.346 (-0.497 to -0.196) | 7e-06 | 5.3e-05 | 49% | 262 | -0.133 (2.6e-07) | neutral+;UPF-low- |
| g__Porphyromonas_A | -0.346 (-0.510 to -0.183) | 3.4e-05 | 0.0002 | 33% | 992 | -0.152 (2.6e-06) | - |
| g__Eggerthella | -0.259 (-0.388 to -0.130) | 8.4e-05 | 0.00044 | 18% | 90 | -0.103 (2e-05) | neutral+;UPF-low- |
| g__Acutalibacter | -0.270 (-0.411 to -0.128) | 0.00019 | 0.00092 | 25% | 190 | -0.114 (5.6e-06) | - |
| g__Evtepia | -0.293 (-0.448 to -0.138) | 0.00022 | 0.001 | 60% | 432 | -0.126 (9.8e-07) | - |
| g__Acidaminococcus | -0.257 (-0.394 to -0.120) | 0.00023 | 0.001 | 11% | 428 | -0.125 (5.1e-05) | - |
| g__Dielma | -0.203 (-0.317 to -0.090) | 0.00046 | 0.0021 | 15% | 106 | -0.084 (0.00012) | - |
| unclassified f__Acutalibacteraceae | -0.295 (-0.464 to -0.126) | 0.00061 | 0.0027 | 60% | 1,099 | -0.154 (2.8e-06) | - |
| g__Collinsella | -0.298 (-0.468 to -0.127) | 0.00065 | 0.0028 | 71% | 1,445 | -0.133 (6.1e-05) | - |
| g__Ventrisoma | -0.201 (-0.318 to -0.083) | 0.00081 | 0.0034 | 17% | 95 | -0.078 (0.00012) | - |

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
