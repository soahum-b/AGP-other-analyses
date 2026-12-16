#!/usr/bin/env python3
"""
Step 7.2: UPF association of the enzyme microbiotypes at the extended K (step 6.2): core matrix at K = 9..16 and the
broad / LPS matrices at their new K* where it changed from step 6.

Statistics  exactly step 7 (= AGP steps 29 / 29.2, imported through ../2026-12-15-7-upf-association/main.py): per cluster
            Q4-vs-Q1 Fisher OR with Woolf CI, Wilson CI of the Q4 share, BH across the clusters of a clustering, CMH on FFQ
            protocol and on year bin with Breslow-Day; Cochran-Armitage trend over Q1-Q4, logistic odds per quartile step,
            Q4-vs-rest and Q1-vs-rest OR with CMH on protocol; global chi-square and Cramer's V over Q1 + Q4 and over all
            four quartiles. Contrasts = step-29 CONTRASTS (UPF % energy, UPF % food weight with / without beverages,
            HEI-2010), quartiles cut within FFQ protocol. Clusters with n < 30 contrast samples are uninformative.
Also        the step-7 tables for core K = 2..8 are read (not recomputed) so that the "all K" figure and the survival summary
            cover K = 2..16 in one place -> survival_by_K.csv.
Inputs  ../../metadata/2026-12-15-6.2-enzyme-microbiotypes-extended-K/{assignments_enzyme_all_K_extended.csv, enzyme_microbiotypes_extended.csv, k_star_extended.csv}
        ../../metadata/2026-12-15-7-upf-association/{enrichment_per_cluster.csv, trend_per_cluster.csv, global_tests.csv}   (core K = 2..8, read only)
        ../../metadata/2026-12-15-4-enzyme-profiles/enzyme_scores.csv; AGP step 26 t-UMAP coordinates
Outputs (../../metadata/<step>/)
        enrichment_per_cluster_extended.csv, trend_per_cluster_extended.csv, global_tests_extended.csv   (the new clusterings only)
        survival_by_K.csv          per contrast x clustering, K = 2..16: global chi-square / V (Q4 vs Q1 and four quartiles), clusters surviving BH + CMH, clusters with trend q < 0.05
        figures (PNG + SVG + PDF + panels/): forest_composition_<contrast>_coreAllK_extended (core K = 9..16, forest + Q1-Q4 composition),
                                             forest_q4_vs_q1_<contrast>_kstar / composition_<contrast>_kstar / forest_two_tails_<contrast>_kstar (new K* clusterings),
                                             global_by_K (V and surviving clusters, K = 2..16, every contrast), tumap_enriched_clusters_<contrast>_extended
        report.md, variable_codebook.md (+ .csv), commands.sh, notes_for_docs.md
Usage   cd AGP-enzyme-analysis/scp/2026-12-15-7.2-upf-association-extended-K && MPLBACKEND=Agg <qiime2 python> main.py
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

sys.path.insert(0, "../lib")
from figio import save_figure as _save_figure, panel_figure, save_panel, write_panels_readme, panel_count, fit_text_to_figure  # noqa: E402
from codebook.main import write_variable_codebook  # noqa: E402
warnings.filterwarnings("ignore")

STEP7 = "2026-12-15-7-upf-association"
_spec = importlib.util.spec_from_file_location("step7", os.path.join("..", STEP7, "main.py"))
s7 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(s7)      # s7.s29 / s7.s292 = the AGP step 29 / 29.2 modules; s7.pretty, CONTRASTS, MIN_N, ALPHA, QS
s29, s292 = s7.s29, s7.s292
CONTRASTS, MIN_N, ALPHA, QS = s7.CONTRASTS, s7.MIN_N, s7.ALPHA, s7.QS

STEP = os.path.basename(os.getcwd())
COHORT = s7.COHORT
ROOT = s7.ROOT
S4, S7 = s7.S4, f"{ROOT}/metadata/{STEP7}"
S62 = f"{ROOT}/metadata/2026-12-15-6.2-enzyme-microbiotypes-extended-K"
OUT_DIR = f"{ROOT}/metadata/{STEP}"
K_OLD, K_MAX = 8, 16
SCOREABLE_NOTE = s7.SCOREABLE_NOTE


def save_figure(fig, path, **kw):
    """figio.save_figure after wrapping over-long titles to the figure width."""
    fit_text_to_figure(fig)
    return _save_figure(fig, path, **kw)


def log_cmd(fh, text):
    """Append one line to commands.sh and flush."""
    fh.write(text.rstrip("\n") + "\n"); fh.flush()


def main():
    """Enrichment / trend tests for the extended clusterings, survival summary over K = 2..16, figures, codebook, report, notes."""
    for p in (os.path.join(S62, "assignments_enzyme_all_K_extended.csv"), os.path.join(S62, "enzyme_microbiotypes_extended.csv"), os.path.join(S62, "k_star_extended.csv"),
              os.path.join(S7, "enrichment_per_cluster.csv"), os.path.join(S7, "trend_per_cluster.csv"), os.path.join(S7, "global_tests.csv"), os.path.join(S4, "enzyme_scores.csv"), s7.COORDS):
        if not os.path.exists(p):
            sys.exit(f"{p} not found - run steps 4, 6.2 and 7 first")
    os.makedirs(OUT_DIR, exist_ok=True)
    cmd_log = open(os.path.join(OUT_DIR, "commands.sh"), "w")
    log_cmd(cmd_log, f"# commands run by scp/{STEP}/main.py on {dt.datetime.now():%Y-%m-%d %H:%M} (AGP_COHORT={COHORT}); step-7 / 29 / 29.2 helpers imported from ../{STEP7}/main.py")
    log_cmd(cmd_log, f"cd scp/{STEP} && MPLBACKEND=Agg {sys.executable} main.py")
    t0 = time.time()

    # --- cohort table (as step 7) -----------------------------------------------------------------------------------------
    scores = pd.read_csv(os.path.join(S4, "enzyme_scores.csv"), dtype={"sample_name": str, "ffq_protocol": str, "microbiotype": str, "collection_year": str}, keep_default_na=False, na_values=[""])
    for ccol in ("ffq_protocol", "microbiotype", "collection_year"):
        scores[ccol] = scores[ccol].fillna("")
    scores["year_bin"] = scores["collection_year"].map(s29.year_bin); scores["ffq_protocol"] = scores["ffq_protocol"].replace("", "none")
    allk = pd.read_csv(os.path.join(S62, "assignments_enzyme_all_K_extended.csv"), dtype=str, keep_default_na=False)
    em = pd.read_csv(os.path.join(S62, "enzyme_microbiotypes_extended.csv"), dtype=str, keep_default_na=False)
    kstar = pd.read_csv(os.path.join(S62, "k_star_extended.csv"))
    new_ks = list(range(K_OLD + 1, K_MAX + 1))
    df = scores.merge(allk[["sample_name"] + [f"K{k}" for k in new_ks]].rename(columns={f"K{k}": f"core_K{k}" for k in new_ks}), on="sample_name", how="left")
    clusterings = {f"core_K{k}": f"core_K{k}" for k in new_ks}
    kstar_cols = {}
    for r in kstar.itertuples():
        key = f"{r.matrix}_K{int(r.K_star)}"
        kstar_cols.setdefault(key, (r.matrix, [], bool(r.changed_vs_step6)))[1].append(r.criterion)
        if r.matrix != "core" and r.changed_vs_step6:
            df[key] = df["sample_name"].map(em.set_index("sample_name")[f"em_{r.matrix}_{r.criterion}"]).fillna(""); clusterings[key] = key
    for col in clusterings.values():
        df[col] = df[col].fillna("")
    for name, (col, _) in CONTRASTS.items():     # within-protocol quartiles, step-29 logic
        v = pd.to_numeric(df[col], errors="coerce"); has = v.notna() & (df["ffq_protocol"] != "none"); q = pd.Series("", index=df.index, dtype=object)
        for p in sorted(df.loc[has, "ffq_protocol"].unique()):
            m = has & (df["ffq_protocol"] == p); cuts = v[m].quantile([0.25, 0.5, 0.75]).values
            q[m] = pd.cut(v[m], bins=[-np.inf, *cuts, np.inf], labels=QS).astype(str)
        df[f"q_{name}"] = q
    kstar_keys = [k for k in clusterings if k in kstar_cols]          # new K* clusterings tested here (core K* if > 8, changed broad / LPS K*)
    unchanged = [f"{r.matrix}_K{int(r.K_star)} ({r.criterion})" for r in kstar.itertuples() if not r.changed_vs_step6]
    log_cmd(cmd_log, f"# clusterings tested: {', '.join(clusterings)}; K* unchanged from step 6 (already in step 7): {', '.join(unchanged) or 'none'}")

    # --- tests --------------------------------------------------------------------------------------------------------------
    per_rows, trend_rows, glob_rows = [], [], []
    for cname, (col, clabel) in CONTRASTS.items():
        resp4 = df[df[f"q_{cname}"].isin(QS)]; resp2 = df[df[f"q_{cname}"].isin(["Q1", "Q4"])]
        for kname, lcol in clusterings.items():
            sub2 = resp2[resp2[lcol] != ""]; sub4 = resp4[resp4[lcol] != ""]
            if len(sub2) < 10 or sub2[lcol].nunique() < 2:
                continue
            res, g2 = s29.per_cluster_tests(sub2, lcol, f"q_{cname}", ["ffq_protocol", "year_bin"]); res.insert(0, "clustering", kname); res.insert(1, "contrast", cname); per_rows.append(res)
            tr, g4 = s292.per_cluster(sub4, lcol, f"q_{cname}"); tr.insert(0, "clustering", kname); tr.insert(1, "contrast", cname); trend_rows.append(tr)
            glob_rows.append({"clustering": kname, "contrast": cname, "matrix": kname.split("_K")[0], "K": int(kname.split("_K")[1]), "k_star_criteria": ";".join(kstar_cols.get(kname, ("", [], False))[1]),
                              **{f"q4q1_{k}": v for k, v in g2.items()}, **{f"four_{k}": v for k, v in g4.items()},
                              "n_clusters": len(res), "n_informative": int((res["n"] >= MIN_N).sum()), "n_bh_significant": int((res["q_bh"] < ALPHA).sum()),
                              "n_surviving_protocol_cmh": int(((res["q_bh"] < ALPHA) & (res["cmh_p_ffq_protocol"] < ALPHA) & (res["n"] >= MIN_N)).sum()),
                              "n_trend_q_significant": int(((tr["trend_q_bh"] < ALPHA) & tr["informative"]).sum()),
                              "max_or_informative": res.loc[res["n"] >= MIN_N, "odds_ratio"].max(), "min_or_informative": res.loc[res["n"] >= MIN_N, "odds_ratio"].min()})
    per = pd.concat(per_rows, ignore_index=True); trend = pd.concat(trend_rows, ignore_index=True); glob = pd.DataFrame(glob_rows)
    per.to_csv(os.path.join(OUT_DIR, "enrichment_per_cluster_extended.csv"), index=False, float_format="%.6g")
    trend.to_csv(os.path.join(OUT_DIR, "trend_per_cluster_extended.csv"), index=False, float_format="%.6g")
    glob.to_csv(os.path.join(OUT_DIR, "global_tests_extended.csv"), index=False, float_format="%.6g")

    # --- K = 2..16 in one table: step-7 core rows + the new rows ---------------------------------------------------------------
    per7 = pd.read_csv(os.path.join(S7, "enrichment_per_cluster.csv"), dtype={"clustering": str, "contrast": str, "cluster": str})
    trend7 = pd.read_csv(os.path.join(S7, "trend_per_cluster.csv"), dtype={"clustering": str, "contrast": str, "cluster": str})
    glob7 = pd.read_csv(os.path.join(S7, "global_tests.csv"), dtype={"clustering": str, "contrast": str})
    glob7["n_surviving_protocol_cmh"] = [int(((g["q_bh"] < ALPHA) & (g["cmh_p_ffq_protocol"] < ALPHA) & (g["n"] >= MIN_N)).sum()) for g in
                                         (per7[(per7["clustering"] == r.clustering) & (per7["contrast"] == r.contrast)] for r in glob7.itertuples())]
    core7 = glob7[glob7["clustering"].str.startswith("core_")].copy(); core7["source"] = "step 7"
    surv_all = pd.concat([core7, glob.assign(source="step 7.2")], ignore_index=True)
    surv_all = surv_all[surv_all["clustering"].str.startswith("core_")].sort_values(["contrast", "K"])
    per_all = pd.concat([per7[per7["clustering"].str.startswith("core_")], per], ignore_index=True)
    trend_all = pd.concat([trend7[trend7["clustering"].str.startswith("core_")], trend], ignore_index=True)
    surv = per_all[(per_all["q_bh"] < ALPHA) & (per_all["cmh_p_ffq_protocol"] < ALPHA) & (per_all["n"] >= MIN_N)]
    tsig = trend_all[(trend_all["trend_q_bh"] < ALPHA) & trend_all["informative"]]
    rows = []
    for r in surv_all.itertuples():
        sv = surv[(surv["clustering"] == r.clustering) & (surv["contrast"] == r.contrast)]; ts = tsig[(tsig["clustering"] == r.clustering) & (tsig["contrast"] == r.contrast)]
        rows.append({"contrast": r.contrast, "clustering": r.clustering, "K": int(r.K), "source": r.source, "n_q1q4": int(r.q4q1_n), "chi2_q4_vs_q1": r.q4q1_chi2, "p_q4_vs_q1": r.q4q1_p, "v_q4_vs_q1": r.q4q1_cramers_v,
                     "n_four": int(r.four_n), "chi2_four_quartiles": r.four_chi2, "p_four_quartiles": r.four_p, "v_four_quartiles": r.four_cramers_v, "n_clusters": int(r.n_clusters), "n_informative": int(r.n_informative),
                     "n_surviving_bh_cmh": len(sv), "surviving_clusters": ";".join(f"{x.cluster} OR {x.odds_ratio:.2f} q {x.q_bh:.2g}" for x in sv.itertuples()),
                     "n_trend_q_significant": len(ts), "trend_clusters": ";".join(f"{x.cluster} z {x.trend_z:+.2f} q {x.trend_q_bh:.2g}" for x in ts.itertuples())})
    survival = pd.DataFrame(rows); survival.to_csv(os.path.join(OUT_DIR, "survival_by_K.csv"), index=False, float_format="%.6g")
    log_cmd(cmd_log, f"# statistics: {len(per)} enrichment rows, {len(trend)} trend rows for {len(clusterings)} clusterings; survival table {len(survival)} rows; {time.time() - t0:.0f} s")

    # --- figures ----------------------------------------------------------------------------------------------------------------
    coords = pd.read_csv(s7.COORDS, dtype={"sample_name": str})[["sample_name", "tumap1", "tumap2"]]
    emb = df.merge(coords, on="sample_name", how="inner")

    def title_for(kname, cname, g):
        crit = f" (K* by {' and '.join(c.replace('_', ' ') for c in kstar_cols[kname][1])})" if kname in kstar_cols else ""
        return f"{s7.pretty(kname)}{crit}: chi-square {g['q4q1_chi2']:.1f}, df {int(g['q4q1_df'])}, p = {g['q4q1_p']:.2g}, V = {g['q4q1_cramers_v']:.3f}"

    def g4_of(gl, k):
        return {c.replace("four_", ""): v for c, v in gl.loc[k].items() if c.startswith("four_")}

    # 1. core K = 9..16: forest + composition, every contrast
    for cname, (col, clabel) in CONTRASTS.items():
        keys = [f"core_K{k}" for k in new_ks if ((per["clustering"] == f"core_K{k}") & (per["contrast"] == cname)).any()]
        gl = glob[glob["contrast"] == cname].set_index("clustering")
        heights = [max(1.8, 0.26 * ((per["clustering"] == k) & (per["contrast"] == cname)).sum() + 0.9) for k in keys]
        fig = plt.figure(figsize=(12.5, sum(heights)), constrained_layout=True); gs = fig.add_gridspec(len(keys), 2, height_ratios=heights, width_ratios=[1.6, 1])
        for i, k in enumerate(keys):
            res = per[(per["clustering"] == k) & (per["contrast"] == cname)]; tr = trend[(trend["clustering"] == k) & (trend["contrast"] == cname)]
            axf = fig.add_subplot(gs[i, 0]); axc = fig.add_subplot(gs[i, 1])
            s29.forest(axf, res, gl.loc[k, "q4q1_baseline_q4_share"], title_for(k, cname, gl.loc[k])); g4 = g4_of(gl, k)
            s292.composition_panel(axc, tr, g4, f"four-quartile chi-square p = {g4['p']:.2g}, V = {g4['cramers_v']:.3f}", show_legend=(i == 0), label_size=6)
        fig.suptitle(f"{clabel}: mucin core enzyme microbiotypes at K = {new_ks[0]}..{new_ks[-1]} - Q4 vs Q1 forest (left; n = {int(gl.loc[keys[0], 'q4q1_n']):,} Q1+Q4 respondents, dashed = baseline Q4 share) and Q1-Q4 composition "
                     f"(right; n = {int(gl.loc[keys[0], 'four_n']):,}). Red / blue = q_BH < {ALPHA} and CMH-on-protocol p < {ALPHA}; dagger = trend q_BH < {ALPHA}; grey / * = n < {MIN_N}. K = 2..8: step 7. {SCOREABLE_NOTE}", fontsize=7, x=0.01, ha="left")
        save_figure(fig, os.path.join(OUT_DIR, f"forest_composition_{cname}_coreAllK_extended")); plt.close(fig)
        for k in keys:
            res = per[(per["clustering"] == k) & (per["contrast"] == cname)]; tr = trend[(trend["clustering"] == k) & (trend["contrast"] == cname)]; g4 = g4_of(gl, k)
            fig, ax = panel_figure((7.4, max(2.6, 0.28 * len(res) + 1.4)))
            s29.forest(ax, res, gl.loc[k, "q4q1_baseline_q4_share"], f"{clabel} Q4 vs Q1, {title_for(k, cname, gl.loc[k])}; dashed = baseline Q4 share; red / blue = q_BH < {ALPHA} and CMH p < {ALPHA}; grey = n < {MIN_N}")
            save_panel(fig, OUT_DIR, f"forest_composition_{cname}_coreAllK_extended", f"{k}_forest")
            fig, ax = panel_figure((5.4, 3.4))
            s292.composition_panel(ax, tr, g4, f"{clabel} quartile composition, {s7.pretty(k)} (n = {int(g4['n']):,}; chi-square p = {g4['p']:.2g}, V = {g4['cramers_v']:.3f}); dashed = all respondents; dagger = trend q_BH < {ALPHA}; * = n < {MIN_N}", label_size=6)
            save_panel(fig, OUT_DIR, f"forest_composition_{cname}_coreAllK_extended", f"{k}_composition")

    # 2. new K* clusterings: forest, two-tail forest, composition, t-UMAP
    if kstar_keys:
        for cname, (col, clabel) in CONTRASTS.items():
            gl = glob[glob["contrast"] == cname].set_index("clustering"); keys = [k for k in kstar_keys if k in gl.index]
            heights = [max(1.8, 0.28 * ((per["clustering"] == k) & (per["contrast"] == cname)).sum() + 1.0) for k in keys]
            fig, axes = plt.subplots(len(keys), 1, figsize=(7.4, sum(heights)), gridspec_kw={"height_ratios": heights}, constrained_layout=True)
            for ax, k in zip(np.atleast_1d(axes), keys):
                s29.forest(ax, per[(per["clustering"] == k) & (per["contrast"] == cname)], gl.loc[k, "q4q1_baseline_q4_share"], title_for(k, cname, gl.loc[k]))
            fig.suptitle(f"{clabel} Q4 vs Q1 (n = {int(gl.loc[keys[0], 'q4q1_n']):,} Q1+Q4 respondents; dashed = baseline), enzyme microbiotypes at the extended K*. Red / blue = q_BH < {ALPHA} and CMH-on-protocol p < {ALPHA}; grey = n < {MIN_N}. {SCOREABLE_NOTE}", fontsize=7, x=0.01, ha="left")
            save_figure(fig, os.path.join(OUT_DIR, f"forest_q4_vs_q1_{cname}_kstar")); plt.close(fig)
            heights = [max(1.8, 0.34 * ((trend["clustering"] == k) & (trend["contrast"] == cname)).sum() + 1.2) for k in keys]
            fig, axes = plt.subplots(len(keys), 1, figsize=(8.4, sum(heights)), gridspec_kw={"height_ratios": heights}, constrained_layout=True)
            for ax, k in zip(np.atleast_1d(axes), keys):
                s292.forest_two_tails(ax, trend[(trend["clustering"] == k) & (trend["contrast"] == cname)], f"{s7.pretty(k)}: four-quartile chi-square p = {gl.loc[k, 'four_p']:.2g}, V = {gl.loc[k, 'four_cramers_v']:.3f}")
            fig.suptitle(f"{clabel}: Q4-vs-rest (orange) and Q1-vs-rest (purple) odds ratios per enzyme microbiotype at the extended K*, n = {int(gl.loc[keys[0], 'four_n']):,} respondents (Q1-Q4). Filled = q_BH < {ALPHA}; faded = n < {MIN_N}.", fontsize=7, x=0.01, ha="left")
            save_figure(fig, os.path.join(OUT_DIR, f"forest_two_tails_{cname}_kstar")); plt.close(fig)
            fig, axes = plt.subplots(1, len(keys), figsize=(3.8 * len(keys) + 1.4, 3.6), constrained_layout=True)
            for j, (ax, k) in enumerate(zip(np.atleast_1d(axes), keys)):
                g4 = g4_of(gl, k); s292.composition_panel(ax, trend[(trend["clustering"] == k) & (trend["contrast"] == cname)], g4, f"{s7.pretty(k)}: chi-square p = {g4['p']:.2g}, V = {g4['cramers_v']:.3f}", show_legend=(j == len(keys) - 1), label_size=6)
            fig.suptitle(f"{clabel} quartile composition (Q1-Q4, within protocol) of every enzyme microbiotype at the extended K*; dashed = all respondents (n = {int(gl.loc[keys[0], 'four_n']):,}); dagger = trend q_BH < {ALPHA}; * = n < {MIN_N}. {SCOREABLE_NOTE}", fontsize=7, x=0.01, ha="left")
            save_figure(fig, os.path.join(OUT_DIR, f"composition_{cname}_kstar")); plt.close(fig)
            for k in keys:
                res = per[(per["clustering"] == k) & (per["contrast"] == cname)]; tr = trend[(trend["clustering"] == k) & (trend["contrast"] == cname)]; g4 = g4_of(gl, k)
                fig, ax = panel_figure((7.4, max(2.6, 0.28 * len(res) + 1.4))); s29.forest(ax, res, gl.loc[k, "q4q1_baseline_q4_share"], f"{clabel} Q4 vs Q1, {title_for(k, cname, gl.loc[k])}; red / blue = q_BH < {ALPHA} and CMH p < {ALPHA}"); save_panel(fig, OUT_DIR, f"forest_q4_vs_q1_{cname}_kstar", k)
                fig, ax = panel_figure((8.0, max(2.6, 0.34 * len(tr) + 1.6))); s292.forest_two_tails(ax, tr, f"{clabel}, {s7.pretty(k)}: Q4-vs-rest and Q1-vs-rest odds ratios (n = {int(g4['n']):,}; four-quartile p = {g4['p']:.2g})"); save_panel(fig, OUT_DIR, f"forest_two_tails_{cname}_kstar", k)
                fig, ax = panel_figure((5.4, 3.4)); s292.composition_panel(ax, tr, g4, f"{clabel} quartile composition of the {s7.pretty(k)} enzyme microbiotypes (n = {int(g4['n']):,}; chi-square p = {g4['p']:.2g}, V = {g4['cramers_v']:.3f}); dashed = all respondents; dagger = trend q_BH < {ALPHA}", label_size=6); save_panel(fig, OUT_DIR, f"composition_{cname}_kstar", k)
            # t-UMAP with surviving clusters
            def map_panel(ax, k):
                res = per[(per["clustering"] == k) & (per["contrast"] == cname)]; sv = res[(res["q_bh"] < ALPHA) & (res["cmh_p_ffq_protocol"] < ALPHA) & (res["n"] >= MIN_N)]; lab = emb[clusterings[k]].astype(str)
                ax.scatter(emb["tumap1"], emb["tumap2"], s=1.0, c="#d9d9d9", linewidths=0, rasterized=True); lines = []
                for r_ in sv.sort_values("odds_ratio", ascending=False).itertuples():
                    m = (lab == str(r_.cluster)).to_numpy(); colr = "#b2182b" if r_.odds_ratio > 1 else "#2166ac"
                    ax.scatter(emb.loc[m, "tumap1"], emb.loc[m, "tumap2"], s=1.2, c=colr, linewidths=0, rasterized=True)
                    ax.text(emb.loc[m, "tumap1"].median(), emb.loc[m, "tumap2"].median(), str(r_.cluster), fontsize=7, fontweight="bold", ha="center", va="center", bbox=dict(boxstyle="round,pad=0.15", fc="white", ec=colr, lw=0.6, alpha=0.9))
                    lines.append(f"{r_.cluster}: n = {int(m.sum()):,}; Q4 {100 * r_.q4_share:.1f}% / Q1 {100 * r_.q1_share:.1f}%; OR {r_.odds_ratio:.2f}, q = {r_.q_bh:.1e}")
                ax.text(0.01, 0.01, "\n".join(lines) if lines else "no cluster survives", transform=ax.transAxes, fontsize=6, va="bottom", ha="left")
                x0, x1 = emb["tumap1"].quantile([0.001, 0.999]); y0, y1 = emb["tumap2"].quantile([0.001, 0.999])
                ax.set_xlim(x0 - 0.05 * (x1 - x0), x1 + 0.05 * (x1 - x0)); ax.set_ylim(y0 - 0.25 * (y1 - y0), y1 + 0.08 * (y1 - y0)); ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel("t-UMAP 1"); ax.set_ylabel("t-UMAP 2")
                ax.set_title(f"{s7.pretty(k)}: {len(sv)} of {len(res)} clusters survive", loc="left")
                for sp in ax.spines.values():
                    sp.set_visible(True); sp.set_linewidth(0.5)
            fig, axes = plt.subplots(1, len(keys), figsize=(3.6 * len(keys), 3.7), constrained_layout=True)
            for ax, k in zip(np.atleast_1d(axes), keys):
                map_panel(ax, k)
            fig.suptitle(f"{clabel}: enzyme microbiotypes at the extended K* enriched (red) / depleted (blue) for Q4 vs Q1 (q_BH < {ALPHA}, CMH-on-protocol p < {ALPHA}) on the step-26 t-UMAP; whole clusters coloured, n = {len(emb):,}", fontsize=7, x=0.01, ha="left")
            save_figure(fig, os.path.join(OUT_DIR, f"tumap_enriched_clusters_{cname}_extended")); plt.close(fig)
            for k in keys:
                fig, ax = panel_figure((4.6, 4.4)); map_panel(ax, k); save_panel(fig, OUT_DIR, f"tumap_enriched_clusters_{cname}_extended", k)

    # 3. global V and surviving clusters by K = 2..16 (core), every contrast
    def global_panel(ax, what):
        for cname, (col, clabel) in CONTRASTS.items():
            s = survival[survival["contrast"] == cname].sort_values("K")
            if what == "v":
                ax.plot(s["K"], s["v_q4_vs_q1"], "o-", ms=3, lw=1, label=f"{clabel}: Q4 vs Q1"); ax.plot(s["K"], s["v_four_quartiles"], "s--", ms=3, lw=1, color=ax.lines[-1].get_color(), label=f"{clabel}: four quartiles")
            elif what == "p":
                ax.plot(s["K"], -np.log10(s["p_q4_vs_q1"]), "o-", ms=3, lw=1, label=f"{clabel}: Q4 vs Q1"); ax.plot(s["K"], -np.log10(s["p_four_quartiles"]), "s--", ms=3, lw=1, color=ax.lines[-1].get_color(), label=f"{clabel}: four quartiles")
            else:
                ax.plot(s["K"], s["n_surviving_bh_cmh"], "o-", ms=3, lw=1, label=f"{clabel}: BH + CMH survivors"); ax.plot(s["K"], s["n_trend_q_significant"], "s--", ms=3, lw=1, color=ax.lines[-1].get_color(), label=f"{clabel}: trend q < {ALPHA}")
        ax.axvline(K_OLD + 0.5, color="#888888", lw=0.6, ls="-."); ax.set_xticks(range(2, K_MAX + 1)); ax.set_xlabel("K (mucin core DMM components)")
        ax.set_ylabel({"v": "Cramer's V (cluster x quartile)", "p": "-log10 global chi-square p", "n": "clusters"}[what])
        if what == "p":
            ax.axhline(-np.log10(0.05), color="k", lw=0.6, ls=":")
        ax.set_title({"v": "Global association of the core enzyme clustering with the diet quartiles, K = 2..16", "p": "Global chi-square p by K (dotted = 0.05)", "n": "Clusters surviving q_BH < 0.05 + CMH-on-protocol p < 0.05, and with trend q < 0.05, by K"}[what], loc="left")
        ax.legend(frameon=False, fontsize=5.5, ncol=2)
    fig, axes = plt.subplots(1, 3, figsize=(13, 3.6), constrained_layout=True)
    for ax, w in zip(axes, ("v", "p", "n")):
        global_panel(ax, w)
    fig.suptitle(f"Mucin core enzyme microbiotypes against the diet quartiles at every K = 2..16 (K = 2..8 from step 7, K = 9..16 from this step; dash-dot = step-6 limit). {SCOREABLE_NOTE}", fontsize=7, x=0.01, ha="left")
    save_figure(fig, os.path.join(OUT_DIR, "global_by_K")); plt.close(fig)
    for w in ("v", "p", "n"):
        fig, ax = panel_figure((5.2, 3.6)); global_panel(ax, w); save_panel(fig, OUT_DIR, "global_by_K", {"v": "cramers_v", "p": "chi2_p", "n": "surviving_clusters"}[w])
    write_panels_readme(OUT_DIR, STEP)

    # --- codebook ----------------------------------------------------------------------------------------------------------------
    cb = survival.copy()
    for ccol in cb.columns:
        cb[ccol] = cb[ccol].map(lambda x: "" if (x is None or (isinstance(x, float) and np.isnan(x))) else (f"{x:.4g}" if isinstance(x, float) else str(x)))
    n_pop, n_empty = write_variable_codebook(cb, os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
                                             title=f"AGP-enzyme-analysis step 7.2 - survival of the core enzyme clusterings by K (survival_by_K.csv; one row per contrast x K), cohort {COHORT}")

    # --- report --------------------------------------------------------------------------------------------------------------------
    n_resp = {c: int(df[f"q_{c}"].isin(QS).sum()) for c in CONTRASTS}
    lines = [f"# Step 7.2 - UPF association of the enzyme microbiotypes at the extended K (cohort {COHORT})", "",
             f"Clusterings tested here: {', '.join(clusterings)} (K* clusterings: " + ", ".join(f"{k} ({'+'.join(kstar_cols[k][1])})" for k in kstar_keys) + f"; K* unchanged from step 6 and already tested in step 7: {', '.join(unchanged) or 'none'}). "
             f"Respondents with all four within-protocol quartiles: " + ", ".join(f"{CONTRASTS[c][1]} {n:,}" for c, n in n_resp.items()) + f". Statistics as step 7 (AGP steps 29 / 29.2). {SCOREABLE_NOTE}", ""]
    for cname, (col, clabel) in CONTRASTS.items():
        s = survival[survival["contrast"] == cname]
        lines += [f"## {clabel}: mucin core clusterings K = 2..16 (K <= 8 from step 7)", "", "| K | n Q1+Q4 | chi2 Q4 vs Q1 | p | V | chi2 four quartiles | p | V | clusters (n >= 30) | surviving BH + CMH | trend q < 0.05 |", "|---|---|---|---|---|---|---|---|---|---|---|"]
        for r in s.itertuples():
            lines.append(f"| {r.K} | {r.n_q1q4:,} | {r.chi2_q4_vs_q1:.1f} | {r.p_q4_vs_q1:.2g} | {r.v_q4_vs_q1:.3f} | {r.chi2_four_quartiles:.1f} | {r.p_four_quartiles:.2g} | {r.v_four_quartiles:.3f} | {r.n_clusters} ({r.n_informative}) | "
                         f"{r.n_surviving_bh_cmh}{' - ' + r.surviving_clusters if r.surviving_clusters else ''} | {r.n_trend_q_significant}{' - ' + r.trend_clusters if r.trend_clusters else ''} |")
        g = glob[(glob["contrast"] == cname) & ~glob["clustering"].str.startswith("core_")]
        if len(g):
            lines += ["", f"### {clabel}: changed broad / LPS K*", "", "| clustering | K* of | chi2 Q4 vs Q1 | p | V | chi2 four | p | V | surviving BH + CMH | trend q < 0.05 |", "|---|---|---|---|---|---|---|---|---|---|"]
            for r in g.itertuples():
                lines.append(f"| {r.clustering} | {r.k_star_criteria} | {r.q4q1_chi2:.1f} | {r.q4q1_p:.2g} | {r.q4q1_cramers_v:.3f} | {r.four_chi2:.1f} | {r.four_p:.2g} | {r.four_cramers_v:.3f} | {r.n_surviving_protocol_cmh} | {r.n_trend_q_significant} |")
        lines.append("")
    surv_new = per[(per["q_bh"] < ALPHA) & (per["cmh_p_ffq_protocol"] < ALPHA) & (per["n"] >= MIN_N)]
    lines += ["## Clusters of the new clusterings surviving BH and protocol-stratified CMH (Q4 vs Q1, n >= 30)", "", "| contrast | clustering | cluster | n | Q4 share (95% CI) | Q1 share | OR (95% CI) | q_BH | CMH OR protocol (p) | Breslow-Day p |", "|---|---|---|---|---|---|---|---|---|---|"]
    lines += [f"| {r.contrast} | {r.clustering} | {r.cluster} | {int(r.n)} | {100 * r.q4_share:.1f}% ({100 * r.q4_share_lo:.1f}-{100 * r.q4_share_hi:.1f}) | {100 * r.q1_share:.1f}% | {r.odds_ratio:.2f} ({r.or_lo:.2f}-{r.or_hi:.2f}) | {r.q_bh:.2g} | "
              f"{r.cmh_or_ffq_protocol:.2f} ({r.cmh_p_ffq_protocol:.2g}) | {r.breslow_day_p_ffq_protocol:.2g} |" for r in surv_new.itertuples()] or ["(none)"]
    tsig_new = trend[(trend["trend_q_bh"] < ALPHA) & trend["informative"]]
    lines += ["", "## Clusters of the new clusterings with a Cochran-Armitage trend q_BH < 0.05 (n >= 30)", "", "| contrast | clustering | cluster | n | % Q1 / Q2 / Q3 / Q4 | trend z | q_BH | odds per quartile step (95% CI) | Q4-vs-rest OR (q) | Q1-vs-rest OR (q) |", "|---|---|---|---|---|---|---|---|---|---|"]
    lines += [f"| {r.contrast} | {r.clustering} | {r.cluster} | {int(r.n)} | {r.pct_Q1:.0f} / {r.pct_Q2:.0f} / {r.pct_Q3:.0f} / {r.pct_Q4:.0f} | {r.trend_z:+.2f} | {r.trend_q_bh:.2g} | {r.slope_or_per_quartile:.2f} ({r.slope_or_lo:.2f}-{r.slope_or_hi:.2f}) | "
              f"{r.q4rest_or:.2f} ({r.q4rest_q_bh:.2g}) | {r.q1rest_or:.2f} ({r.q1rest_q_bh:.2g}) |" for r in tsig_new.itertuples()] or ["(none)"]
    lines += ["", f"Codebook: {n_pop} populated variables, {n_empty} empty.", "", "## Outputs", ""] + \
             [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in ["enrichment_per_cluster_extended.csv", "trend_per_cluster_extended.csv", "global_tests_extended.csv", "survival_by_K.csv", "global_by_K.png"] +
              [f"forest_composition_{c}_coreAllK_extended.png" for c in CONTRASTS] + ([f"{fx}_{c}_kstar.png" for c in CONTRASTS for fx in ("forest_q4_vs_q1", "forest_two_tails", "composition")] + [f"tumap_enriched_clusters_{c}_extended.png" for c in CONTRASTS] if kstar_keys else []) +
              ["panels/", "variable_codebook.md", "commands.sh"]]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")

    # --- notes for the docs ---------------------------------------------------------------------------------------------------------
    se = survival[survival["contrast"] == "upf_energy"].set_index("K")
    surv_e = surv[surv["contrast"] == "upf_energy"]; tsig_e = tsig[tsig["contrast"] == "upf_energy"]
    notes = [f"# notes_for_docs - {STEP} (cohort {COHORT})", "", "## README step row", "",
             f"| 7.2 | UPF association, extended K | `scp/{STEP}/main.py` (step 7 / 29 / 29.2 helpers imported) | step-6.2 assignments (core K = 9..16, changed K*), step-7 tables for K = 2..8, step-4 scores | "
             f"`metadata/{STEP}/survival_by_K.csv` (K = 2..16 x 4 contrasts), `enrichment_per_cluster_extended.csv` ({len(per)} rows), `trend_per_cluster_extended.csv`, `global_tests_extended.csv`, {4 + (8 if kstar_keys else 0) + 1} figures + panels |", "",
             "## Decisions rows", "",
             "| step-7 tables for K = 2..8 read, not recomputed | the K = 1..8 fits are identical (verified in step 6.2), so the results are the same by construction |",
             "| broad / LPS K* retested only where step 6.2 changed them | unchanged K* are already in step 7 |", "",
             "## METHODS paragraph", "",
             f"Extended K, UPF association. The step-7 procedures (Q4-vs-Q1 Fisher odds ratios with Benjamini-Hochberg and Cochran-Mantel-Haenszel adjustment, Cochran-Armitage trend across Q1-Q4, Q4-vs-rest and Q1-vs-rest "
             f"odds ratios, global chi-square and Cramer's V) were applied to the core enzyme clusterings at K = {new_ks[0]}-{new_ks[-1]} and to the broad / LPS clusterings at their step-6.2 K* where it differed from step 6, "
             f"for all four contrasts; survival across K = 2-16 was tabulated together with the step-7 results.", "",
             "## RESULTS paragraph", "",
             f"UPF % energy, core enzyme clusterings K = 2-16: global Q4-vs-Q1 Cramer's V ranged {se['v_q4_vs_q1'].min():.3f}-{se['v_q4_vs_q1'].max():.3f} (chi-square p {se['p_q4_vs_q1'].min():.2g}-{se['p_q4_vs_q1'].max():.2g}) and the four-quartile V "
             f"{se['v_four_quartiles'].min():.3f}-{se['v_four_quartiles'].max():.3f} (p {se['p_four_quartiles'].min():.2g}-{se['p_four_quartiles'].max():.2g}); " +
             (f"clusters surviving BH and CMH on protocol at any K: " + "; ".join(f"{r.clustering} {r.cluster} (n {int(r.n)}, OR {r.odds_ratio:.2f} {r.or_lo:.2f}-{r.or_hi:.2f}, q {r.q_bh:.2g}, CMH p {r.cmh_p_ffq_protocol:.2g})" for r in surv_e.itertuples()) + ". "
              if len(surv_e) else "no core cluster at any K = 2-16 survived BH and CMH on protocol. ") +
             (f"Trend q < 0.05: " + "; ".join(f"{r.clustering} {r.cluster} (z {r.trend_z:+.2f}, q {r.trend_q_bh:.2g}, {r.pct_Q1:.0f}/{r.pct_Q2:.0f}/{r.pct_Q3:.0f}/{r.pct_Q4:.0f} %)" for r in tsig_e.itertuples()) + ". " if len(tsig_e) else "No core cluster at any K showed a Cochran-Armitage trend with q < 0.05 for UPF % energy. ") +
             (f"Changed broad / LPS K*: " + "; ".join(f"{r.clustering} Q4-vs-Q1 p {r.q4q1_p:.2g} V {r.q4q1_cramers_v:.3f}, four-quartile p {r.four_p:.2g}, {int(r.n_surviving_protocol_cmh)} surviving" for r in glob[(glob['contrast'] == 'upf_energy') & ~glob['clustering'].str.startswith('core_')].itertuples()) + "." if (~glob["clustering"].str.startswith("core_")).any() else "No broad / LPS K* changed from step 6."),
             "", "## Not run", "", "Sensitivity branches noabx / noabx-all (no PICRUSt2 run)."]
    with open(os.path.join(OUT_DIR, "notes_for_docs.md"), "w") as fh:
        fh.write("\n".join(notes) + "\n")
    log_cmd(cmd_log, f"# finished in {time.time() - t0:.0f} s; panels {panel_count(OUT_DIR)}")
    cmd_log.close()
    print(f"new clusterings={list(clusterings)} surviving(all K, all contrasts)={len(surv)} upf_energy survivors={len(surv_e)} trend={len(tsig_e)} -> {OUT_DIR}/report.md")


if __name__ == "__main__":
    main()
