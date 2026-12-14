# UPMC advanced step 5 - harmonised metadata

One row per sequenced sample: 454 samples, 140 patients, 435 distinct MFIDs (29 rows belong to MFIDs sequenced more than once).
Shared vocabulary as in the docstring of `scp/2026-12-13-5-harmonised-metadata/main.py`; mapping in `variable_codebook.md`. Nothing excluded.

## Coverage - sample-level fields (n samples non-empty)

| field | n of 454 |
|---|---|
| time_point | 454 |
| stool_date | 454 |
| rx_start_date | 454 |
| days_from_rx_start | 454 |
| seq_batch | 454 |
| read_pairs | 454 |
| host_rate_pct | 454 |
| bowtie2_pct_aligned | 454 |
| ogus_detected | 454 |
| pct_gg2_assigned | 454 |

## Coverage - patient-level fields (n patients non-empty)

| field | n of 140 |
|---|---|
| treatment | 140 |
| responder | 131 |
| response_12m | 140 |
| response_24m | 140 |
| pfs_days | 140 |
| pfs_event | 140 |
| os_days | 140 |
| os_event | 140 |
| age | 140 |
| sex | 140 |
| bmi | 0 |
| best_response | 0 |
| stage | 140 |
| abx_3m_prior | 140 |
| ppi_h2ra | 140 |
| irae_any | 140 |
| adi_national | 124 |
| sdi | 124 |
| has_ffq | 140 |
| ffq_pct_nova4 | 140 |

Fields the source lacks entirely (left empty, not filled from any publication): best_response, bmi.

## Values (patients)

| field | values |
|---|---|
| treatment | anti-PD-1 + anti-CTLA-4 66, anti-PD-1 37, other 37 |
| treatment_detail | anti-PD-1 + anti-CTLA-4 66, anti-PD-1 monotherapy 37, anti-PD-1 + anti-LAG-3 27, anti-PD-1 + investigational agent 8, anti-PD-L1 + investigational agent 1, investigational agent without checkpoint inhibitor 1 |
| treatment_line | (empty) 133, 3 3, 2 3, 4 1 |
| source_cohort_label | Adv_PD1_CTLA4_mel 65, Adv_PD1_mel 47, Adv_PD1_LAG3_mel 28 |
| responder | 1 86, 0 45, (empty) 9 |
| response_12m | Responder 86, Non_Responder 45, Censored 9 |
| response_24m | Responder 66, Non_Responder 48, Censored 26 |
| pfs_event | 0 82, 1 58 |
| os_event | 0 107, 1 33 |
| sex | M 88, F 52 |
| stage | IV-C 45, IV-B 24, IV-D 24, IV-A 18, IV 17, III 5, IIID 3, IIIC 2, III-D 1, IIID (unresectable) 1 |
| abx_3m_prior | 0 129, 1 11 |
| ppi_h2ra | 0 86, 1 54 |
| irae_any | 1 100, 0 40 |
| has_ffq | 1 140 |
| ffq_nova4_group_10 | UPF intake >10% 99, UPF intake <10% 41 |
| ffq_nova4_group_30 | UPF intake <30% 107, UPF intake >30% 33 |
| age | n 140, median 68.2, IQR 59.7-73.1, range 21.2-90.8 |
| pfs_days | n 140, median 688.5, IQR 223.5-1298.2, range 11.0-2894.0 |
| os_days | n 140, median 815.0, IQR 444.8-1386.0, range 42.0-2894.0 |
| adi_national | n 124, median 63.5, IQR 41.0-80.0, range 5.0-97.0 |
| sdi | n 124, median 35.0, IQR 9.8-51.2, range 1.0-88.0 |
| ffq_pct_nova4 | n 140, median 15.9, IQR 9.2-28.2, range 0.0-87.0 |
| ffq_total_energy | n 140, median 1583.1, IQR 1140.3-2134.7, range 175.4-4294.5 |
| ffq_total_fiber | n 140, median 16.0, IQR 11.0-23.4, range 0.8-55.0 |

## Time points and timing (samples)

| time_point | n | days_from_rx_start median (min, max) | n pre-treatment (<= 0 d) |
|---|---|---|---|
| Sample1# | 133 | 40 (-51, 1613) | 16 |
| Sample2# | 106 | 85 (1, 1803) | 0 |
| Sample3# | 80 | 148 (29, 671) | 0 |
| Sample4# | 48 | 168 (46, 1030) | 0 |
| Sample5# | 32 | 263 (69, 1596) | 0 |
| Sample6# | 23 | 279 (84, 1678) | 0 |
| Sample7# | 11 | 325 (107, 1777) | 0 |
| Sample9# | 6 | 510 (173, 615) | 0 |
| Sample10# | 5 | 622 (214, 700) | 0 |
| Sample11# | 2 | 530 (340, 719) | 0 |
| Sample8# | 8 | 366 (151, 731) | 0 |

Samples collected at or before the start of the primary regimen: 16 of 454 (16 patients). Time-point labels count stool samples per patient from enrolment, not from treatment start; patients with study codes containing EXIS/CMP were enrolled during treatment (see days_from_rx_start).

## Sequencing batches (samples)

| seq_batch | n | run tags |
|---|---|---|
| pGTSH10d20221212 | 262 | (none) 245, repeat 3, P1 3, P10 2, P11 1, P2 1, P3 1, P4 1, P5 1, P6 1, P7 1, P8 1, P9 1 |
| pGTSH10d20230615 | 42 | (none) 42 |
| pGTSH14d20240603 | 56 | (none) 56 |
| pGTSH15d20221212 | 36 | (none) 27, Repeat 9 |
| pGTSH18d20250919 | 58 | (none) 58 |

## Checks

- step 2/3/4 QC columns missing for: {'read_pairs': 0, 'bowtie2_pct_aligned': 0, 'pct_gg2_assigned': 0}
- regimen labels not in the lookup table: none
- patients with pfs_days > os_days: 2
- patients where os_event disagrees with the presence of a death date: 0
- patients where pfs_event disagrees with the presence of a progression date: 0
- patients whose source cohort label (Pitts_cohort) disagrees with the regimen class of Rx_primary: {'Adv_PD1_LAG3_mel -> anti-PD-1 + anti-CTLA-4': 1} (treatment follows Rx_primary; the source label is kept in source_cohort_label)
- codebook: 56 populated variables, 2 empty

## Outputs
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-advanced-analysis/metadata/2026-12-13-5-harmonised-metadata/harmonised_metadata.tsv (patient-level; stays on the cluster)
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-advanced-analysis/metadata/2026-12-13-5-harmonised-metadata/variable_codebook.md, variable_codebook.csv
