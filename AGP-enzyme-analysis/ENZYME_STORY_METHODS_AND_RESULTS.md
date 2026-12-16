# Inferred mucin-degradation and lipid A enzyme content of the American Gut cohort, enzyme microbiotypes, and their relation to ultra-processed food and to immunotherapy response

Detailed methods and results of the enzyme track. Companion to `AGP-analysis/METHODS_AND_RESULTS.md` (genus microbiotypes vs UPF) and `AGP-other-cohort-comparison/METHODS_AND_RESULTS.md` (melanoma cohorts). Every number below is copied from a step report (`metadata/<step>/report.md`; the step is named in brackets: enzyme-project steps as [1]-[8], cohort-comparison steps as [cc 5], [cc 6]); every parameter is in the corresponding `scp/<step>/main.py`. Written 2026-12-15; primary cohort only.

---

## 1. Summary

American Gut Project (AGP) 16S V4 profiles of 9,127 healthy adults (one stool per participant, bloom-filtered) were converted to inferred enzyme content with PICRUSt2 2.6.3 (3,027 EC numbers, 9,235 KEGG orthologs, 555 MetaCyc and 211 KEGG pathways, 320 KEGG modules; per-sample reference coverage good: abundance-weighted NSTI median 0.025) [1, 2]. Two enzyme sets were defined from the dbCAN substrate annotation and a user-supplied gene list: a **mucin-degradation set** (10 core ECs acting on mucin O-glycans, 30 broader host-glycan ECs, 3 curated sulfatases) and a **lipid A / LPS biosynthesis set** (11 Lpx / WaaA genes). Only 5 of the 10 core mucin ECs and 10 of the 11 Lpx ECs exist in PICRUSt2's reference tables, so every mucin result rests on five enzymes (sialidase, α-fucosidase, β-hexosaminidase, α-GlcNAc-ase, endo-α-GalNAc-ase) [3].

Inferred mucin-degradation capacity is carried mainly by *Bacteroides_H* (46 % of core-set copies) and *Phocaeicola_A* (16 %), then *Akkermansia*, *Parabacteroides_B* and *Prevotella*; LPS capacity by *Bacteroides_H* (37 %) and *Phocaeicola_A* (11 %) [4]. The LPS score tracks the KEGG lipid A module M00060 and MetaCyc lipid IVA pathways (ρ 0.97-0.99); the mucin score tracks KEGG "other glycan degradation" ko00511 (ρ 0.98) [5].

Dirichlet-multinomial "enzyme microbiotypes" fitted on the five core ECs do not form discrete types: across K = 1-16 the components are bins along one gradient of mucin-enzyme score that follows the *Bacteroides_H* share (Spearman +0.90), with overlapping neighbours and falling posteriors; they are unrelated to the genus microbiotypes (adjusted Rand index 0.00-0.01) [6, 6.2]. They show **no alignment with ultra-processed-food intake** (UPF % energy, within-protocol quartiles) at any K from 2 to 16 - globally (Q4-vs-Q1 Cramér's V 0.03-0.13, all p ≥ 0.12), per component (one survivor among 125 clusters tested, at K = 16), and continuously: the pooled correlation of the enzyme scores with UPF (+0.10 to +0.14) is a between-FFQ-protocol difference that vanishes within protocol (ρ 0.01-0.06) and after adjustment (q 0.56-0.68) [7, 7.2]. One component of the broader 26-enzyme matrix (K = 6, EM6, 661 samples) is UPF-enriched with a monotone gradient (Q4 vs Q1 OR 2.01, 1.30-3.09, q 0.009, CMH p 0.002; Q1→Q4 18 / 22 / 27 / 33 %), and diet quality (HEI-2010) is inversely associated with all mucin scores (−200 to −323 ppm per 10 points, q ≤ 0.006) [7].

The five melanoma immunotherapy cohorts (UPMC adjuvant and advanced, PRIMM, MD Anderson 16S and WGS; 651 labelled patients in the quoted set) were placed on the enzyme microbiotypes through genus-level EC copy numbers learned on AGP (median coverage ≥ 99 %), with a posterior that reproduces AGP's own labels at 99.7-100 % and a three-way calibration that marks LPS K = 4 as trusted and core K = 2 / 4 as usable with caution [cc 5]. **No enzyme microbiotype or inferred enzyme score predicts response** (65 pooled component tests, none surviving BH; score odds per SD 1.07 / 1.08 / 0.89), and the UPF-enriched enzyme clusters contain no labelled melanoma patient at all [cc 6].

Everything here is inferred gene content from 16S amplicons, not measured enzymes; the shotgun cohorts are the natural place to test the same EC sets on measured genes.

## 2. Rationale and design

The genus-level analysis found a UPF-poor Oscillospirales type and a UPF-rich *Phocaeicola_A*–*Bacteroides* type in AGP, and no relation of either to immunotherapy response in the melanoma cohorts. The question asked here is whether a *functional* definition of the community - its capacity to degrade host mucin, and secondarily its capacity to synthesise lipid A - carries a diet signal that the taxonomic one does not, and whether such enzyme-defined groups relate to response.

Chain: ASVs (AGP-analysis step 17) → inferred gene content (PICRUSt2: EC, KO, pathways) → enzyme sets (mucin degradation; Lpx) → per-sample enzyme profiles, scores and genus contributors → enzyme microbiotypes (DMM) → UPF association across all four quartiles → projection of the melanoma cohorts → response.

Design decisions taken in advance are listed in `PLAN.md` §5; decisions taken while running are in the README decisions table.

## 3. Data

| input | source | content |
|---|---|---|
| ASV table | `AGP-analysis/metadata/2026-12-09-17-min-depth-after-blooms/feature_table_cohort_depth.biom` | 431,250 Deblur 150-nt ASVs × 9,127 samples, 160,573,933 reads; bloom ASVs removed, ≥ 1,250 non-bloom reads; one sample per adult participant of the healthy subset |
| diet | `AGP-analysis/metadata/2026-12-11-25-diet-aligned-microbiotypes/agp_metadata_cohort_microbiotype_final.tsv.gz` | 2,576 FFQ respondents; UPF % energy (reviewed NOVA key v3) for 2,455 (V4 1,583, V5 687, mexico-V5 185); quartiles within FFQ protocol (Q1 617, Q2 616, Q3 611, Q4 611); HEI-2010; genus microbiotype (UPF-low 2,179 / neutral 6,948) and DMM components at K = 1-10 |
| ordination | AGP step 26 | t-UMAP of log2 genus ppm (uwot, n_neighbors 15, seed 2138) used as the common map |
| taxonomy | AGP step 18 | Greengenes2 2024.09 genus of every ASV (2,927 genus labels among the placed ASVs) |
| enzyme annotation | `dbCAN-sub.substrate.mapping.csv` (754 family rows), `subfam_EC_mapping.csv` (4,549 rows) | CAZy family → substrate → EC; 18 rows name mucin / mucin-type O-glycans, 87 rows "host glycan" |
| Lpx genes | user list | LpxA 2.3.1.129, LpxB 2.4.1.182, LpxC 3.5.1.108, LpxD 2.3.1.191, LpxH 3.6.1.54, LpxK 2.7.1.130, WaaA 2.4.99.12, LpxL 2.3.1.241, LpxM 2.3.1.243, LpxP 2.3.1.242, LpxT 2.7.4.29 |
| melanoma cohorts | `AGP-other-cohort-comparison` steps 1-4 | harmonised GG2 genus tables; one earliest stool per patient; labels: UPMC adjudicated (RFS-24 / PFS-12), PRIMM Study_Clin_Response, MD Anderson PRJNA770295 attributes; UPMC adjuvant 67 patients (62 labelled, 48 R / 14 NR), UPMC advanced 140 (135; 86 / 49), PRIMM 161 (91 / 70), MD Anderson 16S 481 (293; 193 / 100), WGS 192 (167; 106 / 61); 191 same-stool 16S / WGS pairs |
| software | PICRUSt2 2.6.3 (`/ihome/ddavar/sba50/.conda/envs/picrust2`), default bacterial reference; R 4.5.0 DirichletMultinomial; Python 3 pandas / numpy / scipy / statsmodels; matplotlib via `scp/lib/figio.py` | |

## 4. Methods

### 4.1 Input table (step 1)

ASVs with fewer than two reads summed over the cohort were removed before functional inference (the filter of the earlier `enzyme/agp/run_min2` run): 124,435 singleton ASVs and 0.077 % of reads; 306,815 ASVs retained; per-sample fraction of reads retained median 0.9993, minimum 0.9737 (smallest sample 1,223 reads); no sample removed. ASV identifiers are the sequences themselves, written to `seqs.fna` so every downstream table is keyed as the taxonomy and microbiotype tables are [1].

### 4.2 Functional inference with PICRUSt2 (step 2)

PICRUSt2 2.6.3 with its default bacterial reference: `place_seqs.py` (EPA-ng placement after HMM alignment; 305,773 of 306,815 ASVs placed, 1,042 failed the alignment filter and carried 0.002 % of reads); `hsp.py` for 16S copy number, EC and KO content (maximum-parsimony hidden-state prediction), recording the nearest sequenced taxon index (NSTI) of every ASV; ASVs with NSTI > 2 dropped (98; 0.009 % of reads); abundances divided by predicted 16S copy number and gene content summed per sample. The per-sample loop of PICRUSt2's `metagenome_pipeline.py` projected to ~40 h on 305,773 ASVs, so `main.py` imports the package's own normalisation functions (`drop_tips_by_nsti`, `norm_by_marker_copies`, `calc_weighted_nsti`) and computes the identical sum as a sparse matrix product; the result was checked against the package output (0 differing cells on the full normalised ASV table and weighted NSTI; 0 differing cells, max |diff| 6e-11, on a 296-ASV smoke test of the EC and KO tables). MetaCyc pathways with `pathway_pipeline.py` (MinPath + gap filling) from the EC table; KEGG pathways and modules from the KO table with the KO-based mapfiles shipped in the package (`--no_regroup`). The abundance-weighted per-sample NSTI is carried as a covariate. Job of record 12526778 (16 CPU, 250 GB; a 120 GB attempt was out-of-memory in the KO stage); stage resources: placement 2 h 43 min / 28 GiB, hsp EC 40 min / 19 GiB, hsp KO 56 min / 70 GiB, metagenome tables 14 + 25 min / 80 and 184 GiB, pathways ~20 min [2].

Cross-check against the earlier PICRUSt2 run on the 14,616-sample enterotype cohort (8,742 shared samples, 3,027 shared ECs): per-sample relative EC profile median ρ 0.965; sialidase 3.2.1.18 ρ 0.879; LpxA 2.3.1.129 ρ 0.972 (absolute totals not comparable: the old run was on a depth-normalised table) [2].

**What NSTI means.** NSTI is the branch-length distance from an ASV to its nearest reference genome; ≈ 0 means a close genome exists, > 2 means none. Per ASV: median 0.053 (Q1-Q3 0.024-0.093); 86 % of reads sit on ASVs with NSTI ≤ 0.05 and 98 % on NSTI ≤ 0.15. Per sample (abundance-weighted): median 0.0248, IQR 0.0185-0.0328, maximum 0.155 (one sample > 0.15) [2].

### 4.3 Enzyme reference sets (step 3)

dbCAN rows whose high-level substrate was "host glycan" or "sialic acid", or whose curated substrate named mucin, O-glycans or host glycans, were selected (95 rows, 90 with an EC) and collapsed to 42 EC strings, of which 2 end in "-" (15 family rows; unscoreable). Tiers: **core** = 10 ECs acting on the mucin O-glycan itself (sialidase 3.2.1.18, anhydrosialidase 4.2.2.15, α-L-fucosidases 3.2.1.51 / .63 / .111, α-N-acetylgalactosaminidases 3.2.1.49 / .217, endo-α-N-acetylgalactosaminidase 3.2.1.97, β-N-acetylhexosaminidase 3.2.1.52, α-N-acetylglucosaminidase 3.2.1.50); **host_glycan** = 30 ECs (galactosidases, mannosidases, glucuronidases, glycosaminoglycan lyases); **optional_sulfatase** = 3.1.6.14 (GlcNAc-6-sulfatase), 3.1.6.4 (Gal/GalNAc-6-sulfatase) and 3.1.6.1 (generic arylsulfatase, the only EC available for Gal-3S sulfatases), curated, not from dbCAN. An EC carried by both core and host-glycan rows is scored once, in the core tier. KO ids were taken from the PICRUSt2 2.6.3 `ko_info` map file and a KEGG REST snapshot (2026-12-14). Membership in PICRUSt2's prokaryotic EC (2,913 columns) and KO (10,543 columns) tables was recorded: **core 5 of 10 scoreable** (3.2.1.18, .50, .51, .52, .97; absent: 3.2.1.49, .63, .111, .217, 4.2.2.15), host-glycan 21 of 30, sulfatases 3 of 3; **Lpx 10 of 11** (LpxT 2.7.4.29 / K19803 absent). LpxL (K02517 → 2.3.1.241) and LpxP (K12974 → 2.3.1.242) carry distinct ECs in both PICRUSt2 and current KEGG; both rows kept [3].

### 4.4 Per-sample enzyme profiles, scores and genus contributions (step 4)

For every scoreable EC of both sets: copies per sample and relative abundance in parts per million of the sample's total EC copies (3,027 ECs). Scores = sums of relative abundances over the scoreable ECs of a tier: `mucin_core_score` (5 ECs), `mucin_broad_score` (core + 21 host-glycan), `mucin_sulfatase_score` (3), `lps_score` (10). Unscoreable ECs are excluded, not set to zero. Genus contributions: normalised ASV abundance (counts / 16S copies, NSTI ≤ 2) × the ASV's predicted copies of the set's ECs, summed over the ASVs of each Greengenes2 genus (2,927 labels), as share of the cohort total and as median per-sample share; the genus sums reproduce the sample EC totals to 7e-10 copies. Scores were summarised by FFQ protocol, genus microbiotype and DMM component (Kruskal-Wallis) and correlated with sample NSTI as an artefact check [4].

### 4.5 Pathway view (step 5)

MetaCyc (555), KEGG pathway (211) and KEGG module (320) abundances per sample as ppm of each table's total; pathways containing set enzymes identified through the PICRUSt2 map files (KO ids for KEGG, EC → reaction for MetaCyc); their per-sample abundance correlated (Spearman) with the step-4 scores and tabulated by genus microbiotype. No diet statistics in this step [5].

### 4.6 Enzyme microbiotypes (steps 6, 6.2)

Dirichlet-multinomial mixtures (R 4.5.0 `DirichletMultinomial`, seed 20261211 + K, Laplace approximation recorded) on the rounded per-sample copies of (a) the 5 scoreable core mucin ECs (primary matrix), (b) the 26 scoreable core + host-glycan ECs (broad; two of them predicted in no ASV, so effectively 24), (c) the 10 scoreable Lpx ECs (secondary); K = 1-8 in step 6, extended to K = 1-16 in step 6.2 (fits for K ≤ 8 reused label-for-label). K selection on the 2,455 UPF respondents split at random (numpy `default_rng(20261211)`) into a selection half (1,183) and a hold-out half (1,272): **primary criterion** Cramér's V of component × UPF quartile over all four within-protocol quartiles; **sensitivity criterion** the step-25 V of component × (Q1 vs Q4); K* = smallest K reaching 90 % of the best selection-half V; reported with the hold-out V, chi-square p and a multinomial likelihood-ratio p adjusted for FFQ protocol, collection-year bin, bloom %, log10 depth and sample NSTI. A plateau was assessed from dV/dK over K = 9-16, the smallest K within one SE of the best V, and the selection-half gain K8 → K16 against the hold-out |V16 − V8|. Whether components are types or a continuum: components ordered by median set score, with *Bacteroides_H* share, neighbour IQR overlap and assignment posteriors along the ladder. Components were cross-tabulated (adjusted Rand index) against the genus microbiotype, DMM K = 2 / 4 / 10 and Phenograph [6, 6.2].

### 4.7 UPF association (steps 7, 7.2)

For every enzyme clustering (core K = 2-16, broad and LPS at their K*) and each contrast (UPF % energy - the primary exposure - UPF % food weight with and without beverages, HEI-2010), the step-29 / 29.2 procedures of the genus project: per component Q4 vs Q1 Fisher odds ratio with Woolf CI, Benjamini-Hochberg across the components of a clustering, Cochran-Mantel-Haenszel stratified on FFQ protocol and on collection-year bin (Breslow-Day); across all four quartiles the Cochran-Armitage trend, logistic odds per quartile step, Q4-vs-rest and Q1-vs-rest odds ratios; globally chi-square and Cramér's V over Q1 + Q4 and over Q1-Q4; components with < 30 respondents uninformative. Continuous: Spearman of the four scores with UPF % energy and HEI pooled and within protocol; OLS score ~ exposure + protocol + year bin + bloom % + log10 depth + sample NSTI with HC3 errors (effect per 10 % of energy or 10 HEI points, BH over score × exposure); the same model per scoreable core and Lpx EC with log2(ppm + 1) as outcome. Every composition figure shows Q1-Q4 against the cohort baseline [7, 7.2].

### 4.8 Projection of the melanoma cohorts (cohort-comparison step 5)

Because the enzyme microbiotypes are fitted on PICRUSt2 copies of AGP ASVs, cohort samples were placed through **genus-level EC copy numbers learned on AGP**: for each of 2,925 Greengenes2 genera, the abundance-weighted mean copies per genome of every scoreable mucin-core, host-glycan and Lpx EC over AGP's normalised ASV abundances, plus the genus's effective 16S copy number (genera with < 5 ASVs or < 100 normalised reads flagged low-support; 1,952 of 2,925). A cohort sample's EC vector = genus composition (read shares for the shotgun cohorts; 16S reads divided by the genus copy number for MD Anderson 16S) × these copies; coverage = share of genus abundance with an AGP profile (median UPMC adjuvant 99.4 %, advanced 99.5 %, PRIMM 99.7 %, MDA 16S 100 %, MDA WGS 99.0 %). Vectors were scaled to the AGP median set total (core 45,869, broad 83,205, LPS 30,521 copies), rounded, and assigned to the saved DMM fits by the Dirichlet-multinomial posterior P(k | x) ∝ π_k Γ(A_k) / Γ(n + A_k) ∏_j Γ(x_j + α_kj) / Γ(α_kj), which reproduces the AGP samples' own step-6 labels from their ASV-level counts at 99.65-100 % for every clustering. **Calibration**: the genus shortcut applied to AGP itself (ASV table aggregated to genus = "genome path"; step-21 genus reads / copy number = "16S path") against the ASV-level labels, and the 191 MD Anderson stools sequenced by both assays; verdict rule: trusted if genome-path agreement ≥ 90 %, 16S-path ≥ 80 %, pair agreement ≥ 70 % and all κ ≥ 0.5; usable with caution if all ≥ 60 %; otherwise needs calibration. EC-profile displacement (Bray-Curtis between genus-based and ASV-based profiles of the same sample vs random pairs) was recorded [cc 5].

### 4.9 Response by enzyme microbiotype (cohort-comparison step 6)

Responders vs non-responders with the step-2 labels and sample rule (one earliest stool per patient; adjudicated UPMC labels; all labelled patients; strict pre-treatment stools as sensitivity): per cohort Fisher exact and Woolf odds ratio per component vs rest with BH within clustering; pooled logistic regression with cohort as fixed effect on set S1 (three shotgun cohorts + MD Anderson 16S, 651 patients; ALL5 for completeness); DerSimonian-Laird meta-analysis for components informative in ≥ 3 cohorts (checked against metafor to 3e-15); the UPF-enriched enzyme clusters (broad K6 EM6, K8 EM7) vs rest; inferred scores by response (Mann-Whitney per cohort; pooled logistic odds per within-cohort SD). The step-5 verdict is carried on every row [cc 6].

## 5. Results

### 5.1 Inferred gene content [1, 2]

306,815 ASVs (99.92 % of reads) → 305,773 placed → 305,675 after the NSTI filter (99.990 % of the step-1 reads). Tables: 3,027 ECs, 9,235 KOs, 555 MetaCyc pathways, 211 KEGG pathways, 320 KEGG modules, all with non-zero abundance across the 9,127 samples. Reference coverage is good for this cohort (sample NSTI median 0.025); the scores correlate weakly and negatively with NSTI (core −0.17, broad −0.21, sulfatase −0.24, LPS −0.05), i.e. poorly covered communities are predicted to carry fewer of these enzymes, which is why NSTI is a covariate downstream.

### 5.2 Scoreable enzymes [3]

| set | tier | ECs | scoreable in PICRUSt2 | unscoreable |
|---|---|---|---|---|
| mucin degradation | core | 10 | 5 (3.2.1.18 sialidase, 3.2.1.50 α-GlcNAc-ase, 3.2.1.51 α-fucosidase, 3.2.1.52 β-hexosaminidase, 3.2.1.97 endo-α-GalNAc-ase) | 3.2.1.49, 3.2.1.63, 3.2.1.111, 3.2.1.217, 4.2.2.15 |
| | host glycan | 30 | 21 | 9 |
| | sulfatase (curated) | 3 | 3 | - |
| lipid A / LPS | Lpx / WaaA | 11 | 10 | LpxT 2.7.4.29 |

Consequence: the GH109 / GH129 / GH27 α-GalNAc-ases and the α-1,2 / 1,3-fucosidases that are specific to mucin O-glycan removal cannot be inferred from 16S data with this reference; the core score measures sialidase, fucosidase, hexosaminidase, GlcNAc-ase and endo-GalNAc-ase capacity.

### 5.3 Enzyme profiles and who carries them [4]

| score (ppm of total EC copies) | median | IQR |
|---|---|---|
| mucin_core | 7,900 | 5,950-10,238 |
| mucin_broad | 14,140 | 11,247-17,426 |
| mucin_sulfatase | 571 | 359-826 |
| lps | 5,429 | 4,022-6,834 |

Top contributing genera (share of the set's cohort total): mucin core - *Bacteroides_H* 46.0 %, *Phocaeicola_A* 16.1 %, *Akkermansia* 5.8 %, *Parabacteroides_B* 4.4 %, *Prevotella* 3.8 %; mucin broad - *Bacteroides_H* 42.7 %, *Phocaeicola_A* 13.4 %, *Akkermansia* 4.5 %, *Parabacteroides_B* 3.9 %, *Blautia_A* 3.1 %; LPS - *Bacteroides_H* 36.5 %, *Phocaeicola_A* 11.2 %, *Prevotella* 8 %, *Alistipes_A* 6 %, *Parabacteroides_B* 5 %.

Scores differ strongly by FFQ protocol (core median V4 7,695 / V5 10,217 / mexico-V5 6,921 ppm, Kruskal-Wallis p 3.9e-62; LPS 5,129 / 7,209 / 5,688, p 7.5e-73) - the protocol tracks collection era and laboratory batch - and by genus microbiotype (core UPF-low 7,082 vs neutral 8,272 ppm, p 1.3e-66; LPS 4,960 vs 5,573, p 2.8e-23): the Oscillospirales-rich UPF-low type carries fewer inferred mucin and LPS enzymes.

### 5.4 Pathways [5]

Of 1,086 pathways / modules, 33 contain set enzymes (30 predicted). The LPS set maps to KEGG M00060 (KDO2-lipid A biosynthesis; median 4,626 ppm; ρ with lps_score +0.987), ko00540 (8,072 ppm; +0.983), MetaCyc NAGLIPASYN-PWY (lipid IVA; 3,390 ppm; +0.972) and KDO-NAGLIPASYN-PWY. Mucin-set ECs map to ko00511 "other glycan degradation" (22,187 ppm; ρ with mucin_core +0.984), ko00531 glycosaminoglycan degradation, M00079 keratan sulfate degradation (8,348 ppm; +0.979) and related N-glycan / GAG modules. The pathway layer therefore adds no information beyond the EC scores; it confirms that the scores sit where KEGG places these enzymes.

### 5.5 Enzyme microbiotypes: types or a gradient? [6, 6.2]

K selection (selection half n = 1,183, hold-out n = 1,272):

| matrix | K range | K* four-quartile | hold-out V (p) | K* Q1-vs-Q4 | hold-out V (p) | Laplace minimum |
|---|---|---|---|---|---|---|
| core (5 ECs) | 1-8 | 8 (boundary) | 0.051 (0.98) | 8 (boundary) | 0.079 (0.78) | 8 |
| core | 1-16 | 14 | 0.104 (0.37) | 9 | 0.087 (0.78) | 9 |
| broad (26 ECs) | 1-8 | 6 | 0.066 (0.35) | 8 | 0.142 (0.075) | 8 |
| broad | 1-16 | 13 | 0.104 (0.25) | 15 | 0.189 (0.063) | 16 |
| LPS (10 ECs) | 1-8 | 4 | 0.054 (0.26) | 8 | 0.138 (0.096) | 8 |
| LPS | 1-16 | 14 | 0.100 (0.51) | 15 | 0.145 (0.49) | 15 |

For the core matrix the selection-half V stops rising after K = 8 (dV/dK over K = 9-16 +0.0019 per K; the gain from K = 8 to 16, +0.014, is smaller than the hold-out |V16 − V8| of 0.044) and the hold-out p is above 0.05 at every K. At K* = 14 the components form a ladder of median core score from 1,708 to 12,427 ppm whose rank correlates with the components' mean *Bacteroides_H* share at Spearman +0.90; adjacent components' IQRs overlap in 13 of 13 neighbour pairs; the sample-weighted mean maximum posterior falls from 0.76 at K = 8 to 0.63 at K = 16 (73 % of samples below 0.8). Only small *Prevotella*-, *Akkermansia*- and *Stenotrophomonas* / *Acinetobacter*-dominated components are distinct patterns, and they recur at every K. This is a continuous gradient - the *Bacteroides_H* / *Phocaeicola* share of the set's copies - cut into finer bins, not a set of discrete enzyme types. ARI of the enzyme clusterings with the genus microbiotype is 0.00-0.01 (core K8 vs DMM K4 0.09, vs Phenograph 0.03): the two typings partition the cohort along different axes.

Figures: `metadata/2026-12-15-6.2-enzyme-microbiotypes-extended-K/k_selection_extended.png`, `component_gradient.png`, `posterior_by_K.png`; one map per clustering and one card per component (map, EC profile, genus contributors, UPF composition) in `metadata/2026-12-15-6.3-enzyme-microbiotype-figures/` (16 maps, 128 cards, 512 panels).

### 5.6 UPF and diet quality [7, 7.2, 8]

**Enzyme microbiotypes vs UPF % energy (2,455 respondents).** Core clusterings at K = 2-16: global Q4-vs-Q1 Cramér's V 0.031-0.126 (chi-square p 0.12-0.73), four-quartile V 0.025-0.080 (p 0.18-0.79). Per component, before any correction, the smallest Fisher p among the 35 core clusters at K ≤ 8 is 0.038 (K4 EM3, OR 1.30), then 0.051 (K5 EM2, OR 1.29) and 0.071 (K7 EM6, OR 1.40) - one nominal hit among 35 tests, with effect sizes a third of the genus result (OR 1.46-1.60); the smallest trend p is 0.074. After BH no core component at K = 2-15 survives; at K = 16 one does (EM9, n 59, OR 0.43, 0.24-0.75, q 0.049, CMH p 0.004) - one of 125 core clusters tested, at the K with the least stable assignments. Broad matrix: K6 EM6 (661 samples, 192 respondents; 61 % of its mucin-broad copies from *Bacteroides_H*) is UPF-enriched - Q4 share 33.3 % vs Q1 17.7 %, OR 2.01 (1.30-3.09), q 0.009, CMH on protocol p 0.0017 (Breslow-Day 0.51), Cochran-Armitage z +3.42 (q 0.0037), odds × 1.26 per quartile step, Q1 / Q2 / Q3 / Q4 = 18 / 22 / 27 / 33 % - and recurs as K8 EM7 (OR 1.94, q 0.031, z +3.17). LPS clusterings: no component survives for UPF % energy; at K = 15 two show an ordinal trend (EM5 z +3.08, q 0.015; EM11 z −3.39, q 0.011) without surviving the extremes test. Across the 12 extended clusterings × 4 contrasts, 8 components survive BH + CMH, mostly small HEI- or UPF-weight-linked clusters (largest: broad K15 EM15, n 38, OR 3.99 for UPF % weight).

**Continuous scores vs UPF % energy** (adjusted OLS per 10 % of energy, HC3): mucin_core +29.6 ppm (−68.7 to +127.9, q 0.68); mucin_broad +68.6 (−71.7 to +209.0, q 0.56); sulfatase +3.9 (−6.2 to +14.1, q 0.60); LPS +33.2 (−27.9 to +94.4, q 0.56). Pooled Spearman +0.100 / +0.109 / +0.097 / +0.136, but within protocol (V4 / V5 / mexico-V5) 0.01 / 0.05 / 0.03, 0.02 / 0.06 / 0.02, 0.01 / 0.05 / 0.06 and 0.02 / 0.01 / 0.11: the pooled correlation is the V5-protocol difference in both the scores and the UPF share, not a within-instrument gradient. Per EC: no core or Lpx enzyme reaches q < 0.05 (LpxP 2.3.1.242 −0.074 log2 units per 10 %, q 0.069).

**Diet quality (HEI-2010, n = 2,576):** mucin_core −200.1 ppm per 10 points (−316.6 to −83.7, q 0.006), mucin_broad −322.5 (q 0.002), sulfatase −16.5 (q 0.03), LPS −56.4 (q 0.43); per EC 3.2.1.50 (−0.063 log2 per 10 points, q 0.028), 3.2.1.51 (−0.040, q 0.028), 3.2.1.52 (−0.032, q 0.009) fall and LpxM 2.3.1.243 rises (+0.083, q 0.028); broad K6 EM2 is HEI-Q4-enriched (OR 1.58, q 0.004) and EM6 HEI-Q4-depleted (OR 0.43, q 0.002).

The Q1 / Q4 respondents are interleaved across every enzyme map (`metadata/2026-12-15-8-upf-extremes-on-enzyme-maps/`, 16 figures); per-component Q4 and Q1 shares sit on the cohort baseline except broad K6 EM6 / K8 EM7.

### 5.7 The melanoma cohorts on the enzyme microbiotypes [cc 5]

Coverage of the genus-based inference: median 99.0-100 % of each cohort's genus abundance. Calibration (agreement with the ASV-level labels; genome path / 16S path on AGP; 191 MD Anderson same-stool pairs):

| clustering | AGP genome path | AGP 16S path | MDA pairs | min κ | verdict |
|---|---|---|---|---|---|
| core K2 | 94.1 % | 92.6 % | 91.1 % | 0.48 | usable with caution (κ) |
| core K4 | 81.6 % | 78.2 % | 80.1 % | 0.63 | usable with caution |
| core K8 | 72.0 % | 67.4 % | 61.3 % | 0.47 | usable with caution |
| core K14 | 66.3 % | 61.6 % | 58.6 % | 0.44 | needs calibration |
| broad K6 | 78.4 % | 74.4 % | 72.3 % | 0.46 | usable with caution |
| broad K8 | 73.8 % | 70.2 % | 77.0 % | 0.63 | usable with caution |
| broad K13 | 67.7 % | 62.3 % | 61.3 % | 0.51 | usable with caution |
| LPS K4 | 95.9 % | 88.5 % | 74.9 % | 0.61 | trusted |
| LPS K14 | 93.0 % | 82.5 % | 62.3 % | 0.52 | usable with caution |

The inferred set profiles lie far closer to the same sample's ASV-level profile than random pairs (Bray-Curtis median core 0.015 vs 0.068; broad 0.039 vs 0.153; LPS 0.001 vs 0.043). Component shares differ from AGP: core K2 (EM1 / EM2 %) AGP 78 / 22, UPMC adjuvant 66 / 34, UPMC advanced 64 / 36, PRIMM 32 / 68, MD Anderson 16S 89 / 11, WGS 95 / 5; LPS K4 EM4 holds 39-55 % of the shotgun cohorts vs 15 % of AGP; broad K6 EM6 - the UPF-enriched component - holds 7 % of AGP and **0 labelled melanoma patients in any cohort** (one unlabelled MD Anderson 16S sample).

### 5.8 Response [cc 6]

S1 pooled logistic models (651 patients, cohort fixed effect), 65 component-vs-rest tests across eight clusterings: 2 nominal p < 0.05 (core K14 EM7 OR 0.40, 0.18-0.85, p 0.017 - in a clustering that needs calibration; LPS K14 EM12 OR 0.60, 0.37-0.96, p 0.034), 0 survive BH within clustering. Trusted / cautious clusterings: LPS K4 EM1-EM4 OR 0.86 / 1.12 / 1.05 / 1.00 (all p ≥ 0.43); core K2 EM1 / EM2 0.91 / 1.10 (p 0.65); core K4 EM1-EM4 1.30 / 0.87 / 1.05 / 0.74 (p ≥ 0.19). Random-effects meta-analyses agree. Per cohort, 16 of 286 informative Fisher tables have p < 0.05 and five pass BH within their clustering, each in a single cohort and none replicating (e.g. UPMC advanced core K2 EM2 OR 2.33, 1.07-5.07, q 0.041). Inferred scores by response (pooled odds per within-cohort SD): mucin_core 1.07 (0.91-1.25, p 0.44), mucin_broad 1.08 (0.92-1.27, p 0.35), LPS 0.89 (0.75-1.05, p 0.15). The UPF-enriched enzyme clusters cannot be tested (no labelled patient). The strict pre-treatment set (18 patients) shows nothing.

## 6. Limitations

1. **Inference, not measurement.** All AGP enzyme content is predicted from 16S V4 by nearest-genome content; it reflects the reference consensus of the nearest genomes, cannot separate strains (mucin-degradation capacity varies within *Bacteroides*), and is only as good as reference coverage (NSTI; here good, and used as a covariate).
2. **Half the core set is unscoreable.** The mucin-specific α-GalNAc-ases and α-1,2 / 1,3-fucosidases are absent from PICRUSt2's reference tables; the "mucin core" score is five enzymes, several of which (β-hexosaminidase, sialidase) also act on non-mucin substrates. The set is a capacity, not a demonstrated activity.
3. **Few features.** A 5-EC matrix cannot support many mixture components; the DMM result (a *Bacteroides_H* gradient) is as much a statement about the matrix as about biology.
4. **Protocol confounding.** UPF share and the enzyme scores both differ by FFQ instrument; every test is within protocol or protocol-adjusted, and the pooled correlations are reported only to show the confound.
5. **Cohort placement is genus-mediated** (coverage ≥ 99 %, posterior exact on AGP, but assignment agreement 59-96 % depending on K); only LPS K = 4 meets the "trusted" rule, and the response conclusions at finer K are exploratory.
6. **Primary cohort only** for the AGP side; the noabx / noabx-all branches would each need a ~5-h, 250 GB PICRUSt2 run.
7. **Multiplicity.** Several hundred component tests were run across K, contrasts and matrices; BH was applied within clustering, and isolated survivors at high K (core K16 EM9; small broad / LPS K15 clusters) should be read as such.

## 7. Interpretation

At the level of inferred gene content, the communities of the AGP cohort differ mainly in how much *Bacteroides* / *Phocaeicola*-encoded mucin- and LPS-related enzyme capacity they carry, and that quantity is a continuum rather than a set of types. Ultra-processed-food intake does not move it: neither the enzyme-defined groups nor the continuous scores track UPF % energy once the FFQ instrument is accounted for. Diet quality does, weakly and in the expected direction (higher HEI, less inferred mucin-degrading capacity), and one broad host-glycan-rich *Bacteroides_H* component is over-represented among the highest UPF consumers. None of this transfers to immunotherapy response in the melanoma cohorts, where the enzyme microbiotypes are unrelated to outcome and the UPF-enriched component is absent. The genus-level UPF-low / neutral structure of the main analysis therefore does not reproduce at the inferred-enzyme level, which argues that the taxonomic signal is carried by lineages (uncultured Oscillospirales) whose functional repertoire PICRUSt2 cannot resolve, rather than by mucin-degradation capacity per se. The direct test is the same EC sets on the measured gene content of the shotgun cohorts.

## 8. Reproducibility

Project `/ix1/ddavar/AGP/AGP-enzyme-analysis` (cluster, source of truth), mirror `/Users/soahum/Projects/AGP/AGP-enzyme-analysis`, GitHub `soahum-b/AGP-other-analyses` (scripts, reports, codebooks, figures, aggregate tables; no sample-level tables). Steps: `scp/2026-12-14-1-input-asv-table`, `-2-picrust2` (SLURM, `run.sbatch`), `-3-enzyme-reference-sets`, `scp/2026-12-15-4-enzyme-profiles`, `-5-pathways`, `-6-enzyme-microbiotypes` (`dmm_enzyme.R`), `-6.2-enzyme-microbiotypes-extended-K`, `-6.3-enzyme-microbiotype-figures`, `-7-upf-association`, `-7.2-upf-association-extended-K`, `-8-upf-extremes-on-enzyme-maps`; cohort side `AGP-other-cohort-comparison/cohort-comparison/scp/2026-12-15-5-assign-to-enzyme-microbiotypes` and `-6-response-by-enzyme-microbiotype`. Each writes `report.md`, `variable_codebook.md`, `commands.sh` and `notes_for_docs.md` under `metadata/<step>/`; `env.sh` sets `AGP_COHORT` and `AGP_HEI_STEP`; run order and environments are in the README. Every multi-panel figure also exists panel by panel under `metadata/<step>/panels/`.

## 9. References

- Douglas GM, Maffei VJ, Zaneveld JR, et al. PICRUSt2 for prediction of metagenome functions. Nat Biotechnol 2020;38:685-688. [unverified against CrossRef]
- Zheng J, Hu B, Zhang X, et al. dbCAN-seq update: CAZyme gene clusters and substrates in microbiomes. Nucleic Acids Res 2023;51(D1):D557-D563. [unverified]
- Holmes I, Harris K, Quince C. Dirichlet multinomial mixtures: generative models for microbial metagenomics. PLoS ONE 2012;7:e30126. [unverified]
- Raetz CRH, Whitfield C. Lipopolysaccharide endotoxins. Annu Rev Biochem 2002;71:635-700. [unverified]
- Monteiro CA, Cannon G, Levy RB, et al. Ultra-processed foods: what they are and how to identify them. Public Health Nutr 2019;22:936-941.
- McCulloch JA, Davar D, Rodrigues RR, et al. Intestinal microbiota signatures of clinical response and immune-related adverse events in melanoma patients treated with anti-PD-1. Nat Med 2022;28:545-556.
