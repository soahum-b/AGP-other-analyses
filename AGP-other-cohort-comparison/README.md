# AGP-other-cohort-comparison

Cluster: `/ix1/ddavar/AGP/AGP-other-cohort-comparison/`   Local mirror: `~/Projects/AGP/AGP-other-cohort-comparison/`
Sibling: `/ix1/ddavar/AGP/AGP-analysis/` (the American Gut discovery pipeline, steps 1-33).
Manuscript-style record of this project: `METHODS_AND_RESULTS.md` (this folder; Methods per step, Results with numbers copied from the step reports, notes for the manuscript, references).

## Question

Do the microbiome structures defined in the American Gut cohort (microbiotypes / enterosignatures,
diet- and SES-linked signatures) exist in melanoma immunotherapy cohorts, and do they relate to
treatment outcome there? Each cohort is processed in its own pipeline, in the same style as
AGP-analysis; one final pipeline compares them.

Rules carried over from the earlier AGP-UPMC-bridge notes:
- a score / structure is transferred from AGP to the melanoma cohorts, never features pooled
  across cohorts into one differential-abundance analysis;
- no causal diet -> microbiome -> outcome claim; associations, replicated per cohort.

## Write scope

Everything here is written under `/ix1/ddavar/AGP/`. All source data under `/ix1/ddavar/Public_Data/`,
`/ix1/ddavar/metaphlan/`, `/ix1/ddavar/humann3_AdvUPF_all/` and `/ix1/ddavar/refs/` is read-only by
lab policy, whatever the permissions say.

## Cohorts (inventory of 2026-12-10)

| cohort | assay | source data (read-only) | n | state |
|---|---|---|---|---|
| AGP | 16S V4 150-nt Deblur, Greengenes2 | `AGP-analysis/metadata/2026-12-10-18-greengenes2/` | 9,127 | done through GG2 taxonomy |
| PRIMM (Lee et al. 2022 Nat Med; Segata lab) | shotgun, paired | `Public_Data/PRIMM/PRIMM_cleaned_FASTQ` (161 pairs, Trimmomatic-trimmed; measured host rate 0.00% - the deposit was host-filtered), `Segata_metadata.csv` (161 rows: cohort, country, ICI regimen, response; no PFS times, no patient id) | 161 | steps 1-6 done (GG2 genus table, harmonised metadata, one run = one patient provisional) |
| UPMC adjuvant melanoma (Pitts_cohort Adj_PD1_mel; 67 patients, longitudinal) | shotgun, paired | `Public_Data/UPF_Adj_Mel_Met_Fastqs` (208 pairs); metadata `/ix1/ddavar/soahum_metagenome/` (master patient table 619 patients, MFID->patient/time point map, FFQ/NOVA table for 200 patients); MetaPhlAn 4.2.6 mpa_vJan25 table `/ix1/ddavar/metaphlan/merged_abundance_table_adj_050726.txt`; HUMAnN 3 `/ix1/ddavar/humann3_AdvUPF_all/joined_tables*` | 208 (67 patients) | steps 1-6 done; responder = PI-adjudicated RFS-24 (step 5.2: 48 R / 14 NR / 5 unlabelled) |
| UPMC advanced melanoma (Adv_PD1_CTLA4_mel 65, Adv_PD1_mel 47, Adv_PD1_LAG3_mel 28 patients, longitudinal) | shotgun, paired | `Public_Data/UPF_Adv_Mel_Met_Fastqs/raw` (454 pairs); same metadata folder + MAG workflow in `out/`; MetaPhlAn table `merged_abundance_table_05.07.26.txt`; HUMAnN as above | 454 (140 patients) | steps 1-6 done; responder = PI-adjudicated PFS-12 (step 5.2: 86 R / 49 NR / 5 unlabelled); FFQ NOVA-4 share for all 140 |
| MD Anderson (Gopalakrishnan 2018; Spencer 2021) | 16S V4 (EMP primers, MiSeq 2x250) + shotgun | on disk: `Public_Data/MDAnderson/raw_Fastqs` = 25 WGS runs ERR2162200.. (ENA PRJEB22893). To fetch: SRA **PRJNA770295** (Spencer 2021: 438 baseline stools, 111 metagenomes, 16S; the 2018 16S runs PRJEB22894 are reported to be filed there too) | 481 16S samples (482 patients) + 192 WGS runs | steps 1-6 done (2026-12-13): WGS route WoLr2/Woltka/GG2, 16S route Deblur/GG2; two assay trees `MDAnderson-16S-analysis/`, `MDAnderson-WGS-analysis/`; 191 same-stool 16S/WGS pairs = calibration set |

## The shared namespace: Greengenes2 2024.09

16S ASVs and shotgun reads meet in one taxonomy only through Greengenes2: its tree carries both the
V4 ASVs (AGP) and the WoL2 genomes. Verified 2026-12-10: all 12,283 genome tips of the GG2 2024.09
taxonomy are WoL2 genome IDs (none from WoL r1 only); 3,670 of WoL2's 15,953 genomes have no GG2 tip
and are mapped to a proxy through WoL2's `taxonomy/gg2/wol2gg.tsv`. So every shotgun cohort runs
**bowtie2 (module 2.4.5, the index's build version) --very-sensitive against WoLr2 -> Woltka OGU table
-> `qiime greengenes2 taxonomy-from-table` (same command as AGP step 18) -> genus**.
MetaPhlAn 4 / HUMAnN 3 profiles are used *within* shotgun cohorts (species, pathways) and as a check,
not as the bridge: their NCBI-style names (`p__Firmicutes`) do not map one-to-one onto GG2's GTDB-220
names with disambiguation suffixes (`p__Bacillota_A_368345`, `g__Bacteroides_H_857956`).

Alternatives considered and rejected for the bridge: Kraken2/Bracken on WoL2 (k-mer classifier,
genome-level over-calling, different detection profile from the published WoL/GG2 route),
minimap2 short-read mode (fewer reads mapped at lower identity). Cost of bowtie2 at 16 CPU / 80 GB,
~1.5 h per sample: ~20,000 SU-h for all 848 shotgun samples against ~256,000 SU-h remaining on the
`ddavar` htc allocation (sshare, 2026-12-10). Timing is confirmed on 5 PRIMM samples before any full array.

## Layout

```
AGP-other-cohort-comparison/
├── README.md                     this file
├── lib/                          shared code: codebook/main.py (same as AGP-analysis), submit.sh
├── reference/wol2/               WoL2 bowtie2 index (93 GB), genome list, length map, wol2gg.tsv, checksums, provenance.md
├── PRIMM-analysis/               metadata/{raw,<step>}, scp/<dated-numbered-step>/main.py, scp/lib -> ../../lib
├── UPMC-adjuvant-analysis/
├── UPMC-advanced-analysis/
├── MDAnderson-analysis/          both assays; step 4 publishes genus_gg2_16s.tsv and genus_gg2_wgs.tsv, step 6 baseline_sample_{16s,wgs}.tsv
├── MDAnderson-16S-analysis/      symlink tree (metadata/<step-4>/genus_gg2.tsv -> ..._16s.tsv, <step-6>/baseline_sample.tsv -> ..._16s.tsv): MD Anderson 16S as a cohort of its own
├── MDAnderson-WGS-analysis/      symlink tree, same pattern, WGS tables (cluster; not mirrored on the Mac)
├── cohort-comparison/            steps 1-4 (2026-12-14): DMM assignment + t-UMAP projection onto the AGP reference, response by microbiotype with random-effects meta, MMUPHin + leave-one-cohort-out ML, 16S/WGS assay calibration
├── lib/rerun_after_adjudication.sh   chains UPMC 5.2 -> 6 -> cohort-comparison 1 -> 2 -> 3 (afterok) after a new adjudication round (cluster only; DRY_RUN=1 prints the commands)
├── */RERUN_AFTER_ADJUDICATION.md  identical copies in UPMC-adjuvant-analysis/, UPMC-advanced-analysis/, cohort-comparison/: where the adjudication lives, the command sequence, what to check, the METHODS paragraph
└── METHODS_AND_RESULTS.md        manuscript-style record of the whole project (added 2026-12-14)
```
The cohort-comparison steps glob `*-analysis/metadata/*-4-greengenes2-genus/genus_gg2.tsv` and `*-analysis/metadata/*-6-baseline-sample/baseline_sample.tsv` per project; the parent `MDAnderson-analysis/` tree is skipped (its `genus_gg2.tsv` is the 16S table and would double-count).

Every `*-analysis` pipeline carries a `METHODS_AND_RESULTS.md` - a manuscript-style record updated after each cluster run, with every number citing its step report - and follows the AGP-analysis conventions (one decision per dated, numbered
step; `main.py` run from inside its folder; outputs in `metadata/<same name>/` with report.md and a
codebook; decisions recorded in that pipeline's README) and ends with the same three deliverables:

| file | content |
|---|---|
| `genus_gg2.biom` | counts per GG2 genus per sample (GG2 2024.09 names, suffixes kept) |
| `sample_qc.csv` | sample, raw read pairs, after trimming, after host removal, aligned to WoL2, GG2-assigned fraction |
| `metadata_harmonised.tsv.gz` | fixed minimal schema: sample, subject, cohort, assay, timepoint, treatment, response, pfs_days, progression_event, plus cohort-specific columns kept with a prefix |

## Shotgun recipe (one lib step template, applied per cohort)

1. register inputs (FASTQ inventory + cohort metadata, checksums where feasible)
2. host removal: bowtie2 against GRCh38 (`/ix1/ddavar/refs/hg38/GRCh38_noalt_as`, existing lab index), `--un-conc-gz` keeps non-host pairs; QC table
3. WoLr2 alignment: bowtie2 2.4.5 `--very-sensitive`, SAM compressed; 5-sample timing array first, then the rest with measured resources
4. Woltka `classify` -> OGU (genome) table; `wol2gg.tsv` proxy for genomes without a GG2 tip
5. Greengenes2 `taxonomy-from-table` (2024.09) -> genus collapse -> `genus_gg2.biom`
6. link existing MetaPhlAn / HUMAnN tables (UPMC) or run MetaPhlAn 4.2.6 with the lab DB (PRIMM, MDA)
7. harmonised metadata + `sample_qc.csv`

## Results so far (2026-12-14; numbers in `cohort-comparison/README.md` and `METHODS_AND_RESULTS.md`)

1,041 patients placed on the AGP reference (67 + 140 + 161 + 481 16S + 192 WGS). Response is not enriched in UPF-depleted communities (cohort set S1, 651 labelled patients: pooled OR 1.17 at K = 2, 1.22 at K = 4, 0.97 at K = 10; dichotomised UPF-pole score 1.36, 0.95-1.95); six of 58 component meta-analyses reach nominal p < 0.05, none surviving the number of tests; PFS pooled HR 0.32-1.19, all p > 0.26. MMUPHin leaves a cohort/assay effect when 16S and shotgun cohorts share a table (PERMANOVA R2 0.187 -> 0.043), finds no supported discrete structure (prediction strength < 0.55 for K >= 3), and leave-one-cohort-out random forests are at chance (AUC 0.43-0.61). The 16S and WGS profile of the same stool receive the same AGP component in 86.9% of pairs at K = 2 but 40.8% at K = 10; the K >= 8 collapse of the shotgun cohorts into MT6 + MT7 is predominantly an assay artefact (verdict MIXED, predominantly assay), so per-component claims for shotgun cohorts at K >= 8 wait for a 16S-calibrated mapping.

## Projection of the cohorts onto the American Gut reference

The AGP pipeline defines the microbiotypes (DMM on Greengenes2 genus counts, step 23; resolution chosen by the UPF
projection, step 25) and keeps the fitted model. Every cohort here is *scored* with that model - posterior per component,
merged to the final UPF-high / UPF-low / neutral types - never refitted or pooled. Within each cohort the type is related
to response, PFS and irAE; per-type odds ratios for response are pooled across cohorts by random-effects meta-analysis
(McCulloch et al. 2022). Diet projection is possible where diet data exist (UPMC advanced: NOVA-4 share for 140 patients;
PRIMM: requested from the authors; MD Anderson: dietary-screener fibre variables only; UPMC adjuvant: none). Each cohort is
also placed, alone, on the AGP t-SNE/Phenograph map by nearest neighbours in genus space. The full explanation, with the
16S-vs-shotgun caveat and the McCulloch machine-learning sequence planned for `cohort-comparison/`, is in
`../AGP-analysis/METHODS_AND_RESULTS.md`, section "Analytical design".

## Decisions (recorded as made)

| date | decision | reason |
|---|---|---|
| 2026-12-10 | Project name `AGP-other-cohort-comparison`; one pipeline folder per cohort plus `cohort-comparison` | user's structure; keeps each cohort reproducible on its own |
| 2026-12-10 | Bridge taxonomy = Greengenes2 2024.09 via Woltka/WoL2 for shotgun; MetaPhlAn/HUMAnN within-cohort only | the only reference built for both assays; name mismatch otherwise (see above) |
| 2026-12-10 | Woltka 0.1.7 installed into `redbiom_env` (no new env); bowtie2 from the `bowtie2/2.4.5` module | small pure-Python tool; module costs no quota; index built with 2.4.5 |
| 2026-12-10 | PRIMM host removal is redone in the pipeline | the earlier bowtie2 job left no output; "cleaned" reads are trimmed only |
| 2026-12-10 | PRIMM host removal dropped again after measurement (step 2): host rate 0.00% median, 0.03% max | the deposited reads were host-filtered before submission; the rate is carried as a QC covariate |
| 2026-12-13 | Shared harmonised-metadata vocabulary (step 5 of every cohort): treatment anti-PD-1 / anti-PD-1 + anti-CTLA-4 / other (+ `treatment_detail`), responder 1/0 as the source defines it, PFS/OS days + event, sex M/F, 1/0 flags; fields a source lacks stay empty and are listed, never filled from a publication; patient-level tables stay on the cluster (PRIMM, public, is mirrored) | one column set for all cohorts; the Mac mirror is destined for GitHub |
| 2026-12-13 | **Responder definition (user decision 2026-12-13):** comparisons use responders vs non-responders among all labelled patients, one sample per patient (the earliest stool), with NO pre-treatment restriction; the strict pre-treatment set (stool <= 0 d: 3 adjuvant, 16 advanced) is a sensitivity row only. UPMC responder = the PI-adjudicated columns `Response_RFS_24_Diwakar` / `Response_PFS_12_Diwakar` (step 5.2; 48 R / 14 NR and 86 R / 49 NR), landmark labels kept as `responder_landmark`; PRIMM = `Study_Clin_Response` (91 / 70); MD Anderson = deposited `response` (16S 193 / 100; WGS 106 / 61) | time-point labels count stools from enrolment, not from treatment start (`Sample1#` is a median 40-44 d after start), so a strict pre-treatment rule keeps 3 of 67 and 16 of 140 UPMC patients; the adjudicated columns label 62 / 135 patients where the landmark columns label 44 / 131 |
| 2026-12-13 | MD Anderson enters the comparison as two cohorts (16S, WGS) through symlink trees; the 191 same-stool pairs calibrate the shotgun-to-16S transfer (cohort-comparison step 4) | same patients by two assays; pooling the assays in one table would mix measurements in one DMM / projection |
| 2026-12-13 | A new adjudication round is applied by re-running UPMC 5.2 -> 6 -> cohort-comparison 1 -> 2 -> 3 (`lib/rerun_after_adjudication.sh`; `RERUN_AFTER_ADJUDICATION.md`); step 5.2 snapshots the previous round to `previous/<timestamp>/` | the label propagates through `baseline_sample.tsv` without code changes; every round stays on disk |
| 2026-12-14 | Response conclusions are quoted from cohort set S1 (three shotgun cohorts + MDAnderson-16S); all-five pooling double-counts the 191 MD Anderson patients | same patients by two assays (cohort-comparison step 4) |
