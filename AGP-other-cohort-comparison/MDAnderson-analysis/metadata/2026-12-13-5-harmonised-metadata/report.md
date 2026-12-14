# MD Anderson step 5 - harmonised metadata

One row per sequenced sample: 673 rows = 481 16S samples + 192 WGS runs; 482 patients (438 PRJNA770295 BioSamples, 44 2018 patients by alias). Patients with both assays: 167 PRJNA770295 BioSamples + 24 2018 alias pairs. Patient-assay combinations with more than one sample: 0.
Shared vocabulary as in the docstring of `scp/2026-12-13-5-harmonised-metadata/main.py`; mapping in `variable_codebook.md`. Nothing excluded.

## QC columns joined from step 3

- 16S: sample_read_depth.csv joined (481 of 481 samples)
- WGS alignment: sample_alignment.csv joined (192 of 192 runs)
- WGS GG2: sample_gg2_assignment.csv joined

## Coverage - patient-level fields (PRJNA770295 patients, n of 438 non-empty)

| field | n |
|---|---|
| treatment | 293 |
| treated | 438 |
| responder | 293 |
| pfs_days | 163 |
| pfs_event | 163 |
| age | 438 |
| sex | 438 |
| bmi | 435 |
| bmi_cat | 435 |
| stage | 438 |
| adv_substage | 293 |
| primary_cat | 293 |
| ppi | 438 |
| antibiotics | 159 |
| probiotics | 158 |
| statins | 438 |
| steroids | 438 |
| metformin | 438 |
| beta_blocker | 438 |
| ldh | 310 |
| tmb | 136 |
| pdl1 | 93 |
| treatment_naive | 321 |
| fiber_cat | 128 |
| has_dsq | 438 |
| dsq_fib | 128 |
| sci2018 | 43 |

The 44 Gopalakrishnan 2018 patients have no attributes in their deposits: every clinical field is empty for them (their metadata would have to come from the 2018 paper's supplement - not done here).

Fields no deposit has (left empty): best_response, os_days, os_event, per-sample stool date.

## Values (PRJNA770295 patients)

| field | values |
|---|---|
| treatment | anti-PD-1 170, (empty) 145, other 123 |
| treatment_detail | anti-PD-1 (source: anti-PD1) 170, no systemic therapy (source: not applicable) 145, other immune checkpoint blockade (source: other ICB; may include anti-PD-1 + anti-CTLA-4) 84, other systemic therapy, not ICB (source: other systemic) 39 |
| treated | 1 293, 0 145 |
| responder | 1 193, (empty) 145, 0 100 |
| pfs_event | (empty) 275, 1 86, 0 77 |
| sex | M 267, F 171 |
| bmi_cat | OB 181, OW 167, NL 87, (empty) 3 |
| stage | 2 321, 1 78, 0 39 |
| adv_substage | 1 158, (empty) 145, 0 135 |
| primary_cat | 1 257, (empty) 145, 0 36 |
| ppi | 0 341, 1 97 |
| antibiotics | (empty) 279, 0 113, 1 46 |
| probiotics | (empty) 280, 0 109, 1 49 |
| fiber_cat | (empty) 310, 0 91, 1 37 |
| has_dsq | 0 310, 1 128 |
| sci2018 | (empty) 395, 1 43 |
| has_both_assays | 0 271, 1 167 |
| age | n 436, median 63.0, IQR 53.0-71.0, range 21.0-88.0 |
| bmi | n 435, median 29.0, IQR 26.0-33.0, range 17.0-58.0 |
| pfs_days | n 163, median 487.0, IQR 100.0-853.5, range 5.0-2437.0 |
| dsq_fib | n 128, median 17.6, IQR 15.7-20.7, range 10.9-46.7 |
| dsq_sug | n 128, median 13.7, IQR 11.7-17.2, range 10.0-29.3 |
| dsq_calc | n 128, median 996.3, IQR 903.2-1106.2, range 703.2-1617.4 |

## Treatment x responder (PRJNA770295 patients)

| treatment (source) | (empty) | 0 | 1 |
|---|---|---|---|
| anti-PD1 | 0 | 59 | 111 |
| not applicable | 145 | 0 | 0 |
| other ICB | 0 | 28 | 56 |
| other systemic | 0 | 13 | 26 |

## Checks

- treatment labels not in the lookup: none
- patients with pfs_days but no pfs_event or vice versa: 0
- responder present but treated = 0: 0; treated = 1 but responder empty: 0
- 16S samples without a BioSample attribute row: 0
- sci2018 = 1 patients: 43 (with both assays: 22); Wargo aliases in ERR2162225: 43 - no key in the deposits links the two sets
- codebook: 63 populated variables, 3 empty

## Outputs
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-5-harmonised-metadata/harmonised_metadata.tsv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-5-harmonised-metadata/variable_codebook.md, variable_codebook.csv
