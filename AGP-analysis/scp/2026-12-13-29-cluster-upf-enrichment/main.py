#!/usr/bin/env python3
"""
Step 29: is any cluster enriched for the ultra-processed-food extremes? The per-cluster test of the
earlier AGP enterotype analysis (phylogenetic_composition step 20), run on every clustering we have.

Clusterings tested   Phenograph clusters (step 26, k = 30) and the DMM components at every K = 2..10 (step 25,
                     assignments_all_K.csv) - "less to more" microbiotypes on the same samples.
Contrasts            Q4 vs Q1 of UPF % energy (primary), UPF % of food weight, UPF % of food weight without
                     beverages, and HEI-2010 total. Quartiles are cut WITHIN FFQ protocol (V4 / V5 / mexico-V5;
                     see step 14.2) among the cohort's respondents; Q2 and Q3 are held out of the contrast.
Tests, per clustering and contrast
    global      chi-square of cluster x quartile over the Q1+Q4 contrast set, Cramer's V.
    per cluster 2 x 2 (in cluster vs all others) x (Q4 vs Q1): Fisher exact p, odds ratio with 95% CI (Woolf, 0.5 added
                to every cell when one is zero), Q4 share with Wilson 95% CI; Benjamini-Hochberg across the clusters
                of that clustering.
    adjusted    Cochran-Mantel-Haenszel odds ratio and test stratified on FFQ protocol, for every cluster, with a
                Breslow-Day homogeneity test; the same stratified on collection-year bin (the dominant technical term
                of step 22). A cluster "survives" when q_BH < 0.05 AND CMH-on-protocol p < 0.05.
    diagnostic  chi-square of protocol x cluster and year-bin x cluster on the contrast set (how confounded the
                unadjusted test is).
Clusters with fewer than MIN_N contrast samples are tested but marked uninformative in the figures.

Why protocol must be stratified: quartiles are cut within protocol, so Q1 vs Q4 is balanced within each instrument by
construction, but cluster membership is not - protocol correlates with enrolment era and era with composition
(step 22). Stratifying on protocol is a partial control for era; the year-bin stratification is the second check.
Nothing here licenses a causal reading: the surviving clusters are cluster-diet associations that persist after
protocol adjustment.

Inputs   ../../metadata/2026-12-11-25-diet-aligned-microbiotypes/agp_metadata_cohort_microbiotype_final.tsv.gz
         ../../metadata/2026-12-11-25-diet-aligned-microbiotypes/resolve/assignments_all_K.csv
         ../../metadata/2026-12-11-26-mcculloch-ordination/mcculloch/tumap_coordinates_clusters.csv
Outputs  ../../metadata/<step>/enrichment_per_cluster.csv     every clustering x contrast x cluster, all statistics
         ../../metadata/<step>/global_tests.csv               chi-square / V per clustering x contrast, confounding diagnostics
         ../../metadata/<step>/forest_<contrast>.png          Q4 share per cluster with CI: Phenograph, DMM K = 4, DMM K = 10
         ../../metadata/<step>/forest_<contrast>_allK.png     the same for every clustering, K = 2..10 and Phenograph
         ../../metadata/<step>/enrichment_by_K.png            per K: Cramer's V, extreme odds ratios, surviving clusters (all contrasts)
         ../../metadata/<step>/report.md
Run      cd AGP-analysis/scp/2026-12-13-29-cluster-upf-enrichment && MPLBACKEND=Agg <qiime2 env>/bin/python main.py
"""

import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import chi2, chi2_contingency, fisher_exact, norm

STEP = os.path.basename(os.getcwd())
META = "../../metadata/2026-12-11-25-diet-aligned-microbiotypes/agp_metadata_cohort_microbiotype_final.tsv.gz"
ASSIGN = "../../metadata/2026-12-11-25-diet-aligned-microbiotypes/resolve/assignments_all_K.csv"
COORDS = "../../metadata/2026-12-11-26-mcculloch-ordination/mcculloch/tumap_coordinates_clusters.csv"
OUT_DIR = f"../../metadata/{STEP}"
CONTRASTS = {"upf_energy": ("upf_pct_energy", "UPF % energy"), "upf_weight": ("upf_pct_grams", "UPF % food weight"),
             "upf_weight_excl_beverages": ("upf_pct_grams_excl_beverages", "UPF % food weight, no beverages"),
             "hei": ("hei_total", "HEI-2010 total")}
MIN_N = 30
ALPHA = 0.05
YEAR_BINS = {"2012": "2012-2013", "2013": "2012-2013", "2022": "2022+", "2023": "2022+", "2024": "2022+", "2025": "2022+", "2026": "2022+"}
FOREST_PANELS = ["phenograph", "dmm_K4", "dmm_K10"]


def year_bin(y):
    y = str(y)
    return YEAR_BINS.get(y, y if y.isdigit() else "unknown")


def wilson(k, n, z=1.959964):
    if n == 0:
        return (np.nan, np.nan)
    p = k / n; d = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / d; half = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (centre - half, centre + half)


def odds_ratio_ci(a, b, c, d, z=1.959964):
    """OR of [[a, b], [c, d]] with Woolf CI; 0.5 added to all cells if any is zero."""
    if min(a, b, c, d) == 0:
        a, b, c, d = a + .5, b + .5, c + .5, d + .5
    lo = np.log(a * d / (b * c)); se = np.sqrt(1 / a + 1 / b + 1 / c + 1 / d)
    return np.exp(lo), np.exp(lo - z * se), np.exp(lo + z * se)


def bh(p):
    p = np.asarray(p, dtype=float); n = len(p); order = np.argsort(p); ranked = np.empty(n)
    q = p[order] * n / (np.arange(n) + 1)
    q = np.minimum.accumulate(q[::-1])[::-1]
    ranked[order] = np.minimum(q, 1.0)
    return ranked


def cmh(tables):
    """Cochran-Mantel-Haenszel for a list of 2x2 tables [[a, b], [c, d]] (rows: in cluster / other; cols: Q4 / Q1).

    Returns MH odds ratio, CMH p (with continuity correction), Breslow-Day homogeneity p, number of informative strata.
    """
    tabs = [np.asarray(t, dtype=float) for t in tables if np.asarray(t).sum() > 0]
    num = den = 0.0; e_sum = 0.0; v_sum = 0.0; a_sum = 0.0; k = 0
    for t in tabs:
        a, b = t[0]; c, d = t[1]; n = a + b + c + d
        if n < 2 or (a + b) == 0 or (c + d) == 0 or (a + c) == 0 or (b + d) == 0:
            continue
        k += 1
        num += a * d / n; den += b * c / n
        e = (a + b) * (a + c) / n
        v = (a + b) * (c + d) * (a + c) * (b + d) / (n * n * (n - 1))
        a_sum += a; e_sum += e; v_sum += v
    if k == 0 or den == 0 or v_sum == 0:
        return np.nan, np.nan, np.nan, k
    or_mh = num / den
    stat = (abs(a_sum - e_sum) - 0.5) ** 2 / v_sum
    p_cmh = chi2.sf(stat, 1)
    # Breslow-Day: expected a in each stratum under the common OR (root of a quadratic), variance from expected cells
    bd = 0.0; m = 0
    for t in tabs:
        a, b = t[0]; c, d = t[1]; n = a + b + c + d
        r1, c1 = a + b, a + c
        if n < 2 or r1 == 0 or c1 == 0 or (c + d) == 0 or (b + d) == 0:
            continue
        if abs(or_mh - 1) < 1e-12:
            ea = r1 * c1 / n
        else:
            A = or_mh - 1; B = -(or_mh * (r1 + c1) + (n - r1 - c1)) ; C = or_mh * r1 * c1
            # solve A x^2 + B x + C = 0 for the root inside [max(0, r1+c1-n), min(r1, c1)]
            disc = max(B * B - 4 * A * C, 0.0)
            roots = [(-B - np.sqrt(disc)) / (2 * A), (-B + np.sqrt(disc)) / (2 * A)]
            lo_, hi_ = max(0.0, r1 + c1 - n), min(r1, c1)
            ok = [x for x in roots if lo_ - 1e-9 <= x <= hi_ + 1e-9]
            ea = ok[0] if ok else r1 * c1 / n
        eb, ec, ed = r1 - ea, c1 - ea, n - r1 - c1 + ea
        if min(ea, eb, ec, ed) <= 0:
            continue
        var = 1 / (1 / ea + 1 / eb + 1 / ec + 1 / ed)
        bd += (a - ea) ** 2 / var; m += 1
    p_bd = chi2.sf(bd, m - 1) if m > 1 else np.nan
    return or_mh, p_cmh, p_bd, k


def per_cluster_tests(df, label_col, group_col, strata_cols):
    """df restricted to the contrast set with group_col in {Q1, Q4}; returns rows (one per cluster) and the global test."""
    labels = df[label_col].astype(str)
    clusters = sorted(labels.unique(), key=lambda s: (len(s), s))
    is_q4 = (df[group_col] == "Q4").to_numpy()
    rows = []
    for cl in clusters:
        inside = (labels == cl).to_numpy()
        a, b = int((inside & is_q4).sum()), int((inside & ~is_q4).sum())
        c, d = int((~inside & is_q4).sum()), int((~inside & ~is_q4).sum())
        orr, lo, hi = odds_ratio_ci(a, b, c, d)
        p = fisher_exact([[a, b], [c, d]])[1]
        wl, wh = wilson(a, a + b)
        row = {"cluster": cl, "n": a + b, "n_Q4": a, "n_Q1": b, "q4_share": a / (a + b) if a + b else np.nan, "q4_share_lo": wl, "q4_share_hi": wh,
               "odds_ratio": orr, "or_lo": lo, "or_hi": hi, "fisher_p": p}
        for sc in strata_cols:
            tabs = []
            for s in sorted(df[sc].unique()):
                m = (df[sc] == s).to_numpy()
                tabs.append([[int((inside & is_q4 & m).sum()), int((inside & ~is_q4 & m).sum())],
                             [int((~inside & is_q4 & m).sum()), int((~inside & ~is_q4 & m).sum())]])
            orm, pc, pbd, k = cmh(tabs)
            row.update({f"cmh_or_{sc}": orm, f"cmh_p_{sc}": pc, f"breslow_day_p_{sc}": pbd, f"strata_{sc}": k})
        rows.append(row)
    res = pd.DataFrame(rows)
    res["q_bh"] = bh(res["fisher_p"]) if len(res) else []
    ct = pd.crosstab(labels, df[group_col])
    if ct.shape[0] > 1 and ct.shape[1] == 2:
        chi, pg, dof, _ = chi2_contingency(ct.values)
        v = np.sqrt(chi / ct.values.sum())
    else:
        chi, pg, dof, v = np.nan, np.nan, np.nan, np.nan
    glob = {"chi2": chi, "df": dof, "p": pg, "cramers_v": v, "n": int(ct.values.sum()), "baseline_q4_share": float(is_q4.mean()) if len(df) else np.nan}
    for sc in strata_cols:
        ct2 = pd.crosstab(labels, df[sc])
        if ct2.shape[0] > 1 and ct2.shape[1] > 1:
            chi2_, p2, dof2, _ = chi2_contingency(ct2.values)
        else:
            chi2_, p2, dof2 = np.nan, np.nan, np.nan
        glob.update({f"{sc}_x_cluster_chi2": chi2_, f"{sc}_x_cluster_df": dof2, f"{sc}_x_cluster_p": p2})
    return res, glob


def forest(ax, res, baseline, title):
    res = res.copy()
    res["informative"] = res["n"] >= MIN_N
    res["survives"] = (res["q_bh"] < ALPHA) & (res["cmh_p_ffq_protocol"] < ALPHA)
    y = np.arange(len(res))[::-1]
    for yi, r in zip(y, res.itertuples()):
        if not r.informative:
            col = "#bbbbbb"
        elif r.survives and r.odds_ratio > 1:
            col = "#b2182b"
        elif r.survives and r.odds_ratio < 1:
            col = "#2166ac"
        else:
            col = "#444444"
        ax.plot([r.q4_share_lo * 100, r.q4_share_hi * 100], [yi, yi], color=col, lw=1.2)
        ax.plot(r.q4_share * 100, yi, "o", color=col, ms=4.5)
        ax.text(101, yi, f"n={r.n}  OR {r.odds_ratio:.2f}  q={r.q_bh:.2g}" + ("  CMH p=%.2g" % r.cmh_p_ffq_protocol if r.informative else ""),
                va="center", fontsize=6, color=col)
    ax.axvline(baseline * 100, color="k", ls="--", lw=0.8)
    ax.set_yticks(y); ax.set_yticklabels(res["cluster"].astype(str), fontsize=7)
    ax.set_xlim(0, 100); ax.set_xlabel("Q4 share among Q1 + Q4 respondents (%)", fontsize=7)
    ax.set_title(title, fontsize=8, loc="left"); ax.tick_params(axis="x", labelsize=7)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def main():
    for p in (META, ASSIGN, COORDS):
        if not os.path.exists(p):
            sys.exit(f"{p} not found - run steps 25 and 26 first")
    os.makedirs(OUT_DIR, exist_ok=True)
    meta = pd.read_csv(META, sep="\t", dtype=str, keep_default_na=False)
    asg = pd.read_csv(ASSIGN, dtype=str)
    co = pd.read_csv(COORDS, dtype=str)[["sample_name", "phenograph"]]
    df = meta.merge(asg, on="sample_name", how="inner").merge(co, on="sample_name", how="left")
    ks = sorted(int(c[1:]) for c in asg.columns if c.startswith("K") and c[1:].isdigit())
    clusterings = {"phenograph": "phenograph"} | {f"dmm_K{k}": f"K{k}" for k in ks}
    df["year_bin"] = df["collection_year"].map(year_bin)
    df["ffq_protocol"] = df["ffq_protocol"].replace("", "none")

    # quartiles within protocol for every contrast variable
    for name, (col, _) in CONTRASTS.items():
        v = pd.to_numeric(df[col], errors="coerce"); has = v.notna() & (df["ffq_protocol"] != "none")
        q = pd.Series("", index=df.index, dtype=object)
        for p in sorted(df.loc[has, "ffq_protocol"].unique()):
            m = has & (df["ffq_protocol"] == p)
            cuts = v[m].quantile([0.25, 0.5, 0.75]).values
            q[m] = pd.cut(v[m], bins=[-np.inf, *cuts, np.inf], labels=["Q1", "Q2", "Q3", "Q4"]).astype(str)
        df[f"q_{name}"] = q

    per_rows, glob_rows = [], []
    for cname, (col, clabel) in CONTRASTS.items():
        sub_all = df[df[f"q_{cname}"].isin(["Q1", "Q4"])]
        for kname, lcol in clusterings.items():
            sub = sub_all[sub_all[lcol].fillna("") != ""]
            if len(sub) < 10:
                continue
            res, glob = per_cluster_tests(sub, lcol, f"q_{cname}", ["ffq_protocol", "year_bin"])
            res.insert(0, "clustering", kname); res.insert(1, "contrast", cname)
            per_rows.append(res)
            glob_rows.append({"clustering": kname, "contrast": cname, **glob,
                              "n_clusters": len(res), "n_informative": int((res["n"] >= MIN_N).sum()),
                              "n_bh_significant": int((res["q_bh"] < ALPHA).sum()),
                              "n_surviving_protocol_cmh": int(((res["q_bh"] < ALPHA) & (res["cmh_p_ffq_protocol"] < ALPHA)).sum()),
                              "n_surviving_year_cmh": int(((res["q_bh"] < ALPHA) & (res["cmh_p_year_bin"] < ALPHA)).sum()),
                              "max_or_informative": res.loc[res["n"] >= MIN_N, "odds_ratio"].max(),
                              "min_or_informative": res.loc[res["n"] >= MIN_N, "odds_ratio"].min()})
    per = pd.concat(per_rows, ignore_index=True)
    glob = pd.DataFrame(glob_rows)
    per.to_csv(os.path.join(OUT_DIR, "enrichment_per_cluster.csv"), index=False)
    glob.to_csv(os.path.join(OUT_DIR, "global_tests.csv"), index=False)

    # forest plots
    plt.rcParams.update({"font.size": 7})
    for cname, (col, clabel) in CONTRASTS.items():
        panels = [p for p in FOREST_PANELS if ((per["clustering"] == p) & (per["contrast"] == cname)).any()]
        if not panels:
            continue
        heights = [max(2.2, 0.28 * ((per["clustering"] == p) & (per["contrast"] == cname)).sum() + 1) for p in panels]
        fig, axes = plt.subplots(len(panels), 1, figsize=(7.2, sum(heights)), gridspec_kw={"height_ratios": heights}, constrained_layout=True)
        axes = np.atleast_1d(axes)
        for ax, p in zip(axes, panels):
            res = per[(per["clustering"] == p) & (per["contrast"] == cname)]
            g = glob[(glob["clustering"] == p) & (glob["contrast"] == cname)].iloc[0]
            title = (f"{p.replace('dmm_', 'DMM ').replace('phenograph', 'Phenograph')}: {clabel} Q4 vs Q1 - global chi-square {g['chi2']:.1f}, df {int(g['df'])}, "
                     f"p = {g['p']:.2g}, V = {g['cramers_v']:.3f} (n = {int(g['n']):,}; baseline Q4 share {100 * g['baseline_q4_share']:.1f}%)")
            forest(ax, res, g["baseline_q4_share"], title)
        fig.suptitle(f"Per-cluster test: {clabel}, quartiles within FFQ protocol.\nRed / blue = q_BH < {ALPHA} and CMH-on-protocol p < {ALPHA} "
                     f"(enriched / depleted); grey = n < {MIN_N}", fontsize=7, x=0.01, ha="left")
        fig.savefig(os.path.join(OUT_DIR, f"forest_{cname}.png"), dpi=200); plt.close(fig)

    # forest plots, every clustering (K = 2..10 then Phenograph), one tall figure per contrast
    for cname, (col, clabel) in CONTRASTS.items():
        panels = [p for p in ["dmm_K%d" % k for k in ks] + ["phenograph"] if ((per["clustering"] == p) & (per["contrast"] == cname)).any()]
        if not panels:
            continue
        heights = [max(1.6, 0.26 * ((per["clustering"] == p) & (per["contrast"] == cname)).sum() + 0.8) for p in panels]
        fig, axes = plt.subplots(len(panels), 1, figsize=(7.2, sum(heights)), gridspec_kw={"height_ratios": heights}, constrained_layout=True)
        for ax, p in zip(np.atleast_1d(axes), panels):
            res = per[(per["clustering"] == p) & (per["contrast"] == cname)]
            g = glob[(glob["clustering"] == p) & (glob["contrast"] == cname)].iloc[0]
            forest(ax, res, g["baseline_q4_share"],
                   f"{p.replace('dmm_', 'DMM ').replace('phenograph', 'Phenograph')}: chi-square {g['chi2']:.1f}, df {int(g['df'])}, p = {g['p']:.2g}, V = {g['cramers_v']:.3f}")
            if p != panels[-1]:
                ax.set_xlabel("")
        fig.suptitle(f"{clabel} Q4 vs Q1 (n = {int(g['n']):,}; baseline Q4 share {100 * g['baseline_q4_share']:.1f}%), every clustering from K = 2 to Phenograph.\n"
                     f"Red / blue = q_BH < {ALPHA} and CMH-on-protocol p < {ALPHA}; grey = n < {MIN_N}", fontsize=7, x=0.01, ha="left")
        fig.savefig(os.path.join(OUT_DIR, f"forest_{cname}_allK.png"), dpi=200); plt.close(fig)

    # summary across K
    fig, axes = plt.subplots(1, 3, figsize=(9.5, 3.0), constrained_layout=True)
    order = ["dmm_K%d" % k for k in ks] + ["phenograph"]
    xs = np.arange(len(order)); labels = [o.replace("dmm_K", "K=").replace("phenograph", "PG") for o in order]
    for cname, (col, clabel) in CONTRASTS.items():
        g = glob[glob["contrast"] == cname].set_index("clustering").reindex(order)
        axes[0].plot(xs, g["cramers_v"], "o-", ms=3.5, lw=1, label=clabel)
        axes[1].plot(xs, g["max_or_informative"], "^-", ms=3.5, lw=1, label=f"{clabel} max")
        axes[1].plot(xs, g["min_or_informative"], "v--", ms=3.5, lw=1, color=axes[1].lines[-1].get_color())
        axes[2].plot(xs, g["n_surviving_protocol_cmh"], "s-", ms=3.5, lw=1, label=clabel)
    axes[0].set_ylabel("Cramer's V (cluster x Q1/Q4)"); axes[1].set_ylabel("odds ratio, Q4 vs Q1 (clusters with n >= %d)" % MIN_N)
    axes[1].axhline(1, color="k", lw=0.6); axes[1].set_yscale("log")
    axes[2].set_ylabel("clusters with q_BH < %.2f and CMH p < %.2f" % (ALPHA, ALPHA))
    for ax in axes:
        ax.set_xticks(xs); ax.set_xticklabels(labels, fontsize=6); ax.tick_params(axis="y", labelsize=6)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
    axes[0].legend(fontsize=6, frameon=False)
    fig.suptitle("Less to more microbiotypes: DMM K = 2..10 and Phenograph (PG) against the diet extremes", fontsize=8)
    fig.savefig(os.path.join(OUT_DIR, "enrichment_by_K.png"), dpi=200); plt.close(fig)

    # report
    def glob_table(cname):
        g = glob[glob["contrast"] == cname].set_index("clustering").reindex(order)
        return ["| clustering | n | chi2 | df | p | V | clusters | n >= %d | BH < %.2f | + CMH protocol | + CMH year | protocol x cluster p | year x cluster p |" % (MIN_N, ALPHA),
                "|---|---|---|---|---|---|---|---|---|---|---|---|---|"] + \
               [f"| {i} | {int(r.n):,} | {r.chi2:.1f} | {int(r.df)} | {r.p:.2g} | {r.cramers_v:.3f} | {int(r.n_clusters)} | {int(r.n_informative)} | {int(r.n_bh_significant)} | "
                f"{int(r.n_surviving_protocol_cmh)} | {int(r.n_surviving_year_cmh)} | {r.ffq_protocol_x_cluster_p:.2g} | {r.year_bin_x_cluster_p:.2g} |"
                for i, r in g.iterrows() if not pd.isna(r.n)]
    surv = per[(per["q_bh"] < ALPHA) & (per["cmh_p_ffq_protocol"] < ALPHA) & (per["n"] >= MIN_N)]
    surv_lines = ["| contrast | clustering | cluster | n | Q4 share | OR (95% CI) | Fisher p | q_BH | CMH OR protocol (p) | Breslow-Day p | CMH OR year (p) |",
                  "|---|---|---|---|---|---|---|---|---|---|---|"] + \
                 [f"| {r.contrast} | {r.clustering} | {r.cluster} | {int(r.n)} | {100 * r.q4_share:.1f}% ({100 * r.q4_share_lo:.1f}-{100 * r.q4_share_hi:.1f}) | "
                  f"{r.odds_ratio:.2f} ({r.or_lo:.2f}-{r.or_hi:.2f}) | {r.fisher_p:.2g} | {r.q_bh:.2g} | {r.cmh_or_ffq_protocol:.2f} ({r.cmh_p_ffq_protocol:.2g}) | "
                  f"{r.breslow_day_p_ffq_protocol:.2g} | {r.cmh_or_year_bin:.2f} ({r.cmh_p_year_bin:.2g}) |" for r in surv.itertuples()]
    n_resp = {c: int(df[f"q_{c}"].isin(["Q1", "Q4"]).sum()) for c in CONTRASTS}
    lines = ["# Step 29 - per-cluster enrichment for the diet extremes (Q4 vs Q1), every clustering", "",
             f"Samples with cluster labels: {len(df):,}. Quartiles cut within FFQ protocol; Q1+Q4 contrast sets: " +
             ", ".join(f"{CONTRASTS[c][1]} {n:,}" for c, n in n_resp.items()) + ".",
             f"Per cluster: Fisher exact, OR (Woolf CI), Wilson CI of the Q4 share, BH across the clusters of a clustering; CMH stratified on FFQ protocol and on "
             f"collection-year bin with Breslow-Day homogeneity. Survival rule: q_BH < {ALPHA} and CMH-on-protocol p < {ALPHA}; clusters with n < {MIN_N} are shown grey.", ""]
    for cname, (col, clabel) in CONTRASTS.items():
        lines += [f"## {clabel}: global tests by clustering", ""] + glob_table(cname) + [""]
    lines += ["## Clusters surviving BH and protocol-stratified CMH (n >= %d)" % MIN_N, ""] + (surv_lines if len(surv) else ["(none)"]) + [
              "", "## Figures and tables", ""] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
              ["enrichment_per_cluster.csv", "global_tests.csv", "enrichment_by_K.png"] + [f"forest_{c}.png" for c in CONTRASTS] + [f"forest_{c}_allK.png" for c in CONTRASTS]]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"samples={len(df)} contrast_sets={n_resp} surviving={len(surv)} " +
          "; ".join(f"{r.contrast}/{r.clustering}/{r.cluster} OR={r.odds_ratio:.2f} q={r.q_bh:.2g} cmh_p={r.cmh_p_ffq_protocol:.2g}" for r in surv.itertuples()))
    print(f"report: {os.path.join(OUT_DIR, 'report.md')}")


if __name__ == "__main__":
    main()
