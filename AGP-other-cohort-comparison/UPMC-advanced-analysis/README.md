# UPMC-advanced-analysis

UPMC advanced melanoma cohort (laboratory's own shotgun metagenomes; advanced disease; Pitts_cohort Adv_PD1_CTLA4_mel, Adv_PD1_mel, Adv_PD1_LAG3_mel).
Source data (read-only): FASTQ pairs in `/ix1/ddavar/Public_Data/UPF_Adv_Mel_Met_Fastqs/raw`
(454 pairs, longitudinal: several stool samples per patient); metadata in `/ix1/ddavar/soahum_metagenome/`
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
| `2026-12-13-5-harmonised-metadata` | one row per sequenced sample: identifiers, time point, stool/regimen dates and days from treatment start, sequencing batch, step 2-4 QC columns, clinical fields recoded to the shared vocabulary (treatment, responder, PFS/OS, age, sex, flags), FFQ/NOVA-4 fields; nothing excluded | `harmonised_metadata.tsv` (cluster only), `variable_codebook.md/.csv`, `report.md`, `commands.sh` |
| `2026-12-13-5.2-responder-adjudicated` | `responder` re-derived from the PI-adjudicated master-sheet column `Response_PFS_12_Diwakar` (leading digit 1/0; pending / N_A -> unlabelled); step-5 landmark label kept as `responder_landmark`; sheet read directly (path, SHA-256, mtime recorded); previous round snapshotted to `previous/<timestamp>/` on re-run; **supersedes step 5's `responder`** | `harmonised_metadata.tsv` (cluster only), `variable_codebook.md/.csv`, `report.md`, `commands.sh` |
| `2026-12-13-6-baseline-sample` | one sample per patient: representative run per stool (most read pairs), earliest stool per patient, `baseline_strict` flag = collected at or before the start of the primary regimen; window flags (<= 7/14/30/60/90 d) carried; reads the 5.2 table by default | `baseline_sample.tsv` (cluster only), `baseline_sample_ids.txt`, codebook, `report.md` |

Results so far: step 3 454/454 samples aligned (median 72.0% aligned (min 3.8%); median 3,240 OGUs per sample); step 4 GG2-assigned fraction of Woltka reads median 89.38%, min 61.68% per sample, 6,475 genus-level features.

Steps 5, 5.2 and 6 (2026-12-13) complete the cohort deliverables; the projection onto the AGP reference and the response analysis are in `../cohort-comparison/` (steps 1-4, 2026-12-14). After a new adjudication round: `RERUN_AFTER_ADJUDICATION.md` (this folder) / `../lib/rerun_after_adjudication.sh`.

Run order
```
cd /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-advanced-analysis/scp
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

Step 1 (2026-12-10): 454 (1,326.5 GB) FASTQ pairs, all mapped to a patient (0 unmapped MFIDs, 0 disagreements with `relabund_map.csv`, 0 patients missing from the master table);
140 patients (Adv_PD1_CTLA4_mel 65, Adv_PD1_mel 47, Adv_PD1_LAG3_mel 28), median 3 stool samples per patient (max 14); time point 1 present for 133 of 140.
Time points: Sample1# 133, Sample2# 106, Sample3# 80, Sample4# 48, Sample5# 32, Sample6# 23, Sample7# 11, Sample8# 8, Sample9# 6, Sample10# 5, Sample11# 2. FFQ with NOVA-4 share: 140 of 140 (pct_NOVA_4 median 15.9, mean 21.2, IQR 9.2-28.2, range 0-87). Response_12_months: Responder 86, Non_Responder 45, Censored 9; Response_24_months: Responder 66, Non_Responder 48, Censored 26;
progression events 58, deaths 33; PFS_days and Age_at_Rx_start for all patients; ADI_national_score and SDI_Score for 124 of 140;
PPI/H2RA use 54; antibiotics within 3 months before C1D1 11. Sex M 88, F 51, 'Female' 1; stage IV-C 45, IV-B 24, IV-D 24, IV-A 18, IV 17, III 5, IIID 3, IIIC 2; Rx_primary ipi/nivo 61 (+2 '3L ipi/nivo'), nivo/rela 24, pembrolizumab 18, nivolumab 14, nivolumab/CMP-001 7, dostarlimab 3.
Known inconsistencies left for the harmonisation step: free-text regimen labels, `Female` vs `F`, `irAE_dichot` value `1`, `Sample1#(repeat)` label.

Step 2 (2026-12-10, jobs 12471886 pilot + 12472312, 3-35 min per task): 454 of 454 samples. Host fraction (first 2 M pairs vs GRCh38) median 0.02%, p90 0.10%,
max 3.14%; 3 samples above the 1% flag (MF1472pGTSH14d20240603 3.14%, MF0536pGTSH10d20221212 1.08%, MF1349pGTSH10d20230615 1.03%). Read pairs: min 401,469
(MF0450P2pGTSH10d20221212), p10 9.4 M, median 20.2 M, p90 31.7 M, max 57.7 M; total 9.35e9; 5 samples below 1 M pairs. Sequencing batches (the `pGTSH<n>d<date>`
part of the file name, ignoring `P<n>`/`repeat` prefixes): pGTSH10d20221212 ~262 samples (245 plain + 14 `P1`-`P11` + 3 `repeat`), pGTSH18d20250919 58,
pGTSH14d20240603 56 (lowest depth, median 10.2 M), pGTSH10d20230615 42, pGTSH15d20221212 36 (27 + 9 `Repeat`) - batch 2022-2025 is a covariate for every downstream model;
the `P<n>`/`repeat` files need a decision in the baseline-selection step (same patient and time point sequenced more than once?).

Step 5 (2026-12-13): 454 samples, 140 patients, 435 distinct MFIDs (29 rows are re-sequencing of 10 stools: `P<n>`/`repeat`/`Repeat` tags; one stool, MF0450, has 12 runs). Treatment anti-PD-1 + anti-CTLA-4 66, anti-PD-1 37, other 37 (anti-PD-1 + anti-LAG-3 27, anti-PD-1 + investigational agent 8, anti-PD-L1 + investigational 1, investigational agent alone 1); treatment line 2L/3L/4L parsed for 7 patients. Responder per `Response_12_months` defined for 131 of 140 (Responder 86, Non_Responder 45; 9 Censored); PFS (58 events) and OS (33 deaths) for all 140; age (median 68.2), sex (M 88, F 52 after recoding one `Female`), stage, PPI/H2RA (54), antibiotics (11), irAE (100) for all 140; ADI/SDI for 124; FFQ for all 140 (NOVA-4 share median 15.9, IQR 9.2-28.2, range 0-87; >10% 99, >30% 33). Fields the source lacks: best response (RECIST), BMI. Stool collected at or before the start of the primary regimen: 16 of 454 samples (`Sample1#` median 40 d after start, range -51 to 1613). Batches: pGTSH10d20221212 262, pGTSH18d20250919 58, pGTSH14d20240603 56, pGTSH10d20230615 42, pGTSH15d20221212 36. Checks: all 454 samples carry step 2-4 QC columns; no unmapped regimen label; 2 patients have PFS_days > FollowUp_Time_days in the source; 1 patient labelled `Adv_PD1_LAG3_mel` has an ipi/nivo primary regimen (treatment follows `Rx_primary`); event flags agree with event dates.

Step 5.2 (2026-12-13): adjudicated label for 140 patients: R 86, NR 49, unlabelled 5 (raw `Response_PFS_12_Diwakar` values: `1` 86, `0` 48, `N_A` 3, `pending` 2, `0 (treat as PD-1 NR)` 1). Landmark (step 5, `Response_12_months`) label R 86 / NR 45 / unlabelled 9. Cross-tab landmark x adjudicated: landmark R -> adjudicated R 80 / NR 5 / unlabelled 1; landmark NR -> R 0 / NR 44 / unlabelled 1; landmark unlabelled -> R 6 / NR 0 / unlabelled 3. Flips: R->NR 5, NR->R 0, unlabelled->R 6, unlabelled->NR 0, R->unlabelled 1, NR->unlabelled 1. Annotated values stripped to the leading digit: `0 (treat as PD-1 NR)`.

Step 6 (2026-12-13, re-run on the 5.2 table): 19 runs collapsed as re-sequencing (10 stools), 435 stools, 140 patients. Earliest stool per patient median 46 d after treatment start (IQR 5-278, range -51 to 1613); it is time point 1 for 129 patients (`Sample2#` 8, `Sample3#` 2, `Sample4#` 1). Strict baseline (<= 0 d): 16 patients, 124 beyond; the 16 are all `Sample1#` (treatment other 9, anti-PD-1 + anti-CTLA-4 5, anti-PD-1 2; batches pGTSH10d20221212 8, pGTSH14d20240603 4, pGTSH18d20250919 3, pGTSH15d20221212 1), 15 with a responder label, 16 with PFS, OS and FFQ. Relaxed windows: <= 7 d 44 patients (42 with an adjudicated responder label), <= 14 d 49, <= 30 d 63, <= 60 d 80, <= 90 d 84, all 140 (135 with a responder label; 131 under the landmark label); FFQ is present for every patient in every window. Per the user decision of 2026-12-13 the cohort-comparison steps use all 140 patients (135 labelled) with the earliest stool, and the 16-patient strict set as a sensitivity row.

## Decisions

| date | decision | reason |
|---|---|---|
| 2026-12-10 | Register every FASTQ pair (all time points); baseline selection is its own later step | keeps the longitudinal data available; one-sample-per-patient is a decision, not a fact of the data |
| 2026-12-10 | No host-filtering step; host fraction is carried as a QC covariate | median 0.02%, 3 of 454 samples above 1% (max 3.14%); WoLr2 alignment is unaffected by the few human reads |
| 2026-12-10 | Sequencing batch (file-name suffix) is recorded and carried into the harmonised metadata | 5 batch dates 2022-2025; the 2024 batch is shallower (median 10.2 M pairs) |
| 2026-12-11 | Step-3 gather (Woltka) runs as a batch job via `main.py --write-gather-sbatch` | as in PRIMM: hours of streaming, not for the interactive node |
| 2026-12-11 | Step 3 memory 120 GB per task (was 100 GB) | pilot (5 samples, 50-78% aligned, 50-65 min each) reported MaxRSS at the 100 GB cap on most tasks |
| 2026-12-13 | Step 4 drops OGU genomes that are neither GG2 tree tips nor have a `wol2gg.tsv` proxy (about 12% of reads) rather than inventing labels | keeps the genus table on the same GG2 2024.09 vocabulary as the AGP reference; the dropped fraction is reported per sample in `sample_gg2_assignment.csv` |
| 2026-12-13 | Step 5 harmonises to a shared vocabulary (treatment anti-PD-1 / anti-PD-1 + anti-CTLA-4 / other, with `treatment_detail` keeping anti-LAG-3 and investigational combinations apart; responder 1/0 as the source defines it; PFS/OS days + event; sex M/F; 1/0 flags); fields a source lacks stay empty and are listed in the report, never filled from a publication | one column set for UPMC-adjuvant, UPMC-advanced, PRIMM and MD Anderson; the source's own labels are kept in `*_source_label` / `response_12m` / `response_24m` columns |
| 2026-12-13 | `harmonised_metadata.tsv` and `baseline_sample.tsv` (UPMC) are patient-level and stay on the cluster; only report, codebook (aggregate counts, identifier and date columns excluded), commands and the kept sample-id list are mirrored to the Mac | the Mac mirror is destined for GitHub; the step-1 metadata folder was likewise never mirrored |
| 2026-12-13 | Advanced responder flag in step 5 = `Response_12_months` (Censored -> empty); `Response_24_months` is carried alongside | 12-month response is populated for 131 of 140 patients and is the source's primary landmark definition for this cohort |
| 2026-12-13 | Anti-PD-1 + anti-LAG-3 (nivo/rela, 27 patients) and anti-PD-1 + investigational agents are coded `other` in `treatment` and kept apart in `treatment_detail` | the shared three-level vocabulary has no LAG-3 level; `treatment_detail` allows a separate stratum in the cohort models |
| 2026-12-13 | **Responder = PI-adjudicated `Response_PFS_12_Diwakar` (step 5.2), not the landmark `Response_12_months` of step 5; landmark kept as `responder_landmark` for a sensitivity analysis** | user decision: the landmark column leaves 9 of 140 sequenced patients as `Censored`; the adjudicated column labels 86 + 49 of 140 |
| 2026-12-13 | Annotated adjudication entries are reduced to their leading digit and listed in the report; `pending` / `N_A` -> unlabelled | keeps the rule mechanical and auditable; 1 such value in this cohort (`0 (treat as PD-1 NR)`) |
| 2026-12-13 | Step 5.2 reads the master sheet directly (`UPMC_MASTER_SHEET` override) and snapshots the previous table/report/codebook to `previous/<timestamp>/` before overwriting | a new adjudication round then needs only 5.2 -> 6 -> cohort-comparison 1-3 (see `RERUN_AFTER_ADJUDICATION.md`); every round stays on disk |
| 2026-12-13 | Re-sequenced stools (same MFID, `P<n>`/`Repeat` tags) are collapsed in step 6 to the run with the most read pairs; the other runs are listed in `alternate_runs` | one feature vector per stool; MF0450's 12 runs remain in the step-5 table for a technical-replicate check |
| 2026-12-13 | `Sample1#` is NOT treated as pre-treatment; `baseline_strict` = earliest stool at or before the start of the primary regimen (16 of 140; 44 within 7 d, 63 within 30 d). **User decision 2026-12-13: the response comparison uses all labelled patients with their earliest stool, no pre-treatment restriction; the strict set is a sensitivity row only** | time-point labels count stools from enrolment: `Sample1#` is a median 40 d after treatment start and EXIS/CMP patients were enrolled months to years into therapy; a 16-patient pre-treatment set supports no outcome model |
| 2026-12-13 | Step 6 reads the 5.2 table by default (`UPMC_HARMONISED=<path>` overrides); the input path and `responder_definition` are printed in its report; step 6 re-run in place | the cohort-comparison steps read `*-6-baseline-sample/baseline_sample.tsv`, so the adjudicated label propagates without changing them; sample selection is unaffected by the label |
