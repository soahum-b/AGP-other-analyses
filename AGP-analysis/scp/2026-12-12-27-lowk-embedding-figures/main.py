#!/usr/bin/env python3
"""
Step 27: the low-K question, by eye and by number - embedding maps and UPF/HEI per component for K = 2..10.

Step 25 found that the UPF extremes separate the DMM components only weakly and its rule ran to K = 10. Before
settling the number of microbiotypes, this step shows the same information in two forms the user asked for:
  * figures: the step-26 t-UMAP embedding (uwot::tumap on log2 ppm, the JAMS ordination) coloured by the DMM
    component at each K from 2 to 10, by the Phenograph clusters, by UPF quartile and by HEI quartile; one panel
    per colouring, all on the same coordinates, AGP samples only
  * tables: for every K, each component's size, its median UPF share and HEI total among respondents, the share of
    UPF Q1 and Q4 respondents it holds, the Kruskal-Wallis p of UPF and of HEI across the components, and the
    adjusted Rand index between consecutive K (how much the partition changes when one component is added) -
    all of it for three UPF definitions (step 14): % of energy, % of food weight, % of food weight without beverages,
    each quartiled among its own respondents
Nothing is fitted here; everything is read from steps 23, 25 and 26. The decision on K is taken afterwards and
recorded in the README.

Inputs   ../../metadata/2026-12-11-26-mcculloch-ordination/mcculloch/tumap_coordinates_clusters.csv
         ../../metadata/2026-12-11-25-diet-aligned-microbiotypes/resolve/assignments_all_K.csv
         ../../metadata/2026-12-11-25-diet-aligned-microbiotypes/agp_metadata_cohort_microbiotype_final.tsv.gz
2026-12-14 (figure fix): boxed full component labels (MT#/PG#), framed axes with axis names, panel legends outside the axes; coincident labels pushed apart vertically.
Outputs  ../../metadata/<step>/tumap_components_by_K.png          3 x 3 panels, K = 2..10
         ../../metadata/<step>/tumap_phenograph_upf_hei.png        Phenograph clusters, UPF % energy quartile, HEI quartile, UPF % energy continuous
         ../../metadata/<step>/tumap_upf_weight.png                UPF % weight and % weight excl. beverages: quartiles and continuous
         ../../metadata/<step>/component_diet_by_K.csv             per K, UPF definition and component: n, UPF median/IQR, HEI median, % of Q1 / Q4
         ../../metadata/<step>/k_summary.csv                       per K and UPF definition: Kruskal-Wallis p (UPF, HEI), Cramer's V (Q1 vs Q4), ARI vs K-1
         ../../metadata/<step>/report.md
Run      cd AGP-analysis/scp/2026-12-12-27-lowk-embedding-figures && /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py
"""

import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, "../lib")
from figio import save_figure, panel_figure, save_panel, write_panels_readme, panel_count  # noqa: E402  (2026-12-14: PNG + SVG + PDF per figure; panels)
import numpy as np
import pandas as pd
from scipy.stats import kruskal, chi2_contingency

STEP = os.path.basename(os.getcwd())
COORDS = "../../metadata/2026-12-11-26-mcculloch-ordination/mcculloch/tumap_coordinates_clusters.csv"
ASSIGN = "../../metadata/2026-12-11-25-diet-aligned-microbiotypes/resolve/assignments_all_K.csv"
META = "../../metadata/2026-12-11-25-diet-aligned-microbiotypes/agp_metadata_cohort_microbiotype_final.tsv.gz"
UPF_DEFS = {"energy": "upf_pct_energy", "weight": "upf_pct_grams", "weight_excl_beverages": "upf_pct_grams_excl_beverages"}
OUT_DIR = f"../../metadata/{STEP}"
PALETTE = ["#4477AA", "#EE6677", "#228833", "#CCBB44", "#66CCEE", "#AA3377", "#BBBBBB", "#E69F00", "#882255", "#44AA99", "#999933", "#332288"]
QUART = {"Q1": "#2166ac", "Q2": "#92c5de", "Q3": "#f4a582", "Q4": "#b2182b"}


def ari(a, b):
    """Adjusted Rand index (Hubert & Arabie 1985)."""
    from scipy.special import comb
    ct = pd.crosstab(a, b).values
    n = ct.sum()
    sij = comb(ct, 2).sum(); sa = comb(ct.sum(axis=1), 2).sum(); sb = comb(ct.sum(axis=0), 2).sum()
    e = sa * sb / comb(n, 2); m = (sa + sb) / 2
    return 1.0 if m == e else (sij - e) / (m - e)


def cramers_v(ct):
    """Cramer's V of a contingency table (DataFrame) from the uncorrected chi-square; 0.0 when either dimension has fewer than two levels."""
    if min(ct.shape) < 2:
        return 0.0
    chi2 = chi2_contingency(ct, correction=False)[0]
    return float(np.sqrt(chi2 / (ct.values.sum() * (min(ct.shape) - 1))))


def scatter(ax, x, y, labels, palette, title, order=None, label_medians=True, label_size=7):
    """Background of all samples in grey, one colour per label, and (optionally) a boxed label at each group's median.

    2026-12-14: labels carry the full name (MT3, PG7), bold, in a white box with the group's colour as edge; a thin frame
    and axis names are kept so that the map reads as a plot (the earlier unboxed digits were illegible over the points).
    """
    ax.scatter(x, y, s=1.2, c="#e6e6e6", linewidths=0, rasterized=True)   # all samples as background
    lv = order or sorted(pd.unique(labels[labels != ""]), key=lambda s: (len(s), s))
    todo = []
    for i, l in enumerate(lv):
        m = labels == l
        col = palette[l] if isinstance(palette, dict) else palette[i % len(palette)]
        ax.scatter(x[m], y[m], s=1.2, c=col, linewidths=0, rasterized=True, label=f"{l} ({m.sum():,})")
        if label_medians and m.sum() > 0:
            todo.append((l, col, float(np.median(x[m])), float(np.median(y[m]))))
    if todo:
        # push apart labels whose medians (nearly) coincide: a box is about 9 % of the x-range wide and 5 % of the y-range tall
        xr = float(np.ptp(x)) or 1.0; yr = float(np.ptp(y)) or 1.0
        pos = np.array([[t[2] / xr, t[3] / yr] for t in todo])           # normalised coordinates
        wx, wy = 0.14 * (label_size / 7.0), 0.09 * (label_size / 7.0)   # minimum separation (normalised units)
        for _ in range(200):
            moved = False
            for a in range(len(pos)):
                for b in range(a + 1, len(pos)):
                    dx, dy = pos[b] - pos[a]
                    if abs(dx) < wx and abs(dy) < wy:
                        step = (wy - abs(dy)) / 2 + 0.002
                        s = 1.0 if dy >= 0 else -1.0
                        pos[a, 1] -= s * step; pos[b, 1] += s * step; moved = True
            if not moved:
                break
        for (l, col, cx, cy), (px, py) in zip(todo, pos):
            ax.text(px * xr, py * yr, l, fontsize=label_size, fontweight="bold", ha="center", va="center", color="black", zorder=5,
                    bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=col, lw=0.8, alpha=0.9))
    ax.set_title(title, loc="left")
    ax.set_xlabel("t-UMAP 1"); ax.set_ylabel("t-UMAP 2")
    ax.set_xticks([]); ax.set_yticks([])
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    for sp in ("left", "bottom"):
        ax.spines[sp].set_linewidth(0.6)
    ax.margins(0.04)


def legend_outside(ax, title):
    """Legend to the right of the axes (never over the points); constrained layout makes room for it."""
    return ax.legend(frameon=False, markerscale=6, fontsize=6, title=title, title_fontsize=6, loc="upper left", bbox_to_anchor=(1.01, 1.0), borderaxespad=0)


def main():
    """Draw the t-UMAP figures for K = 2..10 (components by K; Phenograph, UPF and HEI quartiles, UPF continuous; UPF by weight) and, unless --figures-only, write
    component_diet_by_K.csv, k_summary.csv and report.md under OUT_DIR. --panels (or a full run) also writes every panel as a stand-alone figure under
    OUT_DIR/panels/.
    """
    panels = "--panels" in sys.argv[1:]   # 2026-12-14: also write every panel as a stand-alone figure under OUT_DIR/panels/ (implies --figures-only)
    figures_only = "--figures-only" in sys.argv[1:] or panels   # 2026-12-14: redraw the three figures (png/svg/pdf) only; tables and report untouched
    draw_panels = panels or not figures_only   # a full run writes the panels too; plain --figures-only redraws the combined figures only
    for p in (COORDS, ASSIGN, META):
        if not os.path.exists(p):
            sys.exit(f"{p} not found - run steps 25 and 26 first")
    os.makedirs(OUT_DIR, exist_ok=True)
    co = pd.read_csv(COORDS, dtype={"sample_name": str})
    asg = pd.read_csv(ASSIGN, dtype=str)
    meta = pd.read_csv(META, sep="\t", dtype=str, keep_default_na=False, usecols=["sample_name", "ffq_protocol", "upf_pct_energy", "upf_pct_grams", "upf_pct_grams_excl_beverages", "upf_quartile", "hei_total", "hei_quartile", "has_ffq"])
    co = co[["sample_name", "tumap1", "tumap2", "phenograph"]]          # the step-26 file also carries labels; take them from steps 25/24 instead
    df = co.merge(asg, on="sample_name").merge(meta, on="sample_name", how="left")
    df["hei"] = pd.to_numeric(df["hei_total"], errors="coerce")
    # one value column and one quartile column per UPF definition (quartiles among that definition's respondents)
    for name, col in UPF_DEFS.items():
        v = pd.to_numeric(df[col], errors="coerce"); df[f"upf_{name}"] = v
        has = v.notna(); q = pd.Series("", index=df.index, dtype=object)
        for p in sorted(set(df.loc[has, "ffq_protocol"])):          # quartiles within FFQ protocol (2026-12-13; see step 14.2)
            m = has & (df["ffq_protocol"] == p)
            cuts = v[m].quantile([0.25, 0.5, 0.75]).values
            q[m] = pd.cut(v[m], bins=[-np.inf, *cuts, np.inf], labels=["Q1", "Q2", "Q3", "Q4"]).astype(str)
        df[f"upfq_{name}"] = q
    df["upf"] = df["upf_energy"]; df["upf_quartile"] = df["upfq_energy"]    # the primary definition keeps the old names below
    ks = sorted(int(c[1:]) for c in asg.columns if c.startswith("K") and c[1:].isdigit())
    x, y = df["tumap1"].values, df["tumap2"].values

    try:
        apply_figure_style(sizes=(8, 7, 6))
    except NameError:
        plt.rcParams.update({"font.size": 7, "axes.titlesize": 8})

    # figure 1: components by K
    kk = [k for k in ks if 2 <= k <= 10]
    fig, axes = plt.subplots(3, 3, figsize=(10, 10))
    for ax, k in zip(axes.ravel(), kk):
        scatter(ax, x, y, df[f"K{k}"], PALETTE, f"K = {k}", label_size=6)
    for ax in axes.ravel()[len(kk):]:
        ax.axis("off")
    fig.suptitle(f"Dirichlet-multinomial components on the t-UMAP of log2 genus ppm (AGP, n = {len(df):,}); labels at component medians", x=0.01, ha="left")
    fig.tight_layout()
    f1 = os.path.join(OUT_DIR, "tumap_components_by_K.png"); save_figure(fig, f1[:-4], dpi=200); plt.close(fig)

    # figure 2: phenograph, UPF quartile, HEI quartile, UPF continuous
    fig, axes = plt.subplots(1, 4, figsize=(14, 3.8))
    scatter(axes[0], x, y, df["phenograph"].astype(str), PALETTE, "Phenograph clusters (k = 30)")
    has = df["upf_quartile"].fillna("") != ""
    scatter(axes[1], x, y, df["upf_quartile"].fillna(""), QUART, f"UPF quartile (FFQ respondents, n = {int(has.sum()):,})", order=["Q1", "Q2", "Q3", "Q4"], label_medians=False)
    hh = df["hei_quartile"].fillna("") != ""
    scatter(axes[2], x, y, df["hei_quartile"].fillna(""), QUART, f"HEI-2010 quartile (n = {int(hh.sum()):,})", order=["Q1", "Q2", "Q3", "Q4"], label_medians=False)
    ax = axes[3]
    ax.scatter(x, y, s=1.2, c="#e6e6e6", linewidths=0, rasterized=True)
    m = df["upf"].notna()
    sc = ax.scatter(x[m], y[m], s=3, c=df.loc[m, "upf"], cmap="viridis", vmin=0, vmax=60, linewidths=0, rasterized=True)
    cb = fig.colorbar(sc, ax=ax, fraction=0.04, pad=0.02); cb.set_label("UPF, % energy (capped at 60)")
    ax.set_title("UPF % energy, continuous", loc="left"); ax.set_xticks([]); ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_visible(False)
    axes[1].legend(frameon=True, framealpha=0.9, edgecolor="none", markerscale=6, loc="lower left", fontsize=6)
    fig.tight_layout()
    f2 = os.path.join(OUT_DIR, "tumap_phenograph_upf_hei.png"); save_figure(fig, f2[:-4], dpi=200); plt.close(fig)

    # figure 3: UPF by weight (with and without beverages), quartiles and continuous
    fig, axes = plt.subplots(1, 4, figsize=(14, 3.8))
    for i, (name, label, vmax) in enumerate([("weight", "UPF, % of food weight", 20), ("weight_excl_beverages", "UPF, % of food weight excl. beverages", 40)]):
        qcol, vcol = f"upfq_{name}", f"upf_{name}"
        hq = df[qcol] != ""
        scatter(axes[2 * i], x, y, df[qcol], QUART, f"{label}: quartile (n = {int(hq.sum()):,})", order=["Q1", "Q2", "Q3", "Q4"], label_medians=False)
        ax = axes[2 * i + 1]
        ax.scatter(x, y, s=1.2, c="#e6e6e6", linewidths=0, rasterized=True)
        m = df[vcol].notna()
        sc = ax.scatter(x[m], y[m], s=3, c=df.loc[m, vcol], cmap="viridis", vmin=0, vmax=vmax, linewidths=0, rasterized=True)
        cb = fig.colorbar(sc, ax=ax, fraction=0.04, pad=0.02); cb.set_label(f"{label} (capped at {vmax})")
        ax.set_title(f"{label}, continuous", loc="left"); ax.set_xticks([]); ax.set_yticks([])
        for sp in ax.spines.values():
            sp.set_visible(False)
    axes[0].legend(frameon=True, framealpha=0.9, edgecolor="none", markerscale=6, loc="lower left", fontsize=6)
    fig.tight_layout()
    f3 = os.path.join(OUT_DIR, "tumap_upf_weight.png"); save_figure(fig, f3[:-4], dpi=200); plt.close(fig)

    # ---- 2026-12-14: the same panels one by one (OUT_DIR/panels/<combined>__<panel>.{png,svg,pdf}); nothing recomputed ----
    if draw_panels:
        n_all = len(df)

        def continuous_panel(ax, fig_, vcol, label, vmax, title):
            """Scatter the t-UMAP on `ax` with all samples grey and respondents coloured by the continuous column `vcol` (viridis, 0..vmax), add a colour bar to
            `fig_` labelled `label` and set `title`; closes over x, y and df.
            """
            ax.scatter(x, y, s=1.2, c="#e6e6e6", linewidths=0, rasterized=True)
            m_ = df[vcol].notna()
            sc_ = ax.scatter(x[m_], y[m_], s=3, c=df.loc[m_, vcol], cmap="viridis", vmin=0, vmax=vmax, linewidths=0, rasterized=True)
            cb_ = fig_.colorbar(sc_, ax=ax, fraction=0.04, pad=0.02); cb_.set_label(f"{label} (capped at {vmax})")
            ax.set_title(title, loc="left"); ax.set_xticks([]); ax.set_yticks([])
            for sp in ax.spines.values():
                sp.set_visible(False)

        for k in kk:   # tumap_components_by_K: one panel per K
            fig, ax = panel_figure((5.6, 4.4))
            scatter(ax, x, y, df[f"K{k}"], PALETTE, f"DMM components at K = {k} on the t-UMAP of log2 genus ppm\nAGP, n = {n_all:,}; labels at component medians")
            legend_outside(ax, "component (n)")
            save_panel(fig, OUT_DIR, "tumap_components_by_K", f"K{k}")
        # tumap_phenograph_upf_hei
        fig, ax = panel_figure((5.6, 4.4))
        scatter(ax, x, y, df["phenograph"].astype(str), PALETTE, f"Phenograph clusters (k = 30) on the t-UMAP\nAGP, n = {n_all:,}; labels at cluster medians")
        legend_outside(ax, "cluster (n)"); save_panel(fig, OUT_DIR, "tumap_phenograph_upf_hei", "phenograph")
        fig, ax = panel_figure((5.6, 4.4))
        scatter(ax, x, y, df["upf_quartile"].fillna(""), QUART, f"UPF % energy quartile (within FFQ protocol) on the t-UMAP\nFFQ respondents n = {int(has.sum()):,}; grey = no FFQ", order=["Q1", "Q2", "Q3", "Q4"], label_medians=False)
        legend_outside(ax, "UPF quartile (n)")
        save_panel(fig, OUT_DIR, "tumap_phenograph_upf_hei", "upf_energy_quartile")
        fig, ax = panel_figure((5.6, 4.4))
        scatter(ax, x, y, df["hei_quartile"].fillna(""), QUART, f"HEI-2010 quartile on the t-UMAP\nrespondents n = {int(hh.sum()):,}; grey = no FFQ", order=["Q1", "Q2", "Q3", "Q4"], label_medians=False)
        legend_outside(ax, "HEI quartile (n)")
        save_panel(fig, OUT_DIR, "tumap_phenograph_upf_hei", "hei_quartile")
        fig, ax = panel_figure((5.0, 4.4))
        continuous_panel(ax, fig, "upf", "UPF, % energy", 60, f"UPF % energy, continuous, on the t-UMAP\nrespondents n = {int(df['upf'].notna().sum()):,}; grey = no FFQ")
        save_panel(fig, OUT_DIR, "tumap_phenograph_upf_hei", "upf_energy_continuous")
        # tumap_upf_weight
        for name, label, vmax in [("weight", "UPF, % of food weight", 20), ("weight_excl_beverages", "UPF, % of food weight excl. beverages", 40)]:
            qcol, vcol = f"upfq_{name}", f"upf_{name}"
            hq = df[qcol] != ""
            fig, ax = panel_figure((5.6, 4.4))
            scatter(ax, x, y, df[qcol], QUART, f"{label}: quartile (within FFQ protocol) on the t-UMAP\nrespondents n = {int(hq.sum()):,}; grey = no FFQ", order=["Q1", "Q2", "Q3", "Q4"], label_medians=False)
            legend_outside(ax, "quartile (n)")
            save_panel(fig, OUT_DIR, "tumap_upf_weight", f"{name}_quartile")
            fig, ax = panel_figure((5.0, 4.4))
            continuous_panel(ax, fig, vcol, label, vmax, f"{label}, continuous, on the t-UMAP\nrespondents n = {int(df[vcol].notna().sum()):,}; grey = no FFQ")
            save_panel(fig, OUT_DIR, "tumap_upf_weight", f"{name}_continuous")
        readme = write_panels_readme(OUT_DIR, STEP)
        print(f"panels: {panel_count(OUT_DIR)} written under {os.path.dirname(readme)}")

    if figures_only:
        print(f"--figures-only: redrew {os.path.basename(f1)}, {os.path.basename(f2)}, {os.path.basename(f3)} as png/svg/pdf in {OUT_DIR}; tables and report untouched")
        return

    # tables - one block per UPF definition
    rows, ksum = [], []
    hh = df[df["hei"].notna()]
    for name in UPF_DEFS:
        vcol, qcol = f"upf_{name}", f"upfq_{name}"
        resp = df[df[vcol].notna()]
        prev = None
        for k in ks:
            col = f"K{k}"
            comps = sorted(df[col].unique(), key=lambda s_: int(s_[2:]))
            q = resp[resp[qcol].isin(["Q1", "Q4"])]
            ct = pd.crosstab(q[col], q[qcol])
            p_upf = kruskal(*[g[vcol].values for _, g in resp.groupby(col)]).pvalue if k > 1 else np.nan
            p_hei = kruskal(*[g["hei"].values for _, g in hh.groupby(col)]).pvalue if k > 1 else np.nan
            ksum.append({"upf_definition": name, "K": k, "n_components": len(comps), "min_component_size": int(df[col].value_counts().min()),
                         "n_respondents": len(resp), "kruskal_p_upf": p_upf, "kruskal_p_hei": p_hei, "cramers_v_Q1_vs_Q4": cramers_v(ct) if k > 1 else 0.0,
                         "ari_vs_previous_K": ari(df[prev], df[col]) if prev else np.nan})
            for comp in comps:
                s_ = df[df[col] == comp]; r_ = resp[resp[col] == comp]
                rows.append({"upf_definition": name, "K": k, "component": comp, "n": len(s_), "n_ffq": len(r_),
                             "upf_median": r_[vcol].median(), "upf_q25": r_[vcol].quantile(.25), "upf_q75": r_[vcol].quantile(.75),
                             "hei_median": s_["hei"].median(),
                             "pct_of_Q1": 100 * (r_[qcol] == "Q1").sum() / max(1, (resp[qcol] == "Q1").sum()),
                             "pct_of_Q4": 100 * (r_[qcol] == "Q4").sum() / max(1, (resp[qcol] == "Q4").sum()),
                             "pct_Q4_within": 100 * (r_[qcol] == "Q4").mean() if len(r_) else np.nan,
                             "pct_Q1_within": 100 * (r_[qcol] == "Q1").mean() if len(r_) else np.nan})
            prev = col
    resp = df[df["upf_energy"].notna()]
    comp_df = pd.DataFrame(rows); ks_df = pd.DataFrame(ksum)
    comp_df.to_csv(os.path.join(OUT_DIR, "component_diet_by_K.csv"), index=False, float_format="%.4g")
    ks_df.to_csv(os.path.join(OUT_DIR, "k_summary.csv"), index=False, float_format="%.4g")

    overall = resp["upf"].median()
    lines = [
        "# Step 27 - low-K check: embedding maps and diet per component, K = 2..10",
        "",
        f"Coordinates: step-26 t-UMAP. Components: step-23 DMM assignments at every K (step-25 `assignments_all_K.csv`). "
        f"Respondents with UPF % energy: {len(resp):,} (cohort median {overall:.1f}%); with UPF % weight: {int(df['upf_weight'].notna().sum()):,} "
        f"(median {df['upf_weight'].median():.1f}%; excl. beverages {df['upf_weight_excl_beverages'].median():.1f}%); with HEI: {int(df['hei'].notna().sum()):,}.",
        "",
        "## Per K and UPF definition (Kruskal-Wallis across components; Cramer's V of Q1 vs Q4 membership; ARI between consecutive K)",
        "| UPF definition | K | smallest component | n respondents | Kruskal-Wallis p, UPF | Kruskal-Wallis p, HEI | Cramer's V Q1 vs Q4 | ARI vs K-1 |",
        "|---|---|---|---|---|---|---|---|",
    ] + [f"| {r.upf_definition} | {int(r.K)} | {int(r.min_component_size):,} | {int(r.n_respondents):,} | {'' if pd.isna(r.kruskal_p_upf) else f'{r.kruskal_p_upf:.2g}'} | {'' if pd.isna(r.kruskal_p_hei) else f'{r.kruskal_p_hei:.2g}'} | {r.cramers_v_Q1_vs_Q4:.3f} | {'' if pd.isna(r.ari_vs_previous_K) else f'{r.ari_vs_previous_K:.3f}'} |"
         for r in ks_df[ks_df["K"] > 1].itertuples()] + [
        "",
        "## Components at K = 2..5: size, UPF share (median, IQR) and share of the UPF extremes, per definition",
        "| UPF definition | K | component | n | n FFQ | UPF median (IQR) | HEI median | % of all Q1 | % of all Q4 | Q4 within | Q1 within |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ] + [f"| {r.upf_definition} | {int(r.K)} | {r.component} | {int(r.n):,} | {int(r.n_ffq)} | {r.upf_median:.1f} ({r.upf_q25:.1f}-{r.upf_q75:.1f}) | {r.hei_median:.1f} | {r.pct_of_Q1:.0f} | {r.pct_of_Q4:.0f} | {r.pct_Q4_within:.0f}% | {r.pct_Q1_within:.0f}% |"
         for r in comp_df[(comp_df["K"] >= 2) & (comp_df["K"] <= 5)].itertuples()] + [
        "",
        "Reading: a component that is a 'UPF type' would hold a large share of all Q4 respondents and few Q1 (or the reverse) and have a median far from the cohort median; "
        "Kruskal-Wallis p tests whether UPF differs at all across components; ARI vs K-1 near 1 means adding a component barely changes the partition.",
        "",
        f"Figures: `{os.path.basename(f1)}` (components by K), `{os.path.basename(f2)}` (Phenograph, UPF % energy and HEI quartiles, UPF % energy continuous), `{os.path.basename(f3)}` (UPF by weight, with and without beverages).",
        "",
        "## Outputs",
    ] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in ["tumap_components_by_K.png", "tumap_phenograph_upf_hei.png", "tumap_upf_weight.png", "component_diet_by_K.csv", "k_summary.csv"]]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"K={ks[0]}..{ks[-1]} respondents={len(resp)} -> {OUT_DIR}/report.md")


if __name__ == "__main__":
    main()
