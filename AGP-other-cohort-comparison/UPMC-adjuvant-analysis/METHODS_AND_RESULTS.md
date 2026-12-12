# UPMC adjuvant melanoma cohort - methods and results (draft, updated after each step)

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
208 (606.4 GB) FASTQ pairs from 67 patients (Adj_PD1_mel 67) were registered; every MFID resolved to a patient and every patient
to the master table. Patients contributed a median of 3 stool samples (maximum 10); a time-point-1 sample exists for 67 of 67 patients
(Sample1# 67, Sample2# 50, Sample3# 29, Sample4# 21, Sample5# 16, Sample6# 11, Sample7# 6, Sample8# 3, Sample9# 1, Sample10# 1, Sample11# 1, Sample1#(repeat) 1). Dietary questionnaires with a NOVA-4 share: 0. Outcomes: Response_12_months all N_A; Response_24_months Responder 35, Non_Responder 9, Censored 23;
16 progression events and 8 deaths; PFS_days and age for all patients. Neighbourhood deprivation scores (ADI, SDI) are
available for 61 of 67 patients. PPI/H2RA use was recorded for 23 patients and antibiotics in the 3 months before cycle 1 for 2.

### Human reads and sequencing depth (step 2)
All 208 samples were measured. The human-read fraction was median 0.02% (90th percentile 0.09%); two samples exceeded 1% (6.47% and 4.36%)
and the next highest was 0.95%, so the FASTQs had been host-depleted before delivery and no filtering step was required. Samples held a
median of 19.4 M read pairs (10th-90th percentile 10.6-32.3 M; minimum 1.03 M, maximum 67.6 M; 4.31 x 10^9 pairs in total). The files came
from six sequencing batches between December 2022 and September 2025 (111, 41, 23, 18, 10 and 5 samples), a covariate carried forward.
