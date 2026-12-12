# Step 19 - rarefaction at 1,250 reads

Rule: `qiime feature-table rarefy --p-sampling-depth 1250` (subsampling without replacement; samples below the depth are dropped by the command). Depth = McDonald et al. 2018. Commands in `commands.sh`.

| | samples | ASVs | reads |
|---|---|---|---|
| step-18 table | 9,127 | 424,216 | 160,549,198 |
| rarefied | 9,127 | 119,431 | 11,408,750 |

Samples below 1,250 reads before rarefaction: 0; samples dropped: 0.
Depth before rarefaction: min 1,256, median 11,925, max 495,406; every retained sample now has exactly 1,250-1,250 reads.
ASVs with no reads left after subsampling: 304,785 (71.8%); of the retained ASVs, 100,255 occur in a single sample.

## Outputs
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-19-rarefaction/table_rarefied_d1250.qza
- /ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-19-rarefaction/table_rarefied_d1250.biom
