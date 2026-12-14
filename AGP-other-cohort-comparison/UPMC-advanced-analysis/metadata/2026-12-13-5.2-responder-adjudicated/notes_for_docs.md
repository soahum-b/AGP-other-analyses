# notes_for_docs - UPMC-advanced-analysis step 5.2 (PI-adjudicated responder) and step 6 re-run (2026-12-13)

Numbers from `metadata/2026-12-13-5.2-responder-adjudicated/report.md` [5.2] and `metadata/2026-12-13-6-baseline-sample/report.md` [6].

## README step row

| step | decision / action | output |
|---|---|---|
| `2026-12-13-5.2-responder-adjudicated` | `responder` re-derived from the PI-adjudicated master-sheet column `Response_PFS_12_Diwakar` (leading digit 1/0; pending / N_A -> unlabelled); step-5 landmark label kept as `responder_landmark`; sheet read directly (path, SHA-256, mtime recorded); previous round snapshotted to `previous/<timestamp>/` on re-run; supersedes step 5's `responder` | `harmonised_metadata.tsv` (cluster only), `variable_codebook.md/.csv`, `report.md`, `commands.sh` |

## README "Results so far"

Step 5.2 (2026-12-13): adjudicated label for 140 patients: R 86, NR 49, unlabelled 5 (raw `Response_PFS_12_Diwakar` values: `1` 86, `0` 48, `N_A` 3, `pending` 2, `0 (treat as PD-1 NR)` 1). Landmark (step 5, `Response_12_months`) label R 86 / NR 45 / unlabelled 9. Cross-tab landmark x adjudicated: landmark R -> adjudicated R 80 / NR 5 / unlabelled 1; landmark NR -> R 0 / NR 44 / unlabelled 1; landmark unlabelled -> R 6 / NR 0 / unlabelled 3. Flips: R->NR 5, NR->R 0, unlabelled->R 6, unlabelled->NR 0, R->unlabelled 1, NR->unlabelled 1. Annotated values stripped to the leading digit: `0 (treat as PD-1 NR)`. Step 6 re-run on the 5.2 table: kept/dropped unchanged (16 of 140 strict); patients with a responder label: 15 strict, 42 at <= 7 d, 135 of 140 overall (was 131 under the landmark label).

## Decisions rows

| date | decision | reason |
|---|---|---|
| 2026-12-13 | Responder = PI-adjudicated `Response_PFS_12_Diwakar` (step 5.2), not the landmark `Response_12_months` of step 5; landmark kept as `responder_landmark` for a sensitivity analysis | user decision: the landmark column leaves 9 of 140 sequenced patients as `Censored`; the adjudicated column labels 86 + 49 of 140 |
| 2026-12-13 | Annotated adjudication entries are reduced to their leading digit and listed in the report; `pending` / `N_A` -> unlabelled | keeps the rule mechanical and auditable; 1 such value(s) in this cohort (`0 (treat as PD-1 NR)`) |
| 2026-12-13 | Step 5.2 reads the master sheet directly (`UPMC_MASTER_SHEET` override) and snapshots the previous table/report/codebook to `previous/<timestamp>/` before overwriting | a new adjudication round then needs only 5.2 -> 6 -> cohort-comparison 1-3 (see `RERUN_AFTER_ADJUDICATION.md`); every round stays on disk |
| 2026-12-13 | Step 6 reads the 5.2 table by default (`UPMC_HARMONISED=<path>` overrides, e.g. the step-5 table); the input path and `responder_definition` are printed in its report; step 6 re-run in place | the cohort-comparison steps read `*-6-baseline-sample/baseline_sample.tsv`, so the adjudicated label propagates without changing them; sample selection is unaffected by the label |

## METHODS paragraph (draft)

Response in the advanced cohort was the investigator-adjudicated progression-free status at 12 months after the start of therapy (`Response_PFS_12_Diwakar`; step 5.2 [5.2]): 86 responders and 49 non-responders of 140 sequenced patients, 5 unlabelled (3 not available, 2 pending); one annotated entry (`0 (treat as PD-1 NR)`) was coded by its leading digit. The unadjudicated landmark column (`Response_12_months`) labels 86 / 45 with 9 censored; adjudication reclassified 5 responders as non-responders, labelled 6 previously censored patients as responders, left 1 landmark responder and 1 landmark non-responder unlabelled, and moved no non-responder to responder. The landmark label is kept as `responder_landmark` for sensitivity analyses.
