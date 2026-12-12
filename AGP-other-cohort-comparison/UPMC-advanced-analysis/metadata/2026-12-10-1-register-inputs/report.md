# UPMC advanced step 1 - registered inputs

| | n |
|---|---|
| FASTQ pairs | 454 (1,326.5 GB) |
| MFIDs found in UPF_map | 454 |
| samples without stool metadata | 0 |
| samples whose patient is missing from the master table | 0 |
| MFID disagreements file name vs relabund_map | 0 |
| FASTQ files not matching the naming pattern | 0 |
| patients | 140; samples per patient median 3, max 14 |
| patients with FFQ (NOVA/fiber) | 140 |

## Samples
| field | values |
|---|---|
| timepoint | Sample1# 133, Sample2# 106, Sample3# 80, Sample4# 48, Sample5# 32, Sample6# 23, Sample7# 11, Sample8# 8, Sample9# 6, Sample10# 5, Sample11# 2 |
| Pitts_cohort | Adv_PD1_CTLA4_mel 191, Adv_PD1_mel 161, Adv_PD1_LAG3_mel 102 |

## Patients (one row each)
| field | values |
|---|---|
| Pitts_cohort | Adv_PD1_CTLA4_mel 65, Adv_PD1_mel 47, Adv_PD1_LAG3_mel 28 |
| Sex | M 88, F 51, Female 1 |
| Stage | IV-C 45, IV-B 24, IV-D 24, IV-A 18, IV 17, III 5, IIID 3, IIIC 2 |
| Rx_primary | ipi/nivo 61, nivo/rela 24, pembrolizumab 18, nivolumab 14, nivolumab/CMP-001 7, dostarlimab (TSR-042) 2, 3L ipi/nivo 2, TSR-042 (dostarlimab) 1 |
| Response_12_months | Responder 86, Non_Responder 45, Censored 9 |
| Response_24_months | Responder 66, Non_Responder 48, Censored 26 |
| Prog_event | 0 82, 1 58 |
| Death_event | No 107, Yes 33 |
| PPI_H2RA_use | No 86, Yes 54 |
| Abx_use_3Mprior_C1D1 | No 129, Yes 11 |
| irAE_dichot | Yes 99, No 40, 1 1 |

PFS_days numeric for 140 patients; ADI_national_score numeric for 124; SDI_Score numeric for 124; Age_at_Rx_start numeric for 140.

- variables with data: 55; empty: 0

## Outputs
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-advanced-analysis/metadata/2026-12-10-1-register-inputs/upmc_samples.tsv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-advanced-analysis/metadata/raw/2026-12-10-1-register-inputs/
