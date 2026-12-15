# Step 2 - PICRUSt2 2.6.3 (2026-12-14-2-picrust2; AGP_COHORT = primary)

Input: step-1 table `/ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-14-1-input-asv-table/table.biom` (306,815 ASVs x 9,127 samples, 160,449,498 reads) and `seqs.fna` (306,815 sequences).
PICRUSt2 2.6.3 (`/ihome/ddavar/sba50/.conda/envs/picrust2`), default bacterial reference (`default_files/bacteria/bac_ref`), EPA-ng placement, hidden-state prediction by maximum parsimony (hsp.py default), `--max_nsti 2`, 16 threads; Pipeline jobs: see Job history (run of record 12526778); this report written by job 12527973 on htc-n66.crc.pitt.edu. Commands in `commands.sh`; logs in `logs/`.

## Placement and NSTI

| quantity | ASVs | reads | share of reads |
|---|---|---|---|
| input (step 1) | 306,815 | 160,449,498 | 100 % |
| placed in the reference tree | 305,773 | 160,446,842 | 99.998 % |
| not placed (failed the alignment / placement filters of place_seqs.py) | 1,042 | 2,656 | 0.002 % |
| placed but NSTI > 2 (dropped before the metagenome tables) | 98 | 13,990 | 0.009 % |
| used for the metagenome tables | 305,675 | 160,432,852 | 99.990 % |

Per-ASV NSTI (placed ASVs): min 0.0001, Q1 0.0242, median 0.0526, Q3 0.0934, max 34.2845.

| NSTI <= | ASVs | share of reads |
|---|---|---|
| 0.05 | 147,022 | 86.15 % |
| 0.1 | 236,323 | 95.82 % |
| 0.15 | 286,856 | 97.90 % |
| 0.5 | 305,479 | 99.99 % |
| 1.0 | 305,601 | 99.99 % |
| 2.0 | 305,675 | 99.99 % |

## Per-sample abundance-weighted NSTI (`sample_nsti.csv`)

PICRUSt2's `weighted_NSTI` (mean NSTI over the sample's ASVs, weighted by 16S-copy-number-normalised abundance, after the NSTI <= 2 filter); n = 9,127 samples with a value (0 without).

| quantity | min | Q1 | median | Q3 | max |
|---|---|---|---|---|---|
| weighted NSTI | 0.0003 | 0.0185 | 0.0248 | 0.0328 | 0.1549 |
| fraction of reads at NSTI <= 2 | 0.9700 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |

- IQR of the weighted NSTI: 0.0143; samples with weighted NSTI > 0.15: 1; > 0.5: 0

## Function tables

| table | functions with non-zero abundance | rows | samples |
|---|---|---|---|
| EC | 3,027 | 3,027 | 9,127 |
| KO | 9,235 | 9,235 | 9,127 |
| MetaCyc pathways | 555 | 555 | 9,127 |
| KEGG pathways | 211 | 211 | 9,127 |
| KEGG modules | 320 | 320 | 9,127 |

- hsp.py predicted 305,773 ASV rows for EC and 305,773 for KO (one per placed ASV).
- Files: `EC_unstrat.tsv.gz` (= `EC_metagenome_out/pred_metagenome_unstrat.tsv.gz`), `KO_unstrat.tsv.gz` (= `KO_metagenome_out/pred_metagenome_unstrat_noprefix.tsv.gz`: the 2.6 database writes `ko:K00001`, this copy has `K00001`), `path_abun_unstrat.tsv.gz` (= `pathways_out/`), `pathways_kegg_out/path_abun_unstrat.tsv.gz`, `modules_kegg_out/path_abun_unstrat.tsv.gz`; `*_descrip.tsv.gz` carry the description column; `*_metagenome_out/seqtab_norm.tsv.gz` is the copy-number-normalised ASV table (NSTI-filtered) that step 4 multiplies with `EC_predicted.tsv.gz` for genus contributions.

## Metagenome tables: script vs metagenome_pipeline.py (`metagenome_product_check.csv`)

Stages 05-06 call PICRUSt2's own normalisation functions and replace only the per-sample loop of `unstrat_funcs_only_by_samples` by one sparse matrix product (see the script docstring). Where `metagenome_pipeline.py` itself produced a file (the main run's `seqtab_norm` / `weighted_nsti` before it was stopped in the loop; the full smoke-test output), the two are compared:

| trait | file | shape (script) | shape (package) | same axes | cells differing | max abs difference |
|---|---|---|---|---|---|---|
| EC | seqtab_norm.tsv.gz | 305675x9127 | 305675x9127 | True | 0 | 0 |
| EC | weighted_nsti.tsv.gz | 9127x1 | 9127x1 | True | 0 | 0 |

## Resources per stage (`stage_resources.csv`)

| stage | wall time | peak RSS (GiB) |
|---|---|---|
| 01_place_seqs | 02:43:29 | 28.3 |
| 02_hsp_16S | 00:00:41 | 1.3 |
| 03_hsp_EC | 00:39:44 | 19.1 |
| 04_hsp_KO | 00:55:49 | 70.0 |
| 05_metagenome_EC | 00:14:07 | 80.0 |
| 06_metagenome_KO | 00:25:10 | 184.2 |
| 07_pathways_metacyc | 00:08:42 | 2.9 |
| 08_pathways_kegg | 00:09:17 | 1.8 |
| 09_modules_kegg | 00:02:34 | 1.7 |
| 10a_descrip_EC | 00:00:45 | 0.9 |
| 10b_descrip_KO | 00:02:23 | 2.5 |
| 10c_descrip_metacyc | 00:00:09 | 0.3 |
| 10d_descrip_modules_kegg_out | 00:00:08 | 0.3 |
| 10d_descrip_pathways_kegg_out | 00:00:06 | 0.2 |

- total wall time of the stages: 5.39 h; allocation 16 CPU, 120 GiB for job 12522882 (stages 01-03) and 250GiB for the resumed runs (see Job history).

## Cross-check against the previous run (`cross_check_run_min2.csv`)

`/ix1/ddavar/AGP/enzyme/agp/run_min2/EC_unstrat_matmul.tsv.gz`: PICRUSt2 2.6.3 on the 14,616-sample enterotype cohort (74,884 ASVs with >= 2 reads, Nov 2026), a different cohort and ASV set, so agreement is expected to be high but not perfect. run_min2's per-sample totals are nearly constant (it was computed on a depth-normalised ASV table) while this run's totals scale with read depth, so absolute abundances are not comparable across the two runs and the relative-abundance rows are the test. Spearman correlation over the samples present in both runs:

| quantity | n shared samples | Spearman rho | median (this run) | median (run_min2) |
|---|---|---|---|---|
| total EC abundance (absolute) | 8,742 | 0.1137 | 6.1434e+06 | 7.5189e+05 |
| EC 3.2.1.18 (exo-alpha-sialidase), absolute | 8,742 | 0.5050 | 3,084.9 | 391.98 |
| EC 3.2.1.18 (exo-alpha-sialidase), relative to total EC | 8,742 | 0.8794 | 0.00054352 | 0.00053684 |
| EC 2.3.1.129 (LpxA, acyl-[acp]-UDP-GlcNAc O-acyltransferase), absolute | 8,742 | 0.4910 | 5,675.2 | 640.59 |
| EC 2.3.1.129 (LpxA, acyl-[acp]-UDP-GlcNAc O-acyltransferase), relative to total EC | 8,742 | 0.9723 | 0.0010059 | 0.00090483 |
| per-sample relative EC profile over the 3,027 shared ECs (median rho over samples; min in median_old column) | 8,742 | 0.9652 | 0.95711 | 0.89483 |

- samples shared by the two runs: 8,742 of 9,127; ECs: 3,027 here, 3,729 in run_min2, 3,027 shared.
- per-sample total EC abundance IQR: 3,598,231-9,487,797 here vs 678,663-819,086 in run_min2; the last row's `median (this run)` column holds the 25th percentile of the per-sample profile correlations and `median (run_min2)` their minimum.

## Job history

| SLURM job | outcome | cause | fix |
|---|---|---|---|
| 12522879 | main run, FAILED after 11 s (exit 1) | place_seqs.py could not find `hmmalign`: the env's bin (hmmalign, epa-ng, gappa) was not on PATH in the batch shell | PATH prefixed with the env's bin in run.sbatch and in the stage subprocess environment; resubmitted as 12522882; its logs are in logs/failed_12522879/ |
| 12522880 | smoke test (296 ASVs x 80 samples, smoke/), cancelled while pending | submitted with the same PATH defect | resubmitted as 12522883 |
| 12522882 | main run, OUT_OF_MEMORY at stage 04 (hsp KO) after 3 h 45 min (16 CPU / 120 GiB; sacct MaxRSS 125,684,452 kB = 119.9 GiB, i.e. at the limit) | maximum-parsimony HSP of ~10,000 KOs over the 305,773-tip tree with 16 parallel R workers needs more than 120 GiB | stages 01-03 (place_seqs 2 h 43 min / 28.3 GiB, hsp 16S, hsp EC) complete and kept; resubmitted with --mem=250G, which resumed at stage 04 |
| 12525997 | main run, resumed at stage 04 with 250 GiB; hsp KO completed (56 min, 70.0 GiB); cancelled by hand after 2 h 03 min inside metagenome_pipeline.py (EC); sacct MaxRSS 164.9 GiB | the package's unstratified product is a per-sample pandas loop over the dense 305,773 x 3,000 copy-number matrix (~4 s per sample, single-threaded): ~10 h for EC and ~30 h for KO projected | stages 05-06 reimplemented in main.py with PICRUSt2's own normalisation functions and a sparse matrix product (metagenome_tables); the package's seqtab_norm / weighted_nsti were kept in EC_metagenome_out/from_metagenome_pipeline/ and compared |
| 12526778 | main run - the run of record: resumed at stage 05, COMPLETED in 1 h 20 min (16 CPU / 250G; sacct MaxRSS 180.9 GiB, in the dense KO copy-number matrix of stage 06) |  |  |
| report | report.md regenerated afterwards with `main.py --report-only` (small job) after the cross-check gained the relative-abundance rows; no pipeline stage re-run |  |  |
| 12522883 | smoke test, FAILED at stage 08 (KEGG pathways: 'no pathways were identified') | KO ids carry the `ko:` prefix of the 2.6 database, the shipped KEGG mapfiles do not; afterwards add_descriptions.py failed on duplicate ids in KEGG_modules_info.tsv.gz | KEGG runs read a KO table without the prefix (`KO_unstrat.tsv.gz`); description maps de-duplicated into maps/; the remaining smoke stages were re-run interactively on htc-n75 and completed |

## Limits (stated for every downstream step)

1. Gene content is inferred from 16S V4 by nearest-genome prediction, not measured; the NSTI above is the reliability measure and enters later models as a covariate.
2. 16S V4 does not separate strains; the prediction is the reference consensus of the nearest genomes.
3. No stratified (`--strat_out`) table was produced; per-ASV contributions come from `EC_predicted.tsv.gz` x `seqtab_norm.tsv.gz` in step 4.
4. KEGG pathway / module abundances are sums of KO abundances through MinPath with the shipped `KEGG_*_to_KO.tsv` mapfiles (`--no_regroup`), i.e. the KEGG release frozen in the PICRUSt2 package.

## Outputs
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-14-2-picrust2/placed.tre
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-14-2-picrust2/marker_nsti.tsv.gz
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-14-2-picrust2/EC_predicted.tsv.gz
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-14-2-picrust2/KO_predicted.tsv.gz
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-14-2-picrust2/EC_metagenome_out
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-14-2-picrust2/KO_metagenome_out
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-14-2-picrust2/EC_unstrat.tsv.gz
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-14-2-picrust2/KO_unstrat.tsv.gz
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-14-2-picrust2/path_abun_unstrat.tsv.gz
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-14-2-picrust2/pathways_out
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-14-2-picrust2/pathways_kegg_out
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-14-2-picrust2/modules_kegg_out
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-14-2-picrust2/sample_nsti.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-14-2-picrust2/asv_nsti_summary.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-14-2-picrust2/stage_resources.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-14-2-picrust2/cross_check_run_min2.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-14-2-picrust2/logs
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-14-2-picrust2/variable_codebook.md
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-14-2-picrust2/variable_codebook.csv
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-14-2-picrust2/commands.sh
- /ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-14-2-picrust2/notes_for_docs.md

- codebook: variables with data 7, empty 0; report written in 294 s on 2026-12-15 02:54
