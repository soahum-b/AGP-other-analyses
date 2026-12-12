# Step 8 - link VioScreen FFQ

No samples are removed in this step; six columns are added: has_ffq, vioscreen_survey_id, ffq_tables, vioscreen_started, vioscreen_finished, vioscreen_minutes.

## VioScreen files (ftp://ftp.microbio.me/AmericanGut/raw-vioscreen/)
| file | rows | unique sample IDs | unique survey IDs | sha256 |
|---|---|---|---|---|
| vioscreen_scores.tsv | 5,017 | 5,017 | 3,800 | `8448c0d0bc643a1a...` |
| vioscreen_micromacro.tsv | 5,019 | 5,019 | 3,802 | `f45971edf70bc9b6...` |
| vioscreen_foods_consumed_grams_per_day.tsv | 5,018 | 5,018 | 3,801 | `d196522212f9e171...` |
| start_and_stop_times.tsv | 4,331 | 4,331 | 4,331 | `5588c1d2a5f34d13...` |

- sample IDs with an FFQ in any table: 5,019
- sample IDs with conflicting survey_id between tables: 0

## Link to the step-7 table
| | n |
|---|---|
| samples in step-7 table | 11,035 |
| of which FFQ-linked (has_ffq) | 1,956 |
| of which in all three VioScreen tables | 1,956 |
| of which with a questionnaire start/end time | 1,956 |
| participants with an FFQ-linked sample | 1,707 |
| FFQ sample IDs NOT in the step-7 table (excluded earlier or never sequenced) | 3,063 |

- variables with data: 566; empty: 844

## FFQ year (vioscreen_started) of linked samples
| year | samples |
|---|---|
| 2014 | 67 |
| 2015 | 330 |
| 2016 | 652 |
| 2017 | 483 |
| 2018 | 335 |
| 2019 | 89 |

## Time to complete the questionnaire (minutes)
| statistic | minutes |
|---|---|
| mean | 4,634.5 |
| std | 36,106.6 |
| min | 1.8 |
| 5% | 12.6 |
| 25% | 18.8 |
| 50% | 24.8 |
| 75% | 34.2 |
| 95% | 331.6 |
| max | 956,285.1 |
| under 5 min (probably not answered seriously) | 7 |
| over 24 h (session left open; end time unreliable) | 68 |

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-8-link-vioscreen/agp_metadata_healthy_min_depth_ffq.tsv.gz
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-8-link-vioscreen/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-09-8-link-vioscreen/variable_codebook.csv
