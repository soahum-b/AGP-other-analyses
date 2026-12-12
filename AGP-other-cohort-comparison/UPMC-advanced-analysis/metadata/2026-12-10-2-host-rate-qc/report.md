# UPMC advanced step 2 - host-read fraction (QC, no filtering)

Rule: first 2,000,000 read pairs of each sample aligned to GRCh38 (`GRCh38_noalt_as`, bowtie2 2.4.5, default end-to-end mode); the overall alignment rate is the host fraction. Samples above 1.0% are flagged.

Samples with a result: 454 of 454

| host rate % | min | median | p90 | max |
|---|---|---|---|---|
| | 0.000 | 0.020 | 0.100 | 3.140 |

Flagged (> 1.0%): 3: MF0536pGTSH10d20221212, MF1349pGTSH10d20230615, MF1472pGTSH14d20240603

| read pairs per sample | min | p10 | median | p90 | max |
|---|---|---|---|---|---|
| | 401,469 | 9,377,327 | 20,223,334 | 31,724,462 | 57,655,002 |

Total read pairs: 9,354,765,071.

## Outputs
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-advanced-analysis/metadata/2026-12-10-2-host-rate-qc/sample_host_rate.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-advanced-analysis/metadata/2026-12-10-2-host-rate-qc/per_sample/
