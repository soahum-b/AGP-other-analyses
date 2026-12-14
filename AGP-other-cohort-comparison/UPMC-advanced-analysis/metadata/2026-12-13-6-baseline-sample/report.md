# UPMC advanced step 6 - baseline sample per patient

Rule: one representative run per stool (most read pairs when the same MFID was sequenced more than once), the earliest stool per patient, kept as baseline only if collected at or before the start of the primary regimen (days_from_rx_start <= 0). Details in the docstring of `scp/2026-12-13-6-baseline-sample/main.py`. Input table: `/ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-advanced-analysis/metadata/2026-12-13-5.2-responder-adjudicated/harmonised_metadata.tsv` (responder_definition: Diwakar adjudicated RFS-24 / PFS-12).

| | n |
|---|---|
| samples in the input table | 454 |
| runs collapsed as re-sequencing of the same stool | 19 (10 stools with >1 run) |
| distinct stools | 435 |
| patients | 140 |
| patients kept (earliest stool <= 0 d) | 16 |
| patients dropped (earliest stool after treatment start) | 124 |
| patients whose earliest stool is time point 1 | 129 |

## Earliest stool per patient - days from start of the primary regimen

median 46 d, IQR 5-278, range -51 to 1613; 1 patients more than 30 d before start.

| earliest stool within | patients | with responder | with PFS | with OS | with FFQ |
|---|---|---|---|---|---|
| <= 0 d (strict baseline, kept) | 16 | 15 | 16 | 16 | 16 |
| <= 7 d after start | 44 | 42 | 44 | 44 | 44 |
| <= 14 d after start | 49 | 47 | 49 | 49 | 49 |
| <= 30 d after start | 63 | 59 | 63 | 63 | 63 |
| <= 60 d after start | 80 | 75 | 80 | 80 | 80 |
| <= 90 d after start | 84 | 79 | 84 | 84 | 84 |
| any time (all patients) | 140 | 135 | 140 | 140 | 140 |

## Time point of the kept baseline samples

| time_point | n |
|---|---|
| Sample1# | 16 |

## Time point of the earliest stool, all patients

| time_point | n patients | n kept (<= 0 d) |
|---|---|---|
| Sample1# | 129 | 16 |
| Sample2# | 8 | 0 |
| Sample4# | 1 | 0 |
| Sample3# | 2 | 0 |

## Kept baseline patients - response / outcome / diet availability

| field | n |
|---|---|
| responder defined (Diwakar adjudicated RFS-24 / PFS-12) | 15 |
| PFS days + event | 16 |
| OS days + event | 16 |
| FFQ (NOVA-4 share) | 16 |
| treatment | other 9, anti-PD-1 + anti-CTLA-4 5, anti-PD-1 2 |
| seq_batch | pGTSH10d20221212 8, pGTSH14d20240603 4, pGTSH18d20250919 3, pGTSH15d20221212 1 |

## Note for the lead

Under the strict rule only 16 of 140 patients have a pre-treatment stool. The step-5 timing table shows that the first stool of most patients was collected in the first weeks after the start of therapy and that patients with EXIS/CMP study codes were enrolled months to years into treatment. Choosing a relaxed window (the `within_<n>d` columns above) is a project decision to be recorded in the README decisions table; this step does not make it.

## Outputs
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-advanced-analysis/metadata/2026-12-13-6-baseline-sample/baseline_sample.tsv (patient-level; stays on the cluster)
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-advanced-analysis/metadata/2026-12-13-6-baseline-sample/baseline_sample_ids.txt, variable_codebook.md, variable_codebook.csv
