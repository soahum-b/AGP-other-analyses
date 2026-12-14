# sample_upf_microbiotype_export.csv - per-sample UPF and microbiotype table (AGP primary cohort, 9,127 samples)

Slim export written 2026-12-14 from `metadata/2026-12-11-25-diet-aligned-microbiotypes/agp_metadata_cohort_microbiotype_final.tsv.gz`
(reviewed NOVA key v3 through AGP_HEI_STEP = 2026-12-13-24.3) joined with `resolve/assignments_all_K.csv` (script: scratch `export_slim.py`, kept as a copy in this folder). One row per sample; blank = no FFQ / not scored.

| column | meaning |
|---|---|
| sample_name | Qiita sample ID (10317.xxxxx) |
| host_subject_id | participant ID |
| ffq_protocol | VioScreen instrument: V4, V5 or mexico-V5 (quartiles are cut within protocol) |
| nova1_pct_energy .. nova4_pct_energy | share of daily energy from NOVA groups 1-4 (step 14.3) |
| upf_pct_energy | PRIMARY exposure: % of daily energy from NOVA-4 (ultra-processed) foods |
| upf_pct_energy_excl_beverages | same, beverages excluded from numerator and denominator |
| upf_pct_grams, upf_pct_grams_excl_beverages | UPF as % of food weight (sensitivity measures) |
| upf_pct_energy_highconf, upf_pct_energy_sensitivity | key-confidence variants of the primary measure (see the step 14.3 codebook) |
| hei_total, hei_quartile_within_protocol | HEI-2010 total and its within-protocol quartile (step 24.3) |
| upf_quartile | the sample's UPF class: Q1 (lowest) .. Q4 (highest) of upf_pct_energy within ffq_protocol (step 25) |
| dmm_component, microbiotype, microbiotype_posterior | step-25 component at K*, the merged diet-aligned microbiotype label (UPF-high / UPF-low / neutral), and its posterior |
| dmm_K1 .. dmm_K10 | DMM component of the sample at every K (step 25 resolve/assignments_all_K.csv); the labels used by steps 27-29.2 and 34 |

Counts: 2,455 samples with upf_pct_energy (Q1 617, Q2 616, Q3 611, Q4 611); 6,672 without an FFQ.
Sample-level table: kept on the cluster and the Mac mirror only, not on GitHub (add `sample_upf_microbiotype_export.csv` to the rsync excludes).
