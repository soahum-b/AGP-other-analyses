# Step 35 - participant flow (CONSORT-style)

Every number is copied from a step report (participant_flow.csv, column `source_report`); nothing is recomputed. Exclusion boxes give the reason and n removed as the report states them.

## AGP primary cohort

| step | stage | samples | participants | excluded | reason | FFQ / UPF note |
|---|---|---|---|---|---|---|
| 1 | Registered kits in the Qiita export (study 10317) | 42,464 | 30,811 |  |  |  |
| 2 | Sequenced samples | 36,586 |  | 5,878 | no sequencing preparation |  |
| 3 | Human samples with a participant ID | 31,816 | 24,436 | 4,770 | not a human sample 4,756 (misc environment 4,717; air 39); no host_subject_id 14 |  |
| 4 | Stool samples | 27,205 | 23,772 | 4,611 | other body sites (mouth 2,269; skin, nares, vaginal, other 2,342) |  |
| 5 | Healthy subset: BMI 18.5-30, no IBD, no diabetes, no antibiotics in the past year | 12,100 | 10,651 | 15,105 | BMI outside 18.5-30 or blank 6,696; IBD 2,085; diabetes 541; antibiotics in the past year 5,783 (rules applied in this order) |  |
| 7 | >= 1,250 reads in the Deblur feature table | 11,035 | 9,721 | 1,065 | not in the Deblur feature table 957; fewer than 1,250 reads 108 | FFQ linked (step 8.2): 2,935 samples, 2,664 participants (V4 1,730 / V5 711 / mexico-V5 188 / 2019 tables only 306) |
| 9 | One sample per participant (FFQ-linked sample preferred, then most reads) | 9,721 | 9,721 | 1,314 | repeat samples of the same participant (kept sample has more reads 1,221; kept sample has FFQ 93) | with FFQ: 2,664 |
| 11 | Adults 18-100 years | 9,313 | 9,313 | 408 | age blank 178; below 18 (incl. 15 negative values) 229; above 100 1 | with FFQ: 2,619; UPF scored (step 14.3, Nov2022 intake): 2,497 (V4 1,625 / V5 687 / mexico-V5 185); FFQ without Nov2022 intake 122 |
| 17 | Analysis cohort: >= 1,250 reads after bloom removal | 9,127 | 9,127 | 186 | fewer than 1,250 non-bloom reads (median 92.9% bloom reads) | with FFQ: 2,576; HEI-2010 total 2,576; UPF % energy 2,455 (V4 1,583 / V5 687 / mexico-V5 185); HEI and UPF 2,455 (step 24.3) |

## Sensitivity branch `noabx`

| step | stage | samples | participants | excluded | reason | FFQ / UPF note |
|---|---|---|---|---|---|---|
| 4 | Stool samples (shared with primary) | 27,205 | 23,772 |  |  |  |
| 5 | No antibiotics in the past year (BMI / IBD / diabetes rules dropped) | 17,437 | 15,182 | 9,768 | antibiotics in the past year or blank (blank 987) |  |
| 7 | >= 1,250 reads in the Deblur feature table | 15,828 | 13,769 | 1,609 | not in the Deblur feature table 1,435; fewer than 1,250 reads 174 | FFQ linked (8.2): 4,278 samples, 3,679 participants |
| 9 | One sample per participant | 13,769 | 13,769 | 2,059 | repeat samples of the same participant (more reads 1,911; kept sample has FFQ 148) | with FFQ: 3,679 |
| 11 | Adults 18-100 years | 12,520 | 12,520 | 1,249 | age blank 331; below 18 (incl. 22 negative) 916; above 100 2 | with FFQ: 3,554; UPF scored (14.3): 3,407 (V4 2,132 / V5 978 / mexico-V5 297); FFQ without Nov2022 intake 147 |
| 17 | Branch cohort: >= 1,250 reads after bloom removal | 12,238 | 12,238 | 282 | fewer than 1,250 non-bloom reads | with FFQ: 3,484; UPF % energy 3,340 (V4 2,066 / V5 977 / mexico-V5 297) (24.3) |

## Sensitivity branch `noabx-all`

| step | stage | samples | participants | excluded | reason | FFQ / UPF note |
|---|---|---|---|---|---|---|
| 4 | Stool samples (shared with primary) | 27,205 | 23,772 |  |  |  |
| 5 | No antibiotics in the past year (BMI / IBD / diabetes rules dropped) | 17,437 | 15,182 | 9,768 | antibiotics in the past year or blank (blank 987) |  |
| 7 | >= 1,250 reads in the Deblur feature table | 15,828 | 13,769 | 1,609 | not in the Deblur feature table 1,435; fewer than 1,250 reads 174 | FFQ linked (8.2): 4,278 samples, 3,679 participants |
| 9 | Every sample kept (one-per-participant rule disabled; 851 participants with repeats) | 15,828 | 13,769 | 0 | rule disabled in this branch | with FFQ: 4,278 samples |
| 11 | Every age kept (age rule disabled) | 15,828 | 13,769 | 0 | rule disabled in this branch (would drop 375 blank, 987 < 18, 3 > 100) | with FFQ: 4,278; UPF scored (14.3): 3,644 (V4 2,321 / V5 1,023 / mexico-V5 300); FFQ without Nov2022 intake 634 |
| 17 | Branch cohort: >= 1,250 reads after bloom removal | 15,478 | 13,470 | 350 | fewer than 1,250 non-bloom reads (350 samples of 346 participants) | with FFQ: 4,198; UPF % energy 3,570 (V4 2,248 / V5 1,022 / mexico-V5 300) (24.3) |

## Melanoma immunotherapy cohorts

| cohort | Sequenced samples / runs | Distinct stools | One stool per patient (earliest) | Responder-labelled | Placed on the AGP reference | responder split | pre-treatment note |
|---|---|---|---|---|---|---|---|
| UPMC adjuvant | 208 | 205 | 67 | 62 | 67 | 48 R / 14 NR (PI-adjudicated RFS-24) | strict pre-treatment stool: 3 patients (sensitivity only) |
| UPMC advanced | 454 | 435 | 140 | 135 | 140 | 86 R / 49 NR (PI-adjudicated PFS-12) | strict pre-treatment stool: 16 patients (15 labelled; sensitivity only) |
| PRIMM | 161 | 161 | 161 | 161 | 161 | 91 R / 70 NR (Study_Clin_Response) | pre-treatment status not assessable (no dates in the deposit) |
| MD Anderson 16S | 481 | 481 | 481 | 293 | 481 | 193 R / 100 NR (PRJNA770295 attributes) | pre-treatment status not assessable (no dates in the deposit) |
| MD Anderson WGS | 192 | 192 | 192 | 167 | 192 | 106 R / 61 NR (PRJNA770295 attributes) | pre-treatment status not assessable (no dates in the deposit) |

Between-stage notes (patient cohorts):

- UPMC adjuvant: Sequenced samples / runs -> Distinct stools: 3 runs collapsed (re-sequencing of the same stool); Distinct stools -> One stool per patient (earliest): 138 later stools of the same patients; One stool per patient (earliest) -> Responder-labelled: 5 unlabelled (adjudicated label pending / N_A); Responder-labelled -> Placed on the AGP reference: all 67 placed; response tests use the 62 labelled
- UPMC advanced: Sequenced samples / runs -> Distinct stools: 19 runs collapsed (10 stools sequenced more than once); Distinct stools -> One stool per patient (earliest): 295 later stools of the same patients; One stool per patient (earliest) -> Responder-labelled: 5 unlabelled (N_A 3, pending 2); Responder-labelled -> Placed on the AGP reference: all 140 placed; response tests use the 135 labelled
- PRIMM: Sequenced samples / runs -> Distinct stools: deposit has no patient ID / dates: one run = one stool; Distinct stools -> One stool per patient (earliest): assumed one patient per run (provisional); One stool per patient (earliest) -> Responder-labelled: none unlabelled; Responder-labelled -> Placed on the AGP reference: all 161 placed
- MD Anderson 16S: Sequenced samples / runs -> Distinct stools: one deposited stool per patient (43 PRJEB22894 + 438 PRJNA770295); Distinct stools -> One stool per patient (earliest): no dates: deposited stool = baseline by construction; One stool per patient (earliest) -> Responder-labelled: 188 unlabelled (145 untreated PRJNA770295 patients; 43 2018 patients without attributes); Responder-labelled -> Placed on the AGP reference: all 481 placed; response tests use the 293 labelled
- MD Anderson WGS: Sequenced samples / runs -> Distinct stools: one deposited stool per patient (25 PRJEB22893 + 167 PRJNA770295); Distinct stools -> One stool per patient (earliest): no dates: deposited stool = baseline by construction; One stool per patient (earliest) -> Responder-labelled: 25 unlabelled (2018 PRJEB22893 patients without attributes); Responder-labelled -> Placed on the AGP reference: all 192 placed; response tests use the 167 labelled

Placement = cohort-comparison step 1 (`Cohorts placed: UPMC-adjuvant (67 patients), UPMC-advanced (140 patients), PRIMM (161 patients), MDAnderson-16S (481 patients), MDAnderson-WGS (192 patients)`); the responder-labelled counts and R / NR splits are those of cohort-comparison step 2 (`Labelled patients (one earliest stool each)`), which match the cohort step-5.2 / step-5 / step-6 reports. USER DECISION 2026-12-13: comparisons use all labelled patients (earliest stool, no pre-treatment restriction); the strict pre-treatment set (UPMC adjuvant 3, UPMC advanced 16) is a sensitivity row only.

## Sources

.../2026-12-13-5-harmonised-metadata/report.md
.../2026-12-13-5.2-responder-adjudicated/report.md
.../2026-12-13-6-baseline-sample/report.md
.../2026-12-14-2-response-by-microbiotype/report.md
AGP-analysis/metadata/2026-12-08-1-clean-meta-data/import_report.md
AGP-analysis/metadata/2026-12-08-2-remove-non-sequenced-samples/report.md
AGP-analysis/metadata/2026-12-09-11-adult-participants/report.md
AGP-analysis/metadata/2026-12-09-17-min-depth-after-blooms/report.md
AGP-analysis/metadata/2026-12-09-3-human-only-sample/report.md
AGP-analysis/metadata/2026-12-09-4-human-stool-samples/report.md
AGP-analysis/metadata/2026-12-09-5-healthy-subset/report.md
AGP-analysis/metadata/2026-12-09-7-min-read-depth/report.md
AGP-analysis/metadata/2026-12-09-9-one-sample-per-participant/report.md
AGP-analysis/metadata/2026-12-13-14.3-nova-reviewed-key/report.md
AGP-analysis/metadata/2026-12-13-24.3-link-hei-upf-reviewed/report.md
AGP-analysis/metadata/2026-12-13-8.2-link-vioscreen-all-protocols/report.md
AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-11-adult-participants/report.md
AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-17-min-depth-after-blooms/report.md
AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-5-healthy-subset/report.md
AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-7-min-read-depth/report.md
AGP-analysis/sensitivity/noabx-all/metadata/2026-12-09-9-one-sample-per-participant/report.md
AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-14.3-nova-reviewed-key/report.md
AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-24.3-link-hei-upf-reviewed/report.md
AGP-analysis/sensitivity/noabx-all/metadata/2026-12-13-8.2-link-vioscreen-all-protocols/report.md
AGP-analysis/sensitivity/noabx/metadata/2026-12-09-11-adult-participants/report.md
AGP-analysis/sensitivity/noabx/metadata/2026-12-09-17-min-depth-after-blooms/report.md
AGP-analysis/sensitivity/noabx/metadata/2026-12-09-5-healthy-subset/report.md
AGP-analysis/sensitivity/noabx/metadata/2026-12-09-7-min-read-depth/report.md
AGP-analysis/sensitivity/noabx/metadata/2026-12-09-9-one-sample-per-participant/report.md
AGP-analysis/sensitivity/noabx/metadata/2026-12-13-14.3-nova-reviewed-key/report.md
AGP-analysis/sensitivity/noabx/metadata/2026-12-13-24.3-link-hei-upf-reviewed/report.md
AGP-analysis/sensitivity/noabx/metadata/2026-12-13-8.2-link-vioscreen-all-protocols/report.md
AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-5-harmonised-metadata/report.md
AGP-other-cohort-comparison/PRIMM-analysis/metadata/2026-12-10-1-register-inputs/report.md
AGP-other-cohort-comparison/UPMC-adjuvant-analysis/metadata/2026-12-10-1-register-inputs/report.md
AGP-other-cohort-comparison/UPMC-advanced-analysis/metadata/2026-12-10-1-register-inputs/report.md
AGP-other-cohort-comparison/cohort-comparison/metadata/2026-12-14-1-assign-to-agp-reference/report.md

## Figures and tables

- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-35-participant-flow/participant_flow.csv
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-35-participant-flow/participant_flow_agp_primary.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-35-participant-flow/participant_flow_agp_branches.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-35-participant-flow/participant_flow_patient_cohorts.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-35-participant-flow/participant_flow_combined.png
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-35-participant-flow/panels/README.md
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-35-participant-flow/variable_codebook.md
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-14-35-participant-flow/commands.sh
