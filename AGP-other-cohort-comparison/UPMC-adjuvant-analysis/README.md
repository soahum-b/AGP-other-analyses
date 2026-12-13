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

Results so far: step 3 208/208 samples aligned (median 73.4% aligned; median 3,002 OGUs per sample); step 4 GG2-assigned fraction of Woltka reads median 89.51%, min 60.55% per sample, 6,338 genus-level features.

Planned: 5 harmonised metadata + link MetaPhlAn/HUMAnN tables, 6 baseline sample per patient, 7 projection onto the AGP microbiotype reference
(decision: time point 1 = pre-treatment?), 7 harmonised metadata.

Run order
```
cd /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-adjuvant-analysis/scp
P=/ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python
(cd 2026-12-10-1-register-inputs && $P main.py)
(cd 2026-12-10-2-host-rate-qc    && $P main.py --write-sbatch --pilot 5 && sbatch run.sbatch)
(cd 2026-12-10-3-wol2-alignment  && $P main.py --write-sbatch --pilot 5 && sbatch run.sbatch)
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
