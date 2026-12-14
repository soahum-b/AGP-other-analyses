# UPMC adjuvant step 5 - harmonised metadata

One row per sequenced sample: 208 samples, 67 patients, 205 distinct MFIDs (6 rows belong to MFIDs sequenced more than once).
Shared vocabulary as in the docstring of `scp/2026-12-13-5-harmonised-metadata/main.py`; mapping in `variable_codebook.md`. Nothing excluded.

## Coverage - sample-level fields (n samples non-empty)

| field | n of 208 |
|---|---|
| time_point | 208 |
| stool_date | 208 |
| rx_start_date | 208 |
| days_from_rx_start | 208 |
| seq_batch | 208 |
| read_pairs | 208 |
| host_rate_pct | 208 |
| bowtie2_pct_aligned | 208 |
| ogus_detected | 208 |
| pct_gg2_assigned | 208 |

## Coverage - patient-level fields (n patients non-empty)

| field | n of 67 |
|---|---|
| treatment | 67 |
| responder | 44 |
| response_12m | 0 |
| response_24m | 67 |
| pfs_days | 67 |
| pfs_event | 67 |
| os_days | 67 |
| os_event | 67 |
| age | 67 |
| sex | 67 |
| bmi | 0 |
| best_response | 0 |
| stage | 67 |
| abx_3m_prior | 67 |
| ppi_h2ra | 67 |
| irae_any | 67 |
| adi_national | 61 |
| sdi | 61 |
| has_ffq | 67 |
| ffq_pct_nova4 | 0 |

Fields the source lacks entirely (left empty, not filled from any publication): best_response, bmi, ffq_pct_nova4.

## Values (patients)

| field | values |
|---|---|
| treatment | anti-PD-1 65, other 2 |
| treatment_detail | anti-PD-1 monotherapy 65, anti-PD-1 + investigational agent 2 |
| treatment_line | (empty) 67 |
| source_cohort_label | Adj_PD1_mel 67 |
| responder | 1 35, (empty) 23, 0 9 |
| response_12m | (empty) 67 |
| response_24m | Responder 35, Censored 23, Non_Responder 9 |
| pfs_event | 0 51, 1 16 |
| os_event | 0 59, 1 8 |
| sex | M 42, F 25 |
| stage | IIIC 29, IIIB 17, IIIA 10, III 9, IIID 2 |
| abx_3m_prior | 0 65, 1 2 |
| ppi_h2ra | 0 44, 1 23 |
| irae_any | 1 36, 0 31 |
| has_ffq | 0 67 |
| ffq_nova4_group_10 | (empty) 67 |
| ffq_nova4_group_30 | (empty) 67 |
| age | n 67, median 63.6, IQR 57.5-73.0, range 28.0-96.6 |
| pfs_days | n 67, median 757.0, IQR 340.5-1336.0, range 0.0-2485.0 |
| os_days | n 67, median 1079.0, IQR 414.5-1443.5, range 0.0-2621.0 |
| adi_national | n 61, median 63.0, IQR 42.0-81.0, range 9.0-98.0 |
| sdi | n 61, median 37.0, IQR 21.0-48.0, range 1.0-87.0 |

## Time points and timing (samples)

| time_point | n | days_from_rx_start median (min, max) | n pre-treatment (<= 0 d) |
|---|---|---|---|
| Sample1# | 67 | 44 (-17, 1393) | 3 |
| Sample2# | 50 | 77 (16, 1853) | 0 |
| Sample3# | 29 | 88 (37, 1700) | 0 |
| Sample4# | 21 | 116 (60, 1789) | 0 |
| Sample5# | 16 | 194 (85, 422) | 0 |
| Sample6# | 11 | 258 (172, 511) | 0 |
| Sample7# | 6 | 304 (264, 595) | 0 |
| Sample8# | 3 | 615 (464, 2139) | 0 |
| Sample9# | 1 | 640 (640, 640) | 0 |
| Sample10# | 1 | 768 (768, 768) | 0 |
| Sample1#(repeat) | 1 | 94 (94, 94) | 0 |
| Sample11# | 1 | 2342 (2342, 2342) | 0 |
| Sample12# | 1 | 2406 (2406, 2406) | 0 |

Samples collected at or before the start of the primary regimen: 3 of 208 (3 patients). Time-point labels count stool samples per patient from enrolment, not from treatment start; patients with study codes containing EXIS/CMP were enrolled during treatment (see days_from_rx_start).

## Sequencing batches (samples)

| seq_batch | n | run tags |
|---|---|---|
| pGTSH10d20221212 | 112 | (none) 111, P1 1 |
| pGTSH10d20230615 | 10 | (none) 10 |
| pGTSH14d20240603 | 18 | (none) 18 |
| pGTSH15d20221212 | 27 | (none) 23, Repeat 4 |
| pGTSH18d20250919 | 41 | (none) 41 |

## Checks

- step 2/3/4 QC columns missing for: {'read_pairs': 0, 'bowtie2_pct_aligned': 0, 'pct_gg2_assigned': 0}
- regimen labels not in the lookup table: none
- patients with pfs_days > os_days: 0
- patients where os_event disagrees with the presence of a death date: 0
- patients where pfs_event disagrees with the presence of a progression date: 0
- patients whose source cohort label (Pitts_cohort) disagrees with the regimen class of Rx_primary: none (treatment follows Rx_primary; the source label is kept in source_cohort_label)
- codebook: 45 populated variables, 13 empty

## Outputs
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-adjuvant-analysis/metadata/2026-12-13-5-harmonised-metadata/harmonised_metadata.tsv (patient-level; stays on the cluster)
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/UPMC-adjuvant-analysis/metadata/2026-12-13-5-harmonised-metadata/variable_codebook.md, variable_codebook.csv
