# Step 21 - genus table (unrarefied, Greengenes2 2024.09, `qiime taxa collapse --p-level 6`)

| | value |
|---|---|
| samples | 12,238 |
| reads | 217,742,239 (equal to step-18 per-sample GG2 reads: True) |
| collapsed features (distinct lineages to level 6) | 3,187 |
| of which named genera | 2,455 (97.6% of reads); the rest are lineages unclassified below family or higher |
| named genera in >= 10% of samples | 247 |
| named genera in >= 50% of samples | 77 |
| lineages seen in one sample only | 669 |
| per-sample share of reads with a genus | median 98.5%, p10 94.9%, min 13.4% |
| named genera per sample | median 105, IQR 83-129, range 10-335 |

## Top 25 named genera by reads
| genus | % reads | % samples | mean rel. abund. | median rel. abund. |
|---|---|---|---|---|
| g__Phocaeicola_A | 13.38 | 98.4 | 13.37% | 10.41% |
| g__Bacteroides_H_857956 | 12.32 | 99.4 | 12.44% | 9.40% |
| g__Faecalibacterium | 7.48 | 98.2 | 7.30% | 5.48% |
| g__Prevotella | 7.16 | 79.8 | 6.11% | 0.16% |
| g__Agathobacter_164117 | 2.98 | 94.0 | 2.81% | 1.24% |
| g__Alistipes_A_871400 | 2.85 | 95.4 | 2.91% | 1.85% |
| g__Blautia_A_141781 | 2.78 | 99.3 | 2.59% | 1.85% |
| g__Parabacteroides_B_862066 | 2.16 | 95.1 | 2.37% | 1.53% |
| g__Akkermansia | 2.10 | 74.1 | 2.22% | 0.18% |
| g__Gemmiger_A_73129 | 1.79 | 94.3 | 2.03% | 1.22% |
| g__Lachnospira | 1.45 | 95.4 | 1.38% | 0.87% |
| g__Vescimonas | 1.19 | 85.8 | 1.16% | 0.48% |
| g__Ruminococcus_E | 1.17 | 76.0 | 1.09% | 0.44% |
| g__SFMI01 | 1.08 | 66.3 | 1.18% | 0.09% |
| g__Bifidobacterium_388775 | 0.97 | 79.0 | 1.02% | 0.21% |
| g__Dialister_37762 | 0.94 | 59.9 | 0.96% | 0.05% |
| g__Faecousia | 0.90 | 86.5 | 0.88% | 0.39% |
| g__Roseburia_A_166204 | 0.86 | 88.4 | 0.86% | 0.32% |
| g__Hominicoprocola | 0.82 | 77.0 | 0.81% | 0.49% |
| g__Acetatifactor | 0.82 | 84.5 | 0.81% | 0.24% |
| g__CAG-269 | 0.73 | 70.0 | 0.83% | 0.26% |
| g__Mediterraneibacter_A_155507 | 0.68 | 93.7 | 0.63% | 0.31% |
| g__Paraprevotella | 0.68 | 35.2 | 0.66% | 0.00% |
| g__Barnesiella_B | 0.68 | 67.0 | 0.69% | 0.22% |
| g__CAG-273 | 0.66 | 54.7 | 0.69% | 0.03% |

## Top 25 named genera by mean relative abundance (differs from the reads ranking when depth is uneven)
| genus | mean rel. abund. | % samples |
|---|---|---|
| g__Phocaeicola_A | 13.37% | 98.4 |
| g__Bacteroides_H_857956 | 12.44% | 99.4 |
| g__Faecalibacterium | 7.30% | 98.2 |
| g__Prevotella | 6.11% | 79.8 |
| g__Alistipes_A_871400 | 2.91% | 95.4 |
| g__Agathobacter_164117 | 2.81% | 94.0 |
| g__Blautia_A_141781 | 2.59% | 99.3 |
| g__Parabacteroides_B_862066 | 2.37% | 95.1 |
| g__Akkermansia | 2.22% | 74.1 |
| g__Gemmiger_A_73129 | 2.03% | 94.3 |
| g__Lachnospira | 1.38% | 95.4 |
| g__SFMI01 | 1.18% | 66.3 |
| g__Vescimonas | 1.16% | 85.8 |
| g__Ruminococcus_E | 1.09% | 76.0 |
| g__Bifidobacterium_388775 | 1.02% | 79.0 |
| g__Dialister_37762 | 0.96% | 59.9 |
| g__Faecousia | 0.88% | 86.5 |
| g__Roseburia_A_166204 | 0.86% | 88.4 |
| g__CAG-269 | 0.83% | 70.0 |
| g__Acetatifactor | 0.81% | 84.5 |
| g__Hominicoprocola | 0.81% | 77.0 |
| g__Barnesiella_B | 0.69% | 67.0 |
| g__CAG-273 | 0.69% | 54.7 |
| g__Paraprevotella | 0.66% | 35.2 |
| g__Anaerostipes | 0.65% | 96.2 |

## Unclassified-at-genus lineages with the most reads
| lineage | % reads | % samples |
|---|---|---|
| d__Bacteria;p__Bacillota_A_368345;c__Clostridia_258483;o__Lachnospirales;f__Lachnospiraceae;g__ | 0.55 | 95.9 |
| d__Bacteria;p__Bacillota_A_368345;c__Clostridia_258483;o__TANB77;f__CAG-508;g__ | 0.47 | 52.8 |
| d__Bacteria;p__Pseudomonadota;c__Alphaproteobacteria;o__RF32;f__CAG-239;g__ | 0.15 | 15.6 |
| d__Bacteria;p__Bacillota_A_368345;c__Clostridia_258483;o__Oscillospirales;f__Acutalibacteraceae;g__ | 0.12 | 59.2 |
| d__Bacteria;p__Bacillota_A_368345;c__Clostridia_258483;o__Oscillospirales;f__Ruminococcaceae;g__ | 0.12 | 63.0 |
| d__Bacteria;p__Bacillota_A_368345;c__Clostridia_258483;o__Oscillospirales;f__Oscillospiraceae_88309;g__ | 0.11 | 78.4 |
| d__Bacteria;p__Bacillota_A_368345;c__Clostridia_258483;o__Christensenellales;f__CAG-138;g__ | 0.09 | 25.4 |
| d__Bacteria;p__Bacillota_A_368345;c__Clostridia_258483;o__Peptostreptococcales;f__Anaerovoracaceae;g__ | 0.09 | 69.8 |
| d__Bacteria;p__Pseudomonadota;c__Gammaproteobacteria;o__Enterobacterales_737866;f__Enterobacteriaceae_A_725029;g__ | 0.08 | 8.8 |
| d__Bacteria;p__Bacillota_I;c__Bacilli_A;o__RF39;f__UBA660;g__ | 0.08 | 32.9 |

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-10-21-genus-table/genus_table.qza
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-10-21-genus-table/genus_table.biom
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-10-21-genus-table/genus_counts.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-10-21-genus-table/genus_relative_abundance.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-10-21-genus-table/genus_summary.csv
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx/metadata/2026-12-10-21-genus-table/commands.sh
