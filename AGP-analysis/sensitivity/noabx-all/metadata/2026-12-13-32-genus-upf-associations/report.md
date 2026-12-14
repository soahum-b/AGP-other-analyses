# Step 32 - genus-level associations with UPF % energy and HEI-2010, noabx-all cohort

Genera tested: 268 (step-23 feature set, prevalence >= 10%; of 3,372 level-6 lineages). Cohort samples 15,478. Respondents fitted: UPF 3,566, HEI 3,566.

Model per genus: `y ~ exposure + C(ffq_protocol) + C(year_bin) + bloom_pct + log10_depth`, HC3 SE; y = log2(ppm + 1) (primary) or CLR (sensitivity); effect per 10 % of energy (UPF) or 10 points (HEI); BH across genera. Hit = q_BH < 0.05. The fits are vectorised closed-form OLS with HC3 standard errors, checked against statsmodels on one genus per exposure x transform: upf_pct_energy/log2ppm: statsmodels OLS(HC3) on g__Phocaeicola_A beta 0.000979544 / se 0.00361263 = closed form 0.000979544 / 0.00361263; upf_pct_energy/clr: statsmodels OLS(HC3) on g__Phocaeicola_A beta 0.00327095 / se 0.0021014 = closed form 0.00327095 / 0.0021014; hei_total/log2ppm: statsmodels OLS(HC3) on g__Phocaeicola_A beta -0.0084076 / se 0.00453535 = closed form -0.0084076 / 0.00453535; hei_total/clr: statsmodels OLS(HC3) on g__Phocaeicola_A beta -0.00791258 / se 0.00255686 = closed form -0.00791258 / 0.00255686.

## Counts

| exposure | transform | n | q < 0.05 | higher with exposure | lower with exposure |
|---|---|---|---|---|---|
| upf_pct_energy | log2ppm | 3,566 | 142 | 37 | 105 |
| upf_pct_energy | clr | 3,566 | 147 | 83 | 64 |
| hei_total | log2ppm | 3,566 | 143 | 93 | 50 |
| hei_total | clr | 3,566 | 173 | 75 | 98 |

- UPF vs HEI (log2 ppm): Spearman of the per-genus effects rho = -0.702; genera significant for both 102, of which with opposite sign 97.
- log2 ppm vs CLR (UPF): Spearman of the effects rho = +0.988; significant on both transforms 101.
- Overlap with the step-26 microbiotype-defining genera: 194 of the 268 tested genera define a microbiotype (MWU q < 0.01, |log2FC| >= 1); 115 of the 142 UPF hits are among them (hypergeometric p = 0.00066).

## UPF % energy: top 20 genera higher with UPF (log2 ppm, q < 0.05)

| genus | effect per 10 units (95% CI) | p | q_BH | prevalence | mean ppm | CLR effect (q) | step-26 defining |
|---|---|---|---|---|---|---|---|
| g__Bifidobacterium_388775 | +0.532 (+0.408 to +0.656) | 5.8e-17 | 3.1e-15 | 79% | 12,863 | +0.265 (6.4e-20) | UPF-low- |
| g__Clostridium_A_51961 | +0.422 (+0.321 to +0.523) | 3.2e-16 | 1.2e-14 | 37% | 346 | +0.157 (2.4e-20) | - |
| g__Hominenteromicrobium | +0.416 (+0.308 to +0.525) | 6.9e-14 | 1.4e-12 | 58% | 728 | +0.184 (4e-22) | UPF-high-;UPF-low+ |
| g__Acidaminococcus | +0.238 (+0.153 to +0.323) | 4.4e-08 | 4.1e-07 | 12% | 540 | +0.116 (3.5e-10) | - |
| g__Acutalibacter | +0.236 (+0.149 to +0.324) | 1.4e-07 | 1.1e-06 | 25% | 200 | +0.095 (2.1e-11) | UPF-low+ |
| g__Anaeromassilibacillus | +0.237 (+0.146 to +0.328) | 3.5e-07 | 2.7e-06 | 33% | 192 | +0.101 (4.2e-12) | - |
| g__Eisenbergiella | +0.263 (+0.161 to +0.365) | 4.4e-07 | 3.2e-06 | 80% | 2,638 | +0.142 (1.5e-11) | UPF-low+ |
| g__Soleaferrea | +0.134 (+0.080 to +0.187) | 1e-06 | 7e-06 | 10% | 23 | +0.062 (1.2e-13) | UPF-low+ |
| g__Dialister_37762 | +0.354 (+0.210 to +0.499) | 1.5e-06 | 1e-05 | 61% | 9,923 | +0.176 (1.4e-07) | - |
| g__Ruminococcus_B | +0.249 (+0.142 to +0.356) | 4.9e-06 | 2.5e-05 | 34% | 1,281 | +0.109 (1e-06) | neutral-;UPF-high+;UPF-low- |
| g__Mediterraneibacter_A_155507 | +0.169 (+0.094 to +0.245) | 1.2e-05 | 5.7e-05 | 93% | 6,455 | +0.100 (5.6e-08) | - |
| g__Enterocloster | +0.173 (+0.093 to +0.253) | 2.5e-05 | 0.00011 | 88% | 3,370 | +0.106 (1.7e-08) | neutral-;UPF-high+ |
| g__Clostridium_AQ | +0.154 (+0.082 to +0.226) | 2.6e-05 | 0.00011 | 17% | 165 | +0.066 (2.5e-07) | - |
| g__Eubacterium_G_180878 | +0.220 (+0.117 to +0.322) | 2.8e-05 | 0.00012 | 76% | 1,373 | +0.123 (1.7e-10) | UPF-low+ |
| g__Agathobacter_164117 | +0.206 (+0.109 to +0.303) | 3.3e-05 | 0.00014 | 94% | 28,414 | +0.149 (7.9e-09) | - |
| g__Longicatena | +0.158 (+0.082 to +0.234) | 5e-05 | 0.0002 | 12% | 158 | +0.072 (1e-06) | - |
| g__Streptococcus | +0.224 (+0.113 to +0.336) | 7.8e-05 | 0.00031 | 74% | 2,811 | +0.112 (1.1e-06) | - |
| g__Otoolea_135853 | +0.152 (+0.076 to +0.228) | 9.5e-05 | 0.00035 | 18% | 189 | +0.071 (5.6e-07) | UPF-high+ |
| g__UMGS1071 | +0.194 (+0.088 to +0.301) | 0.00035 | 0.0011 | 62% | 669 | +0.078 (4.9e-05) | neutral-;UPF-high+ |
| g__Porphyromonas_A | +0.184 (+0.077 to +0.291) | 0.00073 | 0.0022 | 33% | 1,069 | +0.091 (1.9e-05) | - |

## UPF % energy: top 20 genera lower with UPF

| genus | effect per 10 units (95% CI) | p | q_BH | prevalence | mean ppm | CLR effect (q) | step-26 defining |
|---|---|---|---|---|---|---|---|
| g__G11 | -0.630 (-0.742 to -0.518) | 6e-28 | 1.6e-25 | 34% | 1,379 | -0.220 (8.4e-22) | UPF-high-;UPF-low+ |
| g__CAG-269 | -0.680 (-0.816 to -0.544) | 2e-22 | 2.7e-20 | 68% | 7,990 | -0.256 (6.3e-19) | UPF-high-;UPF-low+ |
| g__Eubacterium_J | -0.528 (-0.644 to -0.412) | 7.1e-19 | 6.4e-17 | 53% | 1,080 | -0.175 (2.4e-18) | UPF-high-;UPF-low+ |
| g__Jutongia | -0.426 (-0.523 to -0.329) | 1.2e-17 | 7.7e-16 | 23% | 453 | -0.134 (2.5e-13) | UPF-high-;UPF-low+ |
| g__Suilimivivens | -0.419 (-0.517 to -0.320) | 1e-16 | 4.6e-15 | 32% | 466 | -0.114 (5.2e-12) | UPF-high-;UPF-low+ |
| g__UBA3402 | -0.428 (-0.533 to -0.322) | 2.3e-15 | 7.6e-14 | 57% | 537 | -0.129 (9.1e-13) | UPF-high-;UPF-low+ |
| g__Muricoprocola | -0.346 (-0.433 to -0.260) | 6.4e-15 | 1.9e-13 | 26% | 176 | -0.088 (1.8e-10) | UPF-high-;UPF-low+ |
| g__RUG13038 | -0.362 (-0.452 to -0.271) | 7.1e-15 | 1.9e-13 | 21% | 714 | -0.105 (5.1e-09) | UPF-high-;UPF-low+ |
| unclassified f__UBA660 | -0.440 (-0.552 to -0.329) | 1.3e-14 | 3.1e-13 | 32% | 835 | -0.132 (2.3e-10) | UPF-high-;UPF-low+ |
| g__CAG-194 | -0.276 (-0.347 to -0.206) | 2e-14 | 4.4e-13 | 14% | 80 | -0.065 (4.5e-08) | UPF-high-;UPF-low+ |
| g__COE1 | -0.432 (-0.545 to -0.318) | 1e-13 | 1.9e-12 | 38% | 1,168 | -0.131 (3.4e-09) | UPF-high-;UPF-low+ |
| unclassified f__CAG-508 | -0.522 (-0.661 to -0.383) | 2.4e-13 | 4.2e-12 | 49% | 4,322 | -0.181 (3.6e-10) | UPF-high-;UPF-low+ |
| g__Eubacterium_R | -0.451 (-0.575 to -0.327) | 1.3e-12 | 2.1e-11 | 48% | 1,479 | -0.133 (4e-08) | UPF-high-;UPF-low+ |
| g__Laedolimicola | -0.367 (-0.469 to -0.265) | 2e-12 | 3.2e-11 | 55% | 413 | -0.087 (1.7e-07) | UPF-high-;UPF-low+ |
| g__Pararoseburia | -0.325 (-0.416 to -0.233) | 3.8e-12 | 5.7e-11 | 22% | 184 | -0.075 (4e-06) | UPF-high-;UPF-low+ |
| g__Angelakisella | -0.418 (-0.537 to -0.299) | 7.5e-12 | 1.1e-10 | 39% | 1,265 | -0.124 (2.2e-08) | UPF-high-;UPF-low+ |
| g__SFMI01 | -0.475 (-0.617 to -0.333) | 6.9e-11 | 9.3e-10 | 65% | 11,087 | -0.189 (4e-10) | UPF-high-;UPF-low+ |
| g__Acetatifactor | -0.355 (-0.463 to -0.246) | 1.6e-10 | 2.1e-09 | 84% | 8,318 | -0.153 (1.6e-10) | UPF-high-;UPF-low+ |
| g__Oxalobacter | -0.303 (-0.397 to -0.208) | 3.6e-10 | 4.4e-09 | 29% | 200 | -0.069 (2.8e-06) | UPF-high-;UPF-low+ |
| g__Limivicinus | -0.400 (-0.525 to -0.275) | 3.9e-10 | 4.6e-09 | 74% | 4,857 | -0.166 (2.1e-11) | UPF-high-;UPF-low+ |

## HEI-2010: top 20 genera higher with HEI

| genus | effect per 10 units (95% CI) | p | q_BH | prevalence | mean ppm | CLR effect (q) | step-26 defining |
|---|---|---|---|---|---|---|---|
| g__CAG-269 | +0.938 (+0.771 to +1.105) | 1e-27 | 2.8e-25 | 68% | 7,990 | +0.383 (1.2e-27) | UPF-high-;UPF-low+ |
| g__Eubacterium_J | +0.723 (+0.583 to +0.863) | 8e-24 | 1.1e-21 | 53% | 1,080 | +0.223 (1.7e-20) | UPF-high-;UPF-low+ |
| g__Jutongia | +0.568 (+0.454 to +0.681) | 2.2e-22 | 2e-20 | 23% | 453 | +0.171 (4.8e-15) | UPF-high-;UPF-low+ |
| g__Eubacterium_F | +0.693 (+0.549 to +0.837) | 7.1e-21 | 4.8e-19 | 69% | 2,112 | +0.241 (6.7e-19) | UPF-high-;UPF-low+ |
| g__Muricoprocola | +0.480 (+0.375 to +0.585) | 5.7e-19 | 3.1e-17 | 26% | 176 | +0.124 (2.8e-14) | UPF-high-;UPF-low+ |
| g__Butyribacter | +0.613 (+0.474 to +0.752) | 9.6e-18 | 3.9e-16 | 62% | 1,323 | +0.210 (1.5e-15) | UPF-low+ |
| g__Coprococcus_A_121497 | +0.754 (+0.583 to +0.926) | 1e-17 | 3.9e-16 | 51% | 5,563 | +0.289 (8.6e-16) | neutral+;UPF-high-;UPF-low+ |
| g__G11 | +0.602 (+0.464 to +0.740) | 2e-17 | 6.8e-16 | 34% | 1,379 | +0.211 (1.1e-13) | UPF-high-;UPF-low+ |
| g__Roseburia_D | +0.423 (+0.325 to +0.520) | 2.5e-17 | 7.6e-16 | 20% | 325 | +0.106 (1.7e-09) | UPF-high-;UPF-low+ |
| g__SFMI01 | +0.732 (+0.562 to +0.902) | 5.1e-17 | 1.4e-15 | 65% | 11,087 | +0.303 (1.6e-17) | UPF-high-;UPF-low+ |
| g__Limivicinus | +0.633 (+0.481 to +0.784) | 3.5e-16 | 7.8e-15 | 74% | 4,857 | +0.249 (2.1e-17) | UPF-high-;UPF-low+ |
| g__RUG13038 | +0.448 (+0.336 to +0.560) | 5.9e-15 | 1.2e-13 | 21% | 714 | +0.130 (4.3e-09) | UPF-high-;UPF-low+ |
| g__CAG-302 | +0.551 (+0.413 to +0.690) | 7.9e-15 | 1.5e-13 | 32% | 2,006 | +0.187 (3.7e-12) | UPF-high-;UPF-low+ |
| unclassified f__Butyricicoccaceae | +0.341 (+0.255 to +0.427) | 9.9e-15 | 1.8e-13 | 21% | 144 | +0.083 (4.1e-09) | UPF-high-;UPF-low+ |
| g__Haemophilus_D_735815 | +0.562 (+0.420 to +0.704) | 1e-14 | 1.8e-13 | 51% | 2,011 | +0.183 (1e-09) | - |
| g__CAG-194 | +0.311 (+0.228 to +0.393) | 2.2e-13 | 3.4e-12 | 14% | 80 | +0.079 (1.9e-08) | UPF-high-;UPF-low+ |
| unclassified f__UBA660 | +0.494 (+0.360 to +0.629) | 7.7e-13 | 1.1e-11 | 32% | 835 | +0.164 (2.1e-11) | UPF-high-;UPF-low+ |
| g__CAG-273 | +0.648 (+0.469 to +0.827) | 1.5e-12 | 2e-11 | 53% | 6,488 | +0.260 (4.8e-12) | UPF-high-;UPF-low+ |
| g__Lachnospira | +0.372 (+0.264 to +0.479) | 1.4e-11 | 1.8e-10 | 95% | 15,276 | +0.178 (6.1e-12) | UPF-low+ |
| g__Pararoseburia | +0.368 (+0.261 to +0.474) | 1.6e-11 | 1.9e-10 | 22% | 184 | +0.093 (9.8e-07) | UPF-high-;UPF-low+ |

## HEI-2010: top 20 genera lower with HEI

| genus | effect per 10 units (95% CI) | p | q_BH | prevalence | mean ppm | CLR effect (q) | step-26 defining |
|---|---|---|---|---|---|---|---|
| g__Negativibacillus | -0.603 (-0.746 to -0.461) | 1.3e-16 | 3.2e-15 | 51% | 806 | -0.255 (1.9e-23) | neutral-;UPF-low+ |
| g__Otoolea_134252 | -0.399 (-0.506 to -0.291) | 3.9e-13 | 5.8e-12 | 20% | 168 | -0.153 (1.6e-14) | UPF-high+ |
| g__Otoolea_135853 | -0.326 (-0.424 to -0.229) | 5.8e-11 | 6.5e-10 | 18% | 189 | -0.121 (2.5e-11) | UPF-high+ |
| g__Anaerotignum_189125 | -0.435 (-0.566 to -0.305) | 7e-11 | 7.5e-10 | 38% | 871 | -0.174 (8.6e-12) | neutral-;UPF-high+ |
| g__Ruminococcus_B | -0.446 (-0.583 to -0.309) | 1.9e-10 | 1.9e-09 | 34% | 1,281 | -0.186 (5.9e-11) | neutral-;UPF-high+;UPF-low- |
| g__Mediterraneibacter_A_155507 | -0.303 (-0.398 to -0.207) | 5e-10 | 4.7e-09 | 93% | 6,455 | -0.200 (1.8e-18) | - |
| g__Ruthenibacterium | -0.393 (-0.531 to -0.256) | 2.2e-08 | 1.7e-07 | 71% | 1,474 | -0.191 (6.1e-13) | neutral- |
| g__Enterocloster | -0.287 (-0.388 to -0.186) | 2.9e-08 | 2.2e-07 | 88% | 3,370 | -0.170 (1.5e-13) | neutral-;UPF-high+ |
| g__Longicatena | -0.259 (-0.355 to -0.164) | 1.1e-07 | 7.5e-07 | 12% | 158 | -0.107 (5e-09) | - |
| g__Faecalimonas | -0.306 (-0.425 to -0.186) | 5.7e-07 | 3.3e-06 | 27% | 1,340 | -0.135 (2e-08) | UPF-high+ |
| g__Pauljensenia | -0.222 (-0.313 to -0.132) | 1.5e-06 | 8.1e-06 | 19% | 139 | -0.087 (5.6e-08) | - |
| g__Hungatella_A_128155 | -0.286 (-0.405 to -0.168) | 2.1e-06 | 1.1e-05 | 25% | 481 | -0.111 (5.8e-07) | UPF-high+ |
| g__Holdemania | -0.285 (-0.405 to -0.166) | 2.8e-06 | 1.5e-05 | 49% | 268 | -0.122 (4.3e-10) | neutral-;UPF-high+ |
| g__Porphyromonas_A | -0.315 (-0.451 to -0.179) | 5.5e-06 | 2.7e-05 | 33% | 1,069 | -0.146 (8.2e-08) | - |
| g__Acidaminococcus | -0.246 (-0.353 to -0.140) | 6.4e-06 | 2.9e-05 | 12% | 540 | -0.130 (2e-08) | - |
| g__Clostridium_AQ | -0.220 (-0.317 to -0.123) | 8.3e-06 | 3.6e-05 | 17% | 165 | -0.087 (5.4e-07) | - |
| g__Eggerthella | -0.225 (-0.329 to -0.122) | 2e-05 | 8.1e-05 | 21% | 114 | -0.100 (3.6e-08) | UPF-high+ |
| g__Emergencia | -0.207 (-0.307 to -0.107) | 5e-05 | 0.00018 | 19% | 135 | -0.092 (3.6e-08) | - |
| g__Evtepia | -0.254 (-0.379 to -0.129) | 6.8e-05 | 0.00024 | 59% | 423 | -0.115 (3e-09) | UPF-low+ |
| g__Stoquefichus | -0.190 (-0.284 to -0.096) | 7.3e-05 | 0.00025 | 17% | 152 | -0.089 (8.8e-08) | UPF-high+ |

Figures: `volcano_upf_hei.png` (both exposures, step-26 defining genera outlined), `forest_top_hits.png` (UPF hits with the CLR estimate beside).

Effects are associations in respondents after protocol, era, bloom and depth adjustment; a per-10 % effect of 0.3 in log2 ppm is a 23% change in abundance per 10 % of energy.

## Outputs

- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-32-genus-upf-associations/genus_associations.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-32-genus-upf-associations/genus_associations_wide.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-32-genus-upf-associations/top_hits.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-32-genus-upf-associations/volcano_upf_hei.png
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-32-genus-upf-associations/forest_top_hits.png
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-32-genus-upf-associations/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-32-genus-upf-associations/commands.sh
