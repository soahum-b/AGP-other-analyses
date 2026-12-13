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

**Run 2 [8.2, 14.2, 17, 24.2].** With the FFQ link completed through the Nov2022 export, 2,576 of the 9,127 participants (28.2%) have a VioScreen questionnaire: 1,583 on the V4 instrument, 687 on V5 and 185 on mexico-V5 with a UPF % energy value (2,455 in all), plus 121 whose questionnaire has an HEI score but no Nov2022 intake table (protocol unknown). The flow is otherwise unchanged (9,721 -> 9,313 -> 9,127; 27 participants are now represented by their FFQ-linked sample).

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

**Run 2 [14.2, 24.2, 25, 27].** Among the 2,455 respondents with energy data from any protocol, ultra-processed food supplied a median 24.8% of energy (6.7% of the weight of all food and drink, 14.3% of food weight without beverages). The share depends on the instrument - medians 21.3% (V4), 33.5% (V5) and 30.9% (mexico-V5) among the 2,497 scored respondents of the 9,313-participant table (1,625 / 687 / 185) - so quartiles are cut within protocol (cut-points V4 12.8/21.3/30.7, V5 23.1/33.5/42.5, mexico-V5 23.3/30.9/38.9 % energy). HEI-2010 totals were available for all 2,576 respondents: median 73.7 (IQR 66.0-79.7; 10th-90th percentile 57.5-84.1; range 20.0-96.3), 74.0 on V4, 74.4 on V5 and 66.5 on mexico-V5; 2,454 scores come from the Nov2022 table and 122 from the 2019 scores only, and for the 1,506 respondents in both sources the totals differ by a median 0.32 points (maximum 6.1; Spearman rho 0.9975). HEI total and UPF % energy were weakly anticorrelated (rho = -0.113, n = 2,455).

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

The Dirichlet-multinomial mixture on 276 level-6 lineages with prevalence >= 10% (plus a pooled remainder) gave a
Laplace score that fell monotonically from K = 1 (5,969,745) to K = 10 (5,763,488) without an elbow, so the unsupervised
optimum lies at or beyond the top of the range, as anticipated for 9,127 samples. The ten components hold 1,265 / 1,263 /
1,168 / 1,098 / 916 / 823 / 792 / 703 / 604 / 495 samples; 534 samples (5.9%) are intermediate (maximum posterior < 0.8).
The fit is stable - 50 bootstrap refits on 80% subsamples agree with the full fit at a median adjusted Rand index of 0.872
(IQR 0.829-0.907, minimum 0.647) - but the partition is not one of separated clusters: PAM on the same samples reaches a
silhouette of only 0.137 at K = 2 falling to 0.067 at K = 10 (Bray-Curtis), prediction strength falls from 0.50 (K = 2)
to 0.19 (K = 8), and PAM at K = 10 agrees with the DMM assignment at ARI 0.17 (Bray-Curtis) / 0.19 (Jensen-Shannon).
The components have recognisable compositions: two *Phocaeicola_A*-*Bacteroides_H* types (MT1 and MT3, 21.7% and 26.8%
*Phocaeicola_A*), a *Faecalibacterium*-*Agathobacter* type (MT4, 13.3% and 6.4%), two *Prevotella* types (MT8 21.5%,
MT10 51.1% *Prevotella*), Oscillospirales-rich types low in *Bacteroides* (MT2, MT6: *PeH17*, *Limivicinus*, *Faecousia*,
*Dysosmobacter*, *Hominicoprocola*, *Vescimonas*), and a type carrying oral and aerobic genera (MT9: *Streptococcus*,
*Veillonella_A*, *Rothia*, *Enterococcus_H*, *Haemophilus_D*). Two components track technical strata and are read with
that in mind: MT5 holds 19.8% of the high-bloom tertile against 3.7% of the low tertile (MT4 the reverse, 5.6% vs 17.1%),
MT9 10.6% vs 3.6%, and MT3 takes 26.1% of the 2020 samples and 16.9% of the 2021 samples against 8.5-13.3% of every earlier or later year bin [23].

Projecting the ultra-processed-food share onto these components (2,455 respondents with % energy; quartiles cut within
FFQ protocol - V4 12.8/21.3/30.7, V5 23.1/33.5/42.5, mexico-V5 23.3/30.9/38.9 % energy) showed structure on the selection
half (Cramer's V for Q1 vs Q4 0.133 at K = 2 rising to 0.218 at K = 10; chi-square p < 0.05 at K = 2-6, 9 and 10) that
did not reproduce on the held-out half (V 0.028-0.120, p 0.17-0.79 at every K). The pre-registered rule therefore selected
K* = 10 (its maximum) and the merge map assigned no component to either diet group: the extreme components were MT3 (odds
of Q4 versus Q1 1.49, 95% CI 1.07-2.06) and MT2 (0.67, 0.48-0.93), both short of the 1.5-fold threshold, so all 9,127
samples are "neutral" in this cohort [25]. HEI-2010 total and UPF % energy were weakly anticorrelated (Spearman rho =
-0.113, n = 2,455) [24.2]. The half-split design halves an already small contrast set (about 615 respondents per half); the
per-cluster test of step 29 below, run on all 1,229 Q1 + Q4 respondents, is the more sensitive reading of the same data.

### McCulloch-style ordination and Phenograph clusters (step 26)

On the same feature set (log2 of ppm + 1), Phenograph (k = 30) partitioned the cohort into 11 clusters - nine of 308-2,091
samples and two of 175 and 26 (modularity 0.608). Agreement with the ten DMM components was modest (adjusted Rand index
0.204): the graph clustering and the mixture model cut the same continuum differently, the expected behaviour for a cohort
without sharply separated types. Because the UPF-derived grouping has a single level in this cohort, the PERMANOVA on
Bray-Curtis distances of log2 ppm (999 permutations, marginal terms, n = 9,124 with a known collection year) used the ten
DMM components as the grouping: they explained 18.3% of variation, collection-year bin 1.9%, log depth 1.3% and bloom share
0.6% (all p = 0.001). Of 1,326 genus-component pairs with q < 0.01 and |log2FC| >= 1, the Oscillospirales type MT2 had 167
genera enriched and 2 depleted (largest fold changes *PeH17* +7.3, *SFMI01* +6.6, *RUG13077* +6.1, *Avispirillum* +6.1,
*SFLA01* +5.9, *CAG-273* +5.8, *Angelakisella* +5.7; depleted *Ruminococcus_B* and *Otoolea*), while its mirror image MT3 had
10 enriched (*Ruminococcus_B* +3.1, *Phocaeicola_A* +2.1, *Bacteroides_H* +1.4) and 150 depleted (*SFMI01* -7.1,
*Limivicinus* -6.5, *CAG-273* -6.1, *Coprococcus_A* -5.9, *Faecousia* -5.9, *Hominicoprocola* -5.9); MT9 had 197 genera
depleted and only six enriched (*Stenotrophomonas_A*, *Acinetobacter*, *Pseudomonas_E*, *Ruminococcus_B*, *Enterococcus_H*,
*Escherichia*) [26]. The t-UMAP coordinates, the saved uwot model and the ppm table are the basis for placing the patient
cohorts on the same map.

### Is there a low-K solution? (step 27)

Drawn on the t-UMAP, the cohort is a single continuous cloud with two lobes and a handful of outlying samples; the DMM
components at every K from 2 to 10 are contiguous regions of it, and the partitions reshuffle as K grows (adjusted Rand
index between consecutive K 0.50-0.74) rather than nesting. UPF % energy differs across components at every K
(Kruskal-Wallis p = 1.5e-7 at K = 2, 5.6e-7 at K = 4, 3.5e-8 at K = 10; 2,455 respondents, cohort median 24.8%), as do UPF
by weight (median 6.7% of all food and drink, 14.3% without beverages; p <= 1.3e-4 at every K) and HEI-2010 (p <= 0.0057;
2,576 respondents). The effect is a shift of a few points: at K = 2 the two halves of the map have median UPF shares of
26.9% (MT1, 4,600 samples) and 23.5% (MT2, 4,527) and median HEI 73.0 and 74.4; at K = 10 the range runs from 22.1% (MT2)
to 28.9% (MT3). Cramer's V for Q1-vs-Q4 membership is 0.07-0.15 on % energy, 0.08-0.13 on % weight and 0.09-0.16 on %
weight without beverages, rising with K [27]. The AGP data therefore support community *gradients* that correlate with diet,
not diet-defined community *types*; the coarse partitions are useful descriptive strata (and transfer to the patient
cohorts through the saved fits), while diet is also modelled as a continuous covariate.

### What the components eat (step 28)

At K = 4 the components' median UPF shares were 23.2, 26.2, 27.5 and 25.4% of energy (Kruskal-Wallis p = 5.6e-7); by
weight 5.9, 7.2, 7.1 and 7.1% of all food and drink (p = 1.2e-5) and 12.9, 15.0, 15.6 and 14.5% of food weight without
beverages (p = 1.1e-5) - the same ordering on all three definitions, with component 3 (the *Phocaeicola_A*-dominated type)
the most ultra-processed. Median HEI-2010 totals were 74.5, 73.3, 72.8 and 74.1 (p = 0.0048). The HEI difference is carried
by the fruit and vegetable components: total fruit scored a mean 80.6% of its maximum in component 1 and 79.4% in component
4 against 75.0% and 72.9% in components 2 and 3, whole fruit 90.4 / 91.1 vs 86.9 / 83.9%, total vegetables 94.9 / 94.2 vs
91.9 / 91.7%, greens and beans 88.9 / 86.8 vs 85.3 / 85.5%, seafood and plant proteins 90.6 / 91.6 vs 90.0 / 86.8%, and sodium
(a moderation component, higher when intake is lower) 30.6 / 30.6 vs 28.5 / 27.3%; whole grains (47.8-50.9%) did not
separate the components. At K = 10 the *Phocaeicola_A* type MT3 has the highest UPF median (28.9%) and the lowest HEI
(71.4), the Oscillospirales type MT2 the lowest UPF (22.1%) and among the highest HEI (74.6; maximum MT4, 75.7) [28].

### Per-cluster enrichment for the diet extremes (step 29)

The analysis that produced the earlier enterotype result - each cluster tested for over- or under-representation of the
top versus bottom UPF quartile - was run on every clustering (DMM K = 2..10 and Phenograph) with quartiles cut within FFQ
protocol, Benjamini-Hochberg across the clusters of a solution and a Cochran-Mantel-Haenszel test stratified on protocol
(and separately on collection-year bin) as the survival rule. On UPF % energy (1,229 Q1 + Q4 respondents; baseline Q4 share
49.8%) the global chi-square was significant at K = 2 (p = 0.001, V = 0.094), 3 (0.046), 4 (0.0012, V = 0.114), 5 (0.022),
6 (0.040), 10 (0.002, V = 0.146) and for Phenograph (0.0011, V = 0.154) but not at K = 7-9 (p 0.11-0.13). Clusters surviving
both corrections: at K = 2 the right lobe of the map MT1 (n = 604; 54.6% Q4 / 45.4% Q1; OR 1.46, 1.17-1.83) and the left
lobe MT2 (45.1% Q4; OR 0.68, 0.55-0.85); at K = 4 only the depleted MT1 (42.4% Q4; OR 0.64, 0.50-0.81); at K = 10 the
Oscillospirales type MT2 (39.8% Q4 / 60.2% Q1; OR 0.63, 0.45-0.88) and the *Phocaeicola_A* type MT3 (59.6% Q4; OR 1.59,
1.14-2.21); no Phenograph cluster survived BH (PG6 59% Q4, q = 0.059; PG9 36% Q4, q = 0.059). Measuring UPF by food weight
without beverages strengthened the same clusters - K = 10 MT3 64.1% Q4 (OR 1.99, 1.44-2.76), Phenograph PG6 64.6% Q4
(OR 2.04, 1.48-2.82), K = 4 MT3 58.0% (OR 1.52) and MT1 43.0% (OR 0.66) - and HEI-2010 gave the mirror image on the same
clusters (K = 2: MT1 OR 0.64, MT2 1.56; K = 10: MT3 0.62, MT4 1.79, MT6 0.59; Phenograph PG6 0.52, PG8 0.58, PG1 1.51,
PG3 1.55; V 0.11-0.20). Breslow-Day tests gave no evidence that the odds ratios differ between protocols (p >= 0.12 for every
surviving cluster), although protocol and cluster are strongly associated (chi-square p 4e-7 to 7e-44), which is why the
stratified test is the one reported. In the primary cohort, then, a UPF-rich *Phocaeicola_A*-*Bacteroides* type and a
UPF-poor Oscillospirales type are detectable at K = 2, 4 and 10 with odds ratios of about 1.5 and 0.65, weaker than the
1.88 / 0.53 of the earlier 14,616-sample analysis, which the sensitivity cohorts below address [29].

### Sensitivity cohorts (branches `sensitivity/noabx` and `sensitivity/noabx-all`)

The primary cohort applies the AGP "healthy subset" rule (BMI 18.5-30, no IBD, no diabetes, no antibiotics in the past
year; blank answers fail) and then one sample per adult participant. The earlier enterotype analysis that motivated this project used a broader rule - every stool sample
with no antibiotics in the past year - and found two diet-shifted clusters among 18 (OR 1.88 and 0.53). Two branches run the
identical scripts on that broader definition: `noabx` (one sample per participant, adults 18-100; **12,238 samples**; 3,340
UPF-scored respondents) and `noabx-all` (every sample and every age, the set of the earlier analysis; **15,478 samples**
from 13,470 participants; 3,644 UPF-scored). Results are reported per branch and never pooled with the primary cohort.

#### `noabx` (12,238 samples)

The DMM again chose K = 10 by Laplace (272 lineages with prevalence >= 10%; component sizes 1,690 / 1,636 / 1,629 / 1,487 /
1,210 / 1,065 / 1,065 / 883 / 883 / 690; 756 intermediate, 6.2%), with higher bootstrap stability than the primary cohort
(median ARI 0.916, IQR 0.895-0.931) and the same low agreement with PAM (ARI 0.167 Bray-Curtis, 0.178 Jensen-Shannon)
[23]. With 3,340 respondents (within-protocol cut-points V4 13.1/21.7/31.4, V5 23.6/33.7/43.5, mexico-V5 23.8/31.8/39.0
% energy) the diet-aligned selection now reproduces on the held-out half at every K >= 2 (validation-half p = 9e-6 at K = 2,
2.5e-6 at K = 4, 0.0011 at K = 10; V 0.15-0.19). K* = 10 (selection-half V 0.200) and the merge map assigns MT2 to
"UPF-high" (odds of Q4 vs Q1 1.67, 95% CI 1.27-2.18; 1,636 samples) and MT3 to "UPF-low" (0.53, 0.40-0.71; 1,629 samples),
leaving 8,973 samples neutral; the final grouping separates Q1 from Q4 on the validation half (p = 2.1e-5) and HEI-2010
quartiles, which played no part in the selection, differ across it (p = 2.4e-4, V = 0.062) [25]. Phenograph (k = 30) found
10 clusters (modularity 0.620; ARI vs DMM 0.244); in the PERMANOVA the three-level UPF grouping explained 6.2% of
Bray-Curtis variation, year bin 2.4%, log depth 1.7% and bloom share 0.9% (all p = 0.001; n = 12,232). The UPF-low type is
the high-richness Oscillospirales community (167 genera enriched, 3 depleted: *PeH17* +7.4, *SFMI01* +6.9, *RUG13077* +6.2,
*Avispirillum* +6.1, *CAG-273* +6.1; depleted *Ruminococcus_B*, *Otoolea*, *Eggerthella*) and the UPF-high type its mirror
image (10 enriched - *Ruminococcus_B* +3.0, *Phocaeicola_A* +2.1, *Enterocloster* +1.6, *Bacteroides_H* +1.4,
*Blautia_A* +1.3 - and 140 depleted) [26]. Across K the UPF gradient is stronger than in the primary cohort (Kruskal-Wallis
p = 1.5e-11 at K = 2, 5.8e-18 at K = 10; V for Q1 vs Q4 0.12-0.18): at K = 2 the two lobes have median UPF 27.9% (n 6,136)
and 24.0% (6,102) of energy and HEI 71.6 and 73.5; at K = 10 the UPF-high type MT2 has median 31.4% of energy (9.1% of food
weight, 18.9% without beverages; HEI 71.2) against 21.2% (5.4%, 12.2%; HEI 74.1) in the UPF-low type MT3 [27, 28].

The per-cluster test (1,672 Q1 + Q4 respondents) is significant at every clustering (global p = 6.3e-7 at K = 2, 2.9e-8 at
K = 4, 7.5e-9 at K = 10, V = 0.183; Phenograph p = 1.9e-4) and at least two clusters survive BH and the protocol-stratified
CMH at every K: at K = 2 MT1 (n = 812; 55.9% Q4 / 44.1% Q1; OR 1.64, 1.35-1.99) and MT2 (43.6% Q4; OR 0.61, 0.50-0.74); at
K = 4 MT1 (40.3% Q4; OR 0.55, 0.45-0.67), MT2 (57.3%; OR 1.57, 1.27-1.93) and MT3 (55.3%; OR 1.32, 1.02-1.70); at K = 10
MT2 (62.3% Q4 / 37.7% Q1; OR 1.84, 1.40-2.42) and MT3 (34.2% / 65.8%; OR 0.48, 0.36-0.65); Phenograph PG6 (58.1% Q4;
OR 1.55, 1.23-1.96) and PG5 (41.5%; OR 0.65, 0.52-0.81). HEI-2010 picks the same clusters in the opposite direction (K = 2:
MT1 OR 0.57, MT2 1.75; K = 10: MT2 0.60, MT3 1.71; Phenograph PG6 0.57, PG4 1.59, PG5 1.42, PG7 0.45). Protocol and
collection year are strongly associated with cluster membership (chi-square p ~ 1e-30 and 1e-16), but the associations hold
within strata (CMH odds ratios within 0.03 of the crude ones; Breslow-Day p >= 0.047 for every surviving UPF % energy cluster) [29]. The odds ratios of the earlier
analysis (1.88 and 0.53 at 18 Phenograph clusters) are thus recovered at K = 10 (1.84 and 0.48) on a cohort defined the same
way, with the diet quartiles cut within instrument and the test stratified on it.

#### `noabx-all` (15,478 samples)

This branch keeps every no-antibiotic stool sample (repeat samples and all ages; 15,478 samples from 13,470 participants),
the sample set of the earlier enterotype analysis. The DMM chose K = 10 (268 lineages; sizes 2,224 / 2,132 / 2,059 / 1,745 /
1,515 / 1,390 / 1,300 / 1,123 / 1,126 / 864; 946 intermediate, 6.1%; bootstrap ARI median 0.941, IQR 0.917-0.950; PAM
ARI 0.19 / 0.20) [23]. With 3,570 UPF-scored respondents (cut-points V4 13.2/21.8/31.5, V5 23.2/33.9/43.8, mexico-V5
23.7/31.5/38.9 % energy) the diet-aligned selection reproduces on the held-out half at every K (p = 2.8e-4 at K = 2,
1.6e-5 at K = 10; validation V 0.11-0.21) and the 90%-of-best rule stops at K* = 8 (selection-half V 0.178 against a best
of 0.192 at K = 10): MT1 is "UPF-high" (odds of Q4 vs Q1 1.51, 95% CI 1.19-1.92; 2,739 samples) and MT3 "UPF-low" (0.56,
0.43-0.72; 2,523 samples), 10,216 samples neutral; the grouping separates Q1 from Q4 on the validation half (p = 1.4e-4) and
HEI quartiles differ across it (p = 0.030, V = 0.044) [25]. Phenograph splits this larger set into 19 clusters (modularity
0.671; five of 1,596-3,994 samples, the rest 538 or fewer; ARI vs DMM 0.213); the three-level grouping explains 7.1% of Bray-Curtis
variation (year bin 2.1%, log depth 1.7%, bloom 0.9%; all p = 0.001; n = 15,460), and the UPF-low type is again the
Oscillospirales community (161 genera enriched - *PeH17* +7.1, *SFLA01* +6.2, *RUG13077* +6.1, *Angelakisella* +6.0,
*SFMI01* +5.9, *Avispirillum* +5.8 - and 2 depleted, *Ruminococcus_B* and *Bifidobacterium*) with the UPF-high type its
mirror image (21 enriched - *Ruminococcus_B* +3.8, *Otoolea* +2.2, *Phocaeicola_A* +2.0, *Enterocloster* +1.9,
*Lawsonibacter* +1.9 - and 124 depleted) [26]. UPF % energy differs across components at every K (Kruskal-Wallis p =
8.6e-14 at K = 2, 1.3e-21 at K = 10; cohort median 25.9%; V for Q1 vs Q4 0.13-0.19): at K = 2 the two halves have median
UPF 24.0% (n 8,487) and 28.6% (6,991); at K = 10 the UPF-high component MT3 has median 32.0% of energy (9.5% of food weight,
19.1% without beverages; HEI 71.4) [27, 28].

The per-cluster test (1,791 Q1 + Q4 respondents; baseline Q4 share 49.9%) is significant at every clustering (global p =
1.2e-7 at K = 2, 6.9e-8 at K = 4, 2.7e-10 at K = 10, V = 0.188; Phenograph p = 1.0e-6, V = 0.171) with two or three surviving
clusters at every K: K = 2 MT2 (n = 792; 56.9% Q4 / 43.1% Q1; OR 1.67, 1.38-2.01) and MT1 (44.2% Q4; OR 0.60, 0.50-0.72);
K = 4 MT1 (41.2% Q4; OR 0.57, 0.47-0.69), MT2 (57.1%; 1.53, 1.25-1.87) and MT3 (55.4%; 1.31, 1.03-1.67); K = 8 (the step-25
K*) MT1 (60.1% Q4; OR 1.66, 1.31-2.12), MT3 (35.6%; 0.50, 0.38-0.65) and MT6 (59.1%; 1.51, 1.10-2.07); K = 10 MT3
(65.2% Q4 / 34.8% Q1; OR 2.10, 1.60-2.75) and MT2 (33.9% / 66.1%; OR 0.47, 0.35-0.62); Phenograph PG5 (58.0% Q4; OR 1.56,
1.26-1.93) and PG4 (35.4%; OR 0.49, 0.38-0.64). UPF by food weight without beverages gives the same clusters with larger
effects (K = 10 MT3 66.4% Q4, OR 2.27, 1.73-2.96; MT2 OR 0.51; PG5 1.69, PG4 0.58), and HEI-2010 the mirror image (K = 2
MT1 OR 1.76 / MT2 0.57; K = 10 MT3 0.56 / MT2 1.62 / MT9 1.89 / MT7 0.57; Phenograph PG4 1.96, PG3 1.54, PG5 0.56, PG7 0.45;
V 0.14-0.21). Protocol-stratified odds ratios are within 0.04 of the crude ones (Breslow-Day p >= 0.048 for every surviving
UPF % energy cluster) although protocol and year are strongly associated with cluster (chi-square p <= 1.1e-11 and <= 5.1e-8)
[29]. On the sample set of the earlier analysis the two diet-shifted communities are therefore recovered with odds ratios
of 2.10 and 0.47 (earlier: 1.88 and 0.53, 18 Phenograph clusters), and they persist - with the same genera and the same
direction, smaller in size - through the one-per-participant, adults-only and healthy-subset rules.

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
test (ii). Run 2 sharpens it: in the primary cohort the K = 2 split of the map carries a 1.46 / 0.68 odds ratio for the UPF extremes and in the no-antibiotic cohorts the same split carries 1.6 / 0.6 (step 29) - a graded shift of the whole gradient, not a UPF-defined island.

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
reproduces the earlier sample set. Outcome (2026-12-13): on `noabx` the per-cluster test recovers two diet-shifted clusters at every K (K = 10: OR 1.84 and 0.48; the earlier 1.88 and 0.53), on `noabx-all` it recovers them with OR 2.10 and 0.47 at K = 10 (global p 2.7e-10) and a diet-aligned K* = 8 with a UPF-high (OR 1.51) and a UPF-low (0.56) type, and in the healthy primary cohort the same two communities are detectable with odds ratios of about 1.5 and 0.65 - the earlier finding is reproduced and shown to be weaker, not absent, under the stricter cohort rule.

- Comparability: cohort rules, bloom filter, 1,250-read depth and one-sample-per-participant follow
  McDonald et al. 2018; taxonomy/phylogeny are Greengenes2 2024.09 instead of Greengenes 13_8.
- Limitations to state: self-selected, health-aware cohort (low UPF intake); FFQ bundles force one
  NOVA call per food group (sensitivity variants reported); room-temperature shipping (bloom % kept as
  covariate); no quantitative cell counts; rarefaction to 1,250 reads limits richness resolution
  (sensitivity depth planned).

## Appendix - how McCulloch et al. 2022 defined microbiotypes, and how this project does

Built 2026-12-13 from the paper's Methods and Fig. 6 and from this project's step reports; the method references in the last column are from memory and must be verified against CrossRef before submission.

| | McCulloch et al. 2022 (Nat Med 28:545), Fig. 6 / Methods p. 14 | This project (AGP-analysis run 2, steps 1-29; cohort-comparison planned)  | Method references (to verify before submission) |
|---|---|---|---|
| **Question asked of the AGP map** | which clusters hold more responders than non-responders (outcome) | which clusters hold more UPF-Q4 than Q1 respondents (diet); outcome comes later, per melanoma cohort, on the same map | Enterotypes / community types as units: Arumugam 2011 Nature 473:174; Costea 2018 Nat Microbiol 3:8 (continuum vs types); Knights 2014 Cell Host Microbe 16:433 |
| **AGP samples** | ~7,000 stool samples, >= 5,000 reads, read 1 only; no health or one-per-participant rule reported | primary: 9,127 healthy adults, one per participant (BMI 18.5-30, no IBD/diabetes/antibiotics); sensitivity `noabx` 12,238 (antibiotic rule only); `noabx-all` 15,478 (every no-antibiotic stool sample, all ages) | McDonald 2018 mSystems 3:e00031-18 (AGP cohort rules: 1,250 reads, blooms, one sample per participant); Gonzalez 2018 Nat Methods 15:796 (Qiita) |
| **Patient samples in the map** | pooled into the clustering (4 melanoma 16S cohorts + AGP clustered together) | never pooled: cohorts are placed on the saved AGP t-UMAP model and assigned to the saved DMM fit ("transfer a model, never pool features") | model transfer vs pooling: Gibbons 2018 PLoS Comput Biol 14:e1006102 (batch effects in meta-analysis); Ma 2022 Genome Biol 23:208 (MMUPHin) |
| **Sequence processing** | Deblur for bloom correction; unique sequences with > 10 reads as reference; bwa mapping; RDP (mothur) taxonomy of each cluster's most abundant sequence | Qiita Deblur 150-nt ASVs; Amir 2017 bloom ASVs removed (top 10); >= 1,250 non-bloom reads; Greengenes2 2024.09 tips and taxonomy; rarefaction only for alpha/beta | Amir 2017 mSystems 2:e00191-16 (Deblur); Amir 2017 mSystems 2:e00199-16 (bloom correction); McDonald 2024 Nat Biotechnol 42:715 (Greengenes2); Li & Durbin 2009 Bioinformatics 25:1754 (bwa); Wang 2007 AEM 73:5261 (RDP); Schloss 2009 AEM 75:7537 (mothur) |
| **Feature level clustered** | unique sequences (sub-genus) | genus (level 6 of GG2): 276 lineages with prevalence >= 10 % (+ "other") for DMM; log2(ppm + 1) of all genera for t-UMAP / Phenograph | McDonald 2024 Nat Biotechnol 42:715 (GG2 taxonomy, 16S-shotgun namespace); Zhu 2019 Nat Commun 10:5477 (WoL); Zhu 2022 mSystems 7:e01167-21 (Woltka) |
| **Embedding** | t-SNE (display) | uwot t-UMAP (n_neighbors 15, spca init, seed 2138 - the JAMS_BW settings), model saved for projecting cohorts | van der Maaten & Hinton 2008 JMLR 9:2579 (t-SNE); McInnes 2018 arXiv:1802.03426 (UMAP; uwot implements it); Trinchieri lab JAMS_BW (GitHub johnmcculloch/JAMS_BW) for the tumap settings |
| **Clustering algorithm** | PhenoGraph R v0.99.1 (kNN graph + Louvain); k not reported (JAMS default k = 30) | two: Dirichlet-multinomial mixtures (K = 1..10, Laplace, bootstrap ARI) and PhenoGraph k = 30 on the same samples | Levine 2015 Cell 162:184 (PhenoGraph); Blondel 2008 J Stat Mech P10008 (Louvain); Holmes 2012 PLoS ONE 7:e30126 (Dirichlet-multinomial mixtures) |
| **Number of clusters** | 27 "tentative microbiotypes" - an algorithm output, not tuned | varied deliberately, "less to more": DMM K = 2..10; PhenoGraph returns 10-11 | Holmes 2012 PLoS ONE 7:e30126 (Laplace approximation for K); Ding & Schloss 2014 Nature 509:357 (DMM community types in HMP); Koren 2013 PLoS Comput Biol 9:e1002863 (clustering strength depends on method) |
| **Merge into types** | OR of R vs NR per cluster; random-effects model (R `meta` 5.1-1, Poisson SDs) for uniformity; manual merge into 4 superclusters (Favorable 1 OR 2.75, Favorable 2 1.19, Unfavorable 1 0.75, Unfavorable 2 0.70) | OR of UPF Q4 vs Q1 per cluster; rule-based merge (OR >= 1.5 / <= 1/1.5 -> UPF-high / UPF-low / neutral) chosen on a selection half and reported on a validation half (step 25); plus the per-cluster Fisher + BH + CMH test on every clustering (step 29) | DerSimonian & Laird 1986 Control Clin Trials 7:177 (random-effects model); Balduzzi 2019 Evid Based Ment Health 22:153 (R meta); Woolf 1955 Ann Hum Genet 19:251 (log-OR CI) |
| **Per-cluster test** | OR with random-effects heterogeneity; no multiple-testing or stratification reported | Fisher exact, Woolf CI, Wilson CI of the Q4 share, Benjamini-Hochberg across clusters, CMH stratified on FFQ protocol and on collection-year bin, Breslow-Day homogeneity | Fisher 1935 J R Stat Soc 98:39; Benjamini & Hochberg 1995 J R Stat Soc B 57:289; Cochran 1954 Biometrics 10:417 and Mantel & Haenszel 1959 J Natl Cancer Inst 22:719 (CMH); Breslow & Day 1980 IARC Sci Publ 32 (homogeneity); Wilson 1927 JASA 22:209 (proportion CI) |
| **Confounders handled** | geography discussed (microbiotypes unevenly distributed across US states); batch handled only in the ML part (ComBat) | collection year, bloom %, depth as covariates (steps 22, 25); FFQ protocol (V4 / V5 / mexico-V5) as stratum and covariate; quartiles cut within protocol | Anderson 2001 Austral Ecol 26:32 (PERMANOVA); Oksanen et al. vegan (adonis2); Amir 2017 mSystems 2:e00199-16 (blooms); Kristal 2014 J Acad Nutr Diet 114:613 (VioScreen instrument) |
| **Validation** | none for the clustering; ML validated leave-one-cohort-out | split-half selection / validation for the K rule; 50-bootstrap ARI for DMM stability; PAM / prediction-strength cross-check; two sensitivity cohorts run through identical code | Tibshirani & Walther 2005 J Comput Graph Stat 14:511 (prediction strength); Kaufman & Rousseeuw 1990 (PAM); Hubert & Arabie 1985 J Classif 2:193 (adjusted Rand index); Rousseeuw 1987 J Comput Appl Math 20:53 (silhouette) |
| **Diet** | not used | NOVA UPF share (% energy, % weight, with / without beverages; 546-item key for all VioScreen protocols) and HEI-2010 with 12 components; HEI held out as an independent check of UPF-defined types | Monteiro 2019 Public Health Nutr 22:936 (NOVA); Martinez Steele 2023 Nat Food 4:445 (NOVA best practices); Guenther 2013 J Acad Nutr Diet 113:569 (HEI-2010); Kristal 2014 J Acad Nutr Diet 114:613 (VioScreen) |
| **Taxa behind the types** | LEfSe / ANOVA on superclusters | MWU + geometric-mean log2FC per type (JAMS style, step 26); drivers per DMM component (step 23) | Segata 2011 Genome Biol 12:R60 (LEfSe); Mann & Whitney 1947 Ann Math Stat 18:50; JAMS_BW (geometric-mean log2 fold change, gtools::foldchange2logratio) |
| **Outcome analysis (planned here)** | per-cluster OR of response pooled across cohorts | per-type OR within each cohort (PRIMM, UPMC adjuvant, UPMC advanced, MD Anderson) and random-effects meta-analysis across cohorts; McCulloch ML sequence (ComBat, k-means 150, caret RF/SVM/GLM, leave-one-cohort-out) on GG2 genus features | Johnson 2007 Biostatistics 8:118 (ComBat); Kuhn 2008 J Stat Softw 28:5 (caret); Breiman 2001 Mach Learn 45:5 (random forest); Lloyd 1982 IEEE Trans Inf Theory 28:129 (k-means); DerSimonian & Laird 1986 (meta-analysis); Ma 2022 Genome Biol 23:208 (MMUPHin) |
| **Result so far** | 27 clusters -> 4 superclusters with ORs 0.70-2.75 for response | `noabx`: two diet-shifted clusters at every K (K = 10: OR 1.84 / 0.48, 62 % / 34 % Q4), on the left-right axis of the map; primary cohort and `noabx-all` pending | Spencer 2021 Science 374:1632 and Lee 2022 Nat Med 28:535 (diet / fibre and PD-1 response in melanoma: the outcome side this maps onto) |

References are given from memory as author-year-journal pointers for review; each must be checked against the source before any of them enters METHODS_AND_RESULTS.md (the same rule already applied to the reference list there).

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
