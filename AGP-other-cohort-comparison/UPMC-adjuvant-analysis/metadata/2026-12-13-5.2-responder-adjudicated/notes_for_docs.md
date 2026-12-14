# notes_for_docs - UPMC-adjuvant-analysis step 5.2 (PI-adjudicated responder) and step 6 re-run (2026-12-13)

Numbers from `metadata/2026-12-13-5.2-responder-adjudicated/report.md` [5.2] and `metadata/2026-12-13-6-baseline-sample/report.md` [6].

## README step row

| step | decision / action | output |
|---|---|---|
| `2026-12-13-5.2-responder-adjudicated` | `responder` re-derived from the PI-adjudicated master-sheet column `Response_RFS_24_Diwakar` (leading digit 1/0; pending / N_A -> unlabelled); step-5 landmark label kept as `responder_landmark`; sheet read directly (path, SHA-256, mtime recorded); previous round snapshotted to `previous/<timestamp>/` on re-run; supersedes step 5's `responder` | `harmonised_metadata.tsv` (cluster only), `variable_codebook.md/.csv`, `report.md`, `commands.sh` |

## README "Results so far"

Step 5.2 (2026-12-13): adjudicated label for 67 patients: R 48, NR 14, unlabelled 5 (raw `Response_RFS_24_Diwakar` values: `1` 48, `0` 14, `pending` 4, `N_A` 1). Landmark (step 5, `Response_24_months`) label R 35 / NR 9 / unlabelled 23. Cross-tab landmark x adjudicated: landmark R -> adjudicated R 31 / NR 4 / unlabelled 0; landmark NR -> R 0 / NR 9 / unlabelled 0; landmark unlabelled -> R 17 / NR 1 / unlabelled 5. Flips: R->NR 4, NR->R 0, unlabelled->R 17, unlabelled->NR 1, R->unlabelled 0, NR->unlabelled 0. Annotated values stripped to the leading digit: none. Step 6 re-run on the 5.2 table: kept/dropped unchanged (3 of 67 strict); patients with a responder label: 3 strict, 16 at <= 7 d, 62 of 67 overall (was 44 under the landmark label).

## Decisions rows

| date | decision | reason |
|---|---|---|
| 2026-12-13 | Responder = PI-adjudicated `Response_RFS_24_Diwakar` (step 5.2), not the landmark `Response_24_months` of step 5; landmark kept as `responder_landmark` for a sensitivity analysis | user decision: the landmark column leaves 23 of 67 sequenced patients as `Censored`; the adjudicated column labels 48 + 14 of 67 |
| 2026-12-13 | Annotated adjudication entries are reduced to their leading digit and listed in the report; `pending` / `N_A` -> unlabelled | keeps the rule mechanical and auditable; 0 such value(s) in this cohort (none) |
| 2026-12-13 | Step 5.2 reads the master sheet directly (`UPMC_MASTER_SHEET` override) and snapshots the previous table/report/codebook to `previous/<timestamp>/` before overwriting | a new adjudication round then needs only 5.2 -> 6 -> cohort-comparison 1-3 (see `RERUN_AFTER_ADJUDICATION.md`); every round stays on disk |
| 2026-12-13 | Step 6 reads the 5.2 table by default (`UPMC_HARMONISED=<path>` overrides, e.g. the step-5 table); the input path and `responder_definition` are printed in its report; step 6 re-run in place | the cohort-comparison steps read `*-6-baseline-sample/baseline_sample.tsv`, so the adjudicated label propagates without changing them; sample selection is unaffected by the label |

## METHODS paragraph (draft)

Response in the adjuvant cohort was the investigator-adjudicated recurrence-free status at 24 months after the start of adjuvant anti-PD-1 therapy (`Response_RFS_24_Diwakar`; step 5.2 [5.2]): 48 responders and 14 non-responders of 67 sequenced patients, 5 unlabelled (4 pending, 1 not available). The unadjudicated landmark column (`Response_24_months`) labels 35 / 9 with 23 censored; adjudication reclassified 4 responders as non-responders, labelled 18 previously censored patients (17 R, 1 NR) and moved no non-responder to responder. The landmark label is kept as `responder_landmark` for sensitivity analyses.
