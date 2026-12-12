# UPMC advanced melanoma cohort - methods and results (draft, updated after each step)

Every number below is copied from the `report.md` of the step named in parentheses; nothing is computed in this document.

## Methods

### Cohort and samples (step 1, `2026-12-10-1-register-inputs`)
Stool shotgun metagenomes were sequenced in-house (paired-end FASTQ, files named `<MFID>pGTSH10d<date>_Microbiota_reads_R{1,2}.fastq.gz`).
Each file's MFID (`MF####`) was mapped to the patient study code, collection time point and stool date with the laboratory's sample map
(`UPF_map_05.06.26.csv`) and cross-checked against `relabund_map.csv`; patient-level variables (regimen, stage, progression and death
events, response at 12 and 24 months, PFS, immune-related adverse events, PPI/H2RA and antibiotic exposure, Area Deprivation Index (ADI,
national percentile) and Social Deprivation Index (SDI), age at treatment start) come from `Master_patient_metadata_DH_01.26.26.csv`.
Dietary data (total/soluble/insoluble fibre, energy, and the NOVA group 4 share) come from `metadata_with_UPF_2group_1030.csv`; a patient
counts as having an FFQ only when the NOVA-4 share is recorded. All time points are registered; selection of one baseline sample per
patient is a separate, later step. Source files were copied with SHA-256 checksums.

### Human-read fraction (step 2, `2026-12-10-2-host-rate-qc`)
The first 2 million read pairs of each sample are aligned to GRCh38 with bowtie2 2.4.5 to estimate the human-read fraction; read pairs are
counted for the whole file. No host-filtering step was added (see Results); the host fraction is kept as a per-sample QC covariate.

### Genome-resolved profiling (step 3, `2026-12-10-3-wol2-alignment`) - pending
Reads are aligned with bowtie2 2.4.5 `--very-sensitive` against the Web of Life 2 (WoLr2, 15,953 genomes) index and summarised to operational
genomic units with Woltka 0.1.7, as in the PRIMM pipeline; OGUs are then mapped to Greengenes2 2024.09 (step 4) to share a namespace with the
16S-based American Gut Project cohort.

## Results

### Registered cohort (step 1)
454 (1,326.5 GB) FASTQ pairs from 140 patients (Adv_PD1_CTLA4_mel 65, Adv_PD1_mel 47, Adv_PD1_LAG3_mel 28) were registered; every MFID resolved to a patient and every patient
to the master table. Patients contributed a median of 3 stool samples (maximum 14); a time-point-1 sample exists for 133 of 140 patients
(Sample1# 133, Sample2# 106, Sample3# 80, Sample4# 48, Sample5# 32, Sample6# 23, Sample7# 11, Sample8# 8, Sample9# 6, Sample10# 5, Sample11# 2). Dietary questionnaires with a NOVA-4 share: 140 of 140 (pct_NOVA_4 median 15.9, mean 21.2, IQR 9.2-28.2, range 0-87). Outcomes: Response_12_months Responder 86, Non_Responder 45, Censored 9; Response_24_months Responder 66, Non_Responder 48, Censored 26;
58 progression events and 33 deaths; PFS_days and age for all patients. Neighbourhood deprivation scores (ADI, SDI) are
available for 124 of 140 patients. PPI/H2RA use was recorded for 54 patients and antibiotics in the 3 months before cycle 1 for 11.

### Human reads and sequencing depth (step 2)
All 454 samples were measured. The human-read fraction was median 0.02% (90th percentile 0.10%); three samples exceeded 1% (3.14%, 1.08%,
1.03%), so the FASTQs had been host-depleted before delivery and no filtering step was required. Samples held a median of 20.2 M read pairs
(10th-90th percentile 9.4-31.7 M; minimum 0.40 M, maximum 57.7 M; 9.35 x 10^9 pairs in total); five samples had fewer than 1 M pairs. The
files came from five sequencing batches between December 2022 and September 2025 (about 262, 58, 56, 42 and 36 samples), the 2024 batch
being the shallowest (median 10.2 M pairs); batch is carried forward as a covariate.
