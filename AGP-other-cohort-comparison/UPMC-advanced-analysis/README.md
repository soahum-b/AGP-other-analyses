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

Results so far: step 3 454/454 samples aligned (median 72.0% aligned (min 3.8%); median 3,240 OGUs per sample); step 4 GG2-assigned fraction of Woltka reads median 89.38%, min 61.68% per sample, 6,475 genus-level features.

Planned: 5 harmonised metadata + link MetaPhlAn/HUMAnN tables, 6 baseline sample per patient, 7 projection onto the AGP microbiotype reference
(decision: time point 1 = pre-treatment?), 7 harmonised metadata.

Run order
```
cd /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-advanced-analysis/scp
P=/ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python
(cd 2026-12-10-1-register-inputs && $P main.py)
(cd 2026-12-10-2-host-rate-qc    && $P main.py --write-sbatch --pilot 5 && sbatch run.sbatch)
(cd 2026-12-10-3-wol2-alignment  && $P main.py --write-sbatch --pilot 5 && sbatch run.sbatch)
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

## Decisions

| date | decision | reason |
|---|---|---|
| 2026-12-10 | Register every FASTQ pair (all time points); baseline selection is its own later step | keeps the longitudinal data available; one-sample-per-patient is a decision, not a fact of the data |
| 2026-12-10 | No host-filtering step; host fraction is carried as a QC covariate | median 0.02%, 3 of 454 samples above 1% (max 3.14%); WoLr2 alignment is unaffected by the few human reads |
| 2026-12-10 | Sequencing batch (file-name suffix) is recorded and carried into the harmonised metadata | 5 batch dates 2022-2025; the 2024 batch is shallower (median 10.2 M pairs) |
| 2026-12-11 | Step-3 gather (Woltka) runs as a batch job via `main.py --write-gather-sbatch` | as in PRIMM: hours of streaming, not for the interactive node |
| 2026-12-11 | Step 3 memory 120 GB per task (was 100 GB) | pilot (5 samples, 50-78% aligned, 50-65 min each) reported MaxRSS at the 100 GB cap on most tasks |
| 2026-12-13 | Step 4 drops OGU genomes that are neither GG2 tree tips nor have a `wol2gg.tsv` proxy (about 12% of reads) rather than inventing labels | keeps the genus table on the same GG2 2024.09 vocabulary as the AGP reference; the dropped fraction is reported per sample in `sample_gg2_assignment.csv` |
