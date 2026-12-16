# AGP-enzyme-analysis - plan and reference document

Written 2026-12-14. Companion to `AGP-analysis` (genus microbiotypes vs ultra-processed food) and `AGP-other-cohort-comparison`.
Status 2026-12-15: steps 1-7 and 6.2 / 7.2 (K extended to 16) complete for the primary cohort (see README.md step table and METHODS_AND_RESULTS.md); sensitivity branches pending a PICRUSt2 run each. Section 7 open questions: sulfatase tier implemented as 'optional_sulfatase' (3.1.6.14, 3.1.6.4, 3.1.6.1); LpxL / LpxP confirmed distinct ECs in PICRUSt2 and KEGG; shotgun validation still open. This document is updated as steps complete (each step adds a row to README.md and a section to METHODS_AND_RESULTS.md, as in the sister projects).

## 1. Question

Can the AGP 16S profiles be mapped to enzyme content, and do samples differ in their **mucin-degradation enzyme** capacity (and, secondarily, in the **lipid A / LPS biosynthesis (Lpx) pathway**) in a way that defines "enzyme microbiotypes" - and do those enzyme microbiotypes align with ultra-processed-food intake (UPF % energy, quartiles within FFQ protocol) the way the genus microbiotypes did?

Chain: bugs (ASVs, AGP-analysis step 17) -> inferred genes (PICRUSt2: EC, KO, MetaCyc/KEGG pathways) -> enzyme sets (mucin degradation; Lpx) -> per-sample enzyme profiles and scores -> enzyme microbiotypes (DMM) -> UPF association (all four quartiles).

## 2. Inputs

| input | source | notes |
|---|---|---|
| ASV table, bloom-filtered, >= 1,250 non-bloom reads | `AGP-analysis/metadata/2026-12-09-17-min-depth-after-blooms/feature_table_cohort_depth.biom` (431,250 ASVs x 9,127 samples) | primary cohort; the branches noabx / noabx-all have their own step-17 tables |
| ASV sequences | the ASV IDs are the sequences (Deblur 150 nt) | written to `seqs.fna` in step 1 |
| diet variables | `AGP-analysis/metadata/2026-12-11-25-diet-aligned-microbiotypes/agp_metadata_cohort_microbiotype_final.tsv.gz` (reviewed NOVA key v3 through AGP_HEI_STEP = 24.3) | `upf_pct_energy` (primary exposure), `upf_quartile` (within protocol), HEI, `ffq_protocol`, genus microbiotype, `dmm_component` |
| genus microbiotypes and t-UMAP | AGP step 25 `resolve/assignments_all_K.csv`; step 26 `mcculloch/tumap_coordinates_clusters.csv` | overlays and crosstabs |
| GG2 taxonomy of ASVs | AGP step 18 | genus of each ASV for "which bugs carry the enzymes" |
| dbCAN substrate mapping | `dbCAN-sub.substrate.mapping.csv` (754 rows: substrate, CAZy family, enzyme name, EC) | 18 rows name mucin / mucin-type O-glycans; 87 rows are "host glycan" |
| CAZy subfamily -> EC | `subfam_EC_mapping.csv` (4,549 rows) | provenance for family -> EC links |
| Lpx / LPS gene list | user-supplied: LpxA 2.3.1.129, LpxB 2.4.1.182, LpxC 3.5.1.108, LpxD 2.3.1.191, LpxH 3.6.1.54, LpxK 2.7.1.130, WaaA 2.4.99.12, LpxL 2.3.1.241, LpxM 2.3.1.243, LpxP 2.3.1.242, LpxT 2.7.4.29 | the user's note flags LpxL / LpxP as sharing an EC; the list gives 2.3.1.241 and 2.3.1.242 - both kept, the overlap recorded in step 3 |
| PICRUSt2 | conda env `/ihome/ddavar/sba50/.conda/envs/picrust2`, PICRUSt2 2.6.3, default prokaryotic reference | previous run on the 14,616-sample enterotype cohort: `/ix1/ddavar/AGP/enzyme/agp/run_min2/` (74,884 ASVs with >= 2 reads; place_seqs 27 min / 30 GB, hsp KO 30 min / 22 GB) - used only as a cross-check |

## 3. What PICRUSt2 gives, and its limits

PICRUSt2 places each ASV in a reference tree of sequenced genomes, predicts its 16S copy number and gene-family content (EC numbers, KOs) by hidden-state prediction from the nearest genomes, divides each ASV's abundance by its 16S copy number, and sums gene content over the ASVs of a sample. Output: per-sample EC and KO abundance tables (copies), optional per-ASV ("stratified") contributions, and MetaCyc pathway abundances via MinPath.

**NSTI** (nearest sequenced taxon index) is the branch-length distance (substitutions per site) from an ASV to its nearest reference genome. It is the reliability measure of the inference: about 0 = a close genome exists and the inferred content is essentially that genome's; > 2 = no useful relative (PICRUSt2 drops the ASV by default). Per sample we report the abundance-weighted mean NSTI (typical human gut 0.05-0.15). Samples dominated by poorly sequenced lineages - for this cohort possibly the uncultured Oscillospirales markers of the genus UPF-low type (PeH17, SFMI01, RUG13077, CAG-273) - will have higher NSTI and less reliable predictions. NSTI is reported in every step and enters the step-7 models as a covariate: an enzyme-UPF association that tracks NSTI is a reference-coverage artefact, not biology.

Limits stated in every report: (1) inferred, not measured, gene content - the shotgun cohorts (UPMC, PRIMM, MD Anderson WGS) can later check the same EC sets directly; (2) 16S V4 cannot separate strains, and mucin-degradation capacity varies within genera, so the prediction reflects the reference consensus of the nearest genomes; (3) dbCAN ECs of the form `3.2.1.-` cannot be resolved and are listed as unresolvable; (4) EC numbers group enzymes by reaction, not substrate, so an EC in the mucin set (e.g. 3.2.1.52 beta-N-acetylhexosaminidase) also acts on non-mucin substrates - the set is "mucin-degradation-capable", tiered into core (sialidases 3.2.1.18, fucosidases 3.2.1.51 / .63 / .111, alpha-GalNAc-ases 3.2.1.49 / .217, endo-alpha-GalNAc-ase 3.2.1.97, hexosaminidases 3.2.1.52, alpha-GlcNAc-ase 3.2.1.50, anhydrosialidase 4.2.2.15) and broader host-glycan enzymes (GH2, GH3, GH18, GH20, GH92, GH95, PL families ...), with sulfatases (mucin desulfation, not in CAZy) as an optional third tier.

## 4. Steps

Folder: `/ix1/ddavar/AGP/AGP-enzyme-analysis/` (cluster, source of truth), mirror `/Users/soahum/Projects/AGP/AGP-enzyme-analysis/`, GitHub `soahum-b/AGP-other-analyses` (scripts, reports, codebooks, figures, small tables; no sample-level tables). Conventions as the sister projects: `scp/<date>-<n>-<name>/main.py`, outputs under `metadata/<step>/` with `report.md`, `variable_codebook.md`, `commands.sh`; `AGP_COHORT` selects primary / noabx / noabx-all; corrections are sub-numbered steps; numbers in the docs are copied from reports, never typed.

| step | what | inputs | outputs |
|---|---|---|---|
| 1 input table | step-17 table restricted to ASVs with >= 2 reads in the cohort (the filter of run_min2); `seqs.fna`; reads retained per sample | AGP step 17 | `table.biom`, `seqs.fna`, `asv_filter_summary.csv`, report |
| 2 PICRUSt2 | `place_seqs.py` -> `hsp.py` (16S, EC, KO) -> `metagenome_pipeline.py` (EC, KO; `--strat` for the step-3 EC sets) -> `pathway_pipeline.py` (MetaCyc; KEGG modules where the mapfiles allow); NSTI per ASV and per sample; ASVs with NSTI > 2 dropped; sbatch 16 CPU / 120 GB; cross-check of per-sample EC totals against run_min2 on shared samples | step 1 | `EC_unstrat.tsv.gz`, `KO_unstrat.tsv.gz`, `EC_strat_subset.tsv.gz`, `path_abun_unstrat.tsv.gz`, `marker_nsti.tsv.gz`, `sample_nsti.csv`, report, commands.sh |
| 3 enzyme sets | `mucin_degradation_ec_set.csv` (EC, name, CAZy families, substrate, tier, unresolvable flag, KO ids) from the dbCAN tables; `lps_lipidA_ec_set.csv` (11 genes, ECs, KOs, LpxL / LpxP note) | the two dbCAN CSVs; user list | the two CSVs, report |
| 4 enzyme profiles | per sample: abundance (copies; relative to total EC abundance) and presence of every EC of both sets; mucin score and LPS score (sum of relative abundances; core-tier variant); per-genus contributions (stratified output x GG2 genus); distributions by protocol and by genus microbiotype; sample NSTI | steps 2, 3; AGP step 18 | `sample_enzyme_profiles.csv`, `enzyme_scores.csv`, `genus_contributions_<set>.csv`, figures (+panels) |
| 5 pathways | MetaCyc pathway abundances; KO -> KEGG module / pathway where mapped; pathways containing the mucin and LPS ECs; summary tables (no diet statistics) | step 2 | `pathway_abundance_summary.csv`, `pathways_with_set_ecs.csv`, figures |
| 6 enzyme microbiotypes | DirichletMultinomial on the rounded mucin-EC count matrix (K = 1..8, seeds as AGP step 23, Laplace); K selection: **four-quartile criterion** (Cramer's V of component x UPF quartile Q1-Q4 on a random half, reported on the other half; smallest K reaching 90% of the best) with the step-25 Q1-vs-Q4 criterion reported as sensitivity; labels at sample medians on the step-26 t-UMAP; crosstab + ARI vs genus microbiotypes and DMM K = 2/4/10; LPS set as secondary | steps 4, 2; AGP steps 25, 26 | `dmm/` fits, `assignments_enzyme_all_K.csv`, `k_selection.csv`, `crosstab_vs_genus_microbiotypes.csv`, t-UMAP figures |
| 7 UPF association | per enzyme microbiotype and K: Q4 vs Q1 (Fisher OR, Woolf CI, BH, CMH on protocol), Cochran-Armitage trend across Q1-Q4, Q4-vs-rest and Q1-vs-rest, quartile composition (all four quartiles in every figure); continuous: UPF % energy and HEI vs the mucin and LPS scores (Spearman within protocol; OLS with ffq_protocol, year bin, bloom %, log depth, sample NSTI; HC3); forests, stacked bars, t-UMAP overlays; primary, then noabx / noabx-all | steps 4, 6; AGP steps 24.3, 25 | `enrichment_per_cluster.csv`, `trend_per_cluster.csv`, `score_vs_diet.csv`, figures (+panels) |
| docs | README step / decision rows, METHODS section, Mac mirror, GitHub commit; PLAN.md status | all | README.md, METHODS_AND_RESULTS.md, PLAN.md |

## 5. Decisions recorded in advance

| decision | reason |
|---|---|
| Re-run PICRUSt2 on the current 9,127-sample step-17 table instead of reusing run_min2 | run_min2 was the 14,616-sample enterotype cohort with a different ASV set; provenance must trace to the current pipeline |
| ASV filter >= 2 reads before PICRUSt2 | singletons carry negligible abundance and multiply the placement cost; the retained read share is reported |
| NSTI > 2 dropped; sample NSTI a covariate | PICRUSt2 default; guards against reference-coverage artefacts |
| EC-level sets, CAZy family kept as annotation | PICRUSt2 predicts ECs and KOs, not CAZy families; family -> EC provenance stays in the set CSV |
| mucin set tiered (core vs host-glycan, optional sulfatase tier) | ECs are reaction-based; the core tier is the specific claim, the broader tier the sensitivity |
| DMM on the enzyme count matrix (not NMF / k-means) | same model family as the genus microbiotypes, so the two typings are comparable |
| K selection on all four UPF quartiles, Q1-vs-Q4 as sensitivity | uses all respondents and rewards a gradient rather than one tail (the step-29 criticism: a cluster that differs only at Q4 scores lower); cons: per-cell counts are thinner with a 10-EC matrix, V over four columns is diluted when the effect is one-tailed, and the criterion differs from the genus pipeline - hence both are reported |
| every figure shows Q1-Q4 | the user's request after steps 27 / 29 showed the extremes only |

## 6. Figures planned

Per-sample mucin / LPS score distributions by protocol and by genus microbiotype; genus-contribution bars per enzyme set; NSTI distribution; t-UMAP coloured by mucin score and by enzyme microbiotype; DMM K-selection curve (both criteria); stacked quartile composition per enzyme microbiotype (Q1-Q4); forests (Q4 vs Q1; Q4-vs-rest / Q1-vs-rest); score vs UPF scatter with within-protocol fits. All PNG + SVG + PDF; multi-panel figures also as single panels.

## 7. Open questions

- Add sulfatases (EC 3.1.6.x; mucin desulfation) to the core set? Not CAZy, so absent from dbCAN; proposed as an optional third tier.
- LpxL / LpxP: the user's note says the two share an EC; the supplied list gives 2.3.1.241 and 2.3.1.242. Step 3 records both plus the KO ids so the ambiguity stays visible.
- Validation on shotgun data: the same EC sets applied to HUMAnN / Woltka output of UPMC, PRIMM and MD Anderson WGS would test whether the inferred profiles hold where genes are measured. Out of scope here; listed for the cohort-comparison project.
