"""Step 27.2 - one t-UMAP figure per K (DMM components) and one for Phenograph, drawn large enough to read.

Supplements step 27 (whose tumap_components_by_K.png shows K = 2..10 as a 3 x 3 grid that is hard to read); no statistics.
Inputs   ../../metadata/2026-12-11-26-mcculloch-ordination/mcculloch/tumap_coordinates_clusters.csv  (tumap1, tumap2, phenograph)
         ../../metadata/2026-12-11-25-diet-aligned-microbiotypes/resolve/assignments_all_K.csv       (component per sample, K = 1..10)
         ../../metadata/2026-12-13-29-cluster-upf-enrichment/enrichment_per_cluster.csv              (UPF % energy direction per cluster)
Outputs  ../../metadata/<step>/tumap_dmm_K{2..10}.png/.svg/.pdf, tumap_phenograph.png/.svg/.pdf, report.md, commands.sh
Run      MPLBACKEND=Agg <qiime2 env python> main.py      (AGP_COHORT is irrelevant: paths are relative to the tree)
"""
import os, sys, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))
try:
    from figio import save_figure
except Exception:
    def save_figure(fig, path, dpi=200):
        """Fallback when figio is unavailable: save `fig` as <path>.png, .svg and .pdf at `dpi` with tight bounding box."""
        for ext in ("png", "svg", "pdf"): fig.savefig(f"{path}.{ext}", dpi=dpi, bbox_inches="tight")
STEP = "2026-12-14-27.2-tumap-per-K"
OUT = f"../../metadata/{STEP}"; os.makedirs(OUT, exist_ok=True)
XY = pd.read_csv("../../metadata/2026-12-11-26-mcculloch-ordination/mcculloch/tumap_coordinates_clusters.csv", dtype={"sample_name": str}).set_index("sample_name")
A = pd.read_csv("../../metadata/2026-12-11-25-diet-aligned-microbiotypes/resolve/assignments_all_K.csv", dtype={"sample_name": str}).set_index("sample_name")
E = pd.read_csv("../../metadata/2026-12-13-29-cluster-upf-enrichment/enrichment_per_cluster.csv")
E = E[(E.contrast == "upf_energy")]
E["survives"] = (E.q_bh < 0.05) & (E.cmh_p_ffq_protocol < 0.05) & (E.n >= 30)
def direction(clustering, cl):
    """Legend suffix for cluster `cl` of `clustering` from the step-29 table E: ' (UPF-enriched)' or ' (UPF-depleted)' when the cluster survives (q_BH and CMH p <
    0.05, n >= 30), else ''.
    """
    r = E[(E.clustering == clustering) & (E.cluster == cl)]
    if len(r) == 0 or not bool(r.survives.iloc[0]): return ""
    return " (UPF-enriched)" if float(r.odds_ratio.iloc[0]) > 1 else " (UPF-depleted)"
kcols = {int(c.split("K")[-1]): c for c in A.columns if c.lower().startswith("k") and c.split("K")[-1].isdigit()} if any(c.lower().startswith("k") for c in A.columns) else {}
if not kcols:
    import re
    for c in A.columns:
        m = re.search(r"K(\d+)", c)
        if m: kcols[int(m.group(1))] = c
common = XY.index.intersection(A.index); XY = XY.loc[common]; A = A.loc[common]
n = len(common); pal = plt.get_cmap("tab10").colors + plt.get_cmap("Set2").colors
plt.rcParams.update({"font.size": 11, "svg.fonttype": "none", "pdf.fonttype": 42})
lines = [f"# Step 27.2 - t-UMAP per K\n\nSamples with coordinates and assignments: {n:,}. One panel per DMM K = 2..10 and one for Phenograph; component labels at medians; UPF % energy direction from step 29 (survivors only) in the legend.\n"]
def draw(labels, title, fname, clustering):
    """Scatter the t-UMAP (XY) coloured by `labels` (one per sample in `common`), label clusters of >= 30 samples at their medians, legend with n and the UPF
    direction of `clustering`; save OUT/<fname>.png/.svg/.pdf and append a line to the report `lines`.
    """
    fig, ax = plt.subplots(figsize=(9, 8))
    labs = pd.Series(labels, index=common).astype(str)
    order = sorted(labs.unique(), key=lambda s: (len(s), s))
    for i, lab in enumerate(order):
        m = (labs == lab).values
        ax.scatter(XY.tumap1[m], XY.tumap2[m], s=3, color=pal[i % len(pal)], alpha=0.6, linewidths=0, rasterized=True,
                   label=f"{lab}  n = {int(m.sum()):,}{direction(clustering, lab)}")
    for i, lab in enumerate(order):
        m = (labs == lab).values
        if m.sum() < 30: continue
        ax.text(XY.tumap1[m].median(), XY.tumap2[m].median(), lab.replace("MT", "").replace("PG", ""), ha="center", va="center", fontsize=13, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=pal[i % len(pal)], alpha=0.9))
    ax.set_title(title, loc="left"); ax.set_xlabel("t-UMAP 1"); ax.set_ylabel("t-UMAP 2"); ax.set_xticks([]); ax.set_yticks([])
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    leg = ax.legend(loc="upper left", bbox_to_anchor=(1.01, 1), frameon=False, markerscale=5, fontsize=10, title="component")
    fig.tight_layout(); paths = save_figure(fig, f"{OUT}/{fname}"); plt.close(fig)
    lines.append(f"- `{fname}.png`: {title}")
for K in sorted(k for k in kcols if 2 <= k <= 10):
    lab = A[kcols[K]].astype(str); lab = lab.where(lab.str.startswith("MT"), "MT" + lab)
    draw(lab.values, f"DMM components, K = {K} (n = {n:,})", f"tumap_dmm_K{K}", f"dmm_K{K}")
pg = XY.phenograph.astype(str); pg = pg.where(pg.str.startswith("PG"), "PG" + pg)
draw(pg.values, f"Phenograph clusters, k = 30 (n = {n:,})", "tumap_phenograph", "phenograph")
open(f"{OUT}/report.md", "w").write("\n".join(lines) + "\n")
open(f"{OUT}/commands.sh", "w").write(f"cd {os.getcwd()} && MPLBACKEND=Agg {sys.executable} main.py\n")
print(f"figures={len(lines)-1} n={n} -> {OUT}/report.md")
