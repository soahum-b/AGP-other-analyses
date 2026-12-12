# WoL2 (Web of Life release 2) reference files

Source: http://ftp.microbio.me/pub/wol2/ (Zhu lab / Knight lab; 15,953 bacterial and archaeal genomes;
README dated 2023-02-12). Downloaded 2026-12-10 by `download_wol2.sbatch` (job 12463348, aria2c 1.37.0 with 8 connections per file, 8 h 47 m; an earlier single-stream wget attempt ran at ~0.9 MB/s and was cancelled) into this folder. The side files were re-fetched by hand after the job (a path bug in its loop); `checksums.sha256` was then rebuilt with all 14 entries.

| file | role |
|---|---|
| `bowtie2/WoLr2.*.bt2l` (6 files, ~93 GB) | bowtie2 large index of all genomes; built with bowtie2 2.4.5 (`bowtie2-build --seed 42`) - use the `bowtie2/2.4.5` module |
| `genomes/genome.lst` | the 15,953 genome IDs (G000005825 ...) |
| `genomes/length.map` | genome lengths, for Woltka size normalisation |
| `taxonomy/wol2gg.tsv` | WoL2 genome -> Greengenes2 genome proxy with match type (1,867 rows, written against GG2 2022.10, in which 14,149 genomes had a direct lineage). The 2024.09 tree has 12,283 genome tips, so up to 3,670 WoL2 genomes need a proxy there; the cohort taxonomy step counts how many OGU reads this affects |
| `taxonomy/lineages_gg2_2022.txt` | GG2 lineages in **2022.10** names - kept for reference only; taxonomy comes from the 2024.09 tree |
| `taxonomy/lineages_gtdb.txt` | GTDB lineages of the genomes |
| `wol2sop.sh`, `00README` | the authors' standard workflow and description |
| `checksums.sha256` | SHA-256 of every file above, written at the end of the download job |

Verified (local, 2026-12-10): GG2 2024.09 `taxonomy.id.tsv` has 12,283 genome tips, all in `genome.lst`. Integrity: the six index files have exactly the byte sizes served by the FTP (16,324,993,796 / 24,344,499,412 / 61,368,125 / 12,172,249,703 / 16,324,993,796 / 24,344,499,412); `WoLr2.3.bt2l` downloaded independently on the Mac has the same SHA-256 (`73d8665e…`) as the cluster copy. `du` reports 77 GiB because `/ix1` compresses on disk.
