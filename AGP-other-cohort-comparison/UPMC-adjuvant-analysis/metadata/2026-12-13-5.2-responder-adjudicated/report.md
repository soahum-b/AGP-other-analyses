# UPMC adjuvant step 5.2 - PI-adjudicated responder

Supersedes the `responder` column of step 5 for 208 samples / 67 patients; all other columns unchanged. Source: column `Response_RFS_24_Diwakar` of the master sheet `/ix1/ddavar/soahum_metagenome/Master_patient_metadata_DH_01.26.26.csv` (SHA-256 7d696621c7b1edea..., modified 2026-06-22 19:42), joined on patient_id = STUDYIDCODE; landmark label kept as `responder_landmark` (step 5, from `Response_24_months`).

## Adjudicated label (patients)

| responder | n |
|---|---|
| 1 (R) | 48 |
| 0 (NR) | 14 |
| unlabelled | 5 |

Raw values of `Response_RFS_24_Diwakar` (patients): `1` 48, `0` 14, `pending` 4, `N_A` 1.

Annotated values stripped to their leading digit: none. Non-missing values without a leading 0/1 (left empty): none.

## Landmark (step 5) x adjudicated (patients)

| landmark \ adjudicated | 1 | 0 | unlabelled |
|---|---|---|---|
| 1 | 31 | 4 | 0 |
| 0 | 0 | 9 | 0 |
| unlabelled | 17 | 1 | 5 |

## Flips (patients, counts only)

| change | n |
|---|---|
| landmark R -> adjudicated NR | 4 |
| landmark NR -> adjudicated R | 0 |
| landmark unlabelled -> adjudicated R | 17 |
| landmark unlabelled -> adjudicated NR | 1 |
| landmark R -> adjudicated unlabelled | 0 |
| landmark NR -> adjudicated unlabelled | 0 |

Landmark label: R 35, NR 9, unlabelled 23. Adjudicated: R 48, NR 14, unlabelled 5.

Previous round snapshot: /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-adjuvant-analysis/metadata/2026-12-13-5.2-responder-adjudicated/previous/2026-12-13T215837.

## Outputs
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-adjuvant-analysis/metadata/2026-12-13-5.2-responder-adjudicated/harmonised_metadata.tsv (patient-level; stays on the cluster)
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-adjuvant-analysis/metadata/2026-12-13-5.2-responder-adjudicated/variable_codebook.md, variable_codebook.csv
