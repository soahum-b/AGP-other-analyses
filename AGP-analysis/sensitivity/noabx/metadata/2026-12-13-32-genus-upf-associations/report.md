# Step 32 - genus-level associations with UPF % energy and HEI-2010, noabx cohort

Genera tested: 272 (step-23 feature set, prevalence >= 10%; of 3,187 level-6 lineages). Cohort samples 12,238. Respondents fitted: UPF 3,338, HEI 3,338.

Model per genus: `y ~ exposure + C(ffq_protocol) + C(year_bin) + bloom_pct + log10_depth`, HC3 SE; y = log2(ppm + 1) (primary) or CLR (sensitivity); effect per 10 % of energy (UPF) or 10 points (HEI); BH across genera. Hit = q_BH < 0.05. The fits are vectorised closed-form OLS with HC3 standard errors, checked against statsmodels on one genus per exposure x transform: upf_pct_energy/log2ppm: statsmodels OLS(HC3) on g__Phocaeicola_A beta 0.00103259 / se 0.00367113 = closed form 0.00103259 / 0.00367113; upf_pct_energy/clr: statsmodels OLS(HC3) on g__Phocaeicola_A beta 0.00326497 / se 0.00216519 = closed form 0.00326497 / 0.00216519; hei_total/log2ppm: statsmodels OLS(HC3) on g__Phocaeicola_A beta -0.00837049 / se 0.00462296 = closed form -0.00837049 / 0.00462296; hei_total/clr: statsmodels OLS(HC3) on g__Phocaeicola_A beta -0.00773618 / se 0.00263064 = closed form -0.00773618 / 0.00263064.

## Counts

| exposure | transform | n | q < 0.05 | higher with exposure | lower with exposure |
|---|---|---|---|---|---|
| upf_pct_energy | log2ppm | 3,338 | 119 | 25 | 94 |
| upf_pct_energy | clr | 3,338 | 149 | 83 | 66 |
| hei_total | log2ppm | 3,338 | 138 | 89 | 49 |
| hei_total | clr | 3,338 | 173 | 75 | 98 |

- UPF vs HEI (log2 ppm): Spearman of the per-genus effects rho = -0.678; genera significant for both 85, of which with opposite sign 81.
- log2 ppm vs CLR (UPF): Spearman of the effects rho = +0.987; significant on both transforms 90.
- Overlap with the step-26 microbiotype-defining genera: 163 of the 272 tested genera define a microbiotype (MWU q < 0.01, |log2FC| >= 1); 85 of the 119 UPF hits are among them (hypergeometric p = 0.00046).

## UPF % energy: top 20 genera higher with UPF (log2 ppm, q < 0.05)

| genus | effect per 10 units (95% CI) | p | q_BH | prevalence | mean ppm | CLR effect (q) | step-26 defining |
|---|---|---|---|---|---|---|---|
| g__Clostridium_A_51961 | +0.405 (+0.301 to +0.510) | 3.9e-14 | 1.8e-12 | 38% | 350 | +0.150 (3.2e-17) | - |
| g__Bifidobacterium_388775 | +0.500 (+0.369 to +0.630) | 6.8e-14 | 2.6e-12 | 79% | 10,213 | +0.253 (7.1e-17) | - |
| g__Hominenteromicrobium | +0.419 (+0.306 to +0.533) | 4.8e-13 | 1.3e-11 | 59% | 706 | +0.186 (1.2e-20) | UPF-high- |
| g__Anaeromassilibacillus | +0.251 (+0.156 to +0.346) | 2.4e-07 | 2.4e-06 | 34% | 198 | +0.107 (4.1e-12) | - |
| g__Acidaminococcus | +0.228 (+0.139 to +0.317) | 5.3e-07 | 4.9e-06 | 12% | 556 | +0.111 (1.1e-08) | - |
| g__Acutalibacter | +0.229 (+0.136 to +0.321) | 1.3e-06 | 1.1e-05 | 25% | 198 | +0.092 (1.4e-09) | UPF-high- |
| g__Eisenbergiella | +0.265 (+0.158 to +0.372) | 1.4e-06 | 1.1e-05 | 80% | 2,547 | +0.147 (2.8e-11) | - |
| g__Soleaferrea | +0.126 (+0.071 to +0.182) | 6.9e-06 | 4.5e-05 | 10% | 21 | +0.059 (2.9e-12) | - |
| g__Dialister_37762 | +0.342 (+0.192 to +0.491) | 7.9e-06 | 4.8e-05 | 60% | 9,630 | +0.175 (5.7e-07) | - |
| g__Eubacterium_G_180878 | +0.229 (+0.122 to +0.337) | 2.8e-05 | 0.00015 | 76% | 1,415 | +0.129 (2.4e-10) | - |
| g__Longicatena | +0.157 (+0.078 to +0.236) | 0.0001 | 0.00046 | 12% | 152 | +0.073 (2.8e-06) | - |
| g__Streptococcus | +0.227 (+0.111 to +0.343) | 0.00013 | 0.00057 | 74% | 2,598 | +0.112 (3.7e-06) | - |
| g__Ruminococcus_B | +0.207 (+0.098 to +0.317) | 0.00021 | 0.00084 | 33% | 1,173 | +0.096 (3.6e-05) | UPF-high+;UPF-low- |
| g__Agathobacter_164117 | +0.186 (+0.084 to +0.288) | 0.00036 | 0.0013 | 94% | 28,068 | +0.140 (3.5e-07) | UPF-high+ |
| g__Mediterraneibacter_A_155507 | +0.137 (+0.059 to +0.214) | 0.00053 | 0.0019 | 94% | 6,290 | +0.084 (1.2e-05) | - |
| g__Otoolea_135853 | +0.134 (+0.055 to +0.212) | 0.00084 | 0.0027 | 17% | 191 | +0.066 (1.1e-05) | UPF-high+;UPF-low- |
| g__Clostridium_AQ | +0.121 (+0.049 to +0.193) | 0.00098 | 0.0031 | 16% | 142 | +0.057 (1.2e-05) | - |
| g__Porphyromonas_A | +0.184 (+0.074 to +0.295) | 0.0011 | 0.0033 | 33% | 999 | +0.089 (5.3e-05) | - |
| g__Enterocloster | +0.136 (+0.052 to +0.221) | 0.0015 | 0.0046 | 88% | 3,216 | +0.092 (5.5e-06) | UPF-high+;UPF-low- |
| g__Peptoniphilus_A | +0.158 (+0.060 to +0.256) | 0.0017 | 0.0049 | 25% | 657 | +0.071 (0.00017) | - |

## UPF % energy: top 20 genera lower with UPF

| genus | effect per 10 units (95% CI) | p | q_BH | prevalence | mean ppm | CLR effect (q) | step-26 defining |
|---|---|---|---|---|---|---|---|
| g__G11 | -0.639 (-0.758 to -0.521) | 6.7e-26 | 1.8e-23 | 36% | 1,432 | -0.225 (2.9e-20) | UPF-high-;UPF-low+ |
| g__CAG-269 | -0.651 (-0.793 to -0.510) | 2.5e-19 | 3.3e-17 | 70% | 8,274 | -0.245 (4.6e-16) | UPF-high-;UPF-low+ |
| g__Eubacterium_J | -0.514 (-0.634 to -0.393) | 9.4e-17 | 8.6e-15 | 54% | 1,141 | -0.171 (4.6e-16) | UPF-high-;UPF-low+ |
| g__Jutongia | -0.427 (-0.530 to -0.324) | 5e-16 | 3.4e-14 | 24% | 481 | -0.133 (8e-12) | UPF-high-;UPF-low+ |
| g__Suilimivivens | -0.425 (-0.529 to -0.322) | 1e-15 | 5.6e-14 | 32% | 466 | -0.117 (2.8e-11) | UPF-high-;UPF-low+ |
| g__Muricoprocola | -0.346 (-0.438 to -0.255) | 1.2e-13 | 4e-12 | 28% | 193 | -0.089 (1.6e-09) | UPF-high-;UPF-low+ |
| g__UBA3402 | -0.413 (-0.523 to -0.303) | 1.9e-13 | 5.9e-12 | 58% | 563 | -0.126 (2.6e-11) | UPF-high- |
| g__RUG13038 | -0.352 (-0.448 to -0.257) | 6e-13 | 1.5e-11 | 21% | 763 | -0.101 (1.6e-07) | UPF-high-;UPF-low+ |
| unclassified f__UBA660 | -0.426 (-0.544 to -0.307) | 2.2e-12 | 5e-11 | 33% | 893 | -0.130 (7.9e-09) | neutral-;UPF-high-;UPF-low+ |
| g__CAG-194 | -0.268 (-0.343 to -0.194) | 2.4e-12 | 5e-11 | 14% | 82 | -0.064 (6.5e-07) | UPF-high-;UPF-low+ |
| g__Eubacterium_R | -0.455 (-0.585 to -0.325) | 7.6e-12 | 1.5e-10 | 49% | 1,544 | -0.131 (3.5e-07) | UPF-high-;UPF-low+ |
| g__COE1 | -0.414 (-0.533 to -0.295) | 1.1e-11 | 2.1e-10 | 38% | 1,117 | -0.123 (1.8e-07) | UPF-high-;UPF-low+ |
| g__Laedolimicola | -0.355 (-0.462 to -0.249) | 6.5e-11 | 1.1e-09 | 57% | 434 | -0.083 (2.4e-06) | UPF-high- |
| unclassified f__CAG-508 | -0.485 (-0.631 to -0.339) | 8.1e-11 | 1.3e-09 | 53% | 4,834 | -0.170 (3.9e-08) | UPF-high-;UPF-low+ |
| g__Pararoseburia | -0.309 (-0.406 to -0.213) | 3.9e-10 | 5.9e-09 | 23% | 192 | -0.070 (5.1e-05) | UPF-high- |
| g__SFMI01 | -0.460 (-0.608 to -0.312) | 1.2e-09 | 1.7e-08 | 66% | 11,751 | -0.182 (1.1e-08) | neutral-;UPF-high-;UPF-low+ |
| g__Angelakisella | -0.386 (-0.511 to -0.260) | 2.1e-09 | 2.7e-08 | 40% | 1,235 | -0.114 (1.8e-06) | UPF-high-;UPF-low+ |
| g__Acetatifactor | -0.337 (-0.447 to -0.227) | 2.1e-09 | 2.7e-08 | 84% | 8,113 | -0.142 (1.1e-08) | UPF-high- |
| g__Limivicinus | -0.389 (-0.518 to -0.260) | 4.2e-09 | 5.1e-08 | 75% | 5,118 | -0.162 (3.1e-10) | UPF-high-;UPF-low+ |
| g__Oxalobacter | -0.286 (-0.386 to -0.187) | 1.8e-08 | 2.1e-07 | 30% | 199 | -0.066 (2.7e-05) | UPF-high-;UPF-low+ |

## HEI-2010: top 20 genera higher with HEI

| genus | effect per 10 units (95% CI) | p | q_BH | prevalence | mean ppm | CLR effect (q) | step-26 defining |
|---|---|---|---|---|---|---|---|
| g__CAG-269 | +0.930 (+0.758 to +1.101) | 4.7e-26 | 1.3e-23 | 70% | 8,274 | +0.377 (2.5e-25) | UPF-high-;UPF-low+ |
| g__Eubacterium_J | +0.714 (+0.570 to +0.857) | 3.6e-22 | 4.9e-20 | 54% | 1,141 | +0.220 (8.6e-19) | UPF-high-;UPF-low+ |
| g__Jutongia | +0.558 (+0.439 to +0.676) | 4.6e-20 | 4.2e-18 | 24% | 481 | +0.170 (1.8e-13) | UPF-high-;UPF-low+ |
| g__Eubacterium_F | +0.674 (+0.526 to +0.823) | 9.9e-19 | 6.7e-17 | 70% | 2,144 | +0.236 (4.3e-17) | UPF-high-;UPF-low+ |
| g__Muricoprocola | +0.474 (+0.364 to +0.584) | 3.6e-17 | 1.8e-15 | 28% | 193 | +0.124 (4.3e-13) | UPF-high-;UPF-low+ |
| g__Roseburia_D | +0.413 (+0.314 to +0.513) | 5.5e-16 | 2.1e-14 | 21% | 328 | +0.105 (3.7e-09) | UPF-high-;UPF-low+ |
| g__SFMI01 | +0.724 (+0.548 to +0.900) | 1e-15 | 3.4e-14 | 66% | 11,751 | +0.300 (7.5e-16) | neutral-;UPF-high-;UPF-low+ |
| g__Butyribacter | +0.594 (+0.449 to +0.738) | 1.2e-15 | 3.6e-14 | 63% | 1,302 | +0.203 (1.8e-13) | - |
| g__G11 | +0.593 (+0.448 to +0.738) | 1.4e-15 | 3.9e-14 | 36% | 1,432 | +0.211 (1.9e-12) | UPF-high-;UPF-low+ |
| g__Coprococcus_A_121497 | +0.716 (+0.538 to +0.894) | 4.5e-15 | 1.1e-13 | 53% | 5,894 | +0.275 (2.2e-13) | UPF-high-;UPF-low+ |
| unclassified f__Butyricicoccaceae | +0.346 (+0.256 to +0.435) | 4.4e-14 | 1e-12 | 21% | 128 | +0.086 (5e-09) | UPF-high- |
| g__RUG13038 | +0.444 (+0.327 to +0.561) | 1e-13 | 2.1e-12 | 21% | 763 | +0.131 (1.7e-08) | UPF-high-;UPF-low+ |
| g__Limivicinus | +0.594 (+0.438 to +0.750) | 1.1e-13 | 2.1e-12 | 75% | 5,118 | +0.235 (1.5e-14) | UPF-high-;UPF-low+ |
| g__CAG-302 | +0.540 (+0.395 to +0.685) | 3.6e-13 | 6.5e-12 | 34% | 2,181 | +0.186 (7.1e-11) | neutral-;UPF-high-;UPF-low+ |
| g__Haemophilus_D_735815 | +0.537 (+0.389 to +0.684) | 1.3e-12 | 2.2e-11 | 51% | 1,920 | +0.176 (2.2e-08) | - |
| g__CAG-194 | +0.311 (+0.224 to +0.398) | 2.5e-12 | 4.1e-11 | 14% | 82 | +0.081 (4.7e-08) | UPF-high-;UPF-low+ |
| unclassified f__UBA660 | +0.477 (+0.337 to +0.618) | 3.2e-11 | 4.3e-10 | 33% | 893 | +0.163 (2.6e-10) | neutral-;UPF-high-;UPF-low+ |
| g__CAG-273 | +0.625 (+0.440 to +0.810) | 4.3e-11 | 5.6e-10 | 55% | 6,895 | +0.252 (1.4e-10) | neutral-;UPF-high-;UPF-low+ |
| g__Lachnospira | +0.367 (+0.255 to +0.480) | 1.7e-10 | 2.1e-09 | 95% | 13,791 | +0.174 (1.8e-10) | - |
| g__Pararoseburia | +0.359 (+0.248 to +0.471) | 3.1e-10 | 3.5e-09 | 23% | 192 | +0.093 (4.2e-06) | UPF-high- |

## HEI-2010: top 20 genera lower with HEI

| genus | effect per 10 units (95% CI) | p | q_BH | prevalence | mean ppm | CLR effect (q) | step-26 defining |
|---|---|---|---|---|---|---|---|
| g__Negativibacillus | -0.634 (-0.781 to -0.487) | 4e-17 | 1.8e-15 | 52% | 834 | -0.263 (6.2e-23) | neutral+;UPF-high- |
| g__Otoolea_134252 | -0.387 (-0.495 to -0.278) | 3.3e-12 | 5e-11 | 19% | 154 | -0.148 (5.7e-13) | UPF-high+;UPF-low- |
| g__Anaerotignum_189125 | -0.471 (-0.606 to -0.336) | 8.9e-12 | 1.3e-10 | 38% | 907 | -0.183 (5.2e-12) | UPF-low- |
| g__Mediterraneibacter_A_155507 | -0.318 (-0.413 to -0.223) | 5.1e-11 | 6.3e-10 | 94% | 6,290 | -0.199 (9.1e-18) | - |
| g__Otoolea_135853 | -0.320 (-0.420 to -0.219) | 4.3e-10 | 4.7e-09 | 17% | 191 | -0.118 (5.6e-10) | UPF-high+;UPF-low- |
| g__Ruminococcus_B | -0.434 (-0.575 to -0.293) | 1.7e-09 | 1.8e-08 | 33% | 1,173 | -0.181 (9e-10) | UPF-high+;UPF-low- |
| g__Enterocloster | -0.285 (-0.387 to -0.182) | 5.5e-08 | 4.3e-07 | 88% | 3,216 | -0.167 (2.4e-12) | UPF-high+;UPF-low- |
| g__Longicatena | -0.268 (-0.367 to -0.169) | 1.1e-07 | 8.6e-07 | 12% | 152 | -0.109 (1.2e-08) | - |
| g__Holdemania | -0.307 (-0.430 to -0.184) | 9.8e-07 | 6.5e-06 | 49% | 269 | -0.125 (5.2e-10) | UPF-low- |
| g__Ruthenibacterium | -0.350 (-0.492 to -0.208) | 1.5e-06 | 9.6e-06 | 70% | 1,445 | -0.175 (2.6e-10) | - |
| g__Pauljensenia | -0.223 (-0.317 to -0.130) | 3e-06 | 1.8e-05 | 19% | 123 | -0.084 (4.5e-07) | - |
| g__Acidaminococcus | -0.264 (-0.376 to -0.153) | 3.5e-06 | 2e-05 | 12% | 556 | -0.136 (3e-08) | - |
| g__Faecalimonas | -0.270 (-0.391 to -0.149) | 1.2e-05 | 6.1e-05 | 25% | 1,028 | -0.114 (1.5e-06) | - |
| g__Porphyromonas_A | -0.312 (-0.452 to -0.172) | 1.3e-05 | 6.7e-05 | 33% | 999 | -0.143 (4.5e-07) | - |
| g__Emergencia | -0.224 (-0.329 to -0.120) | 2.5e-05 | 0.00011 | 18% | 139 | -0.095 (6.9e-08) | neutral+ |
| g__Eggerthella | -0.216 (-0.324 to -0.109) | 8e-05 | 0.00032 | 19% | 100 | -0.096 (4.5e-07) | UPF-low- |
| g__Bilophila | -0.287 (-0.431 to -0.143) | 9.6e-05 | 0.00036 | 76% | 1,939 | -0.173 (1.5e-09) | - |
| g__Hungatella_A_128155 | -0.237 (-0.357 to -0.117) | 0.00011 | 0.00039 | 23% | 388 | -0.095 (3.1e-05) | UPF-low- |
| g__Evtepia | -0.251 (-0.381 to -0.122) | 0.00015 | 0.00051 | 59% | 432 | -0.113 (2.6e-08) | UPF-high- |
| g__Collinsella | -0.278 (-0.422 to -0.133) | 0.00017 | 0.00059 | 71% | 1,491 | -0.132 (1.1e-06) | - |

Figures: `volcano_upf_hei.png` (both exposures, step-26 defining genera outlined), `forest_top_hits.png` (UPF hits with the CLR estimate beside).

Effects are associations in respondents after protocol, era, bloom and depth adjustment; a per-10 % effect of 0.3 in log2 ppm is a 23% change in abundance per 10 % of energy.

## Outputs

- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-32-genus-upf-associations/genus_associations.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-32-genus-upf-associations/genus_associations_wide.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-32-genus-upf-associations/top_hits.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-32-genus-upf-associations/volcano_upf_hei.png
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-32-genus-upf-associations/forest_top_hits.png
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-32-genus-upf-associations/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-13-32-genus-upf-associations/commands.sh
