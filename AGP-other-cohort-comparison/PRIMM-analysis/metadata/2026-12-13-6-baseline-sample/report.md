# PRIMM step 6 - baseline sample per patient

Rule: the shared rule (earliest stool per patient at or before treatment start) cannot be evaluated - the deposit has no patient identifier, time point or collection date. All runs are kept under the assumption one run = one patient's baseline stool (provisional; see docstring).

| | n |
|---|---|
| runs in step 5 | 161 |
| duplicated run accessions | 0 |
| duplicated experiment accessions | 0 |
| patients (assumed = runs) kept | 161 |
| dropped | 0 |

## Time-point distribution of kept samples

Not available: the deposit has no time-point field (all 161 empty).

## Kept patients - response / outcome / diet availability

| field | n |
|---|---|
| responder (Study_Clin_Response) | 161 |
| responder_pfs360 (PFS_Response_at_360) | 159 |
| PFS days + event | 0 |
| OS days + event | 0 |
| FFQ / UPF | 0 |
| treatment | anti-PD-1 97, anti-PD-1 + anti-CTLA-4 53, other 11 |

## Treatment by cohort

| cohort | anti-PD-1 | anti-PD-1 + anti-CTLA-4 | other |
|---|---|---|---|
| PRIMM-Barcelona | 11 | 1 | 0 |
| PRIMM-Leeds | 19 | 12 | 10 |
| PRIMM-NL | 42 | 12 | 1 |
| PRIMM-UK | 25 | 28 | 0 |

## Outputs
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/PRIMM-analysis/metadata/2026-12-13-6-baseline-sample/baseline_sample.tsv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/PRIMM-analysis/metadata/2026-12-13-6-baseline-sample/baseline_sample_ids.txt, variable_codebook.md, variable_codebook.csv
