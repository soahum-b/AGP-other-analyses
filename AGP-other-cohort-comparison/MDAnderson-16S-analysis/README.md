# MDAnderson-16S-analysis

Project-style view of MDAnderson-analysis for ONE assay (16S), so that the cohort-comparison steps, which glob
`*-analysis/metadata/*-4-greengenes2-genus/genus_gg2.tsv` and `*-analysis/metadata/*-6-baseline-sample/baseline_sample.tsv`
per project, pick up the MD Anderson 16S data as a cohort of its own. Everything here is a symlink into
`../MDAnderson-analysis/metadata/`; scripts, reports and decisions live there (steps 3/3b, 4, 5, 6). Do not write here.

| link | target |
|---|---|
| metadata/2026-12-13-4-greengenes2-genus/genus_gg2.tsv | MDAnderson-analysis/metadata/2026-12-13-4-greengenes2-genus/genus_gg2_16s.tsv |
| metadata/2026-12-13-6-baseline-sample/baseline_sample.tsv | MDAnderson-analysis/metadata/2026-12-13-6-baseline-sample/baseline_sample_16s.tsv |
