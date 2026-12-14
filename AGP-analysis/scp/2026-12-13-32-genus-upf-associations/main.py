#!/usr/bin/env python3
"""
Step 32: genus-level associations with ultra-processed food and HEI-2010.

Per genus (the step-23 feature set: level-6 lineages with prevalence >= 10%, `kept` in feature_filter.csv), OLS of the
transformed abundance on the diet exposure with the technical covariates, among FFQ respondents:
    log2(ppm + 1) ~ exposure + C(ffq_protocol) + C(year_bin) + bloom_pct + log10_depth      (primary transform; ppm of all genus-level reads, as step 26)
    CLR           ~ the same                                                                 (sensitivity transform: centred log-ratio over the kept genera +
                                                                                              pooled "other", pseudocount 0.5 on counts)
Exposures: UPF % of energy (effect reported per 10 % of energy) and HEI-2010 total (per 10 points). HC3 robust SE;
Benjamini-Hochberg across genera per exposure x transform. "Hit" = q_BH < 0.05 on the log2 ppm transform.
Comparison with step 26: the microbiotype-defining genera (mwu_log2fc_by_microbiotype.csv, q < 0.01 and |log2FC| >= 1 for any of the
final/DMM microbiotypes) are flagged, and the overlap with the UPF hits is counted (hypergeometric test against the kept set).
Nothing is excluded from the cohort; the models use respondents with the exposure and a known collection year.

Inputs   ../../metadata/2026-12-10-21-genus-table/genus_counts.tsv.gz
         ../../metadata/2026-12-11-23-microbiotypes/dmm/feature_filter.csv
         ../../metadata/2026-12-13-24.2-link-hei-all-protocols/agp_metadata_cohort_hei.tsv.gz
         ../../metadata/2026-12-11-26-mcculloch-ordination/mcculloch/mwu_log2fc_by_microbiotype.csv
Outputs  ../../metadata/<step>/genus_associations.csv         every genus x exposure x transform: n, effect per 10 units, CI, p, q_BH, prevalence, mean ppm, step-26 flag
         ../../metadata/<step>/genus_associations_wide.csv    one row per genus, the four effect/q columns side by side
         ../../metadata/<step>/top_hits.csv                   top 20 up / down per exposure (log2 ppm)
         ../../metadata/<step>/volcano_upf_hei.png            volcano, UPF and HEI (log2 ppm), step-26 genera outlined
         ../../metadata/<step>/forest_top_hits.png            forest of the top 20 hits each direction, UPF (log2 ppm, CLR beside)
         ../../metadata/<step>/{variable_codebook.md, commands.sh, report.md}
Run      cd AGP-analysis/scp/2026-12-13-32-genus-upf-associations && MPLBACKEND=Agg /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python main.py
"""

import gzip
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, "../lib")
from figio import save_figure, panel_figure, save_panel, write_panels_readme, panel_count  # noqa: E402  (2026-12-14: PNG + SVG + PDF per figure; panels)
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy.stats import hypergeom

STEP = os.path.basename(os.getcwd())
COUNTS = "../../metadata/2026-12-10-21-genus-table/genus_counts.tsv.gz"
FILTER = "../../metadata/2026-12-11-23-microbiotypes/dmm/feature_filter.csv"
META = f"../../metadata/{os.environ.get('AGP_HEI_STEP', '2026-12-13-24.2-link-hei-all-protocols')}/agp_metadata_cohort_hei.tsv.gz"   # 2026-12-13: AGP_HEI_STEP selects 24.3 (reviewed NOVA key) when set; default 24.2
MWU26 = "../../metadata/2026-12-11-26-mcculloch-ordination/mcculloch/mwu_log2fc_by_microbiotype.csv"
OUT_DIR = f"../../metadata/{STEP}"
EXPOSURES = {"upf_pct_energy": ("UPF % energy", "per 10 % of energy"), "hei_total": ("HEI-2010 total", "per 10 points")}
TRANSFORMS = ["log2ppm", "clr"]
ALPHA = 0.05
TOP = 20
YEAR_BINS = {"2012": "2012-2013", "2013": "2012-2013", "2022": "2022+", "2023": "2022+", "2024": "2022+", "2025": "2022+", "2026": "2022+"}
COHORT = os.environ.get("AGP_COHORT", "primary")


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


def design(md, exposure):
    """Design matrix for the per-genus OLS from the metadata frame `md`: a constant, the `exposure` column as 'x', dummies for ffq_protocol and year_bin (first level
    dropped), bloom_pct and log10_depth.
    """
    X = pd.get_dummies(md[["ffq_protocol", "year_bin"]], drop_first=True, dtype=float)
    X["bloom_pct"] = md["bloom_pct"].astype(float); X["log10_depth"] = md["log10_depth"].astype(float)
    X.insert(0, "x", md[exposure].astype(float))
    return sm.add_constant(X)


def fit_all(Y, X):
    """OLS of every column of Y (samples x genera) on X; HC3 robust SE for the x coefficient. Returns DataFrame per genus."""
    Xv = X.to_numpy(); n, k = Xv.shape
    XtX_inv = np.linalg.pinv(Xv.T @ Xv)
    H = Xv @ XtX_inv @ Xv.T
    h = np.clip(np.diag(H), 0, 1 - 1e-9)
    B = XtX_inv @ Xv.T @ Y.to_numpy()                      # k x genera
    R = Y.to_numpy() - Xv @ B                                # residuals n x genera
    ix = list(X.columns).index("x")
    a = (XtX_inv @ Xv.T)[ix, :]                              # 1 x n row producing beta_x
    w = (a / (1 - h)) ** 2                                   # HC3 weights
    var_x = (w[:, None] * R ** 2).sum(axis=0)
    se = np.sqrt(var_x); b = B[ix, :]
    from scipy.stats import t as tdist
    tstat = b / se; p = 2 * tdist.sf(np.abs(tstat), n - k)
    tc = tdist.ppf(0.975, n - k)
    return pd.DataFrame({"beta": b, "se": se, "t": tstat, "p": p, "ci_lo": b - tc * se, "ci_hi": b + tc * se, "n": n}, index=Y.columns)


def summary_counts(res):
    """Per exposure x transform: n respondents and the number of genera at q < ALPHA (total, higher, lower)."""
    summ = {}
    for exposure in EXPOSURES:
        for tr in TRANSFORMS:
            d = res[(res["exposure"] == exposure) & (res["transform"] == tr)]
            summ[(exposure, tr)] = {"n": int(d["n"].iloc[0]), "sig": int((d["q_bh"] < ALPHA).sum()), "up": int(((d["q_bh"] < ALPHA) & (d["beta_per_10"] > 0)).sum()),
                                    "down": int(((d["q_bh"] < ALPHA) & (d["beta_per_10"] < 0)).sum())}
    return summ


def draw_figures(res, summ, n_kept, top, panels=False):
    """Draw the volcano figure of both exposures (log2 ppm; step-26 defining genera outlined) and the forest of the top UPF hits with the CLR estimate beside, from
    the results table `res`, the summary dict `summ`, the number of tested genera `n_kept` and the `top` hits table. Saves volcano_upf_hei and forest_top_hits
    (png/svg/pdf) in OUT_DIR; panels=True also writes one volcano per exposure under OUT_DIR/panels/ with a README.
    """
    # ---- figures ----
    plt.rcParams.update({"font.size": 8, "axes.titlesize": 8, "axes.labelsize": 8, "legend.fontsize": 7, "xtick.labelsize": 6, "ytick.labelsize": 6})

    def volcano_panel(ax, exposure, elab, unit):   # 2026-12-14: the former loop body, shared by the combined figure and the stand-alone panel
        """Volcano of one `exposure` (log2 ppm results) on `ax`: grey non-significant, blue / red q < ALPHA by sign, step-26 defining genera outlined, the eight
        smallest-p hits labelled, dashed line at the q threshold; `elab` and `unit` go into the title and x label. Closes over res, summ and n_kept.
        """
        d = res[(res["exposure"] == exposure) & (res["transform"] == "log2ppm")].copy()
        d["nlp"] = -np.log10(d["p"].clip(lower=1e-300))
        sig = d["q_bh"] < ALPHA; dfn = d["step26_microbiotype_defining"] != ""
        ax.scatter(d.loc[~sig, "beta_per_10"], d.loc[~sig, "nlp"], s=9, c="#bdbdbd", linewidths=0, label=f"q >= {ALPHA}")
        ax.scatter(d.loc[sig & (d["beta_per_10"] < 0), "beta_per_10"], d.loc[sig & (d["beta_per_10"] < 0), "nlp"], s=11, c="#2166ac", linewidths=0, label=f"q < {ALPHA}, lower with the exposure")
        ax.scatter(d.loc[sig & (d["beta_per_10"] > 0), "beta_per_10"], d.loc[sig & (d["beta_per_10"] > 0), "nlp"], s=11, c="#b2182b", linewidths=0, label=f"q < {ALPHA}, higher with the exposure")
        ax.scatter(d.loc[dfn, "beta_per_10"], d.loc[dfn, "nlp"], s=28, facecolors="none", edgecolors="k", linewidths=0.5, label="step-26 microbiotype-defining genus")
        lab = d[sig].sort_values("p").head(8)
        for r in lab.itertuples():
            ax.annotate(r.genus.replace("g__", ""), (r.beta_per_10, r.nlp), fontsize=6, xytext=(3, 2), textcoords="offset points", fontstyle="italic")
        thr = d.loc[sig, "p"].max() if sig.any() else np.nan
        if pd.notna(thr):
            ax.axhline(-np.log10(thr), color="k", lw=0.6, ls="--")
        ax.axvline(0, color="k", lw=0.6)
        s_ = summ[(exposure, "log2ppm")]
        ax.set_title(f"{elab}: {s_['sig']} of {n_kept} genera at q < {ALPHA}\n({s_['up']} higher, {s_['down']} lower with the exposure; n = {s_['n']:,})", loc="left")
        ax.set_xlabel(f"change in log2(ppm + 1) {unit}"); ax.set_ylabel("-log10 p (OLS, HC3)"); ax.margins(0.05)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)

    fig, axes = plt.subplots(1, 2, figsize=(8.0, 4.2), layout="constrained")
    for ax, (exposure, (elab, unit)), letter in zip(axes, EXPOSURES.items(), "ab"):
        volcano_panel(ax, exposure, elab, unit)
        ax.text(-0.1, 1.06, letter, transform=ax.transAxes, fontsize=10, fontweight="bold")
    h_, l_ = axes[0].get_legend_handles_labels()
    fig.legend(h_, l_, frameon=False, loc="outside lower center", ncol=4, fontsize=7)
    save_figure(fig, os.path.join(OUT_DIR, "volcano_upf_hei"), dpi=200); plt.close(fig)
    if panels:   # 2026-12-14: one stand-alone volcano per exposure (OUT_DIR/panels/volcano_upf_hei__<exposure>); forest_top_hits is a single panel already
        for exposure, (elab, unit) in EXPOSURES.items():
            fig, ax = panel_figure((4.6, 4.4))
            volcano_panel(ax, exposure, elab, unit)
            ax.set_title(ax.get_title(loc="left") + f"; {COHORT} cohort", loc="left")
            ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=2, fontsize=6)
            save_panel(fig, OUT_DIR, "volcano_upf_hei", exposure)
        readme = write_panels_readme(OUT_DIR, STEP)
        print(f"panels: {panel_count(OUT_DIR)} written under {os.path.dirname(readme)}")

    # forest of the UPF hits (top 20 each direction), log2 ppm with CLR estimate beside
    tu = top[top["exposure"] == "upf_pct_energy"].sort_values("beta_per_10")
    if len(tu):
        fig, ax = plt.subplots(figsize=(8.0, max(2.5, 0.19 * len(tu) + 1.4)), constrained_layout=True)
        y = np.arange(len(tu))
        for yi, r in zip(y, tu.itertuples()):
            col = "#b2182b" if r.beta_per_10 > 0 else "#2166ac"
            ax.plot([r.ci_lo_per_10, r.ci_hi_per_10], [yi, yi], color=col, lw=1.3); ax.plot(r.beta_per_10, yi, "o", color=col, ms=4)
            ax.plot(r.clr_beta_per_10, yi, "d", color="k", ms=3, mfc="none", mew=0.7)
        ax.axvline(0, color="k", lw=0.6)
        ax.set_yticks(y); ax.set_yticklabels([f"{r.genus.replace('g__', '')}" + (f"  [{r.step26_microbiotype_defining}]" if r.step26_microbiotype_defining else "") for r in tu.itertuples()], fontsize=6, fontstyle="italic")
        ax.set_xlabel("change in log2(ppm + 1) per 10 % of energy from UPF (95% CI)\nopen diamond = CLR estimate")
        ax.set_title(f"Genera higher (red) or lower (blue) with UPF: q < {ALPHA}, top {TOP} per direction by p\n"
                     f"n = {summ[('upf_pct_energy', 'log2ppm')]['n']:,} respondents; brackets: step-26 microbiotypes the genus defines (+ enriched, - depleted)", loc="left", fontsize=8)
        ax.margins(y=0.02)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        save_figure(fig, os.path.join(OUT_DIR, "forest_top_hits"), dpi=200); plt.close(fig)


def main():
    """Fit log2(ppm + 1) and CLR of every kept genus on UPF % energy and HEI total (OLS, HC3 SE, protocol / year / bloom / depth adjusted; closed form checked
    against statsmodels), BH within exposure x transform, pick the top hits and draw the figures. Writes genus_associations.csv, genus_associations_wide.csv,
    top_hits.csv, commands.sh, variable_codebook.md and report.md under OUT_DIR; --figures-only / --panels redraw from the saved tables. Exits if an input is missing
    or the HC3 cross-check fails.
    """
    for p in (COUNTS, FILTER, META, MWU26):
        if not os.path.exists(p):
            sys.exit(f"{p} not found")
    os.makedirs(OUT_DIR, exist_ok=True)
    if "--figures-only" in sys.argv[1:] or "--panels" in sys.argv[1:]:   # 2026-12-14: redraw both figures (png/svg/pdf) from the saved tables; nothing else touched; --panels adds the single volcano panels
        res = pd.read_csv(os.path.join(OUT_DIR, "genus_associations.csv")); top = pd.read_csv(os.path.join(OUT_DIR, "top_hits.csv"))
        for d_ in (res, top):
            d_["step26_microbiotype_defining"] = d_["step26_microbiotype_defining"].fillna("").astype(str)
        draw_figures(res, summary_counts(res), int(res["lineage"].nunique()), top, panels="--panels" in sys.argv[1:])
        print(f"--figures-only: redrew volcano_upf_hei and forest_top_hits as png/svg/pdf in {OUT_DIR}; tables, codebook and report untouched"); return
    with open(os.path.join(OUT_DIR, "commands.sh"), "w") as fh:
        fh.write(f"# commands run by scp/{STEP}/main.py (AGP_COHORT={COHORT})\ncd scp/{STEP} && MPLBACKEND=Agg python main.py\n")

    counts = pd.read_csv(COUNTS, sep="\t", index_col=0)                      # lineages x samples
    counts.columns = counts.columns.astype(str)
    filt = pd.read_csv(FILTER)
    kept = filt.loc[filt["kept"], "lineage"].tolist()
    total = counts.sum(axis=0)                                                # all genus-level reads per sample (as step 26's ppm)
    K = counts.loc[kept]                                                      # kept genera x samples
    other = counts.drop(index=kept).sum(axis=0)
    ppm = (K / total * 1e6).T                                                 # samples x genera
    log2ppm = np.log2(ppm + 1)
    M = pd.concat([K.T, other.rename("other")], axis=1) + 0.5                 # samples x (genera + other), pseudocount
    L = np.log(M); clr = (L.sub(L.mean(axis=1), axis=0))[kept]              # CLR over kept + other, then keep genera only
    prevalence = (K.T > 0).mean(axis=0)
    mean_ppm = ppm.mean(axis=0)

    meta = pd.read_csv(META, sep="\t", dtype=str, keep_default_na=False).set_index("sample_name")
    meta["year_bin"] = meta["collection_year"].map(year_bin)
    for col in ("upf_pct_energy", "hei_total", "bloom_pct", "reads_after_blooms"):
        meta[col] = pd.to_numeric(meta[col], errors="coerce")
    meta["log10_depth"] = np.log10(meta["reads_after_blooms"])
    common = meta.index.intersection(ppm.index)
    meta = meta.loc[common]

    mwu = pd.read_csv(MWU26)
    defining = mwu[(mwu["q_bh"] < 0.01) & (mwu["log2fc"].abs() >= 1)]
    def_map = defining.groupby("feature")[["microbiotype", "log2fc"]].apply(lambda d: ";".join(f"{r.microbiotype}{'+' if r.log2fc > 0 else '-'}" for r in d.itertuples())).to_dict()

    frames = []; checks = []
    for exposure, (elab, unit) in EXPOSURES.items():
        md = meta[(meta["ffq_protocol"] != "") & meta[exposure].notna() & (meta["year_bin"] != "unknown") & meta["log10_depth"].notna()]
        X = design(md, exposure)
        for tr, Y in (("log2ppm", log2ppm), ("clr", clr)):
            r = fit_all(Y.loc[md.index], X)
            # cross-check the closed-form HC3 fit against statsmodels on the most abundant genus
            g0 = mean_ppm.idxmax(); smfit = sm.OLS(Y.loc[md.index, g0].to_numpy(), X.to_numpy()).fit(cov_type="HC3")
            ix = list(X.columns).index("x")
            if not (abs(smfit.params[ix] - r.loc[g0, "beta"]) < 1e-8 and abs(smfit.bse[ix] - r.loc[g0, "se"]) < 1e-8):
                sys.exit(f"HC3 cross-check failed for {g0}: {smfit.params[ix]} vs {r.loc[g0, 'beta']}, {smfit.bse[ix]} vs {r.loc[g0, 'se']}")
            checks.append(f"{exposure}/{tr}: statsmodels OLS(HC3) on {genus_name(g0)} beta {smfit.params[ix]:.6g} / se {smfit.bse[ix]:.6g} = closed form {r.loc[g0, 'beta']:.6g} / {r.loc[g0, 'se']:.6g}")
            r["q_bh"] = bh(r["p"])
            r.insert(0, "transform", tr); r.insert(0, "exposure", exposure)
            r.index.name = "lineage"; r = r.reset_index()
            r["genus"] = r["lineage"].map(genus_name)
            for c in ("beta", "se", "ci_lo", "ci_hi"):
                r[c + "_per_10"] = 10 * r[c]
            r["prevalence"] = r["lineage"].map(prevalence); r["mean_ppm"] = r["lineage"].map(mean_ppm)
            r["step26_microbiotype_defining"] = r["lineage"].map(def_map).fillna("")
            frames.append(r)
    res = pd.concat(frames, ignore_index=True)
    res = res[["exposure", "transform", "lineage", "genus", "n", "beta_per_10", "se_per_10", "ci_lo_per_10", "ci_hi_per_10", "t", "p", "q_bh", "prevalence", "mean_ppm", "step26_microbiotype_defining"]]
    res.to_csv(os.path.join(OUT_DIR, "genus_associations.csv"), index=False)
    wide = res.pivot_table(index=["lineage", "genus", "prevalence", "mean_ppm", "step26_microbiotype_defining"], columns=["exposure", "transform"], values=["beta_per_10", "q_bh"], aggfunc="first")
    wide.columns = [f"{v}__{e}__{t}" for v, e, t in wide.columns]
    wide.reset_index().to_csv(os.path.join(OUT_DIR, "genus_associations_wide.csv"), index=False)

    # top hits (log2 ppm), both exposures
    tops = []
    for exposure in EXPOSURES:
        d = res[(res["exposure"] == exposure) & (res["transform"] == "log2ppm")]
        sig = d[d["q_bh"] < ALPHA]
        up = sig[sig["beta_per_10"] > 0].sort_values("p").head(TOP).assign(direction="up")
        dn = sig[sig["beta_per_10"] < 0].sort_values("p").head(TOP).assign(direction="down")
        tops += [up, dn]
    top = pd.concat(tops, ignore_index=True)
    # CLR agreement for the hits
    clr_idx = res[res["transform"] == "clr"].set_index(["exposure", "lineage"])
    top["clr_beta_per_10"] = [clr_idx.loc[(e, l), "beta_per_10"] for e, l in zip(top["exposure"], top["lineage"])]
    top["clr_q_bh"] = [clr_idx.loc[(e, l), "q_bh"] for e, l in zip(top["exposure"], top["lineage"])]
    top.to_csv(os.path.join(OUT_DIR, "top_hits.csv"), index=False)

    # summary numbers
    n_kept = len(kept)
    summ = summary_counts(res)
    lp = res[(res["transform"] == "log2ppm")]
    u = lp[lp["exposure"] == "upf_pct_energy"].set_index("lineage"); h = lp[lp["exposure"] == "hei_total"].set_index("lineage")
    both_sig = int(((u["q_bh"] < ALPHA) & (h["q_bh"] < ALPHA)).sum())
    opposite = int(((u["q_bh"] < ALPHA) & (h["q_bh"] < ALPHA) & (np.sign(u["beta_per_10"]) != np.sign(h["beta_per_10"]))).sum())
    rho_uh = u["beta_per_10"].corr(h["beta_per_10"], method="spearman")
    c_lp = res[(res["exposure"] == "upf_pct_energy") & (res["transform"] == "log2ppm")].set_index("lineage"); c_clr = res[(res["exposure"] == "upf_pct_energy") & (res["transform"] == "clr")].set_index("lineage")
    rho_tr = c_lp["beta_per_10"].corr(c_clr["beta_per_10"], method="spearman")
    both_tr = int(((c_lp["q_bh"] < ALPHA) & (c_clr["q_bh"] < ALPHA)).sum())
    # overlap with step-26 defining genera
    n_def = int((u["step26_microbiotype_defining"] != "").sum()); n_hit = int((u["q_bh"] < ALPHA).sum())
    n_ov = int(((u["q_bh"] < ALPHA) & (u["step26_microbiotype_defining"] != "")).sum())
    p_hyper = hypergeom.sf(n_ov - 1, n_kept, n_def, n_hit) if n_hit else np.nan

    draw_figures(res, summ, n_kept, top, panels=True)   # a full run writes the panels too (2026-12-14)

    # ---- codebook ----
    cb = [f"# Variable codebook - step {STEP}", "", "## genus_associations.csv (one row per genus x exposure x transform)", "", "| column | meaning |", "|---|---|",
          "| exposure | upf_pct_energy (step 14.2) or hei_total (step 24.2) |",
          "| transform | log2ppm = log2(ppm + 1), ppm of all genus-level reads (step 26 convention); clr = centred log-ratio over the kept genera + other, pseudocount 0.5 |",
          "| lineage / genus | GG2 level-6 lineage and its genus label (unclassified genera named by their deepest named rank) |",
          "| n | respondents fitted (exposure present, protocol known, collection year known) |",
          "| beta_per_10, se_per_10, ci_lo_per_10, ci_hi_per_10 | OLS slope x 10 (per 10 % of energy or 10 HEI points), HC3 SE and 95% CI, adjusted for ffq_protocol, year_bin, bloom_pct, log10_depth |",
          "| t, p, q_bh | test of the slope; BH across the kept genera within exposure x transform |",
          "| prevalence, mean_ppm | share of cohort samples with the genus; mean ppm in the cohort |",
          "| step26_microbiotype_defining | microbiotypes (step 26 MWU q < 0.01, abs log2FC >= 1) the genus defines, + enriched / - depleted; blank if none |", "",
          "## top_hits.csv", "", "The q < 0.05 genera on log2 ppm, top 20 per direction and exposure by p, with the CLR slope and q beside (direction = up / down).", "",
          "## genus_associations_wide.csv", "", "One row per genus; beta_per_10__<exposure>__<transform> and q_bh__<exposure>__<transform>."]
    open(os.path.join(OUT_DIR, "variable_codebook.md"), "w").write("\n".join(cb) + "\n")

    # ---- report ----
    def hit_table(exposure, direction):
        """Markdown table lines of the top hits of `exposure` in `direction` ('up' / 'down'): effect with CI, p, q, prevalence, mean ppm, CLR estimate and step-26
        annotation; ['(none)'] when empty. Closes over top.
        """
        d = top[(top["exposure"] == exposure) & (top["direction"] == direction)]
        if not len(d):
            return ["(none)"]
        rows = ["| genus | effect per 10 units (95% CI) | p | q_BH | prevalence | mean ppm | CLR effect (q) | step-26 defining |", "|---|---|---|---|---|---|---|---|"]
        for r in d.itertuples():
            rows.append(f"| {r.genus} | {r.beta_per_10:+.3f} ({r.ci_lo_per_10:+.3f} to {r.ci_hi_per_10:+.3f}) | {r.p:.2g} | {r.q_bh:.2g} | {100 * r.prevalence:.0f}% | {r.mean_ppm:,.0f} | "
                        f"{r.clr_beta_per_10:+.3f} ({r.clr_q_bh:.2g}) | {r.step26_microbiotype_defining or '-'} |")
        return rows
    lines = [f"# Step 32 - genus-level associations with UPF % energy and HEI-2010, {COHORT} cohort", "",
             f"Genera tested: {n_kept} (step-23 feature set, prevalence >= 10%; of {counts.shape[0]:,} level-6 lineages). Cohort samples {len(common):,}. "
             f"Respondents fitted: UPF {summ[('upf_pct_energy', 'log2ppm')]['n']:,}, HEI {summ[('hei_total', 'log2ppm')]['n']:,}.", "",
             "Model per genus: `y ~ exposure + C(ffq_protocol) + C(year_bin) + bloom_pct + log10_depth`, HC3 SE; y = log2(ppm + 1) (primary) or CLR (sensitivity); "
             f"effect per 10 % of energy (UPF) or 10 points (HEI); BH across genera. Hit = q_BH < {ALPHA}. The fits are vectorised closed-form OLS with HC3 "
             "standard errors, checked against statsmodels on one genus per exposure x transform: " + "; ".join(checks) + ".", "",
             "## Counts", "", "| exposure | transform | n | q < 0.05 | higher with exposure | lower with exposure |", "|---|---|---|---|---|---|"] + \
            [f"| {e} | {t} | {v['n']:,} | {v['sig']} | {v['up']} | {v['down']} |" for (e, t), v in summ.items()] + [
             "", f"- UPF vs HEI (log2 ppm): Spearman of the per-genus effects rho = {rho_uh:+.3f}; genera significant for both {both_sig}, of which with opposite sign {opposite}.",
             f"- log2 ppm vs CLR (UPF): Spearman of the effects rho = {rho_tr:+.3f}; significant on both transforms {both_tr}.",
             f"- Overlap with the step-26 microbiotype-defining genera: {n_def} of the {n_kept} tested genera define a microbiotype (MWU q < 0.01, |log2FC| >= 1); "
             f"{n_ov} of the {n_hit} UPF hits are among them (hypergeometric p = {p_hyper:.2g})." +
             (" With most tested genera defining some microbiotype this overlap test has little power; the informative comparison is per genus (last column of the tables)." if n_def / n_kept > 0.8 else ""), "",
             f"## UPF % energy: top {TOP} genera higher with UPF (log2 ppm, q < {ALPHA})", ""] + hit_table("upf_pct_energy", "up") + [
             "", f"## UPF % energy: top {TOP} genera lower with UPF", ""] + hit_table("upf_pct_energy", "down") + [
             "", f"## HEI-2010: top {TOP} genera higher with HEI", ""] + hit_table("hei_total", "up") + [
             "", f"## HEI-2010: top {TOP} genera lower with HEI", ""] + hit_table("hei_total", "down") + [
             "", "Figures: `volcano_upf_hei.png` (both exposures, step-26 defining genera outlined), `forest_top_hits.png` (UPF hits with the CLR estimate beside).", "",
             "Effects are associations in respondents after protocol, era, bloom and depth adjustment; a per-10 % effect of 0.3 in log2 ppm is a 23% change in abundance per 10 % of energy.", "",
             "## Outputs", ""] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
             ["genus_associations.csv", "genus_associations_wide.csv", "top_hits.csv", "volcano_upf_hei.png", "forest_top_hits.png", "variable_codebook.md", "commands.sh"]]
    open(os.path.join(OUT_DIR, "report.md"), "w").write("\n".join(lines) + "\n")
    print(f"cohort={COHORT} genera={n_kept} " + "; ".join(f"{e}/{t}: n={v['n']} sig={v['sig']} up={v['up']} down={v['down']}" for (e, t), v in summ.items()) +
          f"; overlap26 {n_ov}/{n_hit} of {n_def} defining p={p_hyper:.2g}; rho_upf_hei={rho_uh:+.3f}; rho_log2_clr={rho_tr:+.3f}")
    tu_ = top[(top["exposure"] == "upf_pct_energy")]
    print("UPF up: " + ", ".join(f"{r.genus}({r.beta_per_10:+.2f})" for r in tu_[tu_["direction"] == "up"].head(10).itertuples()))
    print("UPF down: " + ", ".join(f"{r.genus}({r.beta_per_10:+.2f})" for r in tu_[tu_["direction"] == "down"].head(10).itertuples()))
    print(f"report: {os.path.join(OUT_DIR, 'report.md')}")


if __name__ == "__main__":
    main()
