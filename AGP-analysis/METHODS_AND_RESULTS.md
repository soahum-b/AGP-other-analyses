# AGP-analysis - Methods and Results (working draft)

Manuscript-style record of the American Gut pipeline, kept in step with the cluster runs. Every number
is taken from a step report in `metadata/<step>/report.md` (the step is named in brackets) and every
parameter from the corresponding `scp/<step>/main.py`; the README's decisions table gives the reasons.
Status 2026-12-14: steps 1-35 (with 27.2 and 29.2; 31 and 35 primary-only) run on the cluster (primary cohort and the two sensitivity branches). **Every number quoted for steps 25-33 is
from the reviewed-NOVA-key run of 2026-12-13** (steps 14.3 / 24.3 applied through `AGP_HEI_STEP`; `tail-chain3.sbatch`, jobs 12506574 /
12506575 / 12506576); the pre-review outputs of steps 25-29 are kept in `metadata/pre-tail-chain3-snapshot-20261213-2022/` of each tree
(`AGP-analysis/metadata/`, `sensitivity/noabx/metadata/`, `sensitivity/noabx-all/metadata/`) and are cited as "pre-review run" where a
number changed. References were verified against CrossRef on 2026-12-13 (see the References section).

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

Every figure is written as PNG, SVG and PDF (`scp/lib/figio.py`). Every multi-panel figure is also written panel by panel (`metadata/<step>/panels/<figure>__<panel>.{png,svg,pdf}`, `main.py --panels`), redrawn from the saved tables without recomputing any statistic; the combined figures are unchanged.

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

**How the UPF share is computed (summary; full derivation in `UPF_FROM_VIOSCREEN.md`).** VioScreen (Viocare) is a web-based semi-quantitative FFQ whose nutrient-analysis engine converts frequency x portion into an estimated intake of every food item per day; AGP released these item-level results as grams/day and kcal/day tables (Nov2022 barcode-indexed export, one file pair per instrument: V4, V5, mexico-V5). We take the item-level values as VioScreen reports them. Every one of the 546 item columns carries a NOVA group in the reviewed key `nova_all_protocols_v3.csv` [14.3]; for a respondent, the kcal of all items in each NOVA group are summed and `upf_pct_energy` = 100 x (kcal from NOVA-4 items) / (kcal from all items) - the primary exposure - with `upf_pct_grams` the same ratio on grams/day, and three variants per measure: sensitivity (the five bundled items counted as their alternative group), high-confidence (numerator and denominator restricted to the 166 unambiguous items) and excl.-beverages (both restricted to non-beverage items). A sample has a value when it is in the grams and kcal table of one protocol (2,497 of 9,313 adults; 2,455 of the 9,127 analysis samples). Because the instruments differ (median UPF % energy V4 21.3, V5 33.5, mexico-V5 31.5), quartiles are cut within `ffq_protocol` (primary cohort cut-points V4 12.8 / 21.3 / 30.7, V5 23.1 / 33.5 / 42.5, mexico-V5 22.9 / 31.5 / 38.3 % energy [25]) and `ffq_protocol` enters every adjusted model and stratifies every CMH test. HEI-2010 is VioScreen's own score, linked rather than computed [24.3].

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

**Reviewed NOVA key (2026-12-13) [14.3, 24.3].** The 45 NOVA assignments made for the Nov2022 VioScreen items without a prior key entry
were reviewed by the study team on 2026-12-13; ten mexico-V5-only items changed group (two to NOVA 3, two to NOVA 4, six to NOVA 1) and the
reviewed key (`nova_all_protocols_v3.csv`) was applied as step 14.3 [14.3], which re-derives every NOVA / UPF measure with the same code as
step 14.2. Because every changed item is asked only on the mexico-V5 instrument, the V4 and V5 values are identical to step 14.2 (asserted in
the script). Among the mexico-V5 respondents of the primary cohort (n = 185), 141 UPF % energy values changed (median 30.9 -> 31.5%; 14.3
minus 14.2 ranging from -22.4 to +4.4 points), the within-protocol quartile cut-points moved from 23.3 / 30.9 / 38.9 to 22.9 / 31.5 / 38.3 %
energy, 21 respondents (11.4%) changed within-protocol UPF quartile (all by one quartile), and the Spearman correlation between the 14.2 and
14.3 values was 0.9888. The high-confidence variant is unaffected (none of the ten items is in the high-confidence set). Step 24.3 [24.3]
carries the reviewed values into the cohort table (27 columns replaced; HEI unchanged); the HEI-UPF Spearman correlation moved from -0.113
to -0.112 (n = 2,455). In the sensitivity branches the same ten items change 229 of 297 (`noabx`; 29 = 9.8% change quartile; rho 0.9863)
and 232 of 300 (`noabx-all`; 31 = 10.3%; rho 0.9861) mexico-V5 values, with V4 / V5 again unchanged. Steps 25-33 were re-run on the reviewed
table (`AGP_HEI_STEP=2026-12-13-24.3-link-hei-upf-reviewed`); all step 25-33 numbers below are from that run.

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
assigned type frequencies is checked in each cohort and MMUPHin-adjusted abundances are the fallback. The implementation and results of
this projection (cohort-comparison steps 1-4, 2026-12-14) are documented in `../AGP-other-cohort-comparison/METHODS_AND_RESULTS.md`.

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

**UPF as a continuous PERMANOVA term (step 30).** To size the diet signal without clustering, we ran PERMANOVA (vegan::adonis2, 999
permutations, marginal tests) of each step-20 distance matrix [20] and of Bray-Curtis distance on the log2(ppm + 1) genus table [26] on the
UPF share of energy (continuous, and as top quartile within protocol vs the rest) or the HEI-2010 total, with FFQ protocol, collection-year
bin, bloom share and log10 depth as covariates, among the respondents with both diet scores and a known collection year [30]. The sensitivity
branches, which lack the rarefied-table matrices, were run on the genus-table distance.

**Alpha diversity against diet (step 31).** Alpha diversity (observed ASVs, Shannon, Pielou evenness and Faith's PD on the table rarefied to
1,250 reads [20]) was related to the UPF share of energy, the UPF share of food weight with and without beverages [14.3] and the HEI-2010
total [24.3] among FFQ respondents with Spearman correlation and with linear models adjusted for collection-year bin, bloom share and log10
depth (HC3 standard errors; FFQ protocol added as a factor in the pooled model), per protocol and pooled, with Benjamini-Hochberg correction
over the 16 tests of each stratum [31]. The step is primary-only (the branches do not run the rarefaction and diversity steps).

**Genus-level associations (step 32).** For each of the 276 genera of the step-23 feature set (prevalence >= 10%) we regressed log2(ppm + 1)
[26] - and, as a sensitivity transform, the centred log-ratio over the kept genera plus the pooled remainder (pseudocount 0.5) - on the UPF
share of energy [14.3] and, separately, on the HEI-2010 total [24.3], adjusting for FFQ protocol, collection-year bin, bloom share and log10
depth, with HC3 standard errors (closed-form fits checked against statsmodels) and Benjamini-Hochberg correction across genera; effects are
reported per 10 % of energy or 10 HEI points, and each genus carries the microbiotypes it defines in step 26 (Mann-Whitney q < 0.01,
|log2FC| >= 1) [32]. The same script was run in the two sensitivity branches.

**Enterosignatures (step 33).** Following Frioux et al. (2023) we decomposed the genus relative-abundance matrix (276 genera of the step-23
feature set, fraction of genus-level reads) into five enterosignatures by non-negative matrix factorisation (scikit-learn, NNDSVD
initialisation, coordinate descent, Frobenius loss, fixed seed); signature loadings were scaled to sum one over genera and sample weights to
sum one per sample, signatures were named by their top genus and matched to the published five by marker genera, and fit was recorded as the
explained squared abundance and the per-sample cosine similarity to the reconstruction [33]. Weights were related to diet by Spearman
correlation (pooled and within protocol) and by covariate-adjusted linear models, and to the DMM components (K = 4 and 10) by Kruskal-Wallis
tests with epsilon-squared [33]. The same script was run in the two sensitivity branches.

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

**Run 2 [14.2, 24.2, 25, 27].** Among the 2,455 respondents with energy data from any protocol, ultra-processed food supplied a median 24.8% of energy (6.7% of the weight of all food and drink, 14.3% of food weight without beverages). The share depends on the instrument - medians 21.3% (V4), 33.5% (V5) and 30.9% (mexico-V5) among the 2,497 scored respondents of the 9,313-participant table (1,625 / 687 / 185) - so quartiles are cut within protocol (cut-points V4 12.8/21.3/30.7, V5 23.1/33.5/42.5 and, with the reviewed key, mexico-V5 22.9/31.5/38.3 % energy [14.3]; pre-review 23.3/30.9/38.9). HEI-2010 totals were available for all 2,576 respondents: median 73.7 (IQR 66.0-79.7; 10th-90th percentile 57.5-84.1; range 20.0-96.3), 74.0 on V4, 74.4 on V5 and 66.5 on mexico-V5; 2,454 scores come from the Nov2022 table and 122 from the 2019 scores only, and for the 1,506 respondents in both sources the totals differ by a median 0.32 points (maximum 6.1; Spearman rho 0.9975). HEI total and UPF % energy were weakly anticorrelated (rho = -0.112 with the reviewed key, n = 2,455 [24.3]; -0.113 before the review [24.2]).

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
FFQ protocol - V4 12.8/21.3/30.7, V5 23.1/33.5/42.5, mexico-V5 22.9/31.5/38.3 % energy; reviewed key [14.3, 24.3]) showed structure on the
selection half (Cramer's V for Q1 vs Q4 0.135 at K = 2 rising to 0.208 at K = 10; chi-square p < 0.05 at K = 2-6, 9 and 10) that did not
reproduce on the held-out half (V 0.027-0.134, p 0.18-0.81 at every K). The pre-registered rule therefore selected K* = 10 (its maximum). At
K* two components fall below the 1/1.5 odds threshold - MT2 (odds of Q4 versus Q1 0.66, 95% CI 0.47-0.92) and MT5 (0.65, 0.43-0.99) - and are
merged into a "UPF-low" type of 2,179 samples; MT3 (1.50, 1.08-2.07) stays a hair short of the UPF-high threshold, so no UPF-high type exists
and the remaining 6,948 samples are "neutral". The final grouping separates the UPF quartiles among all respondents (UPF-low holds 25.8% of
Q1 and 16.9% of Q4; chi-square p = 2.4e-4 - circular by construction) but not on the held-out half (Q1 vs Q4 p = 0.29), and HEI-2010 quartiles,
which played no part in the selection, differ across it (UPF-low 19.8% of HEI Q1 vs 29.3% of HEI Q4; p = 3.0e-4, V = 0.088) [25]. In the
pre-review run (key 14.2 / 24.2; snapshot folder) the same rule gave K* = 10 with MT3 at 1.49 (1.07-2.06) and MT2 at 0.67 (0.48-0.93), i.e.
all 9,127 samples neutral; the ten mexico-V5 reassignments moved MT2 and MT5 across the threshold without changing the validation-half
result. HEI-2010 total and UPF % energy were weakly anticorrelated (Spearman rho = -0.112, n = 2,455) [24.3]. The half-split design halves an
already small contrast set (about 615 respondents per half); the per-cluster test of step 29 below, run on all 1,228 Q1 + Q4 respondents, is
the more sensitive reading of the same data.

### McCulloch-style ordination and Phenograph clusters (step 26)

On the same feature set (log2 of ppm + 1), Phenograph (k = 30) partitioned the cohort into 11 clusters - nine of 308-2,091
samples and two of 175 and 26 (modularity 0.608). Agreement with the ten DMM components was modest (adjusted Rand index
0.204; with the two-level UPF-low / neutral grouping 0.027): the graph clustering and the mixture model cut the same continuum differently,
the expected behaviour for a cohort without sharply separated types. The UPF-low type is spread over the Phenograph clusters (53% of PG4,
50% of PG2, 42% of PG3, 20% of PG1, <= 15% elsewhere). The PERMANOVA on Bray-Curtis distances of log2 ppm (999 permutations, marginal
terms, n = 9,124 with a known collection year) used the final grouping: UPF-low vs neutral explained 3.3% of variation, collection-year bin
2.5%, log depth 2.1% and bloom share 0.9% (all p = 0.001). Of 250 genus-type pairs with q < 0.01 and |log2FC| >= 1, the UPF-low type had 111
genera enriched (*SFMI01* +5.7, *CAG-273* +5.3, *PeH17* +5.0, *CAG-302* +4.6, *CAG-269* +4.2, *Angelakisella* +4.0) and 14 depleted
(*Ruminococcus_B* -2.3, *Enterocloster* -2.2, *Blautia_A* -1.6, *Otoolea* -1.5, *Lawsonibacter* -1.4) - the Oscillospirales / Lachnospiraceae
community of components MT2 and MT5 [26]. The per-component contrasts belong to the pre-review run, in which the UPF grouping had a single level
and the PERMANOVA used the ten components (R2 18.3%; year bin 1.9%, depth 1.3%, bloom 0.6%): of 1,326 genus-component pairs, the Oscillospirales
type MT2 had 167 genera enriched and 2 depleted (largest fold changes *PeH17* +7.3, *SFMI01* +6.6, *RUG13077* +6.1, *Avispirillum* +6.1,
*SFLA01* +5.9, *CAG-273* +5.8, *Angelakisella* +5.7; depleted *Ruminococcus_B* and *Otoolea*), its mirror image MT3 10 enriched (*Ruminococcus_B*
+3.1, *Phocaeicola_A* +2.1, *Bacteroides_H* +1.4) and 150 depleted (*SFMI01* -7.1, *Limivicinus* -6.5, *CAG-273* -6.1, *Coprococcus_A* -5.9,
*Faecousia* -5.9, *Hominicoprocola* -5.9), and MT9 197 depleted and six enriched (*Stenotrophomonas_A*, *Acinetobacter*, *Pseudomonas_E*,
*Ruminococcus_B*, *Enterococcus_H*, *Escherichia*) [26, pre-review run; `metadata/pre-tail-chain3-snapshot-20261213-2022/2026-12-11-26-mcculloch-ordination/report.md`].
The component fits themselves did not change, so these per-component genera remain valid descriptions of the components. The t-UMAP
coordinates, the saved uwot model and the ppm table are the basis for placing the patient cohorts on the same map.

### Is there a low-K solution? (step 27)

Drawn on the t-UMAP, the cohort is a single continuous cloud with two lobes and a handful of outlying samples; the DMM
components at every K from 2 to 10 are contiguous regions of it, and the partitions reshuffle as K grows (adjusted Rand
index between consecutive K 0.50-0.74) rather than nesting. UPF % energy differs across components at every K
(Kruskal-Wallis p = 2.1e-7 at K = 2, 6.3e-7 at K = 4, 2.9e-8 at K = 10; 2,455 respondents, cohort median 24.8%), as do UPF
by weight (median 6.7% of all food and drink, 14.3% without beverages; p <= 1.2e-4 at every K) and HEI-2010 (p <= 0.0057;
2,576 respondents). The effect is a shift of a few points: at K = 2 the two halves of the map have median UPF shares of
26.9% (MT1, 4,600 samples) and 23.5% (MT2, 4,527) and median HEI 73.0 and 74.4; at K = 10 the range runs from 22.1% (MT2)
to 28.9% (MT3). Cramer's V for Q1-vs-Q4 membership is 0.07-0.15 on % energy, 0.08-0.13 on % weight and 0.09-0.16 on %
weight without beverages, rising with K [27]. The AGP data therefore support community *gradients* that correlate with diet,
not diet-defined community *types*; the coarse partitions are useful descriptive strata (and transfer to the patient
cohorts through the saved fits), while diet is also modelled as a continuous covariate.

### One map per K (step 27.2)

For reading next to the step-29 forests, the step-26 t-UMAP was redrawn once per clustering (DMM K = 2..10 [25] and Phenograph [26]) with the cluster labels at the cluster medians and each cluster's UPF direction from step 29 (Q4-vs-Q1 odds ratio: enriched, depleted or neutral) in the legend; nothing is recomputed [27.2]. The maps exist for the primary cohort and both sensitivity branches (`metadata/2026-12-14-27.2-tumap-per-K/tumap_dmm_K<k>.png`, `tumap_phenograph.png`; script `scp/2026-12-14-27.2-tumap-per-K/main.py`).

### What the components eat (step 28)

At K = 4 the components' median UPF shares were 23.1, 26.2, 27.4 and 25.4% of energy (Kruskal-Wallis p = 6.3e-7); by
weight 5.9, 7.2, 7.1 and 7.1% of all food and drink (p = 1.3e-5) and 13.0, 15.0, 15.6 and 14.8% of food weight without
beverages (p = 1.6e-5) - the same ordering on all three definitions, with component 3 (the *Phocaeicola_A*-dominated type)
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
(and separately on collection-year bin) as the survival rule. On UPF % energy (1,228 Q1 + Q4 respondents; baseline Q4 share
49.8%) the global chi-square was significant at K = 2 (p = 0.0012, V = 0.093), 3 (0.036), 4 (0.0011, V = 0.115), 5 (0.021),
6 (0.045), 10 (0.0012, V = 0.149) and for Phenograph (0.0012, V = 0.154) but not at K = 7-9 (p 0.09-0.13). Clusters surviving
both corrections: at K = 2 the right lobe of the map MT1 (n = 603; 54.6% Q4 / 45.4% Q1; OR 1.46, 1.17-1.83) and the left
lobe MT2 (45.1% Q4; OR 0.68, 0.55-0.86); at K = 3 MT2 (53.9% Q4; OR 1.32, 1.05-1.66) and MT1 (46.0%; OR 0.76, 0.60-0.95); at K = 4 only
the depleted MT1 (42.3% Q4; OR 0.63, 0.50-0.80); at K = 10 the Oscillospirales type MT2 (39.4% Q4 / 60.6% Q1; OR 0.62, 0.44-0.87) and the
*Phocaeicola_A* type MT3 (59.8% Q4; OR 1.60, 1.15-2.22); no Phenograph cluster survived BH for % energy. Measuring UPF by food weight
without beverages strengthened the same clusters - K = 10 MT3 64.1% Q4 (OR 1.99, 1.44-2.75), Phenograph PG6 64.6% Q4
(OR 2.04, 1.48-2.82), K = 4 MT3 58.0% (OR 1.51) and MT1 43.3% (OR 0.66) - and HEI-2010 gave the mirror image on the same
clusters (K = 2: MT1 OR 0.64, MT2 1.56; K = 10: MT3 0.62, MT4 1.79, MT6 0.59; Phenograph PG6 0.52, PG8 0.58, PG1 1.51,
PG3 1.55; V 0.11-0.20). Breslow-Day tests gave no evidence that the odds ratios differ between protocols (p >= 0.21 for every
surviving UPF % energy cluster), although protocol and cluster are strongly associated (chi-square p 2.8e-7 to 4.2e-43), which is why the
stratified test is the one reported (CMH odds ratios within 0.01 of the crude ones). The reviewed key left the survivor set unchanged and
moved the odds ratios by at most 0.02 (pre-review run: n = 1,229; K = 2 MT1 1.46 / MT2 0.68; K = 4 MT1 0.64; K = 10 MT2 0.63 / MT3 1.59).
In the primary cohort, then, a UPF-rich *Phocaeicola_A*-*Bacteroides* type and a UPF-poor Oscillospirales type are detectable at K = 2, 4
and 10 with odds ratios of about 1.5 and 0.65, weaker than the 1.88 / 0.53 of the earlier 14,616-sample analysis, which the sensitivity
cohorts below address [29].

### Trend across all four diet quartiles (step 29.2)

To see whether the extreme-quartile associations of step 29 reflect a monotone gradient or one tail only, we extended the per-cluster test to all four within-protocol quartiles [29.2]. For every clustering (DMM K = 2..10 [25], Phenograph [26]) and diet contrast, each cluster was tested with a Cochran-Armitage trend test of membership across Q1 < Q2 < Q3 < Q4 (scores 1-4, all respondents; permutation variance), with the slope summarised as the odds ratio of membership per quartile step from a logistic fit; the top and bottom tails were tested separately as Q4 vs Q1-Q3 and Q1 vs Q2-Q4 odds ratios (Woolf CI, Fisher exact p, Cochran-Mantel-Haenszel stratified on FFQ protocol); the quartile composition of each cluster and the step-29 Q4-vs-Q1 odds ratio were tabulated alongside. P values were Benjamini-Hochberg adjusted across the clusters of a clustering, separately per test, and clusters with fewer than 30 respondents were marked uninformative. The global test was a chi-square of cluster x quartile over all four quartiles with Cramer's V; the Kruskal-Wallis of the continuous diet variable across clusters is reported in step 27 [27]. Inputs, quartiles and cluster labels were those of step 29 (helpers imported, quartile cut copied), and the recomputed Q4-vs-Q1 odds ratios were checked to equal the step-29 table (`step29_or_all_match` in the report). Outputs: `trend_per_cluster.csv` (one row per clustering x contrast x cluster), `global_tests.csv`, `concordance.csv`, `composition_<contrast>.png` (+ `panels/`), `forest_q4_q1_rest_<contrast>_<clustering>.png`, `variable_codebook.md` and `report.md` under `metadata/2026-12-14-29.2-cluster-upf-trend/` of each tree; script `scp/2026-12-14-29.2-cluster-upf-trend/main.py` (job 12517048).

Across all four UPF % energy quartiles, cluster membership differed at K = 2 (chi-square p = 0.0022, V = 0.077), K = 4 (p = 0.0069), K = 10 (p = 0.00062, V = 0.088) and for Phenograph (p = 0.0021), but not at K = 3 or 5-9 (p = 0.05-0.07) [29.2]. The clusters that step 29 found shifted at the extremes also showed a monotone trend: at K = 2, MT1 rose from 23.6 % Q1 to 28.3 % Q4 of its respondents (trend z = +3.40, odds x 1.13 per quartile step, q = 0.001) and MT2 fell (z = -3.40); at K = 4 MT1 fell to 20.5 % Q4 (z = -3.75, x 0.87 per step); at K = 10 MT2 fell to 17.4 % Q4 (z = -2.87, x 0.86) and MT3 rose to 30.4 % (z = +3.25, x 1.19). Of 256 informative cluster tests over all contrasts, 54 were significant in both the trend and the step-29 extreme test, with the same direction in every case; 14 were significant in the trend only (including Phenograph PG6 and PG7 for UPF % energy, step-29 q = 0.052) and 4 in the extremes only. The shift was carried mainly by the top tail: the Q4-vs-rest odds ratio was significant in 42 clusters and the Q1-vs-rest odds ratio in only 7 (both in 9); for UPF % energy no cluster had a significant Q1-vs-rest odds ratio in the primary cohort. In the sensitivity branches the gradients were steeper and two-sided: in noabx the chi-square was p < 1e-4 at every K, K = 10 MT2 rose to 33.3 % Q4 (z = +4.78, x 1.24 per step) and MT3 fell to 15.9 % (z = -4.73, x 0.81), 107 clusters were significant in both tests with 50 showing both tails; in noabx-all K = 10 MT3 reached 35.3 % Q4 (z = +5.78, x 1.29) and MT2 15.7 % (z = -5.20, x 0.80), with 115 clusters significant in both tests and 69 showing both tails. Concordance is complete in the primary cohort at K = 2, 4 and 10 (21 of 21 step-29-significant clusters also trend-significant) but not in the branches: noabx 33 of 35 (K = 10 MT5 for UPF % energy, trend q = 0.083, and for HEI), noabx-all 33 of 36 (K = 10 MT9 for UPF % weight; MT5 and MT6 for HEI) - top-tail shifts without a monotone gradient [29.2].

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
[23]. With 3,340 respondents (within-protocol cut-points V4 13.1/21.7/31.4, V5 23.6/33.7/43.5, mexico-V5 24.2/31.7/38.3
% energy; reviewed key) the diet-aligned selection reproduces on the held-out half at every K >= 2 (validation-half p = 3.2e-5 at K = 2,
6.3e-6 at K = 4, 0.001 at K = 10; V 0.15-0.18). K* = 10 (selection-half V 0.198) and the merge map assigns MT2 to
"UPF-high" (odds of Q4 vs Q1 1.65, 95% CI 1.26-2.16; 1,636 samples) and MT3 (0.53, 0.39-0.71; 1,629 samples) together with MT5 (0.65,
0.45-0.93; 1,210 samples) to "UPF-low", leaving 7,763 samples neutral; the final grouping separates Q1 from Q4 on the validation half
(p = 1.1e-5) and HEI-2010 quartiles, which played no part in the selection, differ across it (p = 7.7e-5, V = 0.065) [25]. (Pre-review run:
MT2 1.67, MT3 0.53, MT5 0.67 (0.47-0.96) - neutral; 8,973 neutral; the review moved MT5 across the threshold.) Phenograph (k = 30) found
10 clusters (modularity 0.620; ARI vs DMM 0.244, vs the three-level grouping 0.055); in the PERMANOVA the three-level UPF grouping explained
5.9% of Bray-Curtis variation, year bin 2.4%, log depth 1.9% and bloom share 0.9% (all p = 0.001; n = 12,232). The UPF-low type is
the high-richness Oscillospirales community (109 genera enriched, 15 depleted: *SFMI01* +5.8, *CAG-273* +5.4, *PeH17* +5.0, *CAG-269* +4.5,
*CAG-302* +4.5; depleted *Ruminococcus_B* -2.4, *Enterocloster* -2.2, *Otoolea* -1.6) and the UPF-high type its mirror
image (10 enriched - *Ruminococcus_B* +3.0, *Phocaeicola_A* +2.1, *Enterocloster* +1.6, *Bacteroides_H* +1.4,
*Blautia_A* +1.3 - and 140 depleted) [26]. Across K the UPF gradient is stronger than in the primary cohort (Kruskal-Wallis
p = 2.0e-11 at K = 2, 5.7e-18 at K = 10; V for Q1 vs Q4 0.11-0.18): at K = 2 the two lobes have median UPF 27.9% (n 6,136)
and 24.2% (6,102) of energy and HEI 71.6 and 73.5; at K = 10 the UPF-high type MT2 has median 31.4% of energy (9.1% of food
weight, 18.9% without beverages; HEI 71.2) against 21.2% (5.4%, 12.2%; HEI 74.1) in the UPF-low component MT3 and 23.1% (6.3%, 12.6%;
HEI 73.2) in MT5 [27, 28].

The per-cluster test (1,672 Q1 + Q4 respondents; baseline Q4 share 49.5%) is significant at every clustering (global p = 1.0e-6 at K = 2,
2.4e-8 at K = 4, 6.8e-9 at K = 10, V = 0.184; Phenograph p = 1.7e-4) and at least two clusters survive BH and the protocol-stratified
CMH at every K: at K = 2 MT1 (n = 815; 55.7% Q4 / 44.3% Q1; OR 1.62, 1.34-1.97) and MT2 (43.6% Q4; OR 0.62, 0.51-0.75); at
K = 4 MT1 (40.3% Q4; OR 0.55, 0.45-0.67), MT2 (57.3%; OR 1.57, 1.28-1.94) and MT3 (55.3%; OR 1.32, 1.03-1.70); at K = 10
MT2 (62.0% Q4 / 38.0% Q1; OR 1.82, 1.39-2.39), MT3 (33.9% / 66.1%; OR 0.48, 0.35-0.64) and MT5 (38.8% Q4; OR 0.62, 0.43-0.89); Phenograph
PG6 (57.9% Q4; OR 1.54, 1.22-1.95) and PG5 (41.6%; OR 0.65, 0.52-0.82). HEI-2010 picks the same clusters in the opposite direction (K = 2:
MT1 OR 0.57, MT2 1.75; K = 10: MT2 0.60, MT3 1.71; Phenograph PG6 0.57, PG4 1.59, PG5 1.42, PG7 0.45). Protocol and
collection year are strongly associated with cluster membership (chi-square p ~ 1e-32 and 1e-16 at K = 10), but the associations hold
within strata (CMH odds ratios within 0.03 of the crude ones; Breslow-Day p >= 0.047 for every surviving DMM cluster on UPF % energy, 0.023
for Phenograph PG5) [29]. The odds ratios of the earlier analysis (1.88 and 0.53 at 18 Phenograph clusters) are thus recovered at K = 10
(1.82 and 0.48) on a cohort defined the same way, with the diet quartiles cut within instrument and the test stratified on it; the reviewed
key changed these odds ratios by at most 0.02 (pre-review 1.84 / 0.48) and added MT5 as a third survivor.

#### `noabx-all` (15,478 samples)

This branch keeps every no-antibiotic stool sample (repeat samples and all ages; 15,478 samples from 13,470 participants),
the sample set of the earlier enterotype analysis. The DMM chose K = 10 (268 lineages; sizes 2,224 / 2,132 / 2,059 / 1,745 /
1,515 / 1,390 / 1,300 / 1,123 / 1,126 / 864; 946 intermediate, 6.1%; bootstrap ARI median 0.941, IQR 0.917-0.950; PAM
ARI 0.19 / 0.20) [23]. With 3,570 UPF-scored respondents (cut-points V4 13.2/21.8/31.5, V5 23.2/33.9/43.8, mexico-V5
24.2/31.6/38.2 % energy; reviewed key) the diet-aligned selection reproduces on the held-out half at every K (p = 2.9e-4 at K = 2,
1.4e-5 at K = 10; validation V 0.12-0.21) and the 90%-of-best rule stops at K* = 8 (selection-half V 0.176 against a best
of 0.192 at K = 10): MT1 is "UPF-high" (odds of Q4 vs Q1 1.52, 95% CI 1.20-1.92; 2,739 samples) and MT3 "UPF-low" (0.55,
0.43-0.72; 2,523 samples), 10,216 samples neutral; the grouping separates Q1 from Q4 on the validation half (p = 5.7e-5) and
HEI quartiles differ across it (p = 0.030, V = 0.044) [25]. The reviewed key left this merge map unchanged (pre-review 1.51 and 0.56).
Phenograph splits this larger set into 19 clusters (modularity 0.671; five of 1,596-3,994 samples, the rest 538 or fewer; ARI vs DMM
0.213, vs the final grouping 0.094); the three-level grouping explains 7.1% of Bray-Curtis variation (year bin 2.1%, log depth 1.7%,
bloom 0.9%; all p = 0.001; n = 15,460), and the UPF-low type is again the Oscillospirales community (161 genera enriched - *PeH17* +7.1,
*SFLA01* +6.2, *RUG13077* +6.1, *Angelakisella* +6.0, *SFMI01* +5.9, *Avispirillum* +5.8 - and 2 depleted, *Ruminococcus_B* and
*Bifidobacterium*) with the UPF-high type its mirror image (21 enriched - *Ruminococcus_B* +3.8, *Otoolea* +2.2, *Phocaeicola_A* +2.0,
*Enterocloster* +1.9, *Lawsonibacter* +1.9 - and 124 depleted) [26]. UPF % energy differs across components at every K (Kruskal-Wallis
p = 1.1e-13 at K = 2, 1.6e-21 at K = 10; cohort median 25.8%; V for Q1 vs Q4 0.13-0.19): at K = 2 the two halves have median
UPF 24.2% (n 8,487) and 28.5% (6,991); at K = 10 the UPF-high component MT3 has median 32.0% of energy (9.5% of food weight,
19.1% without beverages; HEI 71.4) [27, 28].

The per-cluster test (1,794 Q1 + Q4 respondents; baseline Q4 share 49.8%) is significant at every clustering (global p =
8.9e-8 at K = 2, 2.6e-8 at K = 4, 2.6e-10 at K = 10, V = 0.188; Phenograph p = 4.9e-7, V = 0.174) with two or three surviving
clusters at every K: K = 2 MT2 (n = 796; 56.9% Q4 / 43.1% Q1; OR 1.67, 1.39-2.02) and MT1 (44.1% Q4; OR 0.60, 0.49-0.72);
K = 4 MT1 (40.9% Q4; OR 0.56, 0.46-0.68), MT2 (57.2%; 1.55, 1.27-1.90) and MT3 (55.4%; 1.31, 1.03-1.68); K = 8 (the step-25
K*) MT1 (60.0% Q4; OR 1.67, 1.31-2.12), MT3 (35.4%; 0.50, 0.38-0.65) and MT6 (59.1%; 1.52, 1.11-2.08); K = 10 MT3
(65.1% Q4 / 34.9% Q1; OR 2.10, 1.60-2.74) and MT2 (33.6% / 66.4%; OR 0.46, 0.35-0.62); Phenograph PG5 (57.9% Q4; OR 1.55,
1.25-1.92) and PG4 (34.9%; OR 0.48, 0.37-0.62). UPF by food weight without beverages gives the same clusters with larger
effects (K = 10 MT3 66.3% Q4, OR 2.25, 1.72-2.95; MT2 OR 0.51; PG5 1.69, PG4 0.58), and HEI-2010 the mirror image (K = 2
MT1 OR 1.76 / MT2 0.57; K = 10 MT3 0.56 / MT2 1.62 / MT9 1.89 / MT7 0.57; Phenograph PG4 1.96, PG3 1.54, PG5 0.56, PG7 0.45;
V 0.14-0.21). Protocol-stratified odds ratios are within 0.03 of the crude ones (Breslow-Day p >= 0.053 for every surviving
UPF % energy cluster) although protocol and year are strongly associated with cluster (chi-square p <= 1.1e-10 and <= 1.1e-7)
[29]. The reviewed key moved these odds ratios by at most 0.02 (pre-review K = 10: 2.10 and 0.47; n = 1,791). On the sample set of the
earlier analysis the two diet-shifted communities are therefore recovered with odds ratios of 2.10 and 0.46 (earlier: 1.88 and 0.53, 18
Phenograph clusters), and they persist - with the same genera and the same direction, smaller in size - through the one-per-participant,
adults-only and healthy-subset rules.

### UPF as a continuous term in community distance (step 30)

The UPF share of energy explained 0.13-0.25% of the between-sample distance on the rarefied-table metrics (unweighted UniFrac 0.251%,
Bray-Curtis 0.183%, Jaccard 0.164%, all p = 0.001; weighted UniFrac 0.131%, p = 0.011) and 0.46% on the genus-table Bray-Curtis distance,
after adjustment for protocol, era, bloom share and depth (2,455 respondents: V4 1,583, V5 687, mexico-V5 185; Q4 611) [30]. The
dichotomised top quartile explained less (0.08-0.33%; not significant on weighted UniFrac, p = 0.081) and the HEI-2010 total slightly more
(0.19-0.56%). On every matrix the UPF term was smaller than collection-year bin (0.64-1.65%); protocol reached 1.84% on weighted UniFrac
and depth 1.95% on the genus Bray-Curtis distance; the whole models explained 4.08 / 10.02 / 3.17 / 2.16 / 8.94% (unweighted UniFrac /
weighted UniFrac / Bray-Curtis / Jaccard / genus Bray-Curtis). The branches gave 0.52% (`noabx`, 3,338 respondents) and 0.57% (`noabx-all`,
3,566) for UPF on the genus-table distance (Q4 vs rest 0.39 / 0.45%, HEI 0.60 / 0.62%; all p = 0.001; whole models 8.70 / 8.62%; year bin
1.27 / 1.29%, log depth 1.73 / 1.71%) [30].

### Alpha diversity against diet (step 31; primary cohort only)

Every alpha metric fell with the UPF share of energy (2,455 respondents; Spearman rho -0.10 to -0.17, all p <= 2.3e-7) and the association
survived adjustment for protocol, era, bloom share and depth: -3.15 observed ASVs (95% CI -4.38 to -1.92), -0.049 Shannon units and -85
Faith's PD units per 10 % of energy from UPF (q = 8.3e-6, 1.1e-3 and 1.4e-4), and -0.0033 Pielou units (q 0.036) [31]. The two weight-based
UPF definitions gave the same picture (standardised betas -0.05 to -0.11), and HEI-2010 the mirror image at about half the size (observed
ASVs +2.38 per 10 points, q 0.002; Faith's PD +90, q 7.4e-4; Pielou not significant, q 0.11); 15 of the 16 pooled tests reached q < 0.05.
Within protocol the UPF effect was present in V4 (standardised betas -0.06 to -0.11, q < 0.05) and in the small mexico-V5 group (-0.13 to
-0.15, n = 185, not significant after BH) but absent in V5 (standardised betas -0.08 to +0.01) [31].

### Genus-level associations with UPF and HEI (step 32)

Among 2,455 respondents, 97 of 276 genera were associated with the UPF share of energy at q < 0.05 (23 higher, 74 lower) and 122 with
HEI-2010 (80 higher, 42 lower); the per-genus UPF and HEI effects were anti-correlated (Spearman rho -0.59; of 70 genera significant for
both, 67 had opposite signs), and log-ppm and CLR effects agreed (rho 0.984; 73 genera significant on both transforms) [32].
*Bifidobacterium* (+0.57 log2 ppm per 10 % of energy, 95% CI +0.42 to +0.73), *Clostridium_A* (+0.43) and *Hominenteromicrobium* (+0.41)
rose with UPF, followed by *Eisenbergiella* (+0.31), *Acutalibacter* (+0.27), *Eubacterium_G* (+0.27), *Anaeromassilibacillus* (+0.25) and
*Acidaminococcus* (+0.23); the largest decreases were Lachnospiraceae and Oscillospirales genera - *G11* (-0.65, CI -0.80 to -0.50),
*CAG-269* (-0.59), *Suilimivivens* (-0.47), *Eubacterium_R* (-0.47), *Eubacterium_J* (-0.44), *Jutongia* (-0.44), *COE1* (-0.42) - the
same genera that rose with HEI (*CAG-269* +0.89, *Eubacterium_J* +0.72, *Eubacterium_F* +0.68, *Butyribacter* +0.62, *Jutongia* +0.57 per
10 points; lower with HEI *Negativibacillus* -0.59, *Ruminococcus_B* -0.44, *Otoolea* -0.35). These UPF-depleted genera are the ones
enriched in the step-26 UPF-low type (components MT2 and MT5) and depleted in MT3 and MT9 of the pre-review per-component contrasts, which is
the per-genus reading of the step-29 cluster result (MT2 depleted, MT3 enriched for UPF Q4); 125 of the 276 genera define the step-26
UPF-low / neutral contrast and 56 of the 97 UPF hits are among them (hypergeometric p = 0.0017) [32]. Both sensitivity branches reproduced
the hit lists: `noabx` (3,338 respondents, 272 genera) 119 UPF-associated genera (25 higher, 94 lower) and 138 HEI-associated, `noabx-all`
(3,566 respondents, 268 genera) 142 (37 / 105) and 143, with the same leading genera (*Bifidobacterium*, *Clostridium_A*,
*Hominenteromicrobium* up; *G11*, *CAG-269*, *Eubacterium_J*, *Jutongia*, *Suilimivivens* down), UPF-vs-HEI effect correlations of -0.68
and -0.70, log-ppm-vs-CLR correlations of 0.987 and 0.988, and 85 of 119 / 115 of 142 UPF hits among the step-26 defining genera
(hypergeometric p 4.6e-4 / 6.6e-4) [32].

### Enterosignatures (step 33)

Five signatures explained 80.0% of the squared genus abundance (k = 2..8: 63.7 / 70.8 / 76.6 / 80.0 / 82.3 / 83.9 / 85.4%; per-sample cosine
fit median 0.926): two Bacteroidales signatures led by *Phocaeicola_A* (loading 0.70; median weight 0.18; dominant in 1,377 samples, 15.1%)
and *Bacteroides_H* (0.57; 0.20; 1,853, 20.3%) - the published ES-Bact split by the Greengenes2 genus split - a *Prevotella* signature
(ES-Prev; 0.70; dominant in 977, 10.7%), a *Faecalibacterium*-*Agathobacter*-*Blautia_A* signature (ES-Firm; loadings 0.23 / 0.08 / 0.05;
median weight 0.36) that dominated 4,433 samples (48.6%), and an *Akkermansia* signature (0.43; 487 samples, 5.3%) with no published
counterpart; ES-Bifi did not emerge and ES-Esch cannot, *Escherichia* having been reduced to 0.49% of genus-level reads by the bloom
removal [33]. The signatures recover the DMM structure continuously (Kruskal-Wallis across components p <= 6e-159 at K = 4, epsilon-squared
0.08-0.34; at K = 10 0.28-0.41; ES-Prevotella median weight 0.71 in MT10 at K = 10) [33]. Pooled correlations of ES-Faecalibacterium and
ES-Akkermansia with the UPF share of energy (rho -0.066 and -0.070, q 0.0027 and 0.0025) disappeared after protocol adjustment (slopes
+0.0000 and -0.0001 per 10 % of energy, p >= 0.95), and within protocol no UPF % energy correlation reached p < 0.05 except ES-Akkermansia
in mexico-V5 (rho -0.228, n = 185; V4 / V5 / mexico-V5 rho for ES-Faecalibacterium -0.006 / -0.002 / +0.038, for ES-Akkermansia -0.012 /
+0.007 / -0.228), so at the signature level diet is not associated with community composition once the instrument is accounted for; the
genus-level signal of step 32 sits inside the signatures rather than between them [33]. HEI showed small within-V4 correlations
(ES-Faecalibacterium +0.090, p = 3.5e-4; ES-Phocaeicola_A -0.099, p = 7.9e-5) and adjusted slopes of about +/-0.01 per 10 points. Both
branches reproduced the five signatures with the same top genera and shares (`noabx`: 12,238 samples, 272 genera, 80.2% explained, dominant
shares 15.0 / 10.5 / 20.9 / 48.4 / 5.1%; `noabx-all`: 15,478 samples, 268 genera, 80.5%, 14.8 / 10.0 / 21.1 / 48.7 / 5.4%); their pooled
UPF correlations (ES-Faecalibacterium -0.096 / -0.097, ES-Bacteroides_H +0.063 / +0.073, q < 0.001) are likewise to be read against the
adjusted slopes (ES-Faecalibacterium -0.0042 / -0.0046 per 10 %, not significant) and the within-protocol tables of the branch reports
before being quoted [33].

### Genus signatures of the microbiotypes (step 34)

For every DMM component at K = 2, 4 and 10 (step 25 assignments) and every Phenograph cluster (step 26), each of the 276 genera of the step-23 feature set was compared inside versus outside the component on the step-26 parts-per-million matrix: mean and median relative abundance, prevalence, the log2 fold change of the geometric mean of (ppm + 1) (the JAMS arithmetic of McCulloch et al.) and a two-sided Mann-Whitney U test, Benjamini-Hochberg adjusted across all genus x component tests of a clustering; a genus discriminates a component at q < 0.01 and |log2FC| >= 1. In the primary cohort (9,127 samples) this gave 362 discriminating genus-component pairs at K = 2, 576 at K = 4, 1,326 at K = 10 and 1,562 across the 11 Phenograph clusters. The same genera separate the UPF-shifted communities at every K. The UPF-low components (K2 MT2, OR 0.68; K4 MT1, OR 0.63; K10 MT2, OR 0.62 for Q4 vs Q1 of UPF % energy) are Phocaeicola_A-Faecalibacterium communities whose markers are uncultured Oscillospirales / Clostridia genera - PeH17, SFMI01, RUG13077, CAG-273, Avispirillum, SFLA01, Angelakisella, Limivicinus, Hominicoprocola (log2FC +5.7 to +7.3) - with 159-178 enriched genera each and only 2-3 depleted. The UPF-high components (K2 MT1, OR 1.46; K10 MT3, OR 1.60) are Phocaeicola_A-Bacteroides_H communities, Prevotella-poor, with few enriched genera (3 and 10) - Ruminococcus_B (+2.3 / +3.1), Otoolea, Eggerthella, Enterocloster, Blautia_A_141780, Thomasclavelia, Lawsonibacter - and 150-178 depleted genera, the Oscillospirales markers above foremost. The noabx branch (12,238 samples, 272 genera) reproduces this with the component labels swapped at K = 10 (MT2 UPF-high, OR 1.82: Ruminococcus_B +3.0, Phocaeicola_A, Enterocloster, Bacteroides_H, Blautia_A_141780, Alitiscatomonas, Otoolea; MT3 UPF-low, OR 0.48: PeH17 +7.4, SFMI01, RUG13077, Avispirillum, CAG-273, SFLA01, Angelakisella), as does noabx-all (15,478 samples; K10 MT3 UPF-high OR 2.10, MT2 UPF-low OR 0.46). Recomputing step 26's own grouping (the final microbiotype) with the step-34 code reproduced its log2FC table exactly (Spearman rho 1.000000, max |difference| 3.1e-06 over 552 genus-type pairs in the primary cohort). Full ranked lists are in bugs_list_K2/K4/K10.md and bugs_list_phenograph.md; the composition label and UPF direction of every component are in component_labels.csv; the discriminating genera are drawn in heatmap_log2fc_<clustering>.png (all under `metadata/2026-12-14-34-microbiotype-genus-signatures/`; script `scp/2026-12-14-34-microbiotype-genus-signatures/main.py`) [34].

### Participant flow (step 35)

Participant flow is summarised in CONSORT-style diagrams drawn from the step reports [35]: for the AGP primary cohort, the 42,464 registered kits of the Qiita export were reduced to 36,586 sequenced samples [2], 31,816 human samples with a participant ID [3], 27,205 stool samples [4], 12,100 samples passing the healthy-subset rules [5], 11,035 with at least 1,250 reads in the Deblur table [7], 9,721 one-per-participant samples [9], 9,313 adults [11] and 9,127 samples with at least 1,250 non-bloom reads [17], of which 2,576 had an FFQ and 2,455 a UPF share of energy [24.3]; the sensitivity branches apply only the antibiotic rule (17,437 stool samples) and reach 12,238 (noabx) and 15,478 samples of 13,470 participants (noabx-all) [17]. For the melanoma cohorts the diagram follows sequenced runs to distinct stools, one earliest stool per patient, responder-labelled patients (UPMC adjuvant 62 of 67, UPMC advanced 135 of 140, PRIMM 161, MD Anderson 16S 293 of 481, WGS 167 of 192) and placement on the AGP reference (all patients) [cohort-comparison 1, 2]. The diagrams are `metadata/2026-12-14-35-participant-flow/participant_flow_*.png`; every box is listed with its source report in `participant_flow.csv`.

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
test (ii). Run 2 sharpens it: in the primary cohort the K = 2 split of the map carries a 1.46 / 0.68 odds ratio for the UPF extremes and in the no-antibiotic cohorts the same split carries 1.6 / 0.6 (step 29) - a graded shift of the whole gradient, not a UPF-defined island. Steps 30-33 quantify the same thing without clusters: UPF % energy explains 0.13-0.46% of community distance after covariates (smaller than collection year), lowers every alpha-diversity metric (about -3 observed ASVs per 10 % of energy), shifts 97 of 276 genera (Bifidobacterium up; Oscillospirales / Lachnospiraceae genera down, the same genera that rise with HEI) and leaves the five Frioux enterosignatures unassociated with diet once the FFQ instrument is accounted for.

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
reproduces the earlier sample set. Outcome (2026-12-13, reviewed key): on `noabx` the per-cluster test recovers two diet-shifted clusters at every K (K = 10: OR 1.82 and 0.48; the earlier 1.88 and 0.53), on `noabx-all` it recovers them with OR 2.10 and 0.46 at K = 10 (global p 2.6e-10) and a diet-aligned K* = 8 with a UPF-high (OR 1.52) and a UPF-low (0.55) type, and in the healthy primary cohort the same two communities are detectable with odds ratios of about 1.5 and 0.65 - the earlier finding is reproduced and shown to be weaker, not absent, under the stricter cohort rule.

**Reviewed NOVA key and the snapshot (2026-12-13).** The study team's review of the 45 Nov2022-only NOVA assignments changed ten mexico-V5 items (steps 14.3 / 24.3); V4 and V5 are unchanged, 11% of mexico-V5 respondents change UPF quartile. Steps 25-33 were re-run on the reviewed table in the three trees (`tail-chain3.sbatch`) and every step 25-33 number in this document is from that run; the pre-review reports of steps 25-29 are in `metadata/pre-tail-chain3-snapshot-20261213-2022/` of each tree. The review changed labels at the margin of the pre-registered 1.5-fold rule (primary: MT2 and MT5 become UPF-low, 2,179 samples, validation-half p 0.29; `noabx`: MT5 joins MT3 as UPF-low) and moved step-29 odds ratios by <= 0.02; no conclusion changed. For the manuscript, state that the merge labels are rule outputs at a threshold and quote the validation-half tests and the step-29 per-cluster odds ratios as the evidence.

- Comparability: cohort rules, bloom filter, 1,250-read depth and one-sample-per-participant follow
  McDonald et al. 2018; taxonomy/phylogeny are Greengenes2 2024.09 instead of Greengenes 13_8.
- Limitations to state: self-selected, health-aware cohort (low UPF intake); FFQ bundles force one
  NOVA call per food group (sensitivity variants reported); room-temperature shipping (bloom % kept as
  covariate); no quantitative cell counts; rarefaction to 1,250 reads limits richness resolution
  (sensitivity depth planned); mexico-V5 NOVA assignments were made by the study team for 45 items (reviewed 2026-12-13; one open item, review_id 32).

## Appendix - how McCulloch et al. 2022 defined microbiotypes, and how this project does

Built 2026-12-13 from the paper's Methods and Fig. 6 and from this project's step reports; the method references in the last column were verified against CrossRef on 2026-12-13 (scp/reference/references_verified.csv); entries without a resolvable DOI are marked [unverified].

| | McCulloch et al. 2022 (Nat Med 28:545), Fig. 6 / Methods p. 14 | This project (AGP-analysis run 2, steps 1-33, reviewed key; cohort-comparison steps 1-4 in `../AGP-other-cohort-comparison/`)  | Method references (verified against CrossRef 2026-12-13 unless marked [unverified]) |
|---|---|---|---|
| **Question asked of the AGP map** | which clusters hold more responders than non-responders (outcome) | which clusters hold more UPF-Q4 than Q1 respondents (diet); outcome comes later, per melanoma cohort, on the same map | Enterotypes / community types as units: Arumugam 2011 Nature 473:174; Costea 2018 Nat Microbiol 3:8 (continuum vs types); Knights 2014 Cell Host Microbe 16:433 |
| **AGP samples** | ~7,000 stool samples, >= 5,000 reads, read 1 only; no health or one-per-participant rule reported | primary: 9,127 healthy adults, one per participant (BMI 18.5-30, no IBD/diabetes/antibiotics); sensitivity `noabx` 12,238 (antibiotic rule only); `noabx-all` 15,478 (every no-antibiotic stool sample, all ages) | McDonald 2018 mSystems 3:e00031-18 (AGP cohort rules: 1,250 reads, blooms, one sample per participant); Gonzalez 2018 Nat Methods 15:796 (Qiita) |
| **Patient samples in the map** | pooled into the clustering (4 melanoma 16S cohorts + AGP clustered together) | never pooled: cohorts are placed on the saved AGP t-UMAP model and assigned to the saved DMM fit ("transfer a model, never pool features") | model transfer vs pooling: Gibbons 2018 PLoS Comput Biol 14:e1006102 (batch effects in meta-analysis); Ma 2022 Genome Biol 23:208 (MMUPHin) |
| **Sequence processing** | Deblur for bloom correction; unique sequences with > 10 reads as reference; bwa mapping; RDP (mothur) taxonomy of each cluster's most abundant sequence | Qiita Deblur 150-nt ASVs; Amir 2017 bloom ASVs removed (top 10); >= 1,250 non-bloom reads; Greengenes2 2024.09 tips and taxonomy; rarefaction only for alpha/beta | Amir 2017 mSystems 2:e00191-16 (Deblur); Amir 2017 mSystems 2:e00199-16 (bloom correction); McDonald 2024 Nat Biotechnol 42:715 (Greengenes2); Li & Durbin 2009 Bioinformatics 25:1754 (bwa); Wang 2007 AEM 73:5261 (RDP); Schloss 2009 AEM 75:7537 (mothur) |
| **Feature level clustered** | unique sequences (sub-genus) | genus (level 6 of GG2): 276 lineages with prevalence >= 10 % (+ "other") for DMM; log2(ppm + 1) of all genera for t-UMAP / Phenograph | McDonald 2024 Nat Biotechnol 42:715 (GG2 taxonomy, 16S-shotgun namespace); Zhu 2019 Nat Commun 10:5477 (WoL); Zhu 2022 mSystems 7:e00167-22 (Woltka) |
| **Embedding** | t-SNE (display) | uwot t-UMAP (n_neighbors 15, spca init, seed 2138 - the JAMS_BW settings), model saved for projecting cohorts | van der Maaten & Hinton 2008 JMLR 9:2579 (t-SNE) [unverified]; McInnes 2018 arXiv:1802.03426 (UMAP; uwot implements it); Trinchieri lab JAMS_BW (GitHub johnmcculloch/JAMS_BW) for the tumap settings [unverified] |
| **Clustering algorithm** | PhenoGraph R v0.99.1 (kNN graph + Louvain); k not reported (JAMS default k = 30) | two: Dirichlet-multinomial mixtures (K = 1..10, Laplace, bootstrap ARI) and PhenoGraph k = 30 on the same samples | Levine 2015 Cell 162:184 (PhenoGraph); Blondel 2008 J Stat Mech P10008 (Louvain); Holmes 2012 PLoS ONE 7:e30126 (Dirichlet-multinomial mixtures) |
| **Number of clusters** | 27 "tentative microbiotypes" - an algorithm output, not tuned | varied deliberately, "less to more": DMM K = 2..10; PhenoGraph returns 10-11 | Holmes 2012 PLoS ONE 7:e30126 (Laplace approximation for K); Ding & Schloss 2014 Nature 509:357 (DMM community types in HMP); Koren 2013 PLoS Comput Biol 9:e1002863 (clustering strength depends on method) |
| **Merge into types** | OR of R vs NR per cluster; random-effects model (R `meta` 5.1-1, Poisson SDs) for uniformity; manual merge into 4 superclusters (Favorable 1 OR 2.75, Favorable 2 1.19, Unfavorable 1 0.75, Unfavorable 2 0.70) | OR of UPF Q4 vs Q1 per cluster; rule-based merge (OR >= 1.5 / <= 1/1.5 -> UPF-high / UPF-low / neutral) chosen on a selection half and reported on a validation half (step 25); plus the per-cluster Fisher + BH + CMH test on every clustering (step 29) | DerSimonian & Laird 1986 Control Clin Trials 7:177 (random-effects model); Balduzzi 2019 Evid Based Ment Health 22:153 (R meta); Woolf 1955 Ann Hum Genet 19:251 (log-OR CI) |
| **Per-cluster test** | OR with random-effects heterogeneity; no multiple-testing or stratification reported | Fisher exact, Woolf CI, Wilson CI of the Q4 share, Benjamini-Hochberg across clusters, CMH stratified on FFQ protocol and on collection-year bin, Breslow-Day homogeneity | Fisher 1935 J R Stat Soc 98:39; Benjamini & Hochberg 1995 J R Stat Soc B 57:289; Cochran 1954 Biometrics 10:417 and Mantel & Haenszel 1959 J Natl Cancer Inst 22:719 (CMH); Breslow & Day 1980 IARC Sci Publ 32 (homogeneity) [unverified]; Wilson 1927 JASA 22:209 (proportion CI) |
| **Confounders handled** | geography discussed (microbiotypes unevenly distributed across US states); batch handled only in the ML part (ComBat) | collection year, bloom %, depth as covariates (steps 22, 25); FFQ protocol (V4 / V5 / mexico-V5) as stratum and covariate; quartiles cut within protocol | Anderson 2001 Austral Ecol 26:32 (PERMANOVA); Oksanen et al. vegan (adonis2); Amir 2017 mSystems 2:e00199-16 (blooms); Kristal 2014 J Acad Nutr Diet 114:613 (VioScreen instrument) |
| **Validation** | none for the clustering; ML validated leave-one-cohort-out | split-half selection / validation for the K rule; 50-bootstrap ARI for DMM stability; PAM / prediction-strength cross-check; two sensitivity cohorts run through identical code | Tibshirani & Walther 2005 J Comput Graph Stat 14:511 (prediction strength); Kaufman & Rousseeuw 1990 (PAM); Hubert & Arabie 1985 J Classif 2:193 (adjusted Rand index); Rousseeuw 1987 J Comput Appl Math 20:53 (silhouette) |
| **Diet** | not used | NOVA UPF share (% energy, % weight, with / without beverages; 546-item key for all VioScreen protocols) and HEI-2010 with 12 components; HEI held out as an independent check of UPF-defined types | Monteiro 2019 Public Health Nutr 22:936 (NOVA); Martinez Steele 2023 Nat Food 4:445 (NOVA best practices); Guenther 2013 J Acad Nutr Diet 113:569 (HEI-2010); Kristal 2014 J Acad Nutr Diet 114:613 (VioScreen) |
| **Taxa behind the types** | LEfSe / ANOVA on superclusters | MWU + geometric-mean log2FC per type (JAMS style, step 26); drivers per DMM component (step 23) | Segata 2011 Genome Biol 12:R60 (LEfSe); Mann & Whitney 1947 Ann Math Stat 18:50; JAMS_BW (geometric-mean log2 fold change, gtools::foldchange2logratio) [unverified] |
| **Outcome analysis (cohort-comparison steps 1-4, 2026-12-14)** | per-cluster OR of response pooled across cohorts | per-component and per-UPF-direction OR within each cohort (UPMC adjuvant, UPMC advanced, PRIMM, MD Anderson 16S and WGS) and DerSimonian-Laird random-effects meta-analysis across cohorts; MMUPHin batch adjustment and discrete-structure check; leave-one-cohort-out random forest (sklearn) on CLR genus features instead of the full caret sequence; 16S/WGS calibration on 191 paired stools - see `../AGP-other-cohort-comparison/METHODS_AND_RESULTS.md` | Johnson 2007 Biostatistics 8:118 (ComBat); Kuhn 2008 J Stat Softw 28:5 (caret); Breiman 2001 Mach Learn 45:5 (random forest); Lloyd 1982 IEEE Trans Inf Theory 28:129 (k-means); DerSimonian & Laird 1986 (meta-analysis); Ma 2022 Genome Biol 23:208 (MMUPHin) |
| **Result so far** | 27 clusters -> 4 superclusters with ORs 0.70-2.75 for response | `noabx`: two or three diet-shifted clusters at every K (K = 10: OR 1.82 / 0.48 / 0.62, 62 % / 34 % / 39 % Q4), on the left-right axis of the map; `noabx-all`: OR 2.10 / 0.46 at K = 10, K* = 8 with a UPF-high (1.52) and a UPF-low (0.55) type; primary (healthy) cohort: the same two communities at OR 1.60 / 0.62 (K = 10) and 1.46 / 0.68 (K = 2), a UPF-low merge (MT2 + MT5) that the validation half does not confirm (p 0.29), no UPF-high type; outcome side: cohort-comparison steps 1-4 find no response enrichment in UPF-depleted components (pooled OR 1.17-1.22 at K = 2 / 4 in cohort set S1) | Spencer 2021 Science 374:1632 and Lee 2022 Nat Med 28:535 (diet / fibre and PD-1 response in melanoma: the outcome side this maps onto) |

References are given as author-year-journal pointers; all were checked against CrossRef on 2026-12-13 and the full verified entries (with DOIs) are in the References section below and in scp/reference/references_verified.md.

## References

(References were verified against CrossRef on 2026-12-13 by the Citations track - see `scp/reference/references_verified.{csv,md}`: 51 entries matched on first author, year and journal/title, 1 more (UMAP) resolved through the arXiv API, 2 corrected relative to the memory-written list (Greengenes2 volume/pages added, 42(5):715-718; Woltka article number e01167-21 -> e00167-22), and 3 without a resolvable DOI flagged [unverified]. OpenAlex was not consulted. Two entries added on 2026-12-14 for steps 32-33 (Aitchison 1982, Frioux 2023) were verified against CrossRef the same way and are marked.)

### Cited in Methods and Results

- Frioux C, Ansorge R, Özkurt E, et al. Enterosignatures define common bacterial guilds in the human gut microbiome. Cell Host & Microbe 2023;31(7):1111-1125.e6. https://doi.org/10.1016/j.chom.2023.05.024 (verified against CrossRef 2026-12-14)
- Aitchison J. The Statistical Analysis of Compositional Data. Journal of the Royal Statistical Society: Series B (Methodological) 1982;44(2):139-160. https://doi.org/10.1111/j.2517-6161.1982.tb01195.x (CLR transform of step 32; verified against CrossRef 2026-12-14)

- McDonald D, Hyde E, Debelius JW, et al. American Gut: an Open Platform for Citizen Science Microbiome Research. mSystems 2018;3(3):e00031-18. https://doi.org/10.1128/msystems.00031-18
- Amir A, McDonald D, Navas-Molina JA, et al. Correcting for Microbial Blooms in Fecal Samples during Room-Temperature Shipping. mSystems 2017;2(2):e00199-16. https://doi.org/10.1128/msystems.00199-16
- Amir A, McDonald D, Navas-Molina JA, et al. Deblur Rapidly Resolves Single-Nucleotide Community Sequence Patterns. mSystems 2017;2(2):e00191-16. https://doi.org/10.1128/msystems.00191-16
- McDonald D, Jiang Y, Balaban M, et al. Greengenes2 unifies microbial data in a single reference tree. Nature Biotechnology 2024;42(5):715-718. https://doi.org/10.1038/s41587-023-01845-1
- Monteiro CA, Cannon G, Levy RB, et al. Ultra-processed foods: what they are and how to identify them. Public Health Nutrition 2019;22(5):936-941. https://doi.org/10.1017/s1368980018003762
- Martínez Steele E, Baraldi LG, Louzada MLC, et al. Ultra-processed foods and added sugars in the US diet: evidence from a nationally representative cross-sectional study. BMJ Open 2016;6(3):e009892. https://doi.org/10.1136/bmjopen-2015-009892
- Juul F, Parekh N, Martinez-Steele E, et al. Ultra-processed food consumption among US adults from 2001 to 2018. The American Journal of Clinical Nutrition 2022;115(1):211-221. https://doi.org/10.1093/ajcn/nqab305
- Steele EM, O’Connor LE, Juul F, et al. Identifying and Estimating Ultraprocessed Food Intake in the US NHANES According to the Nova Classification System of Food Processing. The Journal of Nutrition 2023;153(1):225-241. https://doi.org/10.1016/j.tjnut.2022.09.001
- Bolyen E, Rideout JR, Dillon MR, et al. Reproducible, interactive, scalable and extensible microbiome data science using QIIME 2. Nature Biotechnology 2019;37(8):852-857. https://doi.org/10.1038/s41587-019-0209-9
- Holmes I, Harris K, Quince C. Dirichlet Multinomial Mixtures: Generative Models for Microbial Metagenomics. PLoS ONE 2012;7(2):e30126. https://doi.org/10.1371/journal.pone.0030126
- Ding T, Schloss PD. Dynamics and associations of microbial community types across the human body. Nature 2014;509(7500):357-360. https://doi.org/10.1038/nature13178
- Arumugam M, Raes J, Pelletier E, et al. Enterotypes of the human gut microbiome. Nature 2011;473(7346):174-180. https://doi.org/10.1038/nature09944
- McCulloch JA, Davar D, Rodrigues RR, et al. Intestinal microbiota signatures of clinical response and immune-related adverse events in melanoma patients treated with anti-PD-1. Nature Medicine 2022;28(3):545-556. https://doi.org/10.1038/s41591-022-01698-2
- Guenther PM, Casavale KO, Reedy J, et al. Update of the Healthy Eating Index: HEI-2010. Journal of the Academy of Nutrition and Dietetics 2013;113(4):569-580. https://doi.org/10.1016/j.jand.2012.12.016
- Levine JH, Simonds EF, Bendall SC, et al. Data-Driven Phenotypic Dissection of AML Reveals Progenitor-like Cells that Correlate with Prognosis. Cell 2015;162(1):184-197. https://doi.org/10.1016/j.cell.2015.05.047
- Ma S, Shungin D, Mallick H, et al. Population structure discovery in meta-analyzed microbial communities and inflammatory bowel disease using MMUPHin. Genome Biology 2022;23(1):208. https://doi.org/10.1186/s13059-022-02753-4

### Method references cited in the Appendix table

- Anderson MJ. A new method for non‐parametric multivariate analysis of variance. Austral Ecology 2001;26(1):32-46. https://doi.org/10.1111/j.1442-9993.2001.01070.pp.x
- Balduzzi S, Rücker G, Schwarzer G. How to perform a meta-analysis with R: a practical tutorial. Evidence Based Mental Health 2019;22(4):153-160. https://doi.org/10.1136/ebmental-2019-300117
- Benjamini Y, Hochberg Y. Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing. Journal of the Royal Statistical Society Series B: Statistical Methodology 1995;57(1):289-300. https://doi.org/10.1111/j.2517-6161.1995.tb02031.x
- Blondel VD, Guillaume JL, Lambiotte R, et al. Fast unfolding of communities in large networks. Journal of Statistical Mechanics: Theory and Experiment 2008;2008(10):P10008. https://doi.org/10.1088/1742-5468/2008/10/p10008
- Breiman L. Random Forests. Machine Learning 2001;45(1):5-32. https://doi.org/10.1023/a:1010933404324
- Breslow NE, Day NE. Statistical methods in cancer research. Volume I - The analysis of case-control studies. IARC Scientific Publications No. 32, Lyon: International Agency for Research on Cancer; 1980. [unverified - book, no DOI found]
- Cochran WG. Some Methods for Strengthening the Common χ 2 Tests. Biometrics 1954;10(4):417. https://doi.org/10.2307/3001616
- Costea PI, Hildebrand F, Arumugam M, et al. Enterotypes in the landscape of gut microbial community composition. Nature Microbiology 2018;3(1):8-16. https://doi.org/10.1038/s41564-017-0072-8
- DerSimonian R, Laird N. Meta-analysis in clinical trials. Controlled Clinical Trials 1986;7(3):177-188. https://doi.org/10.1016/0197-2456(86)90046-2
- Fisher RA. The Logic of Inductive Inference. Journal of the Royal Statistical Society 1935;98(1):39. https://doi.org/10.2307/2342435
- Gibbons SM, Duvallet C, Alm EJ. Correcting for batch effects in case-control microbiome studies. PLOS Computational Biology 2018;14(4):e1006102. https://doi.org/10.1371/journal.pcbi.1006102
- Gonzalez A, Navas-Molina JA, Kosciolek T, et al. Qiita: rapid, web-enabled microbiome meta-analysis. Nature Methods 2018;15(10):796-798. https://doi.org/10.1038/s41592-018-0141-9
- Hubert L, Arabie P. Comparing partitions. Journal of Classification 1985;2(1):193-218. https://doi.org/10.1007/bf01908075
- Johnson WE, Li C, Rabinovic A. Adjusting batch effects in microarray expression data using empirical Bayes methods. Biostatistics 2007;8(1):118-127. https://doi.org/10.1093/biostatistics/kxj037
- Kaufman L, Rousseeuw PJ. Finding Groups in Data: An Introduction to Cluster Analysis. Wiley Series in Probability and Statistics. Hoboken, NJ: John Wiley & Sons; 1990. https://doi.org/10.1002/9780470316801
- Knights D, Ward TL, McKinlay CE, et al. Rethinking “Enterotypes”. Cell Host & Microbe 2014;16(4):433-437. https://doi.org/10.1016/j.chom.2014.09.013
- Koren O, Knights D, Gonzalez A, et al. A Guide to Enterotypes across the Human Body: Meta-Analysis of Microbial Community Structures in Human Microbiome Datasets. PLoS Computational Biology 2013;9(1):e1002863. https://doi.org/10.1371/journal.pcbi.1002863
- Kristal AR, Kolar AS, Fisher JL, et al. Evaluation of Web-Based, Self-Administered, Graphical Food Frequency Questionnaire. Journal of the Academy of Nutrition and Dietetics 2014;114(4):613-621. https://doi.org/10.1016/j.jand.2013.11.017
- Kuhn M. Building Predictive Models in R Using the caret Package. Journal of Statistical Software 2008;28(5). https://doi.org/10.18637/jss.v028.i05
- Lee KA, Thomas AM, Bolte LA, et al. Cross-cohort gut microbiome associations with immune checkpoint inhibitor response in advanced melanoma. Nature Medicine 2022;28(3):535-544. https://doi.org/10.1038/s41591-022-01695-5
- Li H, Durbin R. Fast and accurate short read alignment with Burrows–Wheeler transform. Bioinformatics 2009;25(14):1754-1760. https://doi.org/10.1093/bioinformatics/btp324
- Lloyd S. Least squares quantization in PCM. IEEE Transactions on Information Theory 1982;28(2):129-137. https://doi.org/10.1109/tit.1982.1056489
- Mann HB, Whitney DR. On a Test of Whether one of Two Random Variables is Stochastically Larger than the Other. The Annals of Mathematical Statistics 1947;18(1):50-60. https://doi.org/10.1214/aoms/1177730491
- Mantel N, Haenszel W. Statistical Aspects of the Analysis of Data From Retrospective Studies of Disease. J Natl Cancer Inst 1959;22(4):719. https://doi.org/10.1093/jnci/22.4.719
- Martinez-Steele E, Khandpur N, Batis C, et al. Best practices for applying the Nova food classification system. Nature Food 2023;4(6):445-448. https://doi.org/10.1038/s43016-023-00779-w
- McCulloch JA. JAMS_BW (Just A Microbiology System) - R package. GitHub, https://github.com/johnmcculloch/JAMS_BW [unverified - software, no DOI]
- McInnes L, Healy J, Melville J. UMAP: Uniform Manifold Approximation and Projection for Dimension Reduction. arXiv 2018;arXiv:1802.03426. https://doi.org/10.48550/arXiv.1802.03426
- Oksanen J, Simpson GL, Blanchet FG, et al. vegan: Community Ecology Package. CRAN. https://doi.org/10.32614/CRAN.package.vegan
- Rousseeuw PJ. Silhouettes: A graphical aid to the interpretation and validation of cluster analysis. Journal of Computational and Applied Mathematics 1987;20:53-65. https://doi.org/10.1016/0377-0427(87)90125-7
- Schloss PD, Westcott SL, Ryabin T, et al. Introducing mothur: Open-Source, Platform-Independent, Community-Supported Software for Describing and Comparing Microbial Communities. Applied and Environmental Microbiology 2009;75(23):7537-7541. https://doi.org/10.1128/aem.01541-09
- Segata N, Izard J, Waldron L, et al. Metagenomic biomarker discovery and explanation. Genome Biology 2011;12(6):R60. https://doi.org/10.1186/gb-2011-12-6-r60
- Spencer CN, McQuade JL, Gopalakrishnan V, et al. Dietary fiber and probiotics influence the gut microbiome and melanoma immunotherapy response. Science 2021;374(6575):1632-1640. https://doi.org/10.1126/science.aaz7015
- Tibshirani R, Walther G. Cluster Validation by Prediction Strength. Journal of Computational and Graphical Statistics 2005;14(3):511-528. https://doi.org/10.1198/106186005x59243
- van der Maaten L, Hinton G. Visualizing data using t-SNE. J Mach Learn Res 2008;9:2579-2605. [unverified - JMLR not indexed in CrossRef, no DOI]
- Wang Q, Garrity GM, Tiedje JM, et al. Naïve Bayesian Classifier for Rapid Assignment of rRNA Sequences into the New Bacterial Taxonomy. Applied and Environmental Microbiology 2007;73(16):5261-5267. https://doi.org/10.1128/aem.00062-07
- Wilson EB. Probable Inference, the Law of Succession, and Statistical Inference. Journal of the American Statistical Association 1927;22(158):209-212. https://doi.org/10.1080/01621459.1927.10502953
- Woolf B. On estimating the relation between blood group and disease. Annals of Human Genetics 1955;19(4):251-253. https://doi.org/10.1111/j.1469-1809.1955.tb01348.x
- Zhu Q, Huang S, Gonzalez A, et al. Phylogeny-Aware Analysis of Metagenome Community Ecology Based on Matched Reference Genomes while Bypassing Taxonomy. mSystems 2022;7(2):e00167-22. https://doi.org/10.1128/msystems.00167-22
- Zhu Q, Mai U, Pfeiffer W, et al. Phylogenomics of 10,575 genomes reveals evolutionary proximity between domains Bacteria and Archaea. Nature Communications 2019;10(1):5477. https://doi.org/10.1038/s41467-019-13443-4
