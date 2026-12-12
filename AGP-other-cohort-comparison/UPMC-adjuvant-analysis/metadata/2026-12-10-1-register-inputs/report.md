# UPMC adjuvant step 1 - registered inputs

| | n |
|---|---|
| FASTQ pairs | 208 (606.4 GB) |
| MFIDs found in UPF_map | 208 |
| samples without stool metadata | 0 |
| samples whose patient is missing from the master table | 0 |
| MFID disagreements file name vs relabund_map | 0 |
| FASTQ files not matching the naming pattern | 0 |
| patients | 67; samples per patient median 3, max 10 |
| patients with FFQ (NOVA/fiber) | 0 |

## Samples
| field | values |
|---|---|
| timepoint | Sample1# 67, Sample2# 50, Sample3# 29, Sample4# 21, Sample5# 16, Sample6# 11, Sample7# 6, Sample8# 3, Sample10# 1, Sample9# 1, Sample1#(repeat) 1, Sample11# 1 |
| Pitts_cohort | Adj_PD1_mel 208 |

## Patients (one row each)
| field | values |
|---|---|
| Pitts_cohort | Adj_PD1_mel 67 |
| Sex | M 42, F 25 |
| Stage | IIIC 29, IIIB 17, IIIA 10, III 9, IIID 2 |
| Rx_primary | pembrolizumab 29, nivolumab 27, pembrolizumab (adj) 5, nivolumab (adj) 4, pembrolizumab/CMP-001 1, pembrolizumab/V940 1 |
| Response_12_months | N_A 67 |
| Response_24_months | Responder 35, Censored 23, Non_Responder 9 |
| Prog_event | 0 51, 1 16 |
| Death_event | No 59, Yes 8 |
| PPI_H2RA_use | No 44, Yes 23 |
| Abx_use_3Mprior_C1D1 | No 65, Yes 2 |
| irAE_dichot | Yes 36, No 31 |

PFS_days numeric for 67 patients; ADI_national_score numeric for 61; SDI_Score numeric for 61; Age_at_Rx_start numeric for 67.

- variables with data: 48; empty: 7

## Outputs
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-adjuvant-analysis/metadata/2026-12-10-1-register-inputs/upmc_samples.tsv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-adjuvant-analysis/metadata/raw/2026-12-10-1-register-inputs/
