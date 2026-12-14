# MD Anderson step 3 (route a) - WoL2 alignment and Woltka OGU table

Rule: bowtie2 2.4.5 `--very-sensitive`, paired, against WoLr2 (/ix1/ddavar/AGP/AGP-other-cohort-comparison/reference/wol2/bowtie2/WoLr2); SAM without header/unaligned/sequences, gzipped; `woltka classify` with default settings (each aligned read assigned to one genome; reads with ties are split by Woltka's rules). Same route and parameters as UPMC-adjuvant step 3. Commands in `commands.sh`. GG2 taxonomy and genus table: `report_gg2.md` (gg2_genus.py).

Runs: 192 (one per BioSample); genomes (OGUs) with reads: 14,468 of 15,953; reads assigned: 3,636,808,774.

| project | instrument | runs | read pairs (median) | % aligned (median) | OGUs (median) |
|---|---|---|---|---|---|
| PRJEB22893 | Illumina HiSeq 2000 | 25 | 16,324,400 | 76.0 | 2,376 |
| PRJNA770295 | Illumina HiSeq 2000 | 75 | 21,367,896 | 74.5 | 3,935 |
| PRJNA770295 | Illumina HiSeq X | 92 | 6,203,018 | 74.0 | 2,806 |

| bowtie2 % reads aligned | min | p10 | median | p90 | max |
|---|---|---|---|---|---|
| | 32.4 | 60.6 | 74.5 | 81.7 | 88.6 |

| OGUs detected per run | min | p10 | median | p90 | max |
|---|---|---|---|---|---|
| | 598 | 2,204 | 2,928 | 5,128 | 7,154 |

Runs with fewer than 1,000,000 read pairs (ENA read_count): 3 (SRR16554629, SRR16554661, SRR16554685) - kept in the table; a depth rule is a later step's decision.

## Ten most abundant genomes (reads)
| genome | reads | % |
|---|---|---|
| G000154205 | 283,787,633 | 7.80 |
| G000012825 | 229,914,794 | 6.32 |
| G000438035 | 167,336,909 | 4.60 |
| G000154525 | 126,568,323 | 3.48 |
| G000012845 | 97,408,647 | 2.68 |
| G001318345 | 94,308,814 | 2.59 |
| G000436135 | 88,560,875 | 2.44 |
| G001314995 | 83,201,865 | 2.29 |
| G000436435 | 71,511,186 | 1.97 |
| G000157935 | 67,139,530 | 1.85 |

## Outputs
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-3-wol2-alignment/ogu.biom
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-3-wol2-alignment/sample_alignment.csv
- /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-3-wol2-alignment/alignments/
