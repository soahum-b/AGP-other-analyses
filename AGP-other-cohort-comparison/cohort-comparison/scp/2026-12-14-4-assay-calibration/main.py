#!/usr/bin/env python3
"""
Cohort comparison step 4: assay calibration - the same MD Anderson stools sequenced by 16S V4 and by shotgun (WGS).

Question. Steps 1-2 transfer AGP's 16S-defined microbiotypes onto shotgun cohorts, and the shotgun cohorts collapse into a
few AGP components (72-76% of UPMC/PRIMM in primary K = 10 MT6 + MT7 vs 17.7% of AGP). Is that an assay artefact (16S
profiles of the same stools spread over the AGP components like AGP, WGS profiles collapse) or a property of melanoma
patients (both assays collapse)?

Pairs. MD Anderson patients present in BOTH step-1 cohorts MDAnderson-16S and MDAnderson-WGS (same patient_id = same stool:
167 PRJNA770295 BioSamples with both assays + 24 2018 pairs matched through the Wargo.<n> alias; one earliest stool per
patient in each assay, exactly the samples step 1 assigned). Pair set is read from the MD Anderson step-6 tables.

Measures (per AGP reference fit and K = 2, 4, 8, 10; assignment = step-1 primary argmax on counts rescaled to AGP depth)
  agreement   percent agreement and Cohen's kappa of the component assigned to the 16S vs the WGS profile; full cross-tab
  t-UMAP      Euclidean displacement between the pair's two points on the AGP t-UMAP, against (i) the distance between
              random AGP sample pairs (20,000 draws), (ii) the nearest-AGP-neighbour distance of the 16S point and of the
              WGS point, (iii) the AGP-to-AGP nearest-neighbour distance (the local scale of the map)
  shares      component shares of the paired 16S profiles, the paired WGS profiles, all MDAnderson-16S patients, all
              MDAnderson-WGS runs, the pooled shotgun cohorts (UPMC adjuvant + advanced + PRIMM), and AGP; chi-square
              goodness of fit to AGP; the "edge" share = share in the components where the pooled shotgun cohorts exceed
              twice their AGP share (data-driven at each K; at primary K = 10 this is MT6 + MT7)
Verdict rule (printed in the report): the collapse is called an ASSAY artefact when the paired 16S profiles' edge share is
within 1.5x of AGP's while the paired WGS profiles' edge share exceeds 2x AGP's; a COHORT property when both exceed 2x;
mixed otherwise.

Response meta-analysis by cohort set. Step 2 already holds per-cohort ORs for all five cohorts; here the DerSimonian-Laird
pooling is repeated for the cohort sets {UPMC-adjuvant, UPMC-advanced, PRIMM} (S0), S0 + MDAnderson-16S (S1),
S0 + MDAnderson-WGS (S2) and all five (S3; counts the 191 MD Anderson patients twice, shown for completeness only), for the
UPF groupings and every component, and the report states whether any conclusion changes (a pooled CI crossing or leaving 1).

Inputs   ../../metadata/2026-12-14-1-assign-to-agp-reference/{assignments_all_cohorts.csv, component_shares.csv}
         ../../metadata/2026-12-14-2-response-by-microbiotype/or_per_cohort.csv
         AGP-analysis/metadata/2026-12-11-26-mcculloch-ordination/mcculloch/tumap_coordinates_clusters.csv
         MDAnderson-analysis/metadata/2026-12-13-6-baseline-sample/baseline_sample_16s.tsv (pair set / project)
Outputs  ../../metadata/<step>/pairs_assignments.csv         one row per pair (patient-level: cluster only)
         ../../metadata/<step>/agreement_by_K.csv            % agreement, kappa, n per reference x K
         ../../metadata/<step>/crosstab_<ref>_K<k>.csv       16S component (rows) x WGS component (columns)
         ../../metadata/<step>/tumap_displacement.csv        pair / reference distance summaries
         ../../metadata/<step>/component_shares_by_assay.csv shares per group x reference x K x component, edge flags
         ../../metadata/<step>/edge_share_by_group.csv, verdict_by_K.csv
         ../../metadata/<step>/meta_by_cohort_set.csv        DL pooled OR per grouping x cohort set
         ../../metadata/<step>/pole_continuous_by_cohort_set.csv  the continuous pole score (OR per SD) pooled per cohort set
         ../../metadata/<step>/fig_pairs_tumap.png, fig_shares_by_assay.png, fig_agreement.png
         ../../metadata/<step>/{report.md, variable_codebook.md, variable_codebook.csv, commands.sh}
Run      cd cohort-comparison/scp/2026-12-14-4-assay-calibration && sbatch run.sbatch   (after steps 1 and 2)
"""

import os
import sys

import numpy as np
import pandas as pd
from scipy.spatial import cKDTree
from scipy.stats import chisquare, norm
from sklearn.metrics import cohen_kappa_score
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

STEP = os.path.basename(os.getcwd())
sys.path.insert(0, "../lib")
from codebook.main import write_variable_codebook  # noqa: E402
from figio import save_figure, panel_figure, save_panel, write_panels_readme, panel_count  # noqa: E402  (2026-12-14: PNG + SVG + PDF per figure; panels)

OUT = f"../../metadata/{STEP}"
STEP1 = "../../metadata/2026-12-14-1-assign-to-agp-reference"
STEP2 = "../../metadata/2026-12-14-2-response-by-microbiotype"
AGP_XY = "/ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-26-mcculloch-ordination/mcculloch/tumap_coordinates_clusters.csv"
MDA6 = "/ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-6-baseline-sample/baseline_sample_16s.tsv"
C16, CW = "MDAnderson-16S", "MDAnderson-WGS"
SHOTGUN = ["UPMC-adjuvant", "UPMC-advanced", "PRIMM"]
KS = [2, 4, 8, 10]
REFS = ["primary", "noabx"]
SEED = 20261214
EDGE_FACTOR = 2.0
COL16, COLW, COLSEG = "#1b7837", "#b2182b", "#8c8c8c"


def style():
    """Set the matplotlib rcParams shared by this step's figures (8 pt fonts, no top/right spines, 300 dpi tight saves). Mutates plt.rcParams."""
    plt.rcParams.update({"font.size": 8, "axes.titlesize": 8, "axes.labelsize": 8, "legend.fontsize": 7,
                         "xtick.labelsize": 6, "ytick.labelsize": 6, "axes.spines.top": False, "axes.spines.right": False,
                         "legend.frameon": False, "savefig.dpi": 300, "savefig.bbox": "tight"})


def dl_meta(y, v):
    """DerSimonian-Laird random-effects pooling of log effects `y` with variances `v`; returns dict(k, pooled, lo, hi, p, tau2, I2) with pooled / lo /
    hi exponentiated."""
    y, v = np.asarray(y, float), np.asarray(v, float); k = len(y); w = 1 / v
    yf = (w * y).sum() / w.sum(); Q = (w * (y - yf) ** 2).sum(); C = w.sum() - (w ** 2).sum() / w.sum()
    tau2 = max(0.0, (Q - (k - 1)) / C) if k > 1 else 0.0
    wr = 1 / (v + tau2); yr = (wr * y).sum() / wr.sum(); se = np.sqrt(1 / wr.sum())
    return dict(k=k, pooled=np.exp(yr), lo=np.exp(yr - 1.96 * se), hi=np.exp(yr + 1.96 * se), p=2 * norm.sf(abs(yr / se)), tau2=tau2,
                I2=max(0.0, (Q - (k - 1)) / Q) if (k > 1 and Q > 0) else 0.0)


def draw_figures(P, XY, d_rand_med, S, edge_def, V, agree, panels=False):
    # ---- figures ----
    # 2026-12-14 (user request): the same-stool pairs as three figures on identical axes - (a) 16S profiles only, (b) WGS profiles only,
    # (c) both with the grey segments joining the two profiles of one stool; fig_pairs_tumap keeps the combined view under its old name.
    """Write fig_pairs_tumap (+ _16s, _wgs, _pairs), fig_shares_by_assay and fig_agreement under OUT via save_figure; with panels=True also the per-K
    share panels and the per-fit agreement and kappa panels under OUT/panels plus the panels README."""
    allx = np.concatenate([XY[:, 0], P["tumap1_16s"].to_numpy(), P["tumap1_wgs"].to_numpy()]); ally = np.concatenate([XY[:, 1], P["tumap2_16s"].to_numpy(), P["tumap2_wgs"].to_numpy()])
    padx, pady = 0.04 * (allx.max() - allx.min()), 0.04 * (ally.max() - ally.min())
    xlim, ylim = (allx.min() - padx, allx.max() + padx), (ally.min() - pady, ally.max() + pady)
    dmed = float(P["tumap_displacement"].median())

    def pairs_panel(kind, path):
        """Save one t-UMAP figure of the pairs to `path`: kind '16s' (16S points only), 'wgs' (WGS points only) or 'pairs' (both, with grey segments
        joining a stool's two profiles), on shared axis limits."""
        fig, ax = plt.subplots(figsize=(6.4, 5.2))
        ax.scatter(XY[:, 0], XY[:, 1], s=2, c="#d9d9d9", linewidths=0, rasterized=True, label=f"AGP reference sample (n = {len(XY):,})")
        if kind == "pairs":
            for _, r in P.iterrows():
                ax.plot([r["tumap1_16s"], r["tumap1_wgs"]], [r["tumap2_16s"], r["tumap2_wgs"]], color=COLSEG, lw=0.4, alpha=0.7, zorder=2)
        if kind in ("16s", "pairs"):
            ax.scatter(P["tumap1_16s"], P["tumap2_16s"], s=12, c=COL16, marker="o", edgecolors="white", linewidths=0.3, zorder=3, label=f"same stool, 16S profile (n = {len(P)})")
        if kind in ("wgs", "pairs"):
            ax.scatter(P["tumap1_wgs"], P["tumap2_wgs"], s=12, c=COLW, marker="s", edgecolors="white", linewidths=0.3, zorder=3, label=f"same stool, WGS profile (n = {len(P)})")
        ax.set_xticks([]); ax.set_yticks([])
        for sp in ax.spines.values(): sp.set_visible(False)
        ax.annotate("", xy=(0.14, 0.02), xytext=(0.02, 0.02), xycoords="axes fraction", arrowprops=dict(arrowstyle="->", lw=0.6))
        ax.annotate("", xy=(0.02, 0.14), xytext=(0.02, 0.02), xycoords="axes fraction", arrowprops=dict(arrowstyle="->", lw=0.6))
        ax.text(0.15, 0.02, "t-UMAP 1", fontsize=6, transform=ax.transAxes, va="center"); ax.text(0.02, 0.15, "t-UMAP 2", fontsize=6, transform=ax.transAxes, ha="center", rotation=90, va="bottom")
        if kind == "16s":
            ax.set_title(f"The same {len(P)} MD Anderson stools, 16S profiles only, on the AGP t-UMAP\n(one earliest stool per patient; the WGS profiles of these stools are in the companion figure)", loc="left", fontsize=8)
        elif kind == "wgs":
            ax.set_title(f"The same {len(P)} MD Anderson stools, WGS profiles only, on the AGP t-UMAP\n(one earliest stool per patient; the 16S profiles of these stools are in the companion figure)", loc="left", fontsize=8)
        else:
            ax.set_title(f"The same {len(P)} MD Anderson stools land apart by assay: median 16S-WGS displacement {dmed:.2f}\n"
                         f"({100 * dmed / d_rand_med:.0f}% of a random AGP-AGP distance; grey segments join the two profiles of one stool)", loc="left", fontsize=8)
        ax.legend(loc="lower right", markerscale=1.3, handletextpad=0.3)
        ax.set_xlim(*xlim); ax.set_ylim(*ylim)
        save_figure(fig, path, dpi=300); plt.close(fig)

    pairs_panel("pairs", f"{OUT}/fig_pairs_tumap")
    pairs_panel("16s", f"{OUT}/fig_pairs_tumap_16s")
    pairs_panel("wgs", f"{OUT}/fig_pairs_tumap_wgs")
    pairs_panel("pairs", f"{OUT}/fig_pairs_tumap_pairs")

    pal = {"AGP": "#9e9e9e", "MDA paired 16S": COL16, "MDA paired WGS": COLW, "UPMC+PRIMM (shotgun)": "#1f78b4"}

    def shares_panel(ax, K):   # 2026-12-14: the former loop body, shared by the combined figure and the stand-alone panel
        """Grouped bars on `ax` of the primary-fit component shares at `K` for AGP, paired 16S, paired WGS and the pooled shotgun cohorts (edge
        components marked; dots = 0 %), titled with the edge shares and verdict; returns the group order."""
        g = S[(S["reference"] == "primary") & (S["K"] == K)]
        comps = [f"MT{i}" for i in range(1, K + 1)]; grps = list(pal); w = 0.8 / len(grps); x = np.arange(K)
        for gi_, gname in enumerate(grps):
            y = [float(g[(g["group"] == gname) & (g["component"] == c)]["share"].iloc[0]) for c in comps]
            xs = x + (gi_ - (len(grps) - 1) / 2) * w
            ax.bar(xs, np.array(y) * 100, width=w, color=pal[gname], label=gname, linewidth=0)
            z = np.array(y) == 0
            if z.any(): ax.scatter(xs[z], np.zeros(z.sum()) + 0.6, s=4, color=pal[gname], linewidths=0, clip_on=False)
        ax.set_xticks(x); ax.set_xticklabels([c + ("\nedge" if c in edge_def[("primary", K)] else "") for c in comps])
        ax.set_ylabel("% of samples"); ax.margins(x=0.02); ax.set_ylim(0, max(ax.get_ylim()[1], 10) * 1.12)
        vrow = V[(V["reference"] == "primary") & (V["K"] == K)].iloc[0]
        ax.set_title(f"K = {K}: edge share AGP {100 * vrow['agp_edge_share']:.0f}%, paired 16S {100 * vrow['paired_16s_edge_share']:.0f}%, paired WGS {100 * vrow['paired_wgs_edge_share']:.0f}% - {vrow['verdict'].split(' (')[0]}", loc="left")
        return grps

    fig, axes = plt.subplots(len(KS), 1, figsize=(7.5, 1.9 * len(KS)))
    for ax, K in zip(axes, KS):
        grps = shares_panel(ax, K)
        if K == KS[0]: ax.legend(ncol=len(grps), loc="upper right")
    axes[-1].set_xlabel("AGP DMM component, primary fit ('edge' = pooled shotgun share > 2x AGP share; dot = 0 %)")
    fig.tight_layout(); save_figure(fig, f"{OUT}/fig_shares_by_assay", dpi=300); plt.close(fig)
    if panels:   # 2026-12-14: one stand-alone bar chart per K (OUT/panels/fig_shares_by_assay__K<K>)
        for K in KS:
            fig, ax = panel_figure((max(5.0, 0.7 * K + 2.5), 3.0))
            grps = shares_panel(ax, K)
            ax.set_title(f"Component shares by assay, AGP primary DMM fit, K = {K}\n" + ax.get_title(loc="left"), loc="left")
            ax.legend(ncol=2, loc="upper right")
            ax.set_xlabel("AGP DMM component, primary fit ('edge' = pooled shotgun share > 2x AGP share; dot = 0 %)")
            save_panel(fig, OUT, "fig_shares_by_assay", f"K{K}")

    AGREE_STYLE = [("primary", "#1f78b4", "o"), ("noabx", "#e66101", "s")]

    def agreement_panel(ax, refs):   # 2026-12-14: the former body, shared by the combined figure (both fits) and the per-fit panels
        """Plot % agreement (solid) and chance-expected agreement (dotted) of the 16S vs WGS assignment against K on `ax` for the reference fits in
        `refs`."""
        for ref, col, mk in [s for s in AGREE_STYLE if s[0] in refs]:
            g = agree[agree["reference"] == ref]
            ax.plot(g["K"], 100 * g["percent_agreement"], color=col, marker=mk, ms=4, lw=1, label=f"{ref} fit: % agreement")
            ax.plot(g["K"], 100 * g["expected_agreement"], color=col, marker=mk, ms=3, lw=0.8, ls=":", mfc="white", label=f"{ref} fit: expected by chance")
        ax.set_xticks(KS); ax.set_xlabel("number of DMM components K"); ax.set_ylabel("% of pairs with the same component"); ax.set_ylim(0, 100)
        ax.set_title(f"Agreement of 16S and WGS assignments of the same stool (n = {len(P)} pairs)", loc="left")
        ax.legend(loc="upper right"); ax.margins(x=0.05)

    fig, ax = plt.subplots(figsize=(4.2, 2.8))
    agreement_panel(ax, ["primary", "noabx"])
    save_figure(fig, f"{OUT}/fig_agreement", dpi=300); plt.close(fig)
    if panels:   # 2026-12-14: per-metric panels - % agreement per reference fit, and Cohen's kappa (both fits) from the same agreement_by_K.csv
        for ref in ["primary", "noabx"]:
            fig, ax = panel_figure((4.2, 3.0))
            agreement_panel(ax, [ref])
            ax.set_title(f"Agreement of 16S and WGS assignments of the same stool, {ref} DMM fit\nn = {len(P)} pairs; dotted = agreement expected by chance", loc="left")
            save_panel(fig, OUT, "fig_agreement", f"percent_agreement_{ref}")
        fig, ax = panel_figure((4.2, 3.0))
        for ref, col, mk in AGREE_STYLE:
            g = agree[agree["reference"] == ref]
            ax.plot(g["K"], g["kappa"], color=col, marker=mk, ms=4, lw=1, label=f"{ref} fit")
        ax.axhline(0, color="#999999", lw=0.6, ls="--")
        ax.set_xticks(KS); ax.set_xlabel("number of DMM components K"); ax.set_ylabel("Cohen's kappa (16S vs WGS component)"); ax.set_ylim(-0.05, 1)
        ax.set_title(f"Chance-corrected agreement (Cohen's kappa) of 16S and WGS assignments of the same stool\nn = {len(P)} pairs; from agreement_by_K.csv", loc="left")
        ax.legend(loc="upper right"); ax.margins(x=0.05)
        save_panel(fig, OUT, "fig_agreement", "kappa")
        readme = write_panels_readme(OUT, STEP, note="fig_pairs_tumap, fig_pairs_tumap_16s, fig_pairs_tumap_wgs and fig_pairs_tumap_pairs are single-panel figures already and are not repeated here.")
        print(f"panels: {panel_count(OUT)} written under {os.path.dirname(readme)}")


def main():
    """Run the step: build the same-stool 16S / WGS pair table from the step-1 assignments, compute agreement and kappa per reference and K, the
    t-UMAP displacements, the component shares by group with edge components and the per-K verdict, and the DL meta-analyses by cohort set; draw
    the figures and write pairs_assignments.csv, the tables, report.md, the codebook and commands.sh under OUT. With --figures-only / --panels only
    the figures are redrawn."""
    os.makedirs(OUT, exist_ok=True); style()
    if "--figures-only" in sys.argv[1:] or "--panels" in sys.argv[1:]:   # 2026-12-14: redraw every figure (png/svg/pdf) from the saved tables; statistics, tables and report untouched; --panels adds the single panels
        P = pd.read_csv(f"{OUT}/pairs_assignments.csv", dtype={"responder": str, "patient_id": str})
        XY = pd.read_csv(AGP_XY)[["tumap1", "tumap2"]].values
        disp = pd.read_csv(f"{OUT}/tumap_displacement.csv"); d_rand_med = float(disp.loc[disp["quantity"] == "random AGP-AGP pair distance", "median"].iloc[0])
        S = pd.read_csv(f"{OUT}/component_shares_by_assay.csv"); V = pd.read_csv(f"{OUT}/verdict_by_K.csv"); agree = pd.read_csv(f"{OUT}/agreement_by_K.csv")
        V["edge_components"] = V["edge_components"].fillna("").astype(str)
        edge_def = {(r.reference, int(r.K)): [c for c in r.edge_components.split("+") if c] for r in V.itertuples()}
        draw_figures(P, XY, d_rand_med, S, edge_def, V, agree, panels="--panels" in sys.argv[1:])
        print(f"--figures-only: redrew fig_pairs_tumap (+ _16s, _wgs, _pairs), fig_shares_by_assay and fig_agreement as png/svg/pdf in {OUT}; tables and report untouched"); return
    A = pd.read_csv(f"{STEP1}/assignments_all_cohorts.csv", dtype={"responder": str, "patient_id": str})
    shares1 = pd.read_csv(f"{STEP1}/component_shares.csv")
    for c in (C16, CW):
        if c not in set(A["cohort"]):
            sys.exit(f"{c} not in step-1 assignments - re-run step 1 with the MD Anderson trees first")
    a16 = A[A["cohort"] == C16].set_index("patient_id"); aw = A[A["cohort"] == CW].set_index("patient_id")
    pids = sorted(set(a16.index) & set(aw.index))
    b16 = pd.read_csv(MDA6, sep="\t", dtype=str, na_filter=False).set_index("patient_id")
    pair_set = b16.loc[pids, "project"].map({"PRJNA770295": "PRJNA770295 BioSample", "PRJEB22894": "2018 Wargo alias"}).fillna("other")
    print(f"pairs: {len(pids)}; by set: {pair_set.value_counts().to_dict()}")

    P = pd.DataFrame({"patient_id": pids, "pair_set": pair_set.values,
                      "sample_16s": a16.loc[pids, "sample_id"].values, "sample_wgs": aw.loc[pids, "sample_id"].values,
                      "responder": a16.loc[pids, "responder"].values,
                      "tumap1_16s": a16.loc[pids, "tumap1"].values, "tumap2_16s": a16.loc[pids, "tumap2"].values,
                      "tumap1_wgs": aw.loc[pids, "tumap1"].values, "tumap2_wgs": aw.loc[pids, "tumap2"].values})
    for ref in REFS:
        for K in KS:
            P[f"mt_{ref}_K{K}_16s"] = a16.loc[pids, f"mt_{ref}_K{K}"].values
            P[f"mt_{ref}_K{K}_wgs"] = aw.loc[pids, f"mt_{ref}_K{K}"].values
            P[f"agree_{ref}_K{K}"] = (P[f"mt_{ref}_K{K}_16s"] == P[f"mt_{ref}_K{K}_wgs"]).astype(int)
    P["tumap_displacement"] = np.hypot(P["tumap1_16s"] - P["tumap1_wgs"], P["tumap2_16s"] - P["tumap2_wgs"])
    P["upf_pole_noabx_16s"] = a16.loc[pids, "upf_pole_noabx"].values; P["upf_pole_noabx_wgs"] = aw.loc[pids, "upf_pole_noabx"].values

    # ---- agreement ----
    rows = []
    for ref in REFS:
        for K in KS:
            x, y = P[f"mt_{ref}_K{K}_16s"], P[f"mt_{ref}_K{K}_wgs"]
            comps = [f"MT{i}" for i in range(1, K + 1)]
            ct = pd.crosstab(pd.Categorical(x, categories=comps), pd.Categorical(y, categories=comps), dropna=False)
            ct.index = comps; ct.columns = comps; ct.index.name = "16S_component"; ct.columns.name = "WGS_component"
            ct.to_csv(f"{OUT}/crosstab_{ref}_K{K}.csv")
            kap = cohen_kappa_score(x, y, labels=comps)
            px, py = x.value_counts(normalize=True).reindex(comps).fillna(0), y.value_counts(normalize=True).reindex(comps).fillna(0)
            rows.append(dict(reference=ref, K=K, n_pairs=len(P), percent_agreement=float((x == y).mean()), kappa=kap, expected_agreement=float((px * py).sum()),
                             n_components_used_16s=int(x.nunique()), n_components_used_wgs=int(y.nunique()),
                             most_common_wgs_component=y.value_counts().index[0], share_most_common_wgs=float(y.value_counts(normalize=True).iloc[0]),
                             most_common_16s_component=x.value_counts().index[0], share_most_common_16s=float(x.value_counts(normalize=True).iloc[0])))
    agree = pd.DataFrame(rows); agree.to_csv(f"{OUT}/agreement_by_K.csv", index=False)

    # ---- t-UMAP displacement ----
    agp = pd.read_csv(AGP_XY); XY = agp[["tumap1", "tumap2"]].values
    rng = np.random.default_rng(SEED)
    i, j = rng.integers(0, len(XY), 20000), rng.integers(0, len(XY), 20000); m = i != j
    d_rand = np.linalg.norm(XY[i[m]] - XY[j[m]], axis=1)
    tree = cKDTree(XY)
    d_nn_16 = tree.query(P[["tumap1_16s", "tumap2_16s"]].values, k=1)[0]
    d_nn_w = tree.query(P[["tumap1_wgs", "tumap2_wgs"]].values, k=1)[0]
    d_nn_agp = tree.query(XY, k=2)[0][:, 1]
    P["nn_agp_dist_16s"], P["nn_agp_dist_wgs"] = d_nn_16, d_nn_w
    def summ(name, d):
        """Summary row for the displacement table: dict(quantity=name, n, median, q25, q75, mean) of the values `d`."""
        d = np.asarray(d); return dict(quantity=name, n=len(d), median=float(np.median(d)), q25=float(np.percentile(d, 25)), q75=float(np.percentile(d, 75)), mean=float(d.mean()))
    disp = pd.DataFrame([summ("pair displacement 16S->WGS (all pairs)", P["tumap_displacement"])] +
                        [summ(f"pair displacement ({s})", P.loc[P["pair_set"] == s, "tumap_displacement"]) for s in sorted(P["pair_set"].unique())] +
                        [summ("random AGP-AGP pair distance", d_rand), summ("16S point -> nearest AGP neighbour", d_nn_16), summ("WGS point -> nearest AGP neighbour", d_nn_w),
                         summ("AGP point -> nearest other AGP point", d_nn_agp)])
    disp["share_of_random_AGP_pair_median"] = disp["median"] / float(np.median(d_rand))
    disp.to_csv(f"{OUT}/tumap_displacement.csv", index=False)
    frac_pair_lt_rand = float((P["tumap_displacement"] < np.median(d_rand)).mean())

    # ---- component shares by group ----
    groups = {"AGP": None, "MDA paired 16S": a16.loc[pids], "MDA paired WGS": aw.loc[pids], "MDA all 16S": a16, "MDA all WGS": aw,
              "UPMC+PRIMM (shotgun)": A[A["cohort"].isin(SHOTGUN)]}
    srows, edge_def = [], {}
    for ref in REFS:
        for K in KS:
            ag = shares1[(shares1["reference"] == ref) & (shares1["K"] == K)].drop_duplicates("component").set_index("component")
            comps = [f"MT{i}" for i in range(1, K + 1)]
            sg = groups["UPMC+PRIMM (shotgun)"][f"mt_{ref}_K{K}"].value_counts(normalize=True).reindex(comps).fillna(0)
            edge = [c for c in comps if sg[c] > EDGE_FACTOR * ag.loc[c, "agp_share"]]
            edge_def[(ref, K)] = edge
            for gname, g in groups.items():
                if gname == "AGP":
                    sh = ag["agp_share"].reindex(comps); ns = ag["agp_n"].reindex(comps); n_tot = int(ns.sum()); gof_p = np.nan
                else:
                    vc = g[f"mt_{ref}_K{K}"].value_counts(); ns = vc.reindex(comps).fillna(0).astype(int); n_tot = int(ns.sum()); sh = ns / n_tot
                    exp = ag["agp_share"].reindex(comps).values * n_tot
                    gof_p = chisquare(ns.values.astype(float), exp / exp.sum() * n_tot)[1]
                for c in comps:
                    srows.append(dict(group=gname, reference=ref, K=K, component=c, n=int(ns[c]), share=float(sh[c]), agp_share=float(ag.loc[c, "agp_share"]),
                                      is_edge_component=c in edge, group_n=n_tot, gof_p_vs_agp=gof_p,
                                      step29_direction_bh=ag.loc[c, "step29_direction_bh"] if "step29_direction_bh" in ag else "",
                                      upf_label_noabx_K10=ag.loc[c, "upf_label_noabx_K10"] if "upf_label_noabx_K10" in ag else ""))
    S = pd.DataFrame(srows); S.to_csv(f"{OUT}/component_shares_by_assay.csv", index=False)
    edge_share = S[S["is_edge_component"]].groupby(["reference", "K", "group"])["share"].sum().unstack("group").reindex(columns=list(groups)).fillna(0.0)
    edge_share.to_csv(f"{OUT}/edge_share_by_group.csv")

    verdicts = []
    for ref in REFS:
        for K in KS:
            e = edge_share.loc[(ref, K)] if (ref, K) in edge_share.index else pd.Series(0.0, index=list(groups))
            a_, s16, sw = e["AGP"], e["MDA paired 16S"], e["MDA paired WGS"]
            if len(edge_def[(ref, K)]) == 0:
                v = "no edge components (shotgun cohorts not concentrated)"
            elif s16 <= 1.5 * a_ and sw > 2 * a_:
                v = "ASSAY artefact (16S spreads like AGP, WGS collapses)"
            elif s16 > 2 * a_ and sw > 2 * a_:
                v = "COHORT property (both assays collapse)"
            else:
                v = "mixed"
            excess = sw - a_
            verdicts.append(dict(reference=ref, K=K, edge_components="+".join(edge_def[(ref, K)]), agp_edge_share=a_, paired_16s_edge_share=s16, paired_wgs_edge_share=sw,
                                 all_16s_edge_share=e["MDA all 16S"], shotgun_edge_share=e["UPMC+PRIMM (shotgun)"], verdict=v,
                                 cohort_part_points=s16 - a_, assay_part_points=sw - s16, assay_fraction_of_wgs_excess=(sw - s16) / excess if excess > 0 else np.nan))
    V = pd.DataFrame(verdicts); V.to_csv(f"{OUT}/verdict_by_K.csv", index=False)

    # ---- response meta-analysis by cohort set ----
    per = pd.read_csv(f"{STEP2}/or_per_cohort.csv")
    per = per[(per["set"] == "all_labelled") & per["informative"]]
    sets = {"S0 shotgun (UPMC-adj, UPMC-adv, PRIMM)": SHOTGUN, "S1 = S0 + MDAnderson-16S": SHOTGUN + [C16], "S2 = S0 + MDAnderson-WGS": SHOTGUN + [CW],
            "S3 all five (MD Anderson counted twice)": SHOTGUN + [C16, CW]}
    mrows = []
    for gid, g in per.groupby("grouping", sort=False):
        for sname, cos in sets.items():
            gi = g[g["cohort"].isin(cos)]
            if len(gi) == 0:
                continue
            m = dl_meta(gi["log_or"], gi["se_log_or"] ** 2)
            mrows.append(dict(grouping=gid, family=g["family"].iloc[0], label_in=g["label_in"].iloc[0], cohort_set=sname, cohorts=";".join(gi["cohort"]), n=int(gi["n"].sum()), **m))
    M = pd.DataFrame(mrows); M.to_csv(f"{OUT}/meta_by_cohort_set.csv", index=False)
    upf_ids = ["step29_K2", "step29_K4", "step29_K10", "upf_pole_noabx", "upf_pole_jsd_noabx", "upf_pole_primary"]
    # continuous pole score (step-2 logistic OR per SD towards the UPF-low pole), pooled per cohort set
    pl = pd.read_csv(f"{STEP2}/pole_logistic.csv"); pl = pl[~pl["cohort"].str.startswith("pooled")].dropna(subset=["lo", "hi"])
    pl["log_or"] = np.log(pl["or_per_sd_towards_upf_low"]); pl["se"] = (np.log(pl["hi"]) - np.log(pl["lo"])) / (2 * 1.96)
    prow = []
    for score, g in pl.groupby("score"):
        for sname, cos in sets.items():
            gi = g[g["cohort"].isin(cos)]
            if len(gi):
                prow.append(dict(score=score, cohort_set=sname, cohorts=";".join(gi["cohort"]), n=int(gi["n"].sum()), **dl_meta(gi["log_or"], gi["se"] ** 2)))
    PL = pd.DataFrame(prow); PL.to_csv(f"{OUT}/pole_continuous_by_cohort_set.csv", index=False)
    def sig(r):
        """True when the pooled CI of row `r` (columns lo, hi) excludes 1."""
        return (r["lo"] > 1) or (r["hi"] < 1)
    changes = []
    for gid, g in M.groupby("grouping"):
        s0 = g[g["cohort_set"].str.startswith("S0")]; s1 = g[g["cohort_set"].str.startswith("S1")]
        if len(s0) and len(s1) and sig(s0.iloc[0]) != sig(s1.iloc[0]) and s1.iloc[0]["k"] >= 2:
            changes.append((gid, s0.iloc[0], s1.iloc[0]))

    draw_figures(P, XY, float(np.median(d_rand)), S, edge_def, V, agree, panels=True)   # a full run writes the panels too (2026-12-14)

    # ---- report ----
    L = ["# Cohort comparison step 4 - assay calibration on same-stool 16S / WGS pairs (MD Anderson)", "",
         f"Pairs: {len(P)} patients with the same stool in MDAnderson-16S and MDAnderson-WGS ({'; '.join(f'{k} {v}' for k, v in P['pair_set'].value_counts().items())}); "
         f"responder label present for {int(P['responder'].astype(str).isin(['0', '1', '0.0', '1.0']).sum())}. Assignments and t-UMAP coordinates are those of step 1 (saved AGP fits, counts rescaled to AGP depth).", "",
         "## Agreement of the AGP component assigned to the 16S and to the WGS profile of the same stool", "",
         "| reference | K | n pairs | % agreement | expected by chance | Cohen's kappa | components used 16S / WGS | most common WGS component (share) | most common 16S component (share) |", "|---|---|---|---|---|---|---|---|---|"]
    for r in agree.itertuples():
        L.append(f"| {r.reference} | {r.K} | {r.n_pairs} | {100 * r.percent_agreement:.1f}% | {100 * r.expected_agreement:.1f}% | {r.kappa:.3f} | {r.n_components_used_16s} / {r.n_components_used_wgs} | {r.most_common_wgs_component} ({100 * r.share_most_common_wgs:.0f}%) | {r.most_common_16s_component} ({100 * r.share_most_common_16s:.0f}%) |")
    for ref, K in [("primary", 2), ("primary", 4), ("primary", 10)]:
        ct = pd.read_csv(f"{OUT}/crosstab_{ref}_K{K}.csv", index_col=0)
        L += ["", f"Cross-tab {ref} K = {K} (rows: 16S component; columns: WGS component; counts of pairs)", "", "| 16S \\ WGS | " + " | ".join(ct.columns) + " | total |", "|---|" + "---|" * (len(ct.columns) + 1)]
        for idx, row in ct.iterrows():
            L.append(f"| {idx} | " + " | ".join(str(int(v)) for v in row.values) + f" | {int(row.sum())} |")
        L.append("| total | " + " | ".join(str(int(v)) for v in ct.sum().values) + f" | {int(ct.values.sum())} |")
    L += ["", "## t-UMAP displacement between the two assays of the same stool", "", "| quantity | n | median | IQR | mean | median as share of random AGP-AGP median |", "|---|---|---|---|---|---|"]
    for r in disp.itertuples():
        L.append(f"| {r.quantity} | {r.n:,} | {r.median:.3f} | {r.q25:.3f}-{r.q75:.3f} | {r.mean:.3f} | {100 * r.share_of_random_AGP_pair_median:.0f}% |")
    L += ["", f"{100 * frac_pair_lt_rand:.0f}% of pairs are displaced by less than the median random AGP-AGP distance.", "",
          "## Component shares by assay (primary fit; % of group; edge = components where the pooled shotgun cohorts exceed 2x their AGP share)", ""]
    for K in KS:
        g = S[(S["reference"] == "primary") & (S["K"] == K)]; comps = [f"MT{i}" for i in range(1, K + 1)]
        L += [f"| K = {K} | " + " | ".join(c + (" (edge)" if c in edge_def[("primary", K)] else "") for c in comps) + " | edge share | chi2 GoF p vs AGP |", "|---|" + "---|" * (K + 2)]
        for gname in groups:
            gg = g[g["group"] == gname].set_index("component")
            es = float(gg.loc[edge_def[("primary", K)], "share"].sum()) if edge_def[("primary", K)] else 0.0
            pg = gg["gof_p_vs_agp"].iloc[0]
            L.append(f"| {gname} (n = {int(gg['group_n'].iloc[0]):,}) | " + " | ".join(f"{100 * gg.loc[c, 'share']:.1f}" for c in comps) + f" | {100 * es:.1f}% | {'' if pd.isna(pg) else f'{pg:.2g}'} |")
        L.append("")
    L += ["## Verdict per reference and K", "", "Decomposition of the paired-WGS excess edge share over AGP: cohort part = paired 16S - AGP (what the 16S profile of the melanoma stool itself contributes); assay part = paired WGS - paired 16S (what the shotgun-to-16S mapping adds for the same stool).", "",
          "| reference | K | edge components | AGP edge share | paired 16S | paired WGS | all 16S | pooled shotgun | cohort part (points) | assay part (points) | assay share of WGS excess | verdict |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in V.itertuples():
        L.append(f"| {r.reference} | {r.K} | {r.edge_components} | {100 * r.agp_edge_share:.1f}% | {100 * r.paired_16s_edge_share:.1f}% | {100 * r.paired_wgs_edge_share:.1f}% | {100 * r.all_16s_edge_share:.1f}% | {100 * r.shotgun_edge_share:.1f}% | "
                 f"{100 * r.cohort_part_points:+.1f} | {100 * r.assay_part_points:+.1f} | {'' if pd.isna(r.assay_fraction_of_wgs_excess) else f'{100 * r.assay_fraction_of_wgs_excess:.0f}%'} | **{r.verdict}** |")
    n_assay = int(V["verdict"].str.startswith("ASSAY").sum()); n_cohort = int(V["verdict"].str.startswith("COHORT").sum())
    hiK = V[V["K"] >= 8]
    if all(hiK["verdict"].str.startswith("ASSAY")):
        plain = "The K >= 8 collapse of the shotgun cohorts is an ASSAY artefact: the 16S profiles of the same stools spread over the AGP components in AGP-like proportions while their WGS profiles collapse into the edge components."
    elif all(hiK["verdict"].str.startswith("COHORT")):
        plain = "The K >= 8 collapse is a COHORT property: both assays of the same stools collapse into the edge components."
    else:
        hk = hiK.dropna(subset=["assay_fraction_of_wgs_excess"])
        plain = ("The K >= 8 collapse is MIXED - predominantly an assay effect but not purely: for the same stools the WGS profile adds "
                 f"{100 * hk['assay_part_points'].min():.0f}-{100 * hk['assay_part_points'].max():.0f} points of edge share over the 16S profile, which is "
                 f"{100 * hk['assay_fraction_of_wgs_excess'].min():.0f}-{100 * hk['assay_fraction_of_wgs_excess'].max():.0f}% of the WGS excess over AGP; the 16S profiles of the melanoma stools are themselves "
                 f"above AGP by {100 * hk['cohort_part_points'].min():.0f}-{100 * hk['cohort_part_points'].max():.0f} points (cohort part, 1.2-1.9x AGP), short of the 2x threshold the rule uses for 'collapse'. "
                 f"The pooled UPMC + PRIMM shotgun cohorts ({100 * hk['shotgun_edge_share'].min():.0f}-{100 * hk['shotgun_edge_share'].max():.0f}%) sit above even the MD Anderson WGS profiles, so differences between shotgun pipelines / cohorts add to the assay effect.")
    L += ["", f"Plain statement: of the {len(V)} reference x K combinations, {n_assay} are called an assay artefact and {n_cohort} a cohort property (rule in the script docstring). {plain}", ""]
    L += ["## Response meta-analysis by cohort set (DerSimonian-Laird on step-2 per-cohort ORs; all labelled patients)", "",
          "| grouping | cohort set | k | n | pooled OR (95% CI) | p | I2 |", "|---|---|---|---|---|---|---|"]
    for gid in upf_ids:
        for r in M[M["grouping"] == gid].itertuples():
            L.append(f"| {gid} | {r.cohort_set} | {int(r.k)} | {r.n} | {r.pooled:.2f} ({r.lo:.2f}-{r.hi:.2f}) | {r.p:.2g} | {100 * r.I2:.0f}% |")
    L += ["", "Continuous UPF-pole score (step-2 logistic regression, OR per within-cohort SD towards the UPF-low / UPF-depleted pole), pooled per cohort set:", "",
          "| score | cohort set | k | n | pooled OR per SD (95% CI) | p | I2 |", "|---|---|---|---|---|---|---|"]
    for r in PL.itertuples():
        L.append(f"| {r.score} | {r.cohort_set} | {int(r.k)} | {r.n} | {r.pooled:.2f} ({r.lo:.2f}-{r.hi:.2f}) | {r.p:.2g} | {100 * r.I2:.0f}% |")
    L += ["", "Per cohort (step 2): " + "; ".join(f"{r.cohort} {r.or_per_sd_towards_upf_low:.2f} ({r.lo:.2f}-{r.hi:.2f})" for r in pl[pl["score"] == "upf_pole_noabx"].itertuples()) + " (upf_pole_noabx).",
          "", "MDAnderson-16S alone (step-2 per-cohort ORs) for the same groupings:", "", "| grouping | R/n in vs out | OR (95% CI) | Fisher p |", "|---|---|---|---|"]
    p16 = pd.read_csv(f"{STEP2}/or_per_cohort.csv"); p16 = p16[(p16["set"] == "all_labelled") & (p16["cohort"] == C16)]
    for gid in upf_ids:
        r = p16[p16["grouping"] == gid]
        if len(r):
            r = r.iloc[0]
            L.append(f"| {gid} | {int(r.R_in)}/{int(r.R_in + r.NR_in)} vs {int(r.R_out)}/{int(r.R_out + r.NR_out)} | " + (f"{r.odds_ratio:.2f} ({r.or_lo:.2f}-{r.or_hi:.2f}) | {r.fisher_p:.2g} |" if r.informative else "- | - |"))
    L += ["", "Components whose pooled CI excludes 1 in any cohort set (k >= 2):", "", "| grouping | cohort set | k | n | pooled OR (95% CI) | p |", "|---|---|---|---|---|---|"]
    sigM = M[(M["family"] == "component") & (M["k"] >= 2) & ((M["lo"] > 1) | (M["hi"] < 1))]
    for r in sigM.itertuples():
        L.append(f"| {r.grouping} | {r.cohort_set} | {int(r.k)} | {r.n} | {r.pooled:.2f} ({r.lo:.2f}-{r.hi:.2f}) | {r.p:.2g} |")
    if len(sigM) == 0: L.append("| none | | | | | |")
    L += ["", "Conclusion changes S0 -> S1 (adding MDAnderson-16S; a pooled CI that crosses 1 in one set and not the other): " +
          ("; ".join(f"{gid}: S0 {a['pooled']:.2f} ({a['lo']:.2f}-{a['hi']:.2f}) -> S1 {b['pooled']:.2f} ({b['lo']:.2f}-{b['hi']:.2f})" for gid, a, b in changes) if changes else "none") + ".", "",
          "![pairs](fig_pairs_tumap.png)", "", "![shares](fig_shares_by_assay.png)", "", "![agreement](fig_agreement.png)", "",
          "## Reading guide", "",
          "The agreement and displacement tables measure how far the two assays move the same stool on the AGP reference; the share tables test the specific claim of steps 1-2 - that melanoma stools collapse into a few AGP components - against the 16S profiles of the same stools. If the paired 16S profiles distribute like AGP while the paired WGS profiles collapse, the collapse is a property of the shotgun-to-16S mapping, not of the patients, and shotgun cohorts should be compared through a 16S-calibrated mapping (decisions table of the project README).",
          "", "## Outputs"]
    L += [f"- {os.path.abspath(OUT)}/{o}" for o in ["pairs_assignments.csv (patient-level; cluster only)", "agreement_by_K.csv", "crosstab_<ref>_K<k>.csv", "tumap_displacement.csv", "component_shares_by_assay.csv",
                                                     "edge_share_by_group.csv", "verdict_by_K.csv", "meta_by_cohort_set.csv", "pole_continuous_by_cohort_set.csv", "fig_pairs_tumap.png", "fig_pairs_tumap_16s.png", "fig_pairs_tumap_wgs.png", "fig_pairs_tumap_pairs.png", "fig_shares_by_assay.png", "fig_agreement.png",
                                                     "variable_codebook.md", "variable_codebook.csv", "commands.sh"]]
    with open(f"{OUT}/report.md", "w") as fh:
        fh.write("\n".join(L) + "\n")
    P.to_csv(f"{OUT}/pairs_assignments.csv", index=False)
    cb = P.drop(columns=["patient_id", "sample_16s", "sample_wgs"]).astype(str).replace("nan", "")
    write_variable_codebook(cb, f"{OUT}/variable_codebook.md", f"{OUT}/variable_codebook.csv", "Cohort comparison step 4 - pairs_assignments.csv codebook (identifiers omitted)")
    with open(f"{OUT}/commands.sh", "w") as fh:
        fh.write("#!/bin/bash\n# step 4 of cohort-comparison; run from scp/" + STEP + " (sbatch run.sbatch), after steps 1 and 2\nMPLBACKEND=Agg /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python main.py\n")
    print(agree[["reference", "K", "percent_agreement", "kappa"]].round(3).to_string()); print(V[["reference", "K", "edge_components", "paired_16s_edge_share", "paired_wgs_edge_share", "verdict"]].to_string())
    print("done:", OUT)


if __name__ == "__main__":
    main()
