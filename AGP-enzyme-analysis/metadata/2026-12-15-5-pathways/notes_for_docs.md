# notes_for_docs - 2026-12-15-5-pathways (cohort primary)

## README step row

| 5 | pathway table and KEGG-level view | `scp/2026-12-15-5-pathways/main.py` | step-2 MetaCyc / KEGG pathway / KEGG module tables, step-3 sets (KO ids), step-4 scores, PICRUSt2 2.6.3 map files | `metadata/2026-12-15-5-pathways/pathway_abundance_summary.csv` (1,086 pathways), `pathways_with_set_ecs.csv` (33 set-linked, 30 predicted), `pathway_vs_score.csv`, `pathway_by_microbiotype.csv`, heatmap + panels |

## Decisions rows

| relative abundance per table (ppm of the sample's total MetaCyc / KEGG-pathway / KEGG-module abundance) | the three tables have different scales (MinPath vs KO sums); within-table normalisation keeps them comparable across samples |
| set membership by map-file ids (KO for KEGG, reaction for MetaCyc), scoreable and unscoreable ECs alike | documents where the sets sit in the pathway hierarchy; abundance evidence comes only from the scoreable ECs (stated in every table) |
| no diet statistics | reserved for step 7 so the pathway view stays descriptive |

## METHODS paragraph

Pathway view. The step-2 MetaCyc (555), KEGG pathway (211) and KEGG module (320) abundances were expressed per sample as parts per million of the table's total and summarised (median, IQR, prevalence). Pathways containing set enzymes were identified from the PICRUSt2 2.6.3 map files: KEGG pathways and modules through the ECs' KO ids, MetaCyc pathways through EC -> reaction -> pathway structure; 33 entries were set-linked, 30 of them present in the predicted tables (7 lipid A / LPS, 23 mucin-set). Their per-sample relative abundance was correlated (Spearman) with the step-4 scores and tabulated by genus microbiotype.

## RESULTS paragraph

The lipid A set maps to M00060 (Lipopolysaccharide biosynthesis, KDO2-lipid A), M00080 (Lipopolysaccharide biosynthesis, inner core => outer core => O-antigen), ko00540 (Lipopolysaccharide biosynthesis), KDO-NAGLIPASYN-PWY (superpathway of (Kdo)2-lipid A biosynthesis), LPSSYN-PWY (superpathway of lipopolysaccharide biosynthesis), NAGLIPASYN-PWY (lipid IVA biosynthesis), PWY-6467 (Kdo transfer to lipid IVA III (Chlamydia)). The strongest LPS-score correlate was M00060 (Lipopolysaccharide biosynthesis, KDO2-lipid A; rho = +0.99). Mucin-set ECs map to M00078 (Heparan sulfate degradation), M00079 (Keratan sulfate degradation), M00073 (N-glycan precursor trimming), M00076 (Dermatan sulfate degradation), M00077 (Chondroitin sulfate degradation), M00074 (N-glycan biosynthesis, high-mannose type), M00075 (N-glycan biosynthesis, complex type), ko04142 (Lysosome), ko00531 (Glycosaminoglycan degradation), ko00511 (Other glycan degradation), ko00600 (Sphingolipid metabolism), ko00513 (Various types of N-glycan biosynthesis), ko00510 (N-Glycan biosynthesis), ko04141 (Protein processing in endoplasmic reticulum), ko00520 (Amino sugar and nucleotide sugar metabolism), ko00052 (Galactose metabolism), ko00561 (Glycerolipid metabolism), ko00140 (Steroid hormone biosynthesis), PWY0-1261 (anhydromuropeptides recycling), PWY-7644 (heparin degradation), P441-PWY (superpathway of N-acetylneuraminate degradation), GLCMANNANAUT-PWY (superpathway of N-acetylglucosamine, N-acetylmannosamine and N-acetylneuraminate degradation), PWY-6906 (chitin derivatives degradation).

## Not run

Sensitivity branches noabx / noabx-all: no PICRUSt2 run exists for them (step 2 primary only).
