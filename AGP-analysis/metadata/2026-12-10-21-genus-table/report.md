# Step 21 - genus table (unrarefied, Greengenes2 2024.09, `qiime taxa collapse --p-level 6`)

| | value |
|---|---|
| samples | 9,127 |
| reads | 160,549,198 (equal to step-18 per-sample GG2 reads: True) |
| collapsed features (distinct lineages to level 6) | 3,002 |
| of which named genera | 2,309 (97.5% of reads); the rest are lineages unclassified below family or higher |
| named genera in >= 10% of samples | 251 |
| named genera in >= 50% of samples | 79 |
| lineages seen in one sample only | 659 |
| per-sample share of reads with a genus | median 98.4%, p10 94.8%, min 32.5% |
| named genera per sample | median 107, IQR 85-131, range 12-335 |

## Top 25 named genera by reads
| genus | % reads | % samples | mean rel. abund. | median rel. abund. |
|---|---|---|---|---|
| g__Phocaeicola_A | 12.84 | 98.6 | 13.18% | 10.35% |
| g__Bacteroides_H_857956 | 11.67 | 99.5 | 12.06% | 9.14% |
| g__Faecalibacterium | 7.72 | 98.7 | 7.40% | 5.61% |
| g__Prevotella | 7.32 | 80.1 | 6.15% | 0.17% |
| g__Agathobacter_164117 | 3.01 | 94.6 | 2.83% | 1.29% |
| g__Alistipes_A_871400 | 2.81 | 95.7 | 2.92% | 1.88% |
| g__Blautia_A_141781 | 2.65 | 99.4 | 2.56% | 1.85% |
| g__Akkermansia | 2.15 | 75.5 | 2.30% | 0.21% |
| g__Parabacteroides_B_862066 | 2.09 | 95.5 | 2.33% | 1.54% |
| g__Gemmiger_A_73129 | 1.83 | 95.1 | 2.04% | 1.26% |
| g__Lachnospira | 1.48 | 96.0 | 1.41% | 0.90% |
| g__Vescimonas | 1.30 | 87.2 | 1.21% | 0.53% |
| g__SFMI01 | 1.22 | 68.9 | 1.28% | 0.13% |
| g__Ruminococcus_E | 1.19 | 77.5 | 1.10% | 0.47% |
| g__Faecousia | 0.96 | 87.8 | 0.93% | 0.44% |
| g__Dialister_37762 | 0.95 | 59.8 | 0.95% | 0.05% |
| g__Bifidobacterium_388775 | 0.94 | 79.5 | 0.97% | 0.22% |
| g__Hominicoprocola | 0.86 | 78.7 | 0.83% | 0.53% |
| g__Acetatifactor | 0.85 | 85.6 | 0.84% | 0.26% |
| g__Roseburia_A_166204 | 0.84 | 88.8 | 0.85% | 0.32% |
| g__CAG-269 | 0.79 | 72.8 | 0.86% | 0.32% |
| g__Barnesiella_B | 0.71 | 68.7 | 0.71% | 0.25% |
| g__CAG-273 | 0.70 | 57.2 | 0.72% | 0.06% |
| g__Mediterraneibacter_A_155507 | 0.69 | 93.8 | 0.62% | 0.30% |
| g__Paraprevotella | 0.68 | 35.9 | 0.66% | 0.00% |

## Top 25 named genera by mean relative abundance (differs from the reads ranking when depth is uneven)
| genus | mean rel. abund. | % samples |
|---|---|---|
| g__Phocaeicola_A | 13.18% | 98.6 |
| g__Bacteroides_H_857956 | 12.06% | 99.5 |
| g__Faecalibacterium | 7.40% | 98.7 |
| g__Prevotella | 6.15% | 80.1 |
| g__Alistipes_A_871400 | 2.92% | 95.7 |
| g__Agathobacter_164117 | 2.83% | 94.6 |
| g__Blautia_A_141781 | 2.56% | 99.4 |
| g__Parabacteroides_B_862066 | 2.33% | 95.5 |
| g__Akkermansia | 2.30% | 75.5 |
| g__Gemmiger_A_73129 | 2.04% | 95.1 |
| g__Lachnospira | 1.41% | 96.0 |
| g__SFMI01 | 1.28% | 68.9 |
| g__Vescimonas | 1.21% | 87.2 |
| g__Ruminococcus_E | 1.10% | 77.5 |
| g__Bifidobacterium_388775 | 0.97% | 79.5 |
| g__Dialister_37762 | 0.95% | 59.8 |
| g__Faecousia | 0.93% | 87.8 |
| g__CAG-269 | 0.86% | 72.8 |
| g__Roseburia_A_166204 | 0.85% | 88.8 |
| g__Acetatifactor | 0.84% | 85.6 |
| g__Hominicoprocola | 0.83% | 78.7 |
| g__CAG-273 | 0.72% | 57.2 |
| g__Barnesiella_B | 0.71% | 68.7 |
| g__Paraprevotella | 0.66% | 35.9 |
| g__Fusicatenibacter | 0.65% | 93.3 |

## Unclassified-at-genus lineages with the most reads
| lineage | % reads | % samples |
|---|---|---|
| d__Bacteria;p__Bacillota_A_368345;c__Clostridia_258483;o__Lachnospirales;f__Lachnospiraceae;g__ | 0.58 | 96.3 |
| d__Bacteria;p__Bacillota_A_368345;c__Clostridia_258483;o__TANB77;f__CAG-508;g__ | 0.52 | 55.1 |
| d__Bacteria;p__Pseudomonadota;c__Alphaproteobacteria;o__RF32;f__CAG-239;g__ | 0.15 | 16.1 |
| d__Bacteria;p__Bacillota_A_368345;c__Clostridia_258483;o__Oscillospirales;f__Ruminococcaceae;g__ | 0.14 | 64.0 |
| d__Bacteria;p__Bacillota_A_368345;c__Clostridia_258483;o__Oscillospirales;f__Oscillospiraceae_88309;g__ | 0.12 | 79.1 |
| d__Bacteria;p__Bacillota_A_368345;c__Clostridia_258483;o__Oscillospirales;f__Acutalibacteraceae;g__ | 0.11 | 59.7 |
| d__Bacteria;p__Bacillota_A_368345;c__Clostridia_258483;o__Christensenellales;f__CAG-138;g__ | 0.10 | 26.8 |
| d__Bacteria;p__Bacillota_A_368345;c__Clostridia_258483;o__Peptostreptococcales;f__Anaerovoracaceae;g__ | 0.09 | 71.6 |
| d__Bacteria;p__Bacillota_I;c__Bacilli_A;o__RF39;f__UBA660;g__ | 0.09 | 35.1 |
| d__Bacteria;p__Bacteroidota;c__Bacteroidia;o__Bacteroidales;f__Muribaculaceae;g__ | 0.08 | 13.6 |

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-21-genus-table/genus_table.qza
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-21-genus-table/genus_table.biom
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-21-genus-table/genus_counts.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-21-genus-table/genus_relative_abundance.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-21-genus-table/genus_summary.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-21-genus-table/commands.sh
