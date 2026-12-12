# PRIMM step 3 - WoL2 alignment and Woltka OGU table

Rule: bowtie2 2.4.5 `--very-sensitive`, paired, against WoLr2 (/ix1/ddavar/AGP/AGP-other-cohort-comparison/reference/wol2/bowtie2/WoLr2); SAM without header/unaligned/sequences, gzipped; `woltka classify` with default settings (each aligned read assigned to one genome; reads with ties are split by Woltka's rules). Commands in `commands.sh`.

Samples: 161; genomes (OGUs) with reads: 14,788 of 15,953; reads assigned: 5,303,480,734.

| bowtie2 % reads aligned | min | p10 | median | p90 | max |
|---|---|---|---|---|---|
| | 52.2 | 61.4 | 70.9 | 79.2 | 86.0 |

| OGUs detected per sample | min | p10 | median | p90 | max |
|---|---|---|---|---|---|
| | 2,320 | 2,642 | 3,696 | 5,700 | 7,115 |

## Ten most abundant genomes (reads)
| genome | reads | % |
|---|---|---|
| G001404455 | 149,550,168 | 2.82 |
| G000010425 | 128,524,564 | 2.42 |
| G003324125 | 125,274,268 | 2.36 |
| G000154205 | 124,774,525 | 2.35 |
| G902363055 | 111,776,770 | 2.11 |
| G000007525 | 110,561,143 | 2.08 |
| G001405375 | 84,228,235 | 1.59 |
| G000169035 | 81,880,939 | 1.54 |
| G000157935 | 75,160,233 | 1.42 |
| G000785515 | 71,215,548 | 1.34 |

## Outputs
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/PRIMM-analysis/metadata/2026-12-10-3-wol2-alignment/ogu.biom
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/PRIMM-analysis/metadata/2026-12-10-3-wol2-alignment/sample_alignment.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/PRIMM-analysis/metadata/2026-12-10-3-wol2-alignment/alignments/
