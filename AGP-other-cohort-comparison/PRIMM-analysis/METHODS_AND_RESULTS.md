# PRIMM-analysis - Methods and Results (working draft)

Manuscript-style record of the PRIMM shotgun pipeline, kept in step with the cluster runs. Numbers come
from `metadata/<step>/report.md` (step in brackets); parameters from `scp/<step>/main.py`.
Status 2026-12-10: steps 1-2 complete; step 3 full array running (job 12469427); steps 4+ (Greengenes2 taxonomy, genus table, MetaPhlAn link, harmonised metadata) planned.

---

## Methods

### Cohort and data

PRIMM comprises the melanoma immune-checkpoint-inhibitor cohorts of Lee et al. 2022 (Nat Med; PRIMM-UK,
PRIMM-NL, Leeds and Barcelona sites), with pre-treatment stool shotgun metagenomes deposited in ENA.
Reads were downloaded by the laboratory (`Public_Data/PRIMM/PRIMM_Raw`, 161 paired-end runs), trimmed
with Trimmomatic 0.39 (`PRIMM_trimmomatic.sh`) and the paired trimmed reads kept
(`PRIMM_cleaned_FASTQ`, 550.1 GB). A clinical table (`Segata_metadata.csv`, 161 rows: site, country, ICI
regimen, anti-CTLA-4 use, response by the study definition and by progression-free survival at 360 days,
PPI/H2RA use, JAMS processing fields) accompanies the reads. Host-read removal had not been performed
before deposition could be assessed: a 2-million-pair alignment of one sample to GRCh38 (bowtie2 2.4.5,
job 12463385) gave a 0.00% alignment rate, indicating the deposited reads were already host-filtered.

### Processing

Step 1 registered the inputs: FASTQ pairs were inventoried by ENA experiment/run accession and joined to
the clinical table by run accession; the clinical file was copied with its SHA-256 [1]. Step 2 measured
the human-read fraction of every sample on its first 2 M read pairs (bowtie2 2.4.5 vs GRCh38 `noalt_as`,
default end-to-end mode) and counted read pairs; no filtering was applied [2]. Step 3 aligned all read
pairs to the Web of Life release 2 genome catalogue (WoLr2, 15,953 genomes; bowtie2 2.4.5
`--very-sensitive`, the index's build version), keeping a header-less, unaligned-free, sequence-free
gzipped SAM as recommended by the WoL2 authors, and assigned reads to genomes with Woltka 0.1.7
(`woltka classify`, default settings) to produce an operational-genomic-unit (OGU) table [3]. Genome
identifiers of WoLr2 are tips of the Greengenes2 2024.09 tree (verified: all 12,283 genome tips are
WoLr2 IDs), so the OGU table receives Greengenes2 taxonomy with the same command used for the AGP 16S
data (step 4, planned), placing both cohorts in one taxonomic namespace. MetaPhlAn 4 / HUMAnN 3 profiles
(planned) are used for cohort-internal species- and pathway-level analyses, not for cross-cohort
comparison, because their NCBI-style names do not map one-to-one onto Greengenes2's GTDB-based names.

### Environment

bowtie2/2.4.5 (HTC Lmod module); Woltka 0.1.7 in the `redbiom_env` conda environment; WoLr2 bowtie2
index (93.6 GB) downloaded 2026-12-10 from ftp.microbio.me/pub/wol2 (job 12463348; file sizes match the
server's and one file was checksum-verified against an independent download). Array jobs: step 2 at
8 CPU / 8 GB, step 3 at 16 CPU / 100 GB / 4 h per sample (pilot MaxRSS 78 GB).

---

## Results

### Cohort [1]

All 161 clinical records matched a FASTQ pair. Sites: PRIMM-NL 55, PRIMM-UK 53, Leeds 41, Barcelona 12
(UK 94, Netherlands 55, Spain 12). Regimen: anti-PD-1 monotherapy 97, anti-PD-1 + anti-CTLA-4 53,
anti-CTLA-4 monotherapy 11. Response: 91 responders / 70 non-responders by the study definition; 74 / 85
(2 not available) by PFS at 360 days. `PFS_days`, `Progression_Event` and `H2RA_PPI_Use` are not
populated in this table, so time-to-event analyses require the fuller clinical supplement of Lee et al.
2022; the 11 anti-CTLA-4-only patients will be set aside in outcome models.

### Host reads and depth [2]

Human-read alignment rate was 0.000% (median) across all 161 samples, maximum 0.030%, confirming that the
deposited reads had been host-filtered before submission; no sample was flagged (> 1%). Sequencing depth
varied 25-fold: 4.1 M to 100.3 M read pairs per sample (p10 7.7 M, median 18.5 M, p90 42.7 M; 3.74 x 10^9
pairs in total). Depth is therefore a covariate for PRIMM and the OGU table will be normalised or rarefied
before comparisons.

### WoLr2 alignment [3]

All 161 samples were aligned (array job 12469427, 161 tasks of 16 CPU / 100 GB, 15 min - 2 h each; peak memory at the
request). bowtie2 `--very-sensitive` aligned a median of 70.9% of read pairs to the WoLr2 genomes (10th-90th percentile
61.4-79.2%; range 52.2-86.0%). Woltka assigned 5.30 x 10^9 read pairs to 14,788 of the 15,953 genomes; samples contained a
median of 3,696 genomes with at least one read (10th-90th percentile 2,642-5,700; range 2,320-7,115). The ten most abundant
genomes each held 1.3-2.8% of all assigned reads (G001404455 2.82%, G000010425 2.42%, G003324125 2.36%, G000154205 2.35%,
G902363055 2.11%); their taxonomy is assigned in step 4.

### Greengenes2 taxonomy and genus table [4]

Of the 14,788 WoLr2 genomes with reads, 11,791 are tips of the Greengenes2 2024.09 taxonomy tree (79.6% of assigned
reads) and a further 1,260 were relabelled to their Web of Life proxy genome (`wol2gg.tsv`; 10.1% of reads); 1,737 genomes
with neither a tip nor a proxy (10.3% of reads) are absent from the Greengenes2 table. Per sample the Greengenes2-assigned
fraction of Woltka reads was median 90.4% (minimum 47.1%); it is carried as a covariate. Collapsing at genus
(`qiime taxa collapse --p-level 6`, the AGP step-21 command) gave 6,385 level-6 features, 6,178 with a genus name
(unnamed features 0.07% of reads). The most abundant genera were *Escherichia* 7.9% of reads, *Bifidobacterium* 7.3%,
*Bacteroides_H* 6.6%, *Blautia_A* 6.6%, *Collinsella* 6.1%, *Gemmiger_A* 5.1%, *Alistipes_A* 3.3%, *Phocaeicola_A* 3.0%,
*Streptococcus* 2.6% and *Prevotella* 2.4% - a profile with far more *Escherichia*, *Bifidobacterium*, *Collinsella* and
*Streptococcus* than the healthy American Gut cohort (step 21 there: *Phocaeicola_A* 12.8%, *Bacteroides_H* 11.7%,
*Faecalibacterium* 7.7%), as expected for patients with advanced melanoma, though part of the difference is
16S-versus-shotgun measurement. Within-cohort analyses use the complete WoLr2 OGU table; the Greengenes2 genus table
is the cross-cohort namespace.

### Harmonised metadata - pending

## Notes for the manuscript

- PRIMM is a public cohort re-analysed here; cite Lee et al. 2022 for cohort design and the ENA project
  for the reads. State that reads were host-filtered before deposition (measured, not assumed).
- Depth heterogeneity (4-39 M pairs) and site (four centres, three countries) are covariates for every
  within-PRIMM model and batch factors for MMUPHin.

## References

- Lee KA, et al. Cross-cohort gut microbiome associations with immune checkpoint inhibitor response in advanced melanoma. Nat Med 2022;28:535-544.
- Zhu Q, et al. Phylogenomics of 10,575 genomes reveals evolutionary proximity between domains Bacteria and Archaea. Nat Commun 2019;10:5477. (WoL; WoLr2 release README, ftp.microbio.me/pub/wol2)
- Zhu Q, et al. Phylogeny-aware analysis of metagenome community ecology based on matched reference genomes while bypassing taxonomy. mSystems 2022;7:e00167-22. (Woltka)
- Langmead B, Salzberg SL. Fast gapped-read alignment with Bowtie 2. Nat Methods 2012;9:357-359.
- McDonald D, et al. Greengenes2 unifies microbial data in a single reference tree. Nat Biotechnol 2024.

(Lee 2022, Woltka and Greengenes2 volume/page details written from memory; verify before submission. Zhu 2019 and Langmead 2012 are quoted from the WoL2 README.)
