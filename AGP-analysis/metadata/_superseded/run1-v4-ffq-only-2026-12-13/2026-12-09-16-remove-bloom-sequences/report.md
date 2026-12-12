# Step 16 - bloom sequences removed

Rule: BLOOM_SET = `top10` - the 10 bloom sequences of `newbloom.10.fna` are trimmed to the table's sequence length (150 nt) and every ASV equal to one of them is dropped (exact match). Reference: `scp/reference/blooms/README.md`.

| | ASVs | reads |
|---|---|---|
| cohort table (step 15) | 433,421 | 209,738,780 |
| bloom ASVs removed (found in the table) | 10 of 10 | 48,886,337 (23.31% of reads) |
| all 20 candidates present in the table (for comparison) | 20 of 20 | 49,590,355 (23.64% of reads) |
| after removal | 433,411 | 160,852,443 |

Samples: 9,313; with at least one bloom read: 8,882 (95.4%).

## Bloom reads as % of a sample's reads
| median | p75 | p90 | p95 | p99 | max |
|---|---|---|---|---|---|
| 3.48 | 44.20 | 70.91 | 81.91 | 94.07 | 99.50 |

Samples with more than half their reads from blooms: 2,002; more than 10%: 4,149.

## Samples that fall below 1,250 reads after removal: 186

They are kept in this step's table (`below_1250_after` in bloom_reads_per_sample.csv). Whether to re-apply the depth rule is the next decision.

## The 20 candidate bloom sequences in this cohort (paper's rank order)
| rank | bloom | removed | in table | reads | samples | taxonomy (Greengenes 13_8) |
|---|---|---|---|---|---|---|
| 1 | 691656f3 | yes | yes | 2,545,045 | 2,760 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Pseudomonadales;f__Pseudomonadaceae;g__Pseudomonas;s__fragi |
| 2 | 41f1c6e4 | yes | yes | 152,119 | 128 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae;g__Trabulsiella;s__farmeri |
| 3 | ece1af98 | yes | yes | 647,194 | 1,133 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae |
| 4 | 04195686 | yes | yes | 36,651,737 | 8,617 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae;g__Escherichia;s__coli |
| 5 | df3f8cda | yes | yes | 138,107 | 306 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae;g__Morganella;s__ |
| 6 | bc23d2ee | yes | yes | 1,016,570 | 1,396 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Pseudomonadales;f__Pseudomonadaceae;g__Pseudomonas;s__ |
| 7 | 4e1758e8 | yes | yes | 2,687,524 | 2,318 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae;g__Citrobacter;s__ |
| 8 | 6ed71523 | yes | yes | 44,642 | 1,065 | k__Bacteria;p__Firmicutes;c__Bacilli;o__Lactobacillales;f__Lactobacillaceae;g__Lactobacillus;s__zeae |
| 9 | d56536a9 | yes | yes | 44,571 | 357 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Pseudomonadales;f__Pseudomonadaceae;g__Pseudomonas;s__ |
| 10 | c18afe57 | yes | yes | 4,958,828 | 3,760 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae;g__Klebsiella;s__ |
| 11 | 9acc4043 | no | yes | 4 | 2 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae;g__;s__ |
| 12 | 47ad3535 | no | yes | 82,861 | 1,904 | k__Bacteria;p__Firmicutes;c__Bacilli;o__Bacillales;f__Staphylococcaceae;g__Staphylococcus;s__ |
| 13 | 56eed05c | no | yes | 150,977 | 1,926 | k__Bacteria;p__Firmicutes;c__Bacilli;o__Bacillales;f__Planococcaceae;g__Sporosarcina;s__ginsengi |
| 14 | 8fca95d1 | no | yes | 5 | 3 | k__Bacteria;p__Bacteroidetes;c__Bacteroidia;o__Bacteroidales;f__Bacteroidaceae;g__Bacteroides;s__uniformis |
| 15 | 30fc8af2 | no | yes | 155,520 | 640 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae;g__Proteus;s__ |
| 16 | 957a16ed | no | yes | 213,484 | 431 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae;g__Providencia;s__ |
| 17 | a83080a7 | no | yes | 43,318 | 650 | k__Bacteria;p__Firmicutes;c__Bacilli;o__Bacillales;f__Bacillaceae;g__Bacillus;s__clausii |
| 18 | 009a4919 | no | yes | 57,665 | 771 | k__Bacteria;p__Firmicutes;c__Bacilli;o__Lactobacillales;f__Lactobacillaceae;g__;s__ |
| 19 | a49a16d2 | no | yes | 94 | 3 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae |
| 20 | 7121132c | no | yes | 90 | 20 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Pseudomonadales;f__Pseudomonadaceae;g__Pseudomonas;s__ |

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-16-remove-bloom-sequences/feature_table_cohort_noblooms.biom
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-16-remove-bloom-sequences/bloom_reads_per_sample.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-16-remove-bloom-sequences/bloom_asv_summary.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-16-remove-bloom-sequences/newbloom.10.fna
