# MD Anderson harmonised metadata - codebook

## Source column -> harmonised column

| harmonised | source | rule |
|---|---|---|
| sample_id | 16S: step 3b sample_table.csv:sample (run accession or Wargo alias); WGS: run accession | as is |
| assay / run_accession / biosample / project / instrument_model | step 2 manifest, step 3b sample table | as is |
| patient_id | PRJNA770295: biosample (one BioSample per patient); 2018 deposits: MDA2018-<numeric alias> | derived |
| alias / alias_numeric | ENA sample_alias (W21.<n>, <n>) or read-header alias (Wargo.<n>) | as is; numeric part links 2018 16S and WGS |
| study / cohort / source_cohort / setting | constant / project | MDAnderson / MDAnderson-<Spencer2021|Gopalakrishnan2018> / advanced |
| n_assays_of_patient / n_samples_of_patient_assay / has_both_assays | derived | counts within this table |
| reads_input | ENA read_count (runs) or demultiplexed reads (aliases) | as is |
| reads_deblur / reads_gg2 / pct_gg2_of_deblur / below_1250 | step 3b sample_read_depth.csv | 16S only; True/False -> 1/0 |
| bowtie2_pct_aligned / reads_assigned_woltka / ogus_detected / reads_ogu / pct_gg2_assigned | step 3 sample_alignment.csv, sample_gg2_assignment.csv | WGS only |
| treatment / treatment_detail / treated / treatment_source_label | BioSample:treatment | anti-PD1 -> anti-PD-1; other ICB, other systemic -> other; not applicable -> '' and treated = 0 |
| best_response / os_days / os_event | none | not in the deposit -> empty |
| responder / responder_definition | BioSample:response | 1/0 as deposited; not applicable -> empty |
| pfs_days / pfs_event / pfs_endpoint | BioSample:pfs_d, pfsevent | as deposited (days; event 1/0) |
| age / sex / bmi / bmi_cat / stage | BioSample:age, sex, body_mass_index, bmi_cat, stage_all | male/female -> M/F; stage_all code 0/1/2 kept as deposited (not decoded) |
| ppi / antibiotics / probiotics / statins / steroids / metformin / beta_blocker / other_hypertensive / ldh / tmb / pdl1 / treatment_naive / fiber_cat / adv_substage / primary_cat / sci2018 | BioSample attributes of the same name | 1/0 as deposited; not applicable -> empty |
| abx_3m_prior / ppi_h2ra | = antibiotics / ppi | shared column names of the UPMC/PRIMM tables; the source's time window is the paper's |
| dsq_* / has_dsq | BioSample:dsqcalc, dsqdairy, dsqfib, dsqfrt, dsqfvlnf, dsqssb, dsqsug, dsqvlnf, dsqwhgr | NCI DSQ scores as deposited; has_dsq = dsq_fib present |
| collection_date_range | BioSample:collection_date | range string as deposited (2015-04/2019-01); no per-sample date exists |

## Treatment mapping (PRJNA770295 patients)

| source treatment | treatment | treatment_detail | treated | n patients |
|---|---|---|---|---|
| anti-PD1 | anti-PD-1 | anti-PD-1 (source: anti-PD1) | 1 | 170 |
| not applicable | (empty) | no systemic therapy (source: not applicable) | 0 | 145 |
| other ICB | other | other immune checkpoint blockade (source: other ICB; may include anti-PD-1 + anti-CTLA-4) | 1 | 84 |
| other systemic | other | other systemic therapy, not ICB (source: other systemic) | 1 | 39 |

## Per-variable counts (rows = samples; second column = 16S rows)


All counts are over n = 673 samples. A second column gives counts within 16S (n = 481).
Blank = missing after removing Qiita missing codes.

### assay

non-missing: 673 of 673 (100.0%); within 16S: 481 of 481; distinct values: 2

| response | n | n 16S |
|---|---|---|
| 16S | 481 | 481 |
| WGS | 192 | 0 |

### project

non-missing: 673 of 673 (100.0%); within 16S: 481 of 481; distinct values: 3

| response | n | n 16S |
|---|---|---|
| PRJNA770295 | 605 | 438 |
| PRJEB22894 | 43 | 43 |
| PRJEB22893 | 25 | 0 |

### alias_numeric

non-missing: 68 of 673 (10.1%); within 16S: 43 of 481; distinct values: 44

| statistic | n | 16S |
|---|---|---|
| min | 109865.00 | 109865.00 |
| 25% | 121585.00 | 121891.50 |
| 50% | 123845.00 | 123704.00 |
| mean | 125033.15 | 124878.00 |
| 75% | 131113.25 | 130656.00 |
| max | 133270.00 | 133270.00 |

### reads_input

non-missing: 673 of 673 (100.0%); within 16S: 481 of 481; distinct values: 672

| statistic | n | 16S |
|---|---|---|
| min | 7283.00 | 7283.00 |
| 25% | 33399.00 | 30004.00 |
| 50% | 45790.00 | 37442.00 |
| mean | 3741842.52 | 41871.26 |
| 75% | 4773235.00 | 47480.00 |
| max | 32591759.00 | 111965.00 |

### study

non-missing: 673 of 673 (100.0%); within 16S: 481 of 481; distinct values: 1

| response | n | n 16S |
|---|---|---|
| MDAnderson | 673 | 481 |

### source_cohort

non-missing: 673 of 673 (100.0%); within 16S: 481 of 481; distinct values: 2

| response | n | n 16S |
|---|---|---|
| Spencer2021 | 605 | 438 |
| Gopalakrishnan2018 | 68 | 43 |

### cohort

non-missing: 673 of 673 (100.0%); within 16S: 481 of 481; distinct values: 2

| response | n | n 16S |
|---|---|---|
| MDAnderson-Spencer2021 | 605 | 438 |
| MDAnderson-Gopalakrishnan2018 | 68 | 43 |

### setting

non-missing: 673 of 673 (100.0%); within 16S: 481 of 481; distinct values: 1

| response | n | n 16S |
|---|---|---|
| advanced | 673 | 481 |

### instrument_model

non-missing: 673 of 673 (100.0%); within 16S: 481 of 481; distinct values: 3

| response | n | n 16S |
|---|---|---|
| Illumina MiSeq | 481 | 481 |
| Illumina HiSeq 2000 | 100 | 0 |
| Illumina HiSeq X | 92 | 0 |

### n_assays_of_patient

non-missing: 673 of 673 (100.0%); within 16S: 481 of 481; distinct values: 2

| response | n | n 16S |
|---|---|---|
| 2 | 382 | 191 |
| 1 | 291 | 290 |

### n_samples_of_patient_assay

non-missing: 673 of 673 (100.0%); within 16S: 481 of 481; distinct values: 1

| response | n | n 16S |
|---|---|---|
| 1 | 673 | 481 |

### has_both_assays

non-missing: 673 of 673 (100.0%); within 16S: 481 of 481; distinct values: 2

| response | n | n 16S |
|---|---|---|
| 1 | 382 | 191 |
| 0 | 291 | 290 |

### reads_deblur

non-missing: 481 of 673 (71.5%); within 16S: 481 of 481; distinct values: 478

| statistic | n | 16S |
|---|---|---|
| min | 5027.00 | 5027.00 |
| 25% | 19262.00 | 19262.00 |
| 50% | 24405.00 | 24405.00 |
| mean | 27385.69 | 27385.69 |
| 75% | 30910.00 | 30910.00 |
| max | 80293.00 | 80293.00 |

### reads_gg2

non-missing: 481 of 673 (71.5%); within 16S: 481 of 481; distinct values: 477

| statistic | n | 16S |
|---|---|---|
| min | 5014.00 | 5014.00 |
| 25% | 19204.00 | 19204.00 |
| 50% | 24355.00 | 24355.00 |
| mean | 27319.56 | 27319.56 |
| 75% | 30803.00 | 30803.00 |
| max | 80268.00 | 80268.00 |

### pct_gg2_of_deblur

non-missing: 481 of 673 (71.5%); within 16S: 481 of 481; distinct values: 88

| statistic | n | 16S |
|---|---|---|
| min | 97.40 | 97.40 |
| 25% | 99.69 | 99.69 |
| 50% | 99.83 | 99.83 |
| mean | 99.76 | 99.76 |
| 75% | 99.93 | 99.93 |
| max | 100.00 | 100.00 |

### below_1250

non-missing: 481 of 673 (71.5%); within 16S: 481 of 481; distinct values: 1

| response | n | n 16S |
|---|---|---|
| 0 | 481 | 481 |

### bowtie2_pct_aligned

non-missing: 192 of 673 (28.5%); within 16S: 0 of 481; distinct values: 183

| statistic | n | 16S |
|---|---|---|
| min | 32.36 | nan |
| 25% | 68.23 | nan |
| 50% | 74.47 | nan |
| mean | 72.67 | nan |
| 75% | 79.11 | nan |
| max | 88.57 | nan |

### reads_assigned_woltka

non-missing: 192 of 673 (28.5%); within 16S: 0 of 481; distinct values: 192

| statistic | n | 16S |
|---|---|---|
| min | 26140.00 | nan |
| 25% | 8967751.25 | nan |
| 50% | 14476964.00 | nan |
| mean | 18941712.36 | nan |
| 75% | 30441361.75 | nan |
| max | 44822358.00 | nan |

### ogus_detected

non-missing: 192 of 673 (28.5%); within 16S: 0 of 481; distinct values: 187

| statistic | n | 16S |
|---|---|---|
| min | 598.00 | nan |
| 25% | 2504.50 | nan |
| 50% | 2928.50 | nan |
| mean | 3257.69 | nan |
| 75% | 3683.00 | nan |
| max | 7154.00 | nan |

### reads_ogu

non-missing: 192 of 673 (28.5%); within 16S: 0 of 481; distinct values: 192

| statistic | n | 16S |
|---|---|---|
| min | 26140.00 | nan |
| 25% | 8967751.25 | nan |
| 50% | 14476964.00 | nan |
| mean | 18941712.36 | nan |
| 75% | 30441361.75 | nan |
| max | 44822358.00 | nan |

### pct_gg2_assigned

non-missing: 192 of 673 (28.5%); within 16S: 0 of 481; distinct values: 168

| statistic | n | 16S |
|---|---|---|
| min | 56.47 | nan |
| 25% | 83.72 | nan |
| 50% | 87.64 | nan |
| mean | 85.90 | nan |
| 75% | 90.89 | nan |
| max | 97.98 | nan |

### treatment_source_label

non-missing: 605 of 673 (89.9%); within 16S: 438 of 481; distinct values: 4

| response | n | n 16S |
|---|---|---|
| anti-PD1 | 303 | 170 |
| not applicable | 145 | 145 |
| other ICB | 109 | 84 |
| other systemic | 48 | 39 |

### treatment

non-missing: 460 of 673 (68.4%); within 16S: 293 of 481; distinct values: 2

| response | n | n 16S |
|---|---|---|
| anti-PD-1 | 303 | 170 |
| other | 157 | 123 |

### treatment_detail

non-missing: 605 of 673 (89.9%); within 16S: 438 of 481; distinct values: 4

| response | n | n 16S |
|---|---|---|
| anti-PD-1 (source: anti-PD1) | 303 | 170 |
| no systemic therapy (source: not applicable) | 145 | 145 |
| other immune checkpoint blockade (source: other ICB; may include anti-PD-1 + anti-CTLA-4) | 109 | 84 |
| other systemic therapy, not ICB (source: other systemic) | 48 | 39 |

### treated

non-missing: 605 of 673 (89.9%); within 16S: 438 of 481; distinct values: 2

| response | n | n 16S |
|---|---|---|
| 1 | 460 | 293 |
| 0 | 145 | 145 |

### responder

non-missing: 460 of 673 (68.4%); within 16S: 293 of 481; distinct values: 2

| response | n | n 16S |
|---|---|---|
| 1 | 299 | 193 |
| 0 | 161 | 100 |

### pfs_days

non-missing: 278 of 673 (41.3%); within 16S: 163 of 481; distinct values: 150

| statistic | n | 16S |
|---|---|---|
| min | 5.00 | 5.00 |
| 25% | 95.00 | 100.00 |
| 50% | 429.00 | 487.00 |
| mean | 535.31 | 562.08 |
| 75% | 749.00 | 853.50 |
| max | 2437.00 | 2437.00 |

### pfs_event

non-missing: 278 of 673 (41.3%); within 16S: 163 of 481; distinct values: 2

| response | n | n 16S |
|---|---|---|
| 1 | 148 | 86 |
| 0 | 130 | 77 |

### pfs_endpoint

non-missing: 605 of 673 (89.9%); within 16S: 438 of 481; distinct values: 1

| response | n | n 16S |
|---|---|---|
| progression-free survival (source pfs_d / pfsevent) | 605 | 438 |

### age

non-missing: 605 of 673 (89.9%); within 16S: 438 of 481; distinct values: 65

non-finite values (inf / unparseable) excluded from the summary: 3

| statistic | n | 16S |
|---|---|---|
| min | 21.00 | 21.00 |
| 25% | 54.00 | 53.00 |
| 50% | 64.00 | 63.00 |
| mean | 61.87 | 61.01 |
| 75% | 72.00 | 71.00 |
| max | 88.00 | 88.00 |

### sex

non-missing: 605 of 673 (89.9%); within 16S: 438 of 481; distinct values: 2

| response | n | n 16S |
|---|---|---|
| M | 376 | 267 |
| F | 229 | 171 |

### bmi

non-missing: 602 of 673 (89.5%); within 16S: 435 of 481; distinct values: 34

| response | n | n 16S |
|---|---|---|
| 26 | 50 | 38 |
| 28 | 50 | 36 |
| 29 | 49 | 35 |
| 27 | 47 | 33 |
| 31 | 44 | 31 |
| 24 | 38 | 27 |
| 32 | 32 | 22 |
| 25 | 32 | 22 |
| 30 | 29 | 22 |
| 23 | 28 | 21 |
| 35 | 25 | 19 |
| 37 | 22 | 15 |
| 33 | 20 | 16 |
| 22 | 17 | 12 |
| 36 | 16 | 12 |
| 34 | 14 | 11 |
| 42 | 13 | 9 |
| 40 | 10 | 7 |
| 39 | 9 | 7 |
| 45 | 8 | 5 |
| 20 | 7 | 5 |
| 21 | 6 | 5 |
| 43 | 6 | 4 |
| 41 | 5 | 3 |
| 19 | 4 | 3 |
| 47 | 4 | 3 |
| 38 | 4 | 3 |
| 48 | 4 | 2 |
| 46 | 3 | 2 |
| 52 | 2 | 1 |
| 58 | 1 | 1 |
| 17 | 1 | 1 |
| 49 | 1 | 1 |
| 50 | 1 | 1 |

### bmi_cat

non-missing: 602 of 673 (89.5%); within 16S: 435 of 481; distinct values: 3

| response | n | n 16S |
|---|---|---|
| OB | 252 | 181 |
| OW | 230 | 167 |
| NL | 120 | 87 |

### stage

non-missing: 605 of 673 (89.9%); within 16S: 438 of 481; distinct values: 3

| response | n | n 16S |
|---|---|---|
| 2 | 487 | 321 |
| 1 | 79 | 78 |
| 0 | 39 | 39 |

### ppi

non-missing: 605 of 673 (89.9%); within 16S: 438 of 481; distinct values: 2

| response | n | n 16S |
|---|---|---|
| 0 | 467 | 341 |
| 1 | 138 | 97 |

### antibiotics

non-missing: 270 of 673 (40.1%); within 16S: 159 of 481; distinct values: 2

| response | n | n 16S |
|---|---|---|
| 0 | 193 | 113 |
| 1 | 77 | 46 |

### probiotics

non-missing: 268 of 673 (39.8%); within 16S: 158 of 481; distinct values: 2

| response | n | n 16S |
|---|---|---|
| 0 | 189 | 109 |
| 1 | 79 | 49 |

### statins

non-missing: 605 of 673 (89.9%); within 16S: 438 of 481; distinct values: 2

| response | n | n 16S |
|---|---|---|
| 0 | 403 | 299 |
| 1 | 202 | 139 |

### steroids

non-missing: 605 of 673 (89.9%); within 16S: 438 of 481; distinct values: 2

| response | n | n 16S |
|---|---|---|
| 0 | 544 | 398 |
| 1 | 61 | 40 |

### metformin

non-missing: 605 of 673 (89.9%); within 16S: 438 of 481; distinct values: 2

| response | n | n 16S |
|---|---|---|
| 0 | 548 | 399 |
| 1 | 57 | 39 |

### beta_blocker

non-missing: 605 of 673 (89.9%); within 16S: 438 of 481; distinct values: 2

| response | n | n 16S |
|---|---|---|
| 0 | 494 | 358 |
| 1 | 111 | 80 |

### other_hypertensive

non-missing: 605 of 673 (89.9%); within 16S: 438 of 481; distinct values: 2

| response | n | n 16S |
|---|---|---|
| 0 | 339 | 248 |
| 1 | 266 | 190 |

### ldh

non-missing: 476 of 673 (70.7%); within 16S: 310 of 481; distinct values: 2

| response | n | n 16S |
|---|---|---|
| 0 | 389 | 262 |
| 1 | 87 | 48 |

### tmb

non-missing: 236 of 673 (35.1%); within 16S: 136 of 481; distinct values: 2

| response | n | n 16S |
|---|---|---|
| 0 | 170 | 96 |
| 1 | 66 | 40 |

### pdl1

non-missing: 151 of 673 (22.4%); within 16S: 93 of 481; distinct values: 2

| response | n | n 16S |
|---|---|---|
| 1 | 96 | 63 |
| 0 | 55 | 30 |

### treatment_naive

non-missing: 487 of 673 (72.4%); within 16S: 321 of 481; distinct values: 2

| response | n | n 16S |
|---|---|---|
| 1 | 330 | 211 |
| 0 | 157 | 110 |

### fiber_cat

non-missing: 222 of 673 (33.0%); within 16S: 128 of 481; distinct values: 2

| response | n | n 16S |
|---|---|---|
| 0 | 162 | 91 |
| 1 | 60 | 37 |

### adv_substage

non-missing: 460 of 673 (68.4%); within 16S: 293 of 481; distinct values: 2

| response | n | n 16S |
|---|---|---|
| 1 | 250 | 158 |
| 0 | 210 | 135 |

### primary_cat

non-missing: 460 of 673 (68.4%); within 16S: 293 of 481; distinct values: 2

| response | n | n 16S |
|---|---|---|
| 1 | 400 | 257 |
| 0 | 60 | 36 |

### sci2018

non-missing: 65 of 673 (9.7%); within 16S: 43 of 481; distinct values: 1

| response | n | n 16S |
|---|---|---|
| 1 | 65 | 43 |

### abx_3m_prior

non-missing: 270 of 673 (40.1%); within 16S: 159 of 481; distinct values: 2

| response | n | n 16S |
|---|---|---|
| 0 | 193 | 113 |
| 1 | 77 | 46 |

### ppi_h2ra

non-missing: 605 of 673 (89.9%); within 16S: 438 of 481; distinct values: 2

| response | n | n 16S |
|---|---|---|
| 0 | 467 | 341 |
| 1 | 138 | 97 |

### dsq_calc

non-missing: 222 of 673 (33.0%); within 16S: 128 of 481; distinct values: 125

| statistic | n | 16S |
|---|---|---|
| min | 703.20 | 703.20 |
| 25% | 896.88 | 903.23 |
| 50% | 988.25 | 996.35 |
| mean | 1014.51 | 1021.30 |
| 75% | 1094.33 | 1106.22 |
| max | 1617.40 | 1617.40 |

### dsq_dairy

non-missing: 222 of 673 (33.0%); within 16S: 128 of 481; distinct values: 21

| response | n | n 16S |
|---|---|---|
| 1.4 | 37 | 20 |
| 1.3 | 29 | 17 |
| 1.6 | 23 | 14 |
| 1.2 | 21 | 11 |
| 1.7 | 18 | 9 |
| 1.5 | 16 | 10 |
| 1.1 | 15 | 8 |
| 2 | 12 | 7 |
| 1.8 | 10 | 5 |
| 2.2 | 9 | 5 |
| 1.9 | 7 | 6 |
| 2.1 | 5 | 3 |
| 0.9 | 4 | 2 |
| 2.6 | 3 | 2 |
| 1 | 2 | 2 |
| 2.7 | 2 | 2 |
| 2.3 | 2 | 1 |
| 2.4 | 2 | 1 |
| 3.6 | 2 | 1 |
| 3.4 | 2 | 1 |
| 2.5 | 1 | 1 |

### dsq_fib

non-missing: 222 of 673 (33.0%); within 16S: 128 of 481; distinct values: 84

| statistic | n | 16S |
|---|---|---|
| min | 10.90 | 10.90 |
| 25% | 15.60 | 15.67 |
| 50% | 17.40 | 17.55 |
| mean | 18.36 | 18.68 |
| 75% | 20.35 | 20.73 |
| max | 46.70 | 46.70 |

### dsq_frt

non-missing: 222 of 673 (33.0%); within 16S: 128 of 481; distinct values: 23

| response | n | n 16S |
|---|---|---|
| 0.9 | 33 | 21 |
| 0.8 | 33 | 19 |
| 0.7 | 29 | 16 |
| 1.2 | 19 | 10 |
| 1 | 17 | 11 |
| 0.6 | 17 | 9 |
| 1.1 | 13 | 7 |
| 0.5 | 10 | 5 |
| 1.5 | 9 | 5 |
| 1.4 | 8 | 4 |
| 1.6 | 6 | 4 |
| 1.3 | 5 | 3 |
| 2 | 5 | 3 |
| 2.5 | 3 | 2 |
| 0.4 | 2 | 1 |
| 2.7 | 2 | 1 |
| 2.3 | 2 | 1 |
| 3.6 | 2 | 1 |
| 1.8 | 2 | 1 |
| 2.6 | 2 | 1 |
| 4.5 | 1 | 1 |
| 3 | 1 | 1 |
| 2.1 | 1 | 1 |

### dsq_fvlnf

non-missing: 222 of 673 (33.0%); within 16S: 128 of 481; distinct values: 33

| response | n | n 16S |
|---|---|---|
| 2.3 | 30 | 15 |
| 2.4 | 16 | 9 |
| 2.8 | 16 | 9 |
| 2.9 | 15 | 10 |
| 2 | 13 | 8 |
| 2.5 | 12 | 6 |
| 2.6 | 10 | 6 |
| 3.1 | 9 | 5 |
| 3.7 | 9 | 5 |
| 2.1 | 9 | 5 |
| 2.2 | 8 | 5 |
| 2.7 | 8 | 5 |
| 3.4 | 7 | 4 |
| 3 | 7 | 4 |
| 1.7 | 6 | 3 |
| 3.3 | 5 | 3 |
| 3.6 | 5 | 3 |
| 1.9 | 5 | 3 |
| 4.1 | 4 | 3 |
| 4.9 | 4 | 2 |
| 3.8 | 3 | 2 |
| 1.8 | 2 | 1 |
| 4.5 | 2 | 1 |
| 3.9 | 2 | 1 |
| 4 | 2 | 2 |
| 5.4 | 2 | 1 |
| 4.2 | 2 | 1 |
| 3.2 | 2 | 1 |
| 6.1 | 2 | 1 |
| 1.5 | 2 | 1 |
| 4.8 | 1 | 1 |
| 9.2 | 1 | 1 |
| 5.3 | 1 | 1 |

### dsq_ssb

non-missing: 222 of 673 (33.0%); within 16S: 128 of 481; distinct values: 41

| statistic | n | 16S |
|---|---|---|
| min | 3.60 | 3.60 |
| 25% | 4.00 | 4.07 |
| 50% | 4.60 | 4.60 |
| mean | 5.56 | 5.60 |
| 75% | 5.90 | 5.90 |
| max | 20.90 | 20.90 |

### dsq_sug

non-missing: 222 of 673 (33.0%); within 16S: 128 of 481; distinct values: 79

| statistic | n | 16S |
|---|---|---|
| min | 10.00 | 10.00 |
| 25% | 11.60 | 11.67 |
| 50% | 13.70 | 13.70 |
| mean | 14.82 | 14.91 |
| 75% | 17.25 | 17.15 |
| max | 29.30 | 29.30 |

### dsq_vlnf

non-missing: 222 of 673 (33.0%); within 16S: 128 of 481; distinct values: 23

| response | n | n 16S |
|---|---|---|
| 1.6 | 34 | 19 |
| 1.5 | 26 | 13 |
| 1.7 | 23 | 12 |
| 1.8 | 20 | 12 |
| 1.4 | 16 | 9 |
| 1.3 | 15 | 8 |
| 1.2 | 14 | 8 |
| 2.2 | 12 | 7 |
| 1.1 | 11 | 7 |
| 2 | 9 | 7 |
| 2.1 | 9 | 5 |
| 1.9 | 8 | 6 |
| 2.4 | 4 | 2 |
| 2.5 | 4 | 2 |
| 2.3 | 3 | 2 |
| 2.8 | 3 | 2 |
| 3.2 | 2 | 1 |
| 2.7 | 2 | 1 |
| 3.3 | 2 | 1 |
| 1 | 2 | 1 |
| 2.9 | 1 | 1 |
| 3.1 | 1 | 1 |
| 4.2 | 1 | 1 |

### dsq_whgr

non-missing: 222 of 673 (33.0%); within 16S: 128 of 481; distinct values: 19

| response | n | n 16S |
|---|---|---|
| 0.5 | 34 | 19 |
| 0.8 | 22 | 13 |
| 0.9 | 22 | 13 |
| 0.6 | 20 | 11 |
| 1.2 | 17 | 9 |
| 0.7 | 16 | 9 |
| 1 | 16 | 9 |
| 0.3 | 12 | 6 |
| 1.1 | 12 | 7 |
| 1.3 | 11 | 7 |
| 0.4 | 11 | 6 |
| 1.4 | 10 | 6 |
| 1.7 | 5 | 3 |
| 1.5 | 4 | 3 |
| 1.6 | 4 | 2 |
| 1.9 | 2 | 2 |
| 2 | 2 | 1 |
| 5.6 | 1 | 1 |
| 2.3 | 1 | 1 |

### has_dsq

non-missing: 673 of 673 (100.0%); within 16S: 481 of 481; distinct values: 2

| response | n | n 16S |
|---|---|---|
| 0 | 451 | 353 |
| 1 | 222 | 128 |

### collection_date_range

non-missing: 605 of 673 (89.9%); within 16S: 438 of 481; distinct values: 1

| response | n | n 16S |
|---|---|---|
| 2015-04/2019-01 | 605 | 438 |

---

## Variables with no data (3)

`best_response`, `os_days`, `os_event`
