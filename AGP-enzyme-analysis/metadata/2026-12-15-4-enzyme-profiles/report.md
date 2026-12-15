# Step 4 - per-sample enzyme profiles, scores and genus contributions (cohort: primary)

Input: step-2 `EC_unstrat.tsv.gz` (3,027 ECs x 9,127 samples). Relative abundance = copies / total EC copies of the sample, in ppm; a score is the sum of the relative abundances of its ECs. Scoreable ECs only (step 3): core 5 of 10 (3.2.1.111, 3.2.1.217, 3.2.1.49, 3.2.1.63, 4.2.2.15 are absent from the PICRUSt2 EC table and excluded, not scored as zero); host-glycan 21 of 30; sulfatases 3 of 3; LPS 10 of 11 (LpxT 2.7.4.29 absent).

Unscoreable ECs (excluded): 3.2.1.111 (core); 3.2.1.217 (core); 3.2.1.49 (core); 3.2.1.63 (core); 4.2.2.15 (core); 3.2.1.- (core); 3.2.1.102 (host_glycan); 3.2.1.103 (host_glycan); 3.2.1.106 (host_glycan); 3.2.1.114 (host_glycan); 3.2.1.129 (host_glycan); 3.2.1.167 (host_glycan); 3.2.1.36 (host_glycan); 3.2.1.53 (host_glycan); 4.2.2.14 (host_glycan); 2.4.1.- (host_glycan); 3.2.1.- (host_glycan); 2.7.4.29 (lps, LpxT). Scoreable ECs predicted in no sample (PICRUSt2 reference columns, all-zero here, kept as 0): 3.2.1.152, 3.2.1.76.

Samples: 9,127; with UPF % energy: 2,455; with a genus microbiotype: 9,127. Total EC copies per sample: median 6,234,752 (IQR 3,641,694-9,686,799).

## Scores (all samples)

| score | ECs | median (IQR), ppm | mean | samples with score > 0 |
|---|---|---|---|---|
| mucin_core_score | 5 | 7,899.7 (5,949.5-10,237.7) | 8,249.8 | 9,127 |
| mucin_broad_score | 26 | 14,139.9 (11,246.8-17,426.1) | 14,498.4 | 9,127 |
| mucin_sulfatase_score | 3 | 571.3 (358.7-826.0) | 619.2 | 9,127 |
| lps_score | 10 | 5,428.6 (4,022.3-6,834.4) | 5,408.3 | 9,127 |

## Scoreable ECs

| EC | set | tier | gene | name | median ppm (IQR) | prevalence | Spearman rho vs NSTI |
|---|---|---|---|---|---|---|---|
| 3.2.1.18 | mucin | core |  | Exo-alpha-sialidase | 542.5 (397.1-699.4) | 100.0% | -0.016 |
| 3.2.1.50 | mucin | core |  | Alpha-N-acetylglucosaminidase | 452.6 (263.8-683.6) | 100.0% | -0.139 |
| 3.2.1.51 | mucin | core |  | Alpha-L-fucosidase | 3,610.2 (2,607.1-4,763.0) | 100.0% | -0.210 |
| 3.2.1.52 | mucin | core |  | Beta-N-acetylhexosaminidase | 3,254.7 (2,541.5-4,102.4) | 100.0% | -0.140 |
| 3.2.1.97 | mucin | core |  | Endo-alpha-N-acetylgalactosaminidase | 5.6 (2.0-15.7) | 96.3% | +0.127 |
| 2.4.1.211 | mucin | host_glycan |  | 1,3-beta-galactosyl-N-acetylhexosamine phosphorylase | 208.8 (130.7-314.2) | 100.0% | -0.156 |
| 2.4.1.247 | mucin | host_glycan |  | Beta-D-galactosyl-(1->4)-L-rhamnose phosphorylase | 3.6 (1.5-7.8) | 93.2% | -0.039 |
| 3.2.1.113 | mucin | host_glycan |  | Mannosyl-oligosaccharide 1,2-alpha-mannosidase | 0.0 (0.0-0.0) | 5.1% | +0.004 |
| 3.2.1.130 | mucin | host_glycan |  | Glycoprotein endo-alpha-1,2-mannosidase | 0.0 (0.0-0.0) | 0.1% | +0.014 |
| 3.2.1.152 | mucin | host_glycan |  | Mannosylglycoprotein endo-beta-mannosidase | 0.0 (0.0-0.0) | 0.0% | +nan |
| 3.2.1.166 | mucin | host_glycan |  | Heparanase | 0.0 (0.0-0.0) | 0.0% | +0.006 |
| 3.2.1.169 | mucin | host_glycan |  | Protein O-GlcNAcase | 3.8 (0.0-27.3) | 74.6% | +0.159 |
| 3.2.1.180 | mucin | host_glycan |  | Unsaturated chondroitin disaccharide hydrolase | 196.9 (133.9-274.6) | 100.0% | +0.073 |
| 3.2.1.22 | mucin | host_glycan |  | Alpha-galactosidase | 2,243.6 (1,967.0-2,498.7) | 100.0% | -0.055 |
| 3.2.1.24 | mucin | host_glycan |  | Alpha-mannosidase | 277.9 (191.4-378.5) | 100.0% | +0.200 |
| 3.2.1.35 | mucin | host_glycan |  | Hyaluronoglucosaminidase | 401.6 (251.0-606.9) | 100.0% | -0.164 |
| 3.2.1.45 | mucin | host_glycan |  | Glucosylceramidase | 479.8 (316.3-665.9) | 100.0% | -0.210 |
| 3.2.1.76 | mucin | host_glycan |  | L-iduronidase | 0.0 (0.0-0.0) | 0.0% | +nan |
| 3.2.1.96 | mucin | host_glycan |  | Mannosyl-glycoprotein endo-beta-N-acetylglucosaminidase | 71.1 (38.5-123.3) | 99.9% | +0.382 |
| 3.5.1.25 | mucin | host_glycan |  | N-acetylglucosamine-6-phosphate deacetylase | 913.0 (759.1-1,061.5) | 100.0% | -0.223 |
| 4.2.2.1 | mucin | host_glycan |  | Hyaluronate lyase | 4.1 (1.6-9.9) | 95.2% | +0.044 |
| 4.2.2.19 | mucin | host_glycan |  | Chondroitin B lyase | 0.0 (0.0-0.0) | 0.0% | -0.011 |
| 4.2.2.20 | mucin | host_glycan |  | Chondroitin-sulfate-ABC endolyase | 201.2 (99.2-348.5) | 99.7% | -0.204 |
| 4.2.2.5 | mucin | host_glycan |  | Chondroitin AC lyase | 328.1 (187.0-528.8) | 99.8% | -0.215 |
| 4.2.2.7 | mucin | host_glycan |  | Heparin lyase | 199.3 (94.3-355.6) | 99.6% | -0.180 |
| 4.2.2.8 | mucin | host_glycan |  | Heparin-sulfate lyase | 271.2 (130.1-497.4) | 99.6% | -0.183 |
| 3.1.6.1 | mucin | optional_sulfatase |  | Arylsulfatase | 568.2 (355.8-822.4) | 100.0% | -0.231 |
| 3.1.6.14 | mucin | optional_sulfatase |  | N-acetylglucosamine-6-sulfatase | 0.0 (0.0-0.0) | 9.2% | -0.001 |
| 3.1.6.4 | mucin | optional_sulfatase |  | N-acetylgalactosamine-6-sulfatase | 0.0 (0.0-0.0) | 0.5% | +0.044 |
| 2.3.1.129 | lps | lps | LpxA | Acyl-[acyl-carrier-protein]--UDP-N-acetylglucosamine O-acyltransferase | 1,007.1 (747.2-1,283.6) | 100.0% | -0.111 |
| 2.4.1.182 | lps | lps | LpxB | Lipid-A-disaccharide synthase | 626.4 (467.4-783.0) | 100.0% | -0.029 |
| 3.5.1.108 | lps | lps | LpxC | UDP-3-O-acyl-N-acetylglucosamine deacetylase | 636.4 (479.3-791.7) | 100.0% | -0.036 |
| 2.3.1.191 | lps | lps | LpxD | UDP-3-O-(3-hydroxymyristoyl)glucosamine N-acyltransferase | 631.6 (471.2-788.4) | 100.0% | -0.030 |
| 3.6.1.54 | lps | lps | LpxH | UDP-2,3-diacylglucosamine diphosphatase | 523.9 (375.8-681.3) | 100.0% | -0.106 |
| 2.7.1.130 | lps | lps | LpxK | Tetraacyldisaccharide 4'-kinase | 609.4 (450.2-766.2) | 100.0% | -0.029 |
| 2.4.99.12 | lps | lps | WaaA (KdtA) | Lipid IV(A) 3-deoxy-D-manno-octulosonic acid transferase | 622.4 (462.3-778.9) | 100.0% | -0.037 |
| 2.3.1.241 | lps | lps | LpxL (HtrB) | Kdo(2)-lipid IV(A) lauroyltransferase | 660.2 (486.4-841.3) | 100.0% | -0.013 |
| 2.3.1.243 | lps | lps | LpxM (MsbB) | Lauroyl-Kdo(2)-lipid IV(A) myristoyltransferase | 10.6 (4.9-22.9) | 99.2% | -0.007 |
| 2.3.1.242 | lps | lps | LpxP | Kdo(2)-lipid IV(A) palmitoleoyltransferase | 1.0 (0.1-4.2) | 75.4% | +0.200 |

## Scores by group (median (IQR) ppm; Kruskal-Wallis p across the levels)

### FFQ protocol

| score | V4 (n = 1,583) | V5 (n = 687) | mexico-V5 (n = 185) | none (n = 6,672) | KW p |
|---|---|---|---|---|---|
| mucin_core_score | 7,694.7 (5,870.4-9,851.1) | 10,216.9 (7,769.0-12,708.9) | 6,921.0 (5,415.0-8,812.5) | 7,812.4 (5,863.4-10,081.9) | 3.9e-62 |
| mucin_broad_score | 13,780.9 (11,183.3-16,846.4) | 17,190.8 (13,867.2-21,221.7) | 12,772.7 (10,528.5-15,585.1) | 13,988.7 (11,111.2-17,207.4) | 1.8e-58 |
| mucin_sulfatase_score | 538.7 (348.4-775.6) | 819.9 (543.6-1,086.7) | 418.7 (273.8-616.1) | 563.8 (352.5-811.1) | 9.5e-56 |
| lps_score | 5,129.1 (3,884.1-6,439.8) | 7,209.1 (5,306.5-8,416.7) | 5,687.8 (4,129.8-7,355.2) | 5,391.9 (3,967.3-6,714.5) | 7.5e-73 |

### genus microbiotype (step 25)

| score | UPF-low (n = 2,179) | neutral (n = 6,948) | KW p |
|---|---|---|---|
| mucin_core_score | 7,082.2 (5,398.0-8,607.1) | 8,271.9 (6,203.2-10,681.7) | 1.3e-66 |
| mucin_broad_score | 12,867.5 (10,490.6-15,125.4) | 14,638.7 (11,587.6-18,157.8) | 1.4e-71 |
| mucin_sulfatase_score | 457.7 (292.0-655.5) | 616.8 (392.0-877.9) | 1.5e-78 |
| lps_score | 4,959.5 (3,744.4-6,388.6) | 5,572.9 (4,155.5-6,932.5) | 2.8e-23 |

### DMM K = 2

| score | MT1 (n = 4,600) | MT2 (n = 4,527) | KW p |
|---|---|---|---|
| mucin_core_score | 8,700.2 (6,013.6-11,440.2) | 7,444.8 (5,921.0-9,120.6) | 1.3e-54 |
| mucin_broad_score | 15,233.6 (11,319.0-19,186.3) | 13,439.6 (11,217.9-15,771.2) | 2.5e-55 |
| mucin_sulfatase_score | 694.6 (412.8-983.6) | 496.3 (332.8-685.4) | 3.2e-119 |
| lps_score | 6,150.6 (4,418.3-7,508.8) | 4,940.5 (3,799.8-6,046.0) | 4.2e-128 |

### DMM K = 4

| score | MT1 (n = 3,137) | MT2 (n = 2,928) | MT3 (n = 2,023) | MT4 (n = 1,039) | KW p |
|---|---|---|---|---|---|
| mucin_core_score | 7,404.7 (5,849.4-9,047.4) | 9,217.5 (7,350.4-11,170.0) | 7,831.8 (4,054.0-11,928.4) | 6,638.8 (5,504.5-7,917.0) | 1e-164 |
| mucin_broad_score | 13,424.4 (11,268.7-15,727.1) | 16,255.0 (13,644.1-18,981.3) | 13,736.3 (8,538.8-19,695.0) | 11,774.5 (10,292.1-13,503.0) | 7.4e-226 |
| mucin_sulfatase_score | 483.8 (319.6-671.6) | 709.6 (502.7-920.5) | 643.1 (238.5-1,064.2) | 459.8 (318.2-640.8) | 9.9e-171 |
| lps_score | 4,776.7 (3,610.1-5,923.1) | 5,526.0 (4,313.0-6,711.8) | 6,629.5 (4,142.1-8,048.6) | 5,835.2 (4,607.0-7,172.9) | 9.7e-142 |

### DMM K = 10

| score | MT1 (n = 1,265) | MT10 (n = 495) | MT2 (n = 1,263) | MT3 (n = 1,168) | MT4 (n = 1,098) | MT5 (n = 916) | MT6 (n = 823) | MT7 (n = 792) | MT8 (n = 703) | MT9 (n = 604) | KW p |
|---|---|---|---|---|---|---|---|---|---|---|---|
| mucin_core_score | 10,078.1 (8,754.8-11,583.5) | 7,429.0 (6,095.8-8,909.1) | 7,157.8 (5,861.9-8,366.4) | 10,712.9 (8,522.3-12,828.1) | 6,526.4 (5,230.9-7,763.9) | 6,727.8 (4,440.9-9,241.9) | 9,391.7 (7,642.1-11,401.8) | 8,001.7 (5,471.5-10,738.5) | 6,242.2 (5,069.3-7,397.5) | 4,952.5 (2,802.6-8,957.7) | 0 |
| mucin_broad_score | 17,361.3 (15,486.0-19,529.3) | 12,504.2 (10,778.9-14,578.6) | 13,141.8 (11,237.8-14,900.4) | 18,373.8 (15,334.9-21,591.6) | 12,522.5 (10,832.9-14,396.9) | 12,044.6 (8,639.4-15,633.0) | 15,896.3 (13,583.6-18,842.5) | 14,377.8 (10,879.1-18,180.3) | 11,277.3 (9,875.4-12,891.6) | 9,434.8 (5,760.3-15,084.9) | 0 |
| mucin_sulfatase_score | 781.0 (636.1-961.1) | 610.0 (466.1-780.7) | 446.4 (313.4-588.3) | 881.2 (642.7-1,126.3) | 407.3 (274.4-539.4) | 485.7 (244.8-766.7) | 689.6 (490.1-893.9) | 563.8 (316.2-903.5) | 370.6 (260.4-499.1) | 431.4 (128.1-918.7) | 0 |
| lps_score | 6,121.1 (5,238.2-7,032.5) | 6,937.8 (5,759.5-8,187.2) | 4,441.1 (3,549.7-5,409.5) | 6,428.2 (5,009.6-7,570.1) | 3,770.7 (2,860.2-4,704.5) | 6,201.9 (4,534.4-7,523.4) | 5,643.8 (4,557.0-6,665.9) | 4,734.6 (3,080.3-6,300.2) | 5,123.1 (3,904.6-6,195.6) | 7,003.1 (4,142.3-8,494.1) | 0 |

## Genus contributions (top 5 of each set; full top 30 in the CSVs)

Genus = GG2 genus of the ASV (AGP step 18; 2,927 genus labels including 'unclassified <rank>' and 'not in GG2'); contribution = normalised ASV abundance (counts / 16S copies, NSTI <= 2) x predicted EC copies, summed over the set's ECs. Agreement of the genus sums with EC_unstrat: max absolute difference per sample 6.98e-10 copies over 41 ECs.

### mucin core (5 ECs)

| rank | genus | lineage (p; c; o; f) | share of set total | median per-sample share | prevalence |
|---|---|---|---|---|---|
| 1 | Bacteroides_H_857956 | Bacteroidota; Bacteroidia; Bacteroidales; Bacteroidaceae | 46.0% | 40.1% | 99.5% |
| 2 | Phocaeicola_A | Bacteroidota; Bacteroidia; Bacteroidales; Bacteroidaceae | 16.1% | 11.2% | 98.6% |
| 3 | Akkermansia | Verrucomicrobiota; Verrucomicrobiae; Verrucomicrobiales; Akkermansiaceae | 5.8% | 0.6% | 75.3% |
| 4 | Parabacteroides_B_862066 | Bacteroidota; Bacteroidia; Bacteroidales; Tannerellaceae | 4.4% | 3.4% | 95.5% |
| 5 | Prevotella | Bacteroidota; Bacteroidia; Bacteroidales; Bacteroidaceae | 3.8% | 0.2% | 79.9% |
Top 30 genera together: 91.0% of the set's copies.

### mucin broad (26 ECs)

| rank | genus | lineage (p; c; o; f) | share of set total | median per-sample share | prevalence |
|---|---|---|---|---|---|
| 1 | Bacteroides_H_857956 | Bacteroidota; Bacteroidia; Bacteroidales; Bacteroidaceae | 42.7% | 36.4% | 99.5% |
| 2 | Phocaeicola_A | Bacteroidota; Bacteroidia; Bacteroidales; Bacteroidaceae | 13.4% | 9.0% | 98.6% |
| 3 | Akkermansia | Verrucomicrobiota; Verrucomicrobiae; Verrucomicrobiales; Akkermansiaceae | 4.5% | 0.4% | 75.3% |
| 4 | Parabacteroides_B_862066 | Bacteroidota; Bacteroidia; Bacteroidales; Tannerellaceae | 3.9% | 2.9% | 95.5% |
| 5 | Blautia_A_141781 | Bacillota_A_368345; Clostridia_258483; Lachnospirales; Lachnospiraceae | 3.1% | 2.3% | 99.4% |
Top 30 genera together: 87.9% of the set's copies.

### lipid A / LPS (10 ECs)

| rank | genus | lineage (p; c; o; f) | share of set total | median per-sample share | prevalence |
|---|---|---|---|---|---|
| 1 | Bacteroides_H_857956 | Bacteroidota; Bacteroidia; Bacteroidales; Bacteroidaceae | 36.5% | 33.7% | 99.5% |
| 2 | Phocaeicola_A | Bacteroidota; Bacteroidia; Bacteroidales; Bacteroidaceae | 11.2% | 7.8% | 98.6% |
| 3 | Prevotella | Bacteroidota; Bacteroidia; Bacteroidales; Bacteroidaceae | 8.2% | 0.4% | 80.0% |
| 4 | Alistipes_A_871400 | Bacteroidota; Bacteroidia; Bacteroidales; Rikenellaceae | 6.1% | 4.6% | 95.7% |
| 5 | Parabacteroides_B_862066 | Bacteroidota; Bacteroidia; Bacteroidales; Tannerellaceae | 5.1% | 4.0% | 95.5% |
Top 30 genera together: 90.4% of the set's copies.

## NSTI artefact check

Sample NSTI: median 0.0248, IQR 0.0185-0.0328, max 0.1549.

| score | Spearman rho vs NSTI | p | n |
|---|---|---|---|
| mucin_core_score | -0.173 | 3.9e-62 | 9,127 |
| mucin_broad_score | -0.207 | 4.7e-89 | 9,127 |
| mucin_sulfatase_score | -0.240 | 5.1e-120 | 9,127 |
| lps_score | -0.047 | 6.6e-06 | 9,127 |

Codebook: 26 populated variables, 0 empty.

## Outputs

- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-4-enzyme-profiles/sample_enzyme_profiles.csv (sample-level, cluster only)
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-4-enzyme-profiles/enzyme_scores.csv (sample-level, cluster only)
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-4-enzyme-profiles/genus_contribution_matrix_<set>.tsv.gz (sample-level, cluster only)
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-4-enzyme-profiles/genus_contributions_mucin_core.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-4-enzyme-profiles/genus_contributions_mucin_broad.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-4-enzyme-profiles/genus_contributions_lps.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-4-enzyme-profiles/ec_summary.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-4-enzyme-profiles/unscoreable_ecs.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-4-enzyme-profiles/score_summary_by_group.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-4-enzyme-profiles/nsti_check.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-4-enzyme-profiles/contribution_check.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-4-enzyme-profiles/score_by_protocol.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-4-enzyme-profiles/score_by_microbiotype.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-4-enzyme-profiles/genus_contributions.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-4-enzyme-profiles/tumap_scores.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-4-enzyme-profiles/nsti_histogram.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-4-enzyme-profiles/score_vs_nsti.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-4-enzyme-profiles/panels
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-4-enzyme-profiles/variable_codebook.md
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-4-enzyme-profiles/commands.sh
