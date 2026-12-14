# notes_for_docs - PRIMM-analysis steps 5 and 6 (2026-12-13)

All numbers below are copied from `metadata/2026-12-13-5-harmonised-metadata/report.md` [5] and `metadata/2026-12-13-6-baseline-sample/report.md` [6].

## README step rows

| step | decision / action | output |
|---|---|---|
| `2026-12-13-5-harmonised-metadata` | one row per run: identifiers, step 2-4 QC columns, the deposited clinical fields recoded to the shared vocabulary (treatment, responder); fields the deposit lacks left empty and listed, not filled from the publication | `harmonised_metadata.tsv`, `variable_codebook.md/.csv`, `report.md`, `commands.sh` |
| `2026-12-13-6-baseline-sample` | the shared baseline rule cannot be evaluated (no patient id, time point or date in the deposit); all 161 runs kept under the assumption one run = one patient's baseline (provisional) | `baseline_sample.tsv`, `baseline_sample_ids.txt`, codebook, `report.md` |

## README "Results so far"

Step 5 (2026-12-13): 161 runs; cohort PRIMM-NL 55, PRIMM-UK 53, PRIMM-Leeds 41, PRIMM-Barcelona 12 (UK 94, Netherlands 55, Spain 12). Treatment anti-PD-1 97, anti-PD-1 + anti-CTLA-4 53, other 11 (anti-CTLA-4 monotherapy, 10 of them Leeds). Responder (`Study_Clin_Response`) 91 / 70; `PFS_Response_at_360` Responder 74, Non_Responder 85, 2 empty - 16 study responders are PFS-360 non-responders, none the reverse. Empty in the deposit (not filled from Lee et al. 2022): patient id, time point, stool date, treatment start, setting, best response, PFS days/event, OS, age, sex, BMI, PPI/H2RA, antibiotics, FFQ, sequencing batch. All 161 runs carry the step 2-4 QC columns.

Step 6 (2026-12-13): 161 of 161 runs kept, 0 dropped, 0 duplicated run or experiment accessions; time-point distribution not available; responder for 161, PFS-360 responder for 159, no PFS/OS times, no diet data.

## Decisions rows

| date | decision | reason |
|---|---|---|
| 2026-12-13 | Step 5 harmonises to a shared vocabulary (treatment anti-PD-1 / anti-PD-1 + anti-CTLA-4 / other, with `treatment_detail` keeping anti-LAG-3 and investigational combinations apart; responder 1/0 as the source defines it; PFS/OS days + event; sex M/F; 1/0 flags); fields a source lacks stay empty and are listed in the report, never filled from a publication | one column set for UPMC-adjuvant, UPMC-advanced, PRIMM and later MD Anderson; the source's own labels are kept in `*_source_label` / `response_12m` / `response_24m` columns |
| 2026-12-13 | PRIMM `harmonised_metadata.tsv` and `baseline_sample.tsv` are mirrored to the Mac (public data) | PRIMM tables are public ENA data and are mirrored in full |
| 2026-12-13 | PRIMM `patient_id` is empty in step 5; step 6 sets `patient_id = sample_id` with `patient_id_assumed = 1` and keeps all 161 runs | the deposit has no patient identifier, time point or date, so the earliest-pre-treatment rule cannot be evaluated; the assumption is flagged, provisional, and to be replaced when a patient/time-point table is obtained |
| 2026-12-13 | Anti-CTLA-4 monotherapy (11 runs) is `other` in `treatment` / `anti-CTLA-4 monotherapy` in `treatment_detail` | consistent with the step-1 decision to set CTLA4_only aside in outcome models |

## METHODS paragraph (draft)

PRIMM metadata were harmonised from the table deposited with the sequences (step 5 [5]): 161 runs from PRIMM-NL (55), PRIMM-UK (53), Leeds (41) and Barcelona (12), with regimen recoded as anti-PD-1 (97), anti-PD-1 + anti-CTLA-4 (53) or other (11, anti-CTLA-4 monotherapy) and the responder flag taken from the depositors' `Study_Clin_Response` (91 responders, 70 non-responders; the PFS-at-360-days definition, available for 159, reclassifies 16 study responders as non-responders). The deposit carries no patient identifier, collection time point or date, survival times, age, sex, BMI, medication or dietary fields; these were left empty rather than filled from the publication. Because no patient or time-point field exists, the one-sample-per-patient step (step 6 [6]) kept all 161 runs under the explicit, provisional assumption that each run is one patient's baseline stool.
