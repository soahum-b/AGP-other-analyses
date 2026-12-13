# MDAnderson-analysis

MD Anderson melanoma immunotherapy cohorts: Gopalakrishnan et al. 2018 (Science; 16S V4 + 25 WGS) and
Spencer et al. 2021 (Science; 438 patients with baseline stool 16S V4, a metagenomic subset, dietary
screener and probiotic data). Public data:

| BioProject | content (ENA, 2026-12-10) | on disk |
|---|---|---|
| PRJEB22893 | 25 WGS runs, HiSeq 2000, 56.5 GB (Gopalakrishnan 2018 metagenomes) | `Public_Data/MDAnderson/raw_fastqs/` (ERR2162200..., 50 files; a lab colleague is running nf-core/mag on them - read-only for us) |
| PRJEB22894 | 1 AMPLICON run, MiSeq, 0.1 GB (2018 16S, apparently multiplexed in one run; BioSample SAMEA104335966, alias Wargo.109865) | `MDAnderson-analysis/metadata/raw/2026-12-13-2-register-local-fastqs/` (ERR2162225, downloaded 2026-12-13, MD5 verified) |
| PRJNA770295 | human: 438 AMPLICON (16S V4, MiSeq, 7.5 GB) + 167 WGS runs (HiSeq 2000/3000/X); mouse: 142 WGS + 60 AMPLICON (excluded) | `Public_Data/Soahum/MDACC_Fiber/fastq/` (all 605 human runs, SRA-toolkit derived; mouse runs also present, ignored) |

BioSample records of PRJNA770295 carry the per-patient variables the paper used (treatment, stage,
BMI category, PPI, fiber category and DSQ dietary-screener values, `sci2018` link to the 2018 cohort,
...), so no separate clinical table is needed; step 1 harvests them.

Conventions as in `../README.md`. `scp/lib` is a symlink to `../../lib`.

| step | decision / action | output |
|---|---|---|
| `2026-12-10-1-register-ena-inputs` | harvest ENA run tables and BioSample attributes for the three projects; keep human samples; mark runs already on disk; identify samples with both 16S and WGS | `mda_runs.tsv`, `mda_samples.tsv`, raw copies with checksums, codebook, report |
| `2026-12-13-2-register-local-fastqs` | locate every human run on disk (`Public_Data/MDAnderson/raw_fastqs`, `Public_Data/Soahum/MDACC_Fiber/fastq`), download the one missing run (ERR2162225) into `metadata/raw/<step>/`, verify each file by ENA MD5 where the file is an ENA copy and by read count against ENA `read_count` where it is an SRA-toolkit dump; no run excluded | `mda_runs_local.tsv`, `md5_results.csv`, `runs_to_redownload.tsv` (empty), report |

Run order
```
cd /ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/scp
(cd 2026-12-10-1-register-ena-inputs && /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py)   # needs internet (login/interactive node)
(cd 2026-12-13-2-register-local-fastqs && /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py)   # MD5 / read-count checks as sbatch slices
```

## Results so far (numbers from `metadata/<step>/report.md`)

Step 1 (2026-12-11, run on the interactive node): 833 runs in PRJEB22893 / PRJEB22894 / PRJNA770295; 631 human, 202 mouse excluded.
By project: PRJEB22893 WGS HiSeq 2000 25 runs (56.5 GB); PRJEB22894 16S 1 run; PRJNA770295 16S 438 runs (4.1 GB), WGS 75 HiSeq 2000 (239.5 GB) + 92 HiSeq X (89.7 GB).
On disk 25 of 631 runs; to download 606 runs, 333.4 GB. Human BioSamples 464; 167 with both 16S and WGS under one BioSample (calibration set); 46 attribute tags.
Spencer 2021 samples (438) carry: treatment (anti-PD1 170, other ICB 84, other systemic 39, not applicable 145), response (1: 193, 0: 100, n/a 145), pfs_d, pfsevent,
stage_all, adv_substage, primary_cat, bmi_cat (OB 181, OW 167, NL 87), ppi (97 yes), antibiotics, probiotics, statins, steroids, metformin, beta_blocker, age, sex (267 M / 171 F),
ldh, tmb, pdl1, treatment_naive, sci2018 (43), fiber_cat (0: 91, 1: 37) and the DSQ screener scores (dsqfib etc., 128 patients). The 25 PRJEB22893 (Gopalakrishnan 2018)
samples have no attributes in the deposit (their metadata must come from that paper's supplement). A first run had registered only 22 of the 25 PRJEB22893 runs: the ENA portal had returned a truncated table without an error; the script now cross-checks two ENA endpoints and retries (decision below), and the re-run agrees with the 25 files on disk.

Step 2 (2026-12-13): 631 of 631 human runs are on disk and verified - 26 by ENA MD5 (25 PRJEB22893 + ERR2162225), 605 by read count (the PRJNA770295 files came through the SRA toolkit, whose FASTQ bytes differ from ENA's, so MD5 cannot match); 413.8 GB in total. Nothing remains to download.

## Decisions

| date | decision | reason |
|---|---|---|
| 2026-12-10 | Mouse samples of PRJNA770295 are excluded at registration | the project mixes the patients' stools with the preclinical mouse experiments |
| 2026-12-10 | Read the 25 Gopalakrishnan WGS runs from `Public_Data/MDAnderson/raw_fastqs` rather than re-downloading | identical ENA runs; folder is shared and in use by another lab project (read-only) |
| 2026-12-11 | BioSample attributes fetched from NCBI BioSample (efetch, batches of 100, cached XML), ENA browser XML as fallback | the ENA browser XML endpoint stalled (HTTP 000 after 60-120 s) on 2026-12-11 and killed the first run; ENA- and NCBI-registered samples are both mirrored at NCBI; the source is written to `metadata/raw/<step>/biosample_source.txt` |
| 2026-12-11 | FASTQ download (step 2, 606 runs / 333 GB) waits for an explicit go-ahead | multi-day transfer; the attribute table should be reviewed first (user) |
| 2026-12-11 | ENA run tables accepted only when `filereport` (by accession) and `search` (by study_accession) return the same run set; otherwise re-fetched | a truncated portal response (22 of 25 PRJEB22893 runs) came back with HTTP 200 during an ENA slowdown |
| 2026-12-13 | PRJNA770295 runs verified by read count against ENA, not by MD5 | the local files are SRA-toolkit dumps (different headers/line layout than ENA's FASTQ), so the ENA MD5 cannot match a correct file; read count is the invariant |
| 2026-12-13 | ERR2162225 (PRJEB22894, the only run not on disk) downloaded rather than skipped | it is a human stool sample of the 2018 cohort; 0.1 GB; its multiplexing is resolved in step 3 |
| 2026-12-13 | Step 3 design: WGS runs (25 + 167) through the WoLr2 / Woltka / GG2 route of the UPMC cohorts; 16S runs (438 + 1) through Deblur 150 nt and GG2 2024.09 as in AGP step 18 | the AGP reference is 16S; the 167 BioSamples with both 16S and WGS calibrate the two routes against each other |
