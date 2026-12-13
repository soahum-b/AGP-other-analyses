# AGP-analysis

Reproducible pipeline for the American Gut Project (Qiita study 10317) metadata.
Local mirror of `/ix1/ddavar/AGP/AGP-analysis` on the Pitt HTC cluster; same layout on both.

## Layout

```
AGP-analysis/
├── metadata/
│   ├── raw/                     downloads, never edited: Qiita metadata (dated subfolders) and the
│   │                            feature table fetched by step 6 (with provenance.md)
│   └── <date>-<step>/           output of scp/<date>-<step>/main.py (same name)
└── scp/
    ├── lib/                     shared code (not a step): lib/codebook/main.py, lib/submit.sh (job submission) - see lib/README.md
    ├── reference/               hand-authored specification tables read by steps (e.g. ordinal_scales.csv) - see reference/README.md
    └── <date>-<step>/main.py    one step = one folder = one script; run from inside the folder
├── METHODS_AND_RESULTS.md       manuscript-style methods and results, updated after each cluster run (numbers cite the step reports)
└── sensitivity/<name>/          sensitivity branches (symlinked scripts, own metadata/), made by scp/lib/make_branch.py
```

Every step writes to `metadata/<its own folder name>/`: the filtered table, `report.md`
(flow counts, what was dropped and why) and `variable_codebook.md/.csv` (every variable,
every response, counts - the descriptive view of the data at that step).

## Steps, in run order

| step folder | rule | input | main output |
|---|---|---|---|
| `2026-12-08-1-clean-meta-data` | read Qiita export as text; Qiita missing codes -> blank; add `sequenced`, `n_preps`, `is_control` | `metadata/raw/` | `agp_metadata_clean.tsv.gz` (all 42,464 samples) |
| `2026-12-08-2-remove-non-sequenced-samples` | keep `sequenced == True` | step 1 table | `agp_metadata_sequenced.tsv.gz` (36,586) |
| `2026-12-09-3-human-only-sample` | keep `env_package` starting `human-` and non-blank `host_subject_id` | step 2 table | `agp_metadata_human.tsv.gz` (count: see its report.md) |
| `2026-12-09-4-human-stool-samples` | keep `env_package == "human-gut"` (= `sample_type == "Stool"`) | step 3 table | `agp_metadata_stool.tsv.gz` (27,205) |
| `2026-12-09-5-healthy-subset` | `bmi_cat` Normal/Overweight, no IBD, no diabetes, no antibiotics in past year; blank answer fails | step 4 table | `agp_metadata_healthy.tsv.gz` (12,100; 10,651 participants, 686 with >1 sample) |
| `2026-12-09-6-fetch-feature-table` | download the Deblur 150 nt feature table for the step-4 stool samples from Qiita via redbiom (context `Deblur_2021.09-Illumina-16S-V4-150nt-ac8c0b`, deepest prep per sample) | step 4 sample IDs | `metadata/raw/2026-12-09-6-fetch-feature-table/feature_table.biom` (24,727 of 27,205 samples in context; 902,504 ASVs; median 15,230 reads) + provenance.md |
| `2026-12-09-7-min-read-depth` | read depth = column sum of the feature table; keep >= 1,250 reads; samples absent from the table are dropped (counted separately) | step 5 table + step 6 BIOM | `agp_metadata_healthy_min_depth.tsv.gz` (11,035; 9,721 participants; 957 not in context, 108 shallow), `read_depth.csv` |
| `2026-12-09-8-link-vioscreen` | add `has_ffq`, `vioscreen_survey_id`, `ffq_tables` (sample <-> FFQ link as given by AGP) and `vioscreen_started` / `vioscreen_finished` / `vioscreen_minutes` (from `start_and_stop_times.tsv`); no rows removed | step 7 table + `metadata/raw/2026-12-09-vioscreen/` | `agp_metadata_healthy_min_depth_ffq.tsv.gz` (1,956 FFQ-linked samples from 1,707 participants; all with timestamps) | *(superseded by step 8.2 on 2026-12-13; kept as run-1 record)*
| `2026-12-13-8.2-link-vioscreen-all-protocols` | complete the FFQ link with the Nov2022 barcode-indexed VioScreen export (protocols V4, V5, mexico-V5; `ffq_protocol`, `ffq_nov2022`, `ffq_link_source`, `in_hei2010_nov2022`; `has_ffq` = step-8 link OR Nov2022); consistency check 2019 vs Nov2022 grams; no rows removed. **Supersedes the FFQ coverage of step 8** (which reached only first-generation kits) | step 8 table + `raw/2026-12-09-vioscreen/Nov2022/` | `agp_metadata_healthy_min_depth_ffq.tsv.gz` (11,035; 2,935 FFQ-linked, 979 of them new) |
| `2026-12-09-9-one-sample-per-participant` | one row per `host_subject_id`: prefer an FFQ-linked sample, then most reads, then lower sample ID | step 8 table | `agp_metadata_cohort.tsv.gz` (= analysis cohort: **9,721 participants, 1,707 with FFQ**; FFQ rule decided 9 choices, depth 1,305, tie-break 0), `dropped_repeat_samples.csv` |
| `2026-12-09-10-clean-text-values` | text only: strip `['…']` from `host_subject_id`; lowercase true/false columns; merge case-variant spellings into the most frequent one; every change logged | step 9 cohort | `agp_metadata_cohort_text_clean.tsv.gz`, `value_recodes.csv` |
| `2026-12-09-11-adult-participants` | keep 18 <= `host_age` <= 100; blank age fails; adds `age_years` | step 10 table | `agp_metadata_cohort_adults.tsv.gz` (9,313; 1,673 with FFQ) |
| `2026-12-09-12-collection-and-ffq-dates` | parse `collection_timestamp` (ISO, US text and epoch-ms forms) and `vioscreen_started`; add `collection_date`, `collection_year`, `collection_season`, `date_implausible`, `ffq_to_sample_days`; no rows removed | step 11 table | `agp_metadata_cohort_dates.tsv.gz` (9,310 usable dates; FFQ-to-sample gap median -1 d) |
| `2026-12-09-13-ordinal-scales` | add `<variable>_code` for the 70 ordered-answer variables per `scp/reference/ordinal_scales.csv` (0 = none/never/lowest, higher = more); key and codebook copied to the output; no rows removed | step 12 table + reference key | `agp_metadata_cohort_coded.tsv.gz`, `ordinal_scales.{csv,md}` |
| `2026-12-09-14-nova-food-groups` | for FFQ respondents: g/day and kcal/day by NOVA group, % of grams and % of energy per group, UPF share (NOVA 4) as primary / sensitivity / high-confidence-only; key copied to output; no rows removed | step 13 table + VioScreen grams (2019) + kcal (Nov2022 V4) + `reference/nova_classification/` | `agp_metadata_cohort_nova.tsv.gz`, `nova_food_contributions.csv` | *(superseded by step 14.2 on 2026-12-13; kept as run-1 record)*
| `2026-12-13-14.2-nova-all-protocols` | NOVA groups / UPF share from the three Nov2022 protocol file pairs (grams + kcal), key `reference/nova_classification/nova_all_protocols.csv` (546 columns: step-14 decisions for V4 items, food-code inheritance, the AGP UPF-project crosswalk for V5-only codes, 45 items assigned 2026-12-13 and listed for review); same variable names as step 14 + `upf_pct_energy_excl_beverages`; `upf_by_protocol.csv`. **Supersedes step 14** (V4 only; agreement with step 14 on the 1,549 shared respondents: rho = 1.000, median difference 0.02 points) | step 13 table + Nov2022 files + key | `agp_metadata_cohort_nova.tsv.gz` (9,313; UPF for 2,497: V4 1,625 / V5 687 / mexico-V5 185) |
| `2026-12-09-15-cohort-feature-table` | feature table cut to the cohort's sample IDs; ASVs with no reads in the cohort dropped; ASV sequences written as FASTA; no sample or read of a kept sample removed | step 14 table (IDs) + step 6 BIOM | `feature_table_cohort.biom`, `asv_sequences.fna`, `sample_read_depth.csv`, `asv_summary.csv` |
| `2026-12-09-16-remove-bloom-sequences` | the room-temperature bloom ASVs of Amir et al. 2017 removed from every sample (exact match after trimming to the table's 150 nt, the bloom-analyses rule); `BLOOM_SET` = top 10 (the paper's recommendation for AGP) by default, all 20 candidates reported; no sample removed; samples falling below 1,250 reads counted and listed | step 15 BIOM + `reference/blooms/` | `feature_table_cohort_noblooms.biom`, `bloom_reads_per_sample.csv`, `bloom_asv_summary.csv` |
| `2026-12-09-17-min-depth-after-blooms` | keep samples with >= 1,250 **non-bloom** reads (McDonald et al.'s order: blooms first, then depth); feature table and metadata cut together; adds `reads_before_blooms`, `bloom_reads`, `reads_after_blooms`, `bloom_pct` to the metadata | step 16 BIOM + `bloom_reads_per_sample.csv` + step 14 table | `feature_table_cohort_depth.biom`, `agp_metadata_cohort_depth.tsv.gz`, `dropped_low_depth_samples.csv` |
| `2026-12-10-18-greengenes2` | QIIME 2 import; `qiime greengenes2 filter-features` against `2024.09.taxonomy.asv.nwk.qza` (keeps ASVs that are GG2 tips); `taxonomy-from-table`; check that kept ASVs are tips of the phylogeny file; references downloaded once to `metadata/raw/<step>/` with checksums; SLURM job (`main.py --write-sbatch` writes `run.sbatch` with absolute paths; 4 CPU / 96 GB / 6 h); no metadata change, no sample removed | step 17 BIOM + GG2 2024.09 | `table_gg2.qza`, `taxonomy_gg2.qza`, `feature_table_cohort_gg2.biom`, `taxonomy_gg2.tsv`, `sample_read_depth_gg2.csv`, `asvs_not_in_gg2.csv.gz`, `commands.sh` |
| `2026-12-10-19-rarefaction` | one rarefaction of the GG2 table at **1,250 reads** (McDonald et al. 2018; every sample has >= 1,256, so none lost); `qiime feature-table rarefy`; the saved table is what every later step uses (the subsample is random and unseeded in this QIIME 2 version) | step 18 `table_gg2.qza` | `table_rarefied_d1250.{qza,biom}` |
| `2026-12-10-20-core-diversity` | alpha (observed features, Shannon, Pielou, Faith's PD) and beta (Jaccard, Bray-Curtis, unweighted/weighted UniFrac + PCoA) on the rarefied table, with the GG2 phylogeny sheared to the cohort's ASVs; adonis of two matrices against collection year, bloom %, log depth; alpha columns `<metric>_d1250` added to the metadata | step 19 table + GG2 phylogeny + step 17 metadata | `tree_cohort.qza`, `alpha/`, `beta/`, `alpha_diversity_d1250.csv`, `pcoa_proportion_explained.csv`, `adonis_technical_covariates.csv`, `agp_metadata_cohort_diversity.tsv.gz` |
| `2026-12-10-21-genus-table` | collapse the **unrarefied** GG2 table to genus (`qiime taxa collapse --p-level 6`, the same command as PRIMM step 4); no filtering; counts, proportions and a per-genus summary (reads, prevalence, mean/median abundance) | step-18 `table_gg2.qza` + `taxonomy_gg2.qza` | `genus_table.{qza,biom}`, `genus_counts.tsv.gz`, `genus_relative_abundance.tsv.gz`, `genus_summary.csv`, report |
| `2026-12-10-22-technical-permanova` | PERMANOVA (vegan::adonis2 from module r/4.5.0, 999 permutations, marginal terms + whole model) of the four step-20 distance matrices against collection year, bloom % and log10 depth; samples without a collection year dropped from this test only | step-20 `beta/*_distance_matrix.qza` + `qiime_metadata.tsv` | `permanova_technical_covariates.csv`, `permanova_<metric>.csv`, exported `<metric>_distance_matrix.tsv`, report |
| `2026-12-11-23-microbiotypes` | Dirichlet-multinomial mixtures (R DirichletMultinomial, module r/4.5.0) on the unrarefied genus counts, genera with prevalence >= 10% (rest pooled as `other`), K = 1..10 by Laplace; PAM/CH/silhouette/prediction-strength cross-check on Bray-Curtis and Jensen-Shannon; 50 bootstrap refits (ARI); cross-tabs vs year bin / bloom / depth tertiles; fitted model saved for assigning other cohorts | step-21 `genus_counts.tsv.gz` + step-20 metadata | `dmm/` (fits, `sample_microbiotype.csv`, `microbiotype_drivers.csv`, cross-checks), `agp_metadata_cohort_microbiotype.tsv.gz`, `microbiotype_by_covariate.csv`, codebook, report |
| `2026-12-11-24-link-hei` | join the VioScreen HEI-2010 total and 12 components to the cohort through the step-8 `vioscreen_survey_id`; HEI quartiles among in-cohort respondents; bounds and component-sum checks; no exclusion | step-20 metadata + raw `vioscreen_scores.tsv`, `vioscreen_scores_bounds.tsv` | `agp_metadata_cohort_hei.tsv.gz`, codebook, report | *(superseded by step 24.2 on 2026-12-13; kept as run-1 record)*
| `2026-12-13-24.2-link-hei-all-protocols` | HEI-2010 total + 12 components from the Nov2022 `dietaryscore_Hei2010` table by sample ID (all protocols), fallback to `vioscreen_scores.tsv` by survey_id; `hei_source`; `hei_quartile` (all respondents) and `hei_quartile_within_protocol`; reads the step-20 table, or step 17's in a sensitivity branch. **Supersedes step 24** | step 20 (or 17) table + Nov2022 HEI | `agp_metadata_cohort_hei.tsv.gz` |
| `2026-12-11-25-diet-aligned-microbiotypes` | K* = smallest K whose UPF Q1-vs-Q4 separation (Cramer's V across DMM components) reaches 90% of the best, measured on a random half of the Q1+Q4 respondents and reported on the other half (plus a multinomial LR test adjusted for year bin, bloom %, depth); components merged by Q4:Q1 odds ratio (>= 1.5 UPF-high, <= 1/1.5 UPF-low, else neutral) into the final microbiotypes; HEI-2010 quartiles projected afterwards | step-23 `dmm_fits_all_K.rds` + step-24 metadata | `resolve/` (k_selection_upf.csv, merge_map.csv, sample_microbiotype_final.csv, cross-tabs), `agp_metadata_cohort_microbiotype_final.tsv.gz`, codebook, report |
| `2026-12-11-26-mcculloch-ordination` | McCulloch 2022 / JAMS analyses on the step-23 feature set: log2(ppm+1); uwot::tumap (n_neighbors 15, spca, seed 2138; model saved for placing other cohorts); Rphenograph k = 30 with ARI vs DMM components and vs final microbiotypes; adonis2 Bray-Curtis 999 perms (microbiotype + year bin + bloom + depth); per-genus MWU + log2FC of geometric mean (ppm+1) per microbiotype, BH; ComplexHeatmap and tUMAP figures | step-21 counts + step-23 `feature_filter.csv` + step-25 metadata | `mcculloch/` (ppm table, coordinates + clusters, uwot model, agreement, PERMANOVA, MWU table, PDFs), report |
| `2026-12-12-27-lowk-embedding-figures` | the low-K question: step-26 t-UMAP coloured by the DMM component at K = 2..10, by Phenograph, UPF and HEI quartile and UPF continuous, for three UPF definitions (% energy, % weight, % weight excl. beverages); per K and component: size, UPF median/IQR, HEI median, share of the UPF extremes; Kruskal-Wallis p (UPF, HEI), Cramer's V, ARI between consecutive K; nothing fitted, no exclusion | steps 25 (assignments for every K, metadata) + 26 (coordinates) | `tumap_components_by_K.png`, `tumap_phenograph_upf_hei.png`, `component_diet_by_K.csv`, `k_summary.csv`, report |
| `2026-12-12-28-diet-by-component-figure` | per DMM component (K = 2, 3, 4, 10): UPF % energy, UPF % of food weight (with and without beverages) and HEI-2010 total distributions (box, median, n) and the twelve HEI component means as % of their maximum, with Kruskal-Wallis p per variable; respondents only; no fitting, no exclusion | step-25 assignments + metadata (step-24 HEI columns) | `diet_by_component_K{2,3,4,10}.png`, `diet_by_component.csv`, report |
| `2026-12-13-29-cluster-upf-enrichment` | the per-cluster test of the earlier enterotype analysis on every clustering: Phenograph and DMM K = 2..10 x (UPF % energy, % weight, % weight without beverages, HEI) Q4 vs Q1 (quartiles within FFQ protocol): global chi-square / Cramer's V, per-cluster Fisher + OR + Wilson CI + BH, CMH stratified on protocol and on year bin with Breslow-Day; forest plots (3-panel and all-K) and a by-K summary | steps 25, 26 | `enrichment_per_cluster.csv`, `global_tests.csv`, `forest_*.png`, `enrichment_by_K.png` |

Counts above are from the cluster run of 2026-12-09 (Qiita sample information of 2026-12-03, prep summary
of 2026-12-08); each run recomputes them and writes them to that step's `report.md` - never copy them by hand.

## Run

```bash
cd AGP-analysis/scp
(cd 2026-12-08-1-clean-meta-data && python3 main.py)
(cd 2026-12-08-2-remove-non-sequenced-samples && python3 main.py)
(cd 2026-12-09-3-human-only-sample && python3 main.py)
(cd 2026-12-09-4-human-stool-samples && python3 main.py)
(cd 2026-12-09-5-healthy-subset && python3 main.py)
(cd 2026-12-09-6-fetch-feature-table && /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py)   # needs redbiom + biom, network
(cd 2026-12-09-7-min-read-depth && /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py)        # needs biom
(cd 2026-12-09-8-link-vioscreen && python3 main.py)
(cd 2026-12-13-8.2-link-vioscreen-all-protocols && python3 main.py)   # since 2026-12-13; step 9 reads this
(cd 2026-12-09-9-one-sample-per-participant && python3 main.py)
(cd 2026-12-09-10-clean-text-values && python3 main.py)
(cd 2026-12-09-11-adult-participants && python3 main.py)
(cd 2026-12-09-12-collection-and-ffq-dates && python3 main.py)
(cd 2026-12-09-13-ordinal-scales && python3 main.py)
(cd 2026-12-09-14-nova-food-groups && python3 main.py)        # superseded; kept for the record
(cd reference/nova_classification && python3 build_nova_all_protocols.py)   # once, builds the all-protocol NOVA key
(cd 2026-12-13-14.2-nova-all-protocols && python3 main.py)    # since 2026-12-13; step 15 reads this
(cd 2026-12-09-15-cohort-feature-table && /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py)   # needs biom
(cd 2026-12-09-16-remove-bloom-sequences && /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py)  # needs biom
(cd 2026-12-09-17-min-depth-after-blooms && /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py)  # needs biom
bash lib/submit.sh 2026-12-10-18-greengenes2     # QIIME 2 SLURM job, ~1 h: writes run.sbatch, submits, prints the allocation
bash lib/submit.sh 2026-12-10-19-rarefaction      # ~10 min job
bash lib/submit.sh 2026-12-10-20-core-diversity   # several hours (UniFrac on 9,127 samples)
```

Steps 1-5 need Python 3 with pandas and numpy and take under a minute each. Step 6 needs `redbiom` and
`biom-format` (the `redbiom_env` conda env on HTC) and network access to qiita.ucsd.edu; 10-30 min.
Step 7 needs `biom-format` (same env).

## Inputs (metadata/raw/)

- `2026-12-08-sample-information-summary/10317_20261203-103741.txt` - Qiita "Sample Information", 42,464 samples x 1,402 columns
- `2026-12-08-sample-prep-summary/study_10317_sample_preparations_summary.tsv` - Qiita "Sample preparations summary" (which samples were sequenced; downloaded 2026-12-08)

Both from https://qiita.ucsd.edu/study/description/10317 (login required).
- `2026-12-09-vioscreen/` - full mirror (37 files) of ftp://ftp.microbio.me/AmericanGut/raw-vioscreen/, made 2026-12-09 with
  its `main.sh` (writes provenance.md + checksums.sha256). Step 8 uses `vioscreen_scores.tsv`, `vioscreen_micromacro.tsv`,
  `vioscreen_foods_consumed_grams_per_day.tsv` (5,019 sample IDs / 3,800 questionnaires; byte-identical to the 2019 release -
  sha256 8448c0d0..., f45971ed..., d1965222...) and `start_and_stop_times.tsv` (start/end time of every one of the 3,800
  questionnaires, 2014-2019). `sid_bc.tsv` maps survey IDs to barcodes (609 samples have a second, abandoned session).

## Participant flow (run 2, 2026-12-13; rows 1-7 are unchanged from run 1 of 2026-12-09)

| step | samples | participants |
|---|---|---|
| 1 registered kits in the Qiita export | 42,464 | 30,811 |
| 2 sequenced | 36,586 | |
| 3 human sample with a participant ID | (see step-3 report.md) | |
| 4 stool | 27,205 | |
| 5 healthy subset (BMI 18.5-30, no IBD, no diabetes, no antibiotics in past year) | 12,100 | 10,651 |
| 6 in the Deblur feature table | 24,727 of 27,205 stool | |
| 7 >= 1,250 reads | 11,035 | 9,721 |
| 8 / 8.2 FFQ linked (no exclusion): 1,956 of 11,035 through the 2019 tables (V4 kits only); 2,935 after the Nov2022 export (8.2: + 979 samples, 964 participants; protocols V4 / V5 / mexico-V5) | 2,935 of 11,035 | |
| 9 one sample per participant (the FFQ-linked sample preferred) | **9,721** | **9,721 (2,664 with FFQ)** |
| 10 text values cleaned (no exclusion) | 9,721 | 9,721 |
| 11 age 18-100 (blank 178, <18 229, >100 1 excluded) | **9,313** | **9,313 (2,619 with FFQ)** |
| 12 dates parsed (no exclusion): 9,310 usable collection dates, 3 errors; FFQ gap median -1 day, 84% within +/-30 d, 94% within +/-180 d, 50 beyond a year | 9,313 | 9,313 |
| 13 ordinal codes added (no exclusion): 70 variables, 0 answers outside the key | 9,313 | 9,313 |
| 14 / 14.2 NOVA / UPF variables for FFQ respondents (no exclusion): 14 scored the V4 respondents (grams 1,673, kcal 1,550; UPF median 21.2% of energy); 14.2 scores all protocols from the Nov2022 files - UPF % energy for 2,497 (V4 1,625 / V5 687 / mexico-V5 185; medians 21.3 / 33.5 / 30.9% - an instrument effect, hence within-protocol quartiles), identical to step 14 on the 1,549 shared respondents (rho 1.000) | 9,313 | 9,313 (2,619 with FFQ) |
| 15 feature table cut to the cohort: 9,313 samples all found, 433,421 ASVs (469,083 only outside the cohort), 209.7 M reads; median depth 15,439; 85% of ASVs in one sample but 85.5% of reads in the 422 ASVs seen in >= 1,000 samples | 9,313 | 9,313 |
| 16 blooms removed (top 10 of Amir et al. 2017): 48.9 M reads = 23.3% of all reads (the *E. coli* sequence alone 17.5%, in 8,617 samples); ranks 11-20 would add 0.34%; per-sample bloom share median 3.5%, p75 44%, p90 71%; 2,002 samples > 50% bloom; 186 samples fall below 1,250 non-bloom reads (kept here, flagged) | 9,313 | 9,313 |
| 17 depth >= 1,250 re-applied on non-bloom reads: 186 dropped (median 93% bloom; 2016 and 2018 over-represented, no season pattern), 1,911 ASVs emptied; median non-bloom depth 11,932 | 9,313 | **9,127 (2,576 with FFQ)** |
| 18 Greengenes2 2024.09 filter + taxonomy (no sample removed): 424,364 of 431,500 ASVs are GG2 tips (98.3%; 99.98% of reads; 7,089 of the 7,136 lost were single-sample ASVs); all kept ASVs are tips of the phylogeny; genus named for 97.5% of reads, species 91.0%; job 12462053, 21 min 38 s, 16.4 GB peak | 9,127 | 9,127 |
| 19 rarefied to 1,250 reads: 0 samples dropped (min depth 1,256); 424,364 -> 118,892 ASVs (72% of ASVs, almost all single-sample, receive no reads in the subsample); 11.4 M reads; job 12469331, 1 m 35 s, 2.3 GB | 9,127 | 9,127 |
| 20 core diversity at 1,250 reads (no exclusion): tree sheared to 118,892 tips; observed ASVs median 129 (p10-p90 79-186), Shannon 5.20 (3.80-6.07), Pielou 0.74 (0.60-0.82), Faith's PD 5,706 (3,961-7,636; GG2 branch-length units, root-to-tip median 292); PCoA PC1 weighted UniFrac 28.5%, unweighted 6.6%, Bray-Curtis 5.4%, Jaccard 3.2%; jobs 12471910 (matrices, 2 h 13 m, 152 GB) + 12476714 (report, 14 min) | 9,127 | 9,127 |
| 21 genus table from the unrarefied GG2 table: 160,678,693 reads conserved; 3,002 lineages, 2,309 named genera (97.5% of reads; per-sample median 98.4%, min 32.5%); 251 genera in >= 10% of samples, 79 in >= 50%; 657 single-sample lineages; median 107 named genera per sample (IQR 85-131); job 12472956, 1 m 23 s, 0.86 GB | 9,127 | 9,127 |
| 22 technical PERMANOVA: 9,124 tested (3 with unknown collection year left out of the test only); whole-model R2 weighted UniFrac 4.7%, unweighted 2.8%, Bray-Curtis 1.6%, Jaccard 1.3% (all p = 0.001); marginal collection_year 3.4/1.8/1.0/0.8%, bloom_pct 0.9/0.5/0.4/0.2%, log10_depth <= 0.16%; collection_year has 15 levels 2012-2026 (2023-2026 hold 4/2/6/30 samples); job 12476733, 1 h 58 m, 36 GB | 9,127 | 9,127 |
| 23 microbiotypes: DMM on 276 level-6 lineages with prevalence >= 10% + other; Laplace falls monotonically to K = 10 (5,969,745 at K = 1 -> 5,763,488; no elbow); sizes 1,265 / 1,263 / 1,168 / 1,098 / 916 / 823 / 792 / 703 / 604 / 495, 534 intermediate (5.9%); bootstrap ARI median 0.872 (IQR 0.829-0.907); PAM silhouette 0.137 (K = 2) -> 0.067 (K = 10), prediction strength 0.50 -> 0.19, PAM-vs-DMM ARI 0.17 / 0.19; MT1/MT3 Phocaeicola_A-Bacteroides_H, MT4 Faecalibacterium, MT8/MT10 Prevotella (21.5 / 51.1%), MT2/MT6 Oscillospirales, MT9 oral/aerobic genera; MT5 and MT9 track the high-bloom tertile, MT3 the 2020-2021 samples (26.1% and 16.9% vs 8.5-13.3%) | 9,127 | 9,127 |
| 24 / 24.2 HEI-2010 linked: 2,576 respondents with a total (2,454 from the Nov2022 table, 122 from the 2019 scores; 2,455 also with UPF % energy); median 73.7, IQR 66.0-79.7; by protocol V4 74.0, V5 74.4, mexico-V5 66.5; 0 out-of-bounds, 0 sum mismatches; 2019 vs Nov2022 totals differ by median 0.32 (max 6.1, rho 0.9975); rho(HEI, UPF % energy) = -0.113 | 9,127 | 9,127 |
| 25 diet-aligned resolution: UPF Q1 vs Q4 (2,455 respondents; quartiles within protocol) separates the DMM components on the selection half (V 0.133 at K = 2 -> 0.218 at K = 10) but not on the validation half (V 0.03-0.12, p 0.17-0.79 at every K); rule picks K* = 10; merge map: no component reaches OR 1.5 (MT3 1.49, 1.07-2.06; MT2 0.67, 0.48-0.93) - all 9,127 neutral; see step 29 for the per-cluster reading | 9,127 | 9,127 |
| 26 McCulloch-style: Phenograph (k = 30) finds 11 clusters (9 of 308-2,091 samples, 2 of 175 and 26; modularity 0.608); ARI vs the 10 DMM components 0.204; PERMANOVA (Bray-Curtis on log2 ppm, grouping = the 10 components because the UPF grouping has one level): components R2 18.3%, year bin 1.9%, depth 1.3%, bloom 0.6% (all p = 0.001); 1,326 genus-component pairs at q < 0.01, |log2FC| >= 1 (MT2 167 up / 2 down; MT3 10 / 150; MT9 6 / 197); t-UMAP model saved | 9,127 | 9,127 |
| 27 low-K check: one continuous two-lobed cloud; components at every K are contiguous regions (ARI between consecutive K 0.50-0.74); UPF % energy differs across components at every K (Kruskal-Wallis p 1.5e-7 at K = 2, 3.5e-8 at K = 10; cohort median 24.8%), medians 23.5 vs 26.9% at K = 2 and 22.1-28.9% at K = 10; HEI p <= 0.0057 at every K; Cramer's V (Q1 vs Q4) 0.07-0.15 energy, 0.08-0.13 weight, 0.09-0.16 weight excl. beverages | 9,127 | 9,127 |
| 28 diet by component: at K = 4 UPF medians 23.2 / 26.2 / 27.5 / 25.4 % energy (p = 5.6e-7); by weight 5.9 / 7.2 / 7.1 / 7.1 % (p = 1.2e-5), without beverages 12.9 / 15.0 / 15.6 / 14.5 % (p = 1.1e-5) - component 3 (Phocaeicola_A) highest on every definition; HEI medians 74.5 / 73.3 / 72.8 / 74.1 (p = 0.0048), carried by total/whole fruit, vegetables and sodium; at K = 10 MT3 UPF 28.9% / HEI 71.4 vs MT2 22.1% / 74.6 | 9,127 | 9,127 |
| 29 per-cluster enrichment (1,229 Q1 + Q4 respondents, UPF % energy, within-protocol quartiles): global chi-square significant at K = 2 (p 0.001), 3, 4 (0.0012), 5, 6, 10 (0.002, V 0.146) and Phenograph (0.0011) but not K = 7-9; survivors (BH + CMH on protocol): K = 2 MT1 OR 1.46 / MT2 0.68; K = 4 MT1 0.64; K = 10 MT2 0.63 (39.8% Q4) / MT3 1.59 (59.6% Q4); no Phenograph cluster for % energy (PG6 q 0.059); by weight excl. beverages K = 10 MT3 1.99, PG6 2.04; HEI mirror image on the same clusters (K = 2 MT1 0.64 / MT2 1.56) | 9,127 | 9,127 |

The current tables are both in `metadata/2026-12-09-17-min-depth-after-blooms/`: `feature_table_cohort_depth.biom`
(9,127 samples, 431,500 ASVs, 160.7 M reads, 150-nt Deblur ASVs, blooms removed, >= 1,250 non-bloom reads) and
`agp_metadata_cohort_depth.tsv.gz` (the same 9,127 adults; median age ~48.6; 1,630 with FFQ; text cleaned, dates parsed,
70 `_code` columns, NOVA/UPF variables for FFQ respondents, bloom read columns).
Step 18 adds, in `metadata/2026-12-10-18-greengenes2/`: `feature_table_cohort_gg2.biom` / `table_gg2.qza` (9,127 samples, 424,364 ASVs, 160.7 M reads) and `taxonomy_gg2.tsv` / `taxonomy_gg2.qza` (GTDB-220-style names, e.g. `p__Bacillota_A_368345`, `g__Bacteroides_H_857956` - the numeric suffixes are Greengenes2's disambiguation of polyphyletic GTDB names and must be kept when matching genera across cohorts). Top genera by reads: Phocaeicola_A 12.8%, Bacteroides_H 11.7%, Faecalibacterium 7.7%, Prevotella 7.3%.

Step 14 result (cluster run 2026-12-09): among the 1,550 respondents with energy data, ultra-processed food supplies a
median 21.2% of energy (mean 22.7; p10-p90 7.0-40.6) under the primary assignment and 36.8% under the sensitivity
assignment (yogurt, nuts, cheese, tortillas, burritos counted as NOVA 4). This is well below the ~55-60% of NHANES
adults, consistent with AGP's self-selected, health-aware participants. The largest NOVA-4 energy sources are whole-grain
breads (10% of UPF kcal), chocolate/candy (8%), regular salad dressing (8%), cookies/cakes (7%) and pizza (7%); the
whole-grain-bread item is a medium-confidence assignment and the main reason the high-confidence-only variant differs.

Survey coverage in the cohort (from step 13's report) falls into tiers: core questions answered by ~9,200-9,313
(age, BMI, antibiotics, alcohol, exercise, smoking, sleep, ...); the diet/lifestyle module by ~7,400-7,960 (the 19
diet-frequency items, `types_of_plants`, `level_of_education`, ...); and questions added to later survey versions by
only ~40 (`urbanization_level`, `meal_count`, `freq_abdominal_*`, `oils_frequency_*`, ...) - coded, but not usable.

## Run 2 (2026-12-13): completed FFQ link, and the sensitivity branches

Step 8 linked the FFQ through the 2019 tables, which hold only first-generation kits. The Nov2022 barcode-indexed export adds the
V5 (2020-2022 kits, `10317.X00...` IDs) and mexico-V5 protocols: step 8.2 links **979 more samples (964 participants)** in the
healthy depth-passing set (2,935 FFQ-linked of 11,035 instead of 1,956). Steps 9-28 were therefore re-run on 2026-12-13; the run-1
outputs of steps 15-28 are kept in `metadata/_superseded/run1-v4-ffq-only-2026-12-13/` (never read by any step). Run-2 flow,
primary cohort (step reports of 2026-12-13): step 9 9,721 participants (2,664 with FFQ; the same 9,721 as run 1, 27 of them now
represented by their FFQ-linked sample); step 11 9,313 (2,619 with FFQ); step 14.2 UPF for 2,497 (V4 1,625 / V5 687 / mexico-V5 185;
medians 21.3 / 33.5 / 30.9 % energy - the instrument effect that makes within-protocol quartiles necessary); step 17 **9,127 samples,
2,576 with FFQ** (run 1: 1,630). The flow table above carries the run-2 numbers for every step.

Two sensitivity cohorts run the identical scripts in `sensitivity/<name>/` (made by `scp/lib/make_branch.py`; symlinked scripts, own
`metadata/`, shared raw data and steps 1-4; cohort rule set by `AGP_COHORT`, read by steps 5, 9 and 11; steps 6, 14, 19, 20, 22, 24
are not run there):

| branch | rule | step 5 | step 7 (>= 1,250 reads) | step 9 | step 11 | step 17 | FFQ linked (8.2) / UPF scored (14.2) | step 23 (DMM) | step 25 (diet-aligned K*, validation half) | step 29 (UPF % energy, K = 10 survivors) |
|---|---|---|---|---|---|---|---|---|---|---|
| `noabx` | stool, no antibiotics in past year; one sample per participant; adults 18-100 | 17,437 | 15,828 | 13,769 | 12,520 | **12,238** | 4,278 samples at step 8.2 / 3,407 scored at 14.2 (V4 2,132 / V5 978 / mexico-V5 297) | K = 10, sizes 1,690-690, 756 intermediate (6.2%), bootstrap ARI 0.916 | 3,340 respondents; p < 0.002 at every K >= 2 on the validation half; K* = 10: MT2 UPF-high OR 1.67 (1.27-2.18; 1,636 samples), MT3 UPF-low 0.53 (0.40-0.71; 1,629), 8,973 neutral; HEI check p 2.4e-4 | 1,672 Q1 + Q4; global p 7.5e-9 (V 0.183); MT2 62.3% Q4 OR 1.84 (1.40-2.42), MT3 34.2% Q4 OR 0.48 (0.36-0.65); two survivors at every K; Phenograph PG6 1.55 / PG5 0.65 |
| `noabx-all` | stool, no antibiotics in past year; every sample (repeats kept), every age - the set of the earlier enterotype analysis | 17,437 | 15,828 | 15,828 (rule off) | 15,828 (rule off) | **15,478** (13,470 participants) | 4,278 samples / 3,644 (V4 2,321 / V5 1,023 / mexico-V5 300); 4,198 FFQ samples after step 17 | K = 10, sizes 2,224-864, 946 intermediate (6.1%), bootstrap ARI 0.941 | 3,570 respondents; p <= 0.003 at every K >= 2 on the validation half; K* = 8: MT1 UPF-high OR 1.51 (1.19-1.92; 2,739 samples), MT3 UPF-low 0.56 (0.43-0.72; 2,523), 10,216 neutral; HEI check p 0.030 | 1,791 Q1 + Q4; global p 2.7e-10 (V 0.188); MT3 65.2% Q4 OR 2.10 (1.60-2.75), MT2 33.9% Q4 OR 0.47 (0.35-0.62); two or three survivors at every K; Phenograph (19 clusters) PG5 1.56 / PG4 0.49 |

Branch results are reported in METHODS_AND_RESULTS.md under their own heading and never pooled with the primary cohort.

## Decisions (recorded as made)

| date | decision | reason |
|---|---|---|
| 2026-12-09 | Feature table = Qiita redbiom context `Deblur_2021.09-Illumina-16S-V4-150nt-ac8c0b`, deepest prep per sample | canonical AGP 16S V4 150-nt ASV table; same source used by the Greengenes2 authors and recent AGP reanalyses |
| 2026-12-09 | Taxonomy and phylogeny = **Greengenes2** (not Greengenes 13_8) | current reference; ASVs map directly to GG2 tree tips (`qiime greengenes2 taxonomy-from-table` / `filter-features`), GTDB-consistent names. Note for methods (corrected 2026-12-10): the context is built from Deblur `reference-hit.biom` tables, i.e. after Deblur's *positive filter* - SortMeRNA against Greengenes 13_8 88% OTUs, keeping any sequence that aligns at >= 65% identity / 60% coverage - a coarse 'is it 16S' filter, not a taxonomic or phylogenetic constraint. Qiita offers no unfiltered (`all.biom`) redbiom context; sequences failing that filter are non-16S or artefacts and are not Greengenes2 tips either (GG2's V4 ASVs come from these same Qiita tables), so re-fetching unfiltered tables would add nothing the GG2 filter would keep |
| 2026-12-09 | Minimum depth = 1,250 reads (step 7), computed on the Deblur reference-hit table | threshold of McDonald et al. 2018; affects ~1% of samples (median depth ~15,000) |
| 2026-12-09 | One sample per participant (step 9): prefer the FFQ-linked sample, then the deepest | keeps the diet analysis a subset of the main cohort (same people, same samples); the FFQ-to-sample link is AGP's own; depth is deterministic and needs no date parsing (AGP collection dates are inconsistent) |
| 2026-12-09 | VioScreen FFQ from the AGP FTP (`raw-vioscreen/`), not from Qiita | the Qiita export's `vioscreen_*` columns are empty placeholders |
| 2026-12-09 | FFQ date = `vioscreen_started` (not `vioscreen_finished`) | all 3,800 questionnaires have timestamps; some sessions were left open for days, so `end` is unreliable while `start` is not |
| 2026-12-09 | Age criterion 18-100 as its own step (11), after the cohort; blank age fails | step 5's healthy subset had no age rule; the export holds infants, children and impossible ages (-44 to 147). After the filter height (127-208 cm), weight (42-126 kg) and BMI (18.5-29.9) are all plausible, so no separate numeric-bounds step is needed |
| 2026-12-09 | Dates (step 12): out-of-window dates are flagged, never used to exclude a participant | the ~12 bad timestamps are entry errors; the participants' other data are fine |
| 2026-12-09 | NOVA classification of the 259 VioScreen food groups reused from the July 2026 `upf_microbiome` work; 47 low-confidence bundles reviewed; primary vs sensitivity assignment recorded for yogurt (1 / 4), nuts & peanut butter (1 / 4), other cheese (3 / 4), burritos & tacos (3 / 4, changed from 4), flour tortillas (3 / 4) | see `scp/reference/nova_classification/nova_readme.md`; UPF share will be reported as % energy, primary + sensitivity + high-confidence-only |
| 2026-12-09 | Bloom removal (step 16): the **top 10** of the 20 candidate sequences of Amir et al. 2017 (`newbloom.10.fna`, knightlab-analyses/bloom-analyses commit 998e5bc), exact match at 150 nt, applied identically to every sample; `BLOOM_SET = "all20"` is the alternative and the report shows what it would add; samples whose depth falls below 1,250 afterwards are flagged, not dropped, in that step | Amir et al. 2017 recommend the top 10 for the American Gut cohort (it maximised their age / alpha-diversity positive control); McDonald et al. 2018 cite that filter without stating a count (median 7.9% of reads removed per sample). Reading the paper (PMC5340865) corrected an earlier assumption that all 20 were used. The sequence track (steps 15+) starts only after the cohort is fixed so the metadata steps never need re-running |
| 2026-12-09 | Minimum depth re-applied after bloom removal (step 17), same 1,250 threshold, now on non-bloom reads; the dropped samples are listed with year/season/FFQ comparison | step 7 counted bloom reads toward the threshold because blooms could not be removed before the cohort was fixed; McDonald et al. 2018 counted 1,250 after bloom removal; samples below it could not be rarefied to 1,250 later anyway. Alternative considered and rejected: keep them and rarefy everyone at a lower depth |
| 2026-12-10 | Sequence-track environment = `/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10` (QIIME 2 2024.10.1) with `q2-greengenes2` 2024.1 added by pip; scikit-bio 0.6.0 and scipy 1.13.0 restored after pip downgraded them during the plugin install; `iow` upgraded 1.0.5 -> 1.0.8 (built from source, gcc 11.5) because 1.0.5's metadata pins scikit-bio < 0.6.0 and made the plugin manager fail; verified 2026-12-10: `qiime greengenes2 --help` and `qiime diversity --help` load with scikit-bio 0.6.0 / iow 1.0.8 | the `gg2-rebuild/envs/qiime2-gg2` env no longer starts; the plugin installs cleanly into the 2024.10 distribution; Greengenes2 reference = release 2024.09, `filter-features` against the taxonomy tree as Qiita does |
| 2026-12-10 | Shotgun cohorts will enter the same Greengenes2 namespace through Woltka against WoL2 (verified: all 12,283 genome tips of the GG2 2024.09 taxonomy are WoL2 genome IDs; 3,670 of WoL2's 15,953 genomes have no GG2 tip and need WoL2's `taxonomy/gg2/wol2gg.tsv` proxy mapping); MetaPhlAn/HUMAnN profiles are used within shotgun cohorts only, because their NCBI-style genus names do not map one-to-one onto GG2's GTDB-style names | cross-cohort comparison must share one taxonomy; GG2 is the only reference built for both 16S V4 ASVs and shotgun reads |
| 2026-12-10 | Rarefaction depth 1,250 (step 19), single rarefaction, saved table reused downstream; rarefaction and diversity are separate steps | McDonald et al. 2018 depth; retains all 9,127 samples; a higher-depth sensitivity rarefaction can be added as its own step. Known limitation: lower resolution than the median depth (~12,000) allows |
| 2026-12-10 | Step 20 scripts put `<env>/bin` on PATH themselves; finished alpha/beta artifacts are reused on re-run | first step-20 job (12469405) exited at `faith_pd`: q2-diversity-lib calls the unifrac-binaries executables (`faithpd`, `ssu`) by bare name and `run.sbatch` starts `<env>/bin/python` without activating the environment; resubmitted as job 12470101 |
| 2026-12-10 | Step 20 memory 250 GB (was 62.5 GB) | job 12470101 completed Faith PD and was OOM-killed at `qiime diversity beta` (jaccard, 16 jobs): the rarefied table densifies to ~8.7 GB and scikit-learn copies it per worker; HTC nodes have >= 515 GB |
| 2026-12-10 | PERMANOVA moved out of step 20 into step 22 (own R script via module r/4.5.0, vegan 2.7.3) | job 12471910 produced all four distance matrices and PCoAs (2 h 13 m, 152 GB) and then `qiime diversity adonis` failed inside its `run_adonis.R` wrapper; the matrices are reused, the test is re-run with a script that is on record, with 999 instead of 99 permutations and marginal terms |
| 2026-12-10 | Faith's PD is reported in the native branch-length units of the GG2 2024.09 phylogeny, not rescaled | the raw `2024.09.phylogeny.asv.nwk` has branch lengths median ~20, max 250 (sheared cohort tree: branch median 4.4, root-to-tip median 292, total 1.9 M); values (median 5,706) are therefore ~100x those of a substitutions-per-site tree but are comparable across every cohort placed on the same tree |
| 2026-12-11 | Collection year enters later models as a binned factor (2012-2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022+), not 15 raw levels | step 22: years 2023-2026 hold 4, 2, 6 and 30 samples; raw year is kept in the metadata |
| 2026-12-11 | Microbiotypes: DMM on genus counts with a 10% prevalence filter, K by Laplace; the fitted model (not the clusters) is what the other cohorts receive | count model needs no rarefaction/transform; 10% keeps 251 genera (step 21) and removes the single-sample noise that would otherwise drive extra components; PAM and bootstrap are checks, not the definition |
| 2026-12-11 | Number of final microbiotypes chosen by UPF projection (step 25): smallest K whose Q1-vs-Q4 UPF separation reaches >= 90% of the best K, chosen on a random half of the FFQ respondents and reported on the other half; DMM components with indistinguishable UPF profiles merged; HEI projected afterwards as an independent check, never a selector | user decision 2026-12-11: minimise the number of microbiotypes while maximising the separation of the UPF extremes; split-half avoids a circular association test; HEI and UPF kept separate |
| 2026-12-11 | Merge thresholds: odds ratio of UPF Q4 vs Q1 >= 1.5 -> UPF-high, <= 1/1.5 -> UPF-low, otherwise neutral; UPF defined as % energy (`upf_pct_energy`, 1,508 respondents), not % grams | a 1.5-fold odds change is the smallest effect worth a separate type; % energy is the NOVA/NHANES convention; the 122 respondents without energy data are excluded from the selection only |
| 2026-12-11 | McCulloch-style analyses follow the JAMS code, not only the methods text: ordination is `uwot::tumap` on log2(ppm+1) (JAMS plot_Ordination defaults), log2FC is log2 of the ratio of geometric means of (ppm+1) (JAMS calculate_matrix_stats) | the paper's wording ("t-SNE using uwot") describes JAMS's tUMAP path; following the code makes the comparison with the published figures exact |
| 2026-12-11 | Step-25 result taken at face value: UPF % energy extremes do not define community types in the AGP; the K*/merge outputs are kept on record but a UPF-high type does not exist in these data. Next: UPF as a continuous covariate per DMM component (and per enterosignature), and the resolution question revisited with the user | selection-half V peaks at the top of the K range (a sign of no structure), the validation half never reaches significance, and only one component crosses the OR threshold |
| 2026-12-11 | Step 25 (and 26) run from the saved step-23 fits without waiting for step 23's checks to finish | the DMM fits were on disk after 1.5 h; the PAM / prediction-strength / bootstrap checks at K = 10 take many more hours and do not change the fits |
| 2026-12-12 | Step 23 resumes from saved outputs (fits, PAM table) and computes prediction strength on a seeded 2,000-sample subsample (10 repeats) | job 12477445 reached its 24 h limit in the cross-check stage; PAM-based prediction strength on the full 9,127 x 9,127 matrix is the bottleneck; resubmitted as job 12486301 |
| 2026-12-09 | Ordinal codes (step 13): 0 = none / never / lowest band, higher = more; recency scales reversed so 0 = "not in the past year"; questions asked only after a "yes" (fiber supplement, migraine frequency) start at 1 with 0 filled from the companion column; missing stays blank, never a sentinel such as 999 | one meaning of 0 across all 70 variables; a numeric sentinel would corrupt means and trends the first time it is not filtered out |
| 2026-12-09 | Recoding after the cohort is fixed, one concern per step: 10 text values, 11 age, 12 dates, 13 ordinal scales | each step's change log and codebook make the transformation auditable; steps 1-9 are never revisited |
| 2026-12-09 | Healthy subset (step 5): blank answer fails the rule | a criterion cannot be confirmed from a missing value; matches McDonald et al. 2018 |
| 2026-12-09 | Blanks removed by `env_package` (step 3), not by name matching | lab-assigned field; separates controls from participants exactly |

| 2026-12-13 | FFQ link completed with the Nov2022 barcode-indexed export (step 8.2); UPF (14.2) and HEI (24.2) recomputed from it for all protocols; steps 9-28 re-run; run-1 outputs archived under `metadata/_superseded/` | the 2019 tables hold only first-generation kits: 964 healthy participants with complete FFQs (V5 / mexico-V5) were unlinked - a 57% loss of diet data, the main reason the earlier enterotype analysis had twice our Q1+Q4 contrast |
| 2026-12-13 | corrections and new analyses are sub-numbered steps (8.2, 14.2, 24.2) rather than edits of the original steps; superseded steps stay in place | the original run stays reproducible and comparable; each new step's report states what it supersedes and compares with it on the overlapping respondents |
| 2026-12-13 | UPF quartiles cut within FFQ protocol (V4 / V5 / mexico-V5) from step 25 onward; `ffq_protocol` a covariate in the adjusted test (25) and a CMH stratum (29); HEI quartiles kept overall, with a within-protocol variant | V5 reports a higher UPF share than V4 on the same foods (medians 33.5 vs 21.3% energy here; the UPF-project crosswalk shows ~9 points persist on the shared items) - an instrument effect, not diet; HEI is an absolute 0-100 scale |
| 2026-12-13 | mexico-V5 respondents included, as their own protocol stratum | they are AGP participants with complete FFQ data; the stratification carries their own quartile cut-points and baseline; 36 Mexican food items were assigned NOVA groups (listed for review in `nova_all_protocols_readme.md`) |
| 2026-12-13 | NOVA key for V5-only food codes taken from the AGP UPF project's crosswalk (`vioscreen_nova_crosswalk_v2.tsv`, keyed on VioScreen food code); V4 items keep the step-14 decisions; same-code columns inherit by name prefix then by code | reuse of an existing, documented classification instead of a second hand classification; V4 decisions unchanged so run-2 V4 values equal run-1 values (rho = 1.000) |
| 2026-12-13 | two sensitivity cohorts: `noabx` (no-antibiotic stool, one per participant, adults) and `noabx-all` (every no-antibiotic stool sample, all ages) run through the same scripts (`make_branch.py`, `AGP_COHORT`) | the user asked for both: `noabx` is the primary cohort with one rule changed; `noabx-all` reproduces the earlier enterotype analysis' sample set (repeat samples violate independence in the per-cluster tests and are flagged as such) |
| 2026-12-13 | step 29 reproduces the earlier per-cluster test (Fisher, BH, CMH on protocol) on every clustering, K = 2..10 and Phenograph, for four contrasts | the earlier analysis found two of 18 clusters shifted (OR 1.88 / 0.53) with n = 1,435; we had tested only DMM components with n = 756 and a stricter type-defining rule - the same test on the same kind of clusters is the fair comparison |
| 2026-12-13 | steps 23 and 24.2 read the step-17 table when the step-20 table is absent (sensitivity branches skip rarefaction / core diversity) | the covariates they need (collection year, bloom %, non-bloom depth) are already in the step-17 table; alpha diversity is not needed for the diet question |

| 2026-12-13 | step-26 R script renamed `mcculloch.R` -> `tumap_phenograph_mcculloch.R` (method + source paper) | file names should say what a script does; the author name alone was ambiguous |

## Facts about the export worth knowing

- `age_years`, `bmi`, `country` and every `vioscreen_*` column are empty placeholders; use
  `host_age`, `host_body_mass_index`, `host_height` / `host_weight`, `country_of_birth`,
  `country_residence`, `geo_loc_name`. VioScreen FFQ data must come from the AGP FTP.
- There is no `income` column.
- Lab blanks carry the literal string `control sample` in participant fields; step 1 treats it
  as missing. Blanks have `env_package = misc environment`; step 3 removes them on that field.
- `host_body_mass_index` and `host_age` contain impossible values (BMI up to 1.1 million, age
  below 0 and above 170) - plausibility bounds are a later step.
- Boolean checkbox fields mix `true/false/TRUE/FALSE`; education has a case-variant duplicate.
- `host_subject_id` values are hashed IDs wrapped in list brackets, e.g. `['3fa65b...']`; consistent, so grouping
  works, but strip the brackets when recoding.
| 2026-12-13 | Step 25's half-split rule and step 29's per-cluster test are both reported; the per-cluster test on all Q1 + Q4 respondents is the sensitive reading, the half-split rule the conservative one | in the primary cohort the half-split rule finds nothing (about 615 respondents per half) while step 29 finds the K = 2 / K = 4 / K = 10 shifts; in `noabx` both agree |
| 2026-12-13 | Step 26's PERMANOVA uses the 10 DMM components as the grouping whenever the UPF-derived grouping has a single level (primary cohort) | a one-level factor cannot enter adonis2; the R2 of the components (18.3%) is not comparable with the R2 of the 3-level grouping in the branches (6.2% in `noabx`) |
