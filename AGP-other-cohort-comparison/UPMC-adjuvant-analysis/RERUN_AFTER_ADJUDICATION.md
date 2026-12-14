# Re-running the response pipeline after a new adjudication round

Identical copies of this note live in `UPMC-adjuvant-analysis/`, `UPMC-advanced-analysis/` and `cohort-comparison/`
(cluster root `/ix1/ddavar/AGP/AGP-other-cohort-comparison/`, Mac mirror `~/Projects/AGP/AGP-other-cohort-comparison/`).
Written 2026-12-13 with UPMC steps 5.2 / 6 and cohort-comparison steps 1-3; numbers quoted are from those steps' `report.md`.

## 1. Where the adjudication lives

Master patient sheet (read-only source, one row per patient, key `STUDYIDCODE`):
`/ix1/ddavar/soahum_metagenome/Master_patient_metadata_DH_01.26.26.csv`

| cohort | adjudicated column (used as `responder`) | landmark column (kept as `responder_landmark`) |
|---|---|---|
| UPMC adjuvant (`Adj_PD1_mel`) | `Response_RFS_24_Diwakar` | `Response_24_months` |
| UPMC advanced (`Adv_PD1_mel`, `Adv_PD1_CTLA4_mel`, `Adv_PD1_LAG3_mel`) | `Response_PFS_12_Diwakar` | `Response_12_months` |

Accepted values of the adjudicated columns: `1` (responder), `0` (non-responder), `pending`, `N_A` (also `N/A`, blank).
Annotated values such as `0 (treat as PD-1 NR)` or `1 (death from irAE)` are reduced to their **leading digit**; every
annotated value found is listed in the step-5.2 report ("Annotated values stripped to their leading digit"). A non-missing
value without a leading 0/1 is left unlabelled and listed under "Non-missing values without a leading 0/1".
`pending` / `N_A` / blank -> unlabelled (empty `responder`); unlabelled patients are excluded from response models but
stay in every table.

Step 5.2 (`scp/2026-12-13-5.2-responder-adjudicated/main.py`, both UPMC projects) reads the sheet **directly** (path
overridable with `UPMC_MASTER_SHEET=<path>`) and joins on `patient_id = STUDYIDCODE`; it records the sheet's path, SHA-256
and modification time in its report. If the sheet is saved under a new file name, either pass `UPMC_MASTER_SHEET` or
update the default in both `main.py` files. If columns other than the adjudication changed (dates, PFS, irAE ...),
re-run step 1 (`2026-12-10-1-register-inputs`, update `FILES["master"]` if the name changed) and step 5
(`2026-12-13-5-harmonised-metadata`) of both UPMC projects first - seconds each, same python as below.

## 2. Manual command sequence (cluster, login node; batch jobs for the cohort-comparison steps)

```bash
BASE=/ix1/ddavar/AGP/AGP-other-cohort-comparison
P=/ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python        # pandas env for the UPMC metadata steps
# optional: export UPMC_MASTER_SHEET=/ix1/ddavar/soahum_metagenome/<new sheet>.csv

# UPMC step 5.2 - adjudicated responder (seconds each). Rewrites metadata/2026-12-13-5.2-responder-adjudicated/
#   {harmonised_metadata.tsv, report.md, variable_codebook.md, variable_codebook.csv, commands.sh}; the previous versions
#   are first copied to metadata/2026-12-13-5.2-responder-adjudicated/previous/<timestamp>/
(cd $BASE/UPMC-adjuvant-analysis/scp/2026-12-13-5.2-responder-adjudicated && $P main.py)
(cd $BASE/UPMC-advanced-analysis/scp/2026-12-13-5.2-responder-adjudicated && $P main.py)

# UPMC step 6 - baseline sample per patient (seconds each; reads the 5.2 table by default, UPMC_HARMONISED=<path> overrides).
#   Rewrites metadata/2026-12-13-6-baseline-sample/{baseline_sample.tsv, baseline_sample_ids.txt, report.md, variable_codebook.*, commands.sh}
(cd $BASE/UPMC-adjuvant-analysis/scp/2026-12-13-6-baseline-sample && $P main.py)
(cd $BASE/UPMC-advanced-analysis/scp/2026-12-13-6-baseline-sample && $P main.py)

# cohort-comparison steps 1 -> 2 -> 3 (sbatch; each run.sbatch sets its own env: qiime2-amplicon-2024.10 python with
#   MPLBACKEND=Agg, R 4.5.0 called from inside; --cluster=htc --partition=htc; mail to sba50@pitt.edu on END,FAIL).
#   sbatch --parsable prints "jobid;htc" on this multi-cluster site, hence the cut.
CC=$BASE/cohort-comparison/scp
J1=$(cd $CC/2026-12-14-1-assign-to-agp-reference  && sbatch --parsable run.sbatch | cut -d';' -f1)
J2=$(cd $CC/2026-12-14-2-response-by-microbiotype && sbatch --parsable --dependency=afterok:$J1 run.sbatch | cut -d';' -f1)
J3=$(cd $CC/2026-12-14-3-mmuphin-and-ml           && sbatch --parsable --dependency=afterok:$J2 run.sbatch | cut -d';' -f1)
echo "$J1 -> $J2 -> $J3"; squeue -M htc -u $USER
```

| step | job name | request | expected runtime (README / observed `sacct` Elapsed on 2026-12-14) | rewrites (in `cohort-comparison/metadata/<step>/`) |
|---|---|---|---|---|
| cc 1 `2026-12-14-1-assign-to-agp-reference` | `cc1-assign` | 4 CPU / 32 GB / 2 h limit | ~3 min / 0.5-1 min | `assignments_*.csv` (cluster only), `component_shares.csv`, `capture_fraction.csv`, `depth_sensitivity.csv`, `composition_vs_agp_chisq.csv`, `upf_pole_summary.csv`, `tumap_cohorts.csv`, `fig_tumap_cohorts.png`, `fig_component_shares.png`, `report.md`, codebook |
| cc 2 `2026-12-14-2-response-by-microbiotype` | `cc2-response` | 2 CPU / 8 GB / 1 h limit | < 1 min / 15-20 s | `or_per_cohort.csv`, `meta_random_effects.csv`, `pole_logistic.csv`, `pfs_cox.csv`, `fig_forest_*.png`, `report.md`, codebook |
| cc 3 `2026-12-14-3-mmuphin-and-ml` | `cc3-mmuphin-ml` | 8 CPU / 32 GB / 4 h limit | ~10 min / 2.5-5 min | `mmuphin/*.csv`, `loco_auc.csv`, `within_cohort_cv_auc.csv`, `rf_importance_top.csv`, `fig_pcoa_before_after.png`, `fig_discrete_structure.png`, `fig_loco_roc.png`, `report.md`, codebook |

Step 1 reads each cohort's `*-6-baseline-sample/baseline_sample.tsv` (columns `responder`, `responder_definition`,
`baseline_strict`); steps 2-3 read step 1's `assignments_all_cohorts.csv`. PRIMM is unaffected by the adjudication
(its `responder` is the deposited `Study_Clin_Response`).
`lib/rerun_after_adjudication.sh` (cluster only; `scp/lib` of every project points to `lib/`) runs the same chain;
`DRY_RUN=1` prints the commands without running them.

### What to check afterwards

1. `UPMC-<cohort>-analysis/metadata/2026-12-13-5.2-responder-adjudicated/report.md`: the sheet SHA-256 / modification time
   line; "## Adjudicated label" R / NR / unlabelled; "Raw values" (new value spellings appear here); the
   "Landmark (step 5) x adjudicated" cross-tab and the "Flips" table. Reference values 2026-12-13: adjuvant R 48 / NR 14 /
   unlabelled 5 (landmark 35 / 9 / 23; flips R->NR 4, unlabelled->R 17, unlabelled->NR 1); advanced R 86 / NR 49 /
   unlabelled 5 (landmark 86 / 45 / 9; flips R->NR 5, unlabelled->R 6, R->unlabelled 1, NR->unlabelled 1; one annotated
   value `0 (treat as PD-1 NR)`).
2. `.../2026-12-13-6-baseline-sample/report.md`: the "Input table" line names the 5.2 table and
   `responder_definition: Diwakar adjudicated RFS-24 / PFS-12`; "with responder" column of the window table (2026-12-13:
   adjuvant 3 strict / 16 at <= 7 d / 62 all; advanced 15 / 42 / 135).
3. `cohort-comparison/metadata/2026-12-14-2-response-by-microbiotype/report.md`: first line "Labelled patients ..." must
   show the new R / n per cohort; the "UPF groupings of interest" table (pooled OR, 95% CI, p, k, tau2, I2 per grouping)
   and `meta_random_effects.csv`; the per-component forest figures. Step-1 report first line ("Cohorts placed") and step-3
   report first paragraph ("Labelled patients for the classifier") should show the same totals.
4. The README "Sample set" paragraph and METHODS of `cohort-comparison` still quote the landmark counts
   (35/9/23, 86/45/9) and must be updated by the lead from the new reports.

## 3. Snapshots of earlier adjudication rounds

Each run of step 5.2 that finds an existing `harmonised_metadata.tsv` copies it together with `report.md`,
`variable_codebook.md` and `variable_codebook.csv` to `metadata/2026-12-13-5.2-responder-adjudicated/previous/<YYYY-MM-DDTHHMMSS>/`
before writing the new table, and names that folder in the new report ("Previous round snapshot"). Rounds can therefore
be diffed on the `sample_id`, `patient_id`, `responder` and `responder_adjudicated_source` columns (e.g. with pandas, joining
the two tables on `sample_id`). Step 6 and the cohort-comparison steps keep no snapshots; their previous reports are
in the Mac mirror's git history.

## 4. METHODS paragraph (manuscript-ready)

Treatment response in the UPMC cohorts was defined by the investigator-adjudicated landmark endpoints recorded in the
master patient sheet: recurrence-free status at 24 months after the start of adjuvant anti-PD-1 therapy
(`Response_RFS_24_Diwakar`) for the adjuvant cohort and progression-free status at 12 months after the start of
first-line therapy (`Response_PFS_12_Diwakar`) for the advanced cohort, coded 1 (responder) or 0 (non-responder);
annotated entries were reduced to their leading digit and entries marked pending or not available were left unlabelled
and excluded from response models while remaining in all descriptive tables. Among the sequenced patients this labelled
48 responders and 14 non-responders of 67 adjuvant patients (5 unlabelled) and 86 responders and 49 non-responders of
140 advanced patients (5 unlabelled). The unadjudicated landmark columns of the same sheet (`Response_24_months`,
`Response_12_months`; responder / non-responder / censored) label 35 / 9 (23 censored) and 86 / 45 (9 censored)
patients; relative to them, adjudication reclassified 4 adjuvant and 5 advanced responders as non-responders, assigned a
label to 18 adjuvant and 6 advanced previously censored patients, and moved no patient from non-responder to responder.
The unadjudicated landmark label is retained as `responder_landmark` and all response analyses are repeated with it as a
sensitivity analysis. PRIMM response is the depositors' clinical response (`Study_Clin_Response`) and is unaffected.
