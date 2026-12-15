#!/usr/bin/env python3
"""
Step 7: UPF association of the enzyme microbiotypes and the enzyme scores - the AGP step 29 / 29.2 machinery applied to
the step-6 enzyme clusterings, plus continuous models of the step-4 scores.

Clusterings tested   core mucin matrix at every K = 2..8 (step 6 assignments_enzyme_all_K.csv), the broad matrix at its K* and
                     the LPS matrix at its K* (both criteria where they differ; step 6 k_star.csv).
Contrasts            step-29 CONTRASTS: UPF % energy (primary), UPF % food weight, UPF % food weight without beverages, HEI-2010
                     total; quartiles cut WITHIN FFQ protocol among respondents with a value (the step-29 code, imported).
Per cluster          Q4 vs Q1: Fisher OR with Woolf CI, Wilson CI of the Q4 share, BH across the clusters of a clustering, CMH on
                     protocol and on year bin with Breslow-Day (step 29 per_cluster_tests) -> enrichment_per_cluster.csv.
                     All four quartiles: Cochran-Armitage trend (z, p, odds per quartile step), Q4-vs-rest and Q1-vs-rest OR with
                     CMH on protocol, quartile composition (step 29.2 per_cluster) -> trend_per_cluster.csv.
                     Global: chi-square over Q1 + Q4 (step 29) and over all four quartiles (step 29.2) with Cramer's V -> global_tests.csv.
Continuous           Spearman of mucin_core_score, mucin_broad_score, mucin_sulfatase_score and lps_score with every contrast
                     variable, pooled and within each protocol; OLS score ~ exposure + C(ffq_protocol) + C(year_bin) + bloom_pct +
                     log10_depth + weighted_nsti with HC3 SE (step 31 fit(), extended by the sample NSTI), effect per 10 % of energy
                     / 10 HEI points, BH across the score x exposure tests -> score_vs_diet.csv; the same per scoreable core and
                     LPS EC with log2(ppm + 1) as the outcome -> ec_vs_diet.csv.
Figures (PNG + SVG + PDF, panels/)   forest_q4_vs_q1_<contrast> (Q4 share per cluster, K* clusterings), forest_two_tails_<contrast>,
                     composition_<contrast> (ALL FOUR quartiles, dashed cohort baseline, dagger = trend q < 0.05),
                     forest_composition_upf_energy_coreAllK (core matrix at every K: Q4-vs-Q1 forest + Q1-Q4 composition), tumap_enriched_clusters_<contrast>, score_vs_<exposure> (within-protocol fits),
                     ec_forest (effect per 10 % energy / 10 HEI points per EC).
Inputs   ../../metadata/2026-12-15-6-enzyme-microbiotypes/{assignments_enzyme_all_K.csv, enzyme_microbiotypes.csv, k_star.csv}
         ../../metadata/2026-12-15-4-enzyme-profiles/{enzyme_scores.csv, sample_enzyme_profiles.csv, ec_summary.csv}
         ../../../AGP-analysis/metadata/2026-12-11-26-mcculloch-ordination/mcculloch/tumap_coordinates_clusters.csv
         ../../../AGP-analysis/scp/2026-12-13-29-cluster-upf-enrichment/main.py and 2026-12-14-29.2-cluster-upf-trend/main.py (imported)
Outputs  ../../metadata/<step>/{enrichment_per_cluster.csv, trend_per_cluster.csv, global_tests.csv, score_vs_diet.csv, ec_vs_diet.csv, figures, panels/,
         report.md, variable_codebook.md (+ .csv), commands.sh, notes_for_docs.md}
Usage    cd AGP-enzyme-analysis/scp/2026-12-15-7-upf-association && MPLBACKEND=Agg /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python main.py
         main.py --figures-only   redraw every figure from the saved tables
"""

import datetime as dt
import importlib.util
import os
import sys
import time
import warnings

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy.stats import spearmanr

sys.path.insert(0, "../lib")
from figio import save_figure as _save_figure, panel_figure, save_panel, write_panels_readme, panel_count, fit_text_to_figure  # noqa: E402


def save_figure(fig, path, **kw):
    """figio.save_figure after wrapping over-long titles / labels / suptitle to the figure width (figio.fit_text_to_figure)."""
    fit_text_to_figure(fig)
    return _save_figure(fig, path, **kw)

from codebook.main import write_variable_codebook  # noqa: E402
try:
    from figure_style import apply_figure_style  # noqa: E402
    apply_figure_style()
except Exception:
    plt.rcParams.update({"font.size": 7, "axes.titlesize": 8, "axes.labelsize": 7, "xtick.labelsize": 6.5, "ytick.labelsize": 6.5,
                         "legend.fontsize": 6.5, "axes.spines.top": False, "axes.spines.right": False})
warnings.filterwarnings("ignore")

STEP = os.path.basename(os.getcwd())
COHORT = os.environ.get("AGP_COHORT", "primary")
ROOT = "../.." if COHORT == "primary" else f"../../sensitivity/{COHORT}"
AGP = "../../../AGP-analysis" if COHORT == "primary" else f"../../../AGP-analysis/sensitivity/{COHORT}"
AGP_SCP = "../../../AGP-analysis/scp"
S4 = f"{ROOT}/metadata/2026-12-15-4-enzyme-profiles"
S6 = f"{ROOT}/metadata/2026-12-15-6-enzyme-microbiotypes"
COORDS = f"{AGP}/metadata/2026-12-11-26-mcculloch-ordination/mcculloch/tumap_coordinates_clusters.csv"
OUT_DIR = f"{ROOT}/metadata/{STEP}"
STEP29 = "2026-12-13-29-cluster-upf-enrichment"
STEP292 = "2026-12-14-29.2-cluster-upf-trend"


def _import(name, path):
    """Import the sister-project step module at `path` under `name` (its helpers are reused, not re-implemented)."""
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


_cwd = os.getcwd()
os.chdir(os.path.join(AGP_SCP, STEP292))        # the step-29.2 module imports step 29 relative to its own folder
s29 = _import("step29", os.path.join("..", STEP29, "main.py"))
s292 = _import("step292", "main.py")
os.chdir(_cwd)
CONTRASTS, MIN_N, ALPHA, QS = s29.CONTRASTS, s29.MIN_N, s29.ALPHA, s292.QS
SCORES = {"mucin_core_score": "mucin core (5 scoreable ECs)", "mucin_broad_score": "mucin broad (26 ECs)", "mucin_sulfatase_score": "mucin sulfatases (3 ECs)", "lps_score": "lipid A / LPS (10 ECs)"}
COVARIATES = "C(year_bin) + bloom_pct + log10_depth + weighted_nsti"
PROTOCOL_COLOURS = {"V4": "#4477AA", "V5": "#EE6677", "mexico-V5": "#228833"}
SCOREABLE_NOTE = "Scoreable ECs only (step 3): core 5 of 10, LPS 10 of 11."


def log_cmd(fh, text):
    """Append one line to commands.sh and flush."""
    fh.write(text.rstrip("\n") + "\n"); fh.flush()


def pretty(name):
    """Display name of a clustering key: 'core_K3' -> 'core K = 3'."""
    m, k = name.split("_K")
    names = {"core": "mucin core", "broad": "mucin broad", "lps": "LPS"}
    return f"{names[m]} K = {k}"


def fit_continuous(d, y, x, pooled):
    """Spearman and covariate-adjusted OLS (HC3) of outcome y on exposure x over the complete cases of d (step 31 fit(), + weighted_nsti).

    Returns a dict: n, spearman rho / p, slope per 10 units with 95 % CI and p, standardised beta, R2, unadjusted slope per 10.
    """
    dd = d[[y, x, "year_bin", "bloom_pct", "log10_depth", "weighted_nsti", "ffq_protocol"]].dropna()
    dd = dd[dd["year_bin"] != "unknown"]
    out = {"n": len(dd)}
    if len(dd) < 20 or dd[x].std() == 0 or dd[y].std() == 0:
        return out
    rho, p = spearmanr(dd[x], dd[y]); out.update({"spearman_rho": rho, "spearman_p": p})
    dd = dd.rename(columns={y: "y", x: "x"})
    m = smf.ols("y ~ x + " + COVARIATES + (" + C(ffq_protocol)" if pooled else ""), data=dd).fit(cov_type="HC3")
    ci = m.conf_int().loc["x"]
    out.update({"slope_per_10": 10 * m.params["x"], "slope_lo": 10 * ci[0], "slope_hi": 10 * ci[1], "slope_p": m.pvalues["x"], "std_beta": m.params["x"] * dd["x"].std() / dd["y"].std(),
                "model_r2": m.rsquared, "unadjusted_slope_per_10": 10 * smf.ols("y ~ x", data=dd).fit().params["x"], "outcome_mean": dd["y"].mean(), "outcome_sd": dd["y"].std()})
    return out


def load_saved():
    """The saved tables for --figures-only."""
    rd = lambda f, **kw: pd.read_csv(os.path.join(OUT_DIR, f), **kw)
    return (rd("enrichment_per_cluster.csv", dtype={"clustering": str, "contrast": str, "cluster": str}), rd("trend_per_cluster.csv", dtype={"clustering": str, "contrast": str, "cluster": str}),
            rd("global_tests.csv", dtype={"clustering": str, "contrast": str}), rd("score_vs_diet.csv"), rd("ec_vs_diet.csv"))


def main():
    """Enrichment, trend, continuous models, figures, codebook, report and notes (or --figures-only)."""
    figures_only = "--figures-only" in sys.argv[1:]
    for p in (os.path.join(S6, "assignments_enzyme_all_K.csv"), os.path.join(S6, "enzyme_microbiotypes.csv"), os.path.join(S6, "k_star.csv"), os.path.join(S4, "enzyme_scores.csv"), COORDS):
        if not os.path.exists(p):
            sys.exit(f"{p} not found" + (f" - cohort '{COHORT}' has no PICRUSt2 run yet" if COHORT != "primary" else " - run steps 4 and 6 first"))
    os.makedirs(OUT_DIR, exist_ok=True)
    cmd_log = open(os.path.join(OUT_DIR, "commands.sh"), "w" if not figures_only else "a")
    log_cmd(cmd_log, f"# commands run by scp/{STEP}/main.py on {dt.datetime.now():%Y-%m-%d %H:%M} (AGP_COHORT={COHORT}); step-29 / 29.2 helpers imported from {AGP_SCP}/{STEP29}, {STEP292}")
    log_cmd(cmd_log, f"cd scp/{STEP} && MPLBACKEND=Agg {sys.executable} main.py {' '.join(sys.argv[1:])}")
    t0 = time.time()

    # --- cohort table ------------------------------------------------------------------------------------------------------
    scores = pd.read_csv(os.path.join(S4, "enzyme_scores.csv"), dtype={"sample_name": str, "ffq_protocol": str, "microbiotype": str, "upf_quartile": str, "collection_year": str}, keep_default_na=False, na_values=[""])
    for c in ("ffq_protocol", "microbiotype", "collection_year"):
        scores[c] = scores[c].fillna("")
    scores["year_bin"] = scores["collection_year"].map(s29.year_bin)
    scores["ffq_protocol"] = scores["ffq_protocol"].replace("", "none")
    allk = pd.read_csv(os.path.join(S6, "assignments_enzyme_all_K.csv"), dtype=str, keep_default_na=False)
    ks = sorted(int(c[1:]) for c in allk.columns if c.startswith("K") and c[1:].isdigit() and int(c[1:]) >= 2)
    em = pd.read_csv(os.path.join(S6, "enzyme_microbiotypes.csv"), dtype=str, keep_default_na=False)
    kstar = pd.read_csv(os.path.join(S6, "k_star.csv"))
    df = scores.merge(allk[["sample_name"] + [f"K{k}" for k in ks]].rename(columns={f"K{k}": f"core_K{k}" for k in ks}), on="sample_name", how="left")
    clusterings = {f"core_K{k}": f"core_K{k}" for k in ks}
    kstar_cols = {}   # clustering key -> (matrix, criteria)
    for r in kstar.itertuples():
        key = f"{r.matrix}_K{int(r.K_star)}"
        kstar_cols.setdefault(key, (r.matrix, []))[1].append(r.criterion)
        if r.matrix != "core":
            df[key] = df["sample_name"].map(em.set_index("sample_name")[f"em_{r.matrix}_{r.criterion}"]).fillna("")
            clusterings[key] = key
    for c in clusterings.values():
        df[c] = df[c].fillna("")
    coords = pd.read_csv(COORDS, dtype={"sample_name": str})[["sample_name", "tumap1", "tumap2"]]
    # quartiles within protocol for every contrast variable (step 29 main(), verbatim logic)
    for name, (col, _) in CONTRASTS.items():
        v = pd.to_numeric(df[col], errors="coerce"); has = v.notna() & (df["ffq_protocol"] != "none")
        q = pd.Series("", index=df.index, dtype=object)
        for p in sorted(df.loc[has, "ffq_protocol"].unique()):
            m = has & (df["ffq_protocol"] == p)
            cuts = v[m].quantile([0.25, 0.5, 0.75]).values
            q[m] = pd.cut(v[m], bins=[-np.inf, *cuts, np.inf], labels=QS).astype(str)
        df[f"q_{name}"] = q
    panel_keys = [k for k in clusterings if k in kstar_cols]   # the K* clusterings (core K*, broad K*, LPS K*)
    kp = ", ".join(k + " (" + "+".join(kstar_cols[k][1]) + ")" for k in panel_keys)
    log_cmd(cmd_log, f"# clusterings: {', '.join(clusterings)}; K* panels: {kp}")

    if figures_only:
        per, trend, glob, svd, evd = load_saved()
    else:
        # --- per-cluster enrichment (Q4 vs Q1) and trend (all four quartiles) -----------------------------------------------
        per_rows, trend_rows, glob_rows = [], [], []
        for cname, (col, clabel) in CONTRASTS.items():
            resp4 = df[df[f"q_{cname}"].isin(QS)]
            resp2 = df[df[f"q_{cname}"].isin(["Q1", "Q4"])]
            for kname, lcol in clusterings.items():
                sub2 = resp2[resp2[lcol] != ""]; sub4 = resp4[resp4[lcol] != ""]
                if len(sub2) < 10 or sub2[lcol].nunique() < 2:
                    continue
                res, g2 = s29.per_cluster_tests(sub2, lcol, f"q_{cname}", ["ffq_protocol", "year_bin"])
                res.insert(0, "clustering", kname); res.insert(1, "contrast", cname); per_rows.append(res)
                tr, g4 = s292.per_cluster(sub4, lcol, f"q_{cname}")
                tr.insert(0, "clustering", kname); tr.insert(1, "contrast", cname); trend_rows.append(tr)
                glob_rows.append({"clustering": kname, "contrast": cname, "matrix": kname.split("_K")[0], "K": int(kname.split("_K")[1]), "k_star_criteria": ";".join(kstar_cols.get(kname, ("", []))[1]),
                                  **{f"q4q1_{k}": v for k, v in g2.items()}, **{f"four_{k}": v for k, v in g4.items()},
                                  "n_clusters": len(res), "n_informative": int((res["n"] >= MIN_N).sum()), "n_bh_significant": int((res["q_bh"] < ALPHA).sum()),
                                  "n_surviving_protocol_cmh": int(((res["q_bh"] < ALPHA) & (res["cmh_p_ffq_protocol"] < ALPHA)).sum()),
                                  "n_trend_q_significant": int(((tr["trend_q_bh"] < ALPHA) & tr["informative"]).sum()),
                                  "max_or_informative": res.loc[res["n"] >= MIN_N, "odds_ratio"].max(), "min_or_informative": res.loc[res["n"] >= MIN_N, "odds_ratio"].min()})
        per = pd.concat(per_rows, ignore_index=True); trend = pd.concat(trend_rows, ignore_index=True); glob = pd.DataFrame(glob_rows)
        per.to_csv(os.path.join(OUT_DIR, "enrichment_per_cluster.csv"), index=False, float_format="%.6g")
        trend.to_csv(os.path.join(OUT_DIR, "trend_per_cluster.csv"), index=False, float_format="%.6g")
        glob.to_csv(os.path.join(OUT_DIR, "global_tests.csv"), index=False, float_format="%.6g")

        # --- continuous: scores and per-EC ------------------------------------------------------------------------------------
        rows = []
        for s in SCORES:
            for cname, (col, clabel) in CONTRASTS.items():
                rows.append({"score": s, "exposure": col, "contrast": cname, "scope": "pooled", **fit_continuous(df, s, col, pooled=True)})
                for p in ("V4", "V5", "mexico-V5"):
                    rows.append({"score": s, "exposure": col, "contrast": cname, "scope": p, **fit_continuous(df[df["ffq_protocol"] == p], s, col, pooled=False)})
        svd = pd.DataFrame(rows)
        for scope in svd["scope"].unique():
            m = (svd["scope"] == scope) & svd["slope_p"].notna()
            svd.loc[m, "slope_q_bh"] = s29.bh(svd.loc[m, "slope_p"])
            svd.loc[m, "spearman_q_bh"] = s29.bh(svd.loc[m, "spearman_p"])
        svd.to_csv(os.path.join(OUT_DIR, "score_vs_diet.csv"), index=False, float_format="%.6g")
        prof = pd.read_csv(os.path.join(S4, "sample_enzyme_profiles.csv"), dtype={"sample_name": str})
        ecs = pd.read_csv(os.path.join(S4, "ec_summary.csv"), dtype=str)
        ecs = ecs[ecs["tier"].isin(["core", "lps"])]
        dfe = df.merge(prof[["sample_name"] + [f"ppm_{e}" for e in ecs["ec"]]], on="sample_name", how="left")
        rows = []
        for r in ecs.itertuples():
            dfe[f"log2ppm_{r.ec}"] = np.log2(dfe[f"ppm_{r.ec}"] + 1)
            for cname, (col, clabel) in CONTRASTS.items():
                rows.append({"ec": r.ec, "tier": r.tier, "gene": r.gene if isinstance(r.gene, str) else "", "name": r.name, "exposure": col, "contrast": cname, "scope": "pooled",
                             "outcome": "log2(ppm + 1)", **fit_continuous(dfe, f"log2ppm_{r.ec}", col, pooled=True)})
        evd = pd.DataFrame(rows)
        for cname in CONTRASTS:
            m = (evd["contrast"] == cname) & evd["slope_p"].notna()
            evd.loc[m, "slope_q_bh"] = s29.bh(evd.loc[m, "slope_p"]); evd.loc[m, "spearman_q_bh"] = s29.bh(evd.loc[m, "spearman_p"])
        evd.to_csv(os.path.join(OUT_DIR, "ec_vs_diet.csv"), index=False, float_format="%.6g")
        log_cmd(cmd_log, f"# statistics done: {len(per)} enrichment rows, {len(trend)} trend rows, {len(glob)} global rows, {len(svd)} score models, {len(evd)} EC models; {time.time() - t0:.0f} s")

    # --- figures ----------------------------------------------------------------------------------------------------------
    emb = df.merge(coords, on="sample_name", how="inner")

    def title_for(kname, cname, g):
        crit = f" (K* by {' and '.join(c.replace('_', ' ') for c in kstar_cols[kname][1])})" if kname in kstar_cols else ""
        return f"{pretty(kname)}{crit}: chi-square {g['q4q1_chi2']:.1f}, df {int(g['q4q1_df'])}, p = {g['q4q1_p']:.2g}, V = {g['q4q1_cramers_v']:.3f}"

    for cname, (col, clabel) in CONTRASTS.items():
        keys = [k for k in panel_keys if ((per["clustering"] == k) & (per["contrast"] == cname)).any()]
        if not keys:
            continue
        gl = glob[glob["contrast"] == cname].set_index("clustering")
        base_n = int(gl.loc[keys[0], "q4q1_n"]); base = gl.loc[keys[0], "q4q1_baseline_q4_share"]
        # 1. forest Q4 vs Q1 (step-29 forest: Q4 share with Wilson CI)
        heights = [max(1.8, 0.3 * ((per["clustering"] == k) & (per["contrast"] == cname)).sum() + 1.0) for k in keys]
        fig, axes = plt.subplots(len(keys), 1, figsize=(7.4, sum(heights)), gridspec_kw={"height_ratios": heights}, constrained_layout=True)
        for ax, k in zip(np.atleast_1d(axes), keys):
            res = per[(per["clustering"] == k) & (per["contrast"] == cname)]
            s29.forest(ax, res, gl.loc[k, "q4q1_baseline_q4_share"], title_for(k, cname, gl.loc[k]))
        fig.suptitle(f"{clabel} Q4 vs Q1 (quartiles within FFQ protocol; n = {base_n:,} Q1+Q4 respondents, baseline Q4 share {100 * base:.1f}% dashed), enzyme microbiotypes at K*.\n"
                     f"Red / blue = q_BH < {ALPHA} and CMH-on-protocol p < {ALPHA} (enriched / depleted); grey = n < {MIN_N}. {SCOREABLE_NOTE}", fontsize=7, x=0.01, ha="left")
        save_figure(fig, os.path.join(OUT_DIR, f"forest_q4_vs_q1_{cname}")); plt.close(fig)
        for k in keys:
            res = per[(per["clustering"] == k) & (per["contrast"] == cname)]
            fig, ax = panel_figure((7.4, max(2.4, 0.3 * len(res) + 1.4)))
            s29.forest(ax, res, gl.loc[k, "q4q1_baseline_q4_share"], f"{clabel} Q4 vs Q1, {title_for(k, cname, gl.loc[k])}\nn = {base_n:,} Q1+Q4 respondents; dashed = baseline Q4 share "
                                                                   f"{100 * base:.1f}%; red / blue = q_BH < {ALPHA} and CMH-on-protocol p < {ALPHA}; grey = n < {MIN_N}")
            save_panel(fig, OUT_DIR, f"forest_q4_vs_q1_{cname}", k)
        # 2. two-tail forest and 3. composition (step 29.2)
        heights = [max(1.8, 0.34 * ((trend["clustering"] == k) & (trend["contrast"] == cname)).sum() + 1.2) for k in keys]
        fig, axes = plt.subplots(len(keys), 1, figsize=(8.4, sum(heights)), gridspec_kw={"height_ratios": heights}, constrained_layout=True)
        for ax, k in zip(np.atleast_1d(axes), keys):
            tr = trend[(trend["clustering"] == k) & (trend["contrast"] == cname)]
            s292.forest_two_tails(ax, tr, f"{pretty(k)}: four-quartile chi-square p = {gl.loc[k, 'four_p']:.2g}, V = {gl.loc[k, 'four_cramers_v']:.3f}")
        fig.suptitle(f"{clabel}: Q4-vs-rest (orange) and Q1-vs-rest (purple) odds ratios per enzyme microbiotype, n = {int(gl.loc[keys[0], 'four_n']):,} respondents across all four quartiles.\n"
                     f"Filled marker = q_BH < {ALPHA}; faded = n < {MIN_N}. {SCOREABLE_NOTE}", fontsize=7, x=0.01, ha="left")
        save_figure(fig, os.path.join(OUT_DIR, f"forest_two_tails_{cname}")); plt.close(fig)
        for k in keys:
            tr = trend[(trend["clustering"] == k) & (trend["contrast"] == cname)]
            fig, ax = panel_figure((8.0, max(2.4, 0.34 * len(tr) + 1.6)))
            s292.forest_two_tails(ax, tr, f"{clabel}, {pretty(k)}: Q4-vs-rest and Q1-vs-rest odds ratios (n = {int(gl.loc[k, 'four_n']):,} respondents, four-quartile chi-square p = {gl.loc[k, 'four_p']:.2g})")
            save_panel(fig, OUT_DIR, f"forest_two_tails_{cname}", k)
        fig, axes = plt.subplots(1, len(keys), figsize=(3.2 * len(keys) + 1.4, 3.4), constrained_layout=True)
        for j, (ax, k) in enumerate(zip(np.atleast_1d(axes), keys)):
            tr = trend[(trend["clustering"] == k) & (trend["contrast"] == cname)]
            g4 = {c.replace("four_", ""): v for c, v in gl.loc[k].items() if c.startswith("four_")}
            s292.composition_panel(ax, tr, g4, f"{pretty(k)}: chi-square p = {g4['p']:.2g}, V = {g4['cramers_v']:.3f}", show_legend=(j == len(keys) - 1))
        fig.suptitle(f"{clabel} quartile composition (Q1-Q4, within FFQ protocol) of every enzyme microbiotype at K*; dashed = all respondents (n = {int(gl.loc[keys[0], 'four_n']):,}); "
                     f"z = Cochran-Armitage trend, dagger = trend q_BH < {ALPHA}, * = n < {MIN_N}. {SCOREABLE_NOTE}", fontsize=7, x=0.01, ha="left")
        save_figure(fig, os.path.join(OUT_DIR, f"composition_{cname}")); plt.close(fig)
        for k in keys:
            tr = trend[(trend["clustering"] == k) & (trend["contrast"] == cname)]
            g4 = {c.replace("four_", ""): v for c, v in gl.loc[k].items() if c.startswith("four_")}
            fig, ax = panel_figure((4.6, 3.4))
            s292.composition_panel(ax, tr, g4, f"{clabel} quartile composition of the {pretty(k)} enzyme microbiotypes (n = {int(g4['n']):,} respondents; chi-square p = {g4['p']:.2g}, V = {g4['cramers_v']:.3f})\n"
                                               f"dashed = all respondents; z = Cochran-Armitage trend; dagger = trend q_BH < {ALPHA}; * = n < {MIN_N}")
            save_panel(fig, OUT_DIR, f"composition_{cname}", k)
        # 4. t-UMAP with enriched / depleted clusters (step-29 map logic)
        def map_panel(ax, k):
            res = per[(per["clustering"] == k) & (per["contrast"] == cname)]
            surv = res[(res["q_bh"] < ALPHA) & (res["cmh_p_ffq_protocol"] < ALPHA) & (res["n"] >= MIN_N)]
            lab = emb[clusterings[k]].astype(str)
            ax.scatter(emb["tumap1"], emb["tumap2"], s=1.0, c="#d9d9d9", linewidths=0, rasterized=True)
            lines = []
            for r_ in surv.sort_values("odds_ratio", ascending=False).itertuples():
                m = (lab == str(r_.cluster)).to_numpy(); colr = "#b2182b" if r_.odds_ratio > 1 else "#2166ac"
                ax.scatter(emb.loc[m, "tumap1"], emb.loc[m, "tumap2"], s=1.2, c=colr, linewidths=0, rasterized=True)
                ax.text(emb.loc[m, "tumap1"].median(), emb.loc[m, "tumap2"].median(), str(r_.cluster), fontsize=7, fontweight="bold", ha="center", va="center",
                        bbox=dict(boxstyle="round,pad=0.15", fc="white", ec=colr, lw=0.6, alpha=0.9))
                lines.append(f"{r_.cluster}: n = {int(m.sum()):,}; Q4 {100 * r_.q4_share:.1f}% / Q1 {100 * r_.q1_share:.1f}%; OR {r_.odds_ratio:.2f}, q = {r_.q_bh:.1e}")
            ax.text(0.01, 0.01, "\n".join(lines) if lines else "no cluster survives", transform=ax.transAxes, fontsize=6, va="bottom", ha="left")
            x0, x1 = emb["tumap1"].quantile([0.001, 0.999]); y0, y1 = emb["tumap2"].quantile([0.001, 0.999])
            ax.set_xlim(x0 - 0.05 * (x1 - x0), x1 + 0.05 * (x1 - x0)); ax.set_ylim(y0 - 0.25 * (y1 - y0), y1 + 0.08 * (y1 - y0))
            ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel("t-UMAP 1"); ax.set_ylabel("t-UMAP 2")
            ax.set_title(f"{pretty(k)}: {len(surv)} of {len(res)} clusters survive", loc="left")
            for sp in ax.spines.values():
                sp.set_visible(True); sp.set_linewidth(0.5)
        fig, axes = plt.subplots(1, len(keys), figsize=(3.5 * len(keys), 3.6), constrained_layout=True)
        for ax, k in zip(np.atleast_1d(axes), keys):
            map_panel(ax, k)
        fig.suptitle(f"{clabel}: enzyme microbiotypes enriched (red) or depleted (blue) for Q4 vs Q1 (q_BH < {ALPHA}, CMH-on-protocol p < {ALPHA}) on the step-26 t-UMAP; whole clusters coloured, "
                     f"n = {len(emb):,} samples on the map", fontsize=7, x=0.01, ha="left")
        save_figure(fig, os.path.join(OUT_DIR, f"tumap_enriched_clusters_{cname}")); plt.close(fig)
        for k in keys:
            fig, ax = panel_figure((4.6, 4.4)); map_panel(ax, k)
            ax.set_title(f"{clabel} Q4 vs Q1, {pretty(k)}: enzyme microbiotypes enriched (red) / depleted (blue), q_BH < {ALPHA} and CMH-on-protocol p < {ALPHA}; n = {len(emb):,} on the step-26 t-UMAP", loc="left")
            save_panel(fig, OUT_DIR, f"tumap_enriched_clusters_{cname}", k)

    # 5. core matrix at every K, UPF % energy (forest Q4 vs Q1 + composition)
    cname, clabel = "upf_energy", CONTRASTS["upf_energy"][1]
    keys = [f"core_K{k}" for k in ks if ((per["clustering"] == f"core_K{k}") & (per["contrast"] == cname)).any()]
    gl = glob[glob["contrast"] == cname].set_index("clustering")
    heights = [max(1.6, 0.28 * ((per["clustering"] == k) & (per["contrast"] == cname)).sum() + 0.9) for k in keys]
    fig = plt.figure(figsize=(12.0, sum(heights)), constrained_layout=True)
    gs = fig.add_gridspec(len(keys), 2, height_ratios=heights, width_ratios=[1.6, 1])
    for i, k in enumerate(keys):
        res = per[(per["clustering"] == k) & (per["contrast"] == cname)]; tr = trend[(trend["clustering"] == k) & (trend["contrast"] == cname)]
        axf = fig.add_subplot(gs[i, 0]); axc = fig.add_subplot(gs[i, 1])
        s29.forest(axf, res, gl.loc[k, "q4q1_baseline_q4_share"], title_for(k, cname, gl.loc[k]))
        g4 = {c.replace("four_", ""): v for c, v in gl.loc[k].items() if c.startswith("four_")}
        s292.composition_panel(axc, tr, g4, f"four-quartile chi-square p = {g4['p']:.2g}, V = {g4['cramers_v']:.3f}", show_legend=(i == 0))
    fig.suptitle(f"{clabel}: mucin core enzyme microbiotypes at every K = {ks[0]}..{ks[-1]} - Q4 vs Q1 forest (left; n = {int(gl.loc[keys[0], 'q4q1_n']):,} Q1+Q4 respondents) and Q1-Q4 composition "
                 f"(right; n = {int(gl.loc[keys[0], 'four_n']):,}). Red / blue = q_BH < {ALPHA} and CMH-on-protocol p < {ALPHA}; dagger = trend q_BH < {ALPHA}. {SCOREABLE_NOTE}", fontsize=7, x=0.01, ha="left")
    save_figure(fig, os.path.join(OUT_DIR, "forest_composition_upf_energy_coreAllK")); plt.close(fig)
    for k in keys:
        res = per[(per["clustering"] == k) & (per["contrast"] == cname)]; tr = trend[(trend["clustering"] == k) & (trend["contrast"] == cname)]
        fig, ax = panel_figure((7.4, max(2.4, 0.3 * len(res) + 1.4)))
        s29.forest(ax, res, gl.loc[k, "q4q1_baseline_q4_share"], f"{clabel} Q4 vs Q1, {title_for(k, cname, gl.loc[k])}; dashed = baseline Q4 share; red / blue = q_BH < {ALPHA} and CMH p < {ALPHA}")
        save_panel(fig, OUT_DIR, "forest_composition_upf_energy_coreAllK", f"{k}_forest")
        g4 = {c.replace("four_", ""): v for c, v in gl.loc[k].items() if c.startswith("four_")}
        fig, ax = panel_figure((4.6, 3.4))
        s292.composition_panel(ax, tr, g4, f"{clabel} quartile composition, {pretty(k)} (n = {int(g4['n']):,}; chi-square p = {g4['p']:.2g}, V = {g4['cramers_v']:.3f}); dashed = all respondents; dagger = trend q_BH < {ALPHA}")
        save_panel(fig, OUT_DIR, "forest_composition_upf_energy_coreAllK", f"{k}_composition")

    # 6. score vs exposure scatter with within-protocol fits
    def scatter_panel(ax, s, col, cname):
        d = df[[s, col, "ffq_protocol"]].dropna()
        d = d[d["ffq_protocol"].isin(PROTOCOL_COLOURS)]
        for p, c in PROTOCOL_COLOURS.items():
            dp = d[d["ffq_protocol"] == p]
            if len(dp) < 10:
                continue
            ax.scatter(dp[col], dp[s], s=3, c=c, alpha=0.35, linewidths=0, rasterized=True, label=f"{p} (n = {len(dp):,})")
            b = np.polyfit(dp[col], dp[s], 1); xs = np.linspace(dp[col].min(), dp[col].max(), 50); ax.plot(xs, np.polyval(b, xs), color=c, lw=1.2)
        r = svd[(svd["score"] == s) & (svd["contrast"] == cname) & (svd["scope"] == "pooled")].iloc[0]
        ax.set_xlabel(CONTRASTS[cname][1]); ax.set_ylabel("ppm of total EC copies")
        within = "; ".join(f"{p} {svd[(svd['score'] == s) & (svd['contrast'] == cname) & (svd['scope'] == p)].iloc[0]['spearman_rho']:+.2f}" for p in PROTOCOL_COLOURS)
        ax.set_title(f"{SCORES[s]}\npooled Spearman rho = {r['spearman_rho']:+.3f} (p = {r['spearman_p']:.2g}); within protocol: {within}\n"
                     f"adjusted OLS {r['slope_per_10']:+.1f} ppm per 10 units ({r['slope_lo']:+.1f} to {r['slope_hi']:+.1f}), q = {r['slope_q_bh']:.2g}, n = {int(r['n']):,}", loc="left", fontsize=7)
        ax.legend(frameon=False, loc="upper right", markerscale=3)
    for cname in ("upf_energy", "hei"):
        col = CONTRASTS[cname][0]
        fig, axes = plt.subplots(2, 2, figsize=(11, 7), constrained_layout=True)
        for ax, s in zip(axes.ravel(), SCORES):
            scatter_panel(ax, s, col, cname)
        fig.suptitle(f"Enzyme scores against {CONTRASTS[cname][1]} (respondents; lines = within-protocol least-squares fits; statistics = pooled Spearman and OLS with protocol, year bin, bloom %, log10 depth "
                     f"and sample NSTI, HC3 SE; BH over the {len(SCORES)} x {len(CONTRASTS)} pooled tests). {SCOREABLE_NOTE}", fontsize=7, x=0.01, ha="left")
        save_figure(fig, os.path.join(OUT_DIR, f"score_vs_{cname}")); plt.close(fig)
        for s in SCORES:
            fig, ax = panel_figure((4.6, 3.6)); scatter_panel(ax, s, col, cname); save_panel(fig, OUT_DIR, f"score_vs_{cname}", s)

    # 7. per-EC forest (effect per 10 units, log2 ppm)
    def ec_forest(ax, cname):
        e = evd[(evd["contrast"] == cname) & (evd["scope"] == "pooled")].copy()
        e["label"] = e["ec"] + "  " + np.where(e["gene"].fillna("") != "", e["gene"].fillna(""), e["name"].str.slice(0, 30)) + np.where(e["tier"] == "core", " [mucin core]", " [LPS]")
        y = np.arange(len(e))[::-1]
        for yi, r in zip(y, e.itertuples()):
            col = "#b2182b" if r.tier == "core" else "#4477AA"
            ax.plot([r.slope_lo, r.slope_hi], [yi, yi], color=col, lw=1.2)
            ax.plot(r.slope_per_10, yi, "o", color=col, ms=4.5, markerfacecolor=col if r.slope_q_bh < ALPHA else "white", markeredgewidth=1.0)
            ax.text(1.02, yi, f"{r.slope_per_10:+.3f} ({r.slope_lo:+.3f} to {r.slope_hi:+.3f}) q = {r.slope_q_bh:.2g}; rho = {r.spearman_rho:+.2f}", transform=ax.get_yaxis_transform(), va="center", fontsize=6)
        ax.axvline(0, color="k", ls="--", lw=0.8)
        ax.set_yticks(y); ax.set_yticklabels(e["label"], fontsize=6.5)
        ax.set_xlabel(f"change in log2(ppm + 1) per 10 units of {CONTRASTS[cname][1]} (adjusted OLS, HC3 95 % CI); filled = q_BH < {ALPHA}")
        ax.set_title(f"{CONTRASTS[cname][1]}: per-EC effects (n = {int(e['n'].iloc[0]):,} respondents)", loc="left")
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.4), constrained_layout=True)
    ec_forest(axes[0], "upf_energy"); ec_forest(axes[1], "hei")
    fig.suptitle(f"Scoreable core mucin ECs (red) and Lpx ECs (blue) against UPF % energy and HEI-2010: adjusted OLS of log2(ppm + 1) with protocol, year bin, bloom %, log10 depth and sample NSTI; "
                 f"BH across the ECs of each exposure. {SCOREABLE_NOTE}", fontsize=7, x=0.01, ha="left")
    save_figure(fig, os.path.join(OUT_DIR, "ec_forest")); plt.close(fig)
    for cname in ("upf_energy", "hei"):
        fig, ax = panel_figure((7.4, 4.2)); ec_forest(ax, cname); save_panel(fig, OUT_DIR, "ec_forest", cname)
    write_panels_readme(OUT_DIR, STEP)
    if figures_only:
        print(f"figures redrawn; panels {panel_count(OUT_DIR)}"); cmd_log.close(); return

    # --- codebook (enrichment_per_cluster) -------------------------------------------------------------------------------------
    cb = per.copy()
    for ccol in cb.columns:
        cb[ccol] = cb[ccol].map(lambda x: "" if (x is None or (isinstance(x, float) and np.isnan(x))) else (f"{x:.4g}" if isinstance(x, float) else str(x)))
    n_pop, n_empty = write_variable_codebook(cb, os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
                                             title=f"AGP-enzyme-analysis step 7 - per-cluster enrichment table (enrichment_per_cluster.csv; one row per clustering x contrast x cluster), cohort {COHORT}")

    # --- report -----------------------------------------------------------------------------------------------------------------
    n_resp = {c: int(df[f"q_{c}"].isin(QS).sum()) for c in CONTRASTS}
    lines = [f"# Step 7 - UPF association of the enzyme microbiotypes and enzyme scores (cohort {COHORT})", "",
             f"Samples: {len(df):,}; respondents with all four within-protocol quartiles: " + ", ".join(f"{CONTRASTS[c][1]} {n:,}" for c, n in n_resp.items()) + ". "
             f"Clusterings: core K = {ks[0]}..{ks[-1]}; K* clusterings " + ", ".join(k + " (" + "+".join(kstar_cols[k][1]) + ")" for k in panel_keys) + f". {SCOREABLE_NOTE}",
             "Step-29 machinery (imported): Fisher OR with Woolf CI, Wilson CI, BH across the clusters of a clustering, CMH on protocol / year bin with Breslow-Day; survival = q_BH < "
             f"{ALPHA} and CMH-on-protocol p < {ALPHA}. Step-29.2 machinery: Cochran-Armitage trend over Q1-Q4, logistic odds per quartile step, Q4-vs-rest / Q1-vs-rest OR (BH each). Clusters with n < {MIN_N} are uninformative.", ""]
    for cname, (col, clabel) in CONTRASTS.items():
        g = glob[glob["contrast"] == cname]
        lines += [f"## {clabel}: global tests", "", "| clustering | K* of | n Q1+Q4 | chi2 Q4 vs Q1 | p | V | n Q1-Q4 | chi2 four quartiles | df | p | V | clusters | n >= 30 | BH < 0.05 | + CMH protocol | trend q < 0.05 |",
                  "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for r in g.itertuples():
            lines.append(f"| {r.clustering} | {r.k_star_criteria} | {int(r.q4q1_n):,} | {r.q4q1_chi2:.1f} | {r.q4q1_p:.2g} | {r.q4q1_cramers_v:.3f} | {int(r.four_n):,} | {r.four_chi2:.1f} | {int(r.four_df)} | {r.four_p:.2g} | "
                         f"{r.four_cramers_v:.3f} | {r.n_clusters} | {r.n_informative} | {r.n_bh_significant} | {r.n_surviving_protocol_cmh} | {r.n_trend_q_significant} |")
        lines.append("")
    surv = per[(per["q_bh"] < ALPHA) & (per["cmh_p_ffq_protocol"] < ALPHA) & (per["n"] >= MIN_N)]
    lines += ["## Clusters surviving BH and protocol-stratified CMH (Q4 vs Q1, n >= 30)", "", "| contrast | clustering | cluster | n | Q4 share (95% CI) | Q1 share | OR (95% CI) | Fisher p | q_BH | CMH OR protocol (p) | Breslow-Day p | CMH OR year (p) |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    lines += [f"| {r.contrast} | {r.clustering} | {r.cluster} | {int(r.n)} | {100 * r.q4_share:.1f}% ({100 * r.q4_share_lo:.1f}-{100 * r.q4_share_hi:.1f}) | {100 * r.q1_share:.1f}% | {r.odds_ratio:.2f} ({r.or_lo:.2f}-{r.or_hi:.2f}) | "
              f"{r.fisher_p:.2g} | {r.q_bh:.2g} | {r.cmh_or_ffq_protocol:.2f} ({r.cmh_p_ffq_protocol:.2g}) | {r.breslow_day_p_ffq_protocol:.2g} | {r.cmh_or_year_bin:.2f} ({r.cmh_p_year_bin:.2g}) |" for r in surv.itertuples()] or ["(none)"]
    tsig = trend[(trend["trend_q_bh"] < ALPHA) & trend["informative"]]
    lines += ["", "## Clusters with a significant Cochran-Armitage trend across Q1-Q4 (q_BH < 0.05, n >= 30)", "",
              "| contrast | clustering | cluster | n | % Q1 / Q2 / Q3 / Q4 | trend z | trend p | q_BH | odds per quartile step (95% CI) | Q4-vs-rest OR (q) | Q1-vs-rest OR (q) |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    lines += [f"| {r.contrast} | {r.clustering} | {r.cluster} | {int(r.n)} | {r.pct_Q1:.0f} / {r.pct_Q2:.0f} / {r.pct_Q3:.0f} / {r.pct_Q4:.0f} | {r.trend_z:+.2f} | {r.trend_p:.2g} | {r.trend_q_bh:.2g} | "
              f"{r.slope_or_per_quartile:.2f} ({r.slope_or_lo:.2f}-{r.slope_or_hi:.2f}) | {r.q4rest_or:.2f} ({r.q4rest_q_bh:.2g}) | {r.q1rest_or:.2f} ({r.q1rest_q_bh:.2g}) |" for r in tsig.itertuples()] or ["(none)"]
    lines += ["", "## K* clusterings, UPF % energy: every cluster", "", "| clustering | cluster | n (Q1-Q4) | % Q1 / Q2 / Q3 / Q4 | Q4 vs Q1 OR (95% CI) | q_BH | CMH p protocol | trend z | trend q | Q4-vs-rest OR | Q1-vs-rest OR |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for k in panel_keys:
        pe = per[(per["clustering"] == k) & (per["contrast"] == "upf_energy")].set_index("cluster"); tr = trend[(trend["clustering"] == k) & (trend["contrast"] == "upf_energy")]
        for r in tr.itertuples():
            p_ = pe.loc[r.cluster] if r.cluster in pe.index else None
            lines.append(f"| {k} | {r.cluster} | {int(r.n)} | {r.pct_Q1:.0f} / {r.pct_Q2:.0f} / {r.pct_Q3:.0f} / {r.pct_Q4:.0f} | " +
                         (f"{p_['odds_ratio']:.2f} ({p_['or_lo']:.2f}-{p_['or_hi']:.2f}) | {p_['q_bh']:.2g} | {p_['cmh_p_ffq_protocol']:.2g}" if p_ is not None else " | | ") +
                         f" | {r.trend_z:+.2f} | {r.trend_q_bh:.2g} | {r.q4rest_or:.2f} | {r.q1rest_or:.2f} |")
    lines += ["", "## Scores vs diet (pooled: OLS with protocol, year bin, bloom %, log10 depth, sample NSTI; HC3; BH over the pooled tests)", "",
              "| score | exposure | n | Spearman rho (p) | adjusted slope per 10 units (95% CI) | p | q_BH | std beta | unadjusted slope per 10 |", "|---|---|---|---|---|---|---|---|---|"]
    for r in svd[svd["scope"] == "pooled"].itertuples():
        lines.append(f"| {r.score} | {r.exposure} | {int(r.n):,} | {r.spearman_rho:+.3f} ({r.spearman_p:.2g}) | {r.slope_per_10:+.1f} ({r.slope_lo:+.1f} to {r.slope_hi:+.1f}) | {r.slope_p:.2g} | {r.slope_q_bh:.2g} | {r.std_beta:+.3f} | {r.unadjusted_slope_per_10:+.1f} |")
    lines += ["", "### Within protocol (Spearman rho; adjusted slope per 10 units, q_BH within scope)", "", "| score | exposure | V4 | V5 | mexico-V5 |", "|---|---|---|---|---|"]
    for s in SCORES:
        for cname, (col, _) in CONTRASTS.items():
            cells = []
            for p in ("V4", "V5", "mexico-V5"):
                r = svd[(svd["score"] == s) & (svd["contrast"] == cname) & (svd["scope"] == p)].iloc[0]
                cells.append(f"rho {r['spearman_rho']:+.3f}; {r['slope_per_10']:+.1f} (q = {r['slope_q_bh']:.2g}; n = {int(r['n']):,})" if pd.notna(r.get("slope_per_10", np.nan)) else f"n = {int(r['n'])}")
            lines.append(f"| {s} | {col} | " + " | ".join(cells) + " |")
    lines += ["", "## Per-EC effects (pooled adjusted OLS of log2(ppm + 1); BH across the ECs of each exposure)", "", "| EC | tier | gene / name | exposure | n | Spearman rho | slope per 10 (95% CI) | q_BH |", "|---|---|---|---|---|---|---|---|"]
    for r in evd[evd["contrast"].isin(["upf_energy", "hei"])].itertuples():
        lines.append(f"| {r.ec} | {r.tier} | {r.gene or r.name} | {r.exposure} | {int(r.n):,} | {r.spearman_rho:+.3f} | {r.slope_per_10:+.3f} ({r.slope_lo:+.3f} to {r.slope_hi:+.3f}) | {r.slope_q_bh:.2g} |")
    lines += ["", f"Codebook: {n_pop} populated variables, {n_empty} empty.", "", "## Outputs", ""] + \
             [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in ["enrichment_per_cluster.csv", "trend_per_cluster.csv", "global_tests.csv", "score_vs_diet.csv", "ec_vs_diet.csv"] +
              [f"{fx}_{c}.png" for c in CONTRASTS for fx in ("forest_q4_vs_q1", "forest_two_tails", "composition", "tumap_enriched_clusters")] +
              ["forest_composition_upf_energy_coreAllK.png", "score_vs_upf_energy.png", "score_vs_hei.png", "ec_forest.png", "panels/", "variable_codebook.md", "commands.sh"]]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")

    # --- notes for the docs --------------------------------------------------------------------------------------------------------
    core_key = [k for k in panel_keys if k.startswith("core")]
    gk = glob[(glob["contrast"] == "upf_energy")].set_index("clustering")
    pooled = svd[(svd["scope"] == "pooled") & (svd["contrast"] == "upf_energy")].set_index("score")
    pooled_h = svd[(svd["scope"] == "pooled") & (svd["contrast"] == "hei")].set_index("score")
    surv_e = surv[surv["contrast"] == "upf_energy"]; tsig_e = tsig[tsig["contrast"] == "upf_energy"]
    notes = [f"# notes_for_docs - {STEP} (cohort {COHORT})", "", "## README step row", "",
             f"| 7 | UPF association | `scp/{STEP}/main.py` (step 29 / 29.2 helpers imported) | step-6 enzyme microbiotypes (core K = {ks[0]}..{ks[-1]}, broad K*, LPS K*), step-4 scores and EC profiles, AGP step 26 coordinates | "
             f"`metadata/{STEP}/enrichment_per_cluster.csv` ({len(per)} rows), `trend_per_cluster.csv`, `global_tests.csv`, `score_vs_diet.csv`, `ec_vs_diet.csv`, {4 * len(CONTRASTS) + 4} figures + panels |", "",
             "## Decisions rows", "",
             "| step-29 / 29.2 functions imported from AGP-analysis rather than copied | identical statistics and figure conventions for the genus and the enzyme microbiotypes |",
             "| sample NSTI added to the step-31 covariate set of the continuous models | a score-UPF slope that tracks reference coverage is an artefact (PLAN.md section 3) |",
             "| per-EC outcome log2(ppm + 1) | ppm are right-skewed with zeros; the log2 scale gives slopes in fold-change units |",
             "| every composition figure shows Q1-Q4 with the cohort baseline dashed | PLAN.md section 5 (the user's request after steps 27 / 29) |",
             "| sensitivity branches not run | no PICRUSt2 run for noabx / noabx-all |", "",
             "## METHODS paragraph", "",
             f"UPF association. Each enzyme clustering (core matrix at K = {ks[0]}-{ks[-1]}, broad and LPS matrices at their K*) was tested with the step-29 and 29.2 procedures against the within-protocol quartiles of "
             f"UPF % energy, UPF % food weight (with and without beverages) and HEI-2010: per cluster, Q4 vs Q1 Fisher odds ratio with Woolf CI, Benjamini-Hochberg across the clusters of a clustering and Cochran-Mantel-Haenszel "
             f"tests stratified on FFQ protocol and on collection-year bin (Breslow-Day homogeneity); across all four quartiles, the Cochran-Armitage trend, the logistic odds per quartile step and the Q4-vs-rest and Q1-vs-rest "
             f"odds ratios; globally, chi-square and Cramer's V over Q1 + Q4 and over Q1-Q4. The four scores were related to the continuous exposures by Spearman correlation (pooled and within protocol) and by OLS with "
             f"FFQ protocol, collection-year bin, bloom %, log10 depth and sample NSTI as covariates (HC3 standard errors; effects per 10 % of energy or 10 HEI points; BH over the score x exposure tests), and the same model "
             f"was fitted per scoreable core and Lpx EC with log2(ppm + 1) as the outcome.", "",
             "## RESULTS paragraph", "",
             f"UPF % energy ({n_resp['upf_energy']:,} respondents): " + "; ".join(f"{k} four-quartile chi-square p = {gk.loc[k, 'four_p']:.2g} (V = {gk.loc[k, 'four_cramers_v']:.3f}), Q4 vs Q1 p = {gk.loc[k, 'q4q1_p']:.2g} (V = {gk.loc[k, 'q4q1_cramers_v']:.3f})" for k in panel_keys) + ". "
             + (f"Clusters surviving BH and CMH on protocol: " + "; ".join(f"{r.clustering} {r.cluster} (OR {r.odds_ratio:.2f}, {r.or_lo:.2f}-{r.or_hi:.2f}; q = {r.q_bh:.2g}; CMH p = {r.cmh_p_ffq_protocol:.2g})" for r in surv_e.itertuples()) + ". " if len(surv_e) else "No cluster survived BH and CMH on protocol for UPF % energy. ")
             + (f"Significant trends across Q1-Q4: " + "; ".join(f"{r.clustering} {r.cluster} (z = {r.trend_z:+.2f}, q = {r.trend_q_bh:.2g}, {r.pct_Q1:.0f} / {r.pct_Q2:.0f} / {r.pct_Q3:.0f} / {r.pct_Q4:.0f} %)" for r in tsig_e.itertuples()) + ". " if len(tsig_e) else "No cluster showed a Cochran-Armitage trend with q < 0.05 for UPF % energy. ")
             + "Continuous (pooled, adjusted): " + "; ".join(f"{s} rho = {pooled.loc[s, 'spearman_rho']:+.3f}, {pooled.loc[s, 'slope_per_10']:+.1f} ppm per 10 % energy (95% CI {pooled.loc[s, 'slope_lo']:+.1f} to {pooled.loc[s, 'slope_hi']:+.1f}, q = {pooled.loc[s, 'slope_q_bh']:.2g})" for s in SCORES) + ". "
             + "Within protocol the UPF % energy Spearman correlations were near zero (V4 / V5 / mexico-V5: " + "; ".join(f"{s} " + " / ".join(f"{svd[(svd['score'] == s) & (svd['contrast'] == 'upf_energy') & (svd['scope'] == p)].iloc[0]['spearman_rho']:+.2f}" for p in PROTOCOL_COLOURS) for s in SCORES) + "), so the pooled correlations reflect the protocol difference in both scores and UPF share rather than a within-instrument gradient. "
             + "HEI-2010: " + "; ".join(f"{s} rho = {pooled_h.loc[s, 'spearman_rho']:+.3f}, {pooled_h.loc[s, 'slope_per_10']:+.1f} ppm per 10 points (q = {pooled_h.loc[s, 'slope_q_bh']:.2g})" for s in SCORES) + ".", "",
             "## Not run", "", "Sensitivity branches noabx / noabx-all (no PICRUSt2 run; rerun with AGP_COHORT=<branch> once steps 2-6 exist there)."]
    with open(os.path.join(OUT_DIR, "notes_for_docs.md"), "w") as fh:
        fh.write("\n".join(notes) + "\n")
    log_cmd(cmd_log, f"# finished in {time.time() - t0:.0f} s; panels {panel_count(OUT_DIR)}")
    cmd_log.close()
    print(f"surviving={len(surv)} trend_sig={len(tsig)} " + "; ".join(f"{s}: rho={pooled.loc[s, 'spearman_rho']:+.3f} slope10={pooled.loc[s, 'slope_per_10']:+.1f} q={pooled.loc[s, 'slope_q_bh']:.2g}" for s in SCORES) + f" -> {OUT_DIR}/report.md")


if __name__ == "__main__":
    main()
