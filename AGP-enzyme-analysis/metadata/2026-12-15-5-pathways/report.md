# Step 5 - pathway table and KEGG-level view (cohort: primary)

Relative abundance of a pathway = its PICRUSt2 abundance / the sample's total over all pathways of the same table, in ppm. Set ECs that PICRUSt2 cannot score (core 3.2.1.111, 3.2.1.217, 3.2.1.49, 3.2.1.63, 4.2.2.15; 9 host-glycan ECs; LpxT 2.7.4.29) are mapped through their KO / reaction ids where those exist but contribute no abundance; a pathway is 'set-linked' by map-file membership, not by evidence of the enzyme in these samples.

## Tables

| table | pathways predicted | pathways in the map file | set-linked in map file | set-linked and predicted |
|---|---|---|---|---|
| MetaCyc pathway | 555 | 575 | 10 | 9 |
| KEGG pathway | 211 | 306 | 14 | 12 |
| KEGG module | 320 | 370 | 9 | 9 |

## Set-linked pathways (map-file membership; predicted = present in the step-2 table)

| table | pathway | description | sets | set ECs (n scoreable) | set items / pathway items | predicted | median ppm | prevalence |
|---|---|---|---|---|---|---|---|---|
| kegg_module | M00060 | Lipopolysaccharide biosynthesis, KDO2-lipid A | lps | 2.3.1.129;2.3.1.191;2.3.1.241;2.3.1.243;2.4.1.182;2.4.99.12;2.7.1.130;3.5.1.108;3.6.1.54 (9) | 9 / 9 | yes | 4,626.1 | 100.0% |
| kegg_module | M00080 | Lipopolysaccharide biosynthesis, inner core => outer core => O-antigen | lps | 2.4.99.12 (1) | 1 / 15 | yes | 1,143.1 | 100.0% |
| kegg_module | M00078 | Heparan sulfate degradation | mucin | 3.1.6.14;3.2.1.166;3.2.1.50;3.2.1.76 (4) | 4 / 9 | yes | 892.0 | 100.0% |
| kegg_module | M00079 | Keratan sulfate degradation | mucin | 3.1.6.14;3.1.6.4;3.2.1.52 (3) | 3 / 4 | yes | 8,347.9 | 100.0% |
| kegg_module | M00073 | N-glycan precursor trimming | mucin | 3.2.1.106;3.2.1.113 (1) | 2 / 3 | yes | 0.0 | 4.9% |
| kegg_module | M00076 | Dermatan sulfate degradation | mucin | 3.2.1.35;3.2.1.76 (2) | 2 / 5 | yes | 1,407.8 | 100.0% |
| kegg_module | M00077 | Chondroitin sulfate degradation | mucin | 3.1.6.4;3.2.1.35 (2) | 2 / 4 | yes | 2,107.8 | 100.0% |
| kegg_module | M00074 | N-glycan biosynthesis, high-mannose type | mucin | 3.2.1.113 (1) | 1 / 13 | yes | 0.0 | 0.3% |
| kegg_module | M00075 | N-glycan biosynthesis, complex type | mucin | 3.2.1.114 (0) | 1 / 13 | yes | 2.3 | 84.7% |
| kegg_pathway | ko00540 | Lipopolysaccharide biosynthesis | lps | 2.3.1.129;2.3.1.191;2.3.1.241;2.3.1.243;2.4.1.182;2.4.99.12;2.7.1.130;3.5.1.108;3.6.1.54 (9) | 9 / 30 | yes | 8,071.8 | 100.0% |
| kegg_pathway | ko04142 | Lysosome | mucin | 3.1.6.14;3.1.6.4;3.2.1.18;3.2.1.22;3.2.1.24;3.2.1.45;3.2.1.49;3.2.1.50;3.2.1.52;3.2.1.76 (9) | 10 / 99 | yes | 0.0 | 7.8% |
| kegg_pathway | ko00531 | Glycosaminoglycan degradation | mucin | 3.1.6.14;3.1.6.4;3.2.1.166;3.2.1.35;3.2.1.50;3.2.1.52;3.2.1.76 (7) | 7 / 14 | yes | 8,222.2 | 100.0% |
| kegg_pathway | ko00511 | Other glycan degradation | mucin | 3.2.1.18;3.2.1.24;3.2.1.45;3.2.1.51;3.2.1.52;3.2.1.96 (6) | 9 / 16 | yes | 22,186.7 | 100.0% |
| kegg_pathway | ko00600 | Sphingolipid metabolism | mucin | 3.1.6.1;3.2.1.18;3.2.1.22;3.2.1.45 (4) | 7 / 40 | yes | 6,995.3 | 100.0% |
| kegg_pathway | ko00513 | Various types of N-glycan biosynthesis | mucin | 3.2.1.113;3.2.1.114;3.2.1.52 (2) | 3 / 49 | yes | 0.0 | 0.3% |
| kegg_pathway | ko00510 | N-Glycan biosynthesis | mucin | 3.2.1.106;3.2.1.113;3.2.1.114 (1) | 3 / 44 | yes | 509.0 | 100.0% |
| kegg_pathway | ko00603 | Glycosphingolipid biosynthesis - globo series | mucin | 3.2.1.22;3.2.1.49;3.2.1.52 (2) | 5 / 14 | no |  |  |
| kegg_pathway | ko04141 | Protein processing in endoplasmic reticulum | mucin | 3.2.1.106;3.2.1.113 (1) | 2 / 137 | yes | 655.0 | 100.0% |
| kegg_pathway | ko00520 | Amino sugar and nucleotide sugar metabolism | mucin | 3.2.1.52;3.5.1.25 (2) | 3 / 107 | yes | 11,713.4 | 100.0% |
| kegg_pathway | ko00052 | Galactose metabolism | mucin | 3.2.1.22;3.5.1.25 (2) | 4 / 57 | yes | 11,939.0 | 100.0% |
| kegg_pathway | ko00561 | Glycerolipid metabolism | mucin | 3.2.1.22 (1) | 3 / 63 | yes | 4,653.0 | 100.0% |
| kegg_pathway | ko00604 | Glycosphingolipid biosynthesis - ganglio series | mucin | 3.2.1.52 (1) | 1 / 14 | no |  |  |
| kegg_pathway | ko00140 | Steroid hormone biosynthesis | mucin | 3.1.6.1 (1) | 1 / 35 | yes | 707.6 | 100.0% |
| metacyc | KDO-NAGLIPASYN-PWY | superpathway of (Kdo)2-lipid A biosynthesis | lps | 2.3.1.129;2.3.1.191;2.3.1.241;2.3.1.242;2.3.1.243;2.4.1.182;2.4.99.12;2.7.1.130;3.6.1.54 (9) | 9 / 16 | yes | 379.8 | 99.2% |
| metacyc | LPSSYN-PWY | superpathway of lipopolysaccharide biosynthesis | lps | 2.3.1.129;2.3.1.191;2.3.1.241;2.3.1.243;2.4.1.182;2.4.99.12;2.7.1.130;3.6.1.54 (8) | 8 / 24 | yes | 0.0 | 6.6% |
| metacyc | NAGLIPASYN-PWY | lipid IVA biosynthesis | lps | 2.3.1.129;2.3.1.191;2.4.1.182;2.7.1.130;3.6.1.54 (5) | 5 / 6 | yes | 3,390.0 | 100.0% |
| metacyc | PWY-6467 | Kdo transfer to lipid IVA III (Chlamydia) | lps | 2.4.99.12 (1) | 1 / 5 | yes | 3,173.0 | 100.0% |
| metacyc | PWY-6572 | chondroitin sulfate degradation I (bacterial) | mucin | 3.2.1.180;4.2.2.20;4.2.2.5 (3) | 3 / 8 | no |  |  |
| metacyc | PWY0-1261 | anhydromuropeptides recycling | mucin | 3.2.1.52;3.5.1.25 (2) | 2 / 10 | yes | 1,872.8 | 100.0% |
| metacyc | PWY-7644 | heparin degradation | mucin | 4.2.2.7 (1) | 1 / 5 | yes | 0.0 | 0.6% |
| metacyc | P441-PWY | superpathway of N-acetylneuraminate degradation | mucin | 3.5.1.25 (1) | 1 / 21 | yes | 30.2 | 73.0% |
| metacyc | GLCMANNANAUT-PWY | superpathway of N-acetylglucosamine, N-acetylmannosamine and N-acetylneuraminate degradation | mucin | 3.5.1.25 (1) | 1 / 5 | yes | 1,355.7 | 100.0% |
| metacyc | PWY-6906 | chitin derivatives degradation | mucin | 3.5.1.25 (1) | 1 / 7 | yes | 36.3 | 84.8% |

## Set-linked predicted pathways vs the step-4 scores (Spearman rho over all samples)

| table | pathway | description | sets | rho mucin core | rho mucin broad | rho sulfatase | rho LPS |
|---|---|---|---|---|---|---|---|
| kegg_module | M00060 | Lipopolysaccharide biosynthesis, KDO2-lipid A | lps | +0.615 | +0.533 | +0.669 | +0.987 |
| kegg_module | M00080 | Lipopolysaccharide biosynthesis, inner core => outer core => O-antigen | lps | +0.465 | +0.363 | +0.516 | +0.891 |
| kegg_module | M00078 | Heparan sulfate degradation | mucin | +0.843 | +0.843 | +0.777 | +0.387 |
| kegg_module | M00079 | Keratan sulfate degradation | mucin | +0.979 | +0.945 | +0.904 | +0.606 |
| kegg_module | M00073 | N-glycan precursor trimming | mucin | -0.086 | -0.091 | -0.012 | +0.038 |
| kegg_module | M00076 | Dermatan sulfate degradation | mucin | +0.772 | +0.780 | +0.629 | +0.324 |
| kegg_module | M00077 | Chondroitin sulfate degradation | mucin | +0.776 | +0.785 | +0.632 | +0.316 |
| kegg_module | M00074 | N-glycan biosynthesis, high-mannose type | mucin | -0.050 | -0.056 | -0.016 | +0.047 |
| kegg_module | M00075 | N-glycan biosynthesis, complex type | mucin | -0.065 | -0.029 | -0.136 | -0.308 |
| kegg_pathway | ko00540 | Lipopolysaccharide biosynthesis | lps | +0.529 | +0.439 | +0.591 | +0.983 |
| kegg_pathway | ko04142 | Lysosome | mucin | -0.067 | -0.077 | -0.034 | -0.011 |
| kegg_pathway | ko00531 | Glycosaminoglycan degradation | mucin | +0.977 | +0.952 | +0.880 | +0.551 |
| kegg_pathway | ko00511 | Other glycan degradation | mucin | +0.984 | +0.979 | +0.878 | +0.552 |
| kegg_pathway | ko00600 | Sphingolipid metabolism | mucin | +0.943 | +0.952 | +0.875 | +0.531 |
| kegg_pathway | ko00513 | Various types of N-glycan biosynthesis | mucin | -0.050 | -0.056 | -0.016 | +0.047 |
| kegg_pathway | ko00510 | N-Glycan biosynthesis | mucin | +0.517 | +0.476 | +0.517 | +0.524 |
| kegg_pathway | ko04141 | Protein processing in endoplasmic reticulum | mucin | -0.212 | -0.176 | -0.254 | -0.346 |
| kegg_pathway | ko00520 | Amino sugar and nucleotide sugar metabolism | mucin | +0.646 | +0.713 | +0.566 | +0.255 |
| kegg_pathway | ko00052 | Galactose metabolism | mucin | +0.845 | +0.888 | +0.769 | +0.363 |
| kegg_pathway | ko00561 | Glycerolipid metabolism | mucin | -0.571 | -0.506 | -0.620 | -0.837 |
| kegg_pathway | ko00140 | Steroid hormone biosynthesis | mucin | +0.874 | +0.857 | +0.942 | +0.630 |
| metacyc | KDO-NAGLIPASYN-PWY | superpathway of (Kdo)2-lipid A biosynthesis | lps | -0.166 | -0.164 | -0.131 | -0.095 |
| metacyc | LPSSYN-PWY | superpathway of lipopolysaccharide biosynthesis | lps | +0.106 | +0.103 | +0.085 | +0.066 |
| metacyc | NAGLIPASYN-PWY | lipid IVA biosynthesis | lps | +0.665 | +0.592 | +0.698 | +0.972 |
| metacyc | PWY-6467 | Kdo transfer to lipid IVA III (Chlamydia) | lps | +0.641 | +0.570 | +0.679 | +0.964 |
| metacyc | PWY0-1261 | anhydromuropeptides recycling | mucin | +0.296 | +0.271 | +0.365 | +0.479 |
| metacyc | PWY-7644 | heparin degradation | mucin | -0.034 | -0.036 | +0.002 | +0.013 |
| metacyc | P441-PWY | superpathway of N-acetylneuraminate degradation | mucin | -0.124 | -0.125 | -0.082 | +0.024 |
| metacyc | GLCMANNANAUT-PWY | superpathway of N-acetylglucosamine, N-acetylmannosamine and N-acetylneuraminate degradation | mucin | -0.247 | -0.178 | -0.312 | -0.568 |
| metacyc | PWY-6906 | chitin derivatives degradation | mucin | -0.178 | -0.196 | -0.120 | +0.012 |

## Median ppm by genus microbiotype (UPF-low n = 2,179, neutral n = 6,948)

| table | pathway | description | UPF-low | neutral | all |
|---|---|---|---|---|---|
| kegg_module | M00060 | Lipopolysaccharide biosynthesis, KDO2-lipid A | 4,176.5 | 4,778.4 | 4,626.1 |
| kegg_module | M00080 | Lipopolysaccharide biosynthesis, inner core => outer core => O-antigen | 1,082.1 | 1,160.4 | 1,143.1 |
| kegg_module | M00078 | Heparan sulfate degradation | 781.6 | 938.0 | 892.0 |
| kegg_module | M00079 | Keratan sulfate degradation | 7,015.4 | 8,952.6 | 8,347.9 |
| kegg_module | M00073 | N-glycan precursor trimming | 0.0 | 0.0 | 0.0 |
| kegg_module | M00076 | Dermatan sulfate degradation | 1,259.9 | 1,451.9 | 1,407.8 |
| kegg_module | M00077 | Chondroitin sulfate degradation | 1,886.4 | 2,171.3 | 2,107.8 |
| kegg_module | M00074 | N-glycan biosynthesis, high-mannose type | 0.0 | 0.0 | 0.0 |
| kegg_module | M00075 | N-glycan biosynthesis, complex type | 2.2 | 2.3 | 2.3 |
| kegg_pathway | ko00540 | Lipopolysaccharide biosynthesis | 7,440.0 | 8,266.1 | 8,071.8 |
| kegg_pathway | ko04142 | Lysosome | 0.0 | 0.0 | 0.0 |
| kegg_pathway | ko00531 | Glycosaminoglycan degradation | 6,969.0 | 8,778.2 | 8,222.2 |
| kegg_pathway | ko00511 | Other glycan degradation | 19,825.5 | 23,204.9 | 22,186.7 |
| kegg_pathway | ko00600 | Sphingolipid metabolism | 6,355.8 | 7,268.0 | 6,995.3 |
| kegg_pathway | ko00513 | Various types of N-glycan biosynthesis | 0.0 | 0.0 | 0.0 |
| kegg_pathway | ko00510 | N-Glycan biosynthesis | 471.8 | 520.4 | 509.0 |
| kegg_pathway | ko04141 | Protein processing in endoplasmic reticulum | 649.1 | 657.8 | 655.0 |
| kegg_pathway | ko00520 | Amino sugar and nucleotide sugar metabolism | 11,495.4 | 11,790.1 | 11,713.4 |
| kegg_pathway | ko00052 | Galactose metabolism | 11,340.2 | 12,169.2 | 11,939.0 |
| kegg_pathway | ko00561 | Glycerolipid metabolism | 4,808.8 | 4,594.1 | 4,653.0 |
| kegg_pathway | ko00140 | Steroid hormone biosynthesis | 613.7 | 748.6 | 707.6 |
| metacyc | KDO-NAGLIPASYN-PWY | superpathway of (Kdo)2-lipid A biosynthesis | 379.3 | 379.9 | 379.8 |
| metacyc | LPSSYN-PWY | superpathway of lipopolysaccharide biosynthesis | 0.0 | 0.0 | 0.0 |
| metacyc | NAGLIPASYN-PWY | lipid IVA biosynthesis | 3,054.1 | 3,515.2 | 3,390.0 |
| metacyc | PWY-6467 | Kdo transfer to lipid IVA III (Chlamydia) | 2,880.8 | 3,281.9 | 3,173.0 |
| metacyc | PWY0-1261 | anhydromuropeptides recycling | 1,955.3 | 1,847.3 | 1,872.8 |
| metacyc | PWY-7644 | heparin degradation | 0.0 | 0.0 | 0.0 |
| metacyc | P441-PWY | superpathway of N-acetylneuraminate degradation | 35.1 | 28.8 | 30.2 |
| metacyc | GLCMANNANAUT-PWY | superpathway of N-acetylglucosamine, N-acetylmannosamine and N-acetylneuraminate degradation | 1,248.7 | 1,395.5 | 1,355.7 |
| metacyc | PWY-6906 | chitin derivatives degradation | 51.7 | 32.2 | 36.3 |

## Most abundant pathways per table (top 5 by median ppm)

### MetaCyc pathway

| pathway | description | median ppm (IQR) | prevalence |
|---|---|---|---|
| PWY0-1586 | peptidoglycan maturation (meso-diaminopimelate containing) | 19,238 (18,124-20,472) | 100.0% |
| PWY-1042 | glycolysis IV | 10,806 (10,297-11,201) | 100.0% |
| PWY-8178 | pentose phosphate pathway (non-oxidative branch) II | 10,459 (9,721-11,119) | 100.0% |
| NONOXIPENT-PWY | pentose phosphate pathway (non-oxidative branch) I | 9,438 (8,713-10,148) | 100.0% |
| PWY-7357 | thiamine phosphate formation from pyrithiamine and oxythiamine (yeast) | 9,370 (8,484-10,362) | 100.0% |

### KEGG pathway

| pathway | description | median ppm (IQR) | prevalence |
|---|---|---|---|
| ko01051 | Biosynthesis of ansamycins | 37,441 (32,057-42,383) | 100.0% |
| ko00511 | Other glycan degradation | 22,187 (17,079-28,009) | 100.0% |
| ko00471 | D-Glutamine and D-glutamate metabolism | 21,265 (20,425-22,090) | 100.0% |
| ko00290 | Valine, leucine and isoleucine biosynthesis | 20,200 (19,105-21,126) | 100.0% |
| ko00550 | Peptidoglycan biosynthesis | 20,038 (18,447-21,443) | 100.0% |

### KEGG module

| pathway | description | median ppm (IQR) | prevalence |
|---|---|---|---|
| M00258 | Uncharacterized ABC transport system | 55,713 (50,708-59,494) | 100.0% |
| M00254 | ABC-2 type transport system | 47,584 (42,367-53,714) | 100.0% |
| M00086 | beta-Oxidation, acyl-CoA synthesis | 17,396 (14,698-20,087) | 100.0% |
| M00236 | Polar amino acid transport system | 16,770 (13,042-20,504) | 100.0% |
| M00240 | Iron complex transport system | 12,876 (11,779-14,175) | 100.0% |

Codebook: 13 populated variables, 0 empty. No diet statistics in this step (step 7).

## Outputs

- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-5-pathways/pathway_abundance_summary.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-5-pathways/pathways_with_set_ecs.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-5-pathways/pathway_ec_members.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-5-pathways/pathway_vs_score.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-5-pathways/pathway_by_microbiotype.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-5-pathways/pathway_heatmap_by_microbiotype.png
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-5-pathways/panels
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-5-pathways/variable_codebook.md
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-5-pathways/commands.sh
