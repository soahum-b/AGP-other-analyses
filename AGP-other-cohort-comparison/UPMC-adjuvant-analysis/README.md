# UPMC-adjuvant-analysis

UPMC adjuvant melanoma cohort (laboratory's own shotgun metagenomes; adjuvant anti-PD-1, Pitts_cohort Adj_PD1_mel).
Source data (read-only): FASTQ pairs in `/ix1/ddavar/Public_Data/UPF_Adj_Mel_Met_Fastqs`
(208 pairs, longitudinal: several stool samples per patient); metadata in `/ix1/ddavar/soahum_metagenome/`
(`relabund_map.csv`, `UPF_map_05.06.26.csv`, `Master_patient_metadata_DH_01.26.26.csv`, `metadata_with_UPF_2group_1030.csv`);
existing MetaPhlAn 4.2.6 (mpa_vJan25) and HUMAnN 3 tables in `/ix1/ddavar/metaphlan/` and `/ix1/ddavar/humann3_AdvUPF_all/`.

Conventions as in `../README.md`; `scp/lib` is a symlink to `../../lib`. Steps 2-3 are the PRIMM scripts with the
cohort's sample table and job names; step 1 is shared with the other UPMC pipeline except for its COHORT block.

| step | decision / action | output |
|---|---|---|
| `2026-12-10-1-register-inputs` | FASTQ pairs -> MFID -> patient/time point/stool date -> patient metadata; FFQ flag; cohort-label check; nothing excluded | `upmc_samples.tsv`, raw metadata copies with checksums, codebook, report |
| `2026-12-10-2-host-rate-qc` | human-read fraction on the first 2 M pairs per sample + read-pair counts; decides whether a host-filtering step is needed | `sample_host_rate.csv`, report |
| `2026-12-10-3-wol2-alignment` | bowtie2 2.4.5 `--very-sensitive` vs WoLr2 -> Woltka OGU table; 5-sample pilot first (16 CPU / 100 GB / 6 h) | `alignments/`, `ogu.biom`, `sample_alignment.csv`, report |
| `2026-12-13-4-greengenes2-genus` | WoLr2 OGU -> Greengenes2 2024.09 labels (tree tips + `wol2gg.tsv` proxies; genomes without either dropped) -> genus table; same script as PRIMM step 4 | `ogu_gg2labels.biom`, `taxonomy_gg2.tsv`, `genus_gg2.biom/.tsv`, `sample_gg2_assignment.csv`, report |
| `2026-12-13-5-harmonised-metadata` | one row per sequenced sample: identifiers, time point, stool/regimen dates and days from treatment start, sequencing batch, step 2-4 QC columns, clinical fields recoded to the shared vocabulary (treatment, responder, PFS/OS, age, sex, flags), FFQ fields; nothing excluded | `harmonised_metadata.tsv` (cluster only), `variable_codebook.md/.csv`, `report.md`, `commands.sh` |
| `2026-12-13-5.2-responder-adjudicated` | `responder` re-derived from the PI-adjudicated master-sheet column `Response_RFS_24_Diwakar` (leading digit 1/0; pending / N_A -> unlabelled); step-5 landmark label kept as `responder_landmark`; sheet read directly (path, SHA-256, mtime recorded); previous round snapshotted to `previous/<timestamp>/` on re-run; **supersedes step 5's `responder`** | `harmonised_metadata.tsv` (cluster only), `variable_codebook.md/.csv`, `report.md`, `commands.sh` |
| `2026-12-13-6-baseline-sample` | one sample per patient: representative run per stool (most read pairs), earliest stool per patient, `baseline_strict` flag = collected at or before the start of the primary regimen; window flags (<= 7/14/30/60/90 d) carried; reads the 5.2 table by default | `baseline_sample.tsv` (cluster only), `baseline_sample_ids.txt`, codebook, `report.md` |

Results so far: step 3 208/208 samples aligned (median 73.4% aligned; median 3,002 OGUs per sample); step 4 GG2-assigned fraction of Woltka reads median 89.51%, min 60.55% per sample, 6,338 genus-level features.

Steps 5, 5.2 and 6 (2026-12-13) complete the cohort deliverables; the projection onto the AGP reference and the response analysis are in `../cohort-comparison/` (steps 1-4, 2026-12-14). After a new adjudication round: `RERUN_AFTER_ADJUDICATION.md` (this folder) / `../lib/rerun_after_adjudication.sh`.

Run order
```
cd /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-adjuvant-analysis/scp
P=/ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python
(cd 2026-12-10-1-register-inputs && $P main.py)
(cd 2026-12-10-2-host-rate-qc    && $P main.py --write-sbatch --pilot 5 && sbatch run.sbatch)
(cd 2026-12-10-3-wol2-alignment  && $P main.py --write-sbatch --pilot 5 && sbatch run.sbatch)
Q=/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python
(cd 2026-12-13-4-greengenes2-genus && $Q main.py --write-sbatch && sbatch run.sbatch)
(cd 2026-12-13-5-harmonised-metadata && $P main.py)
(cd 2026-12-13-5.2-responder-adjudicated && $P main.py)     # reads the master sheet directly (UPMC_MASTER_SHEET overrides)
(cd 2026-12-13-6-baseline-sample && $P main.py)             # reads the 5.2 table by default (UPMC_HARMONISED overrides)
```

## Results so far (numbers from `metadata/<step>/report.md`)

Step 1 (2026-12-10): 208 (606.4 GB) FASTQ pairs, all mapped to a patient (0 unmapped MFIDs, 0 disagreements with `relabund_map.csv`, 0 patients missing from the master table);
67 patients (Adj_PD1_mel 67), median 3 stool samples per patient (max 10); time point 1 present for 67 of 67.
Time points: Sample1# 67, Sample2# 50, Sample3# 29, Sample4# 21, Sample5# 16, Sample6# 11, Sample7# 6, Sample8# 3, Sample9# 1, Sample10# 1, Sample11# 1, Sample1#(repeat) 1. FFQ with NOVA-4 share: 0. Response_12_months: all N_A; Response_24_months: Responder 35, Non_Responder 9, Censored 23;
progression events 16, deaths 8; PFS_days and Age_at_Rx_start for all patients; ADI_national_score and SDI_Score for 61 of 67;
PPI/H2RA use 23; antibiotics within 3 months before C1D1 2. Sex M 42, F 25; stage IIIC 29, IIIB 17, IIIA 10, III 9, IIID 2; Rx_primary pembrolizumab 29 (+5 '(adj)', 1 /CMP-001, 1 /V940), nivolumab 27 (+4 '(adj)').
Known inconsistencies left for the harmonisation step: free-text regimen labels, `Female` vs `F`, `irAE_dichot` value `1`, `Sample1#(repeat)` label.

Step 2 (2026-12-10, jobs 12471881 pilot + 12472311, 11-35 min per task): 208 of 208 samples. Host fraction (first 2 M pairs vs GRCh38) median 0.02%, p90 0.09%,
max 6.47%; 2 samples above the 1% flag (MF0061pGTSH10d20221212 6.47%, MF1759pGTSH18d20250919 4.36%; next highest 0.95%). Read pairs: min 1,032,909 (MF1784pGTSH18d20250919),
p10 10.6 M, median 19.4 M, p90 32.3 M, max 67.6 M; total 4.31e9. The file-name suffix after the MFID is a sequencing batch: pGTSH10d20221212 (111 samples),
pGTSH18d20250919 (41), pGTSH15d20221212 (23), pGTSH14d20240603 (18), pGTSH10d20230615 (10), plus 4 `Repeat…` and 1 `P1…` files - batch spans 2022-2025 and
is a covariate for every downstream model.

Step 5 (2026-12-13): 208 samples, 67 patients, 205 distinct MFIDs (6 rows are re-sequencing of 3 stools: `P1`/`Repeat` tags). Treatment anti-PD-1 65, other 2 (pembrolizumab + CMP-001 or V940); responder per `Response_24_months` defined for 44 of 67 (Responder 35, Non_Responder 9; 23 Censored -> empty); recurrence-free survival (source `PFS_days`/`Prog_event`, 16 events) and OS (`FollowUp_Time_days`/`Death_event`, 8 deaths) for all 67; age (median 63.6), sex (M 42, F 25), stage, PPI/H2RA (23), antibiotics (2), irAE (36) for all 67; ADI/SDI for 61; no FFQ. Fields the source lacks: best response (RECIST), BMI, FFQ. Stool collected at or before the start of the primary regimen: 3 of 208 samples (`Sample1#` median 44 d after start, range -17 to 1393). Batches: pGTSH10d20221212 112, pGTSH18d20250919 41, pGTSH15d20221212 27, pGTSH14d20240603 18, pGTSH10d20230615 10. Checks: all 208 samples carry step 2-4 QC columns; no unmapped regimen label; PFS <= OS for all; event flags agree with event dates.

Step 5.2 (2026-12-13): adjudicated label for 67 patients: R 48, NR 14, unlabelled 5 (raw `Response_RFS_24_Diwakar` values: `1` 48, `0` 14, `pending` 4, `N_A` 1). Landmark (step 5, `Response_24_months`) label R 35 / NR 9 / unlabelled 23. Cross-tab landmark x adjudicated: landmark R -> adjudicated R 31 / NR 4 / unlabelled 0; landmark NR -> R 0 / NR 9 / unlabelled 0; landmark unlabelled -> R 17 / NR 1 / unlabelled 5. Flips: R->NR 4, NR->R 0, unlabelled->R 17, unlabelled->NR 1. Annotated values stripped to the leading digit: none.

Step 6 (2026-12-13, re-run on the 5.2 table): 3 runs collapsed as re-sequencing (3 stools), 205 stools, 67 patients. Earliest stool per patient median 44 d after treatment start (IQR 8-149, range -17 to 1393); it is time point 1 for 63 patients and `Sample2#` for 4. Strict baseline (<= 0 d): 3 patients, 64 beyond; all 3 are `Sample1#`, batch pGTSH10d20221212, anti-PD-1, with responder/RFS/OS data, no FFQ. Relaxed windows: <= 7 d 16 patients (16 with an adjudicated responder label), <= 14 d 21, <= 30 d 30, <= 60 d 39, <= 90 d 41, all 67 (62 with a responder label; 44 under the landmark label). Per the user decision of 2026-12-13 the cohort-comparison steps use all 67 patients (62 labelled) with the earliest stool, and the 3-patient strict set as a sensitivity row.

## Decisions

| date | decision | reason |
|---|---|---|
| 2026-12-10 | Register every FASTQ pair (all time points); baseline selection is its own later step | keeps the longitudinal data available; one-sample-per-patient is a decision, not a fact of the data |
| 2026-12-10 | No host-filtering step; host fraction is carried as a QC covariate | median 0.02%, only 2 of 208 samples above 1% (max 6.47%); WoLr2 alignment is unaffected by the few human reads |
| 2026-12-10 | Sequencing batch (file-name suffix) is recorded and carried into the harmonised metadata | 6 batch dates 2022-2025; 41 samples in the 2025 batch |
| 2026-12-11 | Step-3 gather (Woltka) runs as a batch job via `main.py --write-gather-sbatch` | as in PRIMM: hours of streaming, not for the interactive node |
| 2026-12-11 | Step 3 memory 120 GB per task (was 100 GB) | pilot (5 samples, 50-78% aligned, 50-65 min each) reported MaxRSS at the 100 GB cap on most tasks |
| 2026-12-13 | Step 4 drops OGU genomes that are neither GG2 tree tips nor have a `wol2gg.tsv` proxy (about 12% of reads) rather than inventing labels | keeps the genus table on the same GG2 2024.09 vocabulary as the AGP reference; the dropped fraction is reported per sample in `sample_gg2_assignment.csv` |
| 2026-12-13 | two SAMs with null bytes (MF0016pGTSH10d20221212, MF0059pGTSH10d20221212) moved to `alignments/corrupt-2026-12-13/` and re-aligned before the gather | the Woltka gather aborted on them; re-alignment restored 208/208 |
| 2026-12-13 | Step 5 harmonises to a shared vocabulary (treatment anti-PD-1 / anti-PD-1 + anti-CTLA-4 / other, with `treatment_detail` keeping anti-LAG-3 and investigational combinations apart; responder 1/0 as the source defines it; PFS/OS days + event; sex M/F; 1/0 flags); fields a source lacks stay empty and are listed in the report, never filled from a publication | one column set for UPMC-adjuvant, UPMC-advanced, PRIMM and MD Anderson; the source's own labels are kept in `*_source_label` / `response_12m` / `response_24m` columns |
| 2026-12-13 | `harmonised_metadata.tsv` and `baseline_sample.tsv` (UPMC) are patient-level and stay on the cluster; only report, codebook (aggregate counts, identifier and date columns excluded), commands and the kept sample-id list are mirrored to the Mac | the Mac mirror is destined for GitHub; the step-1 metadata folder was likewise never mirrored |
| 2026-12-13 | Adjuvant responder flag in step 5 = `Response_24_months` (Censored -> empty); the source's `Response_12_months` is N_A for every adjuvant patient; the PFS columns are labelled recurrence-free survival in `pfs_endpoint` | the only landmark definition the source gives for this cohort |
| 2026-12-13 | **Responder = PI-adjudicated `Response_RFS_24_Diwakar` (step 5.2), not the landmark `Response_24_months` of step 5; landmark kept as `responder_landmark` for a sensitivity analysis** | user decision: the landmark column leaves 23 of 67 sequenced patients as `Censored`; the adjudicated column labels 48 + 14 of 67 |
| 2026-12-13 | Annotated adjudication entries are reduced to their leading digit and listed in the report; `pending` / `N_A` -> unlabelled | keeps the rule mechanical and auditable; none in this cohort |
| 2026-12-13 | Step 5.2 reads the master sheet directly (`UPMC_MASTER_SHEET` override) and snapshots the previous table/report/codebook to `previous/<timestamp>/` before overwriting | a new adjudication round then needs only 5.2 -> 6 -> cohort-comparison 1-3 (see `RERUN_AFTER_ADJUDICATION.md`); every round stays on disk |
| 2026-12-13 | Re-sequenced stools (same MFID, `P<n>`/`Repeat` tags) are collapsed in step 6 to the run with the most read pairs; the other runs are listed in `alternate_runs` | one feature vector per stool; the alternates remain in the step-5 table for a technical-replicate check |
| 2026-12-13 | `Sample1#` is NOT treated as pre-treatment; `baseline_strict` = earliest stool at or before the start of the primary regimen (3 of 67). **User decision 2026-12-13: the response comparison uses all labelled patients with their earliest stool, no pre-treatment restriction; the strict set is a sensitivity row only** | time-point labels count stools from enrolment: `Sample1#` is a median 44 d after treatment start and EXIS/CMP patients were enrolled months to years into therapy; a 3-patient pre-treatment set supports no outcome model |
| 2026-12-13 | Step 6 reads the 5.2 table by default (`UPMC_HARMONISED=<path>` overrides); the input path and `responder_definition` are printed in its report; step 6 re-run in place | the cohort-comparison steps read `*-6-baseline-sample/baseline_sample.tsv`, so the adjudicated label propagates without changing them; sample selection is unaffected by the label |
