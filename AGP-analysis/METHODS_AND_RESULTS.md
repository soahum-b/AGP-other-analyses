# AGP-analysis - Methods and Results (working draft)

Manuscript-style record of the American Gut pipeline, kept in step with the cluster runs. Every number
is taken from a step report in `metadata/<step>/report.md` (the step is named in brackets) and every
parameter from the corresponding `scp/<step>/main.py`; the README's decisions table gives the reasons.
Status 2026-12-11: steps 1-22, 24 and 25 run on the cluster; 23's cross-checks still running; 26 queued; 27+ planned.
Sections marked *pending* are placeholders to be filled from the reports when the steps complete.

---

## Methods

### Data source

American Gut Project (AGP; Qiita study 10317; McDonald et al. 2018) sample metadata were exported from
Qiita on 2026-12-03 (`10317_20261203-103741.txt`; 42,464 samples x 1,402 columns) together with the
sample-preparation summary (downloaded 2026-12-08). The 16S rRNA V4 amplicon feature table was obtained
with redbiom 0.3.9 from the Qiita context `Deblur_2021.09-Illumina-16S-V4-150nt-ac8c0b` (Deblur 2021.09,
reads trimmed to 150 nt, 256,926 samples), i.e. Deblur "reference-hit" tables: sequences that pass
Deblur's positive filter (SortMeRNA against Greengenes 13_8 88% OTUs, >= 65% identity / 60% coverage),
a coarse 16S screen that removes non-16S and artefactual sequences but imposes no taxonomic constraint.
Where a sample had been sequenced in more than one preparation, the preparation with the most reads was
kept (6,599 of 24,727 samples) [step 6]. Food-frequency questionnaire (VioScreen) data were obtained from
the AGP FTP (`ftp.microbio.me/AmericanGut/raw-vioscreen/`; grams/day 2019 table, kcal/day Nov-2022
barcode-indexed V4 table, start/stop timestamps, survey-to-barcode map) with SHA-256 checksums recorded.

### Software

Metadata steps: Python 3 with pandas (every column read as text; "" = missing), biom-format 2.1.17.
Sequence steps: QIIME 2 2024.10.1 (amplicon distribution) with q2-greengenes2 2024.1 (iow 1.0.8,
scikit-bio 0.6.0, scipy 1.13.0), Greengenes2 release 2024.09 (taxonomy and phylogeny trees with V4 ASV
tips). All steps are scripts (`scp/<date>-<n>-<name>/main.py`) that read the previous step's output and
write a table, a variable codebook and a report; nothing is edited by hand.

### Cohort definition

Starting from 42,464 registered kits (30,811 participants), we kept samples that were sequenced
(36,586) [2]; human samples with a participant ID, removing blanks and environmental controls by the
laboratory field `env_package` rather than by name matching [3]; stool samples (27,205) [4]; and the
"healthy subset" of McDonald et al. 2018: BMI 18.5-30 kg/m2, no self-reported inflammatory bowel
disease, no diabetes, no antibiotics in the past year, a blank answer failing the rule (12,100 samples,
10,651 participants) [5]. Samples absent from the Deblur context (957) or with fewer than 1,250 reads
(108) were removed (11,035 samples) [7]. VioScreen questionnaires were linked to samples by survey ID and
barcode (1,956 samples, 1,707 participants; FFQ date = `vioscreen_started`) [8]. One sample per
participant was retained, preferring the FFQ-linked sample, then the deepest, then the lower sample ID
(9,721 participants; 1,314 repeats removed, no ties) [9]. Text values were normalised (bracket wrappers,
booleans, case variants) [10]; participants aged 18-100 were kept (178 blank, 229 under 18, 1 over 100
excluded; 9,313 participants, 1,673 with FFQ) [11]. Collection dates were parsed from three timestamp
formats, implausible dates flagged but never used for exclusion [12]; 70 ordinal survey variables were
coded (0 = none/never/lowest; recency scales reversed; 0 unmapped answers) [13].

**Sensitivity cohorts (2026-12-13).** Two further cohorts run through the identical scripts (`scp/lib/make_branch.py`
builds a branch tree; the rule is selected by the environment variable `AGP_COHORT`, read by steps 5, 9 and 11):
`noabx` keeps stool samples reporting no antibiotics in the past year with the one-sample-per-participant and 18-100
age rules but without the BMI, IBD and diabetes rules (12,238 samples after the bloom-depth filter; 4,278 FFQ-linked
samples, 3,407 with UPF: V4 2,132 / V5 978 / mexico-V5 297) [branch noabx, steps 5-17]; `noabx-all` keeps every
no-antibiotic stool sample of every age, repeat samples included - the sample set of the earlier enterotype
analysis (phylogenetic_composition step 20), in which repeat samples of one participant are not independent and
are flagged as such. Branches skip rarefaction, core diversity and the technical PERMANOVA; their results are
reported separately and never pooled with the primary cohort.

### Diet variables

Each of the 259 VioScreen food groups was assigned a NOVA group (Monteiro et al. 2019) using the
classification developed in the July 2026 `upf_microbiome` work; 47 low-confidence bundles were
re-reviewed and five items carry a primary and a sensitivity assignment (yogurt 1/4, nuts and peanut
butter 1/4, other cheese 3/4, burritos and tacos 3/4, flour tortillas 3/4). For each respondent we
computed grams/day and kcal/day per NOVA group and the ultra-processed share (NOVA 4) as % of energy
(primary), % of grams, with sensitivity and high-confidence-only variants [14]. Energy data (Nov-2022
V4 table) were available for 1,550 of the 1,673 respondents.

**Run 2 (2026-12-13): all VioScreen protocols [8.2, 14.2].** The original FFQ link [8] ran through the 2019
result tables, which hold only first-generation kits; the Nov2022 barcode-indexed export also holds the
V5 instrument (newer kits, 2020-2022) and a Mexican V5 variant. Step 8.2 links through these files directly
(`ffq_protocol` = V4 / V5 / mexico-V5), raising the FFQ-linked healthy, depth-passing samples from 1,956 to
2,935 (979 new samples, 964 participants) [8.2]. Step 14.2 recomputes grams and kcal by NOVA group from the
three protocol file pairs with a key of 546 Nov2022 column names (`nova_all_protocols.csv`): the step-14
decisions for every V4 item, inheritance through VioScreen's food code (same name prefix first, then same
code) for V5 columns that split or repeat a V4 item, the AGP UPF project's food-code crosswalk
(`vioscreen_nova_crosswalk_v2.tsv`) for 188 V5-only columns, and 45 assignments made on 2026-12-13 (36 Mexican
foods, semi-skimmed-milk and decaf-coffee lines) listed for review in `nova_all_protocols_readme.md`. For the
1,549 respondents scored by both steps, UPF % energy is unchanged (Spearman rho = 1.000, median absolute
difference 0.02 points) [14.2]. The UPF share differs by instrument - medians 21.3 (V4, n = 1,625), 33.5 (V5,
n = 687) and 30.9 % energy (mexico-V5, n = 185) [14.2]; the crosswalk's own comparison attributes most of the
V4-V5 gap to the instrument rather than to item coverage - so from step 25 onward quartiles are cut within
protocol, `ffq_protocol` enters the adjusted models, and every per-cluster test is stratified on it [25, 29].
HEI-2010 is taken from the Nov2022 HEI table for all protocols, with the 2019 scores as fallback [24.2]; the
Nov2022 export is a re-processing of the same questionnaires (updated food database), so 2019 and Nov2022
values differ by fractions of a point (HEI totals median 0.19; 95.5% of grams cells within 0.05 g/day) [8.2, 24.2].

### Healthy Eating Index (step 24)

VioScreen scores each questionnaire on the HEI-2010 (Guenther et al. 2013): a total of 0-100 and twelve components (nine
adequacy components - total vegetables, greens and beans, total fruit, whole fruit, whole grains, dairy, total proteins,
seafood and plant proteins, fatty-acid ratio - and three moderation components - refined grains, sodium, empty calories -
which score higher when intake is lower). The scores were joined to the cohort through the same questionnaire identifier
used for the food-group data, checked against the published component bounds and for component sums equal to the total,
and quartiled among the in-cohort respondents [24].

### Feature table processing

The feature table was restricted to the 9,313 cohort samples and ASVs without reads were dropped [15].
Room-temperature "bloom" sequences were removed following Amir et al. 2017 and McDonald et al. 2018:
the ten top-ranked bloom sequences of Amir et al. (`newbloom.10.fna`, knightlab-analyses/bloom-analyses,
commit 998e5bc), trimmed to 150 nt and matched exactly, removed from every sample [16]. The 1,250-read
minimum was then re-applied to non-bloom reads, dropping 186 samples (McDonald et al. counted their
threshold after bloom removal) [17]. ASVs were restricted to tips of the Greengenes2 2024.09 taxonomy
tree with `qiime greengenes2 filter-features`, and taxonomy was read off the tree with
`taxonomy-from-table` (no classifier; GTDB-220-based names) [18]. The table was rarefied once to 1,250
reads with `qiime feature-table rarefy`; the saved rarefied table is used by all diversity steps [19].

### Diversity (steps 20 and 22)

Alpha (observed ASVs, Shannon, Pielou evenness, Faith's PD) and beta diversity (Jaccard, Bray-Curtis,
unweighted and weighted UniFrac, with PCoA) were computed on the rarefied table with the Greengenes2
phylogeny sheared to the cohort's 118,892 ASVs (bp shear, single-child nodes pruned) [20]. Faith's PD is
reported in the native branch-length units of the Greengenes2 2024.09 phylogeny (root-to-tip distance median
292 in the sheared tree), which are roughly two orders of magnitude larger than substitutions per site; the
values are comparable across cohorts placed on the same tree but not with PD computed on other trees.
PERMANOVA (vegan::adonis2 2.7.3, 999 permutations, marginal terms and whole model) of all four distance
matrices against collection year, bloom percentage and log10 depth quantified technical structure [22].


### Analytical design (explainers; the parameters are in the step scripts named)

**Why Dirichlet-multinomial mixtures for the microbiotypes (step 23).** A Dirichlet-multinomial mixture (DMM; Holmes,
Harris & Quince 2012) treats each sample's genus counts as a multinomial draw whose proportions were themselves drawn from
a Dirichlet distribution; a mixture of K Dirichlets is K "community types", each with a typical composition (the Dirichlet
mean) and a spread around it (the concentration, which absorbs the over-dispersion a plain multinomial cannot). Fitting
returns the K type profiles and, for every sample, a posterior probability of belonging to each type - soft membership, so
that a sample at 0.55/0.45 is recorded as intermediate rather than forced into a bin. K is chosen by the Laplace
approximation to the model evidence (BIC and AIC are reported alongside). The method was chosen because (i) it works on
raw counts - no rarefaction and no log or centred-log-ratio transform are needed, and sequencing depth is handled by the
likelihood; (ii) it is generative, so a model fitted on the American Gut cohort can *assign* a new sample from another
cohort by computing its posterior, without refitting - the rule throughout this project is that a model or a score is
transferred between cohorts, never the feature tables; (iii) it is the method behind most community-type work since Ding
& Schloss 2014, so its behaviour is known. Its known weaknesses are that it can split a continuous gradient (the
*Prevotella*-*Bacteroides* axis) into arbitrary bins and that the Laplace-optimal K grows with sample size; with 9,127
samples the unsupervised optimum may be K = 8-10. Partitioning around medoids on Bray-Curtis and Jensen-Shannon
distances (the Arumugam et al. 2011 procedure) with Calinski-Harabasz, silhouette and prediction strength, 50 bootstrap
refits (adjusted Rand index) and cross-tabulations against the technical covariates are run as checks on the DMM, not as
alternative definitions.

**How the number of microbiotypes is set (step 25).** The unsupervised DMM is kept as fitted for every K = 1..10; the
resolution is chosen by how the ultra-processed-food share projects onto the components. Among FFQ respondents the UPF
extremes (lowest and highest quartile of % energy from NOVA-4 foods) are cross-tabulated with the components of each K;
on a random half of these respondents the separation is measured (Cramer's V, the odds of Q4 versus Q1 in the most
UPF-enriched component, the share of Q1+Q4 samples held by the two most polarised components, and a likelihood-ratio test
of UPF in a multinomial model already containing year bin, bloom share and depth). K* is the smallest K whose Cramer's V
reaches 90% of the best K's - the fewest types that still separate the diet extremes. The same statistics on the other half
are the reported association, because choosing K on the same samples that are then tested would make the test circular.
Components are merged by their UPF profile (odds ratio of Q4 vs Q1 >= 1.5 "UPF-high", <= 1/1.5 "UPF-low", otherwise
"neutral") into the final microbiotypes, each sample carrying the summed posterior of its merged group. The Healthy
Eating Index (HEI-2010, step 24) is projected onto the final microbiotypes afterwards as an independent check and takes
no part in the choice of K or in the merging: in this cohort HEI and UPF share are nearly uncorrelated (Spearman rho =
-0.084, n = 1,508 [24]), so they are separate dimensions of diet and are kept separate.

**Projection of the patient cohorts onto the American Gut reference (cohort-comparison pipeline).** Three layers, in
decreasing strength. (1) Microbiotype assignment: each PRIMM, UPMC (adjuvant and advanced) and, later, MD Anderson sample's
Greengenes2-genus counts are scored with the saved AGP DMM at K* (posterior per component), mapped through the same merge
map to a final microbiotype and an intermediate flag; nothing is refitted. Within each cohort the microbiotype is then
related to response, progression-free survival and immune-related adverse events; following McCulloch et al. 2022 each
microbiotype receives an odds ratio for response (in-type versus out-of-type, 2 x 2) per cohort, and the per-cohort odds
ratios are pooled with a random-effects meta-analysis (R package meta) with a heterogeneity test, shown as one forest plot
per microbiotype. (2) Diet projection where diet data exist: UPMC advanced has an FFQ with the NOVA-4 share for all 140
sequenced patients, so its UPF quartiles can be tested against the AGP-defined UPF-high/UPF-low types directly - the
external validation of the step-25 choice; UPMC adjuvant has no FFQ; PRIMM's dietary questionnaire is not in the public
deposit (requested from the authors); the MD Anderson deposit carries dietary-screener variables (fibre category and DSQ
scores), which allow a fibre projection but not a NOVA-4 share or an HEI total. (3) Ordination: each cohort's samples are
placed by nearest neighbours in genus space on the AGP t-SNE/Phenograph map (step 26), one figure per cohort with AGP in
grey and the cohort coloured by response. Caveat stated with every projection: the cohorts are shotgun metagenomes and AGP
is 16S V4, so the genus tables share a namespace (Greengenes2 2024.09) but not a measurement; the plausibility of the
assigned type frequencies is checked in each cohort and MMUPHin-adjusted abundances are the fallback.

**Elements adopted from McCulloch et al. 2022 (Nat Med 28:545).** Besides the per-cluster odds ratio above: the Phenograph
(k = 30) + t-SNE (uwot) "tentative microbiotypes" as a cross-check of the DMM (adjusted Rand index); PERMANOVA with
vegan::adonis2 on Bray-Curtis, 999 permutations; per-feature Mann-Whitney U tests on parts-per-million relative abundance
with log2 fold change of the geometric mean of (ppm + 1) between groups (the JAMS implementation, gtools::foldchange2logratio
arithmetic), Benjamini-Hochberg adjusted and drawn with ComplexHeatmap - implemented once as a shared library and used for
every group comparison in every cohort (responder/non-responder, PFS at 12 months, irAE, PPI, and in AGP UPF, fibre and
deprivation-index groups); and, in the cohort-comparison pipeline, their machine-learning sequence: ComBat batch
correction by study, class balancing by random down-sampling, k-means (k = 150) feature reduction with cluster membership
recorded, caret random forest / polynomial SVM / binomial GLM with the best of 100 replicates of 70/30 train-test splits,
leave-one-cohort-out training with the same inner selection, consistency across cohorts and methods summarised by a
random-effects model, and a manual score (+2.5 per favourable taxon above its Cox cut-point, -1 per unfavourable) trained
on the Pittsburgh cohort and evaluated in the others. One deliberate difference: McCulloch's features were Kraken 2
lowest-known-taxon abundances from the JAMS assembly pipeline; ours are Greengenes2 genera (16S and shotgun) and, for the
shotgun cohorts, Web of Life 2 genomes from bowtie2/Woltka. The procedures are the same; the feature space is not, and
results are not expected to reproduce taxon-for-taxon.

**Per-cluster enrichment test (step 29).** For each clustering (Phenograph; DMM K = 2..10) and each contrast (UPF % energy,
% weight, % weight without beverages, HEI-2010; Q4 vs Q1 with quartiles cut within FFQ protocol), the Q2/Q3 respondents are
held out and each cluster is tested against all others in a 2 x 2 table: Fisher's exact test, odds ratio with Woolf 95% CI
(0.5 added to every cell when one is zero), the cluster's Q4 share with a Wilson 95% CI, Benjamini-Hochberg across the
clusters of that clustering; the Cochran-Mantel-Haenszel odds ratio and test stratified on FFQ protocol (and, as a second
check, on collection-year bin) with the Breslow-Day homogeneity test; the global cluster x quartile chi-square and Cramer's V;
and the protocol x cluster chi-square as the confounding diagnostic. A cluster "survives" when q_BH < 0.05 and the
protocol-stratified CMH p < 0.05; clusters with fewer than 30 contrast respondents are tested but marked uninformative.
The CMH and Breslow-Day implementations were checked against statsmodels `StratifiedTable` on a three-stratum example
(identical OR, p and homogeneity p).

### Genus table (step 21)

For taxon-level analyses the unrarefied Greengenes2 table was collapsed to genus with `qiime taxa collapse
--p-level 6` - the same command applied to the shotgun cohorts after their genomes are placed on the
Greengenes2 tree, so genus labels are directly comparable across cohorts. No prevalence or abundance filter
was applied at this stage; ASVs classified only to a higher rank were kept as partial lineages [21].

---

## Results

### Cohort

Of 42,464 registered AGP kits, 9,127 adult stool samples from 9,127 participants met all criteria
(flow: 36,586 sequenced -> 27,205 stool -> 12,100 healthy-subset -> 11,035 with >= 1,250 reads -> 9,721
one per participant -> 9,313 aged 18-100 -> 9,127 with >= 1,250 non-bloom reads). Median age 48.6 years
(range 18-96.7) [11]. 1,630 participants (17.9%) completed a VioScreen FFQ; the FFQ was taken a median
1 day before the sample, 84% within +/-30 days and 94% within +/-180 days, 50 more than a year apart
[12, 17]. Samples span collection years 2012-2026; the 2016 and 2018 waves were over-represented among
the 186 samples lost to the post-bloom depth rule (30% and 26% of dropped vs 16% and 16% of kept),
with no seasonal pattern [17].

### Diet

Among the 1,550 respondents with energy data, ultra-processed foods supplied a median 21.2% of energy
(mean 22.7%; IQR 12.6-30.7; p10-p90 7.0-40.6) under the primary NOVA assignment and 36.8% under the
sensitivity assignment; 5.2% of grams (11.8% excluding beverages). Energy by NOVA group 1/2/3/4 was
48.3 / 8.5 / 20.5 / 22.7%. The largest NOVA-4 energy sources were whole-grain breads (10.4% of UPF
kcal), chocolate and candy (8.2%), regular salad dressing (7.8%), cookies and cakes (6.8%) and pizza
(6.7%) [14]. For context, US adults in NHANES derive 53.5-58% of energy from ultra-processed foods
(Martinez Steele et al. 2016; Juul et al. 2022; Martinez Steele et al. 2023); the comparison is
qualitative (24-h recalls vs FFQ bundles; self-selected cohort). These are the 9,313-participant
numbers; 43 FFQ respondents were among the 186 samples removed at step 17 and the FFQ figures will be
re-stated on the 1,630 when the diet analyses are run.

HEI-2010 totals were available for all 1,630 respondents (1,508 with both HEI and UPF % energy): median 73.8 (IQR
66.3-79.6; 10th-90th percentile 58.4-83.7; range 22.7-96.4; quartile cut-points 66.3/73.8/79.6), a high-diet-quality
group by US standards. No component fell outside its bounds and components summed to the total in every row. HEI total
and UPF % energy were nearly uncorrelated (Spearman rho = -0.084), so the two diet measures are treated as separate
dimensions [24].

### Sequencing, blooms and taxonomy

The cohort table held 209.7 M reads over 433,421 ASVs (median 15,439 reads/sample); 85.3% of ASVs
occurred in a single sample but 85.5% of reads belonged to the 422 ASVs present in >= 1,000 samples
[15]. Bloom sequences accounted for 23.3% of all reads (48.9 M); the *Escherichia coli* bloom sequence
alone was 17.5% of reads and present in 8,617 of 9,313 samples; the ten lower-ranked candidates would
have added 0.34%. The per-sample bloom share was highly skewed (median 3.5%, p75 44%, p90 71%; 2,002
samples > 50%), and 186 samples (median 93% bloom reads) fell below 1,250 non-bloom reads [16, 17].
After bloom removal the cohort had 160.7 M reads, 431,500 ASVs, median 11,932 reads/sample [17].
Of these ASVs 424,364 (98.3%; 99.98% of reads) were Greengenes2 2024.09 tips; the 7,136 lost were
almost all (7,089) single-sample ASVs. Genus was resolved for 97.5% of reads and species for 91.0%.
Dominant phyla: Bacillota_A 44.5%, Bacteroidota 40.2%, Pseudomonadota 4.9%, Bacillota_I 3.5%,
Verrucomicrobiota 2.2%; dominant genera: *Phocaeicola_A* 12.8%, *Bacteroides_H* 11.7%,
*Faecalibacterium* 7.7%, *Prevotella* 7.3%, *Agathobacter* 3.0%, *Alistipes_A* 2.8%, *Blautia_A* 2.7%,
*Akkermansia* 2.2% (GTDB-220 names with Greengenes2 suffixes) [18]. Rarefaction to 1,250 reads retained
all 9,127 samples (minimum depth 1,256) and 118,892 ASVs; 305,472 ASVs (72%), almost all single-sample,
received no reads in the subsample [19].

### Diversity

At 1,250 reads the 9,127 samples had a median of 129 observed ASVs (10th-90th percentile 79-186; range 4-304),
Shannon index 5.20 (3.80-6.07), Pielou evenness 0.74 (0.60-0.82) and Faith's PD 5,706 (3,961-7,636; Greengenes2
branch-length units). Principal coordinates captured 28.5%, 9.8% and 4.8% of weighted UniFrac variance on the
first three axes, against 6.6/2.9/2.6% for unweighted UniFrac, 5.4/3.8/3.3% for Bray-Curtis and 3.2/2.2/1.3%
for Jaccard - the abundance-weighted phylogenetic metric is dominated by a single gradient, the presence/absence
metrics are diffuse, as expected for a cohort of this size [20].

Technical covariates explained a small but highly significant share of community variation (PERMANOVA, 9,124
samples, 999 permutations, all p = 0.001): whole-model R2 4.7% for weighted UniFrac, 2.8% unweighted UniFrac,
1.6% Bray-Curtis and 1.3% Jaccard. Collection year (15 levels, 2012-2026) was the largest term (marginal R2 3.4%,
1.8%, 1.0% and 0.8% respectively), the residual bloom share the second (0.9%, 0.5%, 0.4%, 0.2%) and log10 depth
the smallest (<= 0.16%). These three terms are carried as covariates in every downstream model, with collection
year binned (2012-2013 ... 2022+) because the years 2023-2026 contain only 4, 2, 6 and 30 samples [22].

### Genus-level composition (unrarefied)

Collapsing conserved all 160,678,693 reads and yielded 3,002 level-6 lineages, 2,309 of them named genera
holding 97.5% of reads (per-sample median 98.4%, 10th percentile 94.8%, minimum 32.5%). 251 genera were present
in at least 10% of samples and 79 in at least half; 657 lineages occurred in a single sample. Samples contained
a median of 107 named genera (IQR 85-131, range 12-335). By mean relative abundance the leading genera were
*Phocaeicola_A* 13.2% (98.6% of samples), *Bacteroides_H* 12.1% (99.5%), *Faecalibacterium* 7.4% (98.7%),
*Prevotella* 6.2% (80.0% of samples; median 0.17%, i.e. a bimodal, carrier-type distribution), *Alistipes_A*
2.9%, *Agathobacter* 2.8%, *Blautia_A* 2.6%, *Parabacteroides_B* 2.3%, *Akkermansia* 2.3% (75.5% of samples,
median 0.21%) and *Gemmiger_A* 2.0%. The largest unclassified-at-genus lineages were Lachnospiraceae (0.58% of
reads, 96.3% of samples) and the Clostridia order TANB77 family CAG-508 (0.52%, 55.0%) [21].

---

### Microbiotypes (steps 23 and 25)

The Dirichlet-multinomial mixture on 276 level-6 lineages with prevalence >= 10% (251 named genera and 25 lineages unresolved below family) plus a pooled remainder gave a Laplace score that fell
monotonically from K = 1 (5,971,175) to K = 10 (5,764,870) without an elbow, so the unsupervised optimum lies at or beyond
the top of the range, as anticipated for 9,127 samples. The ten components (495-1,276 samples each) have recognisable
compositions: two *Phocaeicola_A*-*Bacteroides_H* dominated types (MT1, MT3; 21.7% and 26.8% *Phocaeicola_A*), a *Prevotella*
type (MT8; 21.6% *Prevotella*, depleted in *Bacteroides_H* and *Phocaeicola_A*), an unusual type with *Bifidobacterium*,
*Escherichia* and *Pseudomonas_E* and a large share of rare genera (MT9), and Oscillospirales-rich types with low
*Prevotella* (MT2, MT6: *Faecousia*, *Vescimonas*, *Limivicinus*, *Hominicoprocola*) [23]. PAM cross-checks, prediction
strength and bootstrap stability at K = 10 are still being computed.

Projecting the ultra-processed-food share onto these components (1,508 respondents with % energy; quartile cut-points
12.6/21.2/30.7%) showed only weak structure: the association between the UPF extremes (Q1 vs Q4) and component membership
had Cramer's V <= 0.24 on the selection half and 0.12-0.16 on the validation half for K >= 4, with no K reaching
significance in validation (all p >= 0.15). The pre-registered rule therefore selected K* = 10 (its maximum - the signature
of a criterion without a clear optimum), and the merge map assigned a single component to the "UPF-low" group (MT2, odds of
Q4 versus Q1 0.66, 95% CI 0.44-0.97; 1,252 samples) and none to "UPF-high" (largest odds ratio 1.44, CI 0.91-2.29); the
remaining 7,875 samples are "neutral". In the validation half the final grouping did not separate Q1 from Q4 (p = 0.16).
HEI-2010 quartiles differed modestly across the grouping (p = 0.047, V = 0.07; 21.8% of the top HEI quartile in the UPF-low
type versus 15-16% of the other quartiles) [25]. The conclusion is that in this cohort the share of energy from
ultra-processed food does not define discrete community types; the microbiotype labels are kept on record, and the diet
analyses that follow treat UPF as a continuous covariate across components and enterosignatures rather than as the
basis of a typology.

### McCulloch-style ordination and Phenograph clusters (step 26)

On the same feature set (log2 of ppm + 1), Phenograph (k = 30) partitioned the cohort into 11 clusters - nine of 407-2,143
samples and two of 23 and 26 (modularity 0.61). Agreement with the ten DMM components was modest (adjusted Rand index 0.22):
the graph clustering and the mixture model cut the same continuum differently, which is the expected behaviour for a
cohort without sharply separated types. Agreement with the two-group UPF-derived labelling was 0.035. In a PERMANOVA on
Bray-Curtis distances of log2 ppm (999 permutations, marginal terms) the UPF-low/neutral grouping explained 3.1% of
variation, collection-year bin 2.4%, log depth 1.8% and bloom share 0.9% (all p = 0.001). The UPF-low type (MT2) is a
high-richness Oscillospirales-dominated community: of 334 genus-type pairs with q < 0.01 and |log2FC| >= 1, 165 genera were
enriched in it (largest fold changes in *PeH17*, *SFMI01*, *RUG13077*, *Avispirillum*, *SFLA01*, *CAG-273*, *Angelakisella*)
and only *Ruminococcus_B* and *Otoolea* depleted [26]. The tUMAP coordinates, the saved uwot model and the ppm table are
the basis for placing the patient cohorts on the same map.

### Is there a low-K solution? (step 27)

Drawn on the t-UMAP, the cohort is a single continuous cloud (with a handful of outlying samples) and the DMM components at
every K from 2 to 10 are contiguous regions of it rather than separate islands; the partitions reshuffle as K grows (adjusted
Rand index between consecutive K 0.49-0.76) instead of nesting. UPF % energy differs across components at K = 2-5
(Kruskal-Wallis p = 0.0004-0.012) but only slightly: component medians range 19.7-23.9% against a cohort median of 21.2%,
and at K = 4 the most UPF-rich component (3) holds 26.9% of the top-quartile respondents where 21.0% would be expected
from its size, with 31.9% of its own respondents in that quartile against 25% overall (Cramer's V for Q1 vs Q4 0.06-0.14
at every K). Measuring UPF by weight instead of energy (1,630 respondents; median 5.2% of
all food and drink, 11.9% without beverages) does not change this: at K = 4 the component medians are 4.7-5.7% by weight
(p = 0.001; V = 0.13) and 10.8-13.3% without beverages (p = 0.0008; V = 0.14), with the same component (3) the most
ultra-processed on every definition and holding 27.3% (by weight) and 28.6% (without beverages) of the top-quartile
respondents against 21.7% expected from its size; the weight
quartiles are as evenly spread over the map as the energy quartiles. HEI-2010 differs more consistently across components (p <= 1e-4 at every K;
medians 72.2-75.5), in keeping with diet quality tracking the Bacteroides-Prevotella-Oscillospirales gradient more than the
ultra-processed share does. UPF quartiles and the continuous UPF share are spread evenly over the map [27]. Taken with step
25, the AGP data support community *gradients* that correlate weakly with diet, not diet-defined community *types*; the
coarse K = 2-4 partitions are useful descriptive strata (and transfer to the patient cohorts through the saved fits), while
diet is modelled as a continuous covariate.

### What the components eat (step 28)

At K = 4 the components' median UPF shares were 19.7, 21.3, 23.9 and 21.2% of energy (Kruskal-Wallis p = 0.0004); by weight
4.7, 5.3, 5.7 and 5.4% of all food and drink (p = 0.001) and 10.8, 11.9, 13.3 and 11.2% of food weight without beverages
(p = 0.0008) - the same ordering on all three definitions, with component 3 the most ultra-processed. Median HEI-2010 totals
were 74.9, 72.4, 72.9 and 75.1 (p = 1e-4). The HEI difference is carried by a few components of the index:
total fruit (mean 80% of the maximum score in component 1 versus 71-77% in the others; p = 0.0003), whole fruit (90 vs
83-90%; p = 2e-5), whole grains (43-52%; p = 0.007), seafood and plant proteins (86-92%; p = 0.008), refined grains
(92-96%; p = 9e-5), sodium (25-32%; p = 0.02) and total vegetables (92-95%; p = 0.006, a difference of three points on a
near-saturated score); greens and beans, total protein, the fatty-acid ratio and empty calories do not differ (p >= 0.06). The same pattern holds at K = 2, 3 and 10 (component 3 at K = 10, the
*Phocaeicola*-dominated type with the lowest sodium and fruit scores, has the lowest HEI median, 71.0; component 4, 76.4).
In short, the community gradient is accompanied by a fruit / whole-grain / sodium gradient of a few points of HEI and a
2-4 point gradient of UPF share - real, reproducible across K, but small [28].

## Notes for the manuscript
**Relation to the earlier AGP-UPMC-bridge microbiotype map (Sept-Nov 2026).** That project embedded 25,572 AGP samples
(all stool, Greengenes 13_8, a 68-genus vocabulary) with openTSNE and Leiden, and its own notes record silhouettes of
0.02-0.06 - i.e. no discrete clusters - and refuse a per-sample microbiotype label. Its UPF findings were in the UPMC
advanced patients, not in AGP: (i) a UPF-quartile trend in anti-PD-1 response (OR 0.64 per quartile step, p = 0.007; Q1 vs Q4
OR 3.75; NOVA-4 share by weight), which involves no microbiome data, and (ii) a PERMANOVA of UPF Q4 vs the rest in the
68-genus map space that was significant in the early cohort at one specimen per patient (64 patients, F = 2.9, p = 0.015),
not in the late cohort (p = 0.67), and only at p = 0.06-0.18 for the all-specimen versions once permutation was restricted
within patient. AGP diet data were never tested there. The present result - a weak, graded association of UPF with the
community gradient (3% of Bray-Curtis variation for a 2-group partition; Cramer's V 0.06-0.18 for the quartile extremes) and
no diet-defined type - is consistent with both the earlier silhouettes and a PERMANOVA F of ~3, and is the AGP counterpart of
test (ii), which step 29 will run in the same form (UPF as a continuous term and as Q4 vs rest).

**Relation to the earlier enterotype analysis (`Enterotypes/.../phylogenetic_composition`, step 20).** That analysis
embedded 14,616 AGP stool samples without recent antibiotics (all ages, repeat samples included; 1,607 Greengenes2
genera, Hellinger, 50 PCs, t-SNE, Phenograph, 18 clusters) and tested, among 1,435 Q1+Q4 respondents (UPF % energy,
quartiles within protocol V4/V5), each cluster for Q4 enrichment: global chi-square 61.1 (df 17, p = 7e-7; Cramer's V 0.21),
two clusters surviving BH and CMH on protocol (cluster 2: 58.1% Q4, OR 1.88; cluster 5: 32.3% Q4, OR 0.53; baseline 45%),
with protocol strongly associated with cluster (chi-square 189). Our run-1 result differs from it in power, not in kind:
the FFQ link of step 8 reached only the V4 instrument (1,630 respondents; Q1+Q4 = 756), the test was run on DMM
components rather than on the Phenograph clusters, and the type-defining rule (OR >= 1.5 in both halves) was stricter
than the per-cluster Fisher/CMH. With the same V (0.14-0.18 at K = 10) at n = 756 the chi-square is 15-25 (p 0.01-0.1)
instead of 61. Run 2 removes the first difference (2,576 respondents in the primary cohort; 4,278 in `noabx`) and step 29
runs the earlier test itself on every clustering, so the two analyses become directly comparable; the `noabx-all` branch
reproduces the earlier sample set.

- Comparability: cohort rules, bloom filter, 1,250-read depth and one-sample-per-participant follow
  McDonald et al. 2018; taxonomy/phylogeny are Greengenes2 2024.09 instead of Greengenes 13_8.
- Limitations to state: self-selected, health-aware cohort (low UPF intake); FFQ bundles force one
  NOVA call per food group (sensitivity variants reported); room-temperature shipping (bloom % kept as
  covariate); no quantitative cell counts; rarefaction to 1,250 reads limits richness resolution
  (sensitivity depth planned).

## References

(Volume/page details for the Greengenes2, Juul 2022, Martinez Steele 2023, Holmes 2012, Ding 2014, Arumugam 2011, Guenther 2013, Levine 2015 and Ma 2022 entries were written from memory and must be checked against the publisher records before submission; the AGP, Amir 2017, NHANES-2016 and McCulloch 2022 entries were verified against the papers on 2026-12-09/11.)


- McDonald D, et al. American Gut: an open platform for citizen science microbiome research. mSystems 2018;3(3):e00031-18.
- Amir A, et al. Correcting for microbial blooms in fecal samples during room-temperature shipping. mSystems 2017;2(2):e00199-16.
- Amir A, et al. Deblur rapidly resolves single-nucleotide community sequence patterns. mSystems 2017;2:e00191-16.
- McDonald D, et al. Greengenes2 unifies microbial data in a single reference tree. Nat Biotechnol 2024.
- Monteiro CA, et al. Ultra-processed foods: what they are and how to identify them. Public Health Nutr 2019;22:936-941.
- Martinez Steele E, et al. Ultra-processed foods and added sugars in the US diet. BMJ Open 2016;6:e009892.
- Juul F, et al. Ultra-processed food consumption among US adults from 2001 to 2018. Am J Clin Nutr 2022;115:211-221.
- Martinez Steele E, et al. Identifying and estimating ultraprocessed food intake in the US NHANES according to the Nova classification. J Nutr 2023;153:225-241.
- Bolyen E, et al. Reproducible, interactive, scalable and extensible microbiome data science using QIIME 2. Nat Biotechnol 2019;37:852-857.
- Holmes I, Harris K, Quince C. Dirichlet multinomial mixtures: generative models for microbial metagenomics. PLoS ONE 2012;7:e30126.
- Ding T, Schloss PD. Dynamics and associations of microbial community types across the human body. Nature 2014;509:357-360.
- Arumugam M, et al. Enterotypes of the human gut microbiome. Nature 2011;473:174-180.
- McCulloch JA, et al. Intestinal microbiota signatures of clinical response and immune-related adverse events in melanoma patients treated with anti-PD-1. Nat Med 2022;28:545-556.
- Guenther PM, et al. Update of the Healthy Eating Index: HEI-2010. J Acad Nutr Diet 2013;113:569-580.
- Levine JH, et al. Data-driven phenotypic dissection of AML reveals progenitor-like cells that correlate with prognosis (PhenoGraph). Cell 2015;162:184-197.
- Ma S, et al. Population structure discovery in meta-analyzed microbial communities and inflammatory bowel disease using MMUPHin. Genome Biol 2022;23:208.
