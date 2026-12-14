#!/usr/bin/env python3
"""
Cohort comparison step 2: is immunotherapy response associated with the AGP microbiotype a patient's stool falls in?

Unit: one patient = the earliest stool (step 1 of this project), responder vs non-responder as the source cohort defines
it (UPMC adjuvant Response_24_months, UPMC advanced Response_12_months, PRIMM Study_Clin_Response); patients without a
label are left out. PRIMARY set = all labelled patients (user decision 2026-12-13, no pre-treatment restriction);
SENSITIVITY set = strict baseline (stool <= 0 d from treatment start; `baseline_strict`; PRIMM has no dates).

Groupings tested (all from step 1; a patient is "in" or "out")
  components   every component of the primary and noabx AGP DMM fits at K = 2, 4, 8, 10 (in component vs rest)
  step29_K<k>  UPF direction of the component the patient falls in, primary fit, K = 2, 4, 10 (AGP step 29, UPF % energy
               Q4 vs Q1): UPF-depleted (OR < 1) vs UPF-enriched (OR > 1) by point estimate; `_bh` variants keep only
               components with q_BH < 0.05 (at K = 10 that pair is MT2 / MT3: only 2 PRIMM patients fall in MT2, none in MT3)
  upf_pole_*   the UPF-pole score of step 1 dichotomised at 0: UPF-low-like (<= 0) vs UPF-high-like (> 0) for the noabx
               fit (NLE and JSD versions) and UPF-depleted-like vs UPF-enriched-like for the primary fit; also as a
               continuous predictor (logistic regression, OR per SD of the score within cohort)
  upf_label    the step-25 noabx hard labels as read from step 1 (UPF-low vs UPF-high components); a cohort enters only if
               it has patients in both groups (the shotgun cohorts have no UPF-high patient; MD Anderson 16S has)
The direction of interest for the UPF groupings is "response enriched in UPF-depleted / UPF-low-like communities":
OR > 1 means responders are more frequent in the UPF-depleted / UPF-low-like group.

Statistics  per cohort 2 x 2 (group x response): odds ratio with Woolf 95% CI (0.5 added to every cell when one is 0),
            Fisher exact p. Across cohorts: DerSimonian-Laird random-effects meta-analysis of log OR (inverse-variance
            weights, tau^2 by the DL moment estimator; Q, I^2), hand-coded as in McCulloch et al. 2022 and cross-checked
            with metafor::rma(method = "DL") (meta_check.R; the maximum absolute difference in pooled log OR is reported).
            A cohort enters a meta-analysis only if it has at least one patient in each group.
            PFS (cohorts with PFS: UPMC and MD Anderson; PRIMM deposited none): Cox proportional hazards (statsmodels PHReg, Efron ties) of
            progression for in-group vs out-group, groups with >= 5 patients in each arm; DL meta of log HR.
Comparison  McCulloch et al. 2022 (Nat Med) meta-analysis of responder odds by their supercluster: Favorable 1 OR 2.75,
            Favorable 2 1.19, Unfavorable 1 0.75, Unfavorable 2 0.70 - qualitative comparison with the pooled per-component
            ORs here (different cohorts, taxonomy and clustering; no formal test).

Inputs   ../../metadata/2026-12-14-1-assign-to-agp-reference/assignments_all_cohorts.csv
         ../../metadata/2026-12-14-1-assign-to-agp-reference/component_shares.csv  (step-29 direction, step-25 labels)
Outputs  ../../metadata/<step>/or_per_cohort.csv          every grouping x cohort x set: 2 x 2 counts, OR, CI, Fisher p
         ../../metadata/<step>/meta_random_effects.csv    DL pooled OR per grouping x set, tau^2, I^2, k, metafor cross-check
         ../../metadata/<step>/pole_logistic.csv          continuous pole score: OR per SD per cohort and pooled
         ../../metadata/<step>/pfs_cox.csv                Cox HR per cohort and pooled, UPMC cohorts
         ../../metadata/<step>/fig_forest_components_<ref>_K<k>.png   per-component forest plots (K = 2, 4, 10 primary; K = 10 noabx)
         ../../metadata/<step>/fig_forest_upf_groupings.png           the UPF groupings of interest
         ../../metadata/<step>/{report.md, variable_codebook.md, variable_codebook.csv, commands.sh}
Run      cd cohort-comparison/scp/2026-12-14-2-response-by-microbiotype && sbatch run.sbatch
"""

import os
import subprocess
import sys

import numpy as np
import pandas as pd
from scipy.stats import fisher_exact, norm, chi2
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

STEP = os.path.basename(os.getcwd())
sys.path.insert(0, "../lib")
from codebook.main import write_variable_codebook  # noqa: E402
from figio import save_figure, panel_figure, save_panel, write_panels_readme, panel_count  # noqa: E402  (2026-12-14: PNG + SVG + PDF per figure; panels)

OUT = f"../../metadata/{STEP}"
STEP1 = "../../metadata/2026-12-14-1-assign-to-agp-reference"
RSCRIPT = "/software/rhel9/manual/install/r/4.5.0/bin/Rscript"
KS = [2, 4, 8, 10]
MCCULLOCH = {"Favorable 1": 2.75, "Favorable 2": 1.19, "Unfavorable 1": 0.75, "Unfavorable 2": 0.70}
PAL = {"UPMC-adjuvant": "#1f78b4", "UPMC-advanced": "#a6cee3", "PRIMM": "#e66101", "MDAnderson-16S": "#4daf4a", "MDAnderson-WGS": "#b2df8a", "pooled": "#000000"}


def style():
    """Set the matplotlib rcParams shared by this step's figures (8 pt fonts, no top/right spines, 300 dpi tight saves). Mutates plt.rcParams."""
    plt.rcParams.update({"font.size": 8, "axes.titlesize": 8, "axes.labelsize": 8, "legend.fontsize": 7,
                         "xtick.labelsize": 6, "ytick.labelsize": 6, "axes.spines.top": False, "axes.spines.right": False,
                         "legend.frameon": False, "savefig.dpi": 300, "savefig.bbox": "tight"})


def woolf(a, b, c, d):
    """a = R in group, b = NR in group, c = R out, d = NR out. Returns OR, lo, hi, logOR, SE (0.5 added to all cells if any is 0)."""
    cells = np.array([a, b, c, d], dtype=float)
    cc = cells + (0.5 if (cells == 0).any() else 0.0)
    lor = np.log(cc[0] * cc[3] / (cc[1] * cc[2]))
    se = np.sqrt((1 / cc).sum())
    return np.exp(lor), np.exp(lor - 1.96 * se), np.exp(lor + 1.96 * se), lor, se


def dl_meta(y, v):
    """DerSimonian-Laird random effects on effect sizes y with variances v."""
    y, v = np.asarray(y, float), np.asarray(v, float)
    k = len(y)
    w = 1 / v
    yf = (w * y).sum() / w.sum()
    Q = (w * (y - yf) ** 2).sum()
    C = w.sum() - (w ** 2).sum() / w.sum()
    tau2 = max(0.0, (Q - (k - 1)) / C) if k > 1 else 0.0
    wr = 1 / (v + tau2)
    yr = (wr * y).sum() / wr.sum()
    se = np.sqrt(1 / wr.sum())
    z = yr / se
    p = 2 * norm.sf(abs(z))
    I2 = max(0.0, (Q - (k - 1)) / Q) if (k > 1 and Q > 0) else 0.0
    pQ = chi2.sf(Q, k - 1) if k > 1 else np.nan
    return dict(k=k, pooled_log=yr, pooled_se=se, pooled=np.exp(yr), lo=np.exp(yr - 1.96 * se), hi=np.exp(yr + 1.96 * se), z=z, p=p, tau2=tau2, Q=Q, p_Q=pQ, I2=I2,
                fixed_pooled=np.exp(yf))


def build_groupings(A, shares):
    """Return dict grouping_id -> (family, label_in, label_out, Series of 'in'/'out'/NaN)."""
    G = {}
    for ref in ["primary", "noabx"]:
        for K in KS:
            col = f"mt_{ref}_K{K}"
            for c in sorted(A[col].dropna().unique(), key=lambda x: int(x[2:])):
                G[f"{ref}_K{K}_{c}"] = ("component", f"{ref} K={K} {c}", "rest", np.where(A[col] == c, "in", "out"))
    # step-29 direction (primary fit)
    s29 = shares[(shares["reference"] == "primary")].drop_duplicates(["K", "component"])
    for K in [2, 4, 10]:
        d = dict(zip(s29[s29["K"] == K]["component"], s29[s29["K"] == K]["step29_direction"]))
        dbh = dict(zip(s29[s29["K"] == K]["component"], s29[s29["K"] == K]["step29_direction_bh"]))
        col = f"mt_primary_K{K}"
        m = A[col].map(d)
        G[f"step29_K{K}"] = ("upf", f"UPF-depleted component (K={K}, point estimate)", "UPF-enriched component", np.where(m == "UPF-depleted", "in", np.where(m == "UPF-enriched", "out", None)))
        mb = A[col].map(dbh)
        G[f"step29_K{K}_bh"] = ("upf", f"UPF-depleted component (K={K}, q_BH<0.05)", "UPF-enriched component (q_BH<0.05)", np.where(mb == "UPF-depleted", "in", np.where(mb == "UPF-enriched", "out", None)))
    G["upf_pole_noabx"] = ("upf", "UPF-low-like (pole score <= 0, noabx fit)", "UPF-high-like (> 0)", np.where(A["upf_pole_noabx"] <= 0, "in", "out"))
    G["upf_pole_jsd_noabx"] = ("upf", "UPF-low-like (JSD pole <= 0, noabx fit)", "UPF-high-like (> 0)", np.where(A["upf_pole_jsd_noabx"] <= 0, "in", "out"))
    G["upf_pole_primary"] = ("upf", "UPF-depleted-like (pole score <= 0, primary fit)", "UPF-enriched-like (> 0)", np.where(A["upf_pole_primary"] <= 0, "in", "out"))
    s25 = shares[(shares["reference"] == "noabx") & (shares["K"] == 10)].drop_duplicates("component")
    lab25 = dict(zip(s25["component"], s25["upf_label_noabx_K10"].fillna("")))
    lo_c = [c for c, l in lab25.items() if l == "UPF-low"]; hi_c = [c for c, l in lab25.items() if l == "UPF-high"]
    m25 = A["mt_noabx_K10"].map(lab25)
    G["upf_label_noabx_K10"] = ("upf", f"UPF-low (noabx K=10 {'+'.join(lo_c)}, step-25 labels as read)", f"UPF-high ({'+'.join(hi_c)})", np.where(m25 == "UPF-low", "in", np.where(m25 == "UPF-high", "out", None)))
    return G


def draw_figures(cohorts, lab, shares, per, meta, G, panels=False):
    # ---- forest plots ----
    """Write the forest figures under OUT: fig_forest_components_<ref>_K<K> for (primary, 2 / 4 / 10) and (noabx, 10), and fig_forest_upf_groupings;
    with panels=True also one stand-alone forest per component / grouping under OUT/panels plus the panels README."""
    def forest(ax, g_per, g_meta, title, xlab="odds ratio of response (log scale)"):
        """Forest plot on `ax`: one row per cohort from `g_per` (OR with CI, arrows beyond 0.01-100, square size ~ n) and the DL pooled diamond from
        `g_meta`; rows without patients in the group or with a non-informative table get a text label instead."""
        items = []
        for co in cohorts:
            r = g_per[g_per["cohort"] == co]
            items.append((co, r.iloc[0] if len(r) else None))
        y = np.arange(len(items) + 1)[::-1]
        ylab = []
        for yi, (co, r) in zip(y[:-1], items):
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
        if len(g_meta) and g_meta.iloc[0].get("k", 0) > 0:
            mrow = g_meta.iloc[0]
            ax.fill([max(mrow["lo"], 0.011), mrow["pooled"], min(mrow["hi"], 90), mrow["pooled"]], [y[-1], y[-1] + 0.3, y[-1], y[-1] - 0.3], color="black")
            ylab.append(f"pooled (DL, k={int(mrow['k'])})\nOR {mrow['pooled']:.2f} ({mrow['lo']:.2f}-{mrow['hi']:.2f}), I2 {100 * mrow['I2']:.0f}%")
        else:
            ylab.append("pooled (DL)\nnot estimable")
        ax.axvline(1, color="#999999", lw=0.6, ls="--")
        ax.set_xscale("log"); ax.set_xlim(0.01, 100)
        ax.set_xticks([0.01, 0.1, 1, 10, 100]); ax.set_xticklabels(["0.01", "0.1", "1", "10", "100"])
        ax.set_yticks(y); ax.set_yticklabels(ylab)
        ax.set_ylim(-0.7, len(items) + 0.7)
        ax.set_title(title, loc="left")
        ax.set_xlabel(xlab)

    for ref, K in [("primary", 2), ("primary", 4), ("primary", 10), ("noabx", 10)]:
        comps = [c for c in sorted(lab[f"mt_{ref}_K{K}"].unique(), key=lambda x: int(x[2:]))]
        ids = [f"{ref}_K{K}_{c}" for c in comps]
        ncol = 2 if K <= 4 else 2
        nrow = int(np.ceil(len(ids) / ncol))
        fig, axes = plt.subplots(nrow, ncol, figsize=(5.2 * ncol, 1.75 * nrow + 0.6), squeeze=False)
        for ax, gid in zip(axes.flat, ids):
            c = gid.split("_")[-1]
            s29 = shares[(shares["reference"] == ref) & (shares["K"] == K) & (shares["component"] == c)].iloc[0]
            tag = f" [{s29['step29_direction_bh']}]" if ref == "primary" and s29["step29_direction_bh"] not in ("", "n.s.") and isinstance(s29["step29_direction_bh"], str) else ""
            tag += f" [{s29['upf_label_noabx_K10']}]" if ref == "noabx" and K == 10 and isinstance(s29["upf_label_noabx_K10"], str) and s29["upf_label_noabx_K10"] != "neutral" else ""
            forest(ax, per[(per["grouping"] == gid) & (per["set"] == "all_labelled")], meta[(meta["grouping"] == gid) & (meta["set"] == "all_labelled")],
                   f"{c}{tag}: in component vs rest (R/n in vs out)")
        for ax in axes.flat[len(ids):]:
            ax.axis("off")
        fig.suptitle(f"Responder odds by AGP DMM component, {ref} fit, K = {K}; all labelled patients, one earliest stool each", x=0.01, ha="left", fontsize=8)
        fig.tight_layout(rect=(0, 0, 1, 0.97))
        save_figure(fig, f"{OUT}/fig_forest_components_{ref}_K{K}", dpi=300); plt.close(fig)
        if panels:   # 2026-12-14: one stand-alone forest per component (OUT/panels/fig_forest_components_<ref>_K<K>__<component>)
            for gid in ids:
                c = gid.split("_")[-1]
                s29 = shares[(shares["reference"] == ref) & (shares["K"] == K) & (shares["component"] == c)].iloc[0]
                tag = f" [{s29['step29_direction_bh']}]" if ref == "primary" and s29["step29_direction_bh"] not in ("", "n.s.") and isinstance(s29["step29_direction_bh"], str) else ""
                tag += f" [{s29['upf_label_noabx_K10']}]" if ref == "noabx" and K == 10 and isinstance(s29["upf_label_noabx_K10"], str) and s29["upf_label_noabx_K10"] != "neutral" else ""
                fig, ax = panel_figure((5.4, 2.6))
                forest(ax, per[(per["grouping"] == gid) & (per["set"] == "all_labelled")], meta[(meta["grouping"] == gid) & (meta["set"] == "all_labelled")],
                       f"Responder odds in AGP DMM component {c}{tag} vs the rest ({ref} fit, K = {K})\nall labelled patients, one earliest stool each; R/n in vs out; square size ~ n; diamond = DL pooled")
                save_panel(fig, OUT, f"fig_forest_components_{ref}_K{K}", c)

    upf_ids = ["step29_K2", "step29_K4", "step29_K10", "upf_pole_noabx", "upf_pole_jsd_noabx", "upf_pole_primary"]  # the _bh and hard-label groupings are empty/one-sided in every cohort (table only)
    fig, axes = plt.subplots(int(np.ceil(len(upf_ids) / 2)), 2, figsize=(10.4, 1.75 * int(np.ceil(len(upf_ids) / 2)) + 0.6), squeeze=False)
    for ax, gid in zip(axes.flat, upf_ids):
        fam, lin, lout, _ = G[gid]
        forest(ax, per[(per["grouping"] == gid) & (per["set"] == "all_labelled")], meta[(meta["grouping"] == gid) & (meta["set"] == "all_labelled")],
               f"{lin} vs {lout}", xlab="odds ratio of response, UPF-depleted/low-like vs enriched/high-like (log scale)")
    for ax in axes.flat[len(upf_ids):]:
        ax.axis("off")
    fig.suptitle("Is response enriched in UPF-depleted / UPF-low-like communities? OR > 1 = yes; all labelled patients", x=0.01, ha="left", fontsize=8)
    fig.tight_layout(rect=(0, 0, 1, 0.97))
    save_figure(fig, f"{OUT}/fig_forest_upf_groupings", dpi=300); plt.close(fig)
    if panels:   # 2026-12-14: one stand-alone forest per UPF grouping (OUT/panels/fig_forest_upf_groupings__<grouping>)
        for gid in upf_ids:
            fam, lin, lout, _ = G[gid]
            fig, ax = panel_figure((5.4, 2.6))
            forest(ax, per[(per["grouping"] == gid) & (per["set"] == "all_labelled")], meta[(meta["grouping"] == gid) & (meta["set"] == "all_labelled")],
                   f"Is response enriched in UPF-depleted / UPF-low-like communities? {lin} vs {lout}\nOR > 1 = yes; all labelled patients, one earliest stool each; square size ~ n; diamond = DL pooled",
                   xlab="odds ratio of response, UPF-depleted/low-like vs enriched/high-like (log scale)")
            save_panel(fig, OUT, "fig_forest_upf_groupings", gid)
        readme = write_panels_readme(OUT, STEP)
        print(f"panels: {panel_count(OUT)} written under {os.path.dirname(readme)}")


def main():
    """Run the step: read the step-1 assignments and shares, build the groupings, compute the per-cohort 2 x 2 ORs (or_per_cohort.csv), the DL
    random-effects meta with the metafor cross-check (meta_random_effects.csv), the pole-score logistic regressions (pole_logistic.csv) and the PFS
    Cox models (pfs_cox.csv), draw the forest figures and write report.md, the codebook and commands.sh under OUT. With --figures-only / --panels
    only the figures are redrawn."""
    os.makedirs(OUT, exist_ok=True)
    style()
    A = pd.read_csv(f"{STEP1}/assignments_all_cohorts.csv", dtype={"responder": str, "baseline_strict": str}, na_filter=True)
    A["responder"] = A["responder"].fillna("").astype(str).str.replace(".0", "", regex=False)
    A["baseline_strict"] = A["baseline_strict"].fillna("").astype(str).str.replace(".0", "", regex=False)
    shares = pd.read_csv(f"{STEP1}/component_shares.csv")
    cohorts = list(dict.fromkeys(A["cohort"]))
    lab = A[A["responder"].isin(["0", "1"])].copy()
    lab["R"] = (lab["responder"] == "1").astype(int)
    print("labelled patients per cohort:", lab.groupby("cohort")["R"].agg(["size", "sum"]).to_dict())
    sets = {"all_labelled": pd.Series(True, index=lab.index), "strict_baseline": lab["baseline_strict"] == "1"}
    G = build_groupings(lab, shares)
    for gid in G:
        G[gid] = G[gid][:3] + (pd.Series(G[gid][3], index=lab.index),)
    if "--figures-only" in sys.argv[1:] or "--panels" in sys.argv[1:]:   # 2026-12-14: redraw the forest plots (png/svg/pdf) from the saved tables; statistics and report untouched; --panels adds the single panels
        draw_figures(cohorts, lab, shares, pd.read_csv(f"{OUT}/or_per_cohort.csv"), pd.read_csv(f"{OUT}/meta_random_effects.csv"), G, panels="--panels" in sys.argv[1:])
        print(f"--figures-only: redrew the five forest figures as png/svg/pdf in {OUT}; tables and report untouched"); return

    # ---- per cohort 2 x 2 and OR ----
    rows = []
    for gid, (fam, lin, lout, grp) in G.items():
        for sname, smask in sets.items():
            for co in cohorts:
                m = smask & (lab["cohort"] == co) & grp.notna()
                sub = lab[m]; g = grp[m]
                a = int(((g == "in") & (sub["R"] == 1)).sum()); b = int(((g == "in") & (sub["R"] == 0)).sum())
                c_ = int(((g == "out") & (sub["R"] == 1)).sum()); d = int(((g == "out") & (sub["R"] == 0)).sum())
                n_in, n_out = a + b, c_ + d
                if n_in + n_out == 0:
                    continue
                if n_in == 0 or n_out == 0:
                    rows.append(dict(grouping=gid, family=fam, label_in=lin, label_out=lout, set=sname, cohort=co, n=n_in + n_out, R_in=a, NR_in=b, R_out=c_, NR_out=d,
                                     odds_ratio=np.nan, or_lo=np.nan, or_hi=np.nan, log_or=np.nan, se_log_or=np.nan, fisher_p=np.nan, informative=False))
                    continue
                o, lo, hi, lor, se = woolf(a, b, c_, d)
                p = fisher_exact([[a, b], [c_, d]])[1]
                rows.append(dict(grouping=gid, family=fam, label_in=lin, label_out=lout, set=sname, cohort=co, n=n_in + n_out, R_in=a, NR_in=b, R_out=c_, NR_out=d,
                                 odds_ratio=o, or_lo=lo, or_hi=hi, log_or=lor, se_log_or=se, fisher_p=p, informative=True))
    per = pd.DataFrame(rows)
    per.to_csv(f"{OUT}/or_per_cohort.csv", index=False)

    # ---- DL meta ----
    mrows = []
    for (gid, sname), g in per.groupby(["grouping", "set"], sort=False):
        gi = g[g["informative"]]
        base = dict(grouping=gid, family=g["family"].iloc[0], label_in=g["label_in"].iloc[0], label_out=g["label_out"].iloc[0], set=sname,
                    cohorts=";".join(gi["cohort"]), n_total=int(gi["n"].sum()), n_in_total=int((gi["R_in"] + gi["NR_in"]).sum()),
                    R_in=int(gi["R_in"].sum()), NR_in=int(gi["NR_in"].sum()), R_out=int(gi["R_out"].sum()), NR_out=int(gi["NR_out"].sum()))
        if len(gi) == 0:
            mrows.append({**base, "k": 0}); continue
        m = dl_meta(gi["log_or"], gi["se_log_or"] ** 2)
        mrows.append({**base, **m})
    meta = pd.DataFrame(mrows)

    # ---- metafor cross-check ----
    chk_in = per[per["informative"]][["grouping", "set", "cohort", "R_in", "NR_in", "R_out", "NR_out"]]
    chk_in.to_csv(f"{OUT}/work_meta_check_input.csv", index=False)
    r = subprocess.run([RSCRIPT, "meta_check.R", f"{OUT}/work_meta_check_input.csv", f"{OUT}/work_meta_check_output.csv"], capture_output=True, text=True)
    sys.stdout.write(r.stdout)
    if r.returncode != 0:
        sys.stderr.write(r.stderr); sys.exit("meta_check.R failed")
    chk = pd.read_csv(f"{OUT}/work_meta_check_output.csv")
    meta = meta.merge(chk.rename(columns={"pooled_log": "metafor_pooled_log", "tau2": "metafor_tau2", "k": "metafor_k"}), on=["grouping", "set"], how="left")
    meta["abs_diff_pooled_log_vs_metafor"] = (meta["pooled_log"] - meta["metafor_pooled_log"]).abs()
    max_diff = float(meta["abs_diff_pooled_log_vs_metafor"].max())
    print(f"max |pooled logOR hand-coded - metafor| = {max_diff:.2e}")
    meta.to_csv(f"{OUT}/meta_random_effects.csv", index=False)

    # ---- continuous pole score: logistic regression per cohort ----
    import statsmodels.api as sm
    prow = []
    for score in ["upf_pole_noabx", "upf_pole_jsd_noabx", "upf_pole_primary"]:
        ys, vs = [], []
        for co in cohorts:
            sub = lab[lab["cohort"] == co]
            z = (sub[score] - sub[score].mean()) / sub[score].std(ddof=1)
            try:
                fit = sm.Logit(sub["R"], sm.add_constant(z.rename("z"))).fit(disp=0)
                beta, se = float(fit.params["z"]), float(fit.bse["z"])
            except Exception as e:  # separation etc.
                beta, se = np.nan, np.nan
            # sign: OR per SD towards the UPF-LOW pole (negate)
            prow.append(dict(score=score, cohort=co, n=len(sub), or_per_sd_towards_upf_low=np.exp(-beta), lo=np.exp(-beta - 1.96 * se), hi=np.exp(-beta + 1.96 * se),
                             p=2 * norm.sf(abs(beta / se)) if se == se else np.nan))
            if se == se:
                ys.append(-beta); vs.append(se ** 2)
        m = dl_meta(ys, vs)
        prow.append(dict(score=score, cohort="pooled (DL)", n=int(lab["cohort"].isin(cohorts).sum()), or_per_sd_towards_upf_low=m["pooled"], lo=m["lo"], hi=m["hi"], p=m["p"], tau2=m["tau2"], I2=m["I2"], k=m["k"]))
    pole = pd.DataFrame(prow)
    pole.to_csv(f"{OUT}/pole_logistic.csv", index=False)

    # ---- PFS Cox ----
    from statsmodels.duration.hazard_regression import PHReg
    crow = []
    pfs = A.copy()
    pfs["t"] = pd.to_numeric(pfs.get("pfs_days"), errors="coerce"); pfs["e"] = pd.to_numeric(pfs.get("pfs_event"), errors="coerce")
    pfs = pfs[pfs["t"].notna() & pfs["e"].notna() & (pfs["t"] > 0)]
    Gp = build_groupings(pfs, shares) if len(pfs) else {}
    cox_ids = [g for g in Gp if Gp[g][0] == "upf" or g.startswith(("primary_K2_", "primary_K4_", "noabx_K2_", "noabx_K4_"))]
    for gid in cox_ids:
        fam, lin, lout, grp = Gp[gid]; grp = pd.Series(grp, index=pfs.index)
        ys, vs = [], []
        for co in cohorts:
            m = (pfs["cohort"] == co) & grp.notna()
            sub = pfs[m]; x = (grp[m] == "in").astype(int)
            n_in, n_out = int(x.sum()), int((1 - x).sum())
            if n_in < 5 or n_out < 5:
                continue
            try:
                fit = PHReg(sub["t"].values, x.values.reshape(-1, 1), status=sub["e"].values, ties="efron").fit()
                b, se = float(fit.params[0]), float(fit.bse[0])
            except Exception:
                continue
            crow.append(dict(grouping=gid, family=fam, label_in=lin, label_out=lout, cohort=co, n=len(sub), n_in=n_in, events=int(sub["e"].sum()), events_in=int(sub["e"][x == 1].sum()),
                             hr_in_vs_out=np.exp(b), lo=np.exp(b - 1.96 * se), hi=np.exp(b + 1.96 * se), p=2 * norm.sf(abs(b / se))))
            ys.append(b); vs.append(se ** 2)
        if ys:
            m = dl_meta(ys, vs)
            crow.append(dict(grouping=gid, family=fam, label_in=lin, label_out=lout, cohort="pooled (DL)", n=int(sum(r["n"] for r in crow if r["grouping"] == gid and r["cohort"] != "pooled (DL)")),
                             hr_in_vs_out=m["pooled"], lo=m["lo"], hi=m["hi"], p=m["p"], tau2=m["tau2"], I2=m["I2"], k=m["k"]))
    cox = pd.DataFrame(crow)
    cox.to_csv(f"{OUT}/pfs_cox.csv", index=False)

    draw_figures(cohorts, lab, shares, per, meta, G, panels=True)   # a full run writes the panels too (2026-12-14)

    # ---- report ----
    L = ["# Cohort comparison step 2 - response by AGP microbiotype", ""]
    cnt = lab.groupby("cohort")["R"].agg(n="size", R="sum"); cnt["NR"] = cnt["n"] - cnt["R"]
    sb = lab[lab["baseline_strict"] == "1"].groupby("cohort")["R"].agg(n_strict="size", R_strict="sum")
    L += ["Labelled patients (one earliest stool each): " + "; ".join(f"{co} {int(r.n)} ({int(r.R)} R / {int(r.NR)} NR)" for co, r in cnt.iterrows()) +
          ". Strict-baseline sensitivity set: " + ("; ".join(f"{co} {int(r.n_strict)} ({int(r.R_strict)} R)" for co, r in sb.iterrows()) if len(sb) else "none") + ".",
          f"OR with Woolf 95% CI (0.5 added to every cell when one is zero), Fisher exact p; DerSimonian-Laird random effects across cohorts (hand-coded; max |pooled log OR - metafor::rma(method='DL')| = {max_diff:.1e}). A cohort enters a pooled estimate only when it has patients in both groups.", ""]

    def meta_table(ids, title, note=""):
        """Markdown lines of one report table: per grouping id, the per-cohort OR (95% CI) with R/n in vs out and Fisher p, the pooled DL estimate,
        and the strict-baseline pooled estimate."""
        out = [f"## {title}", ""] + ([note, ""] if note else [])
        out += ["| grouping | in vs out | " + " | ".join(f"{co} OR (95% CI) R/n in vs out" for co in cohorts) + " | pooled OR (95% CI) | p | k | tau2 | I2 | pooled, strict baseline |", "|---|---|" + "---|" * (len(cohorts) + 6)]
        for gid in ids:
            fam, lin, lout, _ = G[gid]
            cells = []
            for co in cohorts:
                r = per[(per["grouping"] == gid) & (per["set"] == "all_labelled") & (per["cohort"] == co)]
                if len(r) == 0:
                    cells.append("not in cohort"); continue
                r = r.iloc[0]
                if not r["informative"]:
                    cells.append(f"- ({int(r.R_in)}/{int(r.R_in + r.NR_in)} vs {int(r.R_out)}/{int(r.R_out + r.NR_out)})"); continue
                cells.append(f"{r.odds_ratio:.2f} ({r.or_lo:.2f}-{r.or_hi:.2f}) {int(r.R_in)}/{int(r.R_in + r.NR_in)} vs {int(r.R_out)}/{int(r.R_out + r.NR_out)}, p={r.fisher_p:.2g}")
            m = meta[(meta["grouping"] == gid) & (meta["set"] == "all_labelled")]
            ms = meta[(meta["grouping"] == gid) & (meta["set"] == "strict_baseline")]
            if len(m) and m.iloc[0]["k"] > 0:
                m = m.iloc[0]; pooled = f"{m.pooled:.2f} ({m.lo:.2f}-{m.hi:.2f}) | {m.p:.2g} | {int(m.k)} | {m.tau2:.2f} | {100 * m.I2:.0f}%"
            else:
                pooled = "- | | 0 | | "
            strict = f"{ms.iloc[0].pooled:.2f} ({ms.iloc[0].lo:.2f}-{ms.iloc[0].hi:.2f}), k={int(ms.iloc[0].k)}" if len(ms) and ms.iloc[0]["k"] > 0 else "-"
            out.append(f"| {gid} | {lin} vs {lout} | " + " | ".join(cells) + f" | {pooled} | {strict} |")
        return out + [""]

    L += meta_table(["step29_K2", "step29_K4", "step29_K4_bh", "step29_K10", "step29_K10_bh", "upf_label_noabx_K10", "upf_pole_noabx", "upf_pole_jsd_noabx", "upf_pole_primary"],
                    "UPF groupings of interest: is response enriched in UPF-depleted / UPF-low-like communities? (OR > 1 = yes)",
                    "`step29_K<k>`: the patient's primary-fit component is UPF-depleted vs UPF-enriched in AGP step 29 (point estimate; `_bh` = q_BH < 0.05 components only). `upf_label_noabx_K10`: the step-25 hard labels as read from step 1 (cohorts without patients in both groups show counts only). `upf_pole_*`: step-1 pole score dichotomised at 0.")
    L += ["### Continuous pole score (logistic regression, OR per within-cohort SD towards the UPF-low / UPF-depleted pole)", "", "| score | cohort | n | OR per SD (95% CI) | p | tau2 | I2 |", "|---|---|---|---|---|---|---|"]
    for r in pole.itertuples():
        L.append(f"| {r.score} | {r.cohort} | {r.n} | {r.or_per_sd_towards_upf_low:.2f} ({r.lo:.2f}-{r.hi:.2f}) | {r.p:.2g} | {'' if pd.isna(getattr(r, 'tau2', np.nan)) else f'{r.tau2:.2f}'} | {'' if pd.isna(getattr(r, 'I2', np.nan)) else f'{100 * r.I2:.0f}%'} |")
    L.append("")
    for ref in ["primary", "noabx"]:
        for K in KS:
            comps = sorted(lab[f"mt_{ref}_K{K}"].unique(), key=lambda x: int(x[2:]))
            L += meta_table([f"{ref}_K{K}_{c}" for c in comps], f"Per component - {ref} fit, K = {K} (in component vs rest)")
    # McCulloch comparison
    L += ["## Comparison with McCulloch et al. 2022 superclusters", "",
          "McCulloch pooled responder ORs: " + ", ".join(f"{k} {v:.2f}" for k, v in MCCULLOCH.items()) + ". Below, the pooled ORs of this step for every component with k >= 2 cohorts, ranked; the comparison is qualitative (different cohorts, taxonomy, clustering, and here the structure is AGP-defined and transferred).", "",
          "| grouping | pooled OR (95% CI) | p | k | n in group | nearest McCulloch class by OR |", "|---|---|---|---|---|---|"]
    mc = meta[(meta["set"] == "all_labelled") & (meta["family"] == "component") & (meta["k"] >= 2)].sort_values("pooled", ascending=False)
    for r in mc.itertuples():
        near = min(MCCULLOCH, key=lambda k: abs(np.log(MCCULLOCH[k]) - r.pooled_log))
        L.append(f"| {r.grouping} | {r.pooled:.2f} ({r.lo:.2f}-{r.hi:.2f}) | {r.p:.2g} | {int(r.k)} | {r.n_in_total} | {near} ({MCCULLOCH[near]:.2f}) |")
    L += ["", "## PFS (Cox proportional hazards, in-group vs out-group; cohorts with PFS - PRIMM deposited none; MDAnderson-16S and -WGS share 191 patients and are not independent)", ""]
    if len(cox):
        L += ["| grouping | cohort | n | n in | events | HR in vs out (95% CI) | p | k | I2 |", "|---|---|---|---|---|---|---|---|---|"]
        for r in cox.itertuples():
            L.append(f"| {r.grouping} | {r.cohort} | {r.n} | {'' if pd.isna(getattr(r, 'n_in', np.nan)) else int(r.n_in)} | {'' if pd.isna(getattr(r, 'events', np.nan)) else int(r.events)} | {r.hr_in_vs_out:.2f} ({r.lo:.2f}-{r.hi:.2f}) | {r.p:.2g} | {'' if pd.isna(getattr(r, 'k', np.nan)) else int(r.k)} | {'' if pd.isna(getattr(r, 'I2', np.nan)) else f'{100 * r.I2:.0f}%'} |")
    else:
        L.append("no cohort with PFS and >= 5 patients per arm")
    L += ["", "![UPF groupings](fig_forest_upf_groupings.png)", "", "![primary K2](fig_forest_components_primary_K2.png)", "", "![primary K4](fig_forest_components_primary_K4.png)", "",
          "![primary K10](fig_forest_components_primary_K10.png)", "", "![noabx K10](fig_forest_components_noabx_K10.png)", "",
          "Components with no labelled patient in any cohort (primary K = 10 MT3, noabx K = 10 MT2/MT3) have no row and no panel; primary K = 10 MT2 holds 2 PRIMM patients only.",
          "", "Caveats: the strict-baseline set is tiny outside MD Anderson, so its pooled estimates are at best directional. Response definitions differ between cohorts (UPMC PI-adjudicated responder, PRIMM deposited clinical response, MD Anderson deposited response). MDAnderson-16S and MDAnderson-WGS contain the same 191 patients measured by two assays: pooled estimates that include both count those patients twice (see step 4 for the assay calibration and cohort-set comparison). In the shotgun cohorts the noabx K = 10 components MT2 (UPF-high) and MT3 contain no patient (the primary-fit pair holds 2 PRIMM patients in MT2, none in MT3), so the step-25 UPF-high/UPF-low contrast is formed only where both groups are populated (see its row) and the pole score is a model-based proxy elsewhere.",
          "", "## Outputs"]
    L += [f"- {os.path.abspath(OUT)}/{o}" for o in ["or_per_cohort.csv", "meta_random_effects.csv", "pole_logistic.csv", "pfs_cox.csv", "fig_forest_upf_groupings.png",
                                                     "fig_forest_components_primary_K2.png", "fig_forest_components_primary_K4.png", "fig_forest_components_primary_K10.png", "fig_forest_components_noabx_K10.png",
                                                     "variable_codebook.md", "variable_codebook.csv", "commands.sh"]]
    with open(f"{OUT}/report.md", "w") as fh:
        fh.write("\n".join(L) + "\n")
    cb = per.astype(str).replace("nan", "")
    write_variable_codebook(cb, f"{OUT}/variable_codebook.md", f"{OUT}/variable_codebook.csv", "Cohort comparison step 2 - or_per_cohort.csv codebook")
    with open(f"{OUT}/commands.sh", "w") as fh:
        fh.write("#!/bin/bash\n# step 2 of cohort-comparison; run from scp/" + STEP + " (sbatch run.sbatch)\nMPLBACKEND=Agg /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python main.py\n# main.py calls: " + RSCRIPT + " meta_check.R <2x2 input csv> <output csv>\n")
    print("done:", OUT)


if __name__ == "__main__":
    main()
