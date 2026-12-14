#!/usr/bin/env python3
"""
Step 29.2: the middle quartiles. Step 29 tested each cluster on the diet extremes only (Q4 vs Q1, Q2 and Q3 held out).
This step asks whether cluster membership changes MONOTONICALLY across the four within-protocol quartiles, and whether
the extreme result is carried by one tail (Q4 only, Q1 only) or both.

Inputs exactly as step 29 (its helpers are imported from ../2026-12-13-29-cluster-upf-enrichment/main.py and its quartile
cut copied verbatim, so the quartiles, clusterings and respondent sets are identical):
    step 25   agp_metadata_cohort_microbiotype_final.tsv.gz  (HEI / UPF columns of the step named by AGP_HEI_STEP when step 25 ran)
              resolve/assignments_all_K.csv                  (DMM K = 1..10; K = 1 not tested)
    step 26   mcculloch/tumap_coordinates_clusters.csv       (Phenograph labels)
    step 29   enrichment_per_cluster.csv                     (the Q4-vs-Q1 odds ratio and q_BH, copied for reference and checked)
Contrasts   UPF % energy, UPF % food weight, UPF % food weight without beverages, HEI-2010 total; quartiles within FFQ
            protocol (V4 / V5 / mexico-V5) among the cohort's respondents, Q1 < Q2 < Q3 < Q4 scored 1-4.
Tests, per clustering x contrast x cluster (in cluster vs all others)
    (a) trend      Cochran-Armitage trend test of membership across the ordered quartiles (scores 1-4, all respondents;
                   permutation variance, two-sided z); slope = change in membership odds per quartile step from a logistic fit
                   of membership on the score (odds ratio per step with Wald 95% CI).
    (b) Q4 vs rest 2 x 2 (in cluster / other) x (Q4 / Q1-Q3): odds ratio with Woolf CI (0.5 added to every cell if one is zero),
                   Fisher exact p; Cochran-Mantel-Haenszel OR and p stratified on FFQ protocol with Breslow-Day p (step-29 cmh()).
    (c) Q1 vs rest likewise, (Q1 / Q2-Q4); OR > 1 = the cluster holds more Q1 respondents than the others.
    (d) composition % Q1 / Q2 / Q3 / Q4 of the cluster's respondents (sums to 100), and the step-29 Q4-vs-Q1 OR and q_BH.
    Benjamini-Hochberg across the clusters of a clustering, separately for the trend, Q4-vs-rest and Q1-vs-rest p values.
    global     chi-square of cluster x quartile with all four quartiles, Cramer's V = sqrt(chi2 / (n * min(r - 1, 3))).
The global Kruskal-Wallis of the continuous diet variable across clusters is in step 27 and is not repeated here.
Clusters with fewer than MIN_N respondents (step-29 constant, 30) are tested but marked uninformative.

Outputs  ../../metadata/<step>/trend_per_cluster.csv       every clustering x contrast x cluster, all statistics
         ../../metadata/<step>/global_tests.csv            chi-square / V of cluster x quartile (4 columns), counts of significant clusters
         ../../metadata/<step>/concordance.csv             per informative cluster: significant in trend / in step-29 extremes / both, direction agreement
         ../../metadata/<step>/composition_<contrast>.png  stacked % Q1..Q4 per cluster, one panel per clustering (K = 2..10, Phenograph)
         ../../metadata/<step>/panels/composition_<contrast>__<clustering>.png   the same, one file per clustering
         ../../metadata/<step>/forest_q4_q1_rest_<contrast>_<clustering>.png     Q4-vs-rest and Q1-vs-rest OR per cluster, K = 2, 4, 10, Phenograph
         ../../metadata/<step>/report.md, variable_codebook.md, commands.sh
Run      cd AGP-analysis/scp/2026-12-14-29.2-cluster-upf-trend && MPLBACKEND=Agg <qiime2 env>/bin/python main.py
         (branches: cd sensitivity/<b>/scp/<step> && source ../../env.sh && ... ; the cohort comes from the step-25 table in ../../metadata)
         main.py --figures-only   redraw every figure from the saved tables (statistics and report untouched)
"""

import importlib.util
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import chi2_contingency, fisher_exact, norm

sys.path.insert(0, "../lib")
from figio import save_figure, panel_figure, save_panel, write_panels_readme  # noqa: E402

# ---- step 29: helpers (odds_ratio_ci, cmh, bh, year_bin), constants (CONTRASTS, MIN_N, ALPHA, inputs) are imported, not re-implemented
STEP29 = "2026-12-13-29-cluster-upf-enrichment"
_spec = importlib.util.spec_from_file_location("step29", os.path.join("..", STEP29, "main.py"))
s29 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(s29)

STEP = os.path.basename(os.getcwd())
META, ASSIGN, COORDS = s29.META, s29.ASSIGN, s29.COORDS
STEP29_PER = f"../../metadata/{STEP29}/enrichment_per_cluster.csv"
OUT_DIR = f"../../metadata/{STEP}"
CONTRASTS, MIN_N, ALPHA = s29.CONTRASTS, s29.MIN_N, s29.ALPHA
QS = ["Q1", "Q2", "Q3", "Q4"]
FOREST_PANELS = ["dmm_K2", "dmm_K4", "dmm_K10", "phenograph"]
# ordinal single-hue ramp for Q1..Q4 (ordinal rank -> single-hue ramp); two CVD-safe hues for the two tails
Q_COLOURS = ["#deebf7", "#9ecae1", "#4292c6", "#08519c"]
COL_Q4, COL_Q1 = "#d95f02", "#7570b3"


def cochran_armitage(n_by_q, r_by_q, scores=(1, 2, 3, 4)):
    """Trend test of a binary outcome across ordered groups: n_by_q = group sizes, r_by_q = successes per group.

    T = sum s_i (r_i - n_i R / N); Var(T) under the permutation (hypergeometric) null
      = R (N - R) / (N (N - 1)) * (sum n_i s_i^2 - (sum n_i s_i)^2 / N).  Returns (z, two-sided p, T).
    """
    n = np.asarray(n_by_q, float); r = np.asarray(r_by_q, float); s = np.asarray(scores, float)
    N, R = n.sum(), r.sum()
    if N < 2 or R == 0 or R == N:
        return np.nan, np.nan, np.nan
    T = float(np.sum(s * (r - n * R / N)))
    var = R * (N - R) / (N * (N - 1)) * (np.sum(n * s * s) - np.sum(n * s) ** 2 / N)
    if var <= 0:
        return np.nan, np.nan, T
    z = T / np.sqrt(var)
    return z, 2 * norm.sf(abs(z)), T


def logistic_slope(n_by_q, r_by_q, scores=(1, 2, 3, 4), max_iter=100):
    """Logistic regression of membership on the quartile score, from the 4 aggregated cells (Newton-Raphson).

    Returns (odds ratio per quartile step, Wald 95% lo, hi, converged flag).
    """
    n = np.asarray(n_by_q, float); r = np.asarray(r_by_q, float); x = np.asarray(scores, float)
    keep = n > 0
    n, r, x = n[keep], r[keep], x[keep]
    if len(n) < 2 or r.sum() == 0 or r.sum() == n.sum():
        return np.nan, np.nan, np.nan, False
    X = np.column_stack([np.ones_like(x), x])
    beta = np.zeros(2)
    for _ in range(max_iter):
        eta = X @ beta; p = 1 / (1 + np.exp(-eta))
        w = n * p * (1 - p)
        if np.any(w <= 0):
            break
        grad = X.T @ (r - n * p)
        hess = (X * w[:, None]).T @ X
        try:
            step = np.linalg.solve(hess, grad)
        except np.linalg.LinAlgError:
            return np.nan, np.nan, np.nan, False
        beta = beta + step
        if np.max(np.abs(step)) < 1e-10:
            eta = X @ beta; p = 1 / (1 + np.exp(-eta)); w = n * p * (1 - p)
            cov = np.linalg.inv((X * w[:, None]).T @ X)
            se = np.sqrt(cov[1, 1])
            return float(np.exp(beta[1])), float(np.exp(beta[1] - 1.959964 * se)), float(np.exp(beta[1] + 1.959964 * se)), True
    return np.nan, np.nan, np.nan, False


def two_by_two(inside, flag):
    """Cell counts (a, b, c, d) of the 2x2 table of two boolean Series: inside & flag, inside & ~flag, outside & flag, outside & ~flag."""
    a, b = int((inside & flag).sum()), int((inside & ~flag).sum())
    c, d = int((~inside & flag).sum()), int((~inside & ~flag).sum())
    return a, b, c, d


def per_cluster(df, label_col, qcol):
    """df = respondents of one contrast (all four quartiles) with a label in label_col. One row per cluster + the global test."""
    labels = df[label_col].astype(str)
    clusters = sorted(labels.unique(), key=lambda s: (len(s), s))
    q = df[qcol].astype(str)
    is_q4, is_q1 = (q == "Q4").to_numpy(), (q == "Q1").to_numpy()
    n_by_q = np.array([(q == k).sum() for k in QS], float)
    rows = []
    for cl in clusters:
        inside = (labels == cl).to_numpy()
        r_by_q = np.array([(inside & (q == k).to_numpy()).sum() for k in QS], float)
        n_cl = int(inside.sum())
        z, p_tr, T = cochran_armitage(n_by_q, r_by_q)
        slope, slo, shi, conv = logistic_slope(n_by_q, r_by_q)
        a4, b4, c4, d4 = two_by_two(inside, is_q4)
        or4, lo4, hi4 = s29.odds_ratio_ci(a4, b4, c4, d4)
        p4 = fisher_exact([[a4, b4], [c4, d4]])[1]
        a1, b1, c1, d1 = two_by_two(inside, is_q1)
        or1, lo1, hi1 = s29.odds_ratio_ci(a1, b1, c1, d1)
        p1 = fisher_exact([[a1, b1], [c1, d1]])[1]
        # CMH on protocol for Q4 vs rest and Q1 vs rest, step-29 cmh()
        tabs4, tabs1 = [], []
        for s in sorted(df["ffq_protocol"].unique()):
            m = (df["ffq_protocol"] == s).to_numpy()
            tabs4.append([[int((inside & is_q4 & m).sum()), int((inside & ~is_q4 & m).sum())],
                          [int((~inside & is_q4 & m).sum()), int((~inside & ~is_q4 & m).sum())]])
            tabs1.append([[int((inside & is_q1 & m).sum()), int((inside & ~is_q1 & m).sum())],
                          [int((~inside & is_q1 & m).sum()), int((~inside & ~is_q1 & m).sum())]])
        or4m, p4m, bd4, k4 = s29.cmh(tabs4)
        or1m, p1m, bd1, k1 = s29.cmh(tabs1)
        # step-29 Q4 vs Q1 recomputed on the same rows (checked against the saved step-29 table in main())
        ae, be = int((inside & is_q4).sum()), int((inside & is_q1).sum())
        ce, de = int((~inside & is_q4).sum()), int((~inside & is_q1).sum())
        or_ext, lo_ext, hi_ext = s29.odds_ratio_ci(ae, be, ce, de)
        row = {"cluster": cl, "n": n_cl, "informative": n_cl >= MIN_N,
               "n_Q1": int(r_by_q[0]), "n_Q2": int(r_by_q[1]), "n_Q3": int(r_by_q[2]), "n_Q4": int(r_by_q[3]),
               "pct_Q1": 100 * r_by_q[0] / n_cl if n_cl else np.nan, "pct_Q2": 100 * r_by_q[1] / n_cl if n_cl else np.nan,
               "pct_Q3": 100 * r_by_q[2] / n_cl if n_cl else np.nan, "pct_Q4": 100 * r_by_q[3] / n_cl if n_cl else np.nan,
               "trend_T": T, "trend_z": z, "trend_p": p_tr,
               "slope_or_per_quartile": slope, "slope_or_lo": slo, "slope_or_hi": shi, "slope_converged": conv,
               "q4rest_or": or4, "q4rest_or_lo": lo4, "q4rest_or_hi": hi4, "q4rest_fisher_p": p4,
               "q4rest_cmh_or_protocol": or4m, "q4rest_cmh_p_protocol": p4m, "q4rest_breslow_day_p": bd4, "q4rest_strata": k4,
               "q1rest_or": or1, "q1rest_or_lo": lo1, "q1rest_or_hi": hi1, "q1rest_fisher_p": p1,
               "q1rest_cmh_or_protocol": or1m, "q1rest_cmh_p_protocol": p1m, "q1rest_breslow_day_p": bd1, "q1rest_strata": k1,
               "ext_or_recomputed": or_ext, "ext_or_lo_recomputed": lo_ext, "ext_or_hi_recomputed": hi_ext}
        rows.append(row)
    res = pd.DataFrame(rows)
    if len(res):
        res["trend_q_bh"] = s29.bh(res["trend_p"].fillna(1.0))
        res["q4rest_q_bh"] = s29.bh(res["q4rest_fisher_p"])
        res["q1rest_q_bh"] = s29.bh(res["q1rest_fisher_p"])
    ct = pd.crosstab(labels, q).reindex(columns=QS, fill_value=0)
    if ct.shape[0] > 1:
        chi, pg, dof, _ = chi2_contingency(ct.values)
        v = np.sqrt(chi / (ct.values.sum() * min(ct.shape[0] - 1, ct.shape[1] - 1)))
    else:
        chi, pg, dof, v = np.nan, np.nan, np.nan, np.nan
    glob = {"chi2": chi, "df": dof, "p": pg, "cramers_v": v, "n": int(ct.values.sum()),
            **{f"n_{k}": int(n_by_q[i]) for i, k in enumerate(QS)},
            **{f"baseline_pct_{k}": 100 * n_by_q[i] / n_by_q.sum() for i, k in enumerate(QS)}}
    return res, glob


def pretty(p):
    """Display name of a clustering key: 'dmm_K4' -> 'DMM K4', 'phenograph' -> 'Phenograph'."""
    return p.replace("dmm_", "DMM ").replace("phenograph", "Phenograph")


def composition_panel(ax, res, glob, title, show_legend=True, label_size=7):
    """Stacked % Q1..Q4 per cluster (x), with the all-respondent composition as dashed cumulative lines (~25/50/75)."""
    x = np.arange(len(res))
    bottom = np.zeros(len(res))
    for i, k in enumerate(QS):
        vals = res[f"pct_{k}"].to_numpy()
        ax.bar(x, vals, bottom=bottom, color=Q_COLOURS[i], edgecolor="white", linewidth=0.5, width=0.75, label=k if show_legend else None)
        bottom += vals
    cum = 0.0
    for k in QS[:-1]:
        cum += glob[f"baseline_pct_{k}"]
        ax.axhline(cum, color="k", ls="--", lw=0.7)
    for xi, r in zip(x, res.itertuples()):
        mark = "" if r.informative else " *"
        sig = "\u2020 " if (r.trend_q_bh < ALPHA and r.informative) else ""
        ax.text(xi, 101, f"n={r.n}{mark}\n{sig}z={r.trend_z:+.1f}" if np.isfinite(r.trend_z) else f"n={r.n}{mark}",
                ha="center", va="bottom", fontsize=label_size - 1)
    ax.set_xticks(x); ax.set_xticklabels(res["cluster"].astype(str), fontsize=label_size)
    ax.set_ylim(0, 120); ax.set_yticks([0, 25, 50, 75, 100]); ax.tick_params(axis="y", labelsize=label_size)
    ax.set_ylabel("% of the cluster's respondents", fontsize=label_size)
    ax.set_title(title, fontsize=label_size + 1, loc="left")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    if show_legend:
        h, l = ax.get_legend_handles_labels()
        ax.legend(h[::-1], l[::-1], title="quartile", fontsize=label_size - 1, title_fontsize=label_size - 1, frameon=False, loc="upper left", bbox_to_anchor=(1.0, 1.0))


def forest_two_tails(ax, res, title, label_size=7):
    """Q4-vs-rest (orange) and Q1-vs-rest (purple) odds ratios per cluster on a log axis, with Woolf CIs."""
    y = np.arange(len(res))[::-1].astype(float)
    off = 0.18
    for yi, r in zip(y, res.itertuples()):
        alpha = 1.0 if r.informative else 0.35
        for dy, orr, lo, hi, col, q in ((off, r.q4rest_or, r.q4rest_or_lo, r.q4rest_or_hi, COL_Q4, r.q4rest_q_bh),
                                        (-off, r.q1rest_or, r.q1rest_or_lo, r.q1rest_or_hi, COL_Q1, r.q1rest_q_bh)):
            ax.plot([lo, hi], [yi + dy, yi + dy], color=col, lw=1.2, alpha=alpha)
            ax.plot(orr, yi + dy, "o", color=col, ms=4.5, alpha=alpha, markerfacecolor=col if q < ALPHA else "white", markeredgewidth=1.0)
        txt = (f"n={r.n}  Q4 {r.pct_Q4:.0f}% / Q1 {r.pct_Q1:.0f}%  trend z={r.trend_z:+.2f} q={r.trend_q_bh:.2g}  "
               f"Q4-vs-rest OR {r.q4rest_or:.2f} q={r.q4rest_q_bh:.2g}  Q1-vs-rest OR {r.q1rest_or:.2f} q={r.q1rest_q_bh:.2g}")
        ax.text(1.02, yi, txt, transform=ax.get_yaxis_transform(), va="center", fontsize=label_size - 1,
                color="#444444" if r.informative else "#999999")
    ax.axvline(1, color="k", ls="--", lw=0.8)
    ax.set_xscale("log")
    ticks = [0.25, 0.5, 1, 2, 4]
    ax.set_xticks(ticks); ax.set_xticklabels([str(t) for t in ticks], fontsize=label_size)
    ax.set_xticks([], minor=True)
    lo_all = np.nanmin(np.concatenate([res["q4rest_or_lo"], res["q1rest_or_lo"]])); hi_all = np.nanmax(np.concatenate([res["q4rest_or_hi"], res["q1rest_or_hi"]]))
    ax.set_xlim(min(0.2, lo_all * 0.9), max(5, hi_all * 1.1))
    ax.set_yticks(y); ax.set_yticklabels(res["cluster"].astype(str), fontsize=label_size)
    ax.set_ylim(-0.6, len(res) - 0.4)
    ax.set_xlabel("odds ratio, cluster vs all other clusters (log scale); filled marker = q_BH < %.2f" % ALPHA, fontsize=label_size)
    ax.set_title(title, fontsize=label_size + 1, loc="left")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.plot([], [], "o", color=COL_Q4, label="Q4 vs Q1-Q3 (top tail)"); ax.plot([], [], "o", color=COL_Q1, label="Q1 vs Q2-Q4 (bottom tail)")
    ax.legend(frameon=False, fontsize=label_size - 1, loc="upper left", bbox_to_anchor=(0.0, -0.16), ncol=2)


def load_saved_tables():
    """Read trend_per_cluster.csv and global_tests.csv from OUT_DIR (clustering, contrast and cluster as str) and return (per, glob) for a --figures-only redraw."""
    per = pd.read_csv(os.path.join(OUT_DIR, "trend_per_cluster.csv"), dtype={"clustering": str, "contrast": str, "cluster": str})
    glob = pd.read_csv(os.path.join(OUT_DIR, "global_tests.csv"), dtype={"clustering": str, "contrast": str})
    return per, glob


def main():
    """Rebuild the step-29 cohort, within-protocol quartiles and clusterings, test cluster membership across all four quartiles (Cochran-Armitage trend, logistic
    slope, Q4-vs-rest and Q1-vs-rest OR with CMH on protocol) and compare with the saved step-29 Q4-vs-Q1 results. Writes trend_per_cluster.csv, global_tests.csv,
    concordance.csv, the composition and two-tail forest figures (+ panels/README), commands.sh, variable_codebook.md and report.md under OUT_DIR; --figures-only
    redraws from the saved tables.
    """
    figures_only = "--figures-only" in sys.argv[1:]
    for p in (META, ASSIGN, COORDS):
        if not os.path.exists(p):
            sys.exit(f"{p} not found - run steps 25 and 26 first")
    os.makedirs(OUT_DIR, exist_ok=True)
    cohort = os.environ.get("AGP_COHORT", "primary") or "primary"
    hei_step = os.environ.get("AGP_HEI_STEP", "(unset; step-25 table as built)")

    # ---- load exactly as step 29 (copied from step 29 main())
    meta = pd.read_csv(META, sep="\t", dtype=str, keep_default_na=False)
    asg = pd.read_csv(ASSIGN, dtype=str)
    co = pd.read_csv(COORDS, dtype=str)[["sample_name", "phenograph"]]
    df = meta.merge(asg, on="sample_name", how="inner").merge(co, on="sample_name", how="left")
    ks = sorted(int(c[1:]) for c in asg.columns if c.startswith("K") and c[1:].isdigit() and int(c[1:]) >= 2)   # K = 1 has nothing to test
    clusterings = {"phenograph": "phenograph"} | {f"dmm_K{k}": f"K{k}" for k in ks}
    df["year_bin"] = df["collection_year"].map(s29.year_bin)
    df["ffq_protocol"] = df["ffq_protocol"].replace("", "none")
    # quartiles within protocol for every contrast variable (copied verbatim from step 29 main())
    for name, (col, _) in CONTRASTS.items():
        v = pd.to_numeric(df[col], errors="coerce"); has = v.notna() & (df["ffq_protocol"] != "none")
        q = pd.Series("", index=df.index, dtype=object)
        for p in sorted(df.loc[has, "ffq_protocol"].unique()):
            m = has & (df["ffq_protocol"] == p)
            cuts = v[m].quantile([0.25, 0.5, 0.75]).values
            q[m] = pd.cut(v[m], bins=[-np.inf, *cuts, np.inf], labels=["Q1", "Q2", "Q3", "Q4"]).astype(str)
        df[f"q_{name}"] = q
    # ---- end of the copied block

    order = [f"dmm_K{k}" for k in ks] + ["phenograph"]
    commands = [f"# step {STEP} (AGP_COHORT={cohort}, AGP_HEI_STEP={hei_step}); run from scp/{STEP}: {sys.executable} main.py {' '.join(sys.argv[1:])}",
                f"# step-29 helpers imported from ../{STEP29}/main.py; inputs {META}, {ASSIGN}, {COORDS}, {STEP29_PER}"]

    if figures_only:
        per, glob = load_saved_tables()
        conc = None
        print(f"--figures-only: redrawing from {OUT_DIR} ({len(per)} per-cluster rows, {len(glob)} global rows)")
    else:
        s29per = pd.read_csv(STEP29_PER, dtype={"clustering": str, "contrast": str, "cluster": str}) if os.path.exists(STEP29_PER) else None
        per_rows, glob_rows = [], []
        for cname, (col, clabel) in CONTRASTS.items():
            resp = df[df[f"q_{cname}"].isin(QS)]
            for kname, lcol in clusterings.items():
                sub = resp[resp[lcol].fillna("") != ""]
                if len(sub) < 10:
                    continue
                res, glob = per_cluster(sub, lcol, f"q_{cname}")
                if len(res) < 2 or pd.isna(glob["chi2"]):
                    continue
                res.insert(0, "clustering", kname); res.insert(1, "contrast", cname)
                # step-29 reference values (Q4 vs Q1): copied from the saved table, checked against the recomputation
                if s29per is not None:
                    ref = s29per[(s29per["clustering"] == kname) & (s29per["contrast"] == cname)][["cluster", "odds_ratio", "or_lo", "or_hi", "fisher_p", "q_bh", "cmh_p_ffq_protocol"]]
                    ref = ref.rename(columns={"odds_ratio": "step29_or_q4_vs_q1", "or_lo": "step29_or_lo", "or_hi": "step29_or_hi", "fisher_p": "step29_fisher_p",
                                              "q_bh": "step29_q_bh", "cmh_p_ffq_protocol": "step29_cmh_p_protocol"})
                    res = res.merge(ref, on="cluster", how="left")
                    # a cluster with no Q1 and no Q4 respondent has no step-29 row (the contrast set is Q1+Q4); its recomputed OR is undefined
                    none_ext = (res["n_Q1"] + res["n_Q4"]) == 0
                    res.loc[none_ext, ["ext_or_recomputed", "ext_or_lo_recomputed", "ext_or_hi_recomputed"]] = np.nan
                    res["step29_or_matches"] = ((res["step29_or_q4_vs_q1"] - res["ext_or_recomputed"]).abs() < 1e-6) | (none_ext & res["step29_or_q4_vs_q1"].isna())
                else:
                    for c_ in ("step29_or_q4_vs_q1", "step29_or_lo", "step29_or_hi", "step29_fisher_p", "step29_q_bh", "step29_cmh_p_protocol"):
                        res[c_] = np.nan
                    res["step29_or_matches"] = False
                res["step29_survives"] = (res["step29_q_bh"] < ALPHA) & (res["step29_cmh_p_protocol"] < ALPHA)
                per_rows.append(res)
                inf = res["informative"]
                glob_rows.append({"clustering": kname, "contrast": cname, **glob, "n_clusters": len(res), "n_informative": int(inf.sum()),
                                  "n_trend_bh": int(((res["trend_q_bh"] < ALPHA) & inf).sum()),
                                  "n_q4rest_bh": int(((res["q4rest_q_bh"] < ALPHA) & inf).sum()),
                                  "n_q4rest_bh_cmh": int(((res["q4rest_q_bh"] < ALPHA) & (res["q4rest_cmh_p_protocol"] < ALPHA) & inf).sum()),
                                  "n_q1rest_bh": int(((res["q1rest_q_bh"] < ALPHA) & inf).sum()),
                                  "n_q1rest_bh_cmh": int(((res["q1rest_q_bh"] < ALPHA) & (res["q1rest_cmh_p_protocol"] < ALPHA) & inf).sum()),
                                  "n_step29_bh": int(((res["step29_q_bh"] < ALPHA) & inf).sum()),
                                  "n_both_trend_and_step29": int(((res["trend_q_bh"] < ALPHA) & (res["step29_q_bh"] < ALPHA) & inf).sum()),
                                  "n_trend_only": int(((res["trend_q_bh"] < ALPHA) & ~(res["step29_q_bh"] < ALPHA) & inf).sum()),
                                  "n_step29_only": int((~(res["trend_q_bh"] < ALPHA) & (res["step29_q_bh"] < ALPHA) & inf).sum()),
                                  "step29_or_all_match": bool(res["step29_or_matches"].all())})
        per = pd.concat(per_rows, ignore_index=True)
        glob = pd.DataFrame(glob_rows)
        per.to_csv(os.path.join(OUT_DIR, "trend_per_cluster.csv"), index=False)
        glob.to_csv(os.path.join(OUT_DIR, "global_tests.csv"), index=False)
        # concordance table (informative clusters)
        inf = per["informative"]
        conc = per.loc[inf, ["clustering", "contrast", "cluster", "n", "pct_Q1", "pct_Q2", "pct_Q3", "pct_Q4", "trend_z", "trend_p", "trend_q_bh",
                             "slope_or_per_quartile", "slope_or_lo", "slope_or_hi", "q4rest_or", "q4rest_q_bh", "q4rest_cmh_p_protocol",
                             "q1rest_or", "q1rest_q_bh", "q1rest_cmh_p_protocol", "step29_or_q4_vs_q1", "step29_q_bh", "step29_survives"]].copy()
        conc["sig_trend"] = conc["trend_q_bh"] < ALPHA
        conc["sig_step29"] = conc["step29_q_bh"] < ALPHA
        conc["category"] = np.select([conc["sig_trend"] & conc["sig_step29"], conc["sig_trend"] & ~conc["sig_step29"], ~conc["sig_trend"] & conc["sig_step29"]],
                                     ["both", "trend only", "extremes only"], default="neither")
        conc["direction_trend"] = np.where(conc["trend_z"] > 0, "membership rises with the quartile", "membership falls with the quartile")
        conc["direction_agrees"] = np.sign(conc["trend_z"]) == np.sign(np.log(conc["step29_or_q4_vs_q1"]))
        conc["tail"] = np.select([(conc["q4rest_q_bh"] < ALPHA) & (conc["q1rest_q_bh"] < ALPHA), conc["q4rest_q_bh"] < ALPHA, conc["q1rest_q_bh"] < ALPHA],
                                 ["both tails", "Q4 tail", "Q1 tail"], default="neither tail")
        conc.to_csv(os.path.join(OUT_DIR, "concordance.csv"), index=False)

    # ---- figures
    plt.rcParams.update({"font.size": 7})
    glob_i = glob.set_index(["clustering", "contrast"])
    for cname, (col, clabel) in CONTRASTS.items():
        present = [p for p in order if (p, cname) in glob_i.index]
        if not present:
            continue
        # stacked composition: one panel per clustering (combined) + one file per clustering (panels/)
        ncol = 2
        nrow = int(np.ceil(len(present) / ncol))
        widths = [max(2.6, 0.42 * int(glob_i.loc[(p, cname), "n_clusters"]) + 1.2) for p in present]
        fig, axes = plt.subplots(nrow, ncol, figsize=(2 * max(widths) + 1.4, 2.7 * nrow), constrained_layout=True)
        axes = np.atleast_1d(axes).ravel()
        for i, (ax, p) in enumerate(zip(axes, present)):
            res = per[(per["clustering"] == p) & (per["contrast"] == cname)]
            g = glob_i.loc[(p, cname)].to_dict()
            composition_panel(ax, res, g, f"{pretty(p)}: chi-square {g['chi2']:.1f} (df {int(g['df'])}), p = {g['p']:.2g}, V = {g['cramers_v']:.3f}", show_legend=(i == 0))
        for ax in axes[len(present):]:
            ax.axis("off")
        n_all = int(glob_i.loc[(present[0], cname), "n"])
        fig.suptitle(f"{clabel}: quartile composition of every cluster (n = {n_all:,} respondents with the score; quartiles within FFQ protocol; "
                     f"dashed = all-respondent composition)\n\u2020 trend q_BH < {ALPHA}; z = Cochran-Armitage trend statistic (+ = membership rises with the quartile); * n < {MIN_N}",
                     fontsize=8, x=0.01, ha="left")
        save_figure(fig, os.path.join(OUT_DIR, f"composition_{cname}"), dpi=200)
        plt.close(fig)
        for p in present:
            res = per[(per["clustering"] == p) & (per["contrast"] == cname)]
            g = glob_i.loc[(p, cname)].to_dict()
            fig, ax = panel_figure((max(3.8, 0.42 * len(res) + 2.2), 3.0))
            composition_panel(ax, res, g, f"{clabel}, {pretty(p)}: chi-square {g['chi2']:.1f} (df {int(g['df'])}), p = {g['p']:.2g}, V = {g['cramers_v']:.3f}\n"
                              f"n = {int(g['n']):,} respondents; dashed = all-respondent composition; \u2020 trend q_BH < {ALPHA}; * n < {MIN_N}")
            save_panel(fig, OUT_DIR, f"composition_{cname}", p)
        # forests of the two tails, K = 2, 4, 10 and Phenograph, one file each
        for p in FOREST_PANELS:
            if (p, cname) not in glob_i.index:
                continue
            res = per[(per["clustering"] == p) & (per["contrast"] == cname)]
            g = glob_i.loc[(p, cname)].to_dict()
            fig, ax = plt.subplots(figsize=(10.5, max(2.8, 0.36 * len(res) + 1.6)))
            fig.subplots_adjust(left=0.07, right=0.48, top=0.80, bottom=0.18)
            forest_two_tails(ax, res, f"{clabel}, {pretty(p)}: is the extreme-quartile shift carried by the top tail, the bottom tail or both?\n"
                             f"n = {int(g['n']):,} respondents (all four quartiles, within FFQ protocol); cluster x quartile chi-square p = {g['p']:.2g}, V = {g['cramers_v']:.3f}; "
                             f"grey = n < {MIN_N}")
            save_figure(fig, os.path.join(OUT_DIR, f"forest_q4_q1_rest_{cname}_{p}"), dpi=200, bbox_inches="tight")
            plt.close(fig)
    write_panels_readme(OUT_DIR, STEP, note="`composition_<contrast>__<clustering>`: the stacked quartile composition of one clustering.")

    if figures_only:
        print("figures redrawn; tables and report untouched")
        return

    # ---- codebook, commands, report
    with open(os.path.join(OUT_DIR, "commands.sh"), "w") as fh:
        fh.write("\n".join(commands) + "\n")
    codebook = [f"# Variable codebook - step {STEP}", "",
                "## trend_per_cluster.csv - one row per clustering x contrast x cluster", "", "| variable | meaning |", "|---|---|",
                "| clustering | `dmm_K<k>` (step-25 assignments_all_K.csv, K = 2..10) or `phenograph` (step 26) |",
                "| contrast | upf_energy / upf_weight / upf_weight_excl_beverages / hei (step-29 CONTRASTS) |",
                "| cluster | cluster label (MT<i> for DMM, PG<i> for Phenograph) |",
                f"| n, informative | respondents of the contrast in the cluster; informative = n >= {MIN_N} |",
                "| n_Q1..n_Q4, pct_Q1..pct_Q4 | respondents of the cluster in each within-protocol quartile; % of the cluster's respondents (sum 100) |",
                "| trend_T, trend_z, trend_p, trend_q_bh | Cochran-Armitage trend statistic (scores 1-4, permutation variance), z, two-sided p, BH across the clusters of the clustering |",
                "| slope_or_per_quartile (_lo, _hi), slope_converged | odds ratio of membership per quartile step from a logistic fit on the score, Wald 95% CI |",
                "| q4rest_or (_lo, _hi), q4rest_fisher_p, q4rest_q_bh | Q4 vs Q1-Q3 odds ratio (Woolf CI, 0.5 added if a cell is zero), Fisher p, BH |",
                "| q4rest_cmh_or_protocol, q4rest_cmh_p_protocol, q4rest_breslow_day_p, q4rest_strata | CMH stratified on ffq_protocol (step-29 cmh()) |",
                "| q1rest_* | the same for Q1 vs Q2-Q4 (OR > 1 = cluster enriched for Q1) |",
                "| ext_or_recomputed (_lo, _hi) | Q4 vs Q1 OR recomputed here on the Q1+Q4 respondents (should equal step 29) |",
                "| step29_or_q4_vs_q1, step29_or_lo, step29_or_hi, step29_fisher_p, step29_q_bh, step29_cmh_p_protocol | copied from step-29 enrichment_per_cluster.csv |",
                f"| step29_or_matches, step29_survives | abs(step-29 OR - recomputed) < 1e-6, or both undefined (cluster with no Q1/Q4 respondent); step-29 survival rule (q_BH < {ALPHA} and CMH-on-protocol p < {ALPHA}) |",
                "", "## global_tests.csv - one row per clustering x contrast", "", "| variable | meaning |", "|---|---|",
                "| chi2, df, p, cramers_v, n | chi-square of cluster x quartile (4 columns) on all respondents of the contrast; V = sqrt(chi2 / (n min(r-1, 3))) |",
                "| n_Q1..n_Q4, baseline_pct_Q1..Q4 | respondents per quartile and their share (the dashed baseline of the composition figures) |",
                f"| n_clusters, n_informative | clusters; clusters with n >= {MIN_N} |",
                f"| n_trend_bh, n_q4rest_bh, n_q4rest_bh_cmh, n_q1rest_bh, n_q1rest_bh_cmh | informative clusters with q_BH < {ALPHA} for each test (+ CMH-on-protocol p < {ALPHA}) |",
                "| n_step29_bh, n_both_trend_and_step29, n_trend_only, n_step29_only | informative clusters significant (q_BH) in the step-29 extreme test; in both; in one only |",
                "| step29_or_all_match | every cluster's recomputed Q4-vs-Q1 OR equals the step-29 table |",
                "", "## concordance.csv - informative clusters only", "",
                "sig_trend / sig_step29 (q_BH < %.2f), category (both / trend only / extremes only / neither), direction_trend, direction_agrees (sign of trend z = sign of log step-29 OR), "
                "tail (which of Q4-vs-rest / Q1-vs-rest is BH-significant)." % ALPHA]
    with open(os.path.join(OUT_DIR, "variable_codebook.md"), "w") as fh:
        fh.write("\n".join(codebook) + "\n")

    def gtable(cname):
        """Markdown table lines of the global cluster x quartile tests of contrast `cname` for every clustering in `order`, with the counts of significant clusters
        per test; closes over glob and order.
        """
        g = glob[glob["contrast"] == cname].set_index("clustering").reindex(order)
        return ["| clustering | n | Q1 / Q2 / Q3 / Q4 | chi2 | df | p | V | clusters (n >= %d) | trend BH | Q4-vs-rest BH (+CMH) | Q1-vs-rest BH (+CMH) | step-29 BH | both | trend only | extremes only |" % MIN_N,
                "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"] + \
               [f"| {i} | {int(r.n):,} | {int(r.n_Q1)} / {int(r.n_Q2)} / {int(r.n_Q3)} / {int(r.n_Q4)} | {r.chi2:.1f} | {int(r.df)} | {r.p:.2g} | {r.cramers_v:.3f} | "
                f"{int(r.n_clusters)} ({int(r.n_informative)}) | {int(r.n_trend_bh)} | {int(r.n_q4rest_bh)} ({int(r.n_q4rest_bh_cmh)}) | {int(r.n_q1rest_bh)} ({int(r.n_q1rest_bh_cmh)}) | "
                f"{int(r.n_step29_bh)} | {int(r.n_both_trend_and_step29)} | {int(r.n_trend_only)} | {int(r.n_step29_only)} |" for i, r in g.iterrows() if not pd.isna(r.n)]

    def ctable(sub):
        """Markdown table lines, one per row of the concordance subset `sub`: quartile composition, trend z / p / q, slope OR, both tail ORs, step-29 OR, direction
        agreement and tail.
        """
        return ["| contrast | clustering | cluster | n | % Q1 / Q2 / Q3 / Q4 | trend z | trend p | trend q | OR per quartile step (95% CI) | Q4-vs-rest OR (q; CMH p) | Q1-vs-rest OR (q; CMH p) | step-29 Q4-vs-Q1 OR (q) | direction agrees | tail |",
                "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"] + \
               [f"| {r.contrast} | {r.clustering} | {r.cluster} | {int(r.n)} | {r.pct_Q1:.1f} / {r.pct_Q2:.1f} / {r.pct_Q3:.1f} / {r.pct_Q4:.1f} | {r.trend_z:+.2f} | {r.trend_p:.2g} | {r.trend_q_bh:.2g} | "
                f"{r.slope_or_per_quartile:.3f} ({r.slope_or_lo:.3f}-{r.slope_or_hi:.3f}) | {r.q4rest_or:.2f} ({r.q4rest_q_bh:.2g}; {r.q4rest_cmh_p_protocol:.2g}) | "
                f"{r.q1rest_or:.2f} ({r.q1rest_q_bh:.2g}; {r.q1rest_cmh_p_protocol:.2g}) | {r.step29_or_q4_vs_q1:.2f} ({r.step29_q_bh:.2g}) | {'yes' if r.direction_agrees else 'NO'} | {r.tail} |"
                for r in sub.itertuples()]

    n_resp = {c: int(df[f"q_{c}"].isin(QS).sum()) for c in CONTRASTS}
    match_all = bool(glob["step29_or_all_match"].all())
    lines = ["# Step 29.2 - cluster membership across all four diet quartiles (trend, Q4 vs rest, Q1 vs rest), every clustering", "",
             f"Cohort `{cohort}` (AGP_HEI_STEP = {hei_step}). Samples with cluster labels: {len(df):,}. Respondents with a within-protocol quartile: " +
             ", ".join(f"{CONTRASTS[c][1]} {n:,}" for c, n in n_resp.items()) + ".",
             f"Inputs, quartiles and clusterings are those of step 29 (helpers imported from `scp/{STEP29}/main.py`, quartile cut copied verbatim); the Q4-vs-Q1 odds ratios "
             f"recomputed here {'all equal' if match_all else 'DO NOT all equal'} the saved step-29 table (`step29_or_all_match`).",
             f"Per cluster (in cluster vs all others): Cochran-Armitage trend across Q1 < Q2 < Q3 < Q4 (scores 1-4, all respondents) with the logistic slope as odds per quartile step; "
             f"Q4 vs Q1-Q3 and Q1 vs Q2-Q4 odds ratios (Woolf CI, Fisher p, CMH on FFQ protocol); BH across the clusters of a clustering per test; informative = n >= {MIN_N}. "
             f"Global: chi-square of cluster x quartile over all four quartiles, Cramer's V. The Kruskal-Wallis of the continuous diet variable across the DMM components is in step 27 "
             f"(`metadata/2026-12-12-27-lowk-embedding-figures/report.md`) and is not repeated.", ""]
    for cname, (col, clabel) in CONTRASTS.items():
        lines += [f"## {clabel}: global cluster x quartile tests and counts of significant clusters, by clustering", ""] + gtable(cname) + [""]
    cats = [("both", "## Clusters significant in BOTH the trend test and the step-29 extreme test (q_BH < %.2f, n >= %d)" % (ALPHA, MIN_N)),
            ("trend only", "## Clusters significant in the trend test ONLY"),
            ("extremes only", "## Clusters significant in the step-29 extreme test (Q4 vs Q1) ONLY")]
    for cat, head in cats:
        sub = conc[conc["category"] == cat]
        lines += [head, ""] + (ctable(sub) if len(sub) else ["(none)"]) + [""]
    both = conc[conc["category"] == "both"]
    agree = int(both["direction_agrees"].sum()) if len(both) else 0
    tails = conc[conc["category"] != "neither"]["tail"].value_counts().to_dict()
    ue = glob[glob["contrast"] == "upf_energy"].set_index("clustering").reindex(order).dropna(subset=["n"]).reset_index()
    lines += ["## Summary", "",
              f"- Informative clusters tested: {int(conc.shape[0])} (over {len(CONTRASTS)} contrasts x {len(order)} clusterings). "
              f"Significant in both tests: {len(both)}; trend only: {int((conc['category'] == 'trend only').sum())}; extremes only: {int((conc['category'] == 'extremes only').sum())}.",
              f"- Direction (sign of trend z vs sign of log step-29 OR) agrees in {agree} of {len(both)} clusters significant in both.",
              "- Tail carrying the shift among clusters significant in either test: " + (", ".join(f"{k} {v}" for k, v in tails.items()) if tails else "(none)") + ".",
              "- UPF % energy, by clustering (informative clusters: trend-BH / step-29-BH / both): " +
              "; ".join(f"{pretty(r.clustering)} {int(r.n_trend_bh)} / {int(r.n_step29_bh)} / {int(r.n_both_trend_and_step29)}" for r in ue.itertuples()) + ".",
              "", "## Figures and tables", ""] + \
             [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in ["trend_per_cluster.csv", "global_tests.csv", "concordance.csv", "variable_codebook.md", "commands.sh"] +
              [f"composition_{c}.png" for c in CONTRASTS] + [f"forest_q4_q1_rest_{c}_{p}.png" for c in CONTRASTS for p in FOREST_PANELS] + ["panels/README.md"]]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"cohort={cohort} samples={len(df)} respondents={n_resp} informative_clusters={conc.shape[0]} both={len(both)} "
          f"trend_only={int((conc['category'] == 'trend only').sum())} extremes_only={int((conc['category'] == 'extremes only').sum())} step29_match={match_all}")
    print(f"report: {os.path.join(OUT_DIR, 'report.md')}")


if __name__ == "__main__":
    main()
