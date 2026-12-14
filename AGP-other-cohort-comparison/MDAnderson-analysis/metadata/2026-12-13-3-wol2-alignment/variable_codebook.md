# Variable codebook - MD Anderson step 3 (route a)

## sample_alignment.csv (one row per WGS run; written by main.py gather)
| column | meaning |
|---|---|
| sample | run accession (ERR/SRR); one run per BioSample, so also the sample id of the OGU and genus tables |
| project | BioProject (PRJEB22893 = Gopalakrishnan 2018; PRJNA770295 = Spencer 2021) |
| instrument_model | ENA instrument_model |
| sample_accession | BioSample accession (SAMEA/SAMN) - the key that links to the 16S run of the same sample (route b, 167 PRJNA770295 BioSamples) |
| read_pairs | ENA read_count (read pairs) |
| bowtie2_pct_aligned | bowtie2 "overall alignment rate" (%) from `alignments/<run>.bowtie2.log` |
| sam_gb | size of the gzipped minimal SAM (GB) |
| reads_assigned_woltka | reads assigned to a genome by `woltka classify` (column sum of ogu.biom) |
| ogus_detected | genomes with at least one read in the run |

## sample_gg2_assignment.csv (one row per run; written by gg2_genus.py)
| column | meaning |
|---|---|
| sample | run accession |
| reads_ogu | reads in ogu.biom |
| reads_on_tips | reads on genomes that are tips of the GG2 2024.09 taxonomy tree |
| reads_via_proxy | reads on genomes relabelled to their wol2gg.tsv proxy genome |
| reads_dropped | reads on genomes with neither tip nor proxy (not in the GG2 tables) |
| pct_gg2_assigned | 100 * (reads_on_tips + reads_via_proxy) / reads_ogu |

## Tables
- `ogu.biom`: WoLr2 genome (G...) x run read counts. `ogu_gg2labels.biom`: the same after relabelling/dropping.
- `taxonomy_gg2.tsv`: Feature ID (genome), Taxon (7-rank GG2 string), Confidence.
- `genus_gg2.biom` / `genus_gg2.tsv`: GG2 genus string (d__;p__;c__;o__;f__;g__) x run read counts - the cross-cohort deliverable, same namespace as AGP step 21 / UPMC step 4.
