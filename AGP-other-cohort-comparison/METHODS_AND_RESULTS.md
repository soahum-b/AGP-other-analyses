# AGP-other-cohort-comparison - Methods and Results (working draft)

Manuscript-style record of the melanoma-cohort pipelines (UPMC adjuvant, UPMC advanced, PRIMM, MD Anderson) and of the
cross-cohort comparison against the American Gut reference, kept in step with the cluster runs. Every number is taken from a
step report (`<project>/metadata/<step>/report.md`; the project and step are named in brackets, e.g. [UPMC-adj 5.2], [MDA 3b],
[cc 4] for `cohort-comparison` step 4) and every parameter from the corresponding `scp/<step>/main.py`; the decisions tables of the
project READMEs give the reasons. Created 2026-12-14 from the step reports and the `notes_for_docs.md` of each step (all steps run
on 2026-12-13 / 2026-12-14; cohort-comparison final jobs 12508716, 12508717, 12508718, 12508782). The AGP reference itself is
documented in `../AGP-analysis/METHODS_AND_RESULTS.md`; its microbiotype numbers quoted here are from the reviewed-NOVA-key run of
2026-12-13 (AGP steps 14.3 / 24.3, `tail-chain3`).

---

## Methods

### Design and the transfer rule

The question is whether the community structures defined in the American Gut cohort - the Dirichlet-multinomial (DMM) microbiotypes
of AGP step 23, their UPF-aligned resolution and labels (step 25), the UPF direction of each component (step 29) and the t-UMAP map
(step 26) - exist in melanoma immunotherapy cohorts and relate to treatment outcome there. The AGP structure is **transferred**
(saved DMM fits, saved uwot model) and never refitted on, or pooled with, patient data; AGP samples never enter a model together with
patient samples. Each cohort is processed in its own pipeline to three deliverables in one taxonomic namespace (Greengenes2 2024.09
genus counts, a sample-QC table, harmonised metadata), and one pipeline (`cohort-comparison`) reads those deliverables.

### The shared taxonomic namespace

16S V4 amplicon sequence variants (AGP, MD Anderson 16S) and shotgun reads (UPMC, PRIMM, MD Anderson WGS) meet in one taxonomy
through Greengenes2 2024.09 (McDonald et al. 2024), whose tree carries both the V4 ASVs and the Web of Life release 2 (WoLr2) genomes.
All 12,283 genome tips of the GG2 2024.09 taxonomy are WoLr2 genome identifiers; 3,670 of WoLr2's 15,953 genomes have no GG2 tip and are
mapped to a proxy through WoLr2's `taxonomy/gg2/wol2gg.tsv`. Shotgun cohorts were therefore aligned with bowtie2 2.4.5 `--very-sensitive`
(Langmead & Salzberg 2012) against WoLr2, counted per genome with Woltka 0.1.7 (Zhu et al. 2022), given GG2 taxonomy with
`qiime greengenes2 taxonomy-from-table` (the command of AGP step 18) after relabelling non-tip genomes to their proxy, and collapsed at
genus with `qiime taxa collapse --p-level 6` (the AGP step-21 command). Genomes with neither a tip nor a proxy were dropped from the GG2
table and the per-sample GG2-assigned fraction is carried as a covariate. MetaPhlAn 4 / HUMAnN 3 profiles, where they exist (UPMC), are
within-cohort tools only, because their NCBI-style names do not map one-to-one onto GG2's GTDB-220 names with disambiguation suffixes.

### PRIMM (Lee et al. 2022; shotgun, 161 runs)

Reads: `Public_Data/PRIMM/PRIMM_cleaned_FASTQ` (161 Trimmomatic-trimmed pairs, 550.1 GB) with the deposited clinical table
(`Segata_metadata.csv`). Step 1 inventoried the pairs and joined them to the table by ENA run accession [PRIMM 1]. Step 2 measured the
human-read fraction on the first 2 M pairs of every sample (bowtie2 vs GRCh38) and counted read pairs; nothing was filtered [PRIMM 2].
Step 3 aligned all pairs to WoLr2 and produced the OGU table (array of 161 tasks, 16 CPU / 100 GB; gather as its own batch job)
[PRIMM 3]; step 4 produced the GG2 genus table [PRIMM 4]. Step 5 harmonised the deposited fields to the shared vocabulary (treatment
anti-PD-1 / anti-PD-1 + anti-CTLA-4 / other with `treatment_detail`; responder 1/0 as the source defines it; fields the deposit lacks
left empty and listed, never filled from the publication) [PRIMM 5]. Because the deposit carries no patient identifier, time point or
date, step 6 kept all 161 runs under the explicit, provisional assumption that each run is one patient's baseline stool
(`patient_id = sample_id`, `patient_id_assumed = 1`) [PRIMM 6].

### UPMC adjuvant and UPMC advanced (laboratory shotgun metagenomes; 208 and 454 runs)

Step 1 registered every FASTQ pair of the two cohorts (`Public_Data/UPF_Adj_Mel_Met_Fastqs`, `UPF_Adv_Mel_Met_Fastqs/raw`) and joined
them through the MFID to patient, time point and stool date and to the master patient sheet (`Master_patient_metadata_DH_01.26.26.csv`)
[UPMC-adj 1, UPMC-adv 1]. Step 2 measured the host fraction on the first 2 M pairs and the read-pair count [2]; step 3 ran the WoLr2
alignment and Woltka (16 CPU / 120 GB per task after the pilot) [3]; step 4 the GG2 genus table [4]. Step 5 harmonised the metadata to the
shared vocabulary, one row per sequenced run, with the sequencing batch (the `pGTSH<n>d<date>` part of the file name; five library dates
2022-2025) and the days from the start of the primary regimen to stool collection derived from the file names and the regimen start date;
the responder flag of step 5 is the source's landmark column (`Response_24_months` adjuvant, `Response_12_months` advanced; Censored ->
empty) [5]. Step 5.2 re-derived `responder` from the PI-adjudicated columns of the master sheet (`Response_RFS_24_Diwakar`,
`Response_PFS_12_Diwakar`; leading digit 1/0; `pending` / `N_A` -> unlabelled), kept the landmark label as `responder_landmark`,
records the sheet's path, SHA-256 and modification time, and snapshots the previous round to `previous/<timestamp>/` on re-run [5.2].
Step 6 selected one sample per patient: re-sequenced stools (same MFID with `P<n>` / `repeat` tags) collapsed to the run with the most
read pairs, then the earliest stool per patient, with a `baseline_strict` flag (collected at or before the regimen start) and window
flags (<= 7 / 14 / 30 / 60 / 90 d) [6]. **Responder definition (user decision 2026-12-13):** all response comparisons use responders
versus non-responders among all labelled patients, one sample per patient (the earliest stool), with no pre-treatment restriction; the
strict pre-treatment set (3 adjuvant, 16 advanced patients) is a sensitivity row only.

**Adjudicated endpoints (from `RERUN_AFTER_ADJUDICATION.md`, section 4).** Treatment response in the UPMC cohorts was defined by the
investigator-adjudicated landmark endpoints recorded in the master patient sheet: recurrence-free status at 24 months after the start of
adjuvant anti-PD-1 therapy (`Response_RFS_24_Diwakar`) for the adjuvant cohort and progression-free status at 12 months after the start
of first-line therapy (`Response_PFS_12_Diwakar`) for the advanced cohort, coded 1 (responder) or 0 (non-responder); annotated entries
were reduced to their leading digit and entries marked pending or not available were left unlabelled and excluded from response models
while remaining in all descriptive tables. Among the sequenced patients this labelled 48 responders and 14 non-responders of 67 adjuvant
patients (5 unlabelled) and 86 responders and 49 non-responders of 140 advanced patients (5 unlabelled). The unadjudicated landmark
columns of the same sheet (`Response_24_months`, `Response_12_months`; responder / non-responder / censored) label 35 / 9 (23 censored)
and 86 / 45 (9 censored) patients; relative to them, adjudication reclassified 4 adjuvant and 5 advanced responders as non-responders,
assigned a label to 18 adjuvant and 6 advanced previously censored patients, and moved no patient from non-responder to responder. The
unadjudicated landmark label is retained as `responder_landmark` and all response analyses are repeated with it as a sensitivity
analysis. PRIMM response is the depositors' clinical response (`Study_Clin_Response`) and is unaffected [UPMC-adj 5.2, UPMC-adv 5.2].

### MD Anderson (Gopalakrishnan et al. 2018; Spencer et al. 2021; 16S V4 and shotgun)

Step 1 harvested the ENA run tables and BioSample attributes of PRJEB22893 (25 WGS runs), PRJEB22894 (one multiplexed 16S run) and
PRJNA770295 (438 human 16S + 167 human WGS runs; mouse runs excluded) [MDA 1]; step 2 located every human run on disk and verified it
(ENA MD5 for ENA copies, read count against ENA for SRA-toolkit dumps) [MDA 2]. The 192 shotgun runs (25 PRJEB22893 + 167 PRJNA770295;
19,330-32,591,759 read pairs, median 9,747,020) went through the WoLr2 / Woltka / GG2 route of the UPMC cohorts (sample id = run
accession; `gg2_genus.py` inside the step-3 folder) [MDA 3]. The 439 16S V4 runs were processed as the AGP reference: ERR2162225, a single
multiplexed MiSeq run of the 2018 cohort, was split into 43 samples by the sample alias in its read headers; the 438 PRJNA770295 runs
contributed their forward reads (primers already removed; 515F at the start of 0.00% of reads); reads were quality-filtered (PHRED >= 4),
denoised with Deblur at 150 nt with Qiita's settings (`--p-min-reads 0`, `--p-min-size 2`, sequence feature ids - hashed ids defeat the GG2
tip match), restricted to Greengenes2 2024.09 tips with `filter-features` and given taxonomy from the tree, and collapsed to genus [MDA 3b].
Step 4 published the two genus tables per assay (`genus_gg2_16s.tsv`, `genus_gg2_wgs.tsv`) and created the project-style symlink trees
`MDAnderson-16S-analysis/` and `MDAnderson-WGS-analysis/` so that the cohort comparison treats the two assays as two cohorts [MDA 4].
Harmonised metadata took the PRJNA770295 BioSample attributes (treatment, response, PFS, age, sex, BMI, stage, PPI, antibiotics, fibre
category, DSQ dietary-screener scores) for 438 patients; the 2018 deposits carry no attributes and nothing was filled from the papers
[MDA 5]. Each patient has one deposited stool per assay and no date, so the deposited sample is the baseline by construction and
`baseline_strict` is not assessable (coded missing, never 0) [MDA 6]. The 167 PRJNA770295 BioSamples sequenced by both assays, plus 24
2018 patients matched through the deposit alias, form the 191-pair calibration set between the shotgun and amplicon routes.

### Cohort comparison, step 1: assignment to the AGP reference [cc 1]

Each cohort's one-sample-per-patient table (UPMC adjuvant 67, UPMC advanced 140, PRIMM 161, MD Anderson 16S 481, MD Anderson WGS 192)
was placed on the AGP reference without refitting. GG2 genus counts were mapped onto the AGP step-23 feature sets (primary: 276 lineages
+ `other`; `noabx`: 272 + `other`), everything else pooled as `other`. Posterior component memberships were computed under the saved
DMM fits (DirichletMultinomial 1.50.0 `predict`) at K = 2, 4, 8 and 10 on counts rescaled to the AGP median genus depth (11,925 primary /
11,948 `noabx`), with native-depth posteriors, the modal component over 25 multinomial re-draws at AGP depth and the Jensen-Shannon
nearest centroid as robustness checks; log2(ppm + 1) profiles were projected onto the saved step-26 t-UMAP (uwot 0.2.4 `umap_transform`).
Both AGP references were mapped: the primary fit carries the step-29 UPF directions and the t-UMAP, the `noabx` fit the step-25
UPF-high / UPF-low / neutral labels (which exist only in that resolution; the merge map file and its modification time are recorded).
A continuous UPF-pole score (`upf_pole_noabx` = log-evidence of the UPF-low prototype MT3 minus that of the UPF-high prototype MT2 under
the `noabx` K = 10 fit; a primary-fit analogue; a Jensen-Shannon twin) was added as the substitute for the labels in cohorts where a label
group is empty.

### Cohort comparison, step 2: response by microbiotype [cc 2]

Within each cohort the odds of response for patients whose stool fell in a given group versus the rest were estimated from the 2 x 2
table with Woolf 95% CIs and Fisher's exact test (0.5 added to every cell of a table with a zero cell), for every DMM component (both
fits, K = 2, 4, 8, 10), for the step-29 UPF direction of the patient's component (K = 2, 4, 10), for the step-25 labels and for the
UPF-pole score (dichotomised at 0 and per SD in a logistic model). Per-group odds ratios were pooled across cohorts by DerSimonian-Laird
random-effects meta-analysis (hand-coded, cross-checked against metafor::rma to 4.4e-15; a cohort enters a pooled estimate only when it
has patients in both groups), with forest plots per grouping. Progression-free survival was modelled with Cox regression where times
exist (UPMC, MD Anderson). The strict-baseline set is a sensitivity row. Labelled patients: UPMC adjuvant 62 (48 R / 14 NR), UPMC
advanced 135 (86 / 49), PRIMM 161 (91 / 70), MD Anderson 16S 293 (193 / 100), MD Anderson WGS 167 (106 / 61). Because the two MD Anderson
cohorts are the same patients, response conclusions are quoted from cohort set S1 of step 4 (three shotgun cohorts + MDAnderson-16S);
the all-five pooling is shown for completeness only.

### Cohort comparison, step 3: MMUPHin and leave-one-cohort-out learning [cc 3]

As a batch-aware check without the AGP reference, the five cohorts' GG2 genus tables were merged (6,617 genera x 1,041 patients; 2,757
genera with prevalence >= 10%) and adjusted with MMUPHin 1.22.0 `adjust_batch` (Ma et al. 2022; batch = cohort, unsupervised, no
covariate - protecting `responder` would encode cohort response rates). Bray-Curtis PERMANOVA on cohort and on response was run before
and after adjustment, and `discrete_discover` (K = 2..10, adjusted and unadjusted) tested for supported discrete structure. A
leave-one-cohort-out random forest (scikit-learn 1.4.2, 1,000 trees, class-balanced; impurity importance) on CLR genus profiles -
unadjusted, MMUPHin-adjusted and on the AGP feature set - predicted response in each held-out cohort, the sibling MD Anderson assay never
training for a held-out MD Anderson cohort; within-cohort cross-validation was run for reference.

### Cohort comparison, step 4: assay calibration on the 191 MD Anderson pairs [cc 4]

Because the AGP reference is 16S-defined and three of the five cohorts are shotgun, the transfer was calibrated on the 191 MD Anderson
stools sequenced by both assays: agreement of the assigned AGP component (percent, Cohen's kappa, cross-tabulations) at K = 2 / 4 / 8 /
10 for both fits; t-UMAP displacement between the two assays of one stool against the distance between random AGP pairs and the
nearest-AGP-neighbour distances; component shares of paired 16S, paired WGS, all MD Anderson and pooled UPMC + PRIMM profiles against
AGP, with the "edge" share (components in which the pooled UPMC + PRIMM cohorts exceed twice their AGP share) decomposed into a cohort
part (16S - AGP) and an assay part (WGS - 16S). The verdict rule was fixed before the numbers were seen: ASSAY artefact if the paired-16S
edge share is <= 1.5x AGP's and the paired-WGS edge share > 2x; COHORT property if both > 2x; otherwise MIXED, with the decomposition
carrying the information. The step also pools the step-2 odds ratios by cohort set (S0 three shotgun cohorts; S1 = S0 + MDAnderson-16S;
S2 = S0 + MDAnderson-WGS; S3 all five), including the continuous pole score.

### Cohort comparison, step 5: assignment to the enzyme microbiotypes [cc 5]

Because the enzyme microbiotypes were fitted on PICRUSt2 EC counts of AGP 16S ASVs, the cohorts were placed through genus-level EC copy numbers: for each of 2,925 Greengenes2 genera the abundance-weighted mean copy number per genome of every scoreable mucin-core, host-glycan and LPS EC was computed over AGP's normalised ASV abundances (ASV count / predicted 16S copies, NSTI <= 2) and EC_predicted, together with the genus's effective 16S copy number and total EC copies. A cohort sample's EC vector was its genus composition (read shares for the shotgun cohorts; 16S reads divided by the genus copy number for MD Anderson 16S) times these copy numbers (median coverage UPMC-adjuvant 99.4 %, UPMC-advanced 99.5 %, PRIMM 99.7 %, MDAnderson-16S 100.0 %, MDAnderson-WGS 99.0 %), scaled to the AGP median set total and assigned to the saved Dirichlet-multinomial fits by the posterior P(k | x) proportional to pi_k Gamma(A_k) / Gamma(n + A_k) prod_j Gamma(x_j + alpha_kj) / Gamma(alpha_kj), which reproduced the AGP samples' own labels from their ASV-level counts (99.6-100.0 %). The genus-level shortcut was calibrated on AGP itself (ASV table aggregated to genus: agreement core_K2 94 %, core_K4 82 %, core_K8 72 %, core_K14 66 %, broad_K6 78 %, broad_K8 74 %, broad_K13 68 %, lps_K4 96 %, lps_K14 93 %; step-21 genus reads / copy number: 93 %, 78 %, 67 %, 62 %, 74 %, 70 %, 62 %, 89 %, 82 %) and on the 191 MD Anderson stools sequenced by both assays (91 %, 80 %, 61 %, 59 %, 72 %, 77 %, 61 %, 75 %, 62 %).

### Cohort comparison, step 6: response by enzyme microbiotype [cc 6]

Responders and non-responders (the step-2 labels and sample selection: one earliest stool per patient, adjudicated UPMC labels, all labelled patients; strict pre-treatment stools as sensitivity) were compared across the enzyme microbiotypes of step 5 (core K = 2 / 4 / 8 / 14, broad K = 6 / 13, LPS K = 4 / 14): per cohort Fisher exact tests with Woolf odds ratios and Benjamini-Hochberg within clustering; pooled logistic regression with cohort as a fixed effect on set S1 (three shotgun cohorts + MD Anderson 16S; ALL5 for completeness); DerSimonian-Laird meta-analysis of the per-cohort log odds ratios for components informative in >= 3 cohorts (checked against metafor); the UPF-enriched enzyme clusters of the AGP analysis (broad K6 EM6, broad K8 EM7) versus the rest; and the inferred mucin-core, mucin-broad and LPS scores by response (Mann-Whitney per cohort; pooled logistic odds per within-cohort SD). The step-5 calibration verdict is carried on every row.

### Software

bowtie2 2.4.5 (HTC module), Woltka 0.1.7 and pandas in `redbiom_env`; QIIME 2 2024.10.1 with q2-greengenes2 2024.1 and q2-deblur
(`qiime2-amplicon-2024.10`); R 4.5.0 with DirichletMultinomial 1.50.0, uwot 0.2.4, vegan, metafor and MMUPHin 1.22.0 (user library; the
`meta` package could not be installed - xml2 / libiconv - and metafor is the cross-check); scikit-learn 1.4.2. SLURM on the Pitt HTC
cluster; every batch step writes its `run.sbatch` from `main.py --write-sbatch`.

---

## Results

### Cohort pipelines

**PRIMM.** All 161 clinical records matched a FASTQ pair (PRIMM-NL 55, PRIMM-UK 53, Leeds 41, Barcelona 12; anti-PD-1 97, anti-PD-1 +
anti-CTLA-4 53, anti-CTLA-4 monotherapy 11) [PRIMM 1]. The host-read rate was 0.000% at the median and 0.030% at most, so the deposited
reads had been host-filtered; depth ranged 4.1-100.3 M pairs (median 18.5 M) [PRIMM 2]. bowtie2 aligned a median 70.9% of pairs to WoLr2
(range 52.2-86.0%); Woltka assigned 5.30 x 10^9 pairs to 14,788 genomes, a median 3,696 genomes per sample [PRIMM 3]. Of those genomes
11,791 are GG2 tips (79.6% of reads), 1,260 were relabelled to a proxy (10.1%) and 1,737 dropped (10.3%); per-sample GG2-assigned fraction
median 90.4%, minimum 47.1%; 6,385 genus-level features, led by *Escherichia* 7.9%, *Bifidobacterium* 7.3%, *Bacteroides_H* 6.6%,
*Blautia_A* 6.6%, *Collinsella* 6.1% [PRIMM 4]. Harmonised metadata hold 161 runs with responder (`Study_Clin_Response`) 91 / 70 and
PFS-360 responder 74 / 85 (2 empty; 16 study responders are PFS-360 non-responders); patient id, dates, survival times, age, sex, BMI,
medication and diet are absent from the deposit [PRIMM 5]; all 161 runs are kept as provisional one-run-one-patient baselines [PRIMM 6].

**UPMC adjuvant.** 208 pairs (606.4 GB) from 67 patients (median 3 stools per patient, max 10), all mapped to the master sheet [1]. Host
fraction median 0.02%, max 6.47% (2 samples above 1%); read pairs median 19.4 M (min 1.03 M) [2]. 208 of 208 aligned (median 73.4%;
median 3,002 OGUs) [3]; GG2-assigned fraction median 89.51%, min 60.55%; 6,338 genus-level features [4]. Harmonised metadata: 208 samples,
67 patients, 205 stools (6 rows re-sequencing of 3 stools); anti-PD-1 65, other 2; landmark responder 35 / 9 (23 censored);
recurrence-free survival (16 events) and OS (8 deaths) for all; ADI/SDI for 61; no FFQ; stool at or before regimen start in 3 of 208
samples (`Sample1#` median 44 d after start, range -17 to 1393); batches pGTSH10d20221212 112, pGTSH18d20250919 41, pGTSH15d20221212 27,
pGTSH14d20240603 18, pGTSH10d20230615 10 [5]. Adjudicated responder 48 / 14 / 5 unlabelled (raw values `1` 48, `0` 14, `pending` 4,
`N_A` 1); landmark R -> adjudicated R 31 / NR 4; landmark NR -> NR 9; landmark unlabelled -> R 17 / NR 1 / unlabelled 5 [5.2]. One sample
per patient: 3 runs collapsed, 205 stools, 67 patients; earliest stool median 44 d after start (IQR 8-149); time point 1 for 63 patients;
strict baseline 3 patients; <= 7 d 16, <= 30 d 30, <= 90 d 41, all 67 (62 labelled) [6].

**UPMC advanced.** 454 pairs (1,326.5 GB) from 140 patients (Adv_PD1_CTLA4_mel 65, Adv_PD1_mel 47, Adv_PD1_LAG3_mel 28; median 3 stools,
max 14); FFQ with NOVA-4 share for all 140 (median 15.9% of weight, IQR 9.2-28.2) [1]. Host fraction median 0.02%, max 3.14%; read pairs
median 20.2 M, 5 samples below 1 M [2]. 454 of 454 aligned (median 72.0%, min 3.8%; median 3,240 OGUs) [3]; GG2 fraction median 89.38%,
min 61.68%; 6,475 genus-level features [4]. Harmonised metadata: 454 samples, 140 patients, 435 stools (29 rows re-sequencing of 10
stools; MF0450 has 12 runs); anti-PD-1 + anti-CTLA-4 66, anti-PD-1 37, other 37 (27 anti-PD-1 + anti-LAG-3); landmark responder 86 / 45
(9 censored); PFS (58 events) and OS (33 deaths) for all; ADI/SDI 124; stool at or before regimen start in 16 of 454 samples (`Sample1#`
median 40 d after start, range -51 to 1613); batches pGTSH10d20221212 262, pGTSH18d20250919 58, pGTSH14d20240603 56, pGTSH10d20230615 42,
pGTSH15d20221212 36 [5]. Adjudicated responder 86 / 49 / 5 unlabelled (raw `1` 86, `0` 48, `N_A` 3, `pending` 2, `0 (treat as PD-1 NR)` 1);
landmark R -> adjudicated R 80 / NR 5 / unlabelled 1; landmark NR -> NR 44 / unlabelled 1; landmark unlabelled -> R 6 / unlabelled 3 [5.2].
One sample per patient: 19 runs collapsed, 435 stools, 140 patients; earliest stool median 46 d after start (IQR 5-278); time point 1 for
129; strict baseline 16 patients (15 labelled); <= 7 d 44, <= 30 d 63, <= 90 d 84, all 140 (135 labelled); FFQ present for every patient
in every window [6].

**MD Anderson.** 833 runs registered in the three projects, 631 human (202 mouse excluded); 464 human BioSamples, 167 with both 16S and
WGS [MDA 1]; 631 of 631 runs on disk and verified (26 by MD5, 605 by read count; 413.8 GB) [MDA 2]. WGS route: 192 runs; bowtie2 aligned
a median 74.5% of pairs (min 32.4, max 88.6; 76.0 / 74.5 / 74.0% for PRJEB22893 HiSeq 2000, PRJNA770295 HiSeq 2000 and HiSeq X); 14,468
OGUs with reads, 3.64 x 10^9 pairs assigned, median 2,928 OGUs per run; GG2 tips 70.42% of reads, proxies 14.42%, dropped 15.16%; GG2
share per run median 87.64%, min 56.47%; 6,316 genus-level features led by *Bacteroides_H* 29.96%, *Phocaeicola_A* 16.63%, *Alistipes_A*
4.79%, *Prevotella* 4.24%, *Parabacteroides_B* 4.11%; 3 runs below 1 M pairs flagged [MDA 3]. 16S route: 439 runs -> 481 samples (438 +
43 demultiplexed from ERR2162225, 0 unlabelled reads; 24 of the 43 aliases equal a PRJEB22893 sample alias); quality filter kept 97.1% of
reads; Deblur 27,495 ASVs, 13,172,518 reads; 15,244 ASVs (55.4%) are GG2 tips carrying 99.76% of reads (per-sample median 99.8%, min 97.4%);
median GG2 reads 23,597 (PRJNA770295) and 39,107 (ERR2162225 samples), none below 1,250; 791 genus-level features (98.4% of reads at genus)
led by *Phocaeicola_A* 19.69%, *Bacteroides_H* 19.01%, *Faecalibacterium* 5.73%, *Prevotella* 5.18%, *Parabacteroides_B* 4.84% [MDA 3b].
The two assays share 678 genera (113 16S-only, 1.40% of mean 16S abundance; 5,638 WGS-only, 1.75% of mean WGS abundance); same-stool
Spearman correlation over shared genera median 0.484 (IQR 0.449-0.512) for the 167 PRJNA770295 pairs and 0.469 for the 24 alias pairs
[MDA 4]. Harmonised metadata: 673 rows, 482 patients; PRJNA770295 coverage treatment 293 (anti-PD-1 170), responder 293 (193 / 100), PFS 163,
age 438 (median 63), sex 267 M / 171 F, BMI 435 (median 29.0), PPI 438 (97 yes), fibre category and DSQ 128 (dsq_fib median 17.6 g/d) [MDA 5].
Baseline: 481 16S and 192 WGS patient-assay rows, none dropped; MDAnderson-16S 293 labelled, MDAnderson-WGS 167 labelled; calibration set
191 patients [MDA 6].

### Assignment to the AGP reference [cc 1]

1,041 patients were placed (67 + 140 + 161 + 481 + 192). All 276 primary AGP lineages occur in the 16S table and 254 in the shotgun tables;
the AGP feature set captured a median 96.2% (UPMC adjuvant), 95.7% (UPMC advanced), 96.0% (PRIMM), 99.4% (MD Anderson 16S) and 96.2%
(MD Anderson WGS) of genus-assigned reads (AGP itself 98.5%). The rescaled-depth assignment agreed with the modal component of 25
multinomial re-draws at AGP depth in more than 90% of patients, but with the native-depth argmax in only a quarter to three quarters -
the reason posteriors are computed at AGP depth. Every cohort's component composition differs from AGP's at every K >= 4. At primary
K = 10 the shotgun cohorts concentrate in MT6 + MT7 (UPMC adjuvant 71.7%, UPMC advanced 75.0%, PRIMM 75.8%, MD Anderson WGS 54.1%,
against 17.7% of AGP), whereas the MD Anderson 16S profiles spread differently (MT3 27.2%, MT6 17.5%, MT9 16.6%, MT7 15.2%). In the `noabx`
step-25 labels (UPF-high = MT2; UPF-low = MT3 + MT5) no UPMC adjuvant, UPMC advanced or PRIMM patient falls in MT2 and only 9 of them in
UPF-low (UPMC adjuvant 1, PRIMM 8); MD Anderson WGS has 9 runs in MT2 and none in UPF-low; MD Anderson 16S populates both (MT2 115
patients, 23.9% against 13.4% of AGP; UPF-low 16). The step-25 UPF-high / UPF-low contrast can therefore be formed in the 16S cohort only,
and the continuous UPF-pole score is the substitute across cohorts [cc 1].

### Response by microbiotype [cc 2]

Across all five cohorts (818 labelled patients, MD Anderson counted by both assays) response was not enriched in UPF-depleted
communities: patients in the step-29 UPF-depleted component versus the UPF-enriched component had pooled OR 1.21 (95% CI 0.88-1.66) at
K = 2, 1.16 (0.83-1.62) at K = 4 and 1.10 (0.75-1.63) at K = 10 (I2 <= 37%); UPF-low-like versus UPF-high-like by the dichotomised pole
score 1.29 (0.94-1.76; Jensen-Shannon twin 1.03, 0.71-1.50). The step-25 label contrast, formable in MDAnderson-16S only, gave OR 0.57
(0.12-2.78; 4/7 UPF-low vs 49/70 UPF-high responders). Of 58 component meta-analyses with k >= 2 cohorts, six reached nominal p < 0.05
(primary K = 8 MT6 0.59, 0.37-0.94, n = 89; primary K = 10 MT1 1.64, 1.06-2.54, n = 130; `noabx` K = 10 MT1 1.56, 1.01-2.39; and three
components of 20-23 patients with OR 0.26-0.28), none at a level that survives the number of tests and none in the shotgun-concentrated
MT6 / MT7 pair (0.92 and 1.19 in the three shotgun cohorts). PFS (UPMC and MD Anderson, pooled k <= 4) showed no association with any
grouping (pooled HR 0.32-1.19, all p > 0.26). The strict-baseline sensitivity rows (3 + 15 UPMC patients; MD Anderson not assessable) are
directional at best [cc 2]. Note: the step-2 report's closing sentence lists `noabx` K = 10 MT2 among the components "with no labelled
patient in any cohort", which its own table contradicts (MDAnderson-WGS 6/9, MDAnderson-16S 49/70; pooled 1.26, 0.74-2.16, k = 2); the
table is authoritative.

### Batch adjustment, discrete structure and leave-one-cohort-out learning [cc 3]

With the five cohorts' genus tables merged (2,757 genera with prevalence >= 10% among 1,041 patients), MMUPHin `adjust_batch`
(batch = cohort) reduced the cohort term of a Bray-Curtis PERMANOVA from R2 = 0.187 to 0.043 (both p = 0.001); with the three shotgun
cohorts alone it had fallen from 0.072 to 0.004, so once 16S and shotgun cohorts share a table the adjustment no longer removes the
cohort/assay effect. Response explained R2 = 0.002 before and after (p = 0.058 / 0.059; 818 labelled patients). `discrete_discover`
found no supported discrete structure: prediction strength at K = 2 was 0.60-0.84 on adjusted distances (0.56-0.87 unadjusted) and below
0.55 for every K >= 3 in every cohort, with external validation <= 0.76 at K = 2 and <= 0.58 beyond - as in McCulloch et al. 2022, whose
"tentative microbiotypes" were likewise not discrete. The leave-one-cohort-out random forest was at chance in every cohort: held-out AUC
0.52, 0.45, 0.48, 0.53, 0.45 (UPMC adjuvant, UPMC advanced, PRIMM, MD Anderson 16S, MD Anderson WGS) unadjusted; 0.61 (0.43-0.78), 0.46,
0.50, 0.48, 0.50 MMUPHin-adjusted; 0.48, 0.43, 0.53, 0.51, 0.49 on the 277 AGP features; within-cohort cross-validation 0.54, 0.48, 0.43,
0.55, 0.49. The 0.80 (0.66-0.92) reached for held-out UPMC adjuvant in the three-shotgun-cohort run (trained mainly on the sibling UPMC
cohort) disappeared once MD Anderson entered the training set. The top impurity-importance genera are low-abundance or sporadic taxa [cc 3].

### Assay calibration on the 191 same-stool pairs [cc 4]

The two profiles of the same stool received the same AGP component in 86.9% of pairs at K = 2 (Cohen's kappa 0.70), 68.6% at K = 4
(0.54), 49.2% at K = 8 (0.37) and 40.8% at K = 10 (0.30; `noabx` fit 81.2 / 63.9 / 47.1 / 40.8%), with systematic shifts (at K = 10, 39 of
57 16S-MT3 stools become WGS-MT1 and 19 of 33 16S-MT9 stools become WGS-MT7). On the AGP t-UMAP the two assays of one stool were a median
3.22 units apart (IQR 1.82-4.54), 87% of the median distance between two random AGP samples (3.72), although both points sat on the AGP
manifold (nearest-AGP-neighbour distance 0.041 for 16S and 0.043 for WGS points; 0.035 between AGP samples). The shotgun collapse of steps
1-2 was decomposed with the edge components (primary K = 8 MT4; K = 10 MT6 + MT7): AGP 17.7% at K = 10, paired 16S 31.4%, paired WGS
53.9%, pooled UPMC + PRIMM 74.7% (K = 8: 13.2 / 15.7 / 26.2 / 39.7%). Of the WGS excess over AGP, 62% (K = 10) to 81% (K = 8) arises
between the 16S and WGS profile of the same stool; the 16S profiles of melanoma stools are themselves 1.2-1.9x AGP in the edge components,
and the UPMC / PRIMM pipelines sit above even the MD Anderson WGS profiles. **Verdict: MIXED, predominantly assay** - of the 8 reference x K
combinations none met the pure-artefact or pure-cohort rule; the K >= 8 collapse is predominantly, but not purely, an assay artefact, and
per-component comparisons of shotgun cohorts at K >= 8 require a 16S-calibrated mapping, whereas K = 2 and K = 4 transfer acceptably.
Adding MDAnderson-16S to the three shotgun cohorts (cohort set S1, 651 labelled patients) left the UPF conclusions unchanged: response in
UPF-depleted versus UPF-enriched components OR 1.17 (0.82-1.68) at K = 2, 1.22 (0.84-1.78) at K = 4, 0.97 (0.65-1.45) at K = 10; UPF-low-like
versus UPF-high-like by the dichotomised pole score 1.36 (0.95-1.95). The continuous pole score per SD towards the UPF-low pole pooled to
1.24 (1.05-1.46; p = 0.011; I2 0%) in S1 (1.27, 0.98-1.65 in S0; per cohort 2.05, 1.10, 1.26, 1.22), but its Jensen-Shannon twin was null
(0.99, 0.84-1.16), so this is a model-dependent, unadjusted signal to be re-tested with the calibrated mapping, not a finding. The only
component whose pooled CI moved across 1 between S0 and S1 was `noabx` K = 8 MT6 (0.31, 0.10-0.90 -> 0.54, 0.26-1.11) [cc 4].

---

### Assignment to the enzyme microbiotypes [cc 5]

The genus-level inference covered a median 99.0-100.0 % of each cohort's genus abundance. Agreement between genus-based and ASV-based assignment on AGP itself was 94 % at core K = 2, 82 % at core K = 4, 72 % at core K = 8, 66 % at core K = 14, 78 / 74 / 68 % at broad K = 6 / 8 / 13 and 96 / 93 % at LPS K = 4 / 14 (genome path; the 16S path 2-7 points lower), and on the 191 MD Anderson same-stool pairs 91 / 80 / 61 / 59 % (core K = 2 / 4 / 8 / 14), 72 / 77 / 61 % (broad) and 75 / 62 % (LPS); the inferred set profiles lay far closer to the same sample's ASV-level profile than random pairs (Bray-Curtis median core 0.015 vs 0.068). Under the stated verdict rule LPS K = 4 is trusted, core K = 2 / 4 / 8 and broad K = 6 / 8 / 13 usable with caution, core K = 14 needs calibration. Component shares differ from AGP: at core K = 2 (EM1 / EM2) AGP 78 / 22 %, UPMC adjuvant 66 / 34, UPMC advanced 64 / 36, PRIMM 32 / 68, MD Anderson 16S 89 / 11, WGS 95 / 5; at LPS K = 4 the shotgun cohorts sit in EM4 (39-55 % vs 15 % in AGP). No labelled melanoma patient falls in the UPF-enriched enzyme clusters broad K6 EM6 or K8 EM7.

### Response by enzyme microbiotype [cc 6]

In the S1 pooled logistic models (65 component-vs-rest tests across the eight clusterings), 2 reached nominal p < 0.05 and 0 survived BH within its clustering. UPF-enriched enzyme clusters vs rest (S1 pooled): UPF-enriched enzyme cluster broad_K6 EM6 not estimable (n in = 0); UPF-enriched enzyme cluster broad_K8 EM7 not estimable (n in = 0); UPF-enriched enzyme clusters not estimable (n in = 0). Inferred scores (S1 pooled OR per within-cohort SD): mucin_core_score 1.07 (0.91-1.25), p = 0.44; mucin_broad_score 1.08 (0.92-1.27), p = 0.35; lps_score 0.89 (0.75-1.05), p = 0.15. Of 286 informative per-cohort Fisher tables 16 had p < 0.05 and five passed BH within their clustering, each in a single cohort and none replicated in another (e.g. UPMC advanced core K2 EM2 OR 2.33, 1.07-5.07, q = 0.041); the strict pre-treatment set (18 patients) showed nothing. The random-effects meta-analyses agreed with the pooled models. No enzyme microbiotype or inferred enzyme score predicts immunotherapy response in these cohorts.

## Notes for the manuscript

- **Main statement.** On the AGP reference, melanoma-cohort stools that fall in UPF-depleted communities are not more likely to come from
  responders (S1 pooled OR 1.17-1.22 at K = 2 / 4; 0.97 at K = 10), and no DMM component, UPF direction or enterosignature-like score
  predicts response across cohorts; leave-one-cohort-out learning on genus profiles is at chance. This is the outcome counterpart of the
  AGP result (a graded UPF-community association, no UPF-defined type) and is consistent with McCulloch et al. 2022's non-discrete
  microbiotypes.
- **Assay-calibration verdict.** Three of five cohorts are shotgun and the reference is 16S. For the same stool the two assays agree on the
  AGP component in 87% of pairs at K = 2 and 69% at K = 4 but 41% at K = 10, with systematic shifts; 62-81% of the shotgun cohorts' excess in
  the edge components arises between the assays, not between patients and AGP. Quote per-component results for shotgun cohorts at K = 2 and
  K = 4 only; at K >= 8 they are descriptive until a 16S-calibrated mapping (per-component transition matrix from the 191 pairs, or per-genus
  16S/WGS offsets; sketched in `cohort-comparison/README.md`, not implemented) exists. State the verdict as MIXED, predominantly assay.
- **Adjudicated endpoints.** Use the paragraph in the Methods above (RERUN_AFTER_ADJUDICATION.md section 4): PI-adjudicated RFS-24 /
  PFS-12 as the UPMC responder definition, landmark labels as sensitivity; 48 / 14 and 86 / 49 labelled; no pre-treatment restriction
  (user decision 2026-12-13) with the strict set (3 + 16 patients) as a sensitivity row. A new adjudication round re-runs UPMC 5.2 -> 6 ->
  cohort-comparison 1 -> 2 -> 3 (`lib/rerun_after_adjudication.sh`); the README "Sample set" paragraphs and this document must then be
  re-read from the new reports.
- **MD Anderson.** Two cohorts (16S, WGS) from the same deposits; never pool their estimates (S3 double-counts 191 patients). PRJEB22893 /
  PRJEB22894 carry no clinical attributes; the 2018 patients are unlabelled. Pre-treatment status of MD Anderson stools rests on the papers'
  design, not on deposited dates.
- **PRIMM.** Public cohort; the deposit has no patient id, dates or survival times - one run = one patient is an assumption, flagged; the
  11 anti-CTLA-4-only patients are `other`. Host filtering was measured (0.00%), not assumed.
- **Correction of record (2026-12-14).** Earlier text said that no shotgun-cohort patient is assigned to `noabx` MT2 (UPF-high); the step-1
  report gives 9 MD Anderson WGS runs in MT2 (UPMC and PRIMM: 0). Corrected in `cohort-comparison/README.md` and the step-1 notes; the
  job-written step-2 report keeps a contradictory closing sentence (see Results).
- **Limitations.** Depth differs 25-fold within PRIMM and between cohorts (posteriors are computed at AGP depth); sequencing batch
  (2022-2025) and GG2-assigned fraction are covariates not yet entered in the response models; response definitions differ between cohorts;
  the AGP labels are rule outputs at a 1.5-fold threshold and changed at the margin with the reviewed NOVA key (`noabx` MT5 neutral ->
  UPF-low during this work; step 1 records the merge map it read).

## References

Entries marked (CrossRef 2026-12-13) were verified by the Citations track (`../AGP-analysis/scp/reference/references_verified.{csv,md}`);
entries marked (CrossRef 2026-12-14) were verified against the CrossRef API while this document was written; entries marked [unverified]
have no resolvable DOI.

- Lee KA, Thomas AM, Bolte LA, et al. Cross-cohort gut microbiome associations with immune checkpoint inhibitor response in advanced melanoma. Nature Medicine 2022;28(3):535-544. https://doi.org/10.1038/s41591-022-01695-5 (CrossRef 2026-12-13)
- McCulloch JA, Davar D, Rodrigues RR, et al. Intestinal microbiota signatures of clinical response and immune-related adverse events in melanoma patients treated with anti-PD-1. Nature Medicine 2022;28(3):545-556. https://doi.org/10.1038/s41591-022-01698-2 (CrossRef 2026-12-13)
- Spencer CN, McQuade JL, Gopalakrishnan V, et al. Dietary fiber and probiotics influence the gut microbiome and melanoma immunotherapy response. Science 2021;374(6575):1632-1640. https://doi.org/10.1126/science.aaz7015 (CrossRef 2026-12-13)
- Gopalakrishnan V, Spencer CN, Nezi L, et al. Gut microbiome modulates response to anti-PD-1 immunotherapy in melanoma patients. Science 2018;359(6371):97-103. https://doi.org/10.1126/science.aan4236 (CrossRef 2026-12-14)
- McDonald D, Jiang Y, Balaban M, et al. Greengenes2 unifies microbial data in a single reference tree. Nature Biotechnology 2024;42(5):715-718. https://doi.org/10.1038/s41587-023-01845-1 (CrossRef 2026-12-13)
- Zhu Q, Mai U, Pfeiffer W, et al. Phylogenomics of 10,575 genomes reveals evolutionary proximity between domains Bacteria and Archaea. Nature Communications 2019;10(1):5477. https://doi.org/10.1038/s41467-019-13443-4 (WoL; CrossRef 2026-12-13)
- Zhu Q, Huang S, Gonzalez A, et al. Phylogeny-Aware Analysis of Metagenome Community Ecology Based on Matched Reference Genomes while Bypassing Taxonomy. mSystems 2022;7(2):e00167-22. https://doi.org/10.1128/msystems.00167-22 (Woltka; CrossRef 2026-12-13)
- Langmead B, Salzberg SL. Fast gapped-read alignment with Bowtie 2. Nature Methods 2012;9(4):357-359. https://doi.org/10.1038/nmeth.1923 (CrossRef 2026-12-14)
- Amir A, McDonald D, Navas-Molina JA, et al. Deblur Rapidly Resolves Single-Nucleotide Community Sequence Patterns. mSystems 2017;2(2):e00191-16. https://doi.org/10.1128/msystems.00191-16 (CrossRef 2026-12-13)
- Bolyen E, Rideout JR, Dillon MR, et al. Reproducible, interactive, scalable and extensible microbiome data science using QIIME 2. Nature Biotechnology 2019;37(8):852-857. https://doi.org/10.1038/s41587-019-0209-9 (CrossRef 2026-12-13)
- Holmes I, Harris K, Quince C. Dirichlet Multinomial Mixtures: Generative Models for Microbial Metagenomics. PLoS ONE 2012;7(2):e30126. https://doi.org/10.1371/journal.pone.0030126 (CrossRef 2026-12-13)
- McInnes L, Healy J, Melville J. UMAP: Uniform Manifold Approximation and Projection for Dimension Reduction. arXiv 2018;arXiv:1802.03426. https://doi.org/10.48550/arXiv.1802.03426 (arXiv API 2026-12-13; uwot implements it)
- Ma S, Shungin D, Mallick H, et al. Population structure discovery in meta-analyzed microbial communities and inflammatory bowel disease using MMUPHin. Genome Biology 2022;23(1):208. https://doi.org/10.1186/s13059-022-02753-4 (CrossRef 2026-12-13)
- DerSimonian R, Laird N. Meta-analysis in clinical trials. Controlled Clinical Trials 1986;7(3):177-188. https://doi.org/10.1016/0197-2456(86)90046-2 (CrossRef 2026-12-13)
- Viechtbauer W. Conducting Meta-Analyses in R with the metafor Package. Journal of Statistical Software 2010;36(3). https://doi.org/10.18637/jss.v036.i03 (CrossRef 2026-12-14)
- Woolf B. On estimating the relation between blood group and disease. Annals of Human Genetics 1955;19(4):251-253. https://doi.org/10.1111/j.1469-1809.1955.tb01348.x (CrossRef 2026-12-13)
- Fisher RA. The Logic of Inductive Inference. Journal of the Royal Statistical Society 1935;98(1):39. https://doi.org/10.2307/2342435 (CrossRef 2026-12-13)
- Cohen J. A Coefficient of Agreement for Nominal Scales. Educational and Psychological Measurement 1960;20(1):37-46. https://doi.org/10.1177/001316446002000104 (CrossRef 2026-12-14)
- Cox DR. Regression Models and Life-Tables. Journal of the Royal Statistical Society: Series B (Methodological) 1972;34(2):187-202. https://doi.org/10.1111/j.2517-6161.1972.tb00899.x (CrossRef 2026-12-14)
- Anderson MJ. A new method for non-parametric multivariate analysis of variance. Austral Ecology 2001;26(1):32-46. https://doi.org/10.1111/j.1442-9993.2001.01070.pp.x (PERMANOVA; CrossRef 2026-12-13)
- Tibshirani R, Walther G. Cluster Validation by Prediction Strength. Journal of Computational and Graphical Statistics 2005;14(3):511-528. https://doi.org/10.1198/106186005x59243 (CrossRef 2026-12-13)
- Breiman L. Random Forests. Machine Learning 2001;45(1):5-32. https://doi.org/10.1023/a:1010933404324 (CrossRef 2026-12-13)
- Aitchison J. The Statistical Analysis of Compositional Data. Journal of the Royal Statistical Society: Series B (Methodological) 1982;44(2):139-160. https://doi.org/10.1111/j.2517-6161.1982.tb01195.x (CLR; CrossRef 2026-12-14)
- Pedregosa F, Varoquaux G, Gramfort A, et al. Scikit-learn: Machine Learning in Python. J Mach Learn Res 2011;12:2825-2830. [unverified - JMLR not indexed in CrossRef, no DOI]
- Bolger AM, Lohse M, Usadel B. Trimmomatic: a flexible trimmer for Illumina sequence data. Bioinformatics 2014;30(15):2114-2120. https://doi.org/10.1093/bioinformatics/btu170 (CrossRef 2026-12-14)
