# AGP-other-analyses: gut microbiotypes, diet and immunotherapy outcome

Two linked, reproducible pipelines. Every analysis step is one dated folder with one script, run from inside the
folder, that writes its own `report.md` (counts, what was dropped and why) and codebook; every number in the
methods documents cites the step it came from. Nothing is hand-edited.

```
AGP-analysis/                     American Gut Project (Qiita 10317): the discovery cohort
  README.md                       step table, participant flow, decisions table (what was decided, when, why)
  METHODS_AND_RESULTS.md          manuscript-style methods and results, step-cited
  scp/<date>-<n>-<name>/main.py   the steps (1 ... 29), scp/lib/ (shared code), scp/reference/ (specification tables)
  metadata/<step>/                report.md, variable codebooks, small result tables and figures
  sensitivity/<name>/             sensitivity cohorts: same scripts (symlinks), own metadata tree (scp/lib/make_branch.py)
AGP-other-cohort-comparison/      melanoma immunotherapy cohorts, each in its own pipeline, then one comparison
  README.md                       question, cohort inventory, the shared Greengenes2 namespace, projection design, decisions
  PRIMM-analysis/                 Lee et al. 2022 (PRJEB43119); shotgun -> WoL2 -> Greengenes2 genera
  UPMC-adjuvant-analysis/         UPMC adjuvant anti-PD-1 cohort
  UPMC-advanced-analysis/         UPMC advanced-melanoma cohort (FFQ with NOVA-4 share)
  MDAnderson-analysis/            Gopalakrishnan 2018 / Spencer 2021 (PRJEB22893, PRJNA770295)
  cohort-comparison/              projection of every cohort onto the AGP reference and the outcome analyses
```

## How the two relate

The American Gut pipeline defines the reference: a genus vocabulary (Greengenes2 2024.09), community types
(Dirichlet-multinomial mixtures, K = 2..10), a McCulloch-style t-UMAP / Phenograph map, and diet variables
(NOVA ultra-processed-food share, HEI-2010). The cohort pipelines never pool features with AGP; they **transfer a
model, never pool features**: shotgun reads are placed into the same Greengenes2 genus namespace through WoL2,
each cohort is assigned to the saved AGP DMM fit and placed on the saved uwot model, and the outcome analyses
(per-type odds ratios with random-effects meta-analysis, McCulloch's machine-learning sequence, MMUPHin) run on
those transferred labels and scores. Diet is a continuous covariate; UPF quartiles are cut within FFQ instrument.

## Run order

1. `AGP-analysis`: steps 1-17 (metadata and feature table; light, on a node), 18-23 (QIIME 2 / R batch jobs),
   24.2-29 (diet links and the microbiotype analyses). The README's step table gives the command for each; the
   sensitivity branches run the identical list inside `sensitivity/<name>/` after `source env.sh`.
2. `AGP-other-cohort-comparison/<cohort>-analysis`: register inputs -> QC -> WoL2 alignment (array job) -> Greengenes2
   genus table -> harmonised metadata; then `cohort-comparison/`.

## What is and is not in this repository

In: every script, every README / METHODS, every step report and codebook, small result tables and figures.
Not in (see `.gitignore`): raw downloads, feature tables, distance matrices, alignments, model objects, and - for the
clinical cohorts - any sample- or patient-level table; those stay on the Pitt HTC cluster (`/ix1/ddavar/AGP/`).
The American Gut data are public (Qiita study 10317; VioScreen FFQ tables from ftp.microbio.me).
