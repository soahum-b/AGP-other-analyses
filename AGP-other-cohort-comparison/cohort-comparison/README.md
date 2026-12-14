# cohort-comparison

Cluster: `/ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/`   Local mirror: `~/Projects/AGP/AGP-other-cohort-comparison/cohort-comparison/`

Phase 2 of the AGP project: the melanoma immunotherapy cohorts (UPMC adjuvant, UPMC advanced, PRIMM; MD Anderson when its
step-4/step-6 tables exist) are placed on the AGP reference built in `AGP-analysis` (step-23 DMM microbiotypes, step-26
t-UMAP, step-25 UPF labels, step-29 UPF directions) and response is tested within each cohort and pooled across cohorts.
Rule carried over: the AGP structure is **transferred** (saved fits, saved uwot model), never refit on or pooled with
patient data; AGP samples never enter a model together with patient samples.

Conventions as in `../README.md`: `scp/<date>-<n>-<name>/main.py` run from inside its folder (here always via
`sbatch run.sbatch`), outputs in `metadata/<same name>/` with `report.md`, `variable_codebook.md/.csv`, `commands.sh`,
`notes_for_docs.md`; `scp/lib -> ../../lib`. Patient-level tables (`assignments_*.csv`, `tumap_cohorts.csv`,
`mmuphin/genus_merged_adjusted.csv`, `mmuphin/pcoa_before_after.csv`, `work/`) stay on the cluster.

## Sample set

One sample per patient = the earliest stool (each cohort's step-6 `baseline_sample.tsv`: representative run, window
flags). **All patients are used regardless of timing relative to treatment start** (user decision 2026-12-13); the
strict pre-treatment set (`baseline_strict`, stool <= 0 d: 3 adjuvant, 16 advanced; PRIMM undated; MD Anderson one
deposited stool per patient, coded missing = not assessable) is a sensitivity row. Responder = the source definition:
UPMC adjuvant and advanced PI-adjudicated responder (step 5.2; 48 R / 14 NR and 86 / 49), PRIMM `Study_Clin_Response`
(91 / 70), MD Anderson deposited response (16S 193 / 100; WGS 106 / 61). MD Anderson enters as two cohorts,
**MDAnderson-16S** (481 patients, 16S V4 Deblur/GG2 - the AGP assay) and **MDAnderson-WGS** (192 runs,
WoLr2/Woltka/GG2), via the symlink trees `MDAnderson-16S-analysis/` and `MDAnderson-WGS-analysis/`; 191 patients have
the same stool in both and are the calibration set of step 4. The parent `MDAnderson-analysis/` tree is not a cohort.

## Steps

| step | decision / action | output |
|---|---|---|
| `2026-12-14-1-assign-to-agp-reference` | GG2 genus counts -> AGP step-23 feature sets (primary 276 + other, noabx 272 + other); DMM posteriors under the saved fits at K = 2, 4, 8, 10 (`DirichletMultinomial::predict`; counts rescaled to the AGP median depth, native depth / multinomial re-draws / JSD nearest centroid as robustness); log2(ppm+1) -> saved step-26 uwot t-UMAP; UPF-pole score | `assignments_*.csv` (cluster), `component_shares.csv`, `capture_fraction.csv`, `depth_sensitivity.csv`, `composition_vs_agp_chisq.csv`, `upf_pole_summary.csv`, `fig_tumap_cohorts.png`, `fig_component_shares.png`, report |
| `2026-12-14-2-response-by-microbiotype` | per cohort OR (Woolf CI, Fisher p) of response per component, per step-29 UPF direction (K = 2, 4, 10), per step-25 label (formable in MDAnderson-16S only) and per UPF-pole score; DerSimonian-Laird meta (= metafor); PFS Cox; strict-baseline sensitivity; forest plots; McCulloch 2022 comparison | `or_per_cohort.csv`, `meta_random_effects.csv`, `pole_logistic.csv`, `pfs_cox.csv`, `fig_forest_*.png`, report |
| `2026-12-14-3-mmuphin-and-ml` | MMUPHin 1.22.0 `adjust_batch` (batch = cohort) on the merged genus table (2,757 genera with prevalence >= 10%, 1,041 patients), PERMANOVA before/after, `discrete_discover` K = 2..10 (adjusted and unadjusted); leave-one-cohort-out random forest on CLR genera (unadjusted, MMUPHin-adjusted, AGP feature set; sibling MD Anderson assay never in training), within-cohort CV, impurity importance | `mmuphin/*.csv`, `loco_auc.csv`, `within_cohort_cv_auc.csv`, `rf_importance_top.csv`, `fig_pcoa_before_after.png`, `fig_discrete_structure.png`, `fig_loco_roc.png`, report |
| `2026-12-14-4-assay-calibration` | 191 same-stool 16S / WGS pairs (MD Anderson): agreement of the assigned AGP component (percent, kappa, cross-tabs), t-UMAP displacement vs random AGP pairs and nearest-AGP-neighbour distances, component shares of paired 16S / paired WGS / pooled shotgun cohorts vs AGP with the edge-share decomposition (cohort part vs assay part), verdict; DL meta of the step-2 ORs by cohort set (S0 shotgun, S1 + MDAnderson-16S, S2 + MDAnderson-WGS, S3 all five) incl. the continuous pole score | `agreement_by_K.csv`, `crosstab_*.csv`, `tumap_displacement.csv`, `component_shares_by_assay.csv`, `edge_share_by_group.csv`, `verdict_by_K.csv`, `meta_by_cohort_set.csv`, `pole_continuous_by_cohort_set.csv`, `fig_pairs_tumap.png`, `fig_shares_by_assay.png`, `fig_agreement.png`, report; `pairs_assignments.csv` cluster only |

Run order (each step reads the previous steps' `metadata/`; `lib/rerun_after_adjudication.sh` chains 1 -> 2 -> 3 with `afterok`; step 4 needs 1 and 2):
```
cd /ix1/ddavar/AGP/AGP-other-cohort-comparison/cohort-comparison/scp
(cd 2026-12-14-1-assign-to-agp-reference && sbatch run.sbatch)   # ~3 min, 4 CPU / 32 GB
(cd 2026-12-14-2-response-by-microbiotype && sbatch run.sbatch)   # < 1 min
(cd 2026-12-14-3-mmuphin-and-ml && sbatch run.sbatch)             # ~60 min with five cohorts, 8 CPU / 32 GB
(cd 2026-12-14-4-assay-calibration && sbatch run.sbatch)          # < 1 min
```
Final runs of 2026-12-14: cc1-assign 12508716, cc2-response 12508717, cc3-mmuphin-ml 12508718, cc4-calibration 12508782.

## Results so far (numbers from `metadata/<step>/report.md`)

**Step 1 (assignment).** 67 + 140 + 161 + 481 + 192 = 1,041 patients placed; the AGP feature set captures a median 95.7-96.2% of genus reads in the shotgun cohorts and 99.4% in MD Anderson 16S (AGP 98.5%). The rescaled-depth assignment agrees with multinomial re-draws at AGP depth in > 90% of patients but with the native-depth argmax in only a quarter to three quarters. Composition differs from AGP at every K >= 4; at primary K = 10 the shotgun cohorts sit in MT6 + MT7 (UPMC adjuvant 71.7%, advanced 75.0%, PRIMM 75.8%, MD Anderson WGS 54.1% vs 17.7% of AGP) while MD Anderson 16S spreads over MT3 / MT6 / MT9 / MT7 (27 / 18 / 17 / 15%). In the noabx step-25 labels (UPF-high = MT2, UPF-low = MT3 + MT5), no UPMC adjuvant, UPMC advanced or PRIMM patient falls in MT2 (UPF-high) and only 9 of them in UPF-low (UPMC adjuvant 1, PRIMM 8); MD Anderson WGS has 9 patients in MT2 and 0 in UPF-low; MD Anderson 16S populates both (MT2 115 patients, 23.9% vs 13.4% of AGP; UPF-low 16), so the step-25 UPF-low vs UPF-high contrast can be formed in MDAnderson-16S only (step 2: OR 0.57, 0.12-2.78, 4/7 vs 49/70; in MDAnderson-WGS the UPF-low cell is empty, 0/0 vs 6/9); the UPF-pole score (log-evidence difference between the MT3 and MT2 prototypes) is the continuous substitute everywhere.

**Step 2 (response).** Labelled 62 / 135 / 161 / 293 / 167. Across all five cohorts (MD Anderson counted by both assays) response is not enriched in UPF-depleted communities: pooled OR 1.21 (0.88-1.66) at K = 2, 1.16 (0.83-1.62) at K = 4, 1.10 (0.75-1.63) at K = 10; dichotomised pole score 1.29 (0.94-1.76). Six of 58 meta-analyses reach nominal p < 0.05 (largest: primary K8 MT6 0.59, 0.37-0.94, n = 89; primary K10 MT1 1.64, 1.06-2.54, n = 130), none surviving the number of tests. PFS: pooled HR 0.32-1.19, all p > 0.26.

**Step 3 (MMUPHin, ML).** With 16S and shotgun cohorts in one table adjust_batch leaves a cohort/assay effect (PERMANOVA R2 0.187 -> 0.043, p = 0.001; three shotgun cohorts alone: 0.072 -> 0.004); response R2 0.002 before and after. discrete_discover: prediction strength 0.60-0.84 at K = 2, < 0.55 at every K >= 3 - no supported discrete structure, as in McCulloch 2022. LOCO random forest AUC at chance in every cohort (0.45-0.53 unadjusted; 0.46-0.61 adjusted; 0.43-0.53 AGP feature set); the 0.80 seen for held-out UPMC adjuvant with three shotgun cohorts disappears once MD Anderson is in the training set.

**Step 4 (assay calibration).** The two assays of the same stool receive the same AGP component in 86.9% of pairs at K = 2 (kappa 0.70), 68.6% at K = 4 (0.54), 49.2% at K = 8 (0.37), 40.8% at K = 10 (0.30), with systematic shifts (16S MT3 -> WGS MT1, 16S MT9 -> WGS MT7); the median t-UMAP displacement is 3.22, 87% of a random AGP-AGP distance, although both points lie on the AGP manifold (nearest-AGP-neighbour 0.04). Edge share (components where pooled UPMC + PRIMM exceed 2x AGP; K = 10 MT6 + MT7): AGP 17.7%, paired 16S 31.4%, paired WGS 53.9%, pooled shotgun 74.7%. **Verdict: MIXED, predominantly assay** - 60-81% of the WGS excess over AGP arises between the 16S and WGS profile of the same stool; the 16S profiles are themselves 1.2-1.9x AGP; shotgun pipelines add further. Adding MDAnderson-16S to the three shotgun cohorts (S1, 651 patients) does not change the UPF conclusions (K = 2 OR 1.17, 0.82-1.68; K = 4 1.22, 0.84-1.78; K = 10 0.97, 0.65-1.45; pole dichotomised 1.36, 0.95-1.95). The continuous pole score per SD towards UPF-low pools to 1.24 (1.05-1.46, p = 0.011) in S1 (per cohort 2.05 / 1.10 / 1.26 / 1.22) but its Jensen-Shannon twin is 0.99 (0.84-1.16): a model-dependent, unadjusted signal to re-test with the calibrated mapping, not a finding.

**Corrections (2026-12-14, lead review).** An earlier version of this README and of the step-1 `notes_for_docs.md` said that *no* shotgun-cohort patient falls in noabx MT2 (UPF-high); the step-1 report (section "UPF-high / UPF-low / neutral") gives UPMC-adjuvant 0, UPMC-advanced 0, PRIMM 0, MDAnderson-16S 115 and **MDAnderson-WGS 9** patients in MT2, so the statement holds for UPMC and PRIMM only and was corrected above and in the notes. The job-written step-2 `report.md` still carries the sentence "Components with no labelled patient in any cohort (primary K = 10 MT3, noabx K = 10 MT2/MT3) have no row and no panel", which contradicts its own table (noabx K = 10 MT2: MDAnderson-WGS 6/9 responders, MDAnderson-16S 49/70; pooled OR 1.26, 0.74-2.16, k = 2); the report is left as written (job output) and the per-component table is authoritative.

## Decisions

| date | decision | reason |
|---|---|---|
| 2026-12-14 | New project folder for the cross-cohort steps; cohort pipelines stay per cohort | the comparison reads all cohorts and the AGP reference |
| 2026-12-14 | DMM posteriors on counts rescaled to the AGP median depth (11,925 / 11,948); native depth as sensitivity | the saved fit describes 16S counts at ~12k reads; at native shotgun depth the argmax changes in 26-73% of patients, while the rescaled argmax agrees with multinomial re-draws at AGP depth in 91-99% |
| 2026-12-14 | Both AGP references (primary and noabx) are mapped; primary carries the step-29 directions and the t-UMAP, noabx the step-25 UPF-high/UPF-low labels | the labels exist only in the noabx resolution; component numbering differs between fits |
| 2026-12-14 | UPF-pole score (log-evidence difference between the MT3 and MT2 prototypes of the saved noabx fit) added as the continuous substitute for the step-25 labels; step 1 records the merge-map file and modification time it read | no UPMC or PRIMM patient is assigned to noabx MT2 and only 9 MD Anderson WGS runs are (MD Anderson 16S: 115), so the labelled contrast has an empty cell in four of five cohorts; the noabx step-25 map changed upstream during this work (MT5 neutral -> UPF-low, reviewed NOVA key of AGP-analysis steps 14.3 / 24.3) |
| 2026-12-14 | MD Anderson = two cohorts (MDAnderson-16S, MDAnderson-WGS) through the symlink trees; the parent tree is skipped; missing `baseline_strict` = not assessable, never 0 | same patients, two assays; one deposited stool per patient without dates |
| 2026-12-14 | Meta-analysis hand-coded DerSimonian-Laird with metafor::rma cross-check; `meta` not installed | `meta` failed to install (xml2 / libiconv); MMUPHin 1.22.0 installed (job 12505554) |
| 2026-12-14 | Random forest in sklearn 1.4.2 rather than caret; impurity importance instead of permutation importance | equivalent model in the env that holds the step's statistics; training-set permutation importance was identically 0 |
| 2026-12-14 | `adjust_batch` is run once, unsupervised, on all cohorts (no covariate); held-out MD Anderson cohorts never train on their sibling assay | protecting `responder` would encode cohort response rates; same patients by two assays |
| 2026-12-14 | Response conclusions are quoted from cohort set S1 (three shotgun cohorts + MDAnderson-16S, step 4); all-five pooling double-counts the 191 MD Anderson patients | same patients by two assays |
| 2026-12-14 | **Step-4 verdict: the K >= 8 collapse of the shotgun cohorts is predominantly an assay artefact (mixed by the pre-set rule). Shotgun cohorts are to be compared through a 16S-calibrated mapping before any per-component claim at K >= 8; K = 2 and K = 4 transfer acceptably (87% / 69% agreement, kappa 0.70 / 0.54)** | 60-81% of the paired-WGS excess edge share over AGP arises between the two assays of the same stool |
| 2026-12-14 | 16S-calibrated mapping - sketch only, NOT implemented: (a) per-component reweighting: estimate on the 191 pairs T[w, s] = P(16S component s \| WGS component w) from `crosstab_primary_K<k>.csv` (rows normalised by WGS column), give every shotgun patient the soft 16S membership T[w(patient), .], run the step-2 contrasts with soft counts (or sample hard labels from T and pool over draws), validate by leave-pairs-out; (b) genus-level alternative: per-genus log-ratio offsets 16S vs WGS learned on the pairs, applied to shotgun counts before the DM posterior, checked on held-out pairs | mis-assignments are systematic (16S MT3 -> WGS MT1, 16S MT9 -> WGS MT7), i.e. learnable from pairs; 191 pairs support a 10 x 10 transition matrix only coarsely, so (a) should be reported with bootstrap uncertainty |
