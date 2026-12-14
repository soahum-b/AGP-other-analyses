# PRIMM-analysis

PRIMM = the melanoma immune-checkpoint cohorts of Lee et al. 2022 (Nat Med, Segata lab; PRIMM-UK,
PRIMM-NL and collaborating sites), shotgun metagenomes. Source data (read-only):
`/ix1/ddavar/Public_Data/PRIMM/` - `PRIMM_cleaned_FASTQ/` (161 Trimmomatic-trimmed pairs,
`ERX…_ERR…_R1/R2.fastq.gz`, 550 GB), `PRIMM_Raw/` (the ENA downloads), `Segata_metadata.csv`
(161 rows; cohort, country, ICI regimen, CTLA4 use, response, PFS, PPI use, JAMS run fields).

Conventions are those of `AGP-analysis` (see `../README.md`): one decision per dated numbered step,
`main.py` run from inside its folder, outputs to `metadata/<same name>/`. `scp/lib` is a symlink to
`../../lib` (create once on the cluster: `ln -s ../../lib scp/lib`).

| step | decision / action | output |
|---|---|---|
| `2026-12-10-1-register-inputs` | inventory the 161 trimmed FASTQ pairs and join them to the metadata by ERR run accession; nothing excluded | `primm_samples.tsv`, `metadata/raw/` copy of the metadata with checksum, codebook, report |
| `2026-12-10-2-host-rate-qc` | measure the human-read fraction of every sample on its first 2 M read pairs (bowtie2 2.4.5 vs GRCh38) and count read pairs; nothing filtered, nothing excluded; array job | `sample_host_rate.csv`, `per_sample/*.bowtie2.log`, report |
| `2026-12-10-3-wol2-alignment` | bowtie2 2.4.5 `--very-sensitive` against WoLr2 (minimal gzipped SAM), then `woltka classify` -> genome (OGU) counts; 5-sample timing pass before the full array (16 CPU / 80 GB / 4 h per sample to start) | `alignments/*.sam.gz`, `ogu.biom`, `sample_alignment.csv`, report |
| `2026-12-10-4-greengenes2-genus` | OGU genomes that are GG2 2024.09 tips classified with `qiime greengenes2 taxonomy-from-table` (the AGP step-18 reference, checksum-verified); non-tip genomes relabelled to their WoL2 `wol2gg.tsv` proxy; genomes with neither dropped and counted; `qiime taxa collapse` level 6 -> `genus_gg2.biom` | `ogu_gg2labels.biom`, `taxonomy_gg2.tsv`, `genus_gg2.{biom,tsv}`, `sample_gg2_assignment.csv`, report |
| `2026-12-13-5-harmonised-metadata` | one row per run: identifiers, step 2-4 QC columns, the deposited clinical fields recoded to the shared vocabulary (treatment, responder); fields the deposit lacks left empty and listed, not filled from the publication | `harmonised_metadata.tsv`, `variable_codebook.md/.csv`, `report.md`, `commands.sh` |
| `2026-12-13-6-baseline-sample` | the shared baseline rule cannot be evaluated (no patient id, time point or date in the deposit); all 161 runs kept under the assumption one run = one patient's baseline (provisional, flagged `patient_id_assumed = 1`) | `baseline_sample.tsv`, `baseline_sample_ids.txt`, codebook, `report.md` |

Step 2 result (cluster, 2026-12-10, jobs 12469086 + 12469406): 161 of 161 samples; host rate 0.000% median, 0.030% max, none above 1% - the deposited reads are host-filtered. Read pairs per sample: min 4.1 M, p10 7.7 M, median 18.5 M, p90 42.7 M, max 100.3 M (3.74 billion pairs in total); a 25-fold depth range that must be normalised before any comparison.

Step 1 result (cluster, 2026-12-10): 161 of 161 metadata rows matched to FASTQ pairs (550.1 GB); 3 stray `slurm-*.out` logs in the folder ignored. Cohorts: PRIMM-NL 55, PRIMM-UK 53, Leeds 41, Barcelona 12 (UK 94, Netherlands 55, Spain 12). Regimen: PD1_only 97, PD1+CTLA4 53, CTLA4_only 11. Response: Responder 91 / Non_Responder 70 (study definition); 74 / 85 / 2 N_A by PFS at 360 d. `PFS_days`, `Progression_Event` and `H2RA_PPI_Use` are all `N_A` in this file - PRIMM currently supports response analyses only; the fuller clinical table of Lee et al. 2022 (supplement) should be obtained for time-to-event. CTLA4_only (n = 11) to be set aside in outcome models.

Run order
```
cd /ix1/ddavar/AGP/AGP-other-cohort-comparison/PRIMM-analysis/scp
(cd 2026-12-10-1-register-inputs && /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py)
P=/ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python
(cd 2026-12-10-2-host-rate-qc    && $P main.py --write-sbatch --pilot 5 && sbatch run.sbatch)   # then --write-sbatch for the rest; then $P main.py
(cd 2026-12-10-3-wol2-alignment  && $P main.py --write-sbatch --pilot 5 && sbatch run.sbatch)   # check sacct Elapsed/MaxRSS, adjust constants, then the rest; then $P main.py
Q=/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python
(cd 2026-12-10-4-greengenes2-genus && $Q main.py --write-sbatch && sbatch run.sbatch)   # QIIME 2 env; after step 3's main.py
(cd 2026-12-13-5-harmonised-metadata && $P main.py)
(cd 2026-12-13-6-baseline-sample && $P main.py)
```
Array steps (2 onward) follow one pattern: `main.py --write-sbatch [--pilot N]` writes `run.sbatch` over the samples that have no result yet;
`main.py --task I` is what each array task runs; `main.py` with no argument gathers the results and writes the report.

Step 3 array (job 12469427, 156 tasks + 5 pilot; all 161 COMPLETED; 10 concurrent, 16 CPU / 100 GB each; per-task 15 min - 2 h; MaxRSS up to 102.4 GB i.e. at the request): 161 `.sam.gz` in `alignments/`. Gather (job 12477877, 2 h 26 m): `woltka classify` -> `ogu.biom` with 14,788 of 15,953 WoLr2 genomes carrying reads; 5,303,480,734 read pairs assigned; bowtie2 alignment rate min 52.2%, p10 61.4%, median 70.9%, p90 79.2%, max 86.0%; OGUs per sample median 3,696 (p10-p90 2,642-5,700, range 2,320-7,115). Step 4 (job 12478353, 3 m 30 s, 19 GB): of the 14,788 genomes with reads, 11,791 are GG2 2024.09 tips (79.6% of assigned reads), 1,260 were relabelled to their `wol2gg.tsv` proxy (10.1%), 1,737 have neither and were dropped (10.3% of reads); per-sample GG2-assigned fraction median 90.4%, min 47.1%. Genus table: 6,385 level-6 features (6,178 named; unnamed `g__` 0.07% of reads). Top genera (% reads): Escherichia 7.9, Bifidobacterium 7.3, Bacteroides_H 6.6, Blautia_A 6.6, Collinsella 6.1, Gemmiger_A 5.1, Alistipes_A 3.3, Phocaeicola_A 3.0, Streptococcus 2.6, Prevotella 2.4.

Step 5 (2026-12-13): 161 runs; cohort PRIMM-NL 55, PRIMM-UK 53, PRIMM-Leeds 41, PRIMM-Barcelona 12 (UK 94, Netherlands 55, Spain 12). Treatment anti-PD-1 97, anti-PD-1 + anti-CTLA-4 53, other 11 (anti-CTLA-4 monotherapy, 10 of them Leeds). Responder (`Study_Clin_Response`) 91 / 70; `PFS_Response_at_360` Responder 74, Non_Responder 85, 2 empty - 16 study responders are PFS-360 non-responders, none the reverse. Empty in the deposit (not filled from Lee et al. 2022): patient id, time point, stool date, treatment start, setting, best response, PFS days/event, OS, age, sex, BMI, PPI/H2RA, antibiotics, FFQ, sequencing batch. All 161 runs carry the step 2-4 QC columns.

Step 6 (2026-12-13): 161 of 161 runs kept, 0 dropped, 0 duplicated run or experiment accessions; time-point distribution not available; responder for 161, PFS-360 responder for 159, no PFS/OS times, no diet data. PRIMM is unaffected by the UPMC adjudication rounds (its responder is the deposited `Study_Clin_Response`); in the cohort-comparison it enters with 161 labelled patients (91 R / 70 NR), no strict-baseline sensitivity row (undated).

## Decisions

| date | decision | reason |
|---|---|---|
| 2026-12-10 | Start from `PRIMM_cleaned_FASTQ` (trimmed), not `PRIMM_Raw`; host fraction is measured, not filtered (step 2) | trimming is done and documented by `PRIMM_trimmomatic.sh`; `final_cleaned.sh` only moved the paired trimmed files; `PRIMM_Bowtie.sh` (host alignment) has no output folder and would have written host BAMs, not host-free reads. A 2 M-pair test against GRCh38 (job 12463385, bowtie2 2.4.5): **0.00% overall alignment rate** (1 pair aligned once, 22 more than once), i.e. the deposited reads were host-filtered before submission to ENA. Step 2 therefore records the host rate per sample on a 2 M-pair subsample and writes no filtered FASTQ |
| 2026-12-11 | The step-3 gather (`woltka classify` over all alignments) runs as its own batch job via `main.py --write-gather-sbatch`, not on the interactive node | 161 multi-GB alignment files take hours to stream; the interactive node has 1 core / 8 GB |
| 2026-12-11 | Genomes with neither a GG2 tip nor a wol2gg proxy are dropped from the GG2 genus table (10.3% of PRIMM reads; per-sample loss up to 53%); the full WoLr2 OGU table (`ogu.biom`) remains the within-cohort feature table | the GG2 namespace is for cross-cohort comparison with the 16S AGP data; within-cohort analyses use the complete OGU table, so no information is lost there; the per-sample GG2 fraction is carried as a covariate |
| 2026-12-13 | Step 5 harmonises to a shared vocabulary (treatment anti-PD-1 / anti-PD-1 + anti-CTLA-4 / other, with `treatment_detail`; responder 1/0 as the source defines it; PFS/OS days + event; sex M/F; 1/0 flags); fields a source lacks stay empty and are listed in the report, never filled from a publication | one column set for UPMC-adjuvant, UPMC-advanced, PRIMM and MD Anderson; the source's own labels are kept in `*_source_label` / `response_12m` / `response_24m` columns |
| 2026-12-13 | PRIMM `harmonised_metadata.tsv` and `baseline_sample.tsv` are mirrored to the Mac (public data) | PRIMM tables are public ENA data and are mirrored in full |
| 2026-12-13 | PRIMM `patient_id` is empty in step 5; step 6 sets `patient_id = sample_id` with `patient_id_assumed = 1` and keeps all 161 runs | the deposit has no patient identifier, time point or date, so the earliest-pre-treatment rule cannot be evaluated; the assumption is flagged, provisional, and to be replaced when a patient/time-point table is obtained |
| 2026-12-13 | Anti-CTLA-4 monotherapy (11 runs) is `other` in `treatment` / `anti-CTLA-4 monotherapy` in `treatment_detail` | consistent with the step-1 decision to set CTLA4_only aside in outcome models |
| 2026-12-13 | Responder for the cohort comparison = `Study_Clin_Response` (91 R / 70 NR), all 161 runs, no pre-treatment restriction (user decision 2026-12-13 for all cohorts) | the deposit's primary response definition; the PFS-360 definition (74 / 85) is kept as `response_pfs360` for a sensitivity analysis |
