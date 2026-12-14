# notes_for_docs - MD Anderson steps 3, 3b, 4, 5, 6 (2026-12-13)

For the lead to merge into MDAnderson-analysis/README.md and METHODS_AND_RESULTS.md. Every number is copied from the step
reports named in brackets. WGS-route cohort numbers come from `metadata/2026-12-13-3-wol2-alignment/report.md` and `report_gg2.md`
(gather job 12504461, GG2 job 12504462) - see the "WGS route results" section.

## README step rows

| step | decision / action | output |
|---|---|---|
| `2026-12-13-3-wol2-alignment` | WGS route for the 192 WGS runs (25 PRJEB22893 + 167 PRJNA770295; one run per BioSample, sample id = run): bowtie2 2.4.5 `--very-sensitive` vs WoLr2, minimal gzipped SAM, `woltka classify` -> OGU table; then (`gg2_genus.py`, same folder) GG2 proxies, `greengenes2 taxonomy-from-table`, `taxa collapse` genus - the UPMC-adjuvant step 3 + 4 scripts with the manifest changed. 5-run pilot (job 12504171), array %20 (12504460), gather (12504461), GG2 (12504462) | `alignments/`, `ogu.biom`, `sample_alignment.csv`, `genus_gg2.biom/.tsv`, `taxonomy_gg2.tsv`, `sample_gg2_assignment.csv`, `report.md`, `report_gg2.md`, `pilot_and_submission.md`, codebook |
| `2026-12-13-3b-16s-deblur-gg2` | 16S route for the 439 16S runs: ERR2162225 demultiplexed by read-header alias into 43 samples (2018 cohort); forward reads of the 438 PRJNA770295 runs; `quality-filter q-score`, Deblur 150 nt (min-reads 0, min-size 2, sequence feature ids), GG2 2024.09 `filter-features` + `taxonomy-from-table` (AGP step 18 reference), `taxa collapse` genus; 481 samples (job 12507525 after two failed attempts, see decisions) | `sample_table.csv`, `demux_ERR2162225/`, `feature_table_deblur.biom`, `feature_table_gg2.biom`, `taxonomy_gg2.tsv`, `genus_gg2.biom/.tsv`, `sample_read_depth.csv`, `primer_check.csv`, `tip_diagnosis.txt`, `report.md`, `submission.md`, codebook |
| `2026-12-13-4-greengenes2-genus` | publish the two genus tables per assay (`genus_gg2_16s.tsv`, `genus_gg2_wgs.tsv`; `genus_gg2.tsv` = 16S), sample-assay table, genus overlap and same-stool Spearman check; create the project-style symlink trees `../MDAnderson-16S-analysis/` and `../MDAnderson-WGS-analysis/` for the cohort-comparison glob | `genus_gg2_16s.tsv`, `genus_gg2_wgs.tsv`, `genus_gg2.tsv`, `sample_assay.csv`, `genus_overlap.csv`, `report.md` |
| `2026-12-13-5-harmonised-metadata` | one row per sequenced sample (481 16S + 192 WGS = 673; `assay` column) with the shared vocabulary (treatment, responder, pfs_days/pfs_event, age, sex, bmi, stage, ppi, antibiotics, fiber_cat, dsq_*, sci2018 ...) from the PRJNA770295 BioSample attributes; 2018 deposits have no attributes -> empty; step-3 QC columns joined | `harmonised_metadata.tsv` (cluster), `variable_codebook.md/.csv`, `report.md` |
| `2026-12-13-6-baseline-sample` | one sample per patient per assay: the deposits hold one stool per patient and no dates, so the deposited sample is the baseline by construction (checked: no patient-assay pair with >1 sample); flags treated / on_icb / has_response / has_pfs; per-assay tables linked into the two symlink trees | `baseline_sample.tsv` (assay column), `baseline_sample_16s.tsv`, `baseline_sample_wgs.tsv`, `baseline_sample_ids_*.txt`, codebook, `report.md` |

Run order lines to add:
```
(cd 2026-12-13-3-wol2-alignment && $PY main.py --write-sbatch --pilot 5 && sbatch run.sbatch)   # then --write-sbatch (all) + sbatch; gather.sbatch; gg2_genus.py --write-sbatch && gg2.sbatch
(cd 2026-12-13-3b-16s-deblur-gg2 && $QPY main.py --write-sbatch && sbatch run.sbatch)           # $QPY = qiime2-amplicon-2024.10 python
(cd 2026-12-13-4-greengenes2-genus && $PY main.py)
(cd 2026-12-13-5-harmonised-metadata && $PY main.py)
(cd 2026-12-13-6-baseline-sample && $PY main.py)
```

## README "Results so far"

Step 3a [report.md, pilot_and_submission.md]: pilot of 5 runs (20/40/60/80/100th read-depth percentile) aligned 68.60% (SRR16554751, 5.6 M pairs),
79.39% (SRR16554755, 7.6 M), 79.25% (SRR16554742, 15.2 M), 71.09% (SRR16554776, 21.5 M) and 68.76% (SRR16554652, 32.6 M) of read pairs in
41.9-64.9 min wall (about 31 min of it loading the 68 GB index), MaxRSS 93-117 GiB. Full array 12504460: 190 tasks, all COMPLETED; gather 12504461 and GG2 12504462 COMPLETED - cohort numbers in the WGS route section below.

Step 3b [report.md]: 439 runs -> 481 samples (438 PRJNA770295 + 43 demultiplexed from ERR2162225; all 2,450,118 reads of that run carry an alias,
0 unlabelled; 24 of the 43 aliases equal a PRJEB22893 WGS sample_alias). 515F primer at read starts 0.00% in every sample (no cutadapt);
quality filter kept 97.1% of reads. Deblur: 27,495 ASVs, 13,172,518 reads; 15,244 ASVs (55.4%) are GG2 2024.09 tips carrying 13,140,710 reads
(99.76%); per-sample GG2-retained share min 97.4%, median 99.8%; median GG2 reads 23,597 (PRJNA770295) and 39,107 (ERR2162225 samples);
0 samples below 1,250 GG2 reads. Genus table 791 features (661 named; unnamed g__ 1.55% of reads); genus-level resolution 98.4% of reads.
Top genera Phocaeicola_A 19.69%, Bacteroides_H 19.01%, Faecalibacterium 5.73%, Prevotella 5.18%, Parabacteroides_B 4.84%.

Step 5 [report.md]: 673 rows, 482 patients (438 PRJNA770295 BioSamples + 44 2018 patients by alias); 167 + 24 patients with both assays; 0 patient-assay
combinations with more than one sample. PRJNA770295 coverage (n of 438): treatment 293 (anti-PD-1 170, other 123 = other ICB 84 + other systemic 39;
145 untreated), responder 293 (1: 193, 0: 100), PFS 163, age 438 (median 63), sex 438 (267 M / 171 F), BMI 435 (median 29.0; OB 181, OW 167, NL 87),
stage code 438, ppi 438 (97 yes), antibiotics 159 (46 yes), probiotics 158, fiber_cat 128, DSQ 128 (dsq_fib median 17.6 g/d), sci2018 43 (22 with both assays).
No unmapped treatment labels; pfs_days/pfs_event always paired; responder present iff treated. No deposit has best_response, OS or a stool date.

Step 6 [report.md]: 481 16S + 192 WGS patient-assay rows, no patient dropped. 16S PRJNA770295: 438 patients, 293 treated, 254 on ICB, 293 with
responder, 163 with PFS, 128 with DSQ; WGS PRJNA770295: 167 patients, 167 treated, 158 on ICB, 167 with responder, 115 with PFS, 94 with DSQ.
Calibration set 191 patients (167 BioSamples with responder, 115 with PFS; + 24 2018 alias pairs without attributes).

## WGS route results [3a report.md, report_gg2.md; jobs 12504460 (190 tasks COMPLETED), 12504461 gather 55.8 min, 12504462 GG2 4.3 min]

192 runs; bowtie2 % aligned min 32.4, p10 60.6, median 74.5, p90 81.7, max 88.6 (by group: PRJEB22893 HiSeq 2000 25 runs median 76.0%;
PRJNA770295 HiSeq 2000 75 runs 74.5%; HiSeq X 92 runs 74.0%); OGUs with reads 14,468 of 15,953; reads assigned 3,636,808,774; OGUs per run
min 598, median 2,928, max 7,154. GG2: 11,588 genomes are tips (70.42% of reads), 1,235 relabelled to a proxy (14.42%), 1,645 dropped (15.16%);
GG2-assigned share per run median 87.64%, min 56.47%; genus table 6,316 features (6,109 named; unnamed g__ 0.06%). Top genera Bacteroides_H 29.96%,
Phocaeicola_A 16.63%, Alistipes_A 4.79%, Prevotella 4.24%, Parabacteroides_B 4.11%. 3 runs below 1 M pairs kept and flagged.

Step 4 [report.md]: 16S 791 genera x 481 samples (13,140,710 reads); WGS 6,316 genera x 192 runs (3,085,466,369 reads); 678 genera in both,
113 16S-only (1.40% of mean 16S relative abundance), 5,638 WGS-only (1.75% of mean WGS relative abundance). Same-stool Spearman rho over shared
genera: 167 PRJNA770295 pairs median 0.484 (IQR 0.449-0.512, range 0.167-0.568); 24 2018 alias pairs median 0.469 (IQR 0.438-0.500). Descriptive only.

## Decisions rows

| date | decision | reason |
|---|---|---|
| 2026-12-13 | The 167 PRJNA770295 BioSamples with both a 16S and a WGS run are the calibration set between the WGS route (3a) and the 16S route (3b); the 24 2018 patients with a Wargo alias in ERR2162225 and a PRJEB22893 metagenome are a second, attribute-less pair set | same stool, two assays: per-type/genus agreement between the two `genus_gg2` tables tells how far WGS cohorts (UPMC, PRIMM) can be projected onto the 16S AGP reference |
| 2026-12-13 | ERR2162225 demultiplexed by the sample alias in the read header, not excluded | the deposit has no barcode map, but every read is labelled `Wargo.<patient>_<n>`; 43 samples, 0 unlabelled reads |
| 2026-12-13 | The 43 alias samples keep the alias (`Wargo.109865`) as sample id and SAMEA104335966 as biosample; patient_id `MDA2018-<n>` shared with the PRJEB22893 WGS run of alias `<n>` | ENA registered the whole run under one BioSample; the alias is the only per-patient key |
| 2026-12-13 | No link made between the 43 `sci2018 = 1` PRJNA770295 BioSamples and the 43 Wargo aliases | very probably the same patients, but neither deposit carries a mapping; they stay separate patient_ids |
| 2026-12-13 | 16S: forward reads only, no primer trimming | AGP/Qiita used forward reads; both deposits are primer-trimmed (515F at the start of 0.00% of reads in every sample; `primer_check.csv`) |
| 2026-12-13 | Deblur `--p-min-reads 0` (Qiita setting) instead of q2-deblur's default 10; `--p-no-hashed-feature-ids` | AGP tables come from Qiita's Deblur workflow with no cross-sample minimum and sequence ids; the GG2 plugin matches table ids to tip sequences - with hashed ids `filter-features` kept nothing (job 12507525's predecessor 12504663 failed with 'No requested tips found'); `tip_diagnosis.txt` shows 79-90% of raw forward-read 150-mers at offset 0 are exact AGP GG2 tips, reverse-complement/offset variants 0 |
| 2026-12-13 | q2-deblur needs the env's `bin` on PATH in batch jobs | first 3b job 12504235 failed with "No such file or directory: 'deblur'"; fixed in main.py and run.sbatch |
| 2026-12-13 | WoL2 parameters unchanged (16 CPU / 120 GB / 6 h, --very-sensitive) after the pilot; array %20 | pilot aligned 68.6-79.4%, 42-65 min, MaxRSS <= the cap, as UPMC |
| 2026-12-13 | WGS sample id = run accession; GG2 genus step of the WGS route kept inside the step-3 folder (`gg2_genus.py`, `report_gg2.md`); step 4 publishes both assays' genus tables | one run per BioSample; route a defined as one step; step 4 is where the other projects keep `genus_gg2.tsv` |
| 2026-12-13 | Two assays exposed as two project-style symlink trees (`MDAnderson-16S-analysis`, `MDAnderson-WGS-analysis`) rather than one pooled table | the cohort-comparison glob takes one genus table and one baseline table per project; pooling 16S and WGS profiles in one table would mix assays in one DMM/projection; the trees are symlinks only, all code and docs stay in MDAnderson-analysis |
| 2026-12-13 | `genus_gg2.tsv` inside MDAnderson-analysis/metadata/<step 4> is the 16S table | the AGP reference is 16S; the WGS table is `genus_gg2_wgs.tsv` |
| 2026-12-13 | Treatment: anti-PD1 -> anti-PD-1; 'other ICB' and 'other systemic' -> other (kept apart in treatment_detail); 'not applicable' -> '' with treated = 0 | the source does not separate anti-PD-1 + anti-CTLA-4 from other ICB; 145 Spencer 2021 patients were not on systemic therapy and have no response |
| 2026-12-13 | responder = BioSample attribute `response` (1/0) as deposited; PFS = pfs_d / pfsevent; stage = stage_all code 0/1/2 not decoded; 2018 patients' clinical fields empty | nothing is filled from the papers' text or supplements; PRJEB22893/PRJEB22894 carry no attributes |
| 2026-12-13 | Baseline = the one deposited stool per patient per assay; no patient dropped; treated / on_icb flags recorded, not applied | the deposits have one stool per patient and no dates; pre-treatment status rests on the papers' design, not on deposited data |
| 2026-12-13 | Runs below 1 M read pairs (3 WGS) and samples below 1,250 GG2 reads (0 in 16S) are flagged, not removed | the depth rule belongs to the projection step, as in AGP step 19 |

## METHODS paragraph (draft; [n] = MDAnderson step numbers)

MD Anderson sequence processing [3, 3b, 4]. The 192 shotgun runs (25 of Gopalakrishnan et al. 2018, PRJEB22893; 167 of Spencer et al. 2021,
PRJNA770295; 19,330-32,591,759 read pairs, median 9,747,020) were aligned with bowtie2 2.4.5 (`--very-sensitive`, paired) to the WoLr2 genomes
and counted per genome with Woltka, then given Greengenes2 2024.09 taxonomy by `taxonomy-from-table` (non-tip genomes relabelled to WoL2's GG2
proxy) and collapsed to genus - the procedure of the UPMC cohorts (192 runs; 74.5% of read pairs aligned at the median, range 32.4-88.6%; 87.64% of assigned reads on GG2 tips or proxies at the median; 6,316 genus-level features). The 439 16S V4 runs were processed as the AGP reference:
ERR2162225, a single multiplexed MiSeq run of the 2018 cohort, was split into 43 samples by the sample alias in its read headers; the 438
PRJNA770295 runs contributed their forward reads (primers already removed); reads were quality-filtered (PHRED >= 4), denoised with Deblur at
150 nt (min-reads 0, min-size 2, sequence ids), restricted to Greengenes2 2024.09 tips (15,244 of 27,495 ASVs, 99.76% of reads; per-sample median
99.8%) with taxonomy from the tree, and collapsed to 791 genus-level features over 481 samples. Harmonised metadata [5] took the PRJNA770295
BioSample attributes (treatment, response, PFS, age, sex, BMI, stage, PPI, antibiotics, fibre category, DSQ scores) for 438 patients; the 2018
deposits carry no attributes. Each patient has one deposited stool per assay, which is the baseline sample [6]: 481 16S and 192 WGS samples,
293 PRJNA770295 patients with a response label (170 anti-PD-1) and 163 with PFS. The 167 PRJNA770295 BioSamples sequenced by both assays (plus 24
2018 alias pairs) form the calibration set between the shotgun and amplicon routes.
