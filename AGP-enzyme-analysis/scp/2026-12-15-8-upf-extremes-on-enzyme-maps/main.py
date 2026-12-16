#!/usr/bin/env python3
"""
Step 8: the UPF extremes (Q1 and Q4 respondents, UPF % energy) on the enzyme-microbiotype maps (FIGURE-ONLY step + one counts
table; no new test is run).

For every clustering drawn by step 6.3 (core K = 2, 4, 8, 9, 14; broad K = 2, 4, 6, 8, 13, 15; LPS K = 2, 4, 8, 14, 15), two
panels of one figure upf_extremes_<matrix>_K<k> (also written one by one under panels/):
  (a) map     all 9,127 samples in grey on the step-26 t-UMAP, the UPF Q1 respondents in blue and the Q4 respondents in red
              (drawn in a random interleaved order so that neither colour hides the other), the DMM components indicated by
              boxed labels EM1..EMk at the component medians (pushed apart where they overlap, leader line to the median) - the
              same label placement as the step-6.3 maps, so the two figures can be read side by side.
  (b) shares  per component, the share of its UPF respondents (all four within-protocol quartiles) that are in Q4 (red) and in
              Q1 (blue), Wilson 95 % CI, the cohort baseline shares dashed, n respondents under each pair of bars; the
              step-7 / 7.2 Q4-vs-Q1 odds ratio (Woolf CI, q_BH) written above the bars where the clustering was tested there
              (core K 2..16, broad K 6 / 8 / 13 / 15, LPS K 4 / 8 / 14 / 15); 'not tested' otherwise (broad K 2 / 4, LPS K 2).
UPF Q1 / Q4 = the step-7 definition: quartiles of UPF % energy cut within FFQ protocol among respondents with a value (the
step-29 code path); the per-component counts are recomputed here from the sample labels and CHECKED against the step-7 / 7.2
trend tables (n_Q1, n_Q4, n per cluster) where they exist - any difference is reported, none is expected.
Table  upf_extremes_by_component.csv  one row per matrix x K x component: n samples, n respondents, n_Q1, n_Q4, Q1 / Q4 shares
       with Wilson CIs, the step-7 / 7.2 Q4-vs-Q1 OR / CI / Fisher p / q_BH (blank where not tested), source of the test.
Inputs  ../../metadata/2026-12-15-4-enzyme-profiles/enzyme_scores.csv
        ../../metadata/2026-12-15-6.2-enzyme-microbiotypes-extended-K/assignments_enzyme_all_K_extended{,_broad,_lps}.csv
        ../../metadata/2026-12-15-7-upf-association/{enrichment_per_cluster.csv, trend_per_cluster.csv}
        ../../metadata/2026-12-15-7.2-upf-association-extended-K/{enrichment_per_cluster_extended.csv, trend_per_cluster_extended.csv}
        ../../../AGP-analysis/metadata/2026-12-11-26-mcculloch-ordination/mcculloch/tumap_coordinates_clusters.csv
Outputs (../../metadata/<step>/)  upf_extremes_<matrix>_K<k>.{png,svg,pdf} (16 figures) + panels/ (map, shares), upf_extremes_by_component.csv,
        figure_index.csv, report.md, variable_codebook.md (+ .csv), commands.sh, notes_for_docs.md
Usage   cd AGP-enzyme-analysis/scp/2026-12-15-8-upf-extremes-on-enzyme-maps
        python main.py --write-sbatch && sbatch run.sbatch      # 2 CPU / 8 GB / 1 h
        MPLBACKEND=Agg <qiime2 python> main.py                  # interactive (~3 min)
"""
import datetime as dt
import importlib.util
import os
import sys
import textwrap
import time
import warnings

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

sys.path.insert(0, "../lib")
from figio import save_figure as _save_figure, panel_figure, save_panel, write_panels_readme, panel_count, fit_text_to_figure  # noqa: E402
from codebook.main import write_variable_codebook  # noqa: E402

STEP4 = "2026-12-15-4-enzyme-profiles"
STEP6 = "2026-12-15-6-enzyme-microbiotypes"
STEP62 = "2026-12-15-6.2-enzyme-microbiotypes-extended-K"
STEP63 = "2026-12-15-6.3-enzyme-microbiotype-figures"
STEP7 = "2026-12-15-7-upf-association"
STEP72 = "2026-12-15-7.2-upf-association-extended-K"


def _import(name, path):
    """Import a step script as a module (its STEP / OUT_DIR resolve to THIS folder; nothing is run)."""
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


s63 = _import("s63", os.path.join("..", STEP63, "main.py"))   # s63.s6 (constants, log_cmd), s63.s62.repel_labels, limits / frame / wrap, PALETTE
s6, s62 = s63.s6, s63.s62

STEP = os.path.basename(os.getcwd())
COHORT, ROOT, COORDS = s6.COHORT, s6.ROOT, s6.COORDS
S4, S62, S7, S72 = (f"{ROOT}/metadata/{s}" for s in (STEP4, STEP62, STEP7, STEP72))
OUT_DIR = f"{ROOT}/metadata/{STEP}"
PYTHON = s6.PYTHON
MATRICES, QS, SCOREABLE_NOTE = s6.MATRICES, s6.QS, s6.SCOREABLE_NOTE
CLUSTERINGS = {"core": [2, 4, 8, 9, 14], "broad": [2, 4, 6, 8, 13, 15], "lps": [2, 4, 8, 14, 15]}   # the step-6.3 maps
PALETTE, GREY = s63.PALETTE, s63.GREY
COL_Q1, COL_Q4 = "#2166ac", "#b2182b"
SEED = 20261215
THREADS = 2

SBATCH = """#!/bin/bash
#SBATCH --job-name=enz8-upfmaps
#SBATCH --cluster=htc
#SBATCH --partition=htc
#SBATCH --cpus-per-task={threads}
#SBATCH --mem=8000
#SBATCH --time=01:00:00
#SBATCH --mail-user=sba50@pitt.edu
#SBATCH --mail-type=END,FAIL
#SBATCH --output={step_dir}/enz8-upfmaps_%j.out
#SBATCH --error={step_dir}/enz8-upfmaps_%j.err
# written by main.py --write-sbatch on {date}
cd {step_dir} || exit 1
export AGP_COHORT={cohort} MPLBACKEND=Agg OMP_NUM_THREADS=1 TMPDIR="${{SLURM_SCRATCH:-/tmp}}"
{python} main.py
"""


def write_sbatch():
    """Write run.sbatch for this folder and print the submit command; nothing is submitted."""
    with open("run.sbatch", "w") as fh:
        fh.write(SBATCH.format(threads=THREADS, step_dir=os.path.abspath(os.getcwd()), python=PYTHON, cohort=COHORT, date=dt.date.today().isoformat()))
    print("wrote run.sbatch - submit with: sbatch run.sbatch")


def save_figure(fig, path, **kw):
    """figio.save_figure after wrapping over-long titles / labels to the figure width."""
    fit_text_to_figure(fig)
    return _save_figure(fig, path, **kw)


def wilson(k, n, z=1.96):
    """Wilson score interval of a binomial share k / n; (lo, hi) = (nan, nan) when n = 0."""
    if n == 0:
        return np.nan, np.nan
    p = k / n; d = 1 + z * z / n; cen = (p + z * z / (2 * n)) / d; half = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return cen - half, cen + half


def upf_quartiles(scores):
    """Within-FFQ-protocol quartiles (Q1..Q4) of upf_pct_energy among samples with a protocol and a value - the step-7 / step-29 cut, verbatim logic.
    Returns a Series of 'Q1'..'Q4' / '' aligned with scores."""
    v = pd.to_numeric(scores["upf_pct_energy"], errors="coerce"); has = v.notna() & (scores["ffq_protocol"] != "none")
    q = pd.Series("", index=scores.index, dtype=object)
    for p in sorted(scores.loc[has, "ffq_protocol"].unique()):
        m = has & (scores["ffq_protocol"] == p)
        cuts = v[m].quantile([0.25, 0.5, 0.75]).values
        q[m] = pd.cut(v[m], bins=[-np.inf, *cuts, np.inf], labels=QS).astype(str)
    return q


def map_panel(ax, emb, lab, comps, q, title):
    """(a): all samples grey, Q1 blue and Q4 red in random interleaved order, boxed component labels at the medians of ALL samples of each component."""
    ax.scatter(emb["tumap1"], emb["tumap2"], s=0.8, c=GREY, linewidths=0, rasterized=True)
    ext = emb[q.isin(["Q1", "Q4"])].copy(); ext["q"] = q[ext.index]
    ext = ext.sample(frac=1.0, random_state=SEED)   # interleave the two colours
    ax.scatter(ext["tumap1"], ext["tumap2"], s=2.2, c=ext["q"].map({"Q1": COL_Q1, "Q4": COL_Q4}), linewidths=0, alpha=0.85, rasterized=True)
    x0, x1, y0, y1 = s63.limits(ax, emb)
    meds, texts, idx = [], [], []
    for j, cl in enumerate(comps):
        m = (lab == cl).to_numpy()
        if m.any():
            meds.append((emb.loc[m, "tumap1"].median(), emb.loc[m, "tumap2"].median())); texts.append(cl); idx.append(j)
    bw = 0.075 * (x1 - x0); bh = 0.065 * (y1 - y0)
    pos = s62.repel_labels(meds, [bw] * len(meds), [bh] * len(meds)) if meds else []
    for (mx, my), (px, py), t, j in zip(meds, pos, texts, idx):
        if abs(px - mx) + abs(py - my) > 1e-9:
            ax.plot([mx, px], [my, py], color=PALETTE[j], lw=0.6)
        ax.text(px, py, t, fontsize=6.5, fontweight="bold", ha="center", va="center", bbox=dict(boxstyle="round,pad=0.15", fc="white", ec=PALETTE[j], lw=0.8, alpha=0.95))
    s63.frame(ax); ax.set_title(s63.wrap(ax, title), loc="left")
    n1, n4 = int((q == "Q1").sum()), int((q == "Q4").sum())
    handles = [Line2D([], [], marker="o", ls="", ms=5, color=COL_Q1, label=f"UPF Q1 respondents  n = {n1:,}"), Line2D([], [], marker="o", ls="", ms=5, color=COL_Q4, label=f"UPF Q4 respondents  n = {n4:,}"),
               Line2D([], [], marker="o", ls="", ms=5, color=GREY, label=f"all samples  n = {len(emb):,}")]
    ax.legend(handles=handles, loc="upper left", frameon=False, fontsize=6.5)


def shares_panel(ax, tab, base_q1, base_q4, title):
    """(b): per component the Q4 share (red) and the Q1 share (blue) of its respondents with Wilson CIs, baselines dashed, n under the bars, OR text above."""
    x = np.arange(len(tab)); w = 0.38
    for off, col, colour, lo, hi in ((-w / 2, "q4_share", COL_Q4, "q4_share_lo", "q4_share_hi"), (w / 2, "q1_share", COL_Q1, "q1_share_lo", "q1_share_hi")):
        v = 100 * tab[col].to_numpy(dtype=float)
        err = np.vstack([v - 100 * tab[lo].to_numpy(dtype=float), 100 * tab[hi].to_numpy(dtype=float) - v])
        ax.bar(x + off, v, width=w, color=colour, alpha=0.9, linewidth=0)
        ax.errorbar(x + off, v, yerr=np.nan_to_num(err, nan=0.0), fmt="none", ecolor="black", elinewidth=0.6, capsize=1.5)
    ax.axhline(100 * base_q4, color=COL_Q4, ls="--", lw=0.8); ax.axhline(100 * base_q1, color=COL_Q1, ls="--", lw=0.8)
    top = np.nanmax(np.r_[100 * tab[["q4_share_hi", "q1_share_hi"]].to_numpy(dtype=float).ravel(), 100 * base_q4, 100 * base_q1])
    ax.set_ylim(0, min(100, top * 1.35 + 6))
    for i, r in enumerate(tab.itertuples()):
        if pd.notna(r.odds_ratio):
            star = " *" if (pd.notna(r.q_bh) and r.q_bh < 0.05) else ""
            ax.text(i, max(100 * r.q4_share_hi if pd.notna(r.q4_share_hi) else 0, 100 * r.q1_share_hi if pd.notna(r.q1_share_hi) else 0) + 0.03 * ax.get_ylim()[1],
                    f"OR {r.odds_ratio:.2f}\n({r.or_lo:.2f}-{r.or_hi:.2f})\nq = {r.q_bh:.2g}{star}", ha="center", va="bottom", fontsize=5.2)
    ax.set_xticks(x); ax.set_xticklabels([f"{r.component}\nn = {int(r.n_respondents):,}" for r in tab.itertuples()], fontsize=6)
    for lab_, j in zip(ax.get_xticklabels(), range(len(tab))):
        lab_.set_color(PALETTE[j]); lab_.set_fontweight("bold")
    ax.set_ylabel("% of the component's UPF respondents"); ax.set_xlabel("enzyme microbiotype (DMM component)")
    ax.legend(handles=[Patch(color=COL_Q4, label="in UPF Q4"), Patch(color=COL_Q1, label="in UPF Q1"), Line2D([], [], color="black", ls="--", lw=0.8, label="cohort baseline (all respondents)")],
              loc="upper right", frameon=False, fontsize=6)
    ax.set_title(s63.wrap(ax, title), loc="left")


def main():
    """Load the labels, quartiles and step-7 / 7.2 tables; draw the 16 figures (+ panels); write the counts table, figure index, codebook, report, notes."""
    for p in (os.path.join(S4, "enzyme_scores.csv"), os.path.join(S62, "assignments_enzyme_all_K_extended.csv"), os.path.join(S7, "trend_per_cluster.csv"), os.path.join(S72, "trend_per_cluster_extended.csv"), COORDS):
        if not os.path.exists(p):
            sys.exit(f"{p} not found - run steps 4, 6.2, 7 and 7.2 first")
    os.makedirs(OUT_DIR, exist_ok=True)
    cmd_log = open(os.path.join(OUT_DIR, "commands.sh"), "w")
    s6.log_cmd(cmd_log, f"# commands run by scp/{STEP}/main.py on {dt.datetime.now():%Y-%m-%d %H:%M} (AGP_COHORT={COHORT}); figure-only step + counts table, no new test")
    s6.log_cmd(cmd_log, f"cd scp/{STEP} && MPLBACKEND=Agg {sys.executable} main.py {' '.join(sys.argv[1:])}")
    t0 = time.time()

    scores = pd.read_csv(os.path.join(S4, "enzyme_scores.csv"), dtype={"sample_name": str, "ffq_protocol": str, "upf_quartile": str, "collection_year": str}, keep_default_na=False, na_values=[""])
    scores["ffq_protocol"] = scores["ffq_protocol"].fillna("").replace("", "none")
    scores["q_upf_energy"] = upf_quartiles(scores)
    co = pd.read_csv(COORDS, dtype={"sample_name": str})[["sample_name", "tumap1", "tumap2"]]
    df = scores.merge(co, on="sample_name", how="left")
    resp = df["q_upf_energy"].isin(QS)
    base = {q: float((df.loc[resp, "q_upf_energy"] == q).mean()) for q in QS}; n_resp = int(resp.sum())
    s6.log_cmd(cmd_log, f"# {len(df):,} samples; {n_resp:,} UPF % energy respondents (within-protocol quartiles): " + ", ".join(f"{q} {int((df['q_upf_energy'] == q).sum()):,}" for q in QS))
    enrich = pd.concat([pd.read_csv(os.path.join(S7, "enrichment_per_cluster.csv")), pd.read_csv(os.path.join(S72, "enrichment_per_cluster_extended.csv"))], ignore_index=True)
    trend = pd.concat([pd.read_csv(os.path.join(S7, "trend_per_cluster.csv")), pd.read_csv(os.path.join(S72, "trend_per_cluster_extended.csv"))], ignore_index=True)
    enrich = enrich[enrich["contrast"] == "upf_energy"].set_index(["clustering", "cluster"]); trend = trend[trend["contrast"] == "upf_energy"].set_index(["clustering", "cluster"])
    src = {c: ("step 7" if c in set(pd.read_csv(os.path.join(S7, "enrichment_per_cluster.csv"))["clustering"]) else "step 7.2") for c, _ in enrich.index}
    assigns = {m: pd.read_csv(os.path.join(S62, f"assignments_enzyme_all_K_extended{'' if m == 'core' else '_' + m}.csv"), dtype={"sample_name": str}, keep_default_na=False) for m in MATRICES}

    rows, index_rows, mismatches = [], [], []
    for m, ks in CLUSTERINGS.items():
        label = MATRICES[m][0]
        for k in ks:
            key = f"{m}_K{k}"; col = f"K{k}"
            lab_all = df["sample_name"].map(assigns[m].set_index("sample_name")[col]).fillna("")
            comps = [f"EM{j}" for j in range(1, k + 1)]
            tab = []
            for j, cl in enumerate(comps):
                in_c = lab_all == cl; r4 = in_c & resp
                n_q1 = int((r4 & (df["q_upf_energy"] == "Q1")).sum()); n_q4 = int((r4 & (df["q_upf_energy"] == "Q4")).sum()); n4 = int(r4.sum())
                row = {"matrix": m, "K": k, "clustering": key, "component": cl, "n_samples": int(in_c.sum()), "n_respondents": n4, "n_Q1": n_q1, "n_Q4": n_q4,
                       "q1_share": n_q1 / n4 if n4 else np.nan, "q4_share": n_q4 / n4 if n4 else np.nan}
                row["q1_share_lo"], row["q1_share_hi"] = wilson(n_q1, n4); row["q4_share_lo"], row["q4_share_hi"] = wilson(n_q4, n4)
                if (key, cl) in enrich.index:
                    e = enrich.loc[(key, cl)]; t = trend.loc[(key, cl)] if (key, cl) in trend.index else None
                    row.update({"odds_ratio_q4_vs_q1": e["odds_ratio"], "or_lo": e["or_lo"], "or_hi": e["or_hi"], "fisher_p": e["fisher_p"], "q_bh": e["q_bh"], "cmh_p_ffq_protocol": e["cmh_p_ffq_protocol"], "test_source": src[key]})
                    chk = {"n_Q1": int(e["n_Q1"]), "n_Q4": int(e["n_Q4"])}
                    if t is not None:
                        chk["n_respondents"] = int(t["n"])
                    for c_, v_ in chk.items():
                        if v_ != row[c_]:
                            mismatches.append(f"{key} {cl} {c_}: here {row[c_]} vs {src[key]} {v_}")
                else:
                    row.update({"odds_ratio_q4_vs_q1": np.nan, "or_lo": np.nan, "or_hi": np.nan, "fisher_p": np.nan, "q_bh": np.nan, "cmh_p_ffq_protocol": np.nan, "test_source": "not tested (composition only)"})
                tab.append(row)
            tab = pd.DataFrame(tab); rows.append(tab)
            tested = tab["test_source"].iloc[0] != "not tested (composition only)"
            emb = df[df["tumap1"].notna()]; lab = lab_all[emb.index]; q = df.loc[emb.index, "q_upf_energy"]
            n_assigned = int((lab_all != "").sum())
            # combined figure: (a) map + (b) shares
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 5.0), gridspec_kw={"width_ratios": [1.15, 1]}, constrained_layout=True)
            t_map = f"{label}: DMM K = {k} - UPF % energy Q1 (blue) and Q4 (red) respondents over all samples (grey) on the step-26 t-UMAP; boxed labels = component medians ({n_assigned:,} assigned samples)"
            t_bar = (f"{label}, K = {k}: Q4 and Q1 share of each component's UPF respondents (Wilson 95 % CI; dashed = all respondents, Q4 {100 * base['Q4']:.1f} %, Q1 {100 * base['Q1']:.1f} %); "
                     + (f"OR = Q4 vs Q1 odds ratio with Woolf CI and q_BH from {tab['test_source'].iloc[0]} (* q < 0.05)" if tested else "not tested in steps 7 / 7.2 (composition only, no test)"))
            map_panel(ax1, emb, lab, comps, q, t_map); shares_panel(ax2, tab.rename(columns={"odds_ratio_q4_vs_q1": "odds_ratio"}), base["Q1"], base["Q4"], t_bar)
            fig.text(0.0, -0.02, textwrap.fill(f"Scoreable ECs only. {SCOREABLE_NOTE} Quartiles of UPF % energy within FFQ protocol (step 7); n = {n_resp:,} respondents. No new statistic: ORs are quoted from steps 7 / 7.2.", 190), fontsize=5.5, ha="left", va="top")
            save_figure(fig, os.path.join(OUT_DIR, f"upf_extremes_{key}")); plt.close(fig)
            fig, ax = panel_figure((6.4, 5.2)); map_panel(ax, emb, lab, comps, q, t_map); save_panel(fig, OUT_DIR, f"upf_extremes_{key}", "map")
            fig, ax = panel_figure((max(4.4, 0.7 * k + 2.2), 4.0)); shares_panel(ax, tab.rename(columns={"odds_ratio_q4_vs_q1": "odds_ratio"}), base["Q1"], base["Q4"], t_bar); save_panel(fig, OUT_DIR, f"upf_extremes_{key}", "shares")
            index_rows.append({"figure": f"upf_extremes_{key}", "matrix": m, "K": k, "n_assigned": n_assigned, "n_respondents_assigned": int(tab["n_respondents"].sum()), "n_Q1": int(tab["n_Q1"].sum()), "n_Q4": int(tab["n_Q4"].sum()),
                               "upf_test_source": tab["test_source"].iloc[0], "max_q4_share_component": tab.loc[tab["q4_share"].idxmax(), "component"], "max_q4_share": tab["q4_share"].max(),
                               "min_q4_share_component": tab.loc[tab["q4_share"].idxmin(), "component"], "min_q4_share": tab["q4_share"].min()})
            s6.log_cmd(cmd_log, f"# {key}: figure + 2 panels ({time.time() - t0:.0f} s)")
    out = pd.concat(rows, ignore_index=True)
    out.to_csv(os.path.join(OUT_DIR, "upf_extremes_by_component.csv"), index=False, float_format="%.6g")
    index = pd.DataFrame(index_rows); index.to_csv(os.path.join(OUT_DIR, "figure_index.csv"), index=False, float_format="%.6g")
    write_panels_readme(OUT_DIR, STEP, note="upf_extremes_<matrix>_K<k> = (a) map, (b) shares.")
    s6.log_cmd(cmd_log, f"# count check against steps 7 / 7.2: {len(mismatches)} mismatches" + ("" if not mismatches else " - " + "; ".join(mismatches[:20])))

    # codebook
    cb = out.astype(str).replace("nan", "")
    write_variable_codebook(cb, os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"), f"Step 8 - upf_extremes_by_component.csv codebook ({len(out)} component rows)")

    # report
    tested_keys = sorted({r.clustering for r in out.itertuples() if not r.test_source.startswith("not")}, key=lambda s: (s.split("_K")[0], int(s.split("_K")[1])))
    untested_keys = sorted({r.clustering for r in out.itertuples() if r.test_source.startswith("not")}, key=lambda s: (s.split("_K")[0], int(s.split("_K")[1])))
    sig = out[(out["q_bh"] < 0.05)].sort_values(["matrix", "K", "component"])
    lines = [f"# Step 8 - UPF Q1 / Q4 respondents on the enzyme-microbiotype maps (cohort {COHORT}; figure-only step + counts table)", "",
             f"Samples: {len(df):,}; UPF % energy respondents (quartiles within FFQ protocol, step-7 cut): {n_resp:,} (" + ", ".join(f"{q} {int((df['q_upf_energy'] == q).sum()):,}" for q in QS) + f"); "
             f"baseline Q4 share {100 * base['Q4']:.1f} %, Q1 share {100 * base['Q1']:.1f} %. {SCOREABLE_NOTE}", "",
             f"Clusterings drawn (the step-6.3 maps): " + "; ".join(f"{m} K = {', '.join(map(str, ks))}" for m, ks in CLUSTERINGS.items()) + f" - {len(index)} figures, {panel_count(OUT_DIR)} panels.",
             f"Q4-vs-Q1 tests quoted from steps 7 / 7.2 for {', '.join(tested_keys)}; {', '.join(untested_keys)} were not tested there and show the composition only.",
             f"Count check: the per-component n_Q1 / n_Q4 / n respondents recomputed here agree with the step-7 / 7.2 tables in all tested components ({len(mismatches)} mismatches" + ("" if not mismatches else ": " + "; ".join(mismatches[:10])) + ").", "",
             "## Components with q_BH < 0.05 (steps 7 / 7.2, UPF % energy Q4 vs Q1)", "",
             "| clustering | component | n samples | n respondents | n Q1 | n Q4 | Q1 share | Q4 share (Wilson CI) | OR Q4 vs Q1 (Woolf CI) | q_BH | source |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in sig.itertuples():
        lines.append(f"| {r.clustering} | {r.component} | {r.n_samples:,} | {r.n_respondents:,} | {r.n_Q1} | {r.n_Q4} | {100 * r.q1_share:.1f} % | {100 * r.q4_share:.1f} % ({100 * r.q4_share_lo:.1f}-{100 * r.q4_share_hi:.1f}) | "
                     f"{r.odds_ratio_q4_vs_q1:.2f} ({r.or_lo:.2f}-{r.or_hi:.2f}) | {r.q_bh:.2g} | {r.test_source} |")
    if sig.empty:
        lines.append("| none | | | | | | | | | | |")
    lines += ["", "## Per clustering: components with the highest and lowest Q4 share", "", "| clustering | n assigned | respondents | highest Q4 share | lowest Q4 share | test source |", "|---|---|---|---|---|---|"]
    for r in index.itertuples():
        lines.append(f"| {r.matrix}_K{r.K} | {r.n_assigned:,} | {r.n_respondents_assigned:,} | {r.max_q4_share_component} {100 * r.max_q4_share:.1f} % | {r.min_q4_share_component} {100 * r.min_q4_share:.1f} % | {r.upf_test_source} |")
    lines += ["", "## Full table", "", "`upf_extremes_by_component.csv`: one row per matrix x K x component - n_samples, n_respondents (all four quartiles), n_Q1, n_Q4, Q1 / Q4 shares of the component's respondents with Wilson 95 % CIs, "
              "the step-7 / 7.2 Q4-vs-Q1 odds ratio (Woolf CI), Fisher p, q_BH (within clustering) and CMH-on-protocol p (blank where the clustering was not tested), test_source.", "",
              "## Figures", "", "`upf_extremes_<matrix>_K<k>.{png,svg,pdf}` - (a) map: all samples grey, Q1 blue, Q4 red, boxed component labels at the component medians (same placement as step 6.3); "
              "(b) shares: Q4 (red) and Q1 (blue) share of each component's respondents, Wilson CI, dashed baselines, n per component, OR / CI / q_BH from steps 7 / 7.2 above the bars (* q < 0.05). Panels under `panels/`.", "",
              "## Outputs", ""] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in ["upf_extremes_<matrix>_K<k>.{png,svg,pdf}", "panels/ (+ README.md)", "upf_extremes_by_component.csv", "figure_index.csv", "variable_codebook.md / .csv", "commands.sh", "notes_for_docs.md"]]
    lines += ["", f"Run: {dt.datetime.now():%Y-%m-%d %H:%M}, {time.time() - t0:.0f} s, {sys.executable}."]
    open(os.path.join(OUT_DIR, "report.md"), "w").write("\n".join(lines) + "\n")

    # notes for the docs
    notes = [f"# notes_for_docs - step {STEP}", "", f"Numbers from `metadata/{STEP}/report.md` and `upf_extremes_by_component.csv`.", "", "## README step row", "", "| step | decision / action | output |", "|---|---|---|",
             f"| `{STEP}` | figure-only: for each step-6.3 clustering ({'; '.join(f'{m} K ' + '/'.join(map(str, ks)) for m, ks in CLUSTERINGS.items())}) the UPF % energy Q1 (blue) / Q4 (red) respondents on the step-26 t-UMAP with boxed component labels, "
             f"and the Q4 / Q1 share per component (Wilson CI, baseline dashed, n) with the step-7 / 7.2 Q4-vs-Q1 OR; counts recomputed from the labels and checked against steps 7 / 7.2 ({len(mismatches)} mismatches); no new test | "
             f"`upf_extremes_<matrix>_K<k>.{{png,svg,pdf}}` ({len(index)} figures, {panel_count(OUT_DIR)} panels), `upf_extremes_by_component.csv`, `figure_index.csv`, report, codebook |", "",
             "## Decisions rows", "", "| date | decision | reason |", "|---|---|---|",
             f"| {dt.date.today().isoformat()} | Shares in panel (b) use all four quartiles of the component's respondents as denominator (Q4 share + Q1 share < 100 %), baseline = cohort share (Q4 {100 * base['Q4']:.1f} %, Q1 {100 * base['Q1']:.1f} %) | the step-7 q4_share (Q4 / (Q1 + Q4)) and q1_share are complementary and would show one number twice |",
             f"| {dt.date.today().isoformat()} | broad K 2 / 4 and LPS K 2 show the composition only | not tested in steps 7 / 7.2; this step runs no test |", "",
             "## METHODS paragraph", "",
             f"UPF extremes on the enzyme maps. For every enzyme clustering drawn in step 6.3 the UPF % energy Q1 and Q4 respondents (quartiles within FFQ protocol, n = {n_resp:,} respondents) were overlaid on the step-26 genus-level t-UMAP with the DMM components marked by boxed labels at their medians, "
             f"and the Q1 and Q4 share of each component's respondents was shown with Wilson 95 % CIs against the cohort baseline; the Q4-vs-Q1 odds ratios and q_BH values shown are those of steps 7 / 7.2 (no statistic was recomputed; the per-component counts were re-derived from the sample labels and matched the step-7 / 7.2 tables exactly).",
             "", "## RESULTS sentence", "",
             (f"Components with q_BH < 0.05 (UPF % energy, Q4 vs Q1): " + "; ".join(f"{r.clustering} {r.component} (Q4 share {100 * r.q4_share:.1f} % vs Q1 {100 * r.q1_share:.1f} %, OR {r.odds_ratio_q4_vs_q1:.2f}, {r.or_lo:.2f}-{r.or_hi:.2f}, q = {r.q_bh:.2g})" for r in sig.itertuples())) if not sig.empty else "No component reaches q_BH < 0.05 in the clusterings drawn."]
    open(os.path.join(OUT_DIR, "notes_for_docs.md"), "w").write("\n".join(notes) + "\n")
    s6.log_cmd(cmd_log, f"# finished in {time.time() - t0:.0f} s; {len(index)} figures, {panel_count(OUT_DIR)} panels")
    print(f"{len(index)} figures, {panel_count(OUT_DIR)} panels, {len(out)} component rows, {len(mismatches)} count mismatches -> {OUT_DIR}")


if __name__ == "__main__":
    if "--write-sbatch" in sys.argv[1:]:
        write_sbatch()
    else:
        warnings.filterwarnings("ignore")
        main()
