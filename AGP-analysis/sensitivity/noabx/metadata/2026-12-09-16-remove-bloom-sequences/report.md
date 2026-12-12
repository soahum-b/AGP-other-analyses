# Step 16 - bloom sequences removed

Rule: BLOOM_SET = `top10` - the 10 bloom sequences of `newbloom.10.fna` are trimmed to the table's sequence length (150 nt) and every ASV equal to one of them is dropped (exact match). Reference: `scp/reference/blooms/README.md`.

| | ASVs | reads |
|---|---|---|
| cohort table (step 15) | 549,418 | 284,424,656 |
| bloom ASVs removed (found in the table) | 10 of 10 | 66,430,373 (23.36% of reads) |
| all 20 candidates present in the table (for comparison) | 20 of 20 | 67,451,873 (23.72% of reads) |
| after removal | 549,408 | 217,994,283 |

Samples: 12,520; with at least one bloom read: 11,935 (95.3%).

## Bloom reads as % of a sample's reads
| median | p75 | p90 | p95 | p99 | max |
|---|---|---|---|---|---|
| 3.37 | 44.74 | 71.44 | 82.34 | 94.44 | 99.50 |

Samples with more than half their reads from blooms: 2,728; more than 10%: 5,549.

## Samples that fall below 1,250 reads after removal: 282

They are kept in this step's table (`below_1250_after` in bloom_reads_per_sample.csv). Whether to re-apply the depth rule is the next decision.

## The 20 candidate bloom sequences in this cohort (paper's rank order)
| rank | bloom | removed | in table | reads | samples | taxonomy (Greengenes 13_8) |
|---|---|---|---|---|---|---|
| 1 | 691656f3 | yes | yes | 3,728,159 | 3,639 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Pseudomonadales;f__Pseudomonadaceae;g__Pseudomonas;s__fragi |
| 2 | 41f1c6e4 | yes | yes | 188,312 | 174 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae;g__Trabulsiella;s__farmeri |
| 3 | ece1af98 | yes | yes | 1,138,537 | 1,544 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae |
| 4 | 04195686 | yes | yes | 49,788,124 | 11,560 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae;g__Escherichia;s__coli |
| 5 | df3f8cda | yes | yes | 285,662 | 436 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae;g__Morganella;s__ |
| 6 | bc23d2ee | yes | yes | 1,289,913 | 1,818 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Pseudomonadales;f__Pseudomonadaceae;g__Pseudomonas;s__ |
| 7 | 4e1758e8 | yes | yes | 3,437,990 | 3,072 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae;g__Citrobacter;s__ |
| 8 | 6ed71523 | yes | yes | 64,027 | 1,418 | k__Bacteria;p__Firmicutes;c__Bacilli;o__Lactobacillales;f__Lactobacillaceae;g__Lactobacillus;s__zeae |
| 9 | d56536a9 | yes | yes | 68,826 | 501 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Pseudomonadales;f__Pseudomonadaceae;g__Pseudomonas;s__ |
| 10 | c18afe57 | yes | yes | 6,440,823 | 5,021 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae;g__Klebsiella;s__ |
| 11 | 9acc4043 | no | yes | 10 | 6 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae;g__;s__ |
| 12 | 47ad3535 | no | yes | 111,871 | 2,556 | k__Bacteria;p__Firmicutes;c__Bacilli;o__Bacillales;f__Staphylococcaceae;g__Staphylococcus;s__ |
| 13 | 56eed05c | no | yes | 183,511 | 2,435 | k__Bacteria;p__Firmicutes;c__Bacilli;o__Bacillales;f__Planococcaceae;g__Sporosarcina;s__ginsengi |
| 14 | 8fca95d1 | no | yes | 5 | 3 | k__Bacteria;p__Bacteroidetes;c__Bacteroidia;o__Bacteroidales;f__Bacteroidaceae;g__Bacteroides;s__uniformis |
| 15 | 30fc8af2 | no | yes | 219,985 | 866 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae;g__Proteus;s__ |
| 16 | 957a16ed | no | yes | 366,464 | 570 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae;g__Providencia;s__ |
| 17 | a83080a7 | no | yes | 60,876 | 855 | k__Bacteria;p__Firmicutes;c__Bacilli;o__Bacillales;f__Bacillaceae;g__Bacillus;s__clausii |
| 18 | 009a4919 | no | yes | 78,567 | 1,054 | k__Bacteria;p__Firmicutes;c__Bacilli;o__Lactobacillales;f__Lactobacillaceae;g__;s__ |
| 19 | a49a16d2 | no | yes | 94 | 3 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae |
| 20 | 7121132c | no | yes | 117 | 30 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Pseudomonadales;f__Pseudomonadaceae;g__Pseudomonas;s__ |

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-09-16-remove-bloom-sequences/feature_table_cohort_noblooms.biom
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-09-16-remove-bloom-sequences/bloom_reads_per_sample.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-09-16-remove-bloom-sequences/bloom_asv_summary.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-09-16-remove-bloom-sequences/newbloom.10.fna
