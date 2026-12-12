# Step 21 - genus table (unrarefied, Greengenes2 2024.09, `qiime taxa collapse --p-level 6`)

| | value |
|---|---|
| samples | 15,478 |
| reads | 268,894,655 (equal to step-18 per-sample GG2 reads: True) |
| collapsed features (distinct lineages to level 6) | 3,372 |
| of which named genera | 2,602 (97.7% of reads); the rest are lineages unclassified below family or higher |
| named genera in >= 10% of samples | 243 |
| named genera in >= 50% of samples | 76 |
| lineages seen in one sample only | 708 |
| per-sample share of reads with a genus | median 98.5%, p10 95.1%, min 13.4% |
| named genera per sample | median 105, IQR 82-128, range 8-335 |

## Top 25 named genera by reads
| genus | % reads | % samples | mean rel. abund. | median rel. abund. |
|---|---|---|---|---|
| g__Phocaeicola_A | 13.44 | 98.2 | 13.39% | 10.37% |
| g__Bacteroides_H_857956 | 12.32 | 99.2 | 12.48% | 9.53% |
| g__Faecalibacterium | 7.41 | 97.9 | 7.19% | 5.38% |
| g__Prevotella | 6.87 | 80.0 | 5.90% | 0.16% |
| g__Agathobacter_164117 | 3.07 | 93.7 | 2.84% | 1.30% |
| g__Alistipes_A_871400 | 2.91 | 94.7 | 2.93% | 1.87% |
| g__Blautia_A_141781 | 2.81 | 99.1 | 2.64% | 1.92% |
| g__Akkermansia | 2.24 | 74.2 | 2.32% | 0.19% |
| g__Parabacteroides_B_862066 | 2.15 | 94.5 | 2.35% | 1.54% |
| g__Gemmiger_A_73129 | 1.85 | 93.9 | 2.04% | 1.23% |
| g__Lachnospira | 1.58 | 95.1 | 1.53% | 0.91% |
| g__Bifidobacterium_388775 | 1.25 | 78.9 | 1.29% | 0.23% |
| g__Vescimonas | 1.18 | 84.6 | 1.14% | 0.46% |
| g__Ruminococcus_E | 1.17 | 75.2 | 1.08% | 0.42% |
| g__SFMI01 | 1.03 | 64.8 | 1.11% | 0.08% |
| g__Dialister_37762 | 1.02 | 61.2 | 0.99% | 0.06% |
| g__Faecousia | 0.89 | 85.5 | 0.86% | 0.38% |
| g__Roseburia_A_166204 | 0.88 | 88.0 | 0.88% | 0.33% |
| g__Acetatifactor | 0.84 | 83.8 | 0.83% | 0.24% |
| g__Hominicoprocola | 0.80 | 75.5 | 0.78% | 0.46% |
| g__CAG-269 | 0.71 | 68.1 | 0.80% | 0.23% |
| g__Mediterraneibacter_A_155507 | 0.69 | 93.4 | 0.65% | 0.32% |
| g__Barnesiella_B | 0.67 | 66.6 | 0.68% | 0.22% |
| g__Anaerostipes | 0.67 | 96.1 | 0.69% | 0.38% |
| g__Fusicatenibacter | 0.66 | 92.3 | 0.66% | 0.36% |

## Top 25 named genera by mean relative abundance (differs from the reads ranking when depth is uneven)
| genus | mean rel. abund. | % samples |
|---|---|---|
| g__Phocaeicola_A | 13.39% | 98.2 |
| g__Bacteroides_H_857956 | 12.48% | 99.2 |
| g__Faecalibacterium | 7.19% | 97.9 |
| g__Prevotella | 5.90% | 80.0 |
| g__Alistipes_A_871400 | 2.93% | 94.7 |
| g__Agathobacter_164117 | 2.84% | 93.7 |
| g__Blautia_A_141781 | 2.64% | 99.1 |
| g__Parabacteroides_B_862066 | 2.35% | 94.5 |
| g__Akkermansia | 2.32% | 74.2 |
| g__Gemmiger_A_73129 | 2.04% | 93.9 |
| g__Lachnospira | 1.53% | 95.1 |
| g__Bifidobacterium_388775 | 1.29% | 78.9 |
| g__Vescimonas | 1.14% | 84.6 |
| g__SFMI01 | 1.11% | 64.8 |
| g__Ruminococcus_E | 1.08% | 75.2 |
| g__Dialister_37762 | 0.99% | 61.2 |
| g__Roseburia_A_166204 | 0.88% | 88.0 |
| g__Faecousia | 0.86% | 85.5 |
| g__Acetatifactor | 0.83% | 83.8 |
| g__CAG-269 | 0.80% | 68.1 |
| g__Hominicoprocola | 0.78% | 75.5 |
| g__Anaerostipes | 0.69% | 96.1 |
| g__Barnesiella_B | 0.68% | 66.6 |
| g__Fusicatenibacter | 0.66% | 92.3 |
| g__CAG-273 | 0.65% | 52.6 |

## Unclassified-at-genus lineages with the most reads
| lineage | % reads | % samples |
|---|---|---|
| d__Bacteria;p__Bacillota_A_368345;c__Clostridia_258483;o__Lachnospirales;f__Lachnospiraceae;g__ | 0.55 | 95.4 |
| d__Bacteria;p__Bacillota_A_368345;c__Clostridia_258483;o__TANB77;f__CAG-508;g__ | 0.42 | 48.9 |
| d__Bacteria;p__Pseudomonadota;c__Alphaproteobacteria;o__RF32;f__CAG-239;g__ | 0.13 | 14.3 |
| d__Bacteria;p__Bacillota_A_368345;c__Clostridia_258483;o__Oscillospirales;f__Acutalibacteraceae;g__ | 0.12 | 58.1 |
| d__Bacteria;p__Bacillota_A_368345;c__Clostridia_258483;o__Oscillospirales;f__Ruminococcaceae;g__ | 0.11 | 61.7 |
| d__Bacteria;p__Bacillota_A_368345;c__Clostridia_258483;o__Oscillospirales;f__Oscillospiraceae_88309;g__ | 0.11 | 77.5 |
| d__Bacteria;p__Pseudomonadota;c__Gammaproteobacteria;o__Enterobacterales_737866;f__Enterobacteriaceae_A_725029;g__ | 0.10 | 8.5 |
| d__Bacteria;p__Bacillota_A_368345;c__Clostridia_258483;o__Christensenellales;f__CAG-138;g__ | 0.09 | 25.6 |
| d__Bacteria;p__Bacillota_A_368345;c__Clostridia_258483;o__Peptostreptococcales;f__Anaerovoracaceae;g__ | 0.09 | 68.7 |
| d__Bacteria;p__Bacillota_I;c__Bacilli_A;o__RF39;f__UBA660;g__ | 0.08 | 32.1 |

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-10-21-genus-table/genus_table.qza
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-10-21-genus-table/genus_table.biom
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-10-21-genus-table/genus_counts.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-10-21-genus-table/genus_relative_abundance.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-10-21-genus-table/genus_summary.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-10-21-genus-table/commands.sh
