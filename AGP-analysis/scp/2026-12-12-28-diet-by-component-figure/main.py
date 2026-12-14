#!/usr/bin/env python3
"""
Step 28: diet per community type - UPF share (% energy, % weight, % weight without beverages), HEI-2010 total and the
twelve HEI components for each DMM component.

Companion to step 27: the maps showed where the components lie; this figure shows what their members eat. For each
K in SHOW_K one figure: top row (a) UPF % energy, (b) UPF % of food weight, (c) UPF % of food weight excluding beverages
(step-14 definitions; beverages dominate grams, so the weight share is reported with and without them), (d) HEI-2010 total,
each per component (box, median labelled, n); bottom row (e) the twelve HEI component scores per DMM component, expressed as % of each component's maximum
score (so adequacy and moderation components are comparable), with the value printed in every cell. Only FFQ
respondents enter; the number per component is printed. Kruskal-Wallis p across components is given per panel.
Nothing is fitted; no exclusion.

Inputs   ../../metadata/2026-12-11-25-diet-aligned-microbiotypes/resolve/assignments_all_K.csv
         ../../metadata/2026-12-11-25-diet-aligned-microbiotypes/agp_metadata_cohort_microbiotype_final.tsv.gz
         ../../metadata/raw/2026-12-09-vioscreen/vioscreen_scores_bounds.tsv
Outputs  ../../metadata/<step>/diet_by_component_K{k}.png   one figure per K in SHOW_K
         ../../metadata/<step>/diet_by_component.csv         per K and component: n, UPF and HEI medians/IQR, HEI component means (% of max)
         ../../metadata/<step>/report.md
Run      cd AGP-analysis/scp/2026-12-12-28-diet-by-component-figure
         MPLBACKEND=Agg /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python main.py   (matplotlib/scipy live there)
"""

import os
import re
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, "../lib")
from figio import save_figure, panel_figure, save_panel, write_panels_readme, panel_count  # noqa: E402  (2026-12-14: PNG + SVG + PDF per figure; panels)
import numpy as np
import pandas as pd
from scipy.stats import kruskal

STEP = os.path.basename(os.getcwd())
ASSIGN = "../../metadata/2026-12-11-25-diet-aligned-microbiotypes/resolve/assignments_all_K.csv"
META = "../../metadata/2026-12-11-25-diet-aligned-microbiotypes/agp_metadata_cohort_microbiotype_final.tsv.gz"
BOUNDS = "../../metadata/raw/2026-12-09-vioscreen/vioscreen_scores_bounds.tsv"
OUT_DIR = f"../../metadata/{STEP}"
SHOW_K = [2, 3, 4, 10]
COMPONENTS = ["TotalVegetables", "GreensAndBeans", "TotalFruit", "WholeFruit", "WholeGrains", "Dairy", "TotalProteins",
              "SeafoodAndPlantProteins", "FattyAcids", "RefinedGrains", "Sodium", "EmptyCalories"]
PRETTY = {"TotalVegetables": "Total vegetables", "GreensAndBeans": "Greens & beans", "TotalFruit": "Total fruit", "WholeFruit": "Whole fruit",
          "WholeGrains": "Whole grains", "Dairy": "Dairy", "TotalProteins": "Total proteins", "SeafoodAndPlantProteins": "Seafood & plant proteins",
          "FattyAcids": "Fatty-acid ratio", "RefinedGrains": "Refined grains (moderation)", "Sodium": "Sodium (moderation)", "EmptyCalories": "Empty calories (moderation)"}
PALETTE = ["#4477AA", "#EE6677", "#228833", "#CCBB44", "#66CCEE", "#AA3377", "#BBBBBB", "#E69F00", "#882255", "#44AA99"]


def snake(s):
    """Convert a CamelCase HEI component name (e.g. 'TotalVegetables') to snake_case ('total_vegetables') for the hei_* column names."""
    return re.sub(r"(?<!^)(?=[A-Z])", "_", s).lower()


def boxpanel(ax, groups, labels, colors, ylabel, title, p):
    """Box plots of `groups` (one array per DMM component) on `ax`, ticks from `labels` with group sizes, boxes filled with `colors`, the median printed on each box,
    y-axis `ylabel`, and `title` with the Kruskal-Wallis p `p` appended.
    """
    ticklabels = [f"{l}\n({len(g):,})" for l, g in zip(labels, groups)]
    bp = ax.boxplot(groups, labels=ticklabels, showfliers=False, widths=0.6, patch_artist=True, medianprops=dict(color="black", lw=1.2))
    for patch, col in zip(bp["boxes"], colors):
        patch.set_facecolor(col); patch.set_alpha(0.55); patch.set_edgecolor("none")
    for i, g in enumerate(groups, 1):
        ax.text(i, np.median(g), f"{np.median(g):.1f}", ha="center", va="bottom", fontsize=6)
    ax.set_ylabel(ylabel); ax.set_xlabel("DMM component (n respondents)")
    ax.set_title(f"{title}\nKruskal-Wallis p = {p:.2g}", loc="left")
    ax.margins(0.04)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)


def main():
    """For each K in SHOW_K, draw the diet-by-DMM-component figure (UPF % energy, UPF % weight with and without beverages and HEI total box plots; HEI component heat
    map) and, unless --figures-only, write diet_by_component.csv and report.md under OUT_DIR. --panels (or a full run) also writes every panel under OUT_DIR/panels/.
    """
    panels = "--panels" in sys.argv[1:]   # 2026-12-14: also write every panel as a stand-alone figure under OUT_DIR/panels/ (implies --figures-only)
    figures_only = "--figures-only" in sys.argv[1:] or panels   # 2026-12-14: redraw the figures (png/svg/pdf) only; diet_by_component.csv and report untouched
    draw_panels = panels or not figures_only   # a full run writes the panels too; plain --figures-only redraws the combined figures only
    for p in (ASSIGN, META, BOUNDS):
        if not os.path.exists(p):
            sys.exit(f"{p} not found - run steps 24 and 25 first")
    os.makedirs(OUT_DIR, exist_ok=True)
    asg = pd.read_csv(ASSIGN, dtype=str)
    cols = ["sample_name", "upf_pct_energy", "upf_pct_grams", "upf_pct_grams_excl_beverages", "hei_total"] + [f"hei_{snake(c)}" for c in COMPONENTS]
    meta = pd.read_csv(META, sep="\t", dtype=str, keep_default_na=False)
    cols = [c for c in cols if c in meta.columns]
    comp_cols = [c for c in cols if c.startswith("hei_") and c != "hei_total"]
    df = asg.merge(meta[cols], on="sample_name", how="left")
    for c in cols[1:]:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    bounds = pd.read_csv(BOUNDS, sep="\t").set_index("type")["upperLimit"]
    try:
        apply_figure_style(sizes=(8, 7, 6))
    except NameError:
        plt.rcParams.update({"font.size": 7, "axes.titlesize": 8})

    rows, figs = [], []
    for k in SHOW_K:
        col = f"K{k}"
        if col not in df.columns:
            continue
        comps = sorted(df[col].unique(), key=lambda s: int(s[2:]))
        colors = [PALETTE[i % len(PALETTE)] for i in range(len(comps))]
        def by_comp(var):
            """Values of column `var` for each DMM component of the current K as a list of arrays (NaN dropped); closes over df, col and comps."""
            return [df.loc[(df[col] == m) & df[var].notna(), var].values for m in comps]
        upf, upf_g, upf_gx, hei = by_comp("upf_pct_energy"), by_comp("upf_pct_grams"), by_comp("upf_pct_grams_excl_beverages"), by_comp("hei_total")
        p_upf, p_upf_g, p_upf_gx, p_hei = (kruskal(*g).pvalue for g in (upf, upf_g, upf_gx, hei))
        # HEI components: mean % of max per DMM component
        H = np.full((len(comp_cols), len(comps)), np.nan)
        for j, m in enumerate(comps):
            sub = df[(df[col] == m) & df["hei_total"].notna()]
            for i, cc in enumerate(comp_cols):
                name = COMPONENTS[[snake(x) for x in COMPONENTS].index(cc[4:])]
                H[i, j] = 100 * sub[cc].mean() / bounds[name]
        p_comp = {cc: kruskal(*[df.loc[(df[col] == m) & df[cc].notna(), cc].values for m in comps]).pvalue for cc in comp_cols}
        labels = [m.replace("MT", "") for m in comps]
        fig = plt.figure(figsize=(14, 8.5 + 0.2 * len(comps)), constrained_layout=True)
        gs = fig.add_gridspec(2, 4, height_ratios=[1, 1.25])
        axes_top = [fig.add_subplot(gs[0, i]) for i in range(4)]
        ax3 = fig.add_subplot(gs[1, :])
        boxpanel(axes_top[0], upf, labels, colors, "UPF, % of energy", "Ultra-processed food, energy share", p_upf)
        boxpanel(axes_top[1], upf_g, labels, colors, "UPF, % of food weight", "UPF, weight share (all foods and drinks)", p_upf_g)
        boxpanel(axes_top[2], upf_gx, labels, colors, "UPF, % of food weight excl. beverages", "UPF, weight share without beverages", p_upf_gx)
        boxpanel(axes_top[3], hei, labels, colors, "HEI-2010 total (0-100)", "Diet quality", p_hei)
        im = ax3.imshow(H, cmap="YlGnBu", vmin=0, vmax=100, aspect="auto")
        ax3.set_xticks(range(len(comps))); ax3.set_xticklabels(labels); ax3.set_xlabel("DMM component")
        ax3.set_yticks(range(len(comp_cols))); ax3.set_yticklabels([f"{PRETTY[COMPONENTS[[snake(x) for x in COMPONENTS].index(c[4:])]]}  (p={p_comp[c]:.1g})" for c in comp_cols])
        for i in range(H.shape[0]):
            for j in range(H.shape[1]):
                ax3.text(j, i, f"{H[i, j]:.0f}", ha="center", va="center", fontsize=6, color="white" if H[i, j] > 60 else "black")
        ax3.set_title("HEI-2010 components, mean score as % of maximum", loc="left")
        cb = fig.colorbar(im, ax=ax3, fraction=0.02, pad=0.01); cb.set_label("% of maximum score")
        n_resp = int(df.loc[df["hei_total"].notna(), col].notna().sum())
        fig.suptitle(f"Diet by DMM component, K = {k} (FFQ respondents: UPF % energy n = {int(df['upf_pct_energy'].notna().sum()):,}, UPF % weight n = {int(df['upf_pct_grams'].notna().sum()):,}, HEI n = {n_resp:,})", x=0.01, ha="left")
        out = os.path.join(OUT_DIR, f"diet_by_component_K{k}.png"); save_figure(fig, out[:-4], dpi=200); plt.close(fig); figs.append(out)
        if draw_panels:   # 2026-12-14: the five panels one by one (OUT_DIR/panels/diet_by_component_K{k}__<panel>); nothing recomputed
            comb = f"diet_by_component_K{k}"
            for pname, groups, ylab, ttl, pv in [("upf_energy", upf, "UPF, % of energy", f"Ultra-processed food, energy share, by DMM component (K = {k})", p_upf),
                                                  ("upf_weight", upf_g, "UPF, % of food weight", f"UPF, weight share (all foods and drinks), by DMM component (K = {k})", p_upf_g),
                                                  ("upf_weight_excl_beverages", upf_gx, "UPF, % of food weight excl. beverages", f"UPF, weight share without beverages, by DMM component (K = {k})", p_upf_gx),
                                                  ("hei_total", hei, "HEI-2010 total (0-100)", f"Diet quality (HEI-2010) by DMM component (K = {k})", p_hei)]:
                fig, ax = panel_figure((max(3.6, 0.55 * len(comps) + 1.6), 3.6))
                boxpanel(ax, groups, labels, colors, ylab, ttl, pv)
                save_panel(fig, OUT_DIR, comb, pname)
            fig, ax = panel_figure((max(5.0, 0.6 * len(comps) + 3.2), 4.6))
            im = ax.imshow(H, cmap="YlGnBu", vmin=0, vmax=100, aspect="auto")
            ax.set_xticks(range(len(comps))); ax.set_xticklabels(labels); ax.set_xlabel("DMM component")
            ax.set_yticks(range(len(comp_cols))); ax.set_yticklabels([f"{PRETTY[COMPONENTS[[snake(x) for x in COMPONENTS].index(c[4:])]]}  (p={p_comp[c]:.1g})" for c in comp_cols])
            for i in range(H.shape[0]):
                for j in range(H.shape[1]):
                    ax.text(j, i, f"{H[i, j]:.0f}", ha="center", va="center", fontsize=6, color="white" if H[i, j] > 60 else "black")
            ax.set_title(f"HEI-2010 components by DMM component (K = {k}): mean score as % of maximum\nHEI respondents n = {int(df.loc[df['hei_total'].notna(), col].notna().sum()):,}; p = Kruskal-Wallis across components", loc="left")
            cb = fig.colorbar(im, ax=ax, fraction=0.04, pad=0.02); cb.set_label("% of maximum score")
            save_panel(fig, OUT_DIR, comb, "hei_components_heatmap")
        for j, m in enumerate(comps):
            row = {"K": k, "component": m, "n": int((df[col] == m).sum()), "n_upf": len(upf[j]), "upf_median": np.median(upf[j]), "upf_q25": np.percentile(upf[j], 25), "upf_q75": np.percentile(upf[j], 75),
                   "n_upf_grams": len(upf_g[j]), "upf_grams_median": np.median(upf_g[j]), "upf_grams_q25": np.percentile(upf_g[j], 25), "upf_grams_q75": np.percentile(upf_g[j], 75),
                   "upf_grams_excl_bev_median": np.median(upf_gx[j]), "upf_grams_excl_bev_q25": np.percentile(upf_gx[j], 25), "upf_grams_excl_bev_q75": np.percentile(upf_gx[j], 75),
                   "n_hei": len(hei[j]), "hei_median": np.median(hei[j]), "hei_q25": np.percentile(hei[j], 25), "hei_q75": np.percentile(hei[j], 75),
                   "p_upf_K": p_upf, "p_upf_grams_K": p_upf_g, "p_upf_grams_excl_bev_K": p_upf_gx, "p_hei_K": p_hei}
            row.update({f"pct_max_{cc[4:]}": H[i, j] for i, cc in enumerate(comp_cols)})
            rows.append(row)
    if draw_panels:
        readme = write_panels_readme(OUT_DIR, STEP)
        print(f"panels: {panel_count(OUT_DIR)} written under {os.path.dirname(readme)}")
    if figures_only:
        print(f"--figures-only: redrew {len(figs)} figures as png/svg/pdf in {OUT_DIR}; table and report untouched")
        return
    tab = pd.DataFrame(rows); tab.to_csv(os.path.join(OUT_DIR, "diet_by_component.csv"), index=False, float_format="%.4g")

    lines = ["# Step 28 - diet by DMM component (UPF % energy, HEI-2010 total and components)", "",
             "One figure per K; respondents only. HEI component scores are shown as % of each component's maximum (moderation components score high when intake is low).", "",
             "| K | component | n | UPF % energy median (IQR) | UPF % weight | UPF % weight excl. beverages | HEI median (IQR) | p UPF energy | p UPF weight | p UPF weight excl. bev. | p HEI |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    lines += [f"| {int(r.K)} | {r.component} | {int(r.n):,} | {r.upf_median:.1f} ({r.upf_q25:.1f}-{r.upf_q75:.1f}) | {r.upf_grams_median:.1f} ({r.upf_grams_q25:.1f}-{r.upf_grams_q75:.1f}) | {r.upf_grams_excl_bev_median:.1f} ({r.upf_grams_excl_bev_q25:.1f}-{r.upf_grams_excl_bev_q75:.1f}) | "
              f"{r.hei_median:.1f} ({r.hei_q25:.1f}-{r.hei_q75:.1f}) | {r.p_upf_K:.2g} | {r.p_upf_grams_K:.2g} | {r.p_upf_grams_excl_bev_K:.2g} | {r.p_hei_K:.2g} |" for r in tab.itertuples()]
    lines += ["", "Figures: " + ", ".join(f"`{os.path.basename(f)}`" for f in figs), "", "## Outputs"] + [f"- {os.path.abspath(f)}" for f in figs] + [f"- {os.path.abspath(os.path.join(OUT_DIR, 'diet_by_component.csv'))}"]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"figures={len(figs)} rows={len(tab)} -> {OUT_DIR}/report.md")


if __name__ == "__main__":
    main()
