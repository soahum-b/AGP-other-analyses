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
| samples in the table | 15,828 |
| FFQ-linked by step 8 (2019 tables) | 2,841 |
| FFQ-linked now (has_ffq) | 4,278 |
| newly linked (nov2022 only) | 1,437 |
| with complete Nov2022 intake (ffq_nov2022) | 3,644 |
| step-8 respondents absent from every Nov2022 file (UPF will stay blank) | 634 |
| in the Nov2022 HEI-2010 table | 3,643 |
| participants with an FFQ-linked sample | 3,679 |
| linked samples without an FFQ date (no survey_id in the Nov2022 export) | 1,437 |

## Linked samples by protocol
| ffq_protocol | samples |
|---|---|
| V4 | 2,321 |
| V5 | 1,023 |
| (2019 tables only) | 634 |
| mexico-V5 | 300 |

## Linked samples by link source
| ffq_link_source | samples |
|---|---|
| both | 2,207 |
| nov2022 | 1,437 |
| 2019-tables | 634 |

## Consistency: 2019 grams table vs Nov2022 V4 grams table
- linked samples in both tables: 2,204; shared food columns: 259 of 259
- cell-wise agreement (|difference| <= 0.05 g/day): 95.49%; samples identical on every shared column: 6

- variables with data: 578; empty: 836

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-8.2-link-vioscreen-all-protocols/agp_metadata_healthy_min_depth_ffq.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-8.2-link-vioscreen-all-protocols/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-8.2-link-vioscreen-all-protocols/variable_codebook.csv
