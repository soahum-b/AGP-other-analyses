# AGP-enzyme-analysis

Inferred enzyme content (PICRUSt2 2.6.3) of the American Gut Project cohort of `AGP-analysis`, mucin-degradation and
lipid A / LPS (Lpx) enzyme sets, enzyme microbiotypes and their association with ultra-processed-food intake.
Local mirror of `/ix1/ddavar/AGP/AGP-enzyme-analysis` on the Pitt HTC cluster; same layout on both. Companion to
`AGP-analysis` (genus microbiotypes vs UPF) and `AGP-other-cohort-comparison`. The plan and the decisions taken in
advance are in `PLAN.md`; the manuscript-style record is `METHODS_AND_RESULTS.md`.

## Layout

```
AGP-enzyme-analysis/
├── PLAN.md                      reference document: question, inputs, steps, decisions recorded in advance
├── env.sh                       source before running a step: AGP_COHORT (primary | noabx | noabx-all), AGP_HEI_STEP
├── metadata/
│   ├── raw/                     downloads and hand-supplied inputs, never edited (dbCAN tables, gene lists) with provenance
│   └── <date>-<step>/           output of scp/<date>-<step>/main.py (same name): tables, report.md, variable_codebook.md/.csv,
│                                commands.sh (the exact commands run), notes_for_docs.md
└── scp/
    ├── lib -> ../../AGP-analysis/scp/lib   shared code of the sister project (codebook, figio.py, submit.sh); not a step
    └── <date>-<step>/main.py    one step = one folder = one script; run from inside the folder
├── METHODS_AND_RESULTS.md       methods and results, updated after each cluster run (numbers cite the step reports)
└── sensitivity/<name>/          sensitivity branches (symlinked scripts, own metadata/), created later; not yet present
```

Every step writes to `metadata/<its own folder name>/`: its tables, `report.md` (every number the documents quote),
`variable_codebook.md/.csv` (every variable of the step's main table) and `commands.sh`.

## Steps, in run order

| step folder | rule | input | main output |
|---|---|---|---|
| `2026-12-14-1-input-asv-table` | keep ASVs with >= 2 reads summed over the cohort (the filter of `enzyme/agp/run_min2`); no sample removed; `seqs.fna` with id = sequence = ASV id | `AGP-analysis/metadata/2026-12-09-17-min-depth-after-blooms/feature_table_cohort_depth.biom` (431,250 ASVs x 9,127 samples) | `table.biom` (306,815 ASVs x 9,127 samples; 99.923 % of reads; per-sample median 99.93 %, min 97.37 %), `seqs.fna`, `asv_filter_summary.csv` |
| `2026-12-14-2-picrust2` | PICRUSt2 2.6.3 on the step-1 table: EPA-ng placement in the default bacterial reference, hsp.py (16S + NSTI, EC, KO), metagenome tables with PICRUSt2's normalisation functions and a sparse product (max NSTI 2; EC, KO; unstratified), pathway_pipeline.py (MetaCyc; KEGG pathways and modules from KO with the shipped mapfiles, `--no_regroup`), add_descriptions.py; 16 CPU SLURM job (120 GB, then 250 GB after an OOM at hsp KO; stages resumable) | step 1 `table.biom`, `seqs.fna` | `EC_unstrat.tsv.gz` (3,027 ECs), `KO_unstrat.tsv.gz` (9,235 KOs), `path_abun_unstrat.tsv.gz` (555 MetaCyc pathways; 211 KEGG pathways, 320 KEGG modules in `pathways_kegg_out/`, `modules_kegg_out/`), `marker_nsti.tsv.gz`, `sample_nsti.csv` (weighted NSTI median 0.0248, IQR 0.0185-0.0328, max 0.1549); 305,773 of 306,815 ASVs placed, 98 dropped at NSTI > 2 (0.009 % of reads) |
| `2026-12-14-3-enzyme-reference-sets` | enzyme reference sets from the dbCAN-sub substrate and subfamily tables (rows with host-glycan / sialic-acid / mucin / O-glycan substrates) and the user's Lpx list; tiers core / host_glycan / optional_sulfatase; KO ids from the PICRUSt2 2.6.3 map files and a KEGG REST snapshot of 2026-12-14; membership in the PICRUSt2 EC and KO tables recorded | `metadata/raw/2026-12-14-3-enzyme-reference-sets/` (dbCAN CSVs, provenance.md) | `mucin_degradation_ec_set.csv` (core 10 ECs, 5 scoreable: 3.2.1.18 / .50 / .51 / .52 / .97; host_glycan 30, 21 scoreable; sulfatase 3), `unresolvable_ecs.csv` (2 EC strings, 15 family rows), `lps_lipidA_ec_set.csv` (11 genes, 10 scoreable; LpxT absent) |
| `2026-12-15-4-enzyme-profiles` | per sample: copies and ppm of total EC copies for every scoreable set EC; scores = sums of ppm over the scoreable ECs (mucin_core, mucin_broad, mucin_sulfatase, lps); genus contributions from `seqtab_norm` x `EC_predicted` summed per GG2 genus (checked against `EC_unstrat`, max abs diff 7e-10); summaries by protocol, genus microbiotype, DMM component; NSTI check | step 2 tables, step 3 sets, AGP steps 18 / 25 / 26 | `enzyme_scores.csv`, `sample_enzyme_profiles.csv` (sample-level; cluster only), `genus_contributions_<set>.csv`, `score_summary_by_group.csv`, `nsti_check.csv`, 6 figures + panels |
| `2026-12-15-5-pathways` | MetaCyc / KEGG pathway / KEGG module abundances as ppm of each table's total; set-linked pathways via the PICRUSt2 map files (KO for KEGG, EC -> reaction for MetaCyc); Spearman with the step-4 scores; by genus microbiotype; no diet statistics | step 2 pathway tables, step 3 KO ids, step 4 scores | `pathway_abundance_summary.csv` (1,086 pathways), `pathways_with_set_ecs.csv` (33 set-linked, 30 predicted), `pathway_vs_score.csv`, `pathway_by_microbiotype.csv`, heatmap + panels |
| `2026-12-15-6-enzyme-microbiotypes` | DirichletMultinomial (R 4.5.0, `dmm_enzyme.R`, seeds as AGP step 23) K = 1..8 on rounded copies of the 5 scoreable core mucin ECs (primary), the 26 core + host-glycan ECs (broad) and the 10 Lpx ECs (secondary); K selection on a random half of the 2,455 UPF respondents (seed 20261211; selection 1,183 / hold-out 1,272): four-quartile Cramer's V (primary) and step-25 Q1-vs-Q4 V (sensitivity), 90 %-of-best rule; adjusted multinomial LR p (protocol, year bin, bloom %, log depth, sample NSTI); crosstab + ARI vs genus microbiotypes, DMM K = 2 / 4 / 10, Phenograph | step 4 profiles, AGP steps 25 / 26 | `k_selection.csv`, `k_star.csv` (core 8 / 8, broad 6 / 8, LPS 4 / 8 - core at the K_MAX boundary), `assignments_enzyme_all_K*.csv` and `enzyme_microbiotypes.csv` (cluster only), `component_profiles.csv`, `crosstab_vs_genus_microbiotypes.csv`, `ari_vs_genus_clusterings.csv`, 4 figures + panels |
| `2026-12-15-7-upf-association` | step 29 / 29.2 procedures (helpers imported from AGP-analysis) on every enzyme clustering (core K = 2..8, broad K*, LPS K*) x contrast (UPF % energy, % weight, % weight excl. beverages, HEI): Q4 vs Q1 OR + Woolf CI + BH + CMH on protocol / year bin, Cochran-Armitage trend Q1-Q4, Q4-vs-rest / Q1-vs-rest, composition (all four quartiles in every figure); continuous: Spearman pooled and within protocol, OLS with protocol, year bin, bloom %, log depth, sample NSTI (HC3) per 10 % energy / 10 HEI points, per score and per EC (log2 ppm + 1) | step 6 clusterings, step 4 scores, AGP step 26 coordinates | `enrichment_per_cluster.csv` (244 rows), `trend_per_cluster.csv`, `global_tests.csv`, `score_vs_diet.csv`, `ec_vs_diet.csv`, 20 figures + panels |
| `2026-12-15-6.2-enzyme-microbiotypes-extended-K` | DMM extended to K = 1..16 for the three matrices (step-6 fits K = 1..8 reused label-for-label; K = 9..16 fitted with the same seed scheme); K selection repeated on the step-6 halves with both criteria; plateau assessment (dV/dK over K = 9..16, K within 1 SE of the best V, hold-out V and p per K); continuum check (components ordered by median score, Bacteroides_H share, neighbour IQR overlap, posterior by K) | step 6 fits and split, step 4 profiles | `k_selection_extended.csv`, `k_star_extended.csv` (core 14 / 9, broad 13 / 15, LPS 14 / 15; none at K_MAX), `plateau_assessment.csv`, `component_gradient.csv`, `enzyme_microbiotypes_extended.csv` (cluster only), 4 figures + panels |
| `2026-12-15-7.2-upf-association-extended-K` | step-7 tests for the core clusterings at K = 9..16 and the broad / LPS clusterings at their changed K*, all four contrasts; survival table across K = 2..16 (step-7 rows for K <= 8 read, not recomputed) | step 6.2 assignments, step 7 tables, step 4 scores | `survival_by_K.csv`, `enrichment_per_cluster_extended.csv` (623 rows), `trend_per_cluster_extended.csv`, `global_tests_extended.csv`, 13 figures + panels |
| `2026-12-15-6.3-enzyme-microbiotype-figures` | figure-only step: one t-UMAP per clustering (core K 2/4/8/9/14, broad 2/4/6/8/13/15, LPS 2/4/8/14/15; boxed labels, legend outside) and one card per enzyme microbiotype (samples on the map with n and posterior; EC profile vs cohort; top-10 contributing genera vs cohort; UPF Q1-Q4 composition vs baseline with the step-7 / 7.2 OR, q, CMH p, trend z); every card panel also as a single file; no statistic recomputed | steps 4, 6, 6.2, 7, 7.2; AGP step 26 coordinates | 16 maps, 128 cards, 512 card panels (PNG + SVG + PDF), `figure_index.csv`, `panels/README.md`, `panel_coverage.csv` (steps 4-7.2: 326 panels for 56 combined figures) |
| `2026-12-15-8-upf-extremes-on-enzyme-maps` | figure-only: for each step-6.3 clustering (core K 2/4/8/9/14; broad K 2/4/6/8/13/15; lps K 2/4/8/14/15) the UPF % energy Q1 (blue) / Q4 (red) respondents on the step-26 t-UMAP with boxed component labels, and the Q4 / Q1 share per component (Wilson CI, baseline dashed, n) with the step-7 / 7.2 Q4-vs-Q1 OR; counts recomputed from the labels and checked against steps 7 / 7.2 (0 mismatches); no new test | steps 6.3, 7, 7.2 labels and tables; AGP step 26 coordinates | `upf_extremes_<matrix>_K<k>.{png,svg,pdf}` (16 figures, 32 panels), `upf_extremes_by_component.csv`, `figure_index.csv`, report, codebook |

## Run

```bash
cd AGP-enzyme-analysis
source env.sh                                   # AGP_COHORT=primary, AGP_HEI_STEP=2026-12-13-24.3-link-hei-upf-reviewed
cd scp
(cd 2026-12-14-1-input-asv-table && /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py)   # needs biom; a few minutes
(cd 2026-12-14-2-picrust2 && /ihome/ddavar/sba50/.conda/envs/picrust2/bin/python main.py --write-sbatch && sbatch run.sbatch)   # 16 CPU / 250 GB SLURM job, ~5.5 h; resumable (finished stages are skipped)
(cd 2026-12-14-2-picrust2 && /ihome/ddavar/sba50/.conda/envs/picrust2/bin/python main.py --report-only)   # rebuild report.md from existing outputs (or sbatch report.sbatch)
(cd 2026-12-14-3-enzyme-reference-sets && /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py)   # enzyme sets; seconds
(cd 2026-12-15-4-enzyme-profiles && MPLBACKEND=Agg /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python main.py)   # profiles, scores, genus contributions; minutes
(cd 2026-12-15-5-pathways && MPLBACKEND=Agg /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python main.py)
(cd 2026-12-15-6-enzyme-microbiotypes && MPLBACKEND=Agg /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python main.py)   # DMM via dmm_enzyme.R (R 4.5.0); see commands.sh for the sbatch wrapper
(cd 2026-12-15-7-upf-association && MPLBACKEND=Agg /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python main.py)
(cd 2026-12-15-6.2-enzyme-microbiotypes-extended-K && MPLBACKEND=Agg /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python main.py)   # K = 1..16; sbatch run.sbatch (16 CPU / 64 GB, ~1 h)
(cd 2026-12-15-7.2-upf-association-extended-K && MPLBACKEND=Agg /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python main.py)
(cd 2026-12-15-6.3-enzyme-microbiotype-figures && MPLBACKEND=Agg /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python main.py)   # figures only, ~15 min
(cd 2026-12-15-8-upf-extremes-on-enzyme-maps && MPLBACKEND=Agg /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python main.py)   # figures only
# sensitivity branches: not run - steps 2-7 need a PICRUSt2 run per branch (AGP_COHORT=noabx | noabx-all), ~5.5 h and 250 GB each
```

Python for the table steps: `redbiom_env` (pandas, biom-format). PICRUSt2 2.6.3: `/ihome/ddavar/sba50/.conda/envs/picrust2`
(its python has pandas, biom and scipy, so step 2's report is written by the same job). Figures: the
`qiime2-amplicon-2024.10` python with `MPLBACKEND=Agg`.

## Inputs

- `AGP-analysis/metadata/2026-12-09-17-min-depth-after-blooms/feature_table_cohort_depth.biom` - bloom-filtered ASV table of
  the analysis cohort (431,250 ASVs x 9,127 samples; ASV ids are the 150-nt Deblur sequences). The sensitivity branches read the
  step-17 table of `AGP-analysis/sensitivity/<name>/`.
- `AGP-analysis/metadata/2026-12-11-25-diet-aligned-microbiotypes/agp_metadata_cohort_microbiotype_final.tsv.gz` - diet
  variables (`upf_pct_energy`, `upf_quartile`, `ffq_protocol`, `hei_total`) and genus microbiotypes (reviewed NOVA key, `AGP_HEI_STEP`).
- `AGP-analysis/metadata/2026-12-10-18-greengenes2/` - Greengenes2 taxonomy of the ASVs.
- `metadata/raw/` - dbCAN substrate and subfamily -> EC tables and the user's Lpx gene list (added by step 3, with provenance).
- PICRUSt2 2.6.3 default bacterial reference (`default_files/bacteria`, `bac_ref`), default trait tables (16S, EC, KO) and
  the MetaCyc / KEGG mapfiles shipped with the package.

## Decisions (recorded as made)

| date | decision | reason |
|---|---|---|
| 2026-12-14 | Project started as a sibling of `AGP-analysis`, reusing its `scp/lib` by symlink and its step-17 table as the only sequence input; the decisions taken in advance are in `PLAN.md` section 5 | one pipeline of record for the ASVs; the enzyme work never re-filters samples |
| 2026-12-14 | ASV filter >= 2 reads over the cohort before PICRUSt2 (step 1): 124,435 singletons removed, 0.077 % of reads | singletons carry no abundance worth predicting genes for and each ASV costs a placement and a hidden-state prediction; 43 samples lose 1-2.6 % of their reads, none more; the same filter as run_min2 keeps the cross-check comparable |
| 2026-12-14 | PICRUSt2 2.6.3 with its default *bacterial* reference (`bac_ref`, the 2.6 database with GTDB-style genome accessions), not the legacy `oldIMG` prokaryotic reference | the package default; the same reference as run_min2, so the cross-check compares like with like; archaeal ASVs are placed against bacterial genomes and carry high NSTI, which the NSTI filter and covariate handle |
| 2026-12-14 | Step-2 memory 250 GB instead of the planned 120 GB | the KO hidden-state prediction over the 305,773-tip tree with 16 R workers was OOM-killed at 120 GB (job 12522882; sacct MaxRSS 119.9 GiB at the 120 GiB limit); the dense KO copy-number matrix of the metagenome stage peaked at 184 GiB |
| 2026-12-15 | Stages 05-06 (metagenome tables) run inside `main.py`: PICRUSt2's `drop_tips_by_nsti`, `norm_by_marker_copies`, `calc_weighted_nsti` are imported and called unchanged, and the per-sample loop of `unstrat_funcs_only_by_samples` is replaced by the identical sum as a sparse matrix product | the package loop ran at ~4 s per sample on the dense 305,773-ASV copy-number matrix (~10 h EC, ~30 h KO projected; job 12525997 stopped in it); the product gives the same numbers in minutes, verified against the package's own output (`metagenome_product_check.csv`: 0 differing cells on the full `seqtab_norm` / `weighted_nsti`, and on all smoke-test tables including `pred_metagenome_unstrat`) |
| 2026-12-14 | No stratified (`--strat_out`) metagenome table | the contributional table for 9,127 samples x 305,773 ASVs is far larger than `EC_predicted` x `seqtab_norm`, from which step 4 computes genus contributions exactly |
| 2026-12-14 | KEGG pathways and modules from the KO table with the mapfiles shipped in PICRUSt2 (`KEGG_pathways_to_KO.tsv`, `KEGG_modules_to_KO.tsv`), `--no_regroup`, MinPath + gap filling as for MetaCyc | the only KEGG mapping available offline; its KEGG release is the one frozen in the package and is stated in the methods |
| 2026-12-14 | `KO_unstrat.tsv.gz` carries KO ids without the `ko:` prefix of the 2.6 database (a streamed copy of `pred_metagenome_unstrat.tsv.gz`), and the KEGG pathway / module runs read that copy | the shipped `KEGG_*_to_KO.tsv` mapfiles use plain `K00001`; with the prefixed table `pathway_pipeline.py` finds no pathway at all (seen on the 296-ASV smoke test) |
| 2026-12-15 | Cross-check against run_min2 on relative abundance (EC / total EC per sample), not absolute copies | run_min2's per-sample totals are nearly constant (IQR 678,663-819,086: it was computed on a depth-normalised table) while this run's scale with depth (IQR 3,598,231-9,487,797); on relative abundance the 8,742 shared samples agree (sialidase rho 0.879, LpxA 0.972, per-sample EC profile median rho 0.965) |
| 2026-12-14 | dbCAN row selection = high-level substrate host glycan / sialic acid, or curated substrate naming mucin / O-glycan / host glycan | captures the 18 mucin rows and the 87 host-glycan rows plus the GH95 / GH112 rows that name host glycans under another high-level label |
| 2026-12-14 | core tier = pre-specified ECs + any EC whose dbCAN row names mucin explicitly | the explicit-mucin rule added no resolved EC beyond the pre-specified 10; it added the unresolvable 3.2.1.- (GH16, GH20) |
| 2026-12-14 | an EC carried by both core and host-glycan rows is scored once, in the core tier | ECs are reaction-level; double counting across tiers would inflate the broader score |
| 2026-12-14 | sulfatase tier = 3.1.6.14, 3.1.6.4, 3.1.6.1 (curated; not dbCAN) | GlcNAc-6S / Gal-6S / Gal-3S are the mucin sulfate esters; 3.1.6.8 (sulfatide) and the GAG-specific 3.1.6.12/.13/.18 excluded; 3.1.6.1 kept only because Gal-3S mucin sulfatases have no dedicated EC |
| 2026-12-14 | KO ids from PICRUSt2 ko_info [EC:] tags, with current KEGG as a second column | PICRUSt2's map files are the ones the KO table was built with; the KEGG snapshot shows later KOs (K19803 lpxT, K25767) that PICRUSt2 cannot predict |
| 2026-12-14 | LpxL 2.3.1.241 and LpxP 2.3.1.242 kept as separate rows | both PICRUSt2 ko_info and KEGG 2026-12 assign distinct ECs; the user's note that they share an EC is recorded in the note column |
| 2026-12-14 | ECs absent from the PICRUSt2 EC table stay in the set with in_picrust2_ec_table = False | step 4 scores only the flagged ECs and states which core ECs (3.2.1.111, 3.2.1.217, 3.2.1.49, 3.2.1.63, 4.2.2.15) are unscoreable |
| 2026-12-15 | relative abundance = copies / total EC copies of the sample (ppm) | removes the per-sample scale of PICRUSt2 copies (depth x genome content) so that scores compare across samples |
| 2026-12-15 | scores sum relative abundances over the SCOREABLE ECs of a set; unscoreable ECs are excluded, not zero | 5 of 10 core, 9 of 30 host-glycan and 1 of 11 Lpx ECs are not PICRUSt2 EC columns; a zero would misstate the evidence |
| 2026-12-15 | genus contributions recomputed from the sparse normalised ASV table x EC_predicted rather than PICRUSt2 --strat | identical arithmetic (checked against EC_unstrat, max abs difference 6.98e-10 copies), without the per-ASV stratified table of 300k ASVs x 9k samples |
| 2026-12-15 | sensitivity branches (noabx, noabx-all) not run | they have no PICRUSt2 run (step 2 was run for the primary cohort only); the script reads sensitivity/<name>/ when AGP_COHORT is set |
| 2026-12-15 | relative abundance per table (ppm of the sample's total MetaCyc / KEGG-pathway / KEGG-module abundance) | the three tables have different scales (MinPath vs KO sums); within-table normalisation keeps them comparable across samples |
| 2026-12-15 | set membership by map-file ids (KO for KEGG, reaction for MetaCyc), scoreable and unscoreable ECs alike | documents where the sets sit in the pathway hierarchy; abundance evidence comes only from the scoreable ECs (stated in every table) |
| 2026-12-15 | no diet statistics | reserved for step 7 so the pathway view stays descriptive |
| 2026-12-15 | DMM on rounded copies of the scoreable set ECs; no prevalence filter / 'other' pool | the matrix is a pre-specified set of 5-26 ECs; zero-total features dropped, zero-total samples unassigned |
| 2026-12-15 | K selection: four-quartile Cramer's V (primary) with the step-25 Q1-vs-Q4 V as sensitivity; 90%-of-best rule on a random half, reported on the other half | PLAN.md section 5; both reported because the criteria can disagree |
| 2026-12-15 | random half drawn with numpy default_rng(20261211) over all UPF respondents | same seed value as step 25, but the split is not R's sample() and covers Q2 / Q3 too; the Q1-vs-Q4 criterion uses the Q1 + Q4 members of the same halves |
| 2026-12-15 | adjusted test adds sample NSTI to the step-25 covariates | an enzyme-UPF association that tracks NSTI would be a reference-coverage artefact (PLAN.md section 3) |
| 2026-12-15 | sensitivity branches not run | no PICRUSt2 run for noabx / noabx-all |
| 2026-12-15 | step-29 / 29.2 functions imported from AGP-analysis rather than copied | identical statistics and figure conventions for the genus and the enzyme microbiotypes |
| 2026-12-15 | sample NSTI added to the step-31 covariate set of the continuous models | a score-UPF slope that tracks reference coverage is an artefact (PLAN.md section 3) |
| 2026-12-15 | per-EC outcome log2(ppm + 1) | ppm are right-skewed with zeros; the log2 scale gives slopes in fold-change units |
| 2026-12-15 | every composition figure shows Q1-Q4 with the cohort baseline dashed | PLAN.md section 5 (the user's request after steps 27 / 29) |
| 2026-12-15 | sensitivity branches not run | no PICRUSt2 run for noabx / noabx-all |
| 2026-12-15 | Step 6 K* reported with the flag `k_star_at_k_max` when the 90 %-of-best rule lands on K = 8: the core matrix (both criteria), the broad matrix (Q1-vs-Q4) and the LPS matrix (Q1-vs-Q4) do; these are boundary values, not optima, and the hold-out V (core 0.051, p 0.98) shows there is no UPF structure to resolve | an honest K selection must say when the curve has not plateaued |
| 2026-12-15 | Sensitivity branches (noabx, noabx-all) not run for any step: PICRUSt2 was run for the primary cohort only; each script reads `sensitivity/<name>/` when `AGP_COHORT` is set | each branch needs its own ~5.5 h / 250 GB PICRUSt2 run; deferred until the primary result warrants it |
| 2026-12-15 | Step 6.2: K range extended to 16 after the user asked why K stopped at 8; the step-6 fits for K = 1..8 are reused (verified label-for-label) and only K = 9..16 are new; same selection / hold-out halves | the step-6 K* sat at the K_MAX boundary; the extension must not alter the step-6 solutions and must be comparable point by point |
| 2026-12-15 | Plateau rule: dV/dK over K = 9..16 <= 0.0025 per K, or best V reached within 1 SE at K <= 8; the selection-half gain K8 -> K16 is reported next to the hold-out |V16 - V8| | a V gain smaller than its own sampling error is not a gain; a heuristic, stated as such |
| 2026-12-15 | Continuum check: components ordered by median set score with Bacteroides_H share, neighbour IQR overlap and assignment posteriors along the ladder | decides whether added components isolate distinct EC patterns or split a gradient |
| 2026-12-15 | Step 7.2 reads the step-7 tables for K <= 8 and retests only the new K and the changed broad / LPS K* | identical fits give identical results by construction |
| 2026-12-15 | Step 6.3: individual figures per clustering and per enzyme microbiotype, plus every panel as its own file; the cards of clusterings never tested in steps 7 / 7.2 (broad K2 / K4, LPS K2) show the composition without a test and say so; a 16-colour palette indexed by component number is shared by maps and cards (differs from the 12-colour palette of steps 6 / 6.2 at K >= 13) | the user asked for individual figures (grouped ones are hard to review, easy to present from); both forms are kept |
| 2026-12-15 | Shares in panel (b) use all four quartiles of the component's respondents as denominator (Q4 share + Q1 share < 100 %), baseline = cohort share (Q4 24.9 %, Q1 25.1 %) | the step-7 q4_share (Q4 / (Q1 + Q4)) and q1_share are complementary and would show one number twice |
| 2026-12-15 | broad K 2 / 4 and LPS K 2 show the composition only | not tested in steps 7 / 7.2; this step runs no test |
