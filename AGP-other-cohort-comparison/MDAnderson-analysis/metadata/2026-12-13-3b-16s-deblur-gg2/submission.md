# MD Anderson step 3 (route b) - 16S V4 through Deblur 150 nt and Greengenes2 2024.09: submission record (2026-12-13)

This file is the submission record; the job rewrites `report.md` with the full numbers when it finishes (this text is kept as
`submission.md`).

## Inputs and read layout (inspected 2026-12-13 on the first 10,000 reads of representative files)
- `mda_runs_local.tsv` rows with `library_strategy == AMPLICON`: **439 runs** = 438 PRJNA770295 (paired 2 x 250 nt MiSeq;
  ENA read_count min 7,283, median 36,580; one run per BioSample) + ERR2162225 (PRJEB22894).
- Primers are already removed in both deposits: forward reads start with the V4 sequence right after 515F (`TACGGAGGATCC...`,
  `TACGGAAGGTCC...`, `AACGTAGGTCAC...`), reverse reads with the reverse complement right after 806R (`CCTGTTTG...`). The share of
  reads beginning with the 515F primer (GTGYCAGCMGCCGCGGTAA) was counted on every sample in the job: maximum 0.0% in all 481
  samples (`primer_check.csv`), so no cutadapt step was applied.
- **ERR2162225 is multiplexed, and demultiplexable without a barcode map**: the single-end run (2,450,118 reads of 253 nt =
  merged V4 amplicons, 99.6% of the first 10,000 reads 252-253 nt) carries the sample in every read header (`@ERR2162225.n Wargo.<patient>_<k>/1`).
  Splitting by that alias gives **43 samples** (all 2,450,118 reads labelled, 0 unlabelled; 9,503-93,574 reads per sample, median
  63,248; `demux_ERR2162225_counts.csv`). The alias numbers are the ENA `sample_alias` of the PRJEB22893 metagenomes: **24 of the 43
  aliases match one of the 25 WGS runs** (the 2018 16S-WGS pairs; one WGS alias has no 16S reads in this run). These 43 samples
  share one BioSample (SAMEA104335966) in ENA; they are kept apart by alias in `sample_table.csv` (`alias`, `alias_numeric`).
- In total **481 16S samples**: 438 run-level + 43 alias-level.

## Rule (route of the AGP reference itself)
Forward read only (as Qiita for the AGP; the 150-nt GG2 ASV tips are forward-read prefixes), imported as
`SingleEndFastqManifestPhred33V2`; `qiime quality-filter q-score` defaults (min PHRED 4); `qiime deblur denoise-16S
--p-trim-length 150 --p-min-reads 0 --p-min-size 2 --p-sample-stats --p-jobs-to-start 16`; `qiime greengenes2 filter-features` and
`taxonomy-from-table` against `2024.09.taxonomy.asv.nwk.qza` (the AGP step 18 file, sha256 checked against step 18's record);
`qiime taxa collapse --p-level 6` -> `genus_gg2.biom`. Deblur `min-reads 0` follows Qiita's Deblur workflow (no cross-sample
minimum; GG2 membership is the filter), `min-size 2` is Deblur's default. No depth cut here: samples below 1,250 GG2 reads are
counted in `sample_read_depth.csv` for the projection step to decide.

## Submitted
| job | state (2026-12-13 18:00) | note |
|---|---|---|
| 12504235 | FAILED after 48 min | import and `quality-filter q-score` finished (481 samples; 97.1% of reads retained, `filter_stats.csv`); `deblur denoise-16S` failed with "No such file or directory: 'deblur'" - the q2-deblur plugin shells out to the `deblur` executable and the batch shell had no env on PATH. Fixed in main.py (env `bin` prepended to PATH; run.sbatch exports it too) and the script now resumes from `filtered.qza` / `filter_stats.csv`. Logs kept as `logs/mda3b-16s_12504235.*.failed-deblur-path`. |
| 12504663 | RUNNING | 16 CPU / 96 GB / 12 h; resumes at Deblur; writes `report.md` when done |

Check with `sacct -M htc -j 12504663 --format=JobID,State,Elapsed,MaxRSS -P | grep batch`; a failure is re-run by
`sbatch run.sbatch` after the fix (the demultiplexing and quality filter are not repeated).

## Outputs (when the job has finished)
`sample_table.csv`, `demux_ERR2162225/` (43 FASTQ), `demux_ERR2162225_counts.csv`, `primer_check.csv`, `manifest.tsv`,
`demux.qza`, `filtered.qza`, `filter_stats.csv`, `table_deblur.qza` / `feature_table_deblur.biom`, `rep_seqs_deblur.fasta`,
`deblur_stats.csv`, `table_gg2.qza` / `feature_table_gg2.biom`, `taxonomy_gg2.tsv`, `genus_gg2.biom` / `genus_gg2.tsv`,
`sample_read_depth.csv`, `asvs_not_in_gg2.csv.gz`, `commands.sh`, `report.md`, `variable_codebook.md`, `submission.md`.
