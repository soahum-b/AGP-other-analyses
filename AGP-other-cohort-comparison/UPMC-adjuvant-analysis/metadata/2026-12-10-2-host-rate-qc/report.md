# UPMC adjuvant step 2 - host-read fraction (QC, no filtering)

Rule: first 2,000,000 read pairs of each sample aligned to GRCh38 (`GRCh38_noalt_as`, bowtie2 2.4.5, default end-to-end mode); the overall alignment rate is the host fraction. Samples above 1.0% are flagged.

Samples with a result: 208 of 208

| host rate % | min | median | p90 | max |
|---|---|---|---|---|
| | 0.010 | 0.020 | 0.090 | 6.470 |

Flagged (> 1.0%): 2: MF0061pGTSH10d20221212, MF1759pGTSH18d20250919

| read pairs per sample | min | p10 | median | p90 | max |
|---|---|---|---|---|---|
| | 1,032,909 | 10,637,741 | 19,354,054 | 32,341,636 | 67,589,490 |

Total read pairs: 4,313,989,575.

## Outputs
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-adjuvant-analysis/metadata/2026-12-10-2-host-rate-qc/sample_host_rate.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-adjuvant-analysis/metadata/2026-12-10-2-host-rate-qc/per_sample/
