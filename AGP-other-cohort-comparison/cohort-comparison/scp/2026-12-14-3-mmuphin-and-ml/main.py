#!/usr/bin/env python3
"""
Cohort comparison step 3: batch-aware pooling check (MMUPHin) and the McCulloch 2022 machine-learning sequence.

Part A - MMUPHin (R, mmuphin.R). Genus relative abundances of the cohorts (three shotgun cohorts, MD Anderson WGS, and MD
Anderson 16S - the two MD Anderson cohorts hold the same 191 patients, so "cohort" here also absorbs the assay) (GG2 2024.09 genus tables of each
cohort's step 4; one earliest stool per patient as in step 1; genera with prevalence >= 10% in the merged set) are
batch-adjusted with MMUPHin::adjust_batch (batch = cohort, no covariates). PERMANOVA (Bray-Curtis) of cohort and of
response before and after; MMUPHin::discrete_discover on the adjusted Bray-Curtis distances (K = 2..10): per-cohort
prediction strength (internal) and cross-cohort reproducibility of the clustering (external) - the "is there shared
discrete structure" test; also run on the unadjusted distances.

Part B - leave-one-cohort-out responder classifier (sklearn; McCulloch used caret random forests). Features: CLR of the
same genus table (multiplicative pseudocount = half the smallest non-zero relative abundance per sample), (i) unadjusted,
(ii) MMUPHin-adjusted, (iii) unadjusted on the AGP step-23 feature set only (276 lineages + other; what step 1 used).
Random forest (1,000 trees, balanced class weight, seed 20261214) trained on the labelled patients of the other cohorts
(the sibling MD Anderson assay of the same patients is excluded from training when an MD Anderson cohort is held out) and
scored on the held-out cohort; AUC with a 2,000-draw stratified bootstrap 95% CI; also the 5-fold x 10-repeat within-cohort CV AUC
of each cohort for scale. Impurity importance of the all-cohort model (top 30 genera with prevalence / abundance), descriptive. Note on (ii): adjust_batch is unsupervised and run once on all three cohorts, so the held-out
cohort's abundance distribution (not its labels) informs the adjustment - a transductive, not a fully prospective, test.

Inputs   ../../metadata/2026-12-14-1-assign-to-agp-reference/assignments_all_cohorts.csv   (sample set, labels, cohort)
         <cohort>-analysis/metadata/*-4-greengenes2-genus/genus_gg2.tsv
         AGP-analysis/metadata/2026-12-11-23-microbiotypes/dmm/feature_filter.csv
Outputs  ../../metadata/<step>/mmuphin/{genus_merged_adjusted.csv (cluster only), permanova_cohort_response.csv, discrete_structure*.csv, pcoa_before_after.csv (cluster only)}
         ../../metadata/<step>/loco_auc.csv, within_cohort_cv_auc.csv, rf_importance_top.csv
         ../../metadata/<step>/fig_pcoa_before_after.png, fig_discrete_structure.png, fig_loco_roc.png
         ../../metadata/<step>/{report.md, variable_codebook.md, variable_codebook.csv, commands.sh}
Run      cd cohort-comparison/scp/2026-12-14-3-mmuphin-and-ml && sbatch run.sbatch
"""

import glob
import os
import subprocess
import sys

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

STEP = os.path.basename(os.getcwd())
sys.path.insert(0, "../lib")
from codebook.main import write_variable_codebook  # noqa: E402
from figio import save_figure, panel_figure, save_panel, write_panels_readme, panel_count  # noqa: E402  (2026-12-14: PNG + SVG + PDF per figure; panels)

OUT = f"../../metadata/{STEP}"
MM = f"{OUT}/mmuphin"
WORK = f"{OUT}/work"
STEP1 = "../../metadata/2026-12-14-1-assign-to-agp-reference"
RSCRIPT = "/software/rhel9/manual/install/r/4.5.0/bin/Rscript"
OTHER = "/ix1/ddavar/AGP/AGP-other-cohort-comparison"
FF = "/ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-23-microbiotypes/dmm/feature_filter.csv"
COHORT_DIRS = {"UPMC-adjuvant": "UPMC-adjuvant-analysis", "UPMC-advanced": "UPMC-advanced-analysis", "PRIMM": "PRIMM-analysis",
               "MDAnderson-16S": "MDAnderson-16S-analysis", "MDAnderson-WGS": "MDAnderson-WGS-analysis"}
SIBLINGS = {"MDAnderson-16S": "MDAnderson-WGS", "MDAnderson-WGS": "MDAnderson-16S"}   # same patients, two assays: never train on one while testing the other
MIN_PREV = 0.10
K_MAX = 10
SEED = 20261214
THREADS = int(os.environ.get("SLURM_CPUS_PER_TASK", "4"))
PAL = {"UPMC-adjuvant": "#1f78b4", "UPMC-advanced": "#a6cee3", "PRIMM": "#e66101", "MDAnderson-16S": "#4daf4a", "MDAnderson-WGS": "#b2df8a"}


def style():
    """Set the matplotlib rcParams shared by this step's figures (8 pt fonts, no top/right spines, 300 dpi tight saves). Mutates plt.rcParams."""
    plt.rcParams.update({"font.size": 8, "axes.titlesize": 8, "axes.labelsize": 8, "legend.fontsize": 7,
                         "xtick.labelsize": 6, "ytick.labelsize": 6, "axes.spines.top": False, "axes.spines.right": False,
                         "legend.frameon": False, "savefig.dpi": 300, "savefig.bbox": "tight"})


def clr(R):
    """R samples x features relative abundances (rows sum to 1). Multiplicative replacement with half the smallest non-zero value per sample."""
    R = R.values.astype(float)
    out = np.empty_like(R)
    for i in range(R.shape[0]):
        r = R[i].copy()
        nz = r[r > 0]
        delta = nz.min() / 2
        z = r == 0
        r[z] = delta
        r[~z] = r[~z] * (1 - delta * z.sum())
        lr = np.log(r)
        out[i] = lr - lr.mean()
    return out


def auc_ci(y, s, n_boot=2000, seed=SEED):
    """ROC AUC of scores `s` for binary labels `y`, with a 95% CI from `n_boot` stratified bootstrap draws (resampling within each class); returns
    (auc, lo, hi)."""
    from sklearn.metrics import roc_auc_score
    rng = np.random.default_rng(seed)
    y, s = np.asarray(y), np.asarray(s)
    a = roc_auc_score(y, s)
    pos, neg = np.where(y == 1)[0], np.where(y == 0)[0]
    bs = []
    for _ in range(n_boot):
        idx = np.concatenate([rng.choice(pos, len(pos)), rng.choice(neg, len(neg))])
        bs.append(roc_auc_score(y[idx], s[idx]))
    return a, float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))


def merged_table(A, cohorts):
    """Genus counts of every cohort (one earliest stool per patient), relative abundance and the prevalence filter."""
    tabs = []
    for co in cohorts:
        p = sorted(glob.glob(f"{OTHER}/{COHORT_DIRS[co]}/metadata/*-4-greengenes2-genus/genus_gg2.tsv"))[-1]
        X = pd.read_csv(p, sep="\t", index_col=0)
        ids = A.index[A["cohort"] == co]
        tabs.append(X[ids])
    X = pd.concat(tabs, axis=1).fillna(0.0)
    X = X.loc[:, A.index]
    R = X / X.sum(axis=0)
    prev = (R > 0).mean(axis=1)
    keep = prev >= MIN_PREV
    return X, R, keep, R[keep]


def build_feature_sets(R, Rk, Ra):
    """CLR feature matrices (samples x genera) for the classifier: clr_unadjusted from the prevalence-filtered relative abundances Rk,
    clr_mmuphin_adjusted from the renormalised MMUPHin-adjusted table Ra, clr_agp_feature_set from R restricted to the AGP step-23 lineages plus
    'other'; returns a dict."""
    ff = pd.read_csv(FF); agp_feats = ff.loc[ff["kept"], "lineage"].tolist()
    Ragp = R.reindex(agp_feats).fillna(0.0)
    Ragp.loc["other"] = 1 - Ragp.sum(axis=0)
    return {
        "clr_unadjusted": pd.DataFrame(clr(Rk.T), index=Rk.columns, columns=Rk.index),
        "clr_mmuphin_adjusted": pd.DataFrame(clr((Ra / Ra.sum(axis=0)).T), index=Ra.columns, columns=Ra.index),
        "clr_agp_feature_set": pd.DataFrame(clr(Ragp.T), index=Ragp.columns, columns=Ragp.index),
    }


def loco_forest(feature_sets, lab, cohorts):
    """Leave-one-cohort-out random forest (seeded, deterministic): AUC rows and ROC curves per feature set x held-out cohort."""
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.metrics import roc_curve
    rows, roc_store = [], {}
    for fs, F in feature_sets.items():
        Fl = F.loc[lab.index]
        for held in cohorts:
            tr, te = ~lab["cohort"].isin([held, SIBLINGS.get(held, "")]), lab["cohort"] == held
            if lab.loc[te, "y"].nunique() < 2:
                continue
            rf = RandomForestClassifier(n_estimators=1000, class_weight="balanced", random_state=SEED, n_jobs=THREADS, min_samples_leaf=2)
            rf.fit(Fl[tr].values, lab.loc[tr, "y"].values)
            s = rf.predict_proba(Fl[te].values)[:, 1]
            a, lo, hi = auc_ci(lab.loc[te, "y"].values, s)
            rows.append(dict(feature_set=fs, held_out_cohort=held, n_train=int(tr.sum()), n_test=int(te.sum()), R_test=int(lab.loc[te, "y"].sum()), auc=a, auc_lo=lo, auc_hi=hi, n_features=F.shape[1]))
            roc_store[(fs, held)] = roc_curve(lab.loc[te, "y"].values, s)
            print(f"{fs} held-out {held}: AUC {a:.3f} ({lo:.3f}-{hi:.3f})", flush=True)
    return rows, roc_store


def roc_table(roc_store):
    """Long DataFrame (feature_set, held_out_cohort, fpr, tpr) of the ROC curves in `roc_store` {(feature_set, cohort): (fpr, tpr, thresholds)}."""
    return pd.DataFrame([dict(feature_set=fs, held_out_cohort=held, fpr=float(f_), tpr=float(t_))
                         for (fs, held), (fpr, tpr, _) in roc_store.items() for f_, t_ in zip(fpr, tpr)])


def figures_only(A, cohorts, panels=False):
    """Redraw the three figures (png/svg/pdf) from saved tables. ROC curves come from loco_roc_curves.csv; when a run predates that
    file, the LOCO forest is recomputed (seeded; the AUCs are checked against loco_auc.csv) and the curves are saved - MMUPHin is never re-run."""
    perm = pd.read_csv(f"{MM}/permanova_cohort_response.csv"); ds = pd.read_csv(f"{MM}/discrete_structure.csv"); pco = pd.read_csv(f"{MM}/pcoa_before_after.csv")
    loco = pd.read_csv(f"{OUT}/loco_auc.csv")
    fsets = list(dict.fromkeys(loco["feature_set"]))
    rc = f"{OUT}/loco_roc_curves.csv"
    if os.path.exists(rc):
        rt = pd.read_csv(rc)
        roc_store = {(fs, held): (g["fpr"].to_numpy(), g["tpr"].to_numpy(), None) for (fs, held), g in rt.groupby(["feature_set", "held_out_cohort"], sort=False)}
    else:
        print("loco_roc_curves.csv absent: recomputing the LOCO forest (seeded) for the ROC curves only", flush=True)
        X, R, keep, Rk = merged_table(A, cohorts)
        meta = A[["cohort", "responder"]].copy(); meta["responder"] = meta["responder"].where(meta["responder"].isin(["0", "1"]), np.nan)
        Ra = pd.read_csv(f"{MM}/genus_merged_adjusted.csv", index_col=0).loc[Rk.index, Rk.columns]
        lab = meta[meta["responder"].notna()].copy(); lab["y"] = (lab["responder"] == "1").astype(int)
        rows, roc_store = loco_forest(build_feature_sets(R, Rk, Ra), lab, cohorts)
        chk = pd.DataFrame(rows).merge(loco, on=["feature_set", "held_out_cohort"], suffixes=("_new", "_saved"))
        print(f"AUC check vs loco_auc.csv: max |difference| = {float((chk['auc_new'] - chk['auc_saved']).abs().max()):.2e} over {len(chk)} fits (loco_auc.csv not rewritten)")
        roc_table(roc_store).to_csv(rc, index=False)
    draw_figures(cohorts, pco, perm, ds, roc_store, loco, fsets, panels=panels)
    print(f"--figures-only: redrew fig_pcoa_before_after, fig_discrete_structure and fig_loco_roc as png/svg/pdf in {OUT}; tables and report untouched")


def draw_figures(cohorts, pco, perm, ds, roc_store, loco, fsets, panels=False):
    # ---- figures ----
    """Write fig_pcoa_before_after, fig_discrete_structure and fig_loco_roc under OUT via save_figure; with panels=True also one stand-alone panel per
    stage / cohort / feature set under OUT/panels plus the panels README."""
    def pcoa_panel(ax, stage):   # 2026-12-14: the former loop body, shared by the combined figure and the stand-alone panel
        """Scatter the per-cohort PCoA coordinates of `stage` ('before' / 'after' adjust_batch) on `ax`, titled with the cohort PERMANOVA R2."""
        for co in cohorts:
            s = pco[pco["cohort"] == co]
            ax.scatter(s[f"pco1_{stage}"], s[f"pco2_{stage}"], s=9, color=PAL[co], label=f"{co} (n = {len(s)})", linewidths=0, alpha=0.85)
        r2 = perm[(perm["stage"] == stage) & (perm["term"] == "cohort")].iloc[0]
        ax.set_title(f"{stage.capitalize()} MMUPHin adjust_batch: cohort R2 = {r2['R2']:.3f}", loc="left")
        ax.set_xlabel(f"PCo1 ({100 * pco[f'var1_{stage}'].iloc[0]:.1f}%)"); ax.set_ylabel(f"PCo2 ({100 * pco[f'var2_{stage}'].iloc[0]:.1f}%)")
        ax.set_xticks([]); ax.set_yticks([])
        ax.margins(0.05)

    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.2))
    for ax, stage in zip(axes, ["before", "after"]):
        pcoa_panel(ax, stage)
    axes[0].legend(loc="best", markerscale=1.5, handletextpad=0.3)
    fig.suptitle("Bray-Curtis PCoA of genus profiles, one earliest stool per patient", x=0.01, ha="left", fontsize=8)
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    save_figure(fig, f"{OUT}/fig_pcoa_before_after", dpi=300); plt.close(fig)
    if panels:   # 2026-12-14: one stand-alone PCoA per stage (OUT/panels/fig_pcoa_before_after__<stage>)
        for stage in ["before", "after"]:
            fig, ax = panel_figure((4.2, 3.8))
            pcoa_panel(ax, stage)
            ax.set_title(f"Bray-Curtis PCoA of genus profiles, one earliest stool per patient\n" + ax.get_title(loc="left"), loc="left")
            ax.legend(loc="best", markerscale=1.5, handletextpad=0.3)
            save_panel(fig, OUT, "fig_pcoa_before_after", stage)

    def discrete_panel(ax, co):   # 2026-12-14: the former loop body, shared by the combined figure and the stand-alone panel
        """Plot cohort `co`'s discrete_discover internal (prediction strength) and external validation means +/- SE against K on `ax`, with the 0.8
        reference line."""
        d = ds[ds["cohort"] == co]
        ax.errorbar(d["K"], d["internal_mean"], yerr=d["internal_se"], color="#333333", marker="o", ms=3, lw=1, label="internal (prediction strength)")
        ax.errorbar(d["K"], d["external_mean"], yerr=d["external_se"], color=PAL[co], marker="s", ms=3, lw=1, label="external (predicted from other cohorts)")
        ax.axhline(0.8, color="#999999", lw=0.6, ls="--")
        ax.set_title(f"{co}", loc="left"); ax.set_xlabel("number of clusters K"); ax.set_xticks(range(2, K_MAX + 1))
        ax.set_ylim(0, 1.05)

    fig, axes = plt.subplots(1, len(cohorts), figsize=(2.4 * len(cohorts), 2.8), sharey=True, squeeze=False)
    for ax, co in zip(axes[0], cohorts):
        discrete_panel(ax, co)
    axes[0][0].set_ylabel("prediction strength / external validation")
    axes[0][0].legend(loc="upper right")
    fig.suptitle("MMUPHin discrete_discover on MMUPHin-adjusted Bray-Curtis distances (dashed: 0.8 = conventional support for K clusters)", x=0.01, ha="left", fontsize=8)
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    save_figure(fig, f"{OUT}/fig_discrete_structure", dpi=300); plt.close(fig)
    if panels:   # 2026-12-14: one stand-alone panel per cohort (OUT/panels/fig_discrete_structure__<cohort>)
        for co in cohorts:
            fig, ax = panel_figure((3.8, 3.2))
            discrete_panel(ax, co)
            ax.set_title(f"{co}: MMUPHin discrete_discover on MMUPHin-adjusted Bray-Curtis distances\ndashed 0.8 = conventional support for K clusters", loc="left")
            ax.set_ylabel("prediction strength / external validation")
            ax.legend(loc="lower left")
            save_panel(fig, OUT, "fig_discrete_structure", co)

    def roc_panel(ax, fs):   # 2026-12-14: the former loop body, shared by the combined figure and the stand-alone panel
        """Plot the held-out ROC curve of every cohort for feature set `fs` on `ax`, labelled with the AUC (95% CI) from `loco`, plus the chance
        diagonal."""
        for co in cohorts:
            if (fs, co) not in roc_store:
                continue
            fpr, tpr, _ = roc_store[(fs, co)]
            rr = loco[(loco["feature_set"] == fs) & (loco["held_out_cohort"] == co)].iloc[0]
            ax.plot(fpr, tpr, color=PAL[co], lw=1.2, label=f"{co}: {rr['auc']:.2f} ({rr['auc_lo']:.2f}-{rr['auc_hi']:.2f})")
        ax.plot([0, 1], [0, 1], color="#999999", lw=0.6, ls="--")
        ax.set_title({"clr_unadjusted": "CLR genera, unadjusted", "clr_mmuphin_adjusted": "CLR genera, MMUPHin-adjusted", "clr_agp_feature_set": "CLR, AGP feature set (277)"}[fs], loc="left")
        ax.set_xlabel("false-positive rate")
        ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.22), title="held-out cohort: AUC (95% CI)", title_fontsize=7)
        ax.set_aspect("equal")

    fig, axes = plt.subplots(1, len(fsets), figsize=(2.9 * len(fsets), 3.9), sharey=True, squeeze=False)
    for ax, fs in zip(axes[0], fsets):
        roc_panel(ax, fs)
    axes[0][0].set_ylabel("true-positive rate")
    fig.suptitle("Leave-one-cohort-out random forest: responder vs non-responder from genus profiles", x=0.01, ha="left", fontsize=8)
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    save_figure(fig, f"{OUT}/fig_loco_roc", dpi=300); plt.close(fig)
    if panels:   # 2026-12-14: one stand-alone ROC panel per feature set (OUT/panels/fig_loco_roc__<feature_set>); every held-out cohort is a curve in it
        for fs in fsets:
            fig, ax = panel_figure((3.8, 4.4))
            roc_panel(ax, fs)
            ax.set_title("Leave-one-cohort-out random forest, responder vs non-responder\n" + ax.get_title(loc="left"), loc="left")
            ax.set_ylabel("true-positive rate")
            save_panel(fig, OUT, "fig_loco_roc", fs)
        readme = write_panels_readme(OUT, STEP)
        print(f"panels: {panel_count(OUT)} written under {os.path.dirname(readme)}")


def main():
    """Run the step: merge the cohorts' genus tables (one sample per patient), call mmuphin.R (adjust_batch, PERMANOVA, discrete_discover), fit the
    leave-one-cohort-out and within-cohort random forests and the all-cohort importance, draw the figures and write loco_auc.csv,
    loco_roc_curves.csv, within_cohort_cv_auc.csv, rf_importance_top.csv, report.md, the codebook and commands.sh under OUT. With --figures-only /
    --panels only the figures are redrawn."""
    os.makedirs(MM, exist_ok=True); os.makedirs(WORK, exist_ok=True)
    style()
    A = pd.read_csv(f"{STEP1}/assignments_all_cohorts.csv", index_col=0, dtype={"responder": str})
    A["responder"] = A["responder"].fillna("").astype(str).str.replace(".0", "", regex=False)
    cohorts = list(dict.fromkeys(A["cohort"]))
    if "--figures-only" in sys.argv[1:] or "--panels" in sys.argv[1:]:   # 2026-12-14; --panels adds the single panels
        figures_only(A, cohorts, panels="--panels" in sys.argv[1:]); return
    # merged genus table (one sample per patient)
    X, R, keep, Rk = merged_table(A, cohorts)
    print(f"merged genus table: {X.shape[0]} genera x {X.shape[1]} samples; {int(keep.sum())} genera with prevalence >= {MIN_PREV:.0%}; "
          f"median share of reads kept {float((Rk.sum(axis=0)).median()):.4f}")
    Rk.to_csv(f"{WORK}/genus_merged.csv")
    meta = A[["cohort", "responder"]].copy()
    meta["responder"] = meta["responder"].where(meta["responder"].isin(["0", "1"]), np.nan)
    meta.index.name = "sample_id"
    meta.to_csv(f"{WORK}/meta.csv")

    # ---- Part A: MMUPHin ----
    cmd = [RSCRIPT, "mmuphin.R", f"{WORK}/genus_merged.csv", f"{WORK}/meta.csv", MM, str(K_MAX), str(THREADS)]
    print("  $", " ".join(cmd), flush=True)
    r = subprocess.run(cmd, capture_output=True, text=True)
    sys.stdout.write(r.stdout)
    if r.returncode != 0:
        sys.stderr.write(r.stderr); sys.exit("mmuphin.R failed")
    perm = pd.read_csv(f"{MM}/permanova_cohort_response.csv")
    ds = pd.read_csv(f"{MM}/discrete_structure.csv"); ds0 = pd.read_csv(f"{MM}/discrete_structure_unadjusted.csv")
    pco = pd.read_csv(f"{MM}/pcoa_before_after.csv")
    Ra = pd.read_csv(f"{MM}/genus_merged_adjusted.csv", index_col=0).loc[Rk.index, Rk.columns]

    # ---- Part B: LOCO random forest ----
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.metrics import roc_auc_score, roc_curve
    from sklearn.model_selection import RepeatedStratifiedKFold
    lab = meta[meta["responder"].notna()].copy(); lab["y"] = (lab["responder"] == "1").astype(int)
    feature_sets = build_feature_sets(R, Rk, Ra)
    rows, roc_store = loco_forest(feature_sets, lab, cohorts)
        # pooled LOCO AUC over all held-out predictions is not reported: cohorts differ in base rate, which inflates/deflates a pooled AUC
    loco = pd.DataFrame(rows); loco.to_csv(f"{OUT}/loco_auc.csv", index=False)
    roc_table(roc_store).to_csv(f"{OUT}/loco_roc_curves.csv", index=False)   # 2026-12-14: curves saved so --figures-only can redraw fig_loco_roc

    # within-cohort CV for scale
    cv_rows = []
    F = feature_sets["clr_unadjusted"].loc[lab.index]
    for co in cohorts:
        m = lab["cohort"] == co
        y = lab.loc[m, "y"].values; Xc = F[m].values
        if y.sum() < 5 or (len(y) - y.sum()) < 5:
            continue
        rskf = RepeatedStratifiedKFold(n_splits=5, n_repeats=10, random_state=SEED)
        aucs = []
        for tr_i, te_i in rskf.split(Xc, y):
            rf = RandomForestClassifier(n_estimators=500, class_weight="balanced", random_state=SEED, n_jobs=THREADS, min_samples_leaf=2)
            rf.fit(Xc[tr_i], y[tr_i])
            if len(np.unique(y[te_i])) == 2:
                aucs.append(roc_auc_score(y[te_i], rf.predict_proba(Xc[te_i])[:, 1]))
        cv_rows.append(dict(cohort=co, n=int(m.sum()), R=int(y.sum()), cv_auc_mean=float(np.mean(aucs)), cv_auc_sd=float(np.std(aucs, ddof=1)), folds=len(aucs)))
        print(f"within-cohort CV {co}: AUC {np.mean(aucs):.3f} +/- {np.std(aucs, ddof=1):.3f}", flush=True)
    cv = pd.DataFrame(cv_rows); cv.to_csv(f"{OUT}/within_cohort_cv_auc.csv", index=False)

    # importance of an all-cohort model (descriptive)
    rf = RandomForestClassifier(n_estimators=1000, class_weight="balanced", random_state=SEED, n_jobs=THREADS, min_samples_leaf=2)
    rf.fit(F.values, lab["y"].values)
    # impurity (MDI) importance of the all-cohort model, with prevalence and mean relative abundance of each genus for context.
    # (Training-set permutation importance is uninformative here: a 1,000-tree forest reaches training AUC 1.0 and permuting one
    # of 3,936 genera does not move it - first run, job 12506486, all zeros.) Descriptive only: no held-out cohort.
    mdi = pd.Series(rf.feature_importances_, index=F.columns).sort_values(ascending=False)
    top = mdi.head(30).index
    Rl = Rk.T.loc[lab.index]
    imp = pd.DataFrame({"genus": top, "genus_short": [g.split(";")[-1] for g in top], "mdi": mdi[top].values,
                        "prevalence_labelled": (Rl[top] > 0).mean().values, "mean_rel_abundance": Rl[top].mean().values,
                        "median_rel_abundance_when_present": [float(Rl[g][Rl[g] > 0].median()) for g in top]})
    imp.to_csv(f"{OUT}/rf_importance_top.csv", index=False)

    draw_figures(cohorts, pco, perm, ds, roc_store, loco, list(feature_sets), panels=True)   # a full run writes the panels too (2026-12-14)

    # ---- report ----
    L = ["# Cohort comparison step 3 - MMUPHin batch check and leave-one-cohort-out classifier", "",
         f"Merged genus table: {X.shape[0]:,} GG2 genera x {X.shape[1]} patients ({', '.join(f'{co} {int((A.cohort == co).sum())}' for co in cohorts)}); {int(keep.sum()):,} genera with prevalence >= {MIN_PREV:.0%} kept "
         f"(median {100 * float(Rk.sum(axis=0).median()):.1f}% of reads per sample). Labelled patients for the classifier: {len(lab)} ({int(lab['y'].sum())} R).", "",
         "## MMUPHin adjust_batch (batch = cohort) - PERMANOVA, Bray-Curtis, 999 permutations", "",
         "| stage | term | n | R2 | F | p |", "|---|---|---|---|---|---|"]
    for r in perm.itertuples():
        L.append(f"| {r.stage} | {r.term} | {r.n} | {r.R2:.4f} | {r.F:.2f} | {r.p:.3g} |")
    L += ["", "(`cohort + responder` rows: marginal terms on the labelled patients; `cohort` alone: all patients.)", "",
          "## Discrete structure (MMUPHin discrete_discover, adjusted distances; mean +/- SE over 30 bootstraps)", "",
          "| cohort | " + " | ".join(f"K={k}" for k in range(2, K_MAX + 1)) + " |", "|---|" + "---|" * (K_MAX - 1)]
    for co in cohorts:
        d = ds[ds["cohort"] == co].set_index("K")
        L.append(f"| {co} internal | " + " | ".join(f"{d.loc[k, 'internal_mean']:.2f}" for k in range(2, K_MAX + 1)) + " |")
        L.append(f"| {co} external | " + " | ".join(f"{d.loc[k, 'external_mean']:.2f}" for k in range(2, K_MAX + 1)) + " |")
    L += ["", "Unadjusted distances, for comparison:", "", "| cohort | " + " | ".join(f"K={k}" for k in range(2, K_MAX + 1)) + " |", "|---|" + "---|" * (K_MAX - 1)]
    for co in cohorts:
        d = ds0[ds0["cohort"] == co].set_index("K")
        L.append(f"| {co} internal | " + " | ".join(f"{d.loc[k, 'internal_mean']:.2f}" for k in range(2, K_MAX + 1)) + " |")
        L.append(f"| {co} external | " + " | ".join(f"{d.loc[k, 'external_mean']:.2f}" for k in range(2, K_MAX + 1)) + " |")
    L += ["", "Reading: internal = prediction strength of a K-cluster PAM solution within the cohort (>= 0.8 is the usual threshold for supported clusters; 0.5-0.8 weak); external = how well that cohort's clusters are predicted from the other cohorts' clusterings. McCulloch 2022 reported no robust discrete structure in their four cohorts.", "",
          "## Leave-one-cohort-out random forest (AUC in the held-out cohort, bootstrap 95% CI)", "",
          "| feature set | features | held-out cohort | n train | n test (R) | AUC (95% CI) |", "|---|---|---|---|---|---|"]
    for r in loco.itertuples():
        L.append(f"| {r.feature_set} | {r.n_features} | {r.held_out_cohort} | {r.n_train} | {r.n_test} ({r.R_test}) | {r.auc:.3f} ({r.auc_lo:.3f}-{r.auc_hi:.3f}) |")
    L += ["", "Within-cohort 5-fold x 10 CV (unadjusted CLR), for scale:", "", "| cohort | n (R) | CV AUC mean +/- SD | folds |", "|---|---|---|---|"]
    for r in cv.itertuples():
        L.append(f"| {r.cohort} | {r.n} ({r.R}) | {r.cv_auc_mean:.3f} +/- {r.cv_auc_sd:.3f} | {r.folds} |")
    L += ["", "Top genera by impurity importance of the all-cohort model (descriptive; no held-out cohort), with their prevalence and mean relative abundance among the labelled patients:", "", "| genus | MDI | prevalence | mean rel. abundance | median rel. abundance when present |", "|---|---|---|---|---|"]
    for r in imp.head(15).itertuples():
        L.append(f"| {r.genus_short} | {r.mdi:.4f} | {100 * r.prevalence_labelled:.0f}% | {100 * r.mean_rel_abundance:.4f}% | {100 * r.median_rel_abundance_when_present:.4f}% |")
    L += ["", "![PCoA](fig_pcoa_before_after.png)", "", "![discrete](fig_discrete_structure.png)", "", "![ROC](fig_loco_roc.png)", "",
          "Caveats: response definitions differ by cohort; the UPMC cohorts share a sequencing centre and pipeline; MDAnderson-16S and MDAnderson-WGS are the same 191 patients by two assays (held-out tests exclude the sibling from training; discrete_discover treats them as separate batches, so their external validation partly reflects the same stools); the merged table mixes 16S and shotgun genus calls, so adjust_batch also absorbs the assay. No AGP sample enters this step: the AGP structure is transferred in steps 1-2, never pooled.",
          "", "## Outputs"]
    L += [f"- {os.path.abspath(OUT)}/{o}" for o in ["mmuphin/genus_merged_adjusted.csv (cluster only)", "mmuphin/permanova_cohort_response.csv", "mmuphin/discrete_structure.csv", "mmuphin/discrete_structure_unadjusted.csv",
                                                     "mmuphin/pcoa_before_after.csv (cluster only)", "loco_auc.csv", "within_cohort_cv_auc.csv", "rf_importance_top.csv", "fig_pcoa_before_after.png", "fig_discrete_structure.png", "fig_loco_roc.png",
                                                     "variable_codebook.md", "variable_codebook.csv", "commands.sh"]]
    with open(f"{OUT}/report.md", "w") as fh:
        fh.write("\n".join(L) + "\n")
    write_variable_codebook(loco.astype(str), f"{OUT}/variable_codebook.md", f"{OUT}/variable_codebook.csv", "Cohort comparison step 3 - loco_auc.csv codebook")
    with open(f"{OUT}/commands.sh", "w") as fh:
        fh.write("#!/bin/bash\n# step 3 of cohort-comparison; run from scp/" + STEP + " (sbatch run.sbatch)\nMPLBACKEND=Agg /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python main.py\n# main.py calls: " + RSCRIPT + " mmuphin.R <genus_merged.csv> <meta.csv> <out> <k_max> <threads>\n")
    print("done:", OUT)


if __name__ == "__main__":
    main()
