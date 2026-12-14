# UPMC adjuvant step 6 - baseline sample per patient

Rule: one representative run per stool (most read pairs when the same MFID was sequenced more than once), the earliest stool per patient, kept as baseline only if collected at or before the start of the primary regimen (days_from_rx_start <= 0). Details in the docstring of `scp/2026-12-13-6-baseline-sample/main.py`. Input table: `/ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-adjuvant-analysis/metadata/2026-12-13-5.2-responder-adjudicated/harmonised_metadata.tsv` (responder_definition: Diwakar adjudicated RFS-24 / PFS-12).

| | n |
|---|---|
| samples in the input table | 208 |
| runs collapsed as re-sequencing of the same stool | 3 (3 stools with >1 run) |
| distinct stools | 205 |
| patients | 67 |
| patients kept (earliest stool <= 0 d) | 3 |
| patients dropped (earliest stool after treatment start) | 64 |
| patients whose earliest stool is time point 1 | 63 |

## Earliest stool per patient - days from start of the primary regimen

median 44 d, IQR 8-149, range -17 to 1393; 0 patients more than 30 d before start.

| earliest stool within | patients | with responder | with PFS | with OS | with FFQ |
|---|---|---|---|---|---|
| <= 0 d (strict baseline, kept) | 3 | 3 | 3 | 3 | 0 |
| <= 7 d after start | 16 | 16 | 16 | 16 | 0 |
| <= 14 d after start | 21 | 19 | 21 | 21 | 0 |
| <= 30 d after start | 30 | 26 | 30 | 30 | 0 |
| <= 60 d after start | 39 | 34 | 39 | 39 | 0 |
| <= 90 d after start | 41 | 36 | 41 | 41 | 0 |
| any time (all patients) | 67 | 62 | 67 | 67 | 0 |

## Time point of the kept baseline samples

| time_point | n |
|---|---|
| Sample1# | 3 |

## Time point of the earliest stool, all patients

| time_point | n patients | n kept (<= 0 d) |
|---|---|---|
| Sample1# | 63 | 3 |
| Sample2# | 4 | 0 |

## Kept baseline patients - response / outcome / diet availability

| field | n |
|---|---|
| responder defined (Diwakar adjudicated RFS-24 / PFS-12) | 3 |
| PFS days + event | 3 |
| OS days + event | 3 |
| FFQ (NOVA-4 share) | 0 |
| treatment | anti-PD-1 3 |
| seq_batch | pGTSH10d20221212 3 |

## Note for the lead

Under the strict rule only 3 of 67 patients have a pre-treatment stool. The step-5 timing table shows that the first stool of most patients was collected in the first weeks after the start of therapy and that patients with EXIS/CMP study codes were enrolled months to years into treatment. Choosing a relaxed window (the `within_<n>d` columns above) is a project decision to be recorded in the README decisions table; this step does not make it.

## Outputs
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-adjuvant-analysis/metadata/2026-12-13-6-baseline-sample/baseline_sample.tsv (patient-level; stays on the cluster)
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-adjuvant-analysis/metadata/2026-12-13-6-baseline-sample/baseline_sample_ids.txt, variable_codebook.md, variable_codebook.csv
