#!/usr/bin/env python3
"""
Cohort comparison step 6: is immunotherapy response associated with the AGP ENZYME microbiotype a patient's stool falls in,
or with the inferred mucin-degradation / LPS enzyme scores?

Unit and labels exactly as step 2: one patient = the earliest stool (step 1), responder as the source cohort defines it (UPMC
adjuvant / advanced = PI-adjudicated labels, PRIMM Study_Clin_Response, MD Anderson deposit attributes); PRIMARY set = all
labelled patients, SENSITIVITY set = strict baseline (stool <= 0 d from treatment start). Enzyme microbiotypes and scores
come from step 5 of this project (genus-level EC inference + DM posterior; its trusted_K.csv verdict is carried next to every
estimate - K = 8 and beyond are reported but flagged as 'usable with caution' / 'needs calibration' where step 5 said so).

Groupings
  component     every component of core K = 2, 4, 8, 14; broad K = 6, 13; LPS K = 4, 14 (in component vs rest)
  upf_enriched  the step-7 UPF-enriched enzyme clusters (UPF % energy Q4 vs Q1 q_BH < 0.05: broad K6 EM6, broad K8 EM7; read from
                the step-7 enrichment table and checked against the hard-coded pair) vs rest, each and their union
Statistics
  per cohort    2 x 2 (in vs rest x R vs NR): OR with Woolf 95 % CI (0.5 added to every cell when one is 0), Fisher exact p,
                Benjamini-Hochberg q across the components of one clustering within the cohort
  pooled        logistic regression R ~ in_group + C(cohort) (statsmodels Logit; separation -> blank) over two cohort sets:
                S1 = UPMC adjuvant + UPMC advanced + PRIMM + MD Anderson 16S (every patient once; the set to quote, step-4 convention)
                and ALL5 (adds MD Anderson WGS = the same 191 patients again; completeness only); BH across the components of a clustering
  meta          DerSimonian-Laird random-effects meta-analysis of the per-cohort log OR (step-2 code, dl_meta) for the components with
                >= 3 informative cohorts (both sets), cross-checked with metafor::rma(method = "DL") through step 2's meta_check.R
  continuous    response vs the inferred mucin_core_score / mucin_broad_score / lps_score: Mann-Whitney (Wilcoxon rank-sum) per cohort
                with the median per group and the AUC (= U / (n_R n_NR)); pooled logistic R ~ z(score within cohort) + C(cohort)
                (OR per within-cohort SD) for S1 and ALL5; DL meta of the per-cohort per-SD log OR
Figures (PNG + SVG + PDF, panels/)  fig_forest_enzyme_<clustering> (one forest per component: per-cohort OR + S1 pooled logistic OR
  and DL diamond), fig_forest_upf_enriched_enzyme, fig_score_by_response (box plots per cohort x score), fig_tumap_response_enzyme_<K*>
  (responders / non-responders at their step-1 t-UMAP position over AGP coloured by enzyme component)
Inputs   ../../metadata/2026-12-15-5-assign-to-enzyme-microbiotypes/{enzyme_assignments_all_cohorts.csv, trusted_K.csv, component_shares_by_cohort.csv}
         ../../metadata/2026-12-14-1-assign-to-agp-reference/tumap_cohorts.csv
         AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/enrichment_per_cluster.csv (UPF-enriched components)
         AGP-enzyme-analysis/metadata/2026-12-15-6.2-enzyme-microbiotypes-extended-K/assignments_enzyme_all_K_extended*.csv (AGP labels for the maps)
         AGP-analysis/metadata/2026-12-11-26-mcculloch-ordination/mcculloch/tumap_coordinates_clusters.csv
         ../2026-12-14-2-response-by-microbiotype/{main.py (woolf, dl_meta), meta_check.R}
Outputs  ../../metadata/<step>/response_by_enzyme_component.csv   grouping x cohort x set: 2 x 2, OR, CI, Fisher p, q_BH, step-5 verdict
         ../../metadata/<step>/pooled_logistic_enzyme.csv         grouping x set x cohort set: OR, CI, p, q_BH (cohort fixed effect)
         ../../metadata/<step>/meta_random_effects_enzyme.csv     DL pooled OR per grouping x set x cohort set (k >= 3), metafor cross-check
         ../../metadata/<step>/score_by_response.csv              per cohort x score: medians, Mann-Whitney p, AUC; pooled per-SD OR
         ../../metadata/<step>/{report.md, variable_codebook.md, variable_codebook.csv, commands.sh, notes_for_docs.md}
Run      cd cohort-comparison/scp/2026-12-15-6-response-by-enzyme-microbiotype && python main.py --write-sbatch && sbatch run.sbatch   (2 CPU / 8 GB / 1 h)
"""
import datetime as dt
import importlib.util
import os
import subprocess
import sys
import time
import warnings

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from scipy.stats import fisher_exact, mannwhitneyu, norm
from statsmodels.stats.multitest import multipletests
import statsmodels.api as sm

STEP = os.path.basename(os.getcwd())
sys.path.insert(0, "../lib")
from codebook.main import write_variable_codebook  # noqa: E402
from figio import save_figure as _save_figure, panel_figure, save_panel, write_panels_readme, panel_count, fit_text_to_figure  # noqa: E402
try:
    from figure_style import apply_figure_style  # noqa: E402
    apply_figure_style()
except Exception:
    plt.rcParams.update({"font.size": 7, "axes.titlesize": 8, "axes.labelsize": 7, "xtick.labelsize": 6.5, "ytick.labelsize": 6.5, "legend.fontsize": 6.5,
                         "axes.spines.top": False, "axes.spines.right": False, "savefig.dpi": 300, "savefig.bbox": "tight"})
warnings.filterwarnings("ignore")


def _import(name, path):
    """Import a step script as a module (nothing is run)."""
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


c2 = _import("c2", "../2026-12-14-2-response-by-microbiotype/main.py")   # woolf, dl_meta, PAL
s5 = _import("s5", "../2026-12-15-5-assign-to-enzyme-microbiotypes/main.py")   # CLUSTERINGS, MATRIX_LABEL, MATRIX_SCORE, PALETTE, tumap helpers

OUT = f"../../metadata/{STEP}"
STEP1 = "../../metadata/2026-12-14-1-assign-to-agp-reference"
STEP5 = "../../metadata/2026-12-15-5-assign-to-enzyme-microbiotypes"
META_CHECK = "../2026-12-14-2-response-by-microbiotype/meta_check.R"
ENRICH7 = "/ix1/ddavar/AGP/AGP-enzyme-analysis/metadata/2026-12-15-7-upf-association/enrichment_per_cluster.csv"
RSCRIPT = s5.RSCRIPT
PYTHON = s5.PYTHON
CLUSTERINGS = {"core": [2, 4, 8, 14], "broad": [6, 13], "lps": [4, 14]}
UPF_ENRICHED = [("broad_K6", "EM6"), ("broad_K8", "EM7")]
MAP_KEYS = ["core_K8", "broad_K6", "lps_K4"]
COHORTS = s5.COHORT_ORDER
SETS = {"S1": ["UPMC-adjuvant", "UPMC-advanced", "PRIMM", "MDAnderson-16S"], "ALL5": COHORTS}
PAL = c2.PAL
COL_R, COL_NR = "#1b7837", "#762a83"
MIN_K_META = 3
THREADS = 2

SBATCH = """#!/bin/bash
#SBATCH --job-name=cc6-enzresp
#SBATCH --cluster=htc
#SBATCH --partition=htc
#SBATCH --cpus-per-task={threads}
#SBATCH --mem=8000
#SBATCH --time=01:00:00
#SBATCH --mail-user=sba50@pitt.edu
#SBATCH --mail-type=END,FAIL
#SBATCH --output={step_dir}/cc6-enzresp_%j.out
#SBATCH --error={step_dir}/cc6-enzresp_%j.err
# written by main.py --write-sbatch on {date}
cd {step_dir} || exit 1
export MPLBACKEND=Agg OMP_NUM_THREADS=1 TMPDIR="${{SLURM_SCRATCH:-/tmp}}"
{python} main.py
"""


def write_sbatch():
    """Write run.sbatch for this folder and print the submit command; nothing is submitted."""
    with open("run.sbatch", "w") as fh:
        fh.write(SBATCH.format(threads=THREADS, step_dir=os.path.abspath(os.getcwd()), python=PYTHON, date=dt.date.today().isoformat()))
    print("wrote run.sbatch - submit with: sbatch run.sbatch")


def save_figure(fig, path, **kw):
    """figio.save_figure after wrapping over-long titles / labels to the figure width."""
    fit_text_to_figure(fig)
    return _save_figure(fig, path, **kw)


def bh(p):
    """Benjamini-Hochberg q-values of a Series (NaN kept as NaN)."""
    q = pd.Series(np.nan, index=p.index); ok = p.notna()
    if ok.sum():
        q[ok] = multipletests(p[ok], method="fdr_bh")[1]
    return q


def two_by_two(sub, grp):
    """Counts (R_in, NR_in, R_out, NR_out) of the labelled rows `sub` (column R = 1 / 0) split by the boolean Series `grp`."""
    g = grp.loc[sub.index].astype(bool)
    return int((g & (sub["R"] == 1)).sum()), int((g & (sub["R"] == 0)).sum()), int((~g & (sub["R"] == 1)).sum()), int((~g & (sub["R"] == 0)).sum())


def logit_or(y, x, cohort):
    """Logistic regression y ~ x + C(cohort): (OR, lo, hi, p, n, converged); NaNs when the fit fails or separates (|beta| > 10 or SE > 10)."""
    X = pd.get_dummies(pd.Series(cohort, index=y.index).astype(str), drop_first=True).astype(float)
    X.insert(0, "x", np.asarray(x, dtype=float)); X = sm.add_constant(X)
    try:
        f = sm.Logit(np.asarray(y, dtype=float), X.to_numpy()).fit(disp=0, maxiter=200)
        b, se = float(f.params[1]), float(f.bse[1])
        if not (np.isfinite(b) and np.isfinite(se)) or abs(b) > 10 or se > 10:
            return np.nan, np.nan, np.nan, np.nan, len(y), False
        return float(np.exp(b)), float(np.exp(b - 1.96 * se)), float(np.exp(b + 1.96 * se)), float(2 * norm.sf(abs(b / se))), len(y), True
    except Exception:
        return np.nan, np.nan, np.nan, np.nan, len(y), False


def forest(ax, g_per, g_pool, g_meta, title, xlab="odds ratio of response, in group vs rest (log scale)"):
    """Forest plot: one row per cohort (OR, Woolf CI, square ~ n, R/n in vs out), then the S1 pooled-logistic OR (circle) and the S1 DL diamond."""
    items = [(co, g_per[g_per["cohort"] == co].iloc[0] if (g_per["cohort"] == co).any() else None) for co in COHORTS]
    y = np.arange(len(items) + 2)[::-1]; ylab = []
    for yi, (co, r) in zip(y[:-2], items):
        if r is None or (r["R_in"] + r["NR_in"]) == 0:
            ylab.append(f"{co}\nno patient in group"); continue
        ylab.append(f"{co}\n{int(r['R_in'])}/{int(r['R_in'] + r['NR_in'])} vs {int(r['R_out'])}/{int(r['R_out'] + r['NR_out'])}")
        if not r["informative"]:
            ax.text(1, yi, "all patients in group", fontsize=6, color="#777777", ha="center", va="center"); continue
        lo, hi = max(r["or_lo"], 0.011), min(r["or_hi"], 90)
        ax.plot([lo, hi], [yi, yi], color=PAL.get(co, "#333"), lw=1)
        if r["or_lo"] < 0.011: ax.plot(0.011, yi, "<", color=PAL.get(co, "#333"), ms=3)
        if r["or_hi"] > 90: ax.plot(90, yi, ">", color=PAL.get(co, "#333"), ms=3)
        ax.plot(r["odds_ratio"], yi, "s", color=PAL.get(co, "#333"), ms=3 + 5 * np.sqrt(r["n"] / 161))
    if len(g_pool) and pd.notna(g_pool.iloc[0]["odds_ratio"]):
        p = g_pool.iloc[0]
        ax.plot([max(p["or_lo"], 0.011), min(p["or_hi"], 90)], [y[-2], y[-2]], color="black", lw=1); ax.plot(p["odds_ratio"], y[-2], "o", color="black", ms=4)
        ylab.append(f"S1 pooled logistic (cohort FE), n = {int(p['n'])}\nOR {p['odds_ratio']:.2f} ({p['or_lo']:.2f}-{p['or_hi']:.2f}), p = {p['p']:.2g}")
    else:
        ylab.append("S1 pooled logistic\nnot estimable")
    if len(g_meta) and g_meta.iloc[0].get("k", 0) >= MIN_K_META:
        m = g_meta.iloc[0]
        ax.fill([max(m["lo"], 0.011), m["pooled"], min(m["hi"], 90), m["pooled"]], [y[-1], y[-1] + 0.3, y[-1], y[-1] - 0.3], color="black")
        ylab.append(f"S1 DL random effects (k = {int(m['k'])})\nOR {m['pooled']:.2f} ({m['lo']:.2f}-{m['hi']:.2f}), I2 {100 * m['I2']:.0f} %")
    else:
        ylab.append(f"S1 DL random effects\nnot estimable (< {MIN_K_META} informative cohorts)")
    ax.axvline(1, color="#999999", lw=0.6, ls="--"); ax.set_xscale("log"); ax.set_xlim(0.01, 100)
    ax.set_xticks([0.01, 0.1, 1, 10, 100]); ax.set_xticklabels(["0.01", "0.1", "1", "10", "100"])
    ax.set_yticks(y); ax.set_yticklabels(ylab, fontsize=6); ax.set_ylim(-0.7, len(items) + 1.7); ax.set_title(title, loc="left"); ax.set_xlabel(xlab)


def main():
    """Load the step-5 assignments, build the groupings, compute the per-cohort / pooled / meta statistics and the score tests, draw, report."""
    os.makedirs(OUT, exist_ok=True)
    cmd_log = open(os.path.join(OUT, "commands.sh"), "w")
    s5.log_cmd(cmd_log, f"# commands run by scp/{STEP}/main.py on {dt.datetime.now():%Y-%m-%d %H:%M}")
    s5.log_cmd(cmd_log, f"cd scp/{STEP} && MPLBACKEND=Agg {sys.executable} main.py {' '.join(sys.argv[1:])}")
    t0 = time.time()
    A = pd.read_csv(os.path.join(STEP5, "enzyme_assignments_all_cohorts.csv"), dtype=str, keep_default_na=False).set_index("sample_id")
    for col in list(s5.MATRIX_SCORE.values()) + ["coverage"] + [c for c in A.columns if c.startswith("pmax_")]:
        A[col] = pd.to_numeric(A[col], errors="coerce")
    trusted = pd.read_csv(os.path.join(STEP5, "trusted_K.csv")).set_index("clustering")["verdict"].to_dict()
    lab = A[A["responder"].isin(["0", "1"])].copy(); lab["R"] = (lab["responder"] == "1").astype(int)
    sets_pat = {"all_labelled": pd.Series(True, index=lab.index), "strict_baseline": lab["baseline_strict"] == "1"}
    counts = lab.groupby("cohort")["R"].agg(["size", "sum"])
    s5.log_cmd(cmd_log, "# labelled patients per cohort (n, R): " + "; ".join(f"{co} {int(counts.loc[co, 'size'])} ({int(counts.loc[co, 'sum'])} R)" for co in COHORTS if co in counts.index))
    # UPF-enriched components from the step-7 table (check against the hard-coded pair)
    e7 = pd.read_csv(ENRICH7); e7 = e7[(e7["contrast"] == "upf_energy") & (e7["q_bh"] < 0.05) & (e7["odds_ratio"] > 1)]
    found = sorted(zip(e7["clustering"], e7["cluster"]))
    s5.log_cmd(cmd_log, f"# step-7 UPF-enriched enzyme clusters (q_BH < 0.05, OR > 1): {found}; hard-coded: {sorted(UPF_ENRICHED)}; identical: {found == sorted(UPF_ENRICHED)}")

    # ---- groupings ----
    G = {}   # gid -> (family, clustering, label, boolean Series over lab)
    for m, ks in CLUSTERINGS.items():
        for k in ks:
            key = f"{m}_K{k}"
            for j in range(1, k + 1):
                G[f"{key}_EM{j}"] = ("component", key, f"{s5.MATRIX_LABEL[m].split(' (')[0]} K = {k} EM{j}", lab[f"em_{key}"] == f"EM{j}")
    for key, cl in UPF_ENRICHED:
        G[f"upf_enriched_{key}_{cl}"] = ("upf_enriched", "upf_enriched", f"UPF-enriched enzyme cluster {key} {cl} (step 7)", lab[f"em_{key}"] == cl)
    G["upf_enriched_union"] = ("upf_enriched", "upf_enriched", "UPF-enriched enzyme clusters (union of " + " + ".join(f"{k} {c}" for k, c in UPF_ENRICHED) + ")", np.logical_or.reduce([lab[f"em_{k}"] == c for k, c in UPF_ENRICHED]))
    G["upf_enriched_union"] = G["upf_enriched_union"][:3] + (pd.Series(G["upf_enriched_union"][3], index=lab.index),)

    # ---- per cohort 2 x 2 ----
    rows = []
    for gid, (fam, key, glabel, grp) in G.items():
        for sname, smask in sets_pat.items():
            for co in COHORTS:
                sub = lab[smask & (lab["cohort"] == co) & (lab[f"em_{key if fam == 'component' else 'broad_K6'}"] != "")]
                if len(sub) == 0:
                    continue
                a, b, c_, d = two_by_two(sub, grp)
                base = dict(grouping=gid, family=fam, clustering=key, label=glabel, set=sname, cohort=co, n=len(sub), R_in=a, NR_in=b, R_out=c_, NR_out=d, step5_verdict=trusted.get(key, "n/a (two clusterings)"))
                if (a + b) == 0 or (c_ + d) == 0:
                    rows.append({**base, "odds_ratio": np.nan, "or_lo": np.nan, "or_hi": np.nan, "log_or": np.nan, "se_log_or": np.nan, "fisher_p": np.nan, "informative": False}); continue
                o, lo, hi, lor, se = c2.woolf(a, b, c_, d)
                rows.append({**base, "odds_ratio": o, "or_lo": lo, "or_hi": hi, "log_or": lor, "se_log_or": se, "fisher_p": fisher_exact([[a, b], [c_, d]])[1], "informative": True})
    per = pd.DataFrame(rows)
    per["q_bh_within_clustering"] = per.groupby(["clustering", "set", "cohort"])["fisher_p"].transform(bh)
    per.to_csv(os.path.join(OUT, "response_by_enzyme_component.csv"), index=False, float_format="%.6g")

    # ---- pooled logistic with cohort fixed effect ----
    prow = []
    for gid, (fam, key, glabel, grp) in G.items():
        for sname, smask in sets_pat.items():
            for cs, members in SETS.items():
                sub = lab[smask & lab["cohort"].isin(members) & (lab[f"em_{key if fam == 'component' else 'broad_K6'}"] != "")]
                if len(sub) < 10 or sub["cohort"].nunique() < 2 or grp.loc[sub.index].sum() == 0 or (~grp.loc[sub.index].astype(bool)).sum() == 0:
                    prow.append(dict(grouping=gid, family=fam, clustering=key, label=glabel, set=sname, cohort_set=cs, n=len(sub), n_in=int(grp.loc[sub.index].sum()), odds_ratio=np.nan, or_lo=np.nan, or_hi=np.nan, p=np.nan, converged=False)); continue
                o, lo, hi, p, n, conv = logit_or(sub["R"], grp.loc[sub.index].astype(float), sub["cohort"])
                prow.append(dict(grouping=gid, family=fam, clustering=key, label=glabel, set=sname, cohort_set=cs, n=n, n_in=int(grp.loc[sub.index].sum()), odds_ratio=o, or_lo=lo, or_hi=hi, p=p, converged=conv))
    pool = pd.DataFrame(prow); pool["q_bh_within_clustering"] = pool.groupby(["clustering", "set", "cohort_set"])["p"].transform(bh)
    pool["step5_verdict"] = pool["clustering"].map(lambda k: trusted.get(k, "n/a (two clusterings)"))
    pool.to_csv(os.path.join(OUT, "pooled_logistic_enzyme.csv"), index=False, float_format="%.6g")

    # ---- DL meta (k >= 3 informative cohorts) ----
    mrows = []
    for (gid, sname), g in per.groupby(["grouping", "set"], sort=False):
        for cs, members in SETS.items():
            gi = g[g["informative"] & g["cohort"].isin(members)]
            base = dict(grouping=gid, family=g["family"].iloc[0], clustering=g["clustering"].iloc[0], label=g["label"].iloc[0], set=sname, cohort_set=cs, cohorts=";".join(gi["cohort"]), k=len(gi),
                        n_total=int(gi["n"].sum()), R_in=int(gi["R_in"].sum()), NR_in=int(gi["NR_in"].sum()), R_out=int(gi["R_out"].sum()), NR_out=int(gi["NR_out"].sum()), step5_verdict=trusted.get(g["clustering"].iloc[0], "n/a (two clusterings)"))
            if len(gi) < MIN_K_META:
                mrows.append({**base, "estimable": False}); continue
            m = c2.dl_meta(gi["log_or"], gi["se_log_or"] ** 2); m.pop("k")
            mrows.append({**base, "estimable": True, **m})
    meta = pd.DataFrame(mrows)
    # metafor cross-check (step 2's script; input = informative rows, grouping id carries the cohort set)
    chk = []
    for cs, members in SETS.items():
        d = per[per["informative"] & per["cohort"].isin(members)][["grouping", "set", "cohort", "R_in", "NR_in", "R_out", "NR_out"]].copy()
        d["grouping"] = d["grouping"] + "|" + cs; chk.append(d)
    chk = pd.concat(chk); chk = chk[chk.groupby(["grouping", "set"])["cohort"].transform("size") >= MIN_K_META]
    chk.to_csv(os.path.join(OUT, "work_meta_check_input.csv"), index=False)
    cmd = [RSCRIPT, META_CHECK, os.path.join(OUT, "work_meta_check_input.csv"), os.path.join(OUT, "work_meta_check_output.csv")]
    s5.log_cmd(cmd_log, " ".join(cmd))
    r = subprocess.run(cmd, capture_output=True, text=True)
    max_diff = np.nan
    if r.returncode == 0 and os.path.exists(os.path.join(OUT, "work_meta_check_output.csv")):
        mc = pd.read_csv(os.path.join(OUT, "work_meta_check_output.csv"))
        mc[["grouping", "cohort_set"]] = mc["grouping"].str.split("|", expand=True)
        meta = meta.merge(mc[["grouping", "set", "cohort_set", "pooled_log"]].rename(columns={"pooled_log": "metafor_pooled_log"}), on=["grouping", "set", "cohort_set"], how="left")
        meta["abs_diff_pooled_log_vs_metafor"] = (meta["pooled_log"] - meta["metafor_pooled_log"]).abs(); max_diff = float(meta["abs_diff_pooled_log_vs_metafor"].max())
        s5.log_cmd(cmd_log, f"# metafor cross-check: max |pooled logOR hand-coded - metafor| = {max_diff:.2e}")
    else:
        s5.log_cmd(cmd_log, f"# metafor cross-check FAILED (rc {r.returncode}): {r.stderr[-500:]}")
    meta.to_csv(os.path.join(OUT, "meta_random_effects_enzyme.csv"), index=False, float_format="%.6g")

    # ---- continuous scores ----
    srows = []
    for score in s5.MATRIX_SCORE.values():
        for sname, smask in sets_pat.items():
            ys, vs = [], []
            for co in COHORTS:
                sub = lab[smask & (lab["cohort"] == co) & lab[score].notna()]
                if len(sub) < 5 or sub["R"].nunique() < 2:
                    continue
                xr, xn = sub.loc[sub["R"] == 1, score], sub.loc[sub["R"] == 0, score]
                U, p = mannwhitneyu(xr, xn, alternative="two-sided")
                z = (sub[score] - sub[score].mean()) / sub[score].std(ddof=1)
                try:
                    f = sm.Logit(sub["R"].to_numpy(dtype=float), sm.add_constant(z.to_numpy())).fit(disp=0); b, se = float(f.params[1]), float(f.bse[1])
                except Exception:
                    b, se = np.nan, np.nan
                srows.append(dict(score=score, set=sname, cohort=co, n=len(sub), n_R=len(xr), n_NR=len(xn), median_R=float(xr.median()), median_NR=float(xn.median()), auc_R_higher=float(U / (len(xr) * len(xn))),
                                  mannwhitney_p=float(p), or_per_sd=np.exp(b), or_per_sd_lo=np.exp(b - 1.96 * se), or_per_sd_hi=np.exp(b + 1.96 * se), p_logistic=2 * norm.sf(abs(b / se)) if se == se else np.nan))
                if se == se and np.isfinite(se) and se < 10:
                    ys.append((co, b, se ** 2))
            for cs, members in SETS.items():
                sub = lab[smask & lab["cohort"].isin(members) & lab[score].notna()]
                z = sub.groupby("cohort")[score].transform(lambda s: (s - s.mean()) / s.std(ddof=1))
                o, lo, hi, p, n, conv = logit_or(sub["R"], z, sub["cohort"]) if len(sub) >= 10 and sub["cohort"].nunique() >= 2 else (np.nan,) * 4 + (len(sub), False)
                yy = [(b, v) for co, b, v in ys if co in members]
                m = c2.dl_meta([b for b, v in yy], [v for b, v in yy]) if len(yy) >= 2 else None
                srows.append(dict(score=score, set=sname, cohort=f"pooled {cs} (logistic, cohort FE)", n=n, or_per_sd=o, or_per_sd_lo=lo, or_per_sd_hi=hi, p_logistic=p,
                                  dl_or_per_sd=m["pooled"] if m else np.nan, dl_lo=m["lo"] if m else np.nan, dl_hi=m["hi"] if m else np.nan, dl_p=m["p"] if m else np.nan, dl_k=len(yy), dl_I2=m["I2"] if m else np.nan))
    sc = pd.DataFrame(srows); sc.to_csv(os.path.join(OUT, "score_by_response.csv"), index=False, float_format="%.6g")

    # ---- figures ----
    for m, ks in CLUSTERINGS.items():
        for k in ks:
            key = f"{m}_K{k}"; ids = [f"{key}_EM{j}" for j in range(1, k + 1)]
            ncol = 2; nrow = int(np.ceil(len(ids) / ncol))
            fig, axes = plt.subplots(nrow, ncol, figsize=(5.4 * ncol, 2.1 * nrow + 0.6), squeeze=False)
            for ax, gid in zip(axes.flat, ids):
                cl = gid.split("_")[-1]
                forest(ax, per[(per["grouping"] == gid) & (per["set"] == "all_labelled")], pool[(pool["grouping"] == gid) & (pool["set"] == "all_labelled") & (pool["cohort_set"] == "S1")],
                       meta[(meta["grouping"] == gid) & (meta["set"] == "all_labelled") & (meta["cohort_set"] == "S1")], f"{cl}: in component vs rest (R/n in vs out)")
            for ax in axes.flat[len(ids):]:
                ax.axis("off")
            fig.suptitle(f"Responder odds by enzyme microbiotype, {s5.MATRIX_LABEL[m]}, DMM K = {k} (step-5 verdict: {trusted.get(key, '')}); all labelled patients, one earliest stool each", x=0.01, ha="left", fontsize=8)
            fig.tight_layout(rect=(0, 0, 1, 0.97)); save_figure(fig, os.path.join(OUT, f"fig_forest_enzyme_{key}")); plt.close(fig)
            for gid in ids:
                cl = gid.split("_")[-1]; figp, axp = panel_figure((5.6, 3.0))
                forest(axp, per[(per["grouping"] == gid) & (per["set"] == "all_labelled")], pool[(pool["grouping"] == gid) & (pool["set"] == "all_labelled") & (pool["cohort_set"] == "S1")],
                       meta[(meta["grouping"] == gid) & (meta["set"] == "all_labelled") & (meta["cohort_set"] == "S1")], f"Responder odds in enzyme microbiotype {cl} vs the rest ({s5.MATRIX_LABEL[m]}, K = {k}; step-5 verdict {trusted.get(key, '')})")
                save_panel(figp, OUT, f"fig_forest_enzyme_{key}", cl)
    upf_ids = [g for g in G if G[g][0] == "upf_enriched"]
    fig, axes = plt.subplots(1, len(upf_ids), figsize=(5.4 * len(upf_ids), 2.9), squeeze=False)
    for ax, gid in zip(axes.flat, upf_ids):
        forest(ax, per[(per["grouping"] == gid) & (per["set"] == "all_labelled")], pool[(pool["grouping"] == gid) & (pool["set"] == "all_labelled") & (pool["cohort_set"] == "S1")],
               meta[(meta["grouping"] == gid) & (meta["set"] == "all_labelled") & (meta["cohort_set"] == "S1")], G[gid][2])
        figp, axp = panel_figure((5.6, 3.0)); forest(axp, per[(per["grouping"] == gid) & (per["set"] == "all_labelled")], pool[(pool["grouping"] == gid) & (pool["set"] == "all_labelled") & (pool["cohort_set"] == "S1")],
                                                 meta[(meta["grouping"] == gid) & (meta["set"] == "all_labelled") & (meta["cohort_set"] == "S1")], f"Responder odds: {G[gid][2]} vs rest"); save_panel(figp, OUT, "fig_forest_upf_enriched_enzyme", gid)
    fig.suptitle("Responder odds in the UPF-enriched enzyme clusters of step 7 (UPF % energy Q4 vs Q1 q_BH < 0.05) vs the rest; all labelled patients", x=0.01, ha="left", fontsize=8)
    fig.tight_layout(rect=(0, 0, 1, 0.95)); save_figure(fig, os.path.join(OUT, "fig_forest_upf_enriched_enzyme")); plt.close(fig)
    # score by response
    scores = list(s5.MATRIX_SCORE.values()); cohorts_present = [co for co in COHORTS if co in set(lab["cohort"])]

    def score_panel(ax, score, title):
        """Box plots of one inferred score by response per cohort (R green, NR purple), Mann-Whitney p and AUC above."""
        pos, data, cols = [], [], []
        for i, co in enumerate(cohorts_present):
            sub = lab[(lab["cohort"] == co) & lab[score].notna()]
            for off, rr, colr in ((-0.18, 1, COL_R), (0.18, 0, COL_NR)):
                pos.append(i + off); data.append(sub.loc[sub["R"] == rr, score].to_numpy()); cols.append(colr)
        bp = ax.boxplot(data, positions=pos, widths=0.3, showfliers=False, patch_artist=True)
        for patch, colr in zip(bp["boxes"], cols):
            patch.set_facecolor(colr); patch.set_alpha(0.6); patch.set_linewidth(0.6)
        y0, y1 = ax.get_ylim(); ax.set_ylim(y0, y1 + 0.28 * (y1 - y0))
        for i, co in enumerate(cohorts_present):
            r = sc[(sc["score"] == score) & (sc["set"] == "all_labelled") & (sc["cohort"] == co)]
            if len(r):
                r = r.iloc[0]; ax.text(i, ax.get_ylim()[1], f"p = {r['mannwhitney_p']:.2g}\nAUC {r['auc_R_higher']:.2f}\n{int(r['n_R'])} R / {int(r['n_NR'])} NR", ha="center", va="top", fontsize=5.5)
        ax.set_xticks(range(len(cohorts_present))); ax.set_xticklabels(cohorts_present, rotation=20, ha="right", fontsize=6)
        ax.set_ylabel(f"{score} (ppm of inferred total EC copies)"); ax.set_title(title, loc="left")
        ax.legend(handles=[Line2D([], [], color=COL_R, lw=5, alpha=0.6, label="responders"), Line2D([], [], color=COL_NR, lw=5, alpha=0.6, label="non-responders")], frameon=False, fontsize=6, loc="lower right")
    fig, axes = plt.subplots(1, 3, figsize=(13.5, 3.8), constrained_layout=True)
    for ax, score in zip(axes, scores):
        pr = sc[(sc["score"] == score) & (sc["set"] == "all_labelled") & (sc["cohort"] == "pooled S1 (logistic, cohort FE)")].iloc[0]
        ttl = f"{score}\nS1 pooled OR per within-cohort SD {pr['or_per_sd']:.2f} ({pr['or_per_sd_lo']:.2f}-{pr['or_per_sd_hi']:.2f}), p = {pr['p_logistic']:.2g}"
        score_panel(ax, score, ttl); figp, axp = panel_figure((5.0, 3.8)); score_panel(axp, score, ttl); save_panel(figp, OUT, "fig_score_by_response", score)
    fig.suptitle("Inferred enzyme scores (step 5, genus-level EC inference) by immunotherapy response; Mann-Whitney per cohort, AUC = probability that a responder scores higher; all labelled patients", x=0.01, ha="left", fontsize=7)
    save_figure(fig, os.path.join(OUT, "fig_score_by_response")); plt.close(fig)
    # t-UMAP responders / non-responders over the enzyme map
    coords = pd.read_csv(s5.COORDS, dtype={"sample_name": str}).set_index("sample_name")[["tumap1", "tumap2"]]
    tum = pd.read_csv(os.path.join(STEP1, "tumap_cohorts.csv"), dtype={"sample_id": str}).set_index("sample_id")
    for key in MAP_KEYS:
        m, k = key.split("_K"); k = int(k)
        agp_lab = pd.read_csv(os.path.join(s5.S62, f"assignments_enzyme_all_K_extended{'' if m == 'core' else '_' + m}.csv"), dtype=str, keep_default_na=False).set_index("sample_name")[f"K{k}"].reindex(coords.index).fillna("")

        def resp_panel(ax, co, title):
            """One cohort: AGP faint in its enzyme components (boxed labels), responders green and non-responders purple at their step-1 t-UMAP position."""
            sub = lab[lab["cohort"] == co]; xy = tum.reindex(sub.index)[["tumap1", "tumap2"]].astype(float); ok = xy["tumap1"].notna()
            s5.tumap_cohort_panel(ax, coords, agp_lab, xy[ok].iloc[0:0], pd.Series([], dtype=str), k, title)
            ax.get_legend().remove()
            for rr, colr, name in ((0, COL_NR, "non-responder"), (1, COL_R, "responder")):
                mm = ok & (sub["R"] == rr)
                ax.scatter(xy.loc[mm, "tumap1"], xy.loc[mm, "tumap2"], s=14, c=colr, edgecolors="black", linewidths=0.3, label=f"{name} n = {int(mm.sum())}")
            ax.legend(frameon=False, fontsize=6, loc="upper left")
        fig, axes = plt.subplots(1, len(cohorts_present), figsize=(3.4 * len(cohorts_present), 3.5), constrained_layout=True)
        for ax, co in zip(np.atleast_1d(axes), cohorts_present):
            resp_panel(ax, co, co); figp, axp = panel_figure((4.4, 3.6)); resp_panel(axp, co, f"{co} on the {s5.MATRIX_LABEL[m].split(' (')[0]} K = {k} enzyme map"); save_panel(figp, OUT, f"fig_tumap_response_enzyme_{key}", co)
        fig.suptitle(f"Responders (green) and non-responders (purple) at their step-1 t-UMAP position over AGP coloured by enzyme microbiotype ({s5.MATRIX_LABEL[m]}, K = {k}; boxed labels = AGP component medians)", x=0.01, ha="left", fontsize=7)
        save_figure(fig, os.path.join(OUT, f"fig_tumap_response_enzyme_{key}")); plt.close(fig)
    write_panels_readme(OUT, STEP)

    # ---- report ----
    def fmt_or(r):
        """'OR (lo-hi)' or 'n.e.'."""
        return f"{r['odds_ratio']:.2f} ({r['or_lo']:.2f}-{r['or_hi']:.2f})" if pd.notna(r["odds_ratio"]) else "n.e."
    nominal = per[(per["set"] == "all_labelled") & (per["fisher_p"] < 0.05)]
    pool_s1 = pool[(pool["set"] == "all_labelled") & (pool["cohort_set"] == "S1")]
    meta_s1 = meta[(meta["set"] == "all_labelled") & (meta["cohort_set"] == "S1") & (meta["estimable"] == True)]
    lines = [f"# Cohort comparison step 6 - response by enzyme microbiotype and by inferred enzyme score", "",
             "Labelled patients (all labelled set, one earliest stool each): " + "; ".join(f"{co} {int(counts.loc[co, 'size'])} ({int(counts.loc[co, 'sum'])} R / {int(counts.loc[co, 'size'] - counts.loc[co, 'sum'])} NR)" for co in COHORTS if co in counts.index) + f"; strict-baseline set {int(sets_pat['strict_baseline'].sum())} patients.",
             f"Cohort sets: S1 = {' + '.join(SETS['S1'])} (every patient once; the set to quote); ALL5 adds MDAnderson-WGS (the same 191 MD Anderson patients a second time; completeness only). Clusterings: " + "; ".join(f"{m} K = {', '.join(map(str, ks))}" for m, ks in CLUSTERINGS.items()) + ". "
             f"Step-5 verdicts: " + ", ".join(f"{k} {v}" for k, v in trusted.items()) + f". UPF-enriched enzyme clusters (step 7): {', '.join(f'{k} {c}' for k, c in UPF_ENRICHED)} (table check identical: {found == sorted(UPF_ENRICHED)}).",
             f"Metafor cross-check of the DL pooling: max |difference in pooled log OR| = {max_diff:.2e}.", "",
             "## Per-cohort tables with Fisher p < 0.05 (all labelled set; q_BH within clustering and cohort)", "",
             "| grouping | cohort | R/n in | R/n out | OR (Woolf CI) | Fisher p | q_BH | step-5 verdict |", "|---|---|---|---|---|---|---|---|"]
    for r in nominal.itertuples():
        lines.append(f"| {r.grouping} | {r.cohort} | {r.R_in}/{r.R_in + r.NR_in} | {r.R_out}/{r.R_out + r.NR_out} | {r.odds_ratio:.2f} ({r.or_lo:.2f}-{r.or_hi:.2f}) | {r.fisher_p:.3g} | {r.q_bh_within_clustering:.2g} | {r.step5_verdict} |")
    if nominal.empty:
        lines.append("| none | | | | | | | |")
    lines += ["", "## S1 pooled logistic regression (R ~ in group + cohort), all labelled set", "", "| grouping | n | n in | OR (95 % CI) | p | q_BH within clustering | DL pooled OR (k) | I2 | step-5 verdict |", "|---|---|---|---|---|---|---|---|---|"]
    for r in pool_s1.itertuples():
        mm = meta_s1[meta_s1["grouping"] == r.grouping]
        dl = f"{mm.iloc[0]['pooled']:.2f} ({mm.iloc[0]['lo']:.2f}-{mm.iloc[0]['hi']:.2f}) (k = {int(mm.iloc[0]['k'])})" if len(mm) else f"n.e. (< {MIN_K_META} cohorts)"
        i2 = f"{100 * mm.iloc[0]['I2']:.0f} %" if len(mm) else ""
        lines.append(f"| {r.grouping} | {r.n} | {r.n_in} | {fmt_or(r._asdict())} | {r.p:.3g} | {r.q_bh_within_clustering:.2g} | {dl} | {i2} | {r.step5_verdict} |" if pd.notna(r.p) else f"| {r.grouping} | {r.n} | {r.n_in} | n.e. | | | {dl} | {i2} | {r.step5_verdict} |")
    lines += ["", "## Inferred scores by response", "", "| score | cohort | n | median R | median NR | AUC (R higher) | Mann-Whitney p | OR per SD (95 % CI) | p |", "|---|---|---|---|---|---|---|---|---|"]
    for r in sc[sc["set"] == "all_labelled"].itertuples():
        if r.cohort.startswith("pooled"):
            lines.append(f"| {r.score} | {r.cohort} | {int(r.n)} | | | | | {r.or_per_sd:.2f} ({r.or_per_sd_lo:.2f}-{r.or_per_sd_hi:.2f}) | {r.p_logistic:.3g} (DL {r.dl_or_per_sd:.2f}, {r.dl_lo:.2f}-{r.dl_hi:.2f}, k = {int(r.dl_k)}, I2 {100 * r.dl_I2:.0f} %) |")
        else:
            lines.append(f"| {r.score} | {r.cohort} | {int(r.n)} | {r.median_R:,.0f} | {r.median_NR:,.0f} | {r.auc_R_higher:.3f} | {r.mannwhitney_p:.3g} | {r.or_per_sd:.2f} ({r.or_per_sd_lo:.2f}-{r.or_per_sd_hi:.2f}) | {r.p_logistic:.3g} |")
    strict = pool[(pool["set"] == "strict_baseline") & (pool["cohort_set"] == "S1") & pool["p"].notna()]
    lines += ["", f"## Strict-baseline sensitivity: {int(sets_pat['strict_baseline'].sum())} patients; S1 pooled logistic estimable for {len(strict)} groupings; those with p < 0.05: " +
              ("; ".join(f"{r.grouping} OR {r.odds_ratio:.2f} ({r.or_lo:.2f}-{r.or_hi:.2f}), p = {r.p:.2g}" for r in strict[strict['p'] < 0.05].itertuples()) or "none") + ".", "",
              "## Outputs", ""] + [f"- {os.path.abspath(os.path.join(OUT, f))}" for f in ["response_by_enzyme_component.csv", "pooled_logistic_enzyme.csv", "meta_random_effects_enzyme.csv", "score_by_response.csv",
              "fig_forest_enzyme_<clustering>.{png,svg,pdf}", "fig_forest_upf_enriched_enzyme", "fig_score_by_response", "fig_tumap_response_enzyme_<K*>", "panels/", "variable_codebook.md / .csv", "commands.sh", "notes_for_docs.md"]]
    lines += ["", f"Run: {dt.datetime.now():%Y-%m-%d %H:%M}, {time.time() - t0:.0f} s, {sys.executable}."]
    open(os.path.join(OUT, "report.md"), "w").write("\n".join(lines) + "\n")
    cb = per.astype(str).replace("nan", "")
    write_variable_codebook(cb, os.path.join(OUT, "variable_codebook.md"), os.path.join(OUT, "variable_codebook.csv"), "Cohort comparison step 6 - response_by_enzyme_component.csv codebook")
    # notes
    upf_rows = pool_s1[pool_s1["family"] == "upf_enriched"]
    n_nom_pool = int((pool_s1["family"] == "component").sum()), int(((pool_s1["family"] == "component") & (pool_s1["p"] < 0.05)).sum()), int(((pool_s1["family"] == "component") & (pool_s1["q_bh_within_clustering"] < 0.05)).sum())
    scp = sc[(sc["set"] == "all_labelled") & (sc["cohort"] == "pooled S1 (logistic, cohort FE)")].set_index("score")
    notes = [f"# notes_for_docs - cohort-comparison step 6 ({STEP})", "", f"Numbers from `metadata/{STEP}/report.md` and CSVs.", "", "## README step row", "", "| step | decision / action | output |", "|---|---|---|",
             f"| `{STEP}` | responders vs non-responders by enzyme microbiotype (step 5; core K 2 / 4 / 8 / 14, broad K 6 / 13, LPS K 4 / 14): per cohort Fisher / Woolf OR with BH within clustering, S1 pooled logistic with cohort fixed effect, DL meta for components in >= 3 cohorts (= metafor to {max_diff:.1e}); "
             f"UPF-enriched enzyme clusters (broad K6 EM6, broad K8 EM7) vs rest; inferred mucin-core / broad / LPS scores by response (Mann-Whitney, pooled per-SD logistic); strict-baseline sensitivity; forests, box plots, R / NR maps | "
             f"`response_by_enzyme_component.csv`, `pooled_logistic_enzyme.csv`, `meta_random_effects_enzyme.csv`, `score_by_response.csv`, figures, report, codebook |", "",
             "## Decisions rows", "", "| date | decision | reason |", "|---|---|---|",
             f"| {dt.date.today().isoformat()} | S1 (three shotgun cohorts + MD Anderson 16S) is the pooled set to quote; ALL5 given for completeness | the two MD Anderson cohorts are the same patients (step-2 / step-4 convention) |",
             f"| {dt.date.today().isoformat()} | The step-5 calibration verdict is carried on every row; K >= 8 results are exploratory where the verdict is not 'trusted' | genus-level inference reproduces the fine AGP components imperfectly (step 5) |",
             f"| {dt.date.today().isoformat()} | DL meta only for components with >= 3 informative cohorts | task specification; two-cohort pools are unstable |", "",
             "## RESULTS paragraph (cite as [cc6])", "",
             f"In the S1 pooled logistic models ({n_nom_pool[0]} component-vs-rest tests across the eight clusterings), {n_nom_pool[1]} reached nominal p < 0.05 and {n_nom_pool[2]} survived BH within its clustering. "
             + "UPF-enriched enzyme clusters vs rest (S1 pooled): " + "; ".join(f"{r.label.split(' (')[0]} OR {fmt_or(r._asdict())}, p = {r.p:.2g}" if pd.notna(r.p) else f"{r.label.split(' (')[0]} not estimable (n in = {r.n_in})" for r in upf_rows.itertuples()) + ". "
             + "Inferred scores (S1 pooled OR per within-cohort SD): " + "; ".join(f"{s} {scp.loc[s, 'or_per_sd']:.2f} ({scp.loc[s, 'or_per_sd_lo']:.2f}-{scp.loc[s, 'or_per_sd_hi']:.2f}), p = {scp.loc[s, 'p_logistic']:.2g}" for s in scores) + "."]
    open(os.path.join(OUT, "notes_for_docs.md"), "w").write("\n".join(notes) + "\n")
    s5.log_cmd(cmd_log, f"# finished in {time.time() - t0:.0f} s; {panel_count(OUT)} panels")
    print(f"done in {time.time() - t0:.0f} s -> {OUT}")


if __name__ == "__main__":
    if "--write-sbatch" in sys.argv[1:]:
        write_sbatch()
    else:
        main()
