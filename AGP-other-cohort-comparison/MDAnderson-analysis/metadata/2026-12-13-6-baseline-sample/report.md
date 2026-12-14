# MD Anderson step 6 - one sample per patient per assay

Rule: the deposits hold one stool per patient and no dates, so the deposited sample is the baseline by construction, taken separately for the 16S and the WGS assay (details and flags in the docstring of `scp/2026-12-13-6-baseline-sample/main.py`). No patient dropped; patient-assay combinations with more than one sample: 0 (checked).

| assay | project | patients | treated | on ICB | with responder | with PFS | with DSQ | with fiber_cat | with both assays |
|---|---|---|---|---|---|---|---|---|---|
| 16S | PRJEB22894 | 43 | 0 | 0 | 0 | 0 | 0 | 0 | 24 |
| 16S | PRJNA770295 | 438 | 293 | 254 | 293 | 163 | 128 | 128 | 167 |
| WGS | PRJEB22893 | 25 | 0 | 0 | 0 | 0 | 0 | 0 | 24 |
| WGS | PRJNA770295 | 167 | 167 | 158 | 167 | 115 | 94 | 94 | 167 |
| 16S | all | 481 | 293 | 254 | 293 | 163 | 128 | 128 | 191 |
| WGS | all | 192 | 167 | 158 | 167 | 115 | 94 | 94 | 191 |

Calibration set (same stool, both assays): 191 patients = 167 PRJNA770295 BioSamples (167 with responder, 115 with PFS) + 24 2018 alias pairs (no attributes).

## Responder by treatment class (PRJNA770295 patients, 16S rows = all 438)

| treatment | responder 1 | responder 0 | empty |
|---|---|---|---|
| (none) | 0 | 0 | 145 |
| anti-PD-1 | 111 | 59 | 0 |
| other | 82 | 41 | 0 |

## Note for the lead

Response and PFS exist only for the 293 PRJNA770295 patients on systemic therapy (170 anti-PD-1); PFS for 163 of them. The 145 untreated patients have a stool but no outcome; the 2018 patients have no attributes. For a projection that needs outcomes, filter on `treated = 1` (or `on_icb = 1`) - a project decision for the README, not applied here.

## Outputs
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-6-baseline-sample/baseline_sample.tsv (assay column)
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-6-baseline-sample/baseline_sample_16s.tsv <- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-16S-analysis/metadata/2026-12-13-6-baseline-sample/baseline_sample.tsv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-6-baseline-sample/baseline_sample_wgs.tsv <- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-WGS-analysis/metadata/2026-12-13-6-baseline-sample/baseline_sample.tsv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-6-baseline-sample/baseline_sample_ids_16s.txt, baseline_sample_ids_wgs.txt, variable_codebook.md, variable_codebook.csv
