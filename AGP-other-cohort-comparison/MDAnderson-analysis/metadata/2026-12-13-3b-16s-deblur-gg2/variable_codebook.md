# Variable codebook - MD Anderson step 3 (route b)

## sample_table.csv (one row per 16S sample, 481)
| column | meaning |
|---|---|
| sample | sample id used in every QIIME 2 artifact and table: the run accession (SRR..., 438) or the read-header alias `Wargo.<patient>` (43, from ERR2162225) |
| run_accession | ENA run the reads come from |
| sample_accession | ENA/BioSample accession; for the 43 alias samples it is the one BioSample of ERR2162225 (SAMEA104335966) |
| project | PRJNA770295 (Spencer 2021) or PRJEB22894 (Gopalakrishnan 2018) |
| source | `run, forward read` or `ERR2162225 header alias` |
| alias | ENA sample_alias of the run (PRJNA770295) or the header alias (ERR2162225) |
| alias_numeric | numeric part of the Wargo alias; equals the sample_alias of the PRJEB22893 WGS run of the same patient (24 of 43 match); empty for PRJNA770295 |
| layout | PAIRED (forward read used) or `SINGLE (merged 253 nt)` |
| fastq | FASTQ used for the import |
| reads_input | ENA read_count (runs) or demultiplexed read count (aliases) |

## demux_ERR2162225_counts.csv
alias, reads, run_accession, reads_unlabelled_in_run (reads without a parseable alias; 0).

## primer_check.csv
sample, share_515F_at_start: fraction of the first 20,000 reads that begin with GTGYCAGCMGCCGCGGTAA.

## sample_read_depth.csv (one row per sample)
| column | meaning |
|---|---|
| reads_input | as in sample_table.csv |
| reads_qfilter | reads retained by quality-filter q-score (`total-retained-reads`) |
| reads_to_deblur | reads presented to Deblur (`reads-raw` in deblur_stats.csv) |
| reads_deblur | reads in the Deblur table (150-nt ASVs, after Deblur's positive 16S filter) |
| reads_gg2 | reads in ASVs that are GG2 2024.09 tips |
| pct_deblur_of_input, pct_gg2_of_deblur | the two retention percentages |
| below_1250 | reads_gg2 < 1,250 (AGP depth rule; counted, not applied) |

## Tables
- `feature_table_deblur.biom`: 150-nt ASV x sample counts; `feature_table_gg2.biom`: ASVs that are GG2 tips.
- `taxonomy_gg2.tsv`: Feature ID (ASV sequence), Taxon, Confidence. `asvs_not_in_gg2.csv.gz`: asv_id, reads, n_samples removed by the GG2 filter.
- `genus_gg2.biom` / `genus_gg2.tsv`: GG2 genus string x sample counts - same namespace as AGP step 21 and the WGS route (`2026-12-13-3-wol2-alignment/genus_gg2.biom`).
