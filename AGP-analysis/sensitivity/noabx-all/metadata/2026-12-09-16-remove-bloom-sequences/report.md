# Step 16 - bloom sequences removed

Rule: BLOOM_SET = `top10` - the 10 bloom sequences of `newbloom.10.fna` are trimmed to the table's sequence length (150 nt) and every ASV equal to one of them is dropped (exact match). Reference: `scp/reference/blooms/README.md`.

| | ASVs | reads |
|---|---|---|
| cohort table (step 15) | 651,751 | 348,236,397 |
| bloom ASVs removed (found in the table) | 10 of 10 | 79,033,412 (22.70% of reads) |
| all 20 candidates present in the table (for comparison) | 20 of 20 | 80,293,305 (23.06% of reads) |
| after removal | 651,741 | 269,202,985 |

Samples: 15,828; with at least one bloom read: 14,995 (94.7%).

## Bloom reads as % of a sample's reads
| median | p75 | p90 | p95 | p99 | max |
|---|---|---|---|---|---|
| 2.37 | 42.39 | 70.71 | 82.22 | 94.25 | 99.50 |

Samples with more than half their reads from blooms: 3,290; more than 10%: 6,657.

## Samples that fall below 1,250 reads after removal: 350

They are kept in this step's table (`below_1250_after` in bloom_reads_per_sample.csv). Whether to re-apply the depth rule is the next decision.

## The 20 candidate bloom sequences in this cohort (paper's rank order)
| rank | bloom | removed | in table | reads | samples | taxonomy (Greengenes 13_8) |
|---|---|---|---|---|---|---|
| 1 | 691656f3 | yes | yes | 4,186,777 | 4,350 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Pseudomonadales;f__Pseudomonadaceae;g__Pseudomonas;s__fragi |
| 2 | 41f1c6e4 | yes | yes | 260,722 | 238 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae;g__Trabulsiella;s__farmeri |
| 3 | ece1af98 | yes | yes | 1,335,566 | 1,950 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae |
| 4 | 04195686 | yes | yes | 59,385,324 | 14,470 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae;g__Escherichia;s__coli |
| 5 | df3f8cda | yes | yes | 375,581 | 594 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae;g__Morganella;s__ |
| 6 | bc23d2ee | yes | yes | 1,567,685 | 2,240 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Pseudomonadales;f__Pseudomonadaceae;g__Pseudomonas;s__ |
| 7 | 4e1758e8 | yes | yes | 4,260,101 | 3,801 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae;g__Citrobacter;s__ |
| 8 | 6ed71523 | yes | yes | 82,162 | 1,818 | k__Bacteria;p__Firmicutes;c__Bacilli;o__Lactobacillales;f__Lactobacillaceae;g__Lactobacillus;s__zeae |
| 9 | d56536a9 | yes | yes | 77,799 | 606 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Pseudomonadales;f__Pseudomonadaceae;g__Pseudomonas;s__ |
| 10 | c18afe57 | yes | yes | 7,501,695 | 6,268 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae;g__Klebsiella;s__ |
| 11 | 9acc4043 | no | yes | 885 | 10 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae;g__;s__ |
| 12 | 47ad3535 | no | yes | 149,201 | 3,264 | k__Bacteria;p__Firmicutes;c__Bacilli;o__Bacillales;f__Staphylococcaceae;g__Staphylococcus;s__ |
| 13 | 56eed05c | no | yes | 215,206 | 2,842 | k__Bacteria;p__Firmicutes;c__Bacilli;o__Bacillales;f__Planococcaceae;g__Sporosarcina;s__ginsengi |
| 14 | 8fca95d1 | no | yes | 5 | 3 | k__Bacteria;p__Bacteroidetes;c__Bacteroidia;o__Bacteroidales;f__Bacteroidaceae;g__Bacteroides;s__uniformis |
| 15 | 30fc8af2 | no | yes | 287,117 | 1,065 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae;g__Proteus;s__ |
| 16 | 957a16ed | no | yes | 429,016 | 851 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae;g__Providencia;s__ |
| 17 | a83080a7 | no | yes | 80,692 | 1,006 | k__Bacteria;p__Firmicutes;c__Bacilli;o__Bacillales;f__Bacillaceae;g__Bacillus;s__clausii |
| 18 | 009a4919 | no | yes | 97,526 | 1,263 | k__Bacteria;p__Firmicutes;c__Bacilli;o__Lactobacillales;f__Lactobacillaceae;g__;s__ |
| 19 | a49a16d2 | no | yes | 96 | 4 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Enterobacteriales;f__Enterobacteriaceae |
| 20 | 7121132c | no | yes | 149 | 37 | k__Bacteria;p__Proteobacteria;c__Gammaproteobacteria;o__Pseudomonadales;f__Pseudomonadaceae;g__Pseudomonas;s__ |

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-16-remove-bloom-sequences/feature_table_cohort_noblooms.biom
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-16-remove-bloom-sequences/bloom_reads_per_sample.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-16-remove-bloom-sequences/bloom_asv_summary.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-16-remove-bloom-sequences/newbloom.10.fna
