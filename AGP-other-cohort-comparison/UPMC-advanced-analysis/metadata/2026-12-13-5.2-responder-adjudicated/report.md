# UPMC advanced step 5.2 - PI-adjudicated responder

Supersedes the `responder` column of step 5 for 454 samples / 140 patients; all other columns unchanged. Source: column `Response_PFS_12_Diwakar` of the master sheet `/ix1/ddavar/soahum_metagenome/Master_patient_metadata_DH_01.26.26.csv` (SHA-256 7d696621c7b1edea..., modified 2026-06-22 19:42), joined on patient_id = STUDYIDCODE; landmark label kept as `responder_landmark` (step 5, from `Response_12_months`).

## Adjudicated label (patients)

| responder | n |
|---|---|
| 1 (R) | 86 |
| 0 (NR) | 49 |
| unlabelled | 5 |

Raw values of `Response_PFS_12_Diwakar` (patients): `1` 86, `0` 48, `N_A` 3, `pending` 2, `0 (treat as PD-1 NR)` 1.

Annotated values stripped to their leading digit: `0 (treat as PD-1 NR)`. Non-missing values without a leading 0/1 (left empty): none.

## Landmark (step 5) x adjudicated (patients)

| landmark \ adjudicated | 1 | 0 | unlabelled |
|---|---|---|---|
| 1 | 80 | 5 | 1 |
| 0 | 0 | 44 | 1 |
| unlabelled | 6 | 0 | 3 |

## Flips (patients, counts only)

| change | n |
|---|---|
| landmark R -> adjudicated NR | 5 |
| landmark NR -> adjudicated R | 0 |
| landmark unlabelled -> adjudicated R | 6 |
| landmark unlabelled -> adjudicated NR | 0 |
| landmark R -> adjudicated unlabelled | 1 |
| landmark NR -> adjudicated unlabelled | 1 |

Landmark label: R 86, NR 45, unlabelled 9. Adjudicated: R 86, NR 49, unlabelled 5.

Previous round snapshot: /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-advanced-analysis/metadata/2026-12-13-5.2-responder-adjudicated/previous/2026-12-13T215837.

## Outputs
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-advanced-analysis/metadata/2026-12-13-5.2-responder-adjudicated/harmonised_metadata.tsv (patient-level; stays on the cluster)
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-advanced-analysis/metadata/2026-12-13-5.2-responder-adjudicated/variable_codebook.md, variable_codebook.csv
