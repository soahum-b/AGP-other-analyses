#!/usr/bin/env python3
"""
Step 33: enterosignatures - non-negative matrix factorisation of the genus relative abundances.

Frioux et al. 2023 (Cell Host Microbe 31:1111) describe the gut microbiome as mixtures of five "enterosignatures" (ES)
found by NMF on genus-level relative abundances: ES-Bact (Bacteroides), ES-Firm (Firmicutes / Lachnospiraceae-
Ruminococcaceae), ES-Prev (Prevotella), ES-Bifi (Bifidobacterium) and ES-Esch (Escherichia). Where the DMM (step 23)
gives every sample one component, NMF gives every sample a weight on each signature - a continuous description of
the same two-lobed cloud (step 27). This step fits k = 5 on the AGP cohort and asks how the weights relate to diet
and to the DMM components.

    matrix       samples x genera relative abundance (fraction of all genus-level reads), the step-23 feature set
                 (genera with prevalence >= 10%; the pooled "other" is left out so that no signature is "unclassified")
    NMF          sklearn.decomposition.NMF(n_components = 5, init = "nndsvd", solver = "cd", beta_loss = "frobenius",
                 max_iter = 2000, random_state = 20261211); H rows (signatures) are scaled to sum 1 over genera and W
                 rescaled accordingly, then each sample's weights are normalised to sum 1 (relative weights, as Frioux)
    naming       by the top genus of each signature (ES-<genus>) and matched to the published five by their marker genera
    fit quality  reconstruction error (Frobenius) and per-sample cosine similarity between the sample and its reconstruction;
                 k = 2..8 reconstruction error with the same seed, for the record (k = 5 is fixed by the published model)
    diet         Spearman of each relative weight with UPF % energy, UPF % weight (with / without beverages) and HEI-2010 total
                 among respondents, pooled and within protocol; covariate-adjusted OLS (weight ~ exposure + protocol + year bin
                 + bloom % + log depth) for UPF % energy and HEI, slope per 10 units, BH across the 5 signatures
    DMM          Kruskal-Wallis of every weight across the DMM components at K = 4 and K = 10 (step 25 assignments) with the
                 epsilon-squared effect size; median weight per component
    figure       the five weights on the step-26 t-UMAP; a bar chart of the top genera per signature; weights by DMM component

Inputs   ../../metadata/2026-12-11-26-mcculloch-ordination/mcculloch/genus_ppm.csv                 (samples x kept genera + other, ppm)
         ../../metadata/2026-12-11-26-mcculloch-ordination/mcculloch/tumap_coordinates_clusters.csv
         ../../metadata/2026-12-11-25-diet-aligned-microbiotypes/resolve/assignments_all_K.csv
         ../../metadata/2026-12-13-24.2-link-hei-all-protocols/agp_metadata_cohort_hei.tsv.gz
Outputs  ../../metadata/<step>/signature_genus_loadings.csv     H: genera x signatures (each signature sums to 1) + rank
         ../../metadata/<step>/signature_top_genera.csv         top 10 genera per signature
         ../../metadata/<step>/sample_signature_weights.csv     W: sample x signatures (relative, sum 1) + dominant signature + cosine fit
         ../../metadata/<step>/nmf_fit_by_k.csv                 reconstruction error k = 2..8
         ../../metadata/<step>/signature_vs_diet.csv            Spearman + adjusted slopes
         ../../metadata/<step>/signature_vs_dmm.csv             Kruskal-Wallis + medians by component (K = 4, 10)
         ../../metadata/<step>/tumap_signature_weights.png, signature_top_genera.png, signature_weights_by_dmm.png
         ../../metadata/<step>/{variable_codebook.md, commands.sh, report.md}
Run      cd AGP-analysis/scp/2026-12-13-33-enterosignatures && MPLBACKEND=Agg /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python main.py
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
import statsmodels.formula.api as smf
from scipy.stats import kruskal, spearmanr
from sklearn.decomposition import NMF

STEP = os.path.basename(os.getcwd())
PPM26 = "../../metadata/2026-12-11-26-mcculloch-ordination/mcculloch/genus_ppm.csv"
COORDS = "../../metadata/2026-12-11-26-mcculloch-ordination/mcculloch/tumap_coordinates_clusters.csv"
ASSIGN = "../../metadata/2026-12-11-25-diet-aligned-microbiotypes/resolve/assignments_all_K.csv"
META = f"../../metadata/{os.environ.get('AGP_HEI_STEP', '2026-12-13-24.2-link-hei-all-protocols')}/agp_metadata_cohort_hei.tsv.gz"   # 2026-12-13: AGP_HEI_STEP selects 24.3 (reviewed NOVA key) when set; default 24.2
OUT_DIR = f"../../metadata/{STEP}"
K = 5
SEED = 20261211
K_RANGE = range(2, 9)
DMM_KS = [4, 10]
EXPOSURES = {"upf_pct_energy": "UPF % energy", "upf_pct_grams": "UPF % food weight", "upf_pct_grams_excl_beverages": "UPF % food weight, no beverages", "hei_total": "HEI-2010 total"}
ADJUSTED = ["upf_pct_energy", "hei_total"]
PUBLISHED = {"ES-Bact": ["Bacteroides", "Phocaeicola"], "ES-Firm": ["Faecalibacterium", "Blautia", "Ruminococcus", "Roseburia", "Agathobacter", "Lachnospira", "Gemmiger", "Anaerostipes"],
             "ES-Prev": ["Prevotella"], "ES-Bifi": ["Bifidobacterium"], "ES-Esch": ["Escherichia"]}
YEAR_BINS = {"2012": "2012-2013", "2013": "2012-2013", "2022": "2022+", "2023": "2022+", "2024": "2022+", "2025": "2022+", "2026": "2022+"}
COHORT = os.environ.get("AGP_COHORT", "primary")
PALETTE = ["#4477AA", "#EE6677", "#228833", "#CCBB44", "#AA3377", "#66CCEE", "#BBBBBB"]


def year_bin(y):
    """Map a collection year (any type) to its YEAR_BINS label; an unbinned all-digit year is returned as its own string, anything else as 'unknown'."""
    y = str(y)
    return YEAR_BINS.get(y, y if y.isdigit() else "unknown")


def bh(p):
    """Benjamini-Hochberg adjusted q-values for an array-like of p-values, returned in the input order and capped at 1."""
    p = np.asarray(p, dtype=float); n = len(p); order = np.argsort(p); ranked = np.empty(n)
    q = p[order] * n / (np.arange(n) + 1); q = np.minimum.accumulate(q[::-1])[::-1]
    ranked[order] = np.minimum(q, 1.0)
    return ranked


def genus_name(lineage):
    """Genus label of a GG2 lineage string: its last rank, or 'unclassified <deepest named rank>' when the genus field is empty."""
    g = lineage.split(";")[-1]
    return g if g not in ("g__", "") else "unclassified " + [x for x in lineage.split(";") if x.split("__")[1]][-1]


def short(g):
    """g__Bacteroides_H_857956 -> Bacteroides_H (GG2 numeric suffix removed for display only)."""
    g = g.replace("g__", "")
    parts = g.split("_")
    return "_".join(p for p in parts if not p.isdigit())


def draw_figures(sw, names, published, topdf, dd, dmm, panels=False):
    """Draw the three enterosignature figures from the weights table `sw`, the signature `names` and their `published` matches, the top-genera table `topdf`, the
    weights-with-DMM-assignments frame `dd` and the Kruskal-Wallis table `dmm`: weights on the step-26 t-UMAP, top-10 genera per signature, weights by DMM component.
    Saves tumap_signature_weights, signature_top_genera and signature_weights_by_dmm (png/svg/pdf) in OUT_DIR; panels=True also writes one panel per signature / K
    under OUT_DIR/panels/ with a README.
    """
    # ---- figures ----
    plt.rcParams.update({"font.size": 8, "axes.titlesize": 8, "axes.labelsize": 8, "legend.fontsize": 7, "xtick.labelsize": 6, "ytick.labelsize": 6})
    coords = pd.read_csv(COORDS, dtype={"sample_name": str}).set_index("sample_name")[["tumap1", "tumap2"]]
    emb = sw.join(coords, how="inner")
    fig, axes = plt.subplots(1, K, figsize=(2.3 * K, 2.9), constrained_layout=True)
    for ax, n, letter in zip(axes, names, "abcdefg"):
        o = np.argsort(emb[n].to_numpy())
        sc = ax.scatter(emb["tumap1"].to_numpy()[o], emb["tumap2"].to_numpy()[o], c=emb[n].to_numpy()[o], s=1.2, cmap="viridis", vmin=0, vmax=1, linewidths=0, rasterized=True)
        ax.set_title(f"{n}\nmedian weight {emb[n].median():.2f}\ndominant in {int((emb['dominant_signature'] == n).sum()):,} samples", loc="left")
        ax.set_xticks([]); ax.set_yticks([])
        for sp in ax.spines.values():
            sp.set_linewidth(0.5)
    axes[0].annotate("", xy=(0.18, 0.02), xytext=(0.02, 0.02), xycoords="axes fraction", arrowprops=dict(arrowstyle="->", lw=0.6))
    axes[0].annotate("", xy=(0.02, 0.18), xytext=(0.02, 0.02), xycoords="axes fraction", arrowprops=dict(arrowstyle="->", lw=0.6))
    axes[0].text(0.19, 0.02, "t-UMAP 1", fontsize=6, transform=axes[0].transAxes, va="center"); axes[0].text(0.02, 0.2, "t-UMAP 2", fontsize=6, transform=axes[0].transAxes, ha="left")
    cb = fig.colorbar(sc, ax=axes.tolist(), shrink=0.8, pad=0.01); cb.set_label("relative signature weight (sum 1 per sample)", fontsize=7); cb.ax.tick_params(labelsize=6)
    fig.suptitle(f"Enterosignature weights (NMF, k = {K}) on the step-26 t-UMAP, {len(emb):,} samples ({COHORT}); every sample carries all five weights, which sum to 1", fontsize=8, x=0.01, ha="left")
    save_figure(fig, os.path.join(OUT_DIR, "tumap_signature_weights"), dpi=200); plt.close(fig)
    if panels:   # 2026-12-14: one stand-alone map per signature (OUT_DIR/panels/tumap_signature_weights__<signature>), each with its own colour bar
        for n in names:
            fig, ax = panel_figure((4.6, 4.2))
            o = np.argsort(emb[n].to_numpy())
            sc = ax.scatter(emb["tumap1"].to_numpy()[o], emb["tumap2"].to_numpy()[o], c=emb[n].to_numpy()[o], s=1.2, cmap="viridis", vmin=0, vmax=1, linewidths=0, rasterized=True)
            ax.set_title(f"Enterosignature {n} weight on the step-26 t-UMAP (NMF, k = {K}; {len(emb):,} samples, {COHORT})\n"
                         f"median weight {emb[n].median():.2f}; dominant in {int((emb['dominant_signature'] == n).sum()):,} samples; weights of a sample sum to 1", loc="left")
            ax.set_xticks([]); ax.set_yticks([])
            for sp in ax.spines.values():
                sp.set_linewidth(0.5)
            ax.annotate("", xy=(0.18, 0.02), xytext=(0.02, 0.02), xycoords="axes fraction", arrowprops=dict(arrowstyle="->", lw=0.6))
            ax.annotate("", xy=(0.02, 0.18), xytext=(0.02, 0.02), xycoords="axes fraction", arrowprops=dict(arrowstyle="->", lw=0.6))
            ax.text(0.19, 0.02, "t-UMAP 1", fontsize=6, transform=ax.transAxes, va="center"); ax.text(0.02, 0.2, "t-UMAP 2", fontsize=6, transform=ax.transAxes, ha="left")
            cb = fig.colorbar(sc, ax=ax, shrink=0.8, pad=0.02); cb.set_label("relative signature weight (sum 1 per sample)", fontsize=7); cb.ax.tick_params(labelsize=6)
            save_panel(fig, OUT_DIR, "tumap_signature_weights", n)

    fig, axes = plt.subplots(1, K, figsize=(2.4 * K, 3.2), constrained_layout=True)
    for i, (ax, n) in enumerate(zip(axes, names)):
        t = topdf[topdf["signature"] == n]
        y = np.arange(len(t))[::-1]
        ax.barh(y, t["loading"], color=PALETTE[i % len(PALETTE)])
        ax.set_yticks(y); ax.set_yticklabels([short(g) for g in t["genus"]], fontsize=6, fontstyle="italic")
        ax.set_title(n + "\n" + (f"matches {published[i]}" if published[i] else "no published match"), loc="left"); ax.set_xlabel("loading (share of signature)")
        ax.margins(x=0.05)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
    fig.suptitle("Top 10 genera of each enterosignature (second title line: the Frioux et al. 2023 signature matched by marker genus)", fontsize=8, x=0.01, ha="left")
    save_figure(fig, os.path.join(OUT_DIR, "signature_top_genera"), dpi=200); plt.close(fig)
    if panels:   # 2026-12-14: one stand-alone bar chart per signature (OUT_DIR/panels/signature_top_genera__<signature>)
        for i, n in enumerate(names):
            t = topdf[topdf["signature"] == n]
            fig, ax = panel_figure((3.8, 3.4))
            y = np.arange(len(t))[::-1]
            ax.barh(y, t["loading"], color=PALETTE[i % len(PALETTE)])
            ax.set_yticks(y); ax.set_yticklabels([short(g) for g in t["genus"]], fontsize=6, fontstyle="italic")
            ax.set_title(f"Top {len(t)} genera of enterosignature {n} (NMF, k = {K}; {COHORT})\n" + (f"matches {published[i]} of Frioux et al. 2023 by marker genus" if published[i] else "no published Frioux et al. 2023 match"), loc="left")
            ax.set_xlabel("loading (share of signature)"); ax.margins(x=0.05)
            for s in ("top", "right"):
                ax.spines[s].set_visible(False)
            save_panel(fig, OUT_DIR, "signature_top_genera", n)

    def dmm_panel(ax, k):   # 2026-12-14: the former loop body, shared by the combined figure and the stand-alone panel
        """Grouped bars of the median weight (IQR error bars) of every signature within each DMM component at K = `k` on `ax`, component sizes in the tick labels and
        the Kruskal-Wallis p / epsilon-squared range in the title; closes over dd, names and dmm.
        """
        col = f"K{k}"; comps = sorted(dd[col].unique(), key=lambda s: (len(s), s)); x = np.arange(len(comps)); w = 0.8 / K
        for i, n in enumerate(names):
            med = [dd.loc[dd[col] == cpt, n].median() for cpt in comps]
            q1 = [dd.loc[dd[col] == cpt, n].quantile(0.25) for cpt in comps]; q3 = [dd.loc[dd[col] == cpt, n].quantile(0.75) for cpt in comps]
            ax.bar(x + (i - (K - 1) / 2) * w, med, w, color=PALETTE[i % len(PALETTE)], label=n)
            ax.errorbar(x + (i - (K - 1) / 2) * w, med, yerr=[np.array(med) - np.array(q1), np.array(q3) - np.array(med)], fmt="none", ecolor="k", elinewidth=0.5, capsize=0)
        ax.set_xticks(x); ax.set_xticklabels([f"{cpt}\n(n = {int((dd[col] == cpt).sum()):,})" for cpt in comps], fontsize=6)
        ax.set_ylabel("relative weight (median, IQR)")
        kw = dmm[dmm["dmm_K"] == k]
        ax.set_title(f"DMM K = {k}: every weight differs across components (Kruskal-Wallis p <= {kw['kruskal_p'].max():.1g}; "
                     f"epsilon-squared {kw['epsilon_squared'].min():.2f}-{kw['epsilon_squared'].max():.2f})", loc="left")
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)

    fig, axes = plt.subplots(len(DMM_KS), 1, figsize=(8.0, 2.6 * len(DMM_KS)), constrained_layout=True)
    for ax, k in zip(np.atleast_1d(axes), DMM_KS):
        dmm_panel(ax, k)
    np.atleast_1d(axes)[0].legend(frameon=False, ncol=K, fontsize=7, loc="upper right")
    fig.suptitle("Enterosignature weights across the DMM components (step 25 assignments)", fontsize=8, x=0.01, ha="left")
    save_figure(fig, os.path.join(OUT_DIR, "signature_weights_by_dmm"), dpi=200); plt.close(fig)
    if panels:   # 2026-12-14: one stand-alone figure per K (OUT_DIR/panels/signature_weights_by_dmm__K<k>)
        for k in DMM_KS:
            fig, ax = panel_figure((max(5.0, 0.75 * k + 2.0), 3.2))
            dmm_panel(ax, k)
            ax.set_title(f"Enterosignature weights across the DMM components at K = {k} (step-25 assignments; {COHORT})\n" + ax.get_title(loc="left"), loc="left")
            ax.legend(frameon=False, ncol=K, fontsize=7, loc="upper right", title="enterosignature (bar = median, line = IQR)", title_fontsize=7)
            save_panel(fig, OUT_DIR, "signature_weights_by_dmm", f"K{k}")
        readme = write_panels_readme(OUT_DIR, STEP)
        print(f"panels: {panel_count(OUT_DIR)} written under {os.path.dirname(readme)}")


def main():
    """Fit NMF (k in K_RANGE, keep K) on the step-26 genus fractions, name the signatures by their top genus and match them to the published five, relate the
    per-sample weights to UPF / HEI (Spearman and adjusted OLS, BH) and to the step-25 DMM components (Kruskal-Wallis), and draw the figures. Writes
    nmf_fit_by_k.csv, signature_genus_loadings.csv, signature_top_genera.csv, sample_signature_weights.csv, signature_vs_diet.csv, signature_vs_dmm.csv, commands.sh,
    variable_codebook.md and report.md under OUT_DIR; --figures-only / --panels redraw from the saved tables.
    """
    for p in (PPM26, COORDS, ASSIGN, META):
        if not os.path.exists(p):
            sys.exit(f"{p} not found")
    os.makedirs(OUT_DIR, exist_ok=True)
    if "--figures-only" in sys.argv[1:] or "--panels" in sys.argv[1:]:   # 2026-12-14: redraw the three figures (png/svg/pdf) from the saved tables; NMF and statistics untouched; --panels adds the single panels
        sw = pd.read_csv(os.path.join(OUT_DIR, "sample_signature_weights.csv"), dtype={"sample_name": str}).set_index("sample_name")
        topdf = pd.read_csv(os.path.join(OUT_DIR, "signature_top_genera.csv")); topdf["published_match"] = topdf["published_match"].fillna("").astype(str)
        names = list(dict.fromkeys(topdf["signature"])); published = [topdf.loc[topdf["signature"] == n, "published_match"].iloc[0] for n in names]
        dmm = pd.read_csv(os.path.join(OUT_DIR, "signature_vs_dmm.csv"))
        dd = sw.join(pd.read_csv(ASSIGN, dtype=str).set_index("sample_name"), how="inner")
        draw_figures(sw, names, published, topdf, dd, dmm, panels="--panels" in sys.argv[1:])
        print(f"--figures-only: redrew tumap_signature_weights, signature_top_genera and signature_weights_by_dmm as png/svg/pdf in {OUT_DIR}; tables, codebook and report untouched"); return
    open(os.path.join(OUT_DIR, "commands.sh"), "w").write(f"# commands run by scp/{STEP}/main.py (AGP_COHORT={COHORT})\ncd scp/{STEP} && MPLBACKEND=Agg python main.py\n")

    ppm = pd.read_csv(PPM26, dtype={"sample_name": str}).set_index("sample_name")   # IDs as text: 10317.000001010 must not become 10317.00000101
    other_share = float((ppm["other"] / 1e6).mean())
    X = (ppm.drop(columns=["other"]) / 1e6)                                   # samples x genera, fraction of all genus-level reads
    genera = X.columns.tolist(); gname = {g: genus_name(g) for g in genera}

    # ---- NMF ----
    fits = []
    for k in K_RANGE:
        m = NMF(n_components=k, init="nndsvd", solver="cd", beta_loss="frobenius", max_iter=2000, random_state=SEED, tol=1e-5)
        W = m.fit_transform(X.to_numpy()); fits.append({"k": k, "reconstruction_err": m.reconstruction_err_, "n_iter": m.n_iter_,
                                                       "explained": 1 - m.reconstruction_err_ ** 2 / np.sum(X.to_numpy() ** 2)})
        if k == K:
            model, W5 = m, W
    fitk = pd.DataFrame(fits); fitk.to_csv(os.path.join(OUT_DIR, "nmf_fit_by_k.csv"), index=False)
    H = model.components_                                                      # k x genera
    scale = H.sum(axis=1); H = H / scale[:, None]; W5 = W5 * scale[None, :]    # each signature sums to 1 over genera
    # name signatures by their top genus and map to the published five
    top_idx = [int(np.argmax(H[i])) for i in range(K)]
    names, published = [], []
    for i in range(K):
        tg = short(gname[genera[top_idx[i]]]); names.append(f"ES-{tg}")
        matched = [pub for pub, markers in PUBLISHED.items() if any(mk.lower() in tg.lower() for mk in markers)]
        published.append(matched[0] if matched else "")
    # if two signatures share a name, suffix with rank
    seen = {}
    for i, n in enumerate(names):
        seen[n] = seen.get(n, 0) + 1
        if names.count(n) > 1:
            names[i] = f"{n}_{seen[n]}"
    Wn = W5 / np.clip(W5.sum(axis=1, keepdims=True), 1e-12, None)              # relative weights, sum 1 per sample
    recon = W5 @ H
    Xa = X.to_numpy()
    cos = (Xa * recon).sum(axis=1) / (np.linalg.norm(Xa, axis=1) * np.linalg.norm(recon, axis=1) + 1e-12)

    load = pd.DataFrame(H.T, index=genera, columns=names); load.insert(0, "genus", [gname[g] for g in genera])
    for n in names:
        load[f"rank_{n}"] = load[n].rank(ascending=False).astype(int)
    load.index.name = "lineage"; load.reset_index().to_csv(os.path.join(OUT_DIR, "signature_genus_loadings.csv"), index=False)
    tops = []
    for i, n in enumerate(names):
        o = np.argsort(-H[i])[:10]
        for rnk, j in enumerate(o, 1):
            tops.append({"signature": n, "published_match": published[i], "rank": rnk, "lineage": genera[j], "genus": gname[genera[j]], "loading": H[i, j],
                         "cohort_mean_abundance": float(X.iloc[:, j].mean())})
    topdf = pd.DataFrame(tops); topdf.to_csv(os.path.join(OUT_DIR, "signature_top_genera.csv"), index=False)

    sw = pd.DataFrame(Wn, index=X.index, columns=names); sw.index.name = "sample_name"
    sw["dominant_signature"] = sw[names].idxmax(axis=1); sw["dominant_weight"] = sw[names].max(axis=1); sw["cosine_fit"] = cos
    sw["total_weight_raw"] = W5.sum(axis=1)
    sw.reset_index().to_csv(os.path.join(OUT_DIR, "sample_signature_weights.csv"), index=False)

    # ---- metadata, diet ----
    meta = pd.read_csv(META, sep="\t", dtype=str, keep_default_na=False).set_index("sample_name")
    meta["year_bin"] = meta["collection_year"].map(year_bin)
    for col in list(EXPOSURES) + ["bloom_pct", "reads_after_blooms"]:
        meta[col] = pd.to_numeric(meta[col], errors="coerce")
    meta = meta[["ffq_protocol", "year_bin", "bloom_pct", "reads_after_blooms"] + list(EXPOSURES)].copy()
    meta["log10_depth"] = np.log10(meta["reads_after_blooms"])
    df = sw.join(meta[["ffq_protocol", "year_bin", "bloom_pct", "log10_depth"] + list(EXPOSURES)], how="inner")
    resp = df[df["ffq_protocol"] != ""]
    protocols = sorted(resp["ffq_protocol"].unique())
    rows = []
    for e, elab in EXPOSURES.items():
        for stratum in protocols + ["pooled"]:
            sub = resp if stratum == "pooled" else resp[resp["ffq_protocol"] == stratum]
            sub = sub.dropna(subset=[e]); sub = sub[sub["year_bin"] != "unknown"]
            for n in names:
                row = {"exposure": e, "exposure_label": elab, "stratum": stratum, "signature": n, "n": len(sub)}
                if len(sub) >= 20:
                    rho, p = spearmanr(sub[e], sub[n]); row.update({"spearman_rho": rho, "spearman_p": p})
                    if e in ADJUSTED:
                        d = sub.rename(columns={n: "y", e: "x"})
                        formula = "y ~ x + C(year_bin) + bloom_pct + log10_depth" + (" + C(ffq_protocol)" if stratum == "pooled" else "")
                        fit = smf.ols(formula, data=d).fit(cov_type="HC3"); ci = fit.conf_int().loc["x"]
                        row.update({"slope_per_10": 10 * fit.params["x"], "slope_lo": 10 * ci[0], "slope_hi": 10 * ci[1], "slope_p": fit.pvalues["x"]})
                rows.append(row)
    diet = pd.DataFrame(rows)
    diet["spearman_q_bh"] = np.nan; diet["slope_q_bh"] = np.nan
    for (e, st), idx in diet.groupby(["exposure", "stratum"]).groups.items():
        idx = pd.Index(idx)
        m = diet.loc[idx, "spearman_p"].notna().to_numpy()
        if m.any():
            diet.loc[idx[m], "spearman_q_bh"] = bh(diet.loc[idx[m], "spearman_p"])
        if "slope_p" in diet.columns:
            m2 = diet.loc[idx, "slope_p"].notna().to_numpy()
            if m2.any():
                diet.loc[idx[m2], "slope_q_bh"] = bh(diet.loc[idx[m2], "slope_p"])
    diet.to_csv(os.path.join(OUT_DIR, "signature_vs_diet.csv"), index=False)

    # ---- DMM components ----
    asg = pd.read_csv(ASSIGN, dtype=str).set_index("sample_name")
    dd = sw.join(asg, how="inner")
    drows = []
    for k in DMM_KS:
        col = f"K{k}"
        comps = sorted(dd[col].unique(), key=lambda s: (len(s), s))
        for n in names:
            groups = [dd.loc[dd[col] == cpt, n].to_numpy() for cpt in comps]
            hstat, p = kruskal(*groups); N = len(dd)
            eps2 = (hstat - len(comps) + 1) / (N - len(comps))
            row = {"dmm_K": k, "signature": n, "n": N, "kruskal_H": hstat, "kruskal_p": p, "epsilon_squared": eps2}
            for cpt, g in zip(comps, groups):
                row[f"median_{cpt}"] = float(np.median(g))
            row["highest_component"] = comps[int(np.argmax([np.median(g) for g in groups]))]
            drows.append(row)
    dmm = pd.DataFrame(drows); dmm.to_csv(os.path.join(OUT_DIR, "signature_vs_dmm.csv"), index=False)

    draw_figures(sw, names, published, topdf, dd, dmm, panels=True)   # a full run writes the panels too (2026-12-14)

    # ---- codebook ----
    cb = [f"# Variable codebook - step {STEP}", "", "## sample_signature_weights.csv (one row per cohort sample)", "", "| column | meaning |", "|---|---|",
          "| sample_name | AGP sample ID |"] + [f"| {n} | relative weight of the signature (weights sum to 1 per sample); published match: {published[i] or 'none'} |" for i, n in enumerate(names)] + [
          "| dominant_signature, dominant_weight | signature with the largest weight and that weight |",
          "| cosine_fit | cosine similarity between the sample's genus profile and its NMF reconstruction |",
          "| total_weight_raw | row sum of W before normalisation (W scaled so that every signature row of H sums to 1) |", "",
          "## signature_genus_loadings.csv", "", "lineage, genus, one loading column per signature (each signature sums to 1 over the genera), rank_<signature>.", "",
          "## signature_top_genera.csv", "", "signature, published_match, rank (1-10), lineage, genus, loading, cohort_mean_abundance (fraction of genus-level reads).", "",
          "## signature_vs_diet.csv", "", "exposure, stratum (protocol or pooled), signature, n, spearman_rho / p / q_bh (BH over the 5 signatures within exposure x stratum); for UPF % energy and HEI also "
          "slope_per_10 / lo / hi / p / q_bh from `weight ~ exposure + C(year_bin) + bloom_pct + log10_depth (+ C(ffq_protocol) pooled)`, HC3 SE, per 10 units.", "",
          "## signature_vs_dmm.csv", "", "dmm_K, signature, n, kruskal_H, kruskal_p, epsilon_squared, median_<component>, highest_component.", "",
          "## nmf_fit_by_k.csv", "", "k, reconstruction_err (Frobenius), n_iter, explained (1 - err^2 / ||X||^2)."]
    open(os.path.join(OUT_DIR, "variable_codebook.md"), "w").write("\n".join(cb) + "\n")

    # ---- report ----
    f5 = fitk[fitk["k"] == K].iloc[0]
    esch = [g for g in genera if gname[g].startswith("g__Escherichia")]
    if esch:
        e_mean = float(X[esch[0]].mean()); e_rank = int((X.mean(axis=0) > e_mean).sum()) + 1
        e_best = max(range(K), key=lambda i: load.loc[esch[0], names[i]])
        esch_note = (f" No ES-Esch: {gname[esch[0]]} is in the feature set but after the step-16 removal of the Escherichia bloom ASV it averages "
                     f"{100 * e_mean:.2f}% of genus-level reads (rank {e_rank} of {len(genera)}); its largest loading is {load.loc[esch[0], names[e_best]]:.3f} on {names[e_best]}.")
    else:
        esch_note = " No ES-Esch: Escherichia is not in the feature set."
    sig_lines = ["| signature | published match | top genera (loading) | median weight | dominant in | mean cosine fit of its dominant samples |", "|---|---|---|---|---|---|"]
    for i, n in enumerate(names):
        t = topdf[topdf["signature"] == n].head(6)
        dom = sw["dominant_signature"] == n
        sig_lines.append(f"| {n} | {published[i] or '-'} | " + ", ".join(f"{short(r.genus)} ({r.loading:.2f})" for r in t.itertuples()) +
                         f" | {sw[n].median():.3f} | {int(dom.sum()):,} ({100 * dom.mean():.1f}%) | {sw.loc[dom, 'cosine_fit'].mean():.3f} |")
    pooled = diet[diet["stratum"] == "pooled"]
    diet_lines = ["| exposure | signature | n | Spearman rho (p, q) | adjusted slope per 10 units (95% CI), p, q |", "|---|---|---|---|---|"]
    for r in pooled.itertuples():
        adj = (f"{r.slope_per_10:+.4f} ({r.slope_lo:+.4f} to {r.slope_hi:+.4f}), p = {r.slope_p:.2g}, q = {r.slope_q_bh:.2g}" if pd.notna(getattr(r, "slope_per_10", np.nan)) else "-")
        diet_lines.append(f"| {r.exposure_label} | {r.signature} | {r.n:,} | {r.spearman_rho:+.3f} ({r.spearman_p:.2g}, {r.spearman_q_bh:.2g}) | {adj} |")
    prot_lines = ["| exposure | signature | " + " | ".join(f"{p} rho (p)" for p in protocols) + " |", "|---|---|" + "---|" * len(protocols)]
    for e, elab in EXPOSURES.items():
        for n in names:
            cells = []
            for p in protocols:
                r = diet[(diet["exposure"] == e) & (diet["signature"] == n) & (diet["stratum"] == p)].iloc[0]
                cells.append(f"{r.spearman_rho:+.3f} ({r.spearman_p:.2g})" if pd.notna(r.spearman_rho) else "(n < 20)")
            prot_lines.append(f"| {elab} | {n} | " + " | ".join(cells) + " |")
    dmm_lines = []
    for k in DMM_KS:
        kw = dmm[dmm["dmm_K"] == k]; comps = [c.replace("median_", "") for c in kw.columns if c.startswith("median_") and kw[c].notna().all()]
        dmm_lines += [f"### DMM K = {k} (n = {int(kw['n'].iloc[0]):,})", "", "| signature | Kruskal-Wallis H | p | epsilon2 | highest component | " + " | ".join(f"median {c}" for c in comps) + " |",
                      "|---|---|---|---|---|" + "---|" * len(comps)]
        for r in kw.itertuples():
            dmm_lines.append(f"| {r.signature} | {r.kruskal_H:.1f} | {r.kruskal_p:.2g} | {r.epsilon_squared:.3f} | {r.highest_component} | " + " | ".join(f"{getattr(r, 'median_' + c):.3f}" for c in comps) + " |")
        dmm_lines.append("")
    lines = [f"# Step 33 - enterosignatures (NMF, k = {K}) on the genus relative abundances, {COHORT} cohort", "",
             f"Samples {len(X):,}; genera {len(genera)} (step-23 feature set; the pooled `other` - mean {100 * other_share:.1f}% of genus-level reads - is left out). "
             f"sklearn NMF, init nndsvd, coordinate descent, Frobenius loss, max_iter 2000, seed {SEED}; converged in {int(f5['n_iter'])} iterations; "
             f"reconstruction error {f5['reconstruction_err']:.4f}, explained {100 * f5['explained']:.1f}% of the squared abundance; per-sample cosine fit median {np.median(cos):.3f} "
             f"(p10 {np.percentile(cos, 10):.3f}). k = 5 follows Frioux et al. 2023; the error curve for k = 2..8 is in `nmf_fit_by_k.csv` (" +
             ", ".join(f"k={int(r.k)} {100 * r.explained:.1f}%" for r in fitk.itertuples()) + ").", "",
             "## The five signatures", ""] + sig_lines + ["",
             "Signatures are named by their top genus and matched to the published five (ES-Bact, ES-Firm, ES-Prev, ES-Bifi, ES-Esch) by marker genera; an unmatched signature is an AGP-specific one." +
             (esch_note if "ES-Esch" not in published else "") +
             (" Greengenes2 splits the former Bacteroides into Phocaeicola_A and Bacteroides_H, so ES-Bact can split in two." if published.count("ES-Bact") > 1 else ""), "",
             f"## Diet (pooled respondents, protocol as covariate in the adjusted model; n = {int(pooled['n'].max()):,} max)", ""] + diet_lines + ["",
             "Read the pooled Spearman against the adjusted slope and the within-protocol table below: a pooled correlation that is not matched by a "
             "within-protocol correlation or by the adjusted slope is the instrument effect (UPF medians differ between the VioScreen protocols, step 14.2; the protocols also "
             "differ in era and composition, step 22), not a diet-signature association.", "",
             "## Diet, Spearman within protocol", ""] + prot_lines + ["", "## DMM components (step 25 assignments)", ""] + dmm_lines + [
             "Figures: `tumap_signature_weights.png`, `signature_top_genera.png`, `signature_weights_by_dmm.png`.", "",
             "## Outputs", ""] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
             ["sample_signature_weights.csv", "signature_genus_loadings.csv", "signature_top_genera.csv", "nmf_fit_by_k.csv", "signature_vs_diet.csv", "signature_vs_dmm.csv",
              "tumap_signature_weights.png", "signature_top_genera.png", "signature_weights_by_dmm.png", "variable_codebook.md", "commands.sh"]]
    open(os.path.join(OUT_DIR, "report.md"), "w").write("\n".join(lines) + "\n")
    print(f"cohort={COHORT} samples={len(X)} genera={len(genera)} explained={100 * f5['explained']:.1f}% cosine_median={np.median(cos):.3f}")
    for i, n in enumerate(names):
        t = topdf[topdf["signature"] == n].head(5)
        print(f"  {n} [{published[i] or '-'}]: " + ", ".join(f"{short(r.genus)} {r.loading:.2f}" for r in t.itertuples()) + f"; median w {sw[n].median():.3f}; dominant {int((sw['dominant_signature'] == n).sum())}")
    pu = pooled[pooled["exposure"] == "upf_pct_energy"]
    print("UPF rho: " + ", ".join(f"{r.signature} {r.spearman_rho:+.3f} (q {r.spearman_q_bh:.2g})" for r in pu.itertuples()))
    ph = pooled[pooled["exposure"] == "hei_total"]
    print("HEI rho: " + ", ".join(f"{r.signature} {r.spearman_rho:+.3f} (q {r.spearman_q_bh:.2g})" for r in ph.itertuples()))
    print("KW: " + "; ".join(f"K{r.dmm_K} {r.signature} p={r.kruskal_p:.1g} eps2={r.epsilon_squared:.2f} top={r.highest_component}" for r in dmm.itertuples()))
    print(f"report: {os.path.join(OUT_DIR, 'report.md')}")


if __name__ == "__main__":
    main()
