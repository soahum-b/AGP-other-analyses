# Step 8.2 - FFQ link completed with the Nov2022 export (protocols V4, V5, mexico-V5)

Supersedes the FFQ coverage of step 8. No samples are removed; four columns are added (ffq_protocol, ffq_nov2022, ffq_link_source, in_hei2010_nov2022) and has_ffq is re-defined as step-8 link OR presence in a Nov2022 protocol file.

## Nov2022 files (ftp://ftp.microbio.me/AmericanGut/raw-vioscreen/Nov2022/)
| file | sample IDs | sha256 |
|---|---|---|
| barcode_indexed_vs_formatted_pivot_foodsconsumed_grams_per_day_protocol-V4.tsv.gz | 4,009 | `136eedb8ca475049...` |
| barcode_indexed_vs_formatted_pivot_foodsconsumed_calories_per_day_protocol-V4.tsv.gz | 4,009 | `b6e1cdaa2ed80bed...` |
| barcode_indexed_vs_formatted_pivot_foodsconsumed_grams_per_day_protocol-V5.tsv.gz | 2,228 | `7a0d8d43f28853c0...` |
| barcode_indexed_vs_formatted_pivot_foodsconsumed_calories_per_day_protocol-V5.tsv.gz | 2,228 | `c5fd2d7ccf232600...` |
| barcode_indexed_vs_formatted_pivot_foodsconsumed_grams_per_day_protocol-mexico-V5.tsv.gz | 799 | `7b22616de808d4a4...` |
| barcode_indexed_vs_formatted_pivot_foodsconsumed_calories_per_day_protocol-mexico-V5.tsv.gz | 799 | `14d39d4bcfb87d37...` |
| barcode_indexed_vs_formatted_pivot_dietaryscore_Hei2010.tsv.gz | 7,034 | `93b42b86ca34c8ff...` |

- sample IDs in more than one protocol file: 0

## Link to the step-7/8 table
| | n |
|---|---|
| samples in the table | 11,035 |
| FFQ-linked by step 8 (2019 tables) | 1,956 |
| FFQ-linked now (has_ffq) | 2,935 |
| newly linked (nov2022 only) | 979 |
| with complete Nov2022 intake (ffq_nov2022) | 2,629 |
| step-8 respondents absent from every Nov2022 file (UPF will stay blank) | 306 |
| in the Nov2022 HEI-2010 table | 2,628 |
| participants with an FFQ-linked sample | 2,664 |
| linked samples without an FFQ date (no survey_id in the Nov2022 export) | 979 |

## Linked samples by protocol
| ffq_protocol | samples |
|---|---|
| V4 | 1,730 |
| V5 | 711 |
| (2019 tables only) | 306 |
| mexico-V5 | 188 |

## Linked samples by link source
| ffq_link_source | samples |
|---|---|
| both | 1,650 |
| nov2022 | 979 |
| 2019-tables | 306 |

## Consistency: 2019 grams table vs Nov2022 V4 grams table
- linked samples in both tables: 1,650; shared food columns: 259 of 259
- cell-wise agreement (|difference| <= 0.05 g/day): 95.48%; samples identical on every shared column: 4

- variables with data: 570; empty: 844

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-8.2-link-vioscreen-all-protocols/agp_metadata_healthy_min_depth_ffq.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-8.2-link-vioscreen-all-protocols/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-13-8.2-link-vioscreen-all-protocols/variable_codebook.csv
