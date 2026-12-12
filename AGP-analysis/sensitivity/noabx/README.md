# Sensitivity branch `noabx`

Cohort rule: stool, no antibiotics in the past year; one sample per participant; adults 18-100 (the BMI, IBD and diabetes rules of step 5 are dropped).

Same step scripts as the primary pipeline (symlinked from `../../scp/`), run inside this folder so every output lands in `metadata/` here. Steps 1-4 and `metadata/raw` are shared with the primary tree (symlinks). The cohort rule is applied by steps 5, 9 and 11 through the environment variable `AGP_COHORT=noabx` (`source env.sh`).

## How to run
```
cd sensitivity/noabx && source env.sh
cd scp/<step> && python3 main.py          # light steps, on a node
cd scp/<step> && python3 main.py --write-sbatch && sbatch -M htc run.sbatch   # batch steps
```

## Steps run in this branch (in order)
- 2026-12-09-10-clean-text-values
- 2026-12-09-11-adult-participants
- 2026-12-09-12-collection-and-ffq-dates
- 2026-12-09-13-ordinal-scales
- 2026-12-09-15-cohort-feature-table
- 2026-12-09-16-remove-bloom-sequences
- 2026-12-09-17-min-depth-after-blooms
- 2026-12-09-5-healthy-subset
- 2026-12-09-7-min-read-depth
- 2026-12-09-8-link-vioscreen
- 2026-12-09-9-one-sample-per-participant
- 2026-12-10-18-greengenes2
- 2026-12-10-21-genus-table
- 2026-12-11-23-microbiotypes
- 2026-12-11-25-diet-aligned-microbiotypes
- 2026-12-11-26-mcculloch-ordination
- 2026-12-12-27-lowk-embedding-figures
- 2026-12-12-28-diet-by-component-figure
- 2026-12-13-14.2-nova-all-protocols
- 2026-12-13-24.2-link-hei-all-protocols
- 2026-12-13-29-cluster-upf-enrichment
- 2026-12-13-8.2-link-vioscreen-all-protocols

## Steps not run here
- 2026-12-09-6-fetch-feature-table
- 2026-12-09-14-nova-food-groups
- 2026-12-11-24-link-hei
- 2026-12-10-19-rarefaction
- 2026-12-10-20-core-diversity
- 2026-12-10-22-technical-permanova

Step 24.2 reads the step-17 table because step 20 is not run here. Results are reported in the primary README / METHODS_AND_RESULTS under the sensitivity section, never pooled with the primary cohort.
