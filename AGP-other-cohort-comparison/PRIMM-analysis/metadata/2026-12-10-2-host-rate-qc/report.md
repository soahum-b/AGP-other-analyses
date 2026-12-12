# PRIMM step 2 - host-read fraction (QC, no filtering)

Rule: first 2,000,000 read pairs of each sample aligned to GRCh38 (`GRCh38_noalt_as`, bowtie2 2.4.5, default end-to-end mode); the overall alignment rate is the host fraction. Samples above 1.0% are flagged.

Samples with a result: 161 of 161

| host rate % | min | median | p90 | max |
|---|---|---|---|---|
| | 0.000 | 0.000 | 0.000 | 0.030 |

Flagged (> 1.0%): 0

| read pairs per sample | min | p10 | median | p90 | max |
|---|---|---|---|---|---|
| | 4,132,169 | 7,720,508 | 18,479,363 | 42,651,171 | 100,339,075 |

Total read pairs: 3,744,780,845.

## Outputs
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/PRIMM-analysis/metadata/2026-12-10-2-host-rate-qc/sample_host_rate.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/PRIMM-analysis/metadata/2026-12-10-2-host-rate-qc/per_sample/
