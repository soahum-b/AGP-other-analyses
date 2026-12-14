#!/usr/bin/env python3
"""
Cohort comparison step 1: place every melanoma cohort on the AGP reference (DMM microbiotypes and t-UMAP).

Nothing is refit. Each cohort's Greengenes2 2024.09 genus table (its step 4) is mapped onto the feature set of the AGP
step-23 DMM (kept lineages + everything else pooled as `other`, exactly as dmm.R built the AGP matrix); the saved
DirichletMultinomial fits give each new sample a posterior membership per component (DirichletMultinomial::predict,
mixture weights and Dirichlet parameters of the saved fit) at K = 2, 4, 8, 10; log2(ppm + 1) profiles on the same
features are projected onto the saved step-26 uwot t-UMAP model (uwot::umap_transform).

Two AGP references are used: the PRIMARY fit (AGP-analysis, 9,127 samples, 276 lineages + other) and the NOABX fit
(sensitivity/noabx, 12,238 samples, 272 lineages + other) whose step-25 K = 10 resolution carries the UPF-high (MT2)
and UPF-low (MT3) labels. Each reference has its own feature set; both are mapped.

Sample set per cohort: ONE sample per patient = the earliest stool (the cohort's step-6 table, which already holds one
row per patient: representative run of the earliest stool with window flags). ALL labelled patients are used (user
decision 2026-12-13); `baseline_strict` (stool <= 0 d from treatment start) is carried as a flag for the sensitivity rows
of step 2. Responder = the cohort's own definition (step 5/6 column `responder`).

Read depth: the AGP fit saw 16S genus counts (median 11,925 reads per sample); the shotgun cohorts have ~2e7 reads per
sample. The Dirichlet-multinomial posterior sharpens with depth, so posteriors are computed twice - on counts rescaled
to the AGP median depth (proportions x median AGP depth, rounded; PRIMARY, keeps posterior_max on the AGP scale) and on
the native counts (SENSITIVITY). The argmax agreement between the two is reported. Because the DM evidence is driven by
presence/absence of low-abundance features (where 16S and shotgun detection differ most), two further assignments are
kept as robustness checks: the modal component over 25 multinomial re-draws of each profile at the AGP depth (with its
stability = share of draws agreeing), and the nearest component by Jensen-Shannon distance between the sample's
proportions and the component's expected proportions (Dirichlet parameters normalised).

UPF-pole score (added after the first run, 2026-12-14): in the shotgun cohorts no patient is assigned to the noabx K = 10
components MT2 (UPF-high) or MT3 (UPF-low) - the step-25 grouping is empty there (MD Anderson 16S does populate MT2: see
the report's label table, which is written from the data at run time). As a continuous substitute each patient
gets `upf_pole_noabx` = negative log evidence under MT3 minus that under MT2 (saved fit, rescaled counts, no mixture
weight): positive = the UPF-high prototype explains the profile better than the UPF-low one. The analogue on the primary
fit uses the step-29 K = 10 pair (MT3 UPF-enriched, MT2 UPF-depleted): `upf_pole_primary` = NLE(MT2) - NLE(MT3). A
Jensen-Shannon version (`upf_pole_jsd_noabx` = JSD to MT3 - JSD to MT2) is the robustness twin. Step 2 dichotomises at 0.

Cohorts are the explicit COHORTS list below (files found by glob inside each project); a cohort whose step-4 genus table
or step-6 baseline table is missing is skipped with a note. MD Anderson enters as two cohorts, MDAnderson-16S (481
patients, 16S V4 Deblur/GG2 - the AGP assay) and MDAnderson-WGS (192 runs, WoLr2/Woltka/GG2), through the two symlink
trees MDAnderson-16S-analysis/ and MDAnderson-WGS-analysis/; 191 patients have the same stool in both (step 4 uses them).
The parent MDAnderson-analysis/ tree is not a cohort (its genus_gg2.tsv is the 16S table and would double-count it).

Inputs   <cohort>-analysis/metadata/*-4-greengenes2-genus/genus_gg2.tsv        genus (rows) x run (columns) counts
         <cohort>-analysis/metadata/*-6-baseline-sample/baseline_sample.tsv     one row per patient (earliest stool)
         AGP-analysis/metadata/2026-12-11-23-microbiotypes/dmm/{dmm_fits_all_K.rds, feature_filter.csv}      primary reference
         AGP-analysis/sensitivity/noabx/metadata/2026-12-11-23-microbiotypes/dmm/{...}                        noabx reference
         AGP-analysis[/sensitivity/noabx]/metadata/2026-12-11-25-diet-aligned-microbiotypes/resolve/{assignments_all_K.csv, merge_map.csv}
         AGP-analysis[/sensitivity/noabx]/metadata/2026-12-10-21-genus-table/genus_counts.tsv.gz           AGP depth and capture fraction
         AGP-analysis/metadata/2026-12-11-26-mcculloch-ordination/mcculloch/{tumap_model.uwot, genus_ppm.csv, tumap_coordinates_clusters.csv}
         AGP-analysis/metadata/2026-12-13-29-cluster-upf-enrichment/enrichment_per_cluster.csv            UPF direction per DMM component
Outputs  ../../metadata/<step>/assignments_<cohort>.csv      sample-level (patient-level data: cluster only)
         ../../metadata/<step>/assignments_all_cohorts.csv   the same, stacked (cluster only)
         ../../metadata/<step>/component_shares.csv          cohort x reference x K x component: n, share, AGP share, labels
         ../../metadata/<step>/capture_fraction.csv          per cohort: reads captured by the AGP feature set, features present
         ../../metadata/<step>/depth_sensitivity.csv         argmax agreement rescaled vs native / multinomial-modal / JSD-nearest, posterior_max, stability
         ../../metadata/<step>/upf_pole_summary.csv          per cohort: share of patients nearer the UPF-high pole, score quantiles, agreement of the two scores
         ../../metadata/<step>/composition_vs_agp_chisq.csv  chi-square goodness of fit of each cohort's component shares to AGP's
         ../../metadata/<step>/tumap_cohorts.csv             cohort t-UMAP coordinates (sample id, cohort, responder) - cluster only
         ../../metadata/<step>/fig_tumap_cohorts.png         each cohort on the AGP t-UMAP (AGP grey, cohort by responder)
         ../../metadata/<step>/fig_component_shares.png      share per component, cohorts vs AGP, K = 2, 4, 8, 10 (primary reference)
         ../../metadata/<step>/{report.md, variable_codebook.md, variable_codebook.csv, commands.sh}
Run      cd cohort-comparison/scp/2026-12-14-1-assign-to-agp-reference && sbatch run.sbatch
         (run.sbatch: MPLBACKEND=Agg <qiime2 env>/bin/python main.py; main.py calls Rscript assign.R)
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
try:
    from codebook.main import write_variable_codebook
except ModuleNotFoundError:
    sys.exit("../lib/codebook/main.py not found - create the symlink scp/lib -> ../../lib and run from scp/<step>")
from figio import save_figure, panel_figure, save_panel, write_panels_readme, panel_count  # noqa: E402  (2026-12-14: PNG + SVG + PDF per figure; panels)

OUT = f"../../metadata/{STEP}"
WORK = os.path.join(OUT, "work")
RSCRIPT = "/software/rhel9/manual/install/r/4.5.0/bin/Rscript"
AGP = "/ix1/ddavar/AGP/AGP-analysis"
OTHER = "/ix1/ddavar/AGP/AGP-other-cohort-comparison"
KS = [2, 4, 8, 10]
REFS = {
    "primary": {"root": AGP, "n_agp": 9127},
    "noabx": {"root": f"{AGP}/sensitivity/noabx", "n_agp": 12238},
}
STEP23 = "metadata/2026-12-11-23-microbiotypes/dmm"
STEP25 = "metadata/2026-12-11-25-diet-aligned-microbiotypes/resolve"
STEP21 = "metadata/2026-12-10-21-genus-table/genus_counts.tsv.gz"
STEP26 = f"{AGP}/metadata/2026-12-11-26-mcculloch-ordination/mcculloch"
STEP29 = f"{AGP}/metadata/2026-12-13-29-cluster-upf-enrichment/enrichment_per_cluster.csv"
COHORTS = {  # display name -> project folder (globs resolved at run time)
    "UPMC-adjuvant": f"{OTHER}/UPMC-adjuvant-analysis",
    "UPMC-advanced": f"{OTHER}/UPMC-advanced-analysis",
    "PRIMM": f"{OTHER}/PRIMM-analysis",
    "MDAnderson-16S": f"{OTHER}/MDAnderson-16S-analysis",   # symlink tree -> MDAnderson-analysis genus_gg2_16s.tsv / baseline_sample_16s.tsv
    "MDAnderson-WGS": f"{OTHER}/MDAnderson-WGS-analysis",   # symlink tree -> genus_gg2_wgs.tsv / baseline_sample_wgs.tsv
    # the parent MDAnderson-analysis/ tree also matches the glob (its genus_gg2.tsv IS the 16S table) and is deliberately not listed
}
INTERMEDIATE = 0.8   # posterior_max below this = intermediate, as in AGP step 23
COL_R, COL_NR, COL_UNL = "#1b7837", "#762a83", "#4d4d4d"   # responder / non-responder (CVD-safe green-purple) / unlabelled


def style():
    """Set the matplotlib rcParams shared by this step's figures (8 pt fonts, no top/right spines, 300 dpi tight saves). Mutates plt.rcParams."""
    plt.rcParams.update({"font.size": 8, "axes.titlesize": 8, "axes.labelsize": 8, "legend.fontsize": 7,
                         "xtick.labelsize": 6, "ytick.labelsize": 6, "axes.spines.top": False, "axes.spines.right": False,
                         "legend.frameon": False, "figure.dpi": 100, "savefig.dpi": 300, "savefig.bbox": "tight"})


def find_one(pattern, what):
    """Last (sorted) match of the glob `pattern`, printing a note naming `what` when several exist; None when nothing matches."""
    hits = sorted(glob.glob(pattern))
    if not hits:
        return None
    if len(hits) > 1:
        print(f"  note: {len(hits)} candidates for {what}, using the last: {hits[-1]}")
    return hits[-1]


def load_cohort(name, root):
    """Locate a cohort's step-4 genus table and step-6 baseline table under `root`; returns ((baseline DataFrame indexed by sample_id, genus counts of
    those samples, genus path, baseline path), message) or (None, skip message). Exits on duplicate patients or sample ids missing from the genus
    table; baseline_strict / responder_definition are set to '' when absent."""
    genus = find_one(f"{root}/metadata/*-4-greengenes2-genus/genus_gg2.tsv", f"{name} genus table")
    base = find_one(f"{root}/metadata/*-6-baseline-sample/baseline_sample.tsv", f"{name} baseline table")
    if genus is None or base is None:
        miss = [w for w, p in [("genus table (step 4)", genus), ("baseline table (step 6)", base)] if p is None]
        return None, f"{name}: skipped - missing " + " and ".join(miss) + f" under {root}/metadata/"
    b = pd.read_csv(base, sep="\t", dtype=str, na_filter=False)
    if b["patient_id"].duplicated().any():
        sys.exit(f"{name}: step-6 table has more than one row per patient")
    X = pd.read_csv(genus, sep="\t", index_col=0)
    missing = [s for s in b["sample_id"] if s not in X.columns]
    if missing:
        sys.exit(f"{name}: {len(missing)} baseline sample ids not in the genus table, e.g. {missing[:3]}")
    X = X[b["sample_id"].tolist()]
    b = b.set_index("sample_id")
    note = ""
    for col in ["baseline_strict", "responder_definition"]:
        if col not in b.columns:
            b[col] = ""   # missing = not assessable (MD Anderson deposits one stool per patient without dates); never coded 0
            note += f" [{col} not in the step-6 table: set to missing = not assessable]"
    return (b, X, genus, base), f"{name}: {len(b)} patients (one sample each) from {base}; genus table {genus}{note}"


def map_to_reference(X, kept):
    """X genus x sample counts; kept = ordered list of AGP lineages. Returns samples x (kept + other) integer counts and QC."""
    present = [f for f in kept if f in X.index]
    absent = [f for f in kept if f not in X.index]
    M = pd.DataFrame(0.0, index=kept, columns=X.columns)
    M.loc[present] = X.loc[present].values
    total = X.sum(axis=0)
    captured = M.sum(axis=0)
    M.loc["other"] = total - captured
    M = M.T.round().astype(np.int64)
    qc = pd.DataFrame({"total_genus_reads": total.values, "captured_reads": captured.values,
                       "captured_fraction": (captured / total).values,
                       "n_kept_features_detected": (M[kept] > 0).sum(axis=1).values}, index=X.columns)
    return M, qc, present, absent


def jsd_to_centroids(M, centroids):
    """M samples x features counts (columns in centroid feature order); centroids features x K expected proportions. Returns samples x K JS distance."""
    P = M.values / M.values.sum(axis=1, keepdims=True)
    Q = centroids.values.T  # K x features
    out = np.zeros((P.shape[0], Q.shape[0]))
    for k in range(Q.shape[0]):
        q = Q[k][None, :]
        m = (P + q) / 2
        def kl(a, b):
            """Row-wise sum over features of a * log(a / b), counting zero where a == 0 (Kullback-Leibler term of the JS distance)."""
            with np.errstate(divide="ignore", invalid="ignore"):
                t = a * np.log(a / b)
            return np.where(a > 0, t, 0.0).sum(axis=1)
        out[:, k] = np.sqrt(np.clip((kl(P, m) + kl(q, m)) / 2, 0, None))
    return pd.DataFrame(out, index=M.index, columns=centroids.columns)


def agp_capture(ref_root, kept):
    """From the reference's step-21 AGP genus table, return (median read depth, median, min and max fraction of reads falling in the `kept` lineages,
    number of AGP samples)."""
    X = pd.read_csv(f"{ref_root}/{STEP21}", sep="\t", index_col=0)
    d = X.sum(axis=0)
    cap = X.loc[[f for f in kept if f in X.index]].sum(axis=0) / d
    return float(d.median()), float(cap.median()), float(cap.min()), float(cap.max()), X.shape[1]


def run_r(args):
    """Run `Rscript assign.R` with `args` (stringified) and echo its stdout; exits (printing stderr) if it fails. Returns the stdout."""
    cmd = [RSCRIPT, "assign.R"] + [str(a) for a in args]
    print("  $", " ".join(cmd), flush=True)
    r = subprocess.run(cmd, capture_output=True, text=True)
    sys.stdout.write(r.stdout)
    if r.returncode != 0:
        sys.stderr.write(r.stderr)
        sys.exit("assign.R failed")
    return r.stdout


def load_dir29():
    """AGP step-29 UPF Q4-vs-Q1 direction per (K, component) of the primary DMM fit."""
    e29 = pd.read_csv(STEP29)
    e29 = e29[(e29["contrast"] == "upf_energy") & e29["clustering"].str.startswith("dmm_K")].copy()
    e29["K"] = e29["clustering"].str.replace("dmm_K", "").astype(int)
    e29["direction"] = np.where(e29["odds_ratio"] > 1, "UPF-enriched", "UPF-depleted")
    e29["direction_sig"] = np.where(e29["q_bh"] < 0.05, e29["direction"], "n.s.")
    return {(int(k), c): (d, ds, o, lo, hi, q) for k, c, d, ds, o, lo, hi, q in
             e29[["K", "cluster", "direction", "direction_sig", "odds_ratio", "or_lo", "or_hi", "q_bh"]].itertuples(index=False)}


def draw_figures(AA, names, shares, dir29, panels=False):
    # ---- figures ----
    """Write fig_tumap_cohorts (cohorts over the AGP t-UMAP) and fig_component_shares (primary-fit component shares per K) under OUT via save_figure;
    with panels=True also one stand-alone panel per cohort / per K under OUT/panels plus the panels README."""
    agp_xy = pd.read_csv(f"{STEP26}/tumap_coordinates_clusters.csv")

    def cohort_panel(ax, name):   # 2026-12-14: the former loop body, shared by the combined figure and the stand-alone panel
        """Draw one cohort's patients (responder / non-responder / unknown markers) over the grey AGP t-UMAP on `ax`, with title, axis arrows and no
        ticks."""
        A = AA[AA["cohort"] == name]
        ax.scatter(agp_xy["tumap1"], agp_xy["tumap2"], s=2, c="#d9d9d9", linewidths=0, rasterized=True, label="AGP reference sample")
        lab = A["responder"].astype(str)
        nR, nNR, nU = int((lab == "1").sum()), int((lab == "0").sum()), int((~lab.isin(["0", "1"])).sum())
        for key, col, mk, txt in [("1", COL_R, "o", "responder"), ("0", COL_NR, "s", "non-responder")]:
            s = A[lab == key]
            ax.scatter(s["tumap1"], s["tumap2"], s=14, c=col, marker=mk, edgecolors="white", linewidths=0.3, label=txt)
        s = A[~lab.isin(["0", "1"])]
        if len(s):
            ax.scatter(s["tumap1"], s["tumap2"], s=14, facecolors="none", edgecolors=COL_UNL, linewidths=0.6, label="response unknown")
        ax.set_title(f"{name}: {nR} R, {nNR} NR" + (f", {nU} unknown" if nU else ""), loc="left")
        ax.set_xticks([]); ax.set_yticks([])
        for sp in ax.spines.values():
            sp.set_visible(False)
        ax.annotate("", xy=(0.18, 0.02), xytext=(0.02, 0.02), xycoords="axes fraction", arrowprops=dict(arrowstyle="->", lw=0.6))
        ax.annotate("", xy=(0.02, 0.18), xytext=(0.02, 0.02), xycoords="axes fraction", arrowprops=dict(arrowstyle="->", lw=0.6))
        ax.text(0.19, 0.02, "t-UMAP 1", fontsize=6, transform=ax.transAxes, va="center")
        ax.text(0.02, 0.19, "t-UMAP 2", fontsize=6, transform=ax.transAxes, ha="center", rotation=90, va="bottom")
        ax.margins(0.04)

    fig, axes = plt.subplots(1, len(names), figsize=(2.9 * len(names), 3.4), squeeze=False)
    for ax, name in zip(axes[0], names):
        cohort_panel(ax, name)
    h, l = axes[0][0].get_legend_handles_labels()
    for ax in axes[0][1:]:
        for hh, ll in zip(*ax.get_legend_handles_labels()):
            if ll not in l:
                h.append(hh); l.append(ll)
    fig.legend(h, l, loc="lower center", ncol=len(l), markerscale=1.3, handletextpad=0.3, bbox_to_anchor=(0.5, -0.01))
    fig.suptitle(f"Melanoma cohorts projected onto the AGP t-UMAP (AGP n = {len(agp_xy):,}; one earliest stool per patient)", x=0.01, ha="left", fontsize=8)
    fig.tight_layout(rect=(0, 0.05, 1, 0.96))
    save_figure(fig, f"{OUT}/fig_tumap_cohorts", dpi=300)
    plt.close(fig)
    if panels:   # 2026-12-14: one stand-alone map per cohort (OUT/panels/fig_tumap_cohorts__<cohort>)
        for name in names:
            fig, ax = panel_figure((4.4, 4.2))
            cohort_panel(ax, name)
            ax.set_title(f"{name} projected onto the AGP t-UMAP: " + ax.get_title(loc="left").split(": ", 1)[1] + f"\nAGP reference n = {len(agp_xy):,} (grey); one earliest stool per patient", loc="left")
            ax.legend(loc="lower right", markerscale=1.3, handletextpad=0.3)
            save_panel(fig, OUT, "fig_tumap_cohorts", name)

    pal = {"AGP": "#9e9e9e", "UPMC-adjuvant": "#1f78b4", "UPMC-advanced": "#a6cee3", "PRIMM": "#e66101", "MDAnderson-16S": "#4daf4a", "MDAnderson-WGS": "#b2df8a"}

    def shares_panel(ax, K):   # 2026-12-14: the former loop body, shared by the combined figure and the stand-alone panel
        """Grouped bars on `ax` of the primary-fit component shares at `K` for AGP and each cohort (dots mark 0 %; tick labels carry the step-29 UPF
        direction); returns the group order."""
        g = shares[(shares["reference"] == "primary") & (shares["K"] == K)]
        comps = sorted(g["component"].unique(), key=lambda c: int(c[2:]))
        groups = ["AGP"] + names
        w = 0.8 / len(groups)
        x = np.arange(len(comps))
        for i, grp in enumerate(groups):
            if grp == "AGP":
                y = [float(g[g["component"] == c]["agp_share"].iloc[0]) for c in comps]
            else:
                y = [float(g[(g["component"] == c) & (g["cohort"] == grp)]["share"].iloc[0]) for c in comps]
            xs = x + (i - (len(groups) - 1) / 2) * w
            ax.bar(xs, np.array(y) * 100, width=w, color=pal.get(grp, "#333333"), label=grp, linewidth=0)
            zero = np.array(y) == 0
            if zero.any():
                ax.scatter(xs[zero], np.zeros(zero.sum()) + 0.6, s=4, color=pal.get(grp, "#333333"), marker="o", linewidths=0, clip_on=False)
        ticks = []
        for c in comps:
            d = dir29.get((K, c))
            ticks.append(c + ("\nUPF+" if d and d[1] == "UPF-enriched" else "\nUPF-" if d and d[1] == "UPF-depleted" else ""))
        ax.set_xticks(x); ax.set_xticklabels(ticks)
        ax.set_ylabel("% of patients / samples")
        ax.set_title(f"K = {K}: the melanoma cohorts concentrate in a few AGP components", loc="left")
        ax.margins(x=0.02)
        ax.set_ylim(0, max(ax.get_ylim()[1], 10) * 1.12)
        return groups

    fig, axes = plt.subplots(len(KS), 1, figsize=(7.5, 1.9 * len(KS)), sharex=False)
    for ax, K in zip(axes, KS):
        groups = shares_panel(ax, K)
        if K == KS[0]:
            ax.legend(ncol=len(groups), loc="upper right", title=None)
    axes[-1].set_xlabel("AGP DMM component, primary fit (UPF+ / UPF-: Q4-vs-Q1 enrichment / depletion surviving BH in AGP step 29; dot = 0 %)")
    fig.tight_layout()
    save_figure(fig, f"{OUT}/fig_component_shares", dpi=300)
    plt.close(fig)
    if panels:   # 2026-12-14: one stand-alone bar chart per K (OUT/panels/fig_component_shares__K<K>)
        for K in KS:
            fig, ax = panel_figure((max(5.0, 0.7 * K + 2.5), 3.0))
            groups = shares_panel(ax, K)
            ax.legend(ncol=min(len(groups), 3), loc="upper right", title=None)
            ax.set_xlabel("AGP DMM component, primary fit (UPF+ / UPF-: Q4-vs-Q1 enrichment / depletion surviving BH in AGP step 29; dot = 0 %)")
            save_panel(fig, OUT, "fig_component_shares", f"K{K}")
        readme = write_panels_readme(OUT, STEP)
        print(f"panels: {panel_count(OUT)} written under {os.path.dirname(readme)}")


def main():
    """Run the step: load the cohorts, map them to each reference's feature set, call assign.R for the DMM posteriors and the t-UMAP projection,
    assemble the assignment, share, depth-sensitivity, UPF-pole and chi-square tables, draw the figures and write report.md, the codebook and
    commands.sh under OUT. With --figures-only / --panels only the figures are redrawn from the saved tables."""
    os.makedirs(WORK, exist_ok=True)
    style()
    if "--figures-only" in sys.argv[1:] or "--panels" in sys.argv[1:]:   # 2026-12-14: redraw both figures (png/svg/pdf) from the saved tables; DMM posteriors, t-UMAP and report untouched; --panels adds the single panels
        AA = pd.read_csv(f"{OUT}/assignments_all_cohorts.csv", index_col=0, dtype={"responder": str})
        AA["responder"] = AA["responder"].fillna("").astype(str).str.replace(".0", "", regex=False)
        names = [n for n in COHORTS if n in set(AA["cohort"])]
        draw_figures(AA, names, pd.read_csv(f"{OUT}/component_shares.csv"), load_dir29(), panels="--panels" in sys.argv[1:])
        print(f"--figures-only: redrew fig_tumap_cohorts and fig_component_shares as png/svg/pdf in {OUT}; tables and report untouched"); return
    lines = ["# Cohort comparison step 1 - assignment of the melanoma cohorts to the AGP reference (DMM posteriors, t-UMAP projection)", ""]

    # ---- cohorts ----
    cohorts, skipped, col_notes = {}, [], []
    for name, root in COHORTS.items():
        got, msg = load_cohort(name, root)
        print(msg)
        if got is None:
            skipped.append(msg)
        else:
            cohorts[name] = got
            if "not assessable" in msg:
                col_notes.append(f"{name}: `baseline_strict` not in its step-6 table (one deposited stool per patient, no dates) - treated as missing / not assessable, not as 0; the cohort is absent from the strict-baseline sensitivity set")
    if not cohorts:
        sys.exit("no cohort has both a step-4 genus table and a step-6 baseline table")

    # ---- references: feature sets, AGP depth / capture ----
    refs = {}
    for ref, cfg in REFS.items():
        ff = pd.read_csv(f"{cfg['root']}/{STEP23}/feature_filter.csv")
        kept = ff.loc[ff["kept"], "lineage"].tolist()
        med_depth, agp_cap_med, agp_cap_min, agp_cap_max, n_agp = agp_capture(cfg["root"], kept)
        assert n_agp == cfg["n_agp"], (ref, n_agp)
        refs[ref] = dict(cfg, kept=kept, median_depth=med_depth, agp_capture=(agp_cap_med, agp_cap_min, agp_cap_max))
        print(f"reference {ref}: {len(kept)} lineages + other; AGP median depth {med_depth:.0f}; AGP captured fraction median {agp_cap_med:.4f}")

    # ---- counts on each reference's feature set ----
    cap_rows = []
    for name, (b, X, genus, base) in cohorts.items():
        for ref, R in refs.items():
            M, qc, present, absent = map_to_reference(X, R["kept"])
            M.to_csv(f"{WORK}/counts_{name}_{ref}.csv")
            qc.to_csv(f"{WORK}/capture_{name}_{ref}.csv")
            cap_rows.append({"cohort": name, "reference": ref, "n_samples": len(M), "features_in_reference": len(R["kept"]),
                             "features_present_in_cohort_table": len(present), "features_absent": len(absent),
                             "absent_lineages": ";".join(a.split(";")[-1] for a in absent),
                             "captured_fraction_median": qc["captured_fraction"].median(), "captured_fraction_min": qc["captured_fraction"].min(),
                             "captured_fraction_max": qc["captured_fraction"].max(),
                             "kept_features_detected_median": qc["n_kept_features_detected"].median(),
                             "total_genus_reads_median": qc["total_genus_reads"].median(),
                             "agp_captured_fraction_median": R["agp_capture"][0], "agp_median_depth": R["median_depth"]})
    cap = pd.DataFrame(cap_rows)
    cap.to_csv(f"{OUT}/capture_fraction.csv", index=False)

    # ---- R: posteriors and t-UMAP ----
    cohort_list = ",".join(cohorts)
    for ref, R in refs.items():
        run_r(["predict", WORK, ref, f"{R['root']}/{STEP23}/dmm_fits_all_K.rds", ",".join(map(str, KS)), f"{R['median_depth']:.0f}", cohort_list,
               f"{R['root']}/{STEP25}/assignments_all_K.csv"])
    run_r(["tumap", WORK, "primary", f"{STEP26}/tumap_model.uwot", f"{STEP26}/genus_ppm.csv", cohort_list])

    # ---- AGP labels: step-25 noabx merge map (UPF-high / UPF-low / neutral at K = 10) and step-29 UPF direction (primary) ----
    import datetime
    mm_path = f"{refs['noabx']['root']}/{STEP25}/merge_map.csv"
    mm = pd.read_csv(mm_path)
    upf_label = dict(zip(mm["component"], mm["microbiotype"]))
    mm_mtime = datetime.datetime.fromtimestamp(os.path.getmtime(mm_path)).strftime("%Y-%m-%d %H:%M")
    print("noabx step-25 labels:", upf_label, "| file modified", mm_mtime)
    dir29 = load_dir29()

    # ---- assemble per-cohort tables ----
    share_rows, depth_rows, all_assign = [], [], []
    agp_shares = {ref: pd.read_csv(f"{WORK}/agp_shares_{ref}.csv") for ref in refs}
    for name, (b, X, genus, base) in cohorts.items():
        A = b[["patient_id", "responder", "baseline_strict"]].copy()
        A.insert(0, "cohort", name)
        for col in ["within_30d", "pfs_days", "pfs_event", "treatment", "seq_batch", "country"]:
            if col in b.columns:
                A[col] = b[col]
        qc0 = pd.read_csv(f"{WORK}/capture_{name}_primary.csv", index_col=0)
        A["captured_fraction_primary"] = qc0.loc[A.index, "captured_fraction"].round(4)
        for ref in refs:
            for K in KS:
                for scale in ["rescaled", "native"]:
                    P = pd.read_csv(f"{WORK}/posterior_{name}_{ref}_K{K}_{scale}.csv", index_col=0).loc[A.index]
                    comp = P.idxmax(axis=1)
                    pmax = P.max(axis=1)
                    tag = f"{ref}_K{K}" + ("" if scale == "rescaled" else "_native")
                    A[f"mt_{tag}"] = comp.values
                    A[f"pmax_{tag}"] = pmax.round(4).values
                    if scale == "rescaled":
                        for c in P.columns:
                            A[f"p_{tag}_{c}"] = P[c].round(4).values
                mu = pd.read_csv(f"{WORK}/multinomial_{name}_{ref}_K{K}.csv", index_col=0).loc[A.index]
                A[f"mt_{ref}_K{K}_multinomial"] = mu["modal"].values
                A[f"stability_{ref}_K{K}"] = mu["stability"].round(2).values
                cen = pd.read_csv(f"{WORK}/centroids_{ref}_K{K}.csv", index_col=0)
                Mc = pd.read_csv(f"{WORK}/counts_{name}_{ref}.csv", index_col=0).loc[A.index, cen.index]
                J = jsd_to_centroids(Mc, cen)
                A[f"mt_{ref}_K{K}_jsd"] = J.idxmin(axis=1).values
                if K == 10:
                    NLE = pd.read_csv(f"{WORK}/nle_{name}_{ref}_K{K}_rescaled.csv", index_col=0).loc[A.index]
                    if ref == "noabx":
                        A["upf_pole_noabx"] = (NLE["MT3"] - NLE["MT2"]).round(2).values        # > 0: UPF-high (MT2) prototype fits better
                        A["upf_pole_jsd_noabx"] = (J["MT3"] - J["MT2"]).round(4).values         # > 0: nearer UPF-high centroid
                    else:
                        A["upf_pole_primary"] = (NLE["MT2"] - NLE["MT3"]).round(2).values      # > 0: UPF-enriched (MT3, step 29) fits better than UPF-depleted (MT2)
                a, n_ = A[f"mt_{ref}_K{K}"], A[f"mt_{ref}_K{K}_native"]
                depth_rows.append({"cohort": name, "reference": ref, "K": K, "n": len(A), "argmax_agreement": float((a == n_).mean()),
                                   "agreement_multinomial_modal": float((a == A[f"mt_{ref}_K{K}_multinomial"]).mean()),
                                   "agreement_jsd_nearest": float((a == A[f"mt_{ref}_K{K}_jsd"]).mean()),
                                   "agreement_native_vs_jsd": float((n_ == A[f"mt_{ref}_K{K}_jsd"]).mean()),
                                   "stability_median": float(mu["stability"].median()), "stability_below_0p8": int((mu["stability"] < 0.8).sum()),
                                   "pmax_median_rescaled": float(A[f"pmax_{ref}_K{K}"].median()), "intermediate_rescaled": int((A[f"pmax_{ref}_K{K}"] < INTERMEDIATE).sum()),
                                   "pmax_median_native": float(A[f"pmax_{ref}_K{K}_native"].median()), "intermediate_native": int((A[f"pmax_{ref}_K{K}_native"] < INTERMEDIATE).sum())})
                ag = agp_shares[ref]
                ag = ag[ag["K"] == K].set_index("component")
                counts = a.value_counts()
                lab = A["responder"].astype(str)
                for c in ag.index:
                    n_c = int(counts.get(c, 0))
                    row = {"cohort": name, "reference": ref, "K": K, "component": c, "n": n_c, "share": n_c / len(A),
                           "n_responder": int(((a == c) & (lab == "1")).sum()), "n_nonresponder": int(((a == c) & (lab == "0")).sum()),
                           "n_unlabelled": int(((a == c) & ~lab.isin(["0", "1"])).sum()),
                           "n_strict_baseline": int(((a == c) & (A["baseline_strict"].astype(str) == "1")).sum()),
                           "agp_n": int(ag.loc[c, "n"]), "agp_share": float(ag.loc[c, "share"]),
                           "agp_assignments_file_agreement": float(ag.loc[c, "agreement_with_assignments_all_K"])}
                    row["upf_label_noabx_K10"] = upf_label.get(c, "") if (ref == "noabx" and K == 10) else ""
                    d = dir29.get((K, c)) if ref == "primary" else None
                    row.update({"step29_direction": d[0] if d else "", "step29_direction_bh": d[1] if d else "",
                                "step29_or_Q4_vs_Q1": d[2] if d else np.nan, "step29_or_lo": d[3] if d else np.nan, "step29_or_hi": d[4] if d else np.nan,
                                "step29_q_bh": d[5] if d else np.nan})
                    share_rows.append(row)
        T = pd.read_csv(f"{WORK}/tumap_{name}.csv", index_col=0).loc[A.index]
        A["tumap1"], A["tumap2"] = T["tumap1"].round(4).values, T["tumap2"].round(4).values
        A.index.name = "sample_id"
        A.to_csv(f"{OUT}/assignments_{name}.csv")
        all_assign.append(A)
    shares = pd.DataFrame(share_rows)
    shares.to_csv(f"{OUT}/component_shares.csv", index=False)
    depth = pd.DataFrame(depth_rows)
    depth.to_csv(f"{OUT}/depth_sensitivity.csv", index=False)
    AA = pd.concat(all_assign)
    AA.to_csv(f"{OUT}/assignments_all_cohorts.csv")
    from scipy.stats import spearmanr
    pole_rows = []
    for name in cohorts:
        A = AA[AA["cohort"] == name]
        rho = spearmanr(A["upf_pole_noabx"], A["upf_pole_jsd_noabx"]).correlation
        rho2 = spearmanr(A["upf_pole_noabx"], A["upf_pole_primary"]).correlation
        pole_rows.append({"cohort": name, "n": len(A), "share_nearer_upf_high_noabx": float((A["upf_pole_noabx"] > 0).mean()),
                          "share_nearer_upf_high_jsd_noabx": float((A["upf_pole_jsd_noabx"] > 0).mean()),
                          "share_nearer_upf_enriched_primary": float((A["upf_pole_primary"] > 0).mean()),
                          "sign_agreement_nle_vs_jsd": float(((A["upf_pole_noabx"] > 0) == (A["upf_pole_jsd_noabx"] > 0)).mean()),
                          "spearman_nle_vs_jsd": rho, "spearman_noabx_vs_primary": rho2,
                          "pole_noabx_q25": float(A["upf_pole_noabx"].quantile(.25)), "pole_noabx_median": float(A["upf_pole_noabx"].median()), "pole_noabx_q75": float(A["upf_pole_noabx"].quantile(.75))})
    pole = pd.DataFrame(pole_rows)
    pole.to_csv(f"{OUT}/upf_pole_summary.csv", index=False)
    AA[["cohort", "responder", "baseline_strict", "tumap1", "tumap2"]].to_csv(f"{OUT}/tumap_cohorts.csv")

    # ---- chi-square goodness of fit of each cohort's composition against the AGP shares ----
    from scipy.stats import chisquare
    gof_rows = []
    for (name, ref, K), g in shares.groupby(["cohort", "reference", "K"]):
        obs = g["n"].values.astype(float)
        exp = g["agp_share"].values * obs.sum()
        chi2, p = chisquare(obs, exp / exp.sum() * obs.sum())
        gof_rows.append({"cohort": name, "reference": ref, "K": K, "n": int(obs.sum()), "chi2": chi2, "df": int(len(obs) - 1), "p": p,
                         "max_abs_share_diff": float(np.abs(g["share"] - g["agp_share"]).max())})
    gof = pd.DataFrame(gof_rows)
    gof.to_csv(f"{OUT}/composition_vs_agp_chisq.csv", index=False)

    names = list(cohorts)
    draw_figures(AA, names, shares, dir29, panels=True)   # a full run writes the panels too (2026-12-14)
    plt.close("all")   # 2026-12-14: was plt.close(fig) - `fig` is local to draw_figures since the figio change, so a full run would have raised NameError here

    # ---- report ----
    lines += [f"Cohorts placed: {', '.join(f'{n} ({len(cohorts[n][0])} patients)' for n in names)}. "
              "One sample per patient (earliest stool, step-6 representative run); all patients, response labels as each source defines them; `baseline_strict` kept as a flag.",
              ""] + ([f"Skipped: {s}" for s in skipped] + [""] if skipped else []) + ([f"Note: {s}" for s in col_notes] + [""] if col_notes else [])
    lines += ["References (nothing refit): " + "; ".join(f"**{r}** = {R['root'].replace('/ix1/ddavar/AGP/', '')} step 23 DMM ({len(R['kept'])} lineages + other; AGP n = {R['n_agp']:,}; AGP median genus depth {R['median_depth']:,.0f})" for r, R in refs.items()) + ".",
              f"Posteriors: `DirichletMultinomial::predict` on counts rescaled to the AGP median depth (primary) and on native counts (sensitivity); K = {', '.join(map(str, KS))}. t-UMAP: `uwot::umap_transform` of log2(ppm + 1) on the primary feature set onto the step-26 model.", ""]
    lines += ["## Reads captured by the AGP feature set", "", "| cohort | reference | n | features in reference | present in cohort table | absent | captured fraction median (min-max) | AGP captured median | median genus reads |", "|---|---|---|---|---|---|---|---|---|"]
    for r in cap.itertuples():
        lines.append(f"| {r.cohort} | {r.reference} | {r.n_samples} | {r.features_in_reference} | {r.features_present_in_cohort_table} | {r.features_absent}{' (' + r.absent_lineages + ')' if r.features_absent else ''} | {r.captured_fraction_median:.3f} ({r.captured_fraction_min:.3f}-{r.captured_fraction_max:.3f}) | {r.agp_captured_fraction_median:.3f} | {r.total_genus_reads_median:,.0f} |")
    lines += ["", "## Robustness of the assignment (primary = argmax posterior on counts rescaled to the AGP depth)", "",
              "Agreement of the primary assignment with: the argmax on native-depth counts; the modal component over 25 multinomial re-draws at the AGP depth (stability = share of draws agreeing with the mode); the nearest component by Jensen-Shannon distance to the component's expected proportions. posterior_max is ~1 for nearly every sample at either depth, so `intermediate` (< 0.8) says little here.", "",
              "| cohort | reference | K | n | vs native | vs multinomial modal | vs JSD nearest | native vs JSD | stability median (n < 0.8) | posterior_max median rescaled / native | intermediate rescaled / native |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in depth.itertuples():
        lines.append(f"| {r.cohort} | {r.reference} | {r.K} | {r.n} | {r.argmax_agreement:.2f} | {r.agreement_multinomial_modal:.2f} | {r.agreement_jsd_nearest:.2f} | {r.agreement_native_vs_jsd:.2f} | {r.stability_median:.2f} ({r.stability_below_0p8}) | {r.pmax_median_rescaled:.3f} / {r.pmax_median_native:.3f} | {r.intermediate_rescaled} / {r.intermediate_native} |")
    lines += ["", "## UPF-pole score (continuous substitute for the empty UPF-high / UPF-low grouping)", "",
              "`upf_pole_noabx` = NLE(MT3) - NLE(MT2) under the noabx K = 10 fit (> 0: the UPF-high prototype explains the profile better than the UPF-low one); `upf_pole_jsd_noabx` its Jensen-Shannon twin; `upf_pole_primary` = NLE(MT2) - NLE(MT3) under the primary K = 10 fit (> 0: nearer the step-29 UPF-enriched MT3 than the UPF-depleted MT2).", "",
              "| cohort | n | nearer UPF-high (NLE) | nearer UPF-high (JSD) | sign agreement NLE vs JSD | Spearman NLE vs JSD | nearer UPF-enriched (primary) | Spearman noabx vs primary | pole_noabx median (IQR) |", "|---|---|---|---|---|---|---|---|---|"]
    for r in pole.itertuples():
        lines.append(f"| {r.cohort} | {r.n} | {100 * r.share_nearer_upf_high_noabx:.1f}% | {100 * r.share_nearer_upf_high_jsd_noabx:.1f}% | {r.sign_agreement_nle_vs_jsd:.2f} | {r.spearman_nle_vs_jsd:.2f} | {100 * r.share_nearer_upf_enriched_primary:.1f}% | {r.spearman_noabx_vs_primary:.2f} | {r.pole_noabx_median:.1f} ({r.pole_noabx_q25:.1f} to {r.pole_noabx_q75:.1f}) |")
    for ref in refs:
        lines += ["", f"## Component shares - {ref} reference (% of cohort; AGP share in brackets; R / NR = responders / non-responders in the component; chi2 = goodness of fit to the AGP shares)", ""]
        for K in KS:
            g = shares[(shares["reference"] == ref) & (shares["K"] == K)]
            comps = sorted(g["component"].unique(), key=lambda c: int(c[2:]))
            lines += ["| K = %d | " % K + " | ".join(comps) + " | chi2 GoF p |", "|---|" + "---|" * (len(comps) + 1)]
            if ref == "noabx" and K == 10:
                lines.append("| step-25 label | " + " | ".join(upf_label.get(c, "") for c in comps) + " | |")
            if ref == "primary":
                lines.append("| step-29 UPF direction (BH < 0.05) | " + " | ".join((dir29[(K, c)][1] if (K, c) in dir29 else "") for c in comps) + " | |")
            ag = g.drop_duplicates("component").set_index("component")
            lines.append("| AGP | " + " | ".join(f"{100 * ag.loc[c, 'agp_share']:.1f} (n = {ag.loc[c, 'agp_n']:,})" for c in comps) + " | |")
            for name in names:
                gg = g[g["cohort"] == name].set_index("component")
                pg = gof[(gof["cohort"] == name) & (gof["reference"] == ref) & (gof["K"] == K)]["p"].iloc[0]
                lines.append(f"| {name} | " + " | ".join(f"{100 * gg.loc[c, 'share']:.1f} ({100 * gg.loc[c, 'agp_share']:.1f}) {gg.loc[c, 'n_responder']}R/{gg.loc[c, 'n_nonresponder']}NR" for c in comps) + f" | {pg:.2g} |")
            lines.append("")
    g = shares[(shares["reference"] == "noabx") & (shares["K"] == 10)].copy()
    g["grp"] = g["component"].map(upf_label)
    ag = g.drop_duplicates("component").set_index("component")
    agp_hi, agp_lo = float(ag.loc["MT2", "agp_share"]), float(ag.loc["MT3", "agp_share"])
    hi_c = [c for c, l in upf_label.items() if l == "UPF-high"]; lo_c = [c for c, l in upf_label.items() if l == "UPF-low"]
    ag_hi = float(ag.loc[hi_c, "agp_share"].sum()); ag_lo = float(ag.loc[lo_c, "agp_share"].sum())
    lines += [f"## UPF-high / UPF-low / neutral (noabx step-25 labels at K = 10, read from `{mm_path}`, file modified {mm_mtime}: UPF-high = {'+'.join(hi_c)}, UPF-low = {'+'.join(lo_c)})", "",
              f"| cohort | UPF-high ({'+'.join(hi_c)}) | UPF-low ({'+'.join(lo_c)}) | neutral | AGP noabx: UPF-high / UPF-low |", "|---|---|---|---|---|"]
    for name in names:
        gg = g[g["cohort"] == name].groupby("grp")[["n", "share"]].sum()
        f = lambda k: f"{int(gg.loc[k, 'n']) if k in gg.index else 0} ({100 * (gg.loc[k, 'share'] if k in gg.index else 0):.1f}%)"
        lines.append(f"| {name} | {f('UPF-high')} | {f('UPF-low')} | {f('neutral')} | {100 * ag_hi:.1f}% / {100 * ag_lo:.1f}% |")
    hi_n = {name: int(g[(g["cohort"] == name) & (g["component"].isin(hi_c))]["n"].sum()) for name in names}
    lo_n = {name: int(g[(g["cohort"] == name) & (g["component"].isin(lo_c))]["n"].sum()) for name in names}
    both = [n for n in names if hi_n[n] > 0 and lo_n[n] > 0]
    lines += ["", "Patients in the UPF-high component(s): " + ", ".join(f"{n} {hi_n[n]}" for n in names) + "; in the UPF-low component(s): " + ", ".join(f"{n} {lo_n[n]}" for n in names) + ". "
              + (f"The step-25 UPF-low vs UPF-high contrast can be formed in {', '.join(both)} only" if both else "No cohort has patients in both groups, so the step-25 contrast cannot be formed")
              + " (step 2 reports it as read). The UPF-pole score is built from the MT2 / MT3 prototypes, the two components with the largest and smallest Q4:Q1 odds in AGP, whatever further components the step-25 merge map labels; step 2 also tests the step-29 directions."]
    lines += ["", "![t-UMAP](fig_tumap_cohorts.png)", "", "![shares](fig_component_shares.png)", "",
              "Reading guide: a shotgun cohort whose captured fraction is far below AGP's, or whose composition differs from AGP at every K, is not evidence against the microbiotypes - the detection profiles of 16S V4 and WoLr2 shotgun differ (see the project README); the posteriors give the best-matching AGP component per patient and are used as a grouping variable in step 2, not as a claim that the cohort reproduces the AGP structure.",
              "", "## Outputs"]
    outs = ["assignments_<cohort>.csv (patient-level; cluster only)", "assignments_all_cohorts.csv (cluster only)", "tumap_cohorts.csv (cluster only)", "component_shares.csv", "capture_fraction.csv", "depth_sensitivity.csv",
            "composition_vs_agp_chisq.csv", "upf_pole_summary.csv", "fig_tumap_cohorts.png", "fig_component_shares.png", "variable_codebook.md", "variable_codebook.csv", "commands.sh"]
    lines += [f"- {os.path.abspath(OUT)}/{o}" for o in outs]
    with open(f"{OUT}/report.md", "w") as fh:
        fh.write("\n".join(lines) + "\n")

    cb = AA.drop(columns=[c for c in AA.columns if c.startswith("p_") or c == "patient_id"]).astype(str).replace("nan", "")
    n_var, n_empty = write_variable_codebook(cb, f"{OUT}/variable_codebook.md", f"{OUT}/variable_codebook.csv",
                                             "Cohort comparison step 1 - assignments_all_cohorts.csv codebook (per-component posteriors p_* and patient_id omitted)",
                                             subset=(AA["baseline_strict"].astype(str) == "1"), subset_label="strict baseline (<= 0 d)")
    with open(f"{OUT}/commands.sh", "w") as fh:
        fh.write("#!/bin/bash\n# step 1 of cohort-comparison; run from scp/" + STEP + " (sbatch run.sbatch)\n"
                 "MPLBACKEND=Agg /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python main.py\n"
                 "# main.py calls: " + RSCRIPT + " assign.R predict <work> <ref> <fits.rds> <Ks> <depth> <cohorts> <assignments_all_K.csv>\n"
                 "#                " + RSCRIPT + " assign.R tumap <work> primary <tumap_model.uwot> <genus_ppm.csv> <cohorts>\n")
    print(f"codebook: {n_var} variables with data, {n_empty} empty")
    print("done:", OUT)


if __name__ == "__main__":
    main()
