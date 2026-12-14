# MD Anderson step 3 (route a) - WoL2 alignment and Woltka OGU table: submission and pilot (2026-12-13)

This file is the submission record. When the gather job (12504461) finishes it rewrites `report.md` with the
full-cohort numbers (the same text is kept as `pilot_and_submission.md`); `report_gg2.md` follows from job 12504462.

## Inputs
- `metadata/2026-12-13-2-register-local-fastqs/mda_runs_local.tsv`, rows with `library_strategy == WGS`: **192 runs**
  (25 PRJEB22893 HiSeq 2000; 167 PRJNA770295 = 75 HiSeq 2000 + 92 HiSeq X), all paired, one run per BioSample
  (192 BioSamples). ENA read pairs per run: min 19,330, median 9,747,020, max 32,591,759; 3 runs below 1,000,000 pairs
  (SRR16554661 19,330; SRR16554685 110,383; SRR16554629 111,026) - kept, flagged in `sample_alignment.csv`.
- WoLr2 bowtie2 index `../../../reference/wol2/bowtie2/WoLr2`; `wol2gg.tsv` proxies; GG2 2024.09 taxonomy tree of AGP step 18.

## Rule (unchanged from UPMC-adjuvant steps 3 and 4)
bowtie2 2.4.5 `--very-sensitive`, paired, SAM without header/unaligned/sequences, gzipped; `woltka classify` defaults
-> `ogu.biom`; non-tip genomes relabelled to their GG2 proxy, `qiime greengenes2 taxonomy-from-table`, `qiime taxa
collapse` level 6 -> `genus_gg2.biom`. Per task 16 CPU / 120,000 MB / 6 h. Sample id = run accession.

## Pilot (job 12504171; array tasks 54,144,153,157,178 = runs at the 20/40/60/80/100th read-depth percentile; all 5 COMPLETED)
| run | project | instrument | read pairs | % aligned (bowtie2 overall) | wall (min, main.py) | sacct Elapsed | MaxRSS (GiB) |
|---|---|---|---|---|---|---|---|
| SRR16554751 | PRJNA770295 | HiSeq X | 5,612,974 | 68.60 | 41.9 | 41:56 | 93.4 |
| SRR16554755 | PRJNA770295 | HiSeq X | 7,585,309 | 79.39 | 44.8 | 44:51 | 102.9 |
| SRR16554742 | PRJNA770295 | HiSeq 2000 | 15,179,367 | 79.25 | 51.4 | 51:27 | 117.2 |
| SRR16554776 | PRJNA770295 | HiSeq 2000 | 21,514,793 | 71.09 | 49.7 | 49:46 | 112.0 |
| SRR16554652 | PRJNA770295 | HiSeq 2000 | 32,591,759 | 68.76 | 64.9 | 1:04:53 | 117.2 |

Reading of the pilot: alignment rates 68.6-79.4% (UPMC-adjuvant: min 37.2, median 73.4, max 87.6); wall time is dominated by
loading the 68 GB index from /ix1 (about 31 min with five tasks loading at once; sstat showed 30 s of CPU at 15 min), the
alignment itself took 10-34 min for 5.6-32.6 M pairs at 16 threads. MaxRSS 93-117 GiB (tasks 54 and 144 reached the 120,000 MiB cgroup
cap and still completed, as 8 of 10 UPMC pilot tasks did). All 5 pilot tasks COMPLETED; % aligned 68.6-79.4, wall 41.9-64.9 min. Parameters kept as in UPMC step 3; 6 h per task leaves room for the
deepest run and slower index loads at %20.

## Submitted (all --cluster=htc --partition=htc; job ids recorded 2026-12-13 ~17:35)
| job | what | tasks | resources | dependency |
|---|---|---|---|---|
| 12504171 | pilot array `run_pilot.sbatch` | 5 | 16 CPU / 120 GB / 6 h each, %5 | - |
| 12504460 | full array `run.sbatch` | 190 (tasks 1-192 except 153,157; the three pilot tasks still running at submission time exit at once as "already aligned") | 16 CPU / 120 GB / 6 h each, %20 | afterany:12504171 |
| 12504461 | `gather.sbatch` (woltka classify, sample_alignment.csv, report.md) | 1 | 4 CPU / 32 GB / 24 h | afterok:12504460 |
| 12504462 | `gg2.sbatch` (gg2_genus.py: GG2 taxonomy, genus table, report_gg2.md) | 1 | 4 CPU / 32 GB / 2 h | afterok:12504461 |

Expected: 190 tasks x ~0.8 h at 20 concurrent ~ 8 h for the array, then ~1-2 h gather + ~0.5 h GG2. Check with
`sacct -M htc -j 12504460 --format=JobID,State,Elapsed,MaxRSS -P | grep batch` and `squeue -M htc -u sba50`; a failed task is
re-run by `main.py --write-sbatch && sbatch run.sbatch` (only runs without a finished `.sam.gz` are listed), after which
`gather.sbatch` and `gg2.sbatch` are resubmitted by hand.

## Outputs (when the chain has finished)
- `alignments/<run>.sam.gz`, `alignments/<run>.bowtie2.log` (192)
- `ogu.biom`, `sample_alignment.csv`, `report.md`, `commands.sh` (gather)
- `ogu_gg2labels.biom`, `taxonomy_gg2.tsv`, `genus_gg2.biom`, `genus_gg2.tsv`, `sample_gg2_assignment.csv`, `report_gg2.md`, `commands_gg2.sh` (gg2_genus.py)
- `pilot_and_submission.md` (this text), `variable_codebook.md`
