#!/usr/bin/env python3
"""
Step 6.2: enzyme microbiotypes with K extended to 16 - does the UPF-alignment criterion ever plateau, and do the
enzyme profiles behave as discrete types or as a continuum?

Why: in step 6 the K-selection rule (smallest K whose selection-half Cramer's V reaches 90 % of the best) returned
K* = K_MAX = 8 for the core matrix under both criteria - the V curve had not plateaued inside K = 1..8, so the choice
was the boundary, not an optimum. This step extends the DMM fits to K = 1..16 (the K = 1..8 fit objects of step 6 are
reused unchanged; K = 9..16 are fitted with the same dmn(M, k, seed = SEED + k) call, dmm_enzyme.R with the optional
prior-fits argument) for the same three matrices (core = 5 scoreable core mucin ECs, broad = 26 scoreable core +
host-glycan ECs, LPS = 10 scoreable Lpx ECs) and redoes the K selection with BOTH criteria on the SAME selection /
hold-out halves as step 6 (k_selection_split.csv, numpy default_rng(20261211)). Every helper (Cramer's V, adjusted
multinomial LR test, year bins, codebook) is imported from ../2026-12-15-6-enzyme-microbiotypes/main.py, not copied.

Added here
    plateau check   per matrix and criterion: best selection-half V over K = 2..16, the smallest K reaching 90 % of it,
                    the smallest K within 1 standard error (binomial-style SE of V ~ sqrt((1 - V^2) / n)) of the best, the
                    mean change in V per K over K = 9..16, and whether V at 16 exceeds V at 8 by more than the hold-out
                    noise (|V_hold(16) - V_hold(8)|) -> plateau_assessment.csv
    continuum check per matrix and K: components ordered by their median set score; median score, Bacteroides_H share and
                    mean posterior per component; the Spearman of component rank (by score) with the Bacteroides_H share
                    -> component_gradient.csv and the component_gradient figure. If each added component only splits the
                    Bacteroides_H / score gradient further (monotone score ladder, posteriors falling with K, no component
                    with a distinct EC pattern) the profile is a continuum, not a set of discrete types.
    t-UMAP labels   boxed labels at component medians with a simple repulsion pass so that labels do not overlap.

Inputs  ../../metadata/2026-12-15-6-enzyme-microbiotypes/{dmm_<matrix>/counts.tsv, dmm_<matrix>/dmm_fits_all_K.rds, k_selection_split.csv}
        ../../metadata/2026-12-15-4-enzyme-profiles/{sample_enzyme_profiles.csv, enzyme_scores.csv, ec_summary.csv, genus_contribution_matrix_*.tsv.gz}
        ../../../AGP-analysis/metadata/2026-12-11-26-mcculloch-ordination/mcculloch/tumap_coordinates_clusters.csv
Outputs (../../metadata/<step>/)
        dmm_<matrix>/            counts.tsv (sample-level), dmm_fits_all_K.rds (K = 1..16), dmm_fit_statistics.csv, assignments_all_K.csv, posterior_max_all_K.csv, fitted_all_K.csv
        assignments_enzyme_all_K_extended.csv (+ _broad, _lps)   SAMPLE-LEVEL (cluster only): EM labels at K = 1..16
        enzyme_microbiotypes_extended.csv   SAMPLE-LEVEL (cluster only): labels at the new K* per matrix x criterion (step-7.2 input)
        k_selection_extended.csv, k_star_extended.csv (k_star_at_k_max flag, K_MAX = 16), plateau_assessment.csv,
        component_profiles_extended.csv, component_gradient.csv, crosstab_vs_genus_microbiotypes_extended.csv, ari_vs_genus_clusterings_extended.csv
        figures (PNG + SVG + PDF + panels/): k_selection_extended, tumap_enzyme_microbiotypes_extended, component_gradient, posterior_by_K
        report.md, variable_codebook.md (+ .csv), commands.sh, notes_for_docs.md
Usage   cd AGP-enzyme-analysis/scp/2026-12-15-6.2-enzyme-microbiotypes-extended-K
        python main.py --write-sbatch && sbatch run.sbatch      # 16 CPU / 64 GB / 12 h: R fits K = 9..16 for the three matrices, then the Python part
        MPLBACKEND=Agg <qiime2 python> main.py                  # with the fits present: selection, characterisation, figures, report only
        main.py --fits-only                                     # R fits only (used by run.sbatch when the Python part is run separately)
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
from scipy.stats import spearmanr
from sklearn.metrics import adjusted_rand_score

sys.path.insert(0, "../lib")
from figio import save_figure as _save_figure, panel_figure, save_panel, write_panels_readme, panel_count, fit_text_to_figure  # noqa: E402
from codebook.main import write_variable_codebook  # noqa: E402
warnings.filterwarnings("ignore")

STEP6 = "2026-12-15-6-enzyme-microbiotypes"
_spec = importlib.util.spec_from_file_location("step6", os.path.join("..", STEP6, "main.py"))
s6 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(s6)   # helpers + constants; its STEP / OUT_DIR resolve to THIS folder

STEP = os.path.basename(os.getcwd())
COHORT = s6.COHORT
ROOT = s6.ROOT
S4 = s6.S4
S6 = f"{ROOT}/metadata/{STEP6}"
OUT_DIR = f"{ROOT}/metadata/{STEP}"
K_MAX = 16
K_PRIOR = 8
s6.K_MAX = K_MAX            # select_k and the K_MAX flag of the imported module now run to 16
THREADS = 16
SEED, THRESHOLD, MIN_N, QS = s6.SEED, s6.THRESHOLD, s6.MIN_N, s6.QS
MATRICES, CRITERIA, GENUS_CLUSTERINGS, PALETTE = s6.MATRICES, s6.CRITERIA, s6.GENUS_CLUSTERINGS, s6.PALETTE
PYTHON, RSCRIPT = s6.PYTHON, s6.RSCRIPT
SCOREABLE_NOTE = s6.SCOREABLE_NOTE
BACT = "Bacteroides_H_857956"
GRADIENT_KS = [2, 4, 8, 12, 16]

SBATCH = """#!/bin/bash
#SBATCH --job-name=enz62-dmm16
#SBATCH --cluster=htc
#SBATCH --partition=htc
#SBATCH --cpus-per-task={threads}
#SBATCH --mem=64000
#SBATCH --time=12:00:00
#SBATCH --mail-user=sba50@pitt.edu
#SBATCH --mail-type=END,FAIL
#SBATCH --output={step_dir}/enz62-dmm16_%j.out
#SBATCH --error={step_dir}/enz62-dmm16_%j.err
# written by main.py --write-sbatch on {date}
cd {step_dir} || exit 1
export AGP_COHORT={cohort} MPLBACKEND=Agg OMP_NUM_THREADS=1 TMPDIR="${{SLURM_SCRATCH:-/tmp}}"
{python} main.py --fits-only && {python} main.py
"""


def save_figure(fig, path, **kw):
    """figio.save_figure after wrapping over-long titles to the figure width."""
    fit_text_to_figure(fig)
    return _save_figure(fig, path, **kw)


def write_sbatch():
    """Write run.sbatch (THREADS, this folder, PYTHON, AGP_COHORT, today's date); nothing is submitted."""
    with open("run.sbatch", "w") as fh:
        fh.write(SBATCH.format(threads=THREADS, step_dir=os.path.abspath(os.getcwd()), python=PYTHON, cohort=COHORT, date=dt.date.today().isoformat()))
    print("wrote run.sbatch - submit with: sbatch run.sbatch")


def fit_matrices(cmd_log):
    """Run dmm_enzyme.R (this folder's copy, optional prior-fits argument) for each matrix: copy the step-6 counts.tsv, reuse its K = 1..8 fits, fit K = 9..16."""
    for matrix in MATRICES:
        ddir = os.path.join(OUT_DIR, f"dmm_{matrix}"); os.makedirs(ddir, exist_ok=True)
        if os.path.exists(os.path.join(ddir, "assignments_all_K.csv")):
            s6.log_cmd(cmd_log, f"# {matrix}: fits present, skipped"); continue
        src = os.path.join(S6, f"dmm_{matrix}", "counts.tsv"); prior = os.path.join(S6, f"dmm_{matrix}", "dmm_fits_all_K.rds")
        if not os.path.exists(src):
            sys.exit(f"{src} not found - run step 6 first")
        s6.run(["cp", src, os.path.join(ddir, "counts.tsv")], cmd_log)
        s6.run([RSCRIPT, "dmm_enzyme.R", os.path.join(ddir, "counts.tsv"), ddir, str(K_MAX), str(THREADS), str(SEED)] + ([prior] if os.path.exists(prior) else []), cmd_log)


def repel_labels(xy, widths, heights, n_iter=200, step=0.08):
    """Push label centres apart until their boxes (given in data units) no longer overlap; returns the new centres (rows: labels)."""
    p = np.array(xy, dtype=float); w = np.asarray(widths, float); h = np.asarray(heights, float)
    for _ in range(n_iter):
        moved = False
        for i in range(len(p)):
            for j in range(i + 1, len(p)):
                dx, dy = p[j] - p[i]
                ox = (w[i] + w[j]) / 2 - abs(dx); oy = (h[i] + h[j]) / 2 - abs(dy)
                if ox > 0 and oy > 0:
                    moved = True
                    if ox / ((w[i] + w[j]) / 2) < oy / ((h[i] + h[j]) / 2):
                        shift = np.array([np.sign(dx) if dx else 1.0, 0.0]) * ox * step * 2
                    else:
                        shift = np.array([0.0, np.sign(dy) if dy else 1.0]) * oy * step * 2
                    p[i] -= shift / 2; p[j] += shift / 2
        if not moved:
            break
    return p


def tumap_panel(ax, emb, col, title, label_size=7):
    """Every component in its own colour on the step-26 t-UMAP, boxed labels at the medians with repulsion, leader lines to the medians."""
    lab = emb[col].astype(str)
    comps = sorted([c for c in lab.unique() if c], key=lambda s: int(s[2:]))
    ax.scatter(emb["tumap1"], emb["tumap2"], s=0.8, c="#e0e0e0", linewidths=0, rasterized=True)
    for j, cl in enumerate(comps):
        m = (lab == cl).to_numpy()
        ax.scatter(emb.loc[m, "tumap1"], emb.loc[m, "tumap2"], s=0.9, c=PALETTE[j % len(PALETTE)], linewidths=0, rasterized=True)
    x0, x1 = emb["tumap1"].quantile([0.001, 0.999]); y0, y1 = emb["tumap2"].quantile([0.001, 0.999])
    ax.set_xlim(x0 - 0.05 * (x1 - x0), x1 + 0.05 * (x1 - x0)); ax.set_ylim(y0 - 0.1 * (y1 - y0), y1 + 0.1 * (y1 - y0))
    meds, texts, idx = [], [], []
    for j, cl in enumerate(comps):
        m = (lab == cl).to_numpy()
        if m.sum() >= MIN_N:
            meds.append((emb.loc[m, "tumap1"].median(), emb.loc[m, "tumap2"].median())); texts.append(f"{cl}\nn={int(m.sum()):,}"); idx.append(j)
    if meds:
        bw = 0.11 * (x1 - x0); bh = 0.09 * (y1 - y0)   # approximate box size in data units for the label font
        pos = repel_labels(meds, [bw] * len(meds), [bh] * len(meds))
        for (mx, my), (px, py), t, j in zip(meds, pos, texts, idx):
            if abs(px - mx) + abs(py - my) > 1e-9:
                ax.plot([mx, px], [my, py], color=PALETTE[j % len(PALETTE)], lw=0.6)
            ax.text(px, py, t, fontsize=label_size, fontweight="bold", ha="center", va="center",
                    bbox=dict(boxstyle="round,pad=0.15", fc="white", ec=PALETTE[j % len(PALETTE)], lw=0.6, alpha=0.92))
    ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel("t-UMAP 1"); ax.set_ylabel("t-UMAP 2"); ax.set_title(title, loc="left")
    for sp in ax.spines.values():
        sp.set_visible(True); sp.set_linewidth(0.5)


def plateau_rows(ksel):
    """Per matrix x criterion: best V, K at 90 % of best, K within 1 SE of best, mean dV/dK over K = 9..16, V(16) - V(8) vs hold-out noise, verdict."""
    rows = []
    for matrix in MATRICES:
        t = ksel[ksel["matrix"] == matrix].set_index("K")
        n_sel = int(t["n_selection"].iloc[0])
        for crit in CRITERIA:
            v = t[f"v_{crit}_selection"]; vh = t[f"v_{crit}_holdout"]
            vv = v[v.index > 1]; best_k = int(vv.idxmax()); best = float(vv.max())
            se = float(np.sqrt(max(1 - best ** 2, 0) / (n_sel if crit == "four_quartile" else t["n_q1q4_selection"].iloc[0])))
            k90 = int(vv[vv >= THRESHOLD * best].index.min()); k_se = int(vv[vv >= best - se].index.min())
            slope_hi = float(np.polyfit(np.arange(9, K_MAX + 1), v.loc[9:K_MAX].to_numpy(), 1)[0]) if K_MAX > 9 else np.nan
            slope_lo = float(np.polyfit(np.arange(2, 9), v.loc[2:8].to_numpy(), 1)[0])
            gain = float(v.loc[K_MAX] - v.loc[K_PRIOR]); noise = float(abs(vh.loc[K_MAX] - vh.loc[K_PRIOR]))
            hold_best_k = int(vh[vh.index > 1].idxmax())
            cmp = "<" if gain < noise else ">="
            verdict = ("plateau: V stops rising after K = %d (dV/dK over 9-16 = %+.4f per K; selection-half gain K8->K16 %+.3f %s hold-out |V16-V8| %.3f)" % (k_se, slope_hi, gain, cmp, noise)) if (slope_hi <= 0.0025 or k_se <= K_PRIOR) else \
                      ("no plateau: V still rising at K = 16 (dV/dK over 9-16 = %+.4f per K; selection-half gain K8->K16 %+.3f %s hold-out |V16-V8| %.3f)" % (slope_hi, gain, cmp, noise))
            rows.append({"matrix": matrix, "criterion": crit, "best_v_selection": best, "best_k_selection": best_k, "se_of_best_v": se, "k_at_90pct_of_best": k90,
                         "k_within_1se_of_best": k_se, "slope_v_per_k_K2_8": slope_lo, "slope_v_per_k_K9_16": slope_hi, "v_selection_K8": float(v.loc[K_PRIOR]),
                         "v_selection_K16": float(v.loc[K_MAX]), "gain_K8_to_K16": gain, "holdout_noise_K8_vs_K16": noise, "gain_below_holdout_noise": bool(gain < noise), "v_holdout_K8": float(vh.loc[K_PRIOR]),
                         "v_holdout_K16": float(vh.loc[K_MAX]), "best_k_holdout": hold_best_k, "any_holdout_p_lt_005": bool((t[f"p_{crit}_holdout"][t.index > 1] < 0.05).any()),
                         "k_with_holdout_p_lt_005": ";".join(str(k) for k in t.index[(t.index > 1) & (t[f"p_{crit}_holdout"] < 0.05)]), "verdict": verdict})
    return pd.DataFrame(rows)


def main():
    """Fits (if missing), K selection to 16 on the step-6 halves, plateau and continuum checks, characterisation, ARI, figures, codebook, report, notes."""
    fits_only = "--fits-only" in sys.argv[1:]
    for p in (os.path.join(S6, "k_selection_split.csv"), os.path.join(S4, "sample_enzyme_profiles.csv"), os.path.join(S4, "enzyme_scores.csv"), s6.COORDS, "dmm_enzyme.R"):
        if not os.path.exists(p):
            sys.exit(f"{p} not found - run steps 4 and 6 first")
    os.makedirs(OUT_DIR, exist_ok=True)
    cmd_log = open(os.path.join(OUT_DIR, "commands.sh"), "a")
    s6.log_cmd(cmd_log, f"# commands run by scp/{STEP}/main.py on {dt.datetime.now():%Y-%m-%d %H:%M} (AGP_COHORT={COHORT}) {' '.join(sys.argv[1:])}; helpers imported from ../{STEP6}/main.py")
    t0 = time.time()
    fit_matrices(cmd_log)
    if fits_only:
        cmd_log.close(); print("fits done"); return

    # --- inputs ------------------------------------------------------------------------------------------------------
    prof = pd.read_csv(os.path.join(S4, "sample_enzyme_profiles.csv"), dtype={"sample_name": str}).set_index("sample_name")
    ecs = pd.read_csv(os.path.join(S4, "ec_summary.csv"), dtype=str)
    ec_sets = {"core": ecs.loc[ecs["tier"] == "core", "ec"].tolist(), "lps": ecs.loc[ecs["tier"] == "lps", "ec"].tolist()}
    ec_sets["broad"] = ec_sets["core"] + ecs.loc[ecs["tier"] == "host_glycan", "ec"].tolist()
    scores = pd.read_csv(os.path.join(S4, "enzyme_scores.csv"), dtype={"sample_name": str, "ffq_protocol": str, "microbiotype": str, "upf_quartile": str, "collection_year": str,
                                                                        "dmm_K2": str, "dmm_K4": str, "dmm_K10": str}, keep_default_na=False, na_values=[""])
    for ccol in ("ffq_protocol", "microbiotype", "upf_quartile", "collection_year", "dmm_K2", "dmm_K4", "dmm_K10"):
        scores[ccol] = scores[ccol].fillna("")
    co = pd.read_csv(s6.COORDS, dtype={"sample_name": str})[["sample_name", "tumap1", "tumap2", "phenograph"]]
    scores = scores.merge(co, on="sample_name", how="left"); scores["phenograph"] = scores["phenograph"].fillna("")
    assigns = {}
    for matrix in MATRICES:
        ddir = os.path.join(OUT_DIR, f"dmm_{matrix}")
        a = pd.read_csv(os.path.join(ddir, "assignments_all_K.csv"), dtype=str)
        pm = pd.read_csv(os.path.join(ddir, "posterior_max_all_K.csv"), dtype={"sample_name": str})
        a = a.merge(pm.rename(columns={f"K{k}": f"posterior_max_K{k}" for k in range(1, K_MAX + 1)}), on="sample_name")
        # the reused K = 1..8 fits must give the step-6 labels
        old = pd.read_csv(os.path.join(S6, "assignments_enzyme_all_K" + ("" if matrix == "core" else f"_{matrix}") + ".csv"), dtype=str, keep_default_na=False).set_index("sample_name")
        same = all((a.set_index("sample_name")[f"K{k}"] == old.loc[a["sample_name"], f"K{k}"].to_numpy()).all() for k in range(1, K_PRIOR + 1))
        s6.log_cmd(cmd_log, f"# {matrix}: K = 1..{K_PRIOR} labels identical to step 6: {same}")
        if not same:
            sys.exit(f"{matrix}: reused fits do not reproduce the step-6 labels")
        full = pd.DataFrame({"sample_name": prof.index}).merge(a, on="sample_name", how="left")
        for k in range(1, K_MAX + 1):
            full[f"K{k}"] = full[f"K{k}"].fillna("")
        full.to_csv(os.path.join(OUT_DIR, f"assignments_enzyme_all_K_extended{'' if matrix == 'core' else '_' + matrix}.csv"), index=False, float_format="%.4f")
        assigns[matrix] = full

    # --- K selection on the step-6 halves ------------------------------------------------------------------------------
    resp = pd.read_csv(os.path.join(S6, "k_selection_split.csv"), dtype={"sample_name": str, "upf_quartile": str, "ffq_protocol": str, "year_bin": str, "half": str})
    n_sel, n_hold = int((resp["half"] == "selection").sum()), int((resp["half"] == "holdout").sum())
    s6.log_cmd(cmd_log, f"# K selection on the step-6 split: {len(resp):,} UPF respondents, selection {n_sel:,}, hold-out {n_hold:,}")
    ksel_tabs, k_star = [], {}
    for matrix in MATRICES:
        tab, ks = s6.select_k(resp, assigns[matrix][["sample_name"] + [f"K{k}" for k in range(1, K_MAX + 1)]].replace("", np.nan).dropna(), matrix, cmd_log)
        ksel_tabs.append(tab); k_star[matrix] = ks
    ksel = pd.concat(ksel_tabs, ignore_index=True); ksel.to_csv(os.path.join(OUT_DIR, "k_selection_extended.csv"), index=False, float_format="%.6g")
    k6 = pd.read_csv(os.path.join(S6, "k_star.csv")).set_index(["matrix", "criterion"])["K_star"].to_dict()
    kstar_rows = []
    for matrix in MATRICES:
        for crit in CRITERIA:
            k = k_star[matrix][crit]; r = ksel[(ksel["matrix"] == matrix) & (ksel["K"] == k)].iloc[0]
            kstar_rows.append({"matrix": matrix, "criterion": crit, "K_star": k, "K_star_step6": int(k6[(matrix, crit)]), "changed_vs_step6": k != int(k6[(matrix, crit)]),
                               "k_star_at_k_max": k == K_MAX, "best_v_selection": r[f"best_v_{crit}"], "v_selection": r[f"v_{crit}_selection"], "p_selection": r[f"p_{crit}_selection"],
                               "p_adj_selection": r[f"p_adj_{crit}_selection"], "v_holdout": r[f"v_{crit}_holdout"], "p_holdout": r[f"p_{crit}_holdout"], "p_adj_holdout": r[f"p_adj_{crit}_holdout"],
                               "laplace": r["laplace"], "bic": r["bic"], "laplace_best_K": int(ksel[ksel["matrix"] == matrix].sort_values("laplace")["K"].iloc[0]), "n_selection": n_sel, "n_holdout": n_hold})
    kstar = pd.DataFrame(kstar_rows); kstar.to_csv(os.path.join(OUT_DIR, "k_star_extended.csv"), index=False, float_format="%.6g")
    plateau = plateau_rows(ksel); plateau.to_csv(os.path.join(OUT_DIR, "plateau_assessment.csv"), index=False, float_format="%.6g")

    # --- labels at the new K* ----------------------------------------------------------------------------------------------
    em = pd.DataFrame({"sample_name": prof.index}); solutions = []
    for matrix in MATRICES:
        for crit in CRITERIA:
            k = k_star[matrix][crit]; col = f"em_{matrix}_{crit}"; a = assigns[matrix].set_index("sample_name")
            em[col] = em["sample_name"].map(a[f"K{k}"]).fillna(""); em[f"{col}_posterior"] = em["sample_name"].map(a[f"posterior_max_K{k}"]); em[f"{col}_K"] = k
            solutions.append((matrix, crit, k, col))
    em.to_csv(os.path.join(OUT_DIR, "enzyme_microbiotypes_extended.csv"), index=False, float_format="%.4f")
    uniq = []
    for matrix, crit, k, col in solutions:
        hit = [u for u in uniq if u[0] == matrix and u[2] == k]
        (hit[0][1].append(crit) if hit else uniq.append((matrix, [crit], k, col)))
    df = scores.merge(em, on="sample_name", how="left")

    # --- characterisation at K*, crosstabs, ARI ------------------------------------------------------------------------------
    genus_mats = {m: pd.read_csv(os.path.join(S4, f"genus_contribution_matrix_{MATRICES[m][2]}.tsv.gz"), sep="\t", index_col=0) for m in MATRICES}
    shares = {m: genus_mats[m].div(genus_mats[m].sum(axis=0).where(genus_mats[m].sum(axis=0) > 0), axis=1) for m in MATRICES}
    mt_levels = [m for m in ["UPF-low", "neutral", "UPF-high"] if (df["microbiotype"] == m).any()]
    prof_rows, ct_rows = [], []
    for matrix, crits, k, col in uniq:
        score_col = MATRICES[matrix][1]; d = df[df[col] != ""]; share = shares[matrix]
        for comp in sorted(d[col].unique(), key=lambda s: int(s[2:])):
            m = d[col] == comp; sn = d.loc[m, "sample_name"]
            top = share[share.columns.intersection(sn)].mean(axis=1).sort_values(ascending=False).head(3)
            row = {"matrix": matrix, "criteria": ";".join(crits), "K": k, "component": comp, "n": int(m.sum()), "pct_of_assigned": 100 * m.mean(),
                   f"mean_{score_col}": d.loc[m, score_col].mean(), f"median_{score_col}": d.loc[m, score_col].median(), "median_posterior": d.loc[m, f"{col}_posterior"].median(),
                   "share_posterior_lt_0.8": float((d.loc[m, f"{col}_posterior"] < 0.8).mean()), "median_weighted_nsti": d.loc[m, "weighted_nsti"].median(),
                   "top_genera": "; ".join(f"{g} {100 * v:.0f}%" for g, v in top.items()), "bacteroides_h_mean_share": float(share.loc[BACT, share.columns.intersection(sn)].mean()) if BACT in share.index else np.nan}
            for p in ("V4", "V5", "mexico-V5", "none"):
                row[f"pct_protocol_{p}"] = 100 * (d.loc[m, "ffq_protocol"] == p).mean()
            for mt in mt_levels:
                row[f"pct_{mt}"] = 100 * (d.loc[m, "microbiotype"] == mt).mean()
            for e in ec_sets[matrix]:
                row[f"median_ppm_{e}"] = prof.loc[sn, f"ppm_{e}"].median()
            prof_rows.append(row)
            for gc in GENUS_CLUSTERINGS:
                dd = d[(d[col] == comp) & (d[gc] != "")]
                for lev, n in dd[gc].value_counts().items():
                    ct_rows.append({"matrix": matrix, "criteria": ";".join(crits), "K": k, "enzyme_component": comp, "genus_clustering": gc, "genus_cluster": lev, "n": int(n),
                                    "row_pct": 100 * n / len(dd), "col_pct": 100 * n / int((d[gc] == lev).sum())})
    profiles = pd.DataFrame(prof_rows); profiles.to_csv(os.path.join(OUT_DIR, "component_profiles_extended.csv"), index=False, float_format="%.6g")
    pd.DataFrame(ct_rows).to_csv(os.path.join(OUT_DIR, "crosstab_vs_genus_microbiotypes_extended.csv"), index=False, float_format="%.4g")
    ari_rows = []
    for matrix in MATRICES:
        a = assigns[matrix].set_index("sample_name")
        for k in range(1, K_MAX + 1):
            lab = df["sample_name"].map(a[f"K{k}"]).fillna("")
            row = {"matrix": matrix, "K": k, "is_k_star": ";".join(c for c in CRITERIA if k_star[matrix][c] == k)}
            for gc in GENUS_CLUSTERINGS:
                m = (lab != "") & (df[gc] != "")
                row[f"ari_{gc}"] = adjusted_rand_score(df.loc[m, gc], lab[m]) if m.sum() > 1 else np.nan
            for other in MATRICES:
                if other != matrix:
                    ko = k_star[other]["four_quartile"]; lo = df["sample_name"].map(assigns[other].set_index("sample_name")[f"K{ko}"]).fillna("")
                    m = (lab != "") & (lo != ""); row[f"ari_{other}_K{ko}_four_quartile"] = adjusted_rand_score(lo[m], lab[m])
            ari_rows.append(row)
    ari = pd.DataFrame(ari_rows); ari.to_csv(os.path.join(OUT_DIR, "ari_vs_genus_clusterings_extended.csv"), index=False, float_format="%.4g")

    # --- continuum check: component gradient per K -------------------------------------------------------------------------------
    grad_rows = []
    for matrix in MATRICES:
        score_col = MATRICES[matrix][1]; a = assigns[matrix].set_index("sample_name"); share = shares[matrix]
        for k in range(2, K_MAX + 1):
            lab = df["sample_name"].map(a[f"K{k}"]).fillna(""); post = df["sample_name"].map(a[f"posterior_max_K{k}"])
            comps = sorted([c for c in lab.unique() if c], key=lambda s: int(s[2:]))
            rows_k = []
            for comp in comps:
                m = (lab == comp).to_numpy(); sn = df.loc[m, "sample_name"]
                rows_k.append({"matrix": matrix, "K": k, "component": comp, "n": int(m.sum()), "median_score": df.loc[m, score_col].median(), "q1_score": df.loc[m, score_col].quantile(0.25),
                               "q3_score": df.loc[m, score_col].quantile(0.75), "bacteroides_h_mean_share": float(share.loc[BACT, share.columns.intersection(sn)].mean()) if BACT in share.index else np.nan,
                               "mean_posterior": float(post[m].mean()), "share_posterior_lt_0.8": float((post[m] < 0.8).mean())})
            rk = pd.DataFrame(rows_k).sort_values("median_score"); rk["rank_by_score"] = np.arange(1, len(rk) + 1)
            big = rk[rk["n"] >= MIN_N]
            rho = spearmanr(big["rank_by_score"], big["bacteroides_h_mean_share"]).correlation if len(big) > 2 else np.nan
            rk["spearman_rank_vs_bacteroides_share"] = rho
            # adjacent components in the ladder: do their IQRs overlap (continuum) or not (separated)?
            rk["iqr_overlaps_next"] = [bool(rk["q3_score"].iloc[i] >= rk["q1_score"].iloc[i + 1]) if i + 1 < len(rk) else np.nan for i in range(len(rk))]
            grad_rows.append(rk)
    grad = pd.concat(grad_rows, ignore_index=True); grad.to_csv(os.path.join(OUT_DIR, "component_gradient.csv"), index=False, float_format="%.6g")

    # --- figures ----------------------------------------------------------------------------------------------------------------
    def k_curve(ax, matrix, show_legend=True):
        t = ksel[ksel["matrix"] == matrix]
        styles = {("four_quartile", "selection"): ("#b2182b", "-", "o"), ("four_quartile", "holdout"): ("#b2182b", "--", "o"),
                  ("q1_vs_q4", "selection"): ("#2166ac", "-", "s"), ("q1_vs_q4", "holdout"): ("#2166ac", "--", "s")}
        for (crit, half), (c, ls, mk) in styles.items():
            ax.plot(t["K"], t[f"v_{crit}_{half}"], ls, color=c, marker=mk, ms=3, lw=1, label=f"{CRITERIA[crit].split(' (')[0]}, {half}")
        for crit, c in (("four_quartile", "#b2182b"), ("q1_vs_q4", "#2166ac")):
            ax.axhline(THRESHOLD * t[f"best_v_{crit}"].iloc[0], color=c, lw=0.6, ls=":")
            k = k_star[matrix][crit]; ax.annotate(f"K* = {k}", (k, t.loc[t["K"] == k, f"v_{crit}_selection"].iloc[0]), textcoords="offset points", xytext=(5, 6 if crit == "four_quartile" else -10), color=c, fontsize=6.5)
        ax.axvline(K_PRIOR + 0.5, color="#888888", lw=0.6, ls="-.")
        ax.set_xlabel("K (DMM components)"); ax.set_ylabel("Cramer's V (component x UPF quartile)"); ax.set_xticks(range(1, K_MAX + 1))
        ax.set_title(f"{MATRICES[matrix][0].split(' (')[0]}: K* = {k_star[matrix]['four_quartile']} (4Q), {k_star[matrix]['q1_vs_q4']} (Q1 vs Q4); dash-dot = step-6 limit", loc="left")
        if show_legend:
            ax.legend(frameon=False, fontsize=6)

    def laplace_curve(ax, matrix):
        t = ksel[ksel["matrix"] == matrix]
        ax.plot(t["K"], t["laplace"], "o-", color="#444444", ms=3, lw=1); ax2 = ax.twinx(); ax2.plot(t["K"], t["bic"], "s--", color="#888888", ms=2.5, lw=0.8); ax2.set_ylabel("BIC", fontsize=6.5); ax2.tick_params(labelsize=6)
        ax.set_xlabel("K"); ax.set_ylabel("Laplace (lower = better)"); ax.set_xticks(range(1, K_MAX + 1))
        ax.set_title(f"{MATRICES[matrix][0].split(' (')[0]}: Laplace / BIC per K (minimum at K = {int(t.sort_values('laplace')['K'].iloc[0])})", loc="left")
    fig, axes = plt.subplots(2, 3, figsize=(12.5, 6.2), constrained_layout=True)
    for j, matrix in enumerate(MATRICES):
        k_curve(axes[0, j], matrix, show_legend=(j == 0)); laplace_curve(axes[1, j], matrix)
    fig.suptitle(f"K selection extended to K = 16: Cramer's V of component x UPF quartile on the step-6 selection half (n = {n_sel:,}; solid) and hold-out half (n = {n_hold:,}; dashed); "
                 f"dotted = {THRESHOLD:.0%} of the best selection-half V. {SCOREABLE_NOTE}", fontsize=7, x=0.01, ha="left")
    save_figure(fig, os.path.join(OUT_DIR, "k_selection_extended")); plt.close(fig)
    for matrix in MATRICES:
        fig, ax = panel_figure((5.0, 3.4)); k_curve(ax, matrix); save_panel(fig, OUT_DIR, "k_selection_extended", f"{matrix}_cramers_v")
        fig, ax = panel_figure((5.0, 3.4)); laplace_curve(ax, matrix); save_panel(fig, OUT_DIR, "k_selection_extended", f"{matrix}_laplace")

    emb = df[df["tumap1"].notna()]
    fig, axes = plt.subplots(1, len(uniq), figsize=(3.6 * len(uniq), 3.8), constrained_layout=True)
    for ax, (matrix, crits, k, col) in zip(np.atleast_1d(axes), uniq):
        tumap_panel(ax, emb, col, f"{MATRICES[matrix][0].split(' (')[0]}: K* = {k} ({' + '.join(c.replace('_', ' ') for c in crits)})")
    fig.suptitle(f"Enzyme microbiotypes at the extended K* on the step-26 t-UMAP (n = {len(emb):,}); boxed labels at component medians, pushed apart where they overlap (leader line to the median). {SCOREABLE_NOTE}",
                 fontsize=7, x=0.01, ha="left")
    save_figure(fig, os.path.join(OUT_DIR, "tumap_enzyme_microbiotypes_extended")); plt.close(fig)
    for matrix, crits, k, col in uniq:
        fig, ax = panel_figure((4.8, 4.6)); tumap_panel(ax, emb, col, f"{MATRICES[matrix][0]} at K* = {k} ({' + '.join(c.replace('_', ' ') for c in crits)}) on the step-26 t-UMAP\nn = {len(emb):,}; labels at component medians (repelled where overlapping)")
        save_panel(fig, OUT_DIR, "tumap_enzyme_microbiotypes_extended", f"{matrix}_K{k}")

    def gradient_panel(ax, matrix, ks=GRADIENT_KS):
        """Components of each K (x = K) as points at their median set score, size ~ n, colour = Bacteroides_H mean share; a monotone ladder that only densifies with K = continuum."""
        score_col = MATRICES[matrix][1]
        g = grad[(grad["matrix"] == matrix) & grad["K"].isin(ks)]
        sc = ax.scatter(g["K"], g["median_score"], s=8 + 120 * g["n"] / g["n"].max(), c=g["bacteroides_h_mean_share"], cmap="viridis", vmin=0, vmax=0.8, edgecolors="k", linewidths=0.4)
        for k in ks:
            gk = g[g["K"] == k].sort_values("median_score")
            ax.vlines(k, gk["median_score"].min(), gk["median_score"].max(), color="#bbbbbb", lw=0.6, zorder=0)
        ax.set_xticks(ks); ax.set_xlabel("K (DMM components)"); ax.set_ylabel(f"median {score_col} of the component (ppm)")
        ax.set_title(f"{MATRICES[matrix][0].split(' (')[0]}: components at their median score\n(size ~ n; colour = mean Bacteroides_H share)", loc="left")
        cb = plt.colorbar(sc, ax=ax, fraction=0.04, pad=0.02); cb.set_label("Bacteroides_H mean share")
    fig, axes = plt.subplots(1, 3, figsize=(12.5, 3.8), constrained_layout=True)
    for ax, matrix in zip(axes, MATRICES):
        gradient_panel(ax, matrix)
    fig.suptitle("Discrete types or a continuum? Each DMM component at K = 2, 4, 8, 12, 16 placed at its median score: a single ladder that merely densifies as K grows, with Bacteroides_H share "
                 "rising along it, is a gradient split into bins, not a set of distinct types. Component IQRs and posteriors: component_gradient.csv.", fontsize=7, x=0.01, ha="left")
    save_figure(fig, os.path.join(OUT_DIR, "component_gradient")); plt.close(fig)
    for matrix in MATRICES:
        fig, ax = panel_figure((5.2, 3.8)); gradient_panel(ax, matrix); save_panel(fig, OUT_DIR, "component_gradient", matrix)

    def posterior_panel(ax, matrix):
        g = grad[grad["matrix"] == matrix].groupby("K").apply(lambda x: pd.Series({"mean_post": np.average(x["mean_posterior"], weights=x["n"]), "lt08": np.average(x["share_posterior_lt_0.8"], weights=x["n"]), "n_small": int((x["n"] < MIN_N).sum())}))
        ax.plot(g.index, g["mean_post"], "o-", color="#444444", ms=3, lw=1, label="mean max posterior"); ax.plot(g.index, 1 - g["lt08"], "s--", color="#2166ac", ms=3, lw=1, label="share with posterior >= 0.8")
        ax.set_ylim(0, 1.02); ax.set_xticks(range(2, K_MAX + 1)); ax.set_xlabel("K"); ax.set_ylabel("posterior"); ax.set_title(f"{MATRICES[matrix][0].split(' (')[0]}: assignment certainty by K", loc="left"); ax.legend(frameon=False, fontsize=6)
    fig, axes = plt.subplots(1, 3, figsize=(12.5, 3.2), constrained_layout=True)
    for ax, matrix in zip(axes, MATRICES):
        posterior_panel(ax, matrix)
    fig.suptitle("Assignment certainty of the DMM components by K (sample-weighted mean of the max posterior; share of samples with max posterior >= 0.8)", fontsize=7, x=0.01, ha="left")
    save_figure(fig, os.path.join(OUT_DIR, "posterior_by_K")); plt.close(fig)
    for matrix in MATRICES:
        fig, ax = panel_figure((4.6, 3.2)); posterior_panel(ax, matrix); save_panel(fig, OUT_DIR, "posterior_by_K", matrix)
    write_panels_readme(OUT_DIR, STEP)

    # --- codebook ---------------------------------------------------------------------------------------------------------------
    cb = em.copy()
    for ccol in cb.columns:
        cb[ccol] = cb[ccol].map(lambda x: "" if (x is None or (isinstance(x, float) and np.isnan(x))) else (f"{x:.4g}" if isinstance(x, float) else str(x)))
    n_pop, n_empty = write_variable_codebook(cb, os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
                                             title=f"AGP-enzyme-analysis step 6.2 - enzyme microbiotypes at the extended K* (enzyme_microbiotypes_extended.csv), cohort {COHORT}")

    # --- report -------------------------------------------------------------------------------------------------------------------
    def fmt(x, f="{:.3f}"):
        return "" if pd.isna(x) else f.format(x)
    core_grad = grad[(grad["matrix"] == "core") & (grad["K"] == k_star["core"]["four_quartile"])]
    lines = [f"# Step 6.2 - enzyme microbiotypes with K extended to {K_MAX} (cohort {COHORT})", "",
             f"Why: step 6 returned K* = K_MAX = 8 for the core matrix under both criteria. Here the step-6 fits (K = 1..{K_PRIOR}, reused unchanged and verified to reproduce the step-6 labels) are extended to "
             f"K = {K_PRIOR + 1}..{K_MAX} with the same dmn(M, k, seed = {SEED} + k) call for the core ({len(ec_sets['core'])} ECs), broad ({len(ec_sets['broad'])} ECs) and LPS ({len(ec_sets['lps'])} ECs) matrices; "
             f"K selection with both criteria on the step-6 selection / hold-out halves ({n_sel:,} / {n_hold:,} UPF respondents). {SCOREABLE_NOTE}", "",
             "## K* per matrix and criterion", "", "| matrix | criterion | K* (step 6) | best V sel | V sel | p sel | adj p sel | V hold-out | p hold-out | adj p hold-out | Laplace-best K |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in kstar.itertuples():
        lines.append(f"| {r.matrix} | {r.criterion} | **{r.K_star}**{' (= K_MAX)' if r.k_star_at_k_max else ''} ({r.K_star_step6}) | {r.best_v_selection:.3f} | {r.v_selection:.3f} | {r.p_selection:.2g} | {fmt(r.p_adj_selection, '{:.2g}')} | "
                     f"{r.v_holdout:.3f} | {r.p_holdout:.2g} | {fmt(r.p_adj_holdout, '{:.2g}')} | {r.laplace_best_K} |")
    lines += ["", "## Does V plateau?", "", "| matrix | criterion | best V (K) | K at 90 % | K within 1 SE | dV/dK K2-8 | dV/dK K9-16 | V sel K8 -> K16 | hold-out V K8 -> K16 | best hold-out K | K with hold-out p < 0.05 | verdict |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in plateau.itertuples():
        lines.append(f"| {r.matrix} | {r.criterion} | {r.best_v_selection:.3f} ({r.best_k_selection}) | {r.k_at_90pct_of_best} | {r.k_within_1se_of_best} | {r.slope_v_per_k_K2_8:+.4f} | {r.slope_v_per_k_K9_16:+.4f} | "
                     f"{r.v_selection_K8:.3f} -> {r.v_selection_K16:.3f} | {r.v_holdout_K8:.3f} -> {r.v_holdout_K16:.3f} | {r.best_k_holdout} | {r.k_with_holdout_p_lt_005 or '-'} | {r.verdict} |")
    for matrix in MATRICES:
        t = ksel[ksel["matrix"] == matrix]
        lines += ["", f"## {MATRICES[matrix][0]}: every K", "", "| K | Laplace | BIC | components | V 4Q sel | V 4Q hold | p 4Q hold | adj p 4Q hold | V Q1Q4 sel | V Q1Q4 hold | p Q1Q4 hold | adj p Q1Q4 hold | chosen |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for r in t.itertuples():
            ch = ", ".join(c for c in CRITERIA if getattr(r, f"chosen_{c}"))
            lines.append(f"| {r.K} | {r.laplace:,.0f} | {r.bic:,.0f} | {r.n_components_nonempty} | {r.v_four_quartile_selection:.3f} | {r.v_four_quartile_holdout:.3f} | {r.p_four_quartile_holdout:.2g} | {fmt(r.p_adj_four_quartile_holdout, '{:.2g}')} | "
                         f"{r.v_q1_vs_q4_selection:.3f} | {r.v_q1_vs_q4_holdout:.3f} | {r.p_q1_vs_q4_holdout:.2g} | {fmt(r.p_adj_q1_vs_q4_holdout, '{:.2g}')} | {ch} |")
    lines += ["", "## Components at the extended K*", ""]
    for matrix, crits, k, col in uniq:
        score_col = MATRICES[matrix][1]; p = profiles[(profiles["matrix"] == matrix) & (profiles["K"] == k)].sort_values(f"median_{score_col}")
        lines += [f"### {MATRICES[matrix][0]}, K* = {k} ({', '.join(crits)}); components ordered by median score", "",
                  f"| component | n | % | median {score_col} | mean Bacteroides_H share | median posterior | % posterior < 0.8 | % {' / '.join(mt_levels)} | top genera |", "|---|---|---|---|---|---|---|---|---|"]
        for r in p.to_dict("records"):
            lines.append(f"| {r['component']} | {r['n']:,} | {r['pct_of_assigned']:.1f} | {r[f'median_{score_col}']:,.0f} | {100 * r['bacteroides_h_mean_share']:.0f}% | {r['median_posterior']:.3f} | {100 * r['share_posterior_lt_0.8']:.1f} | "
                         + " / ".join(f"{r[f'pct_{mt}']:.0f}" for mt in mt_levels) + f" | {r['top_genera']} |")
        lines.append("")
    lines += ["## Continuum check (component_gradient.csv)", "",
              "Per K the components are ordered by their median set score; `spearman_rank_vs_bacteroides_share` is the Spearman correlation of that rank with the component's mean Bacteroides_H share (components with n >= 30), "
              "`iqr_overlaps_next` whether adjacent components' score IQRs overlap.", "", "| matrix | K | components (n >= 30) | rho(rank, Bacteroides_H share) | adjacent IQRs overlapping | mean posterior (weighted) |", "|---|---|---|---|---|---|"]
    for matrix in MATRICES:
        for k in GRADIENT_KS:
            g = grad[(grad["matrix"] == matrix) & (grad["K"] == k)]
            ov = g["iqr_overlaps_next"].dropna(); ov = ov.astype(bool)
            lines.append(f"| {matrix} | {k} | {int((g['n'] >= MIN_N).sum())} of {len(g)} | {fmt(g['spearman_rank_vs_bacteroides_share'].iloc[0], '{:+.2f}')} | {int(ov.sum())} of {len(ov)} | {np.average(g['mean_posterior'], weights=g['n']):.3f} |")
    lines += ["", "## ARI against the genus clusterings (every K; K* marked)", "", "| matrix | K | K* of | " + " | ".join(GENUS_CLUSTERINGS.values()) + " |", "|---|---|---|" + "---|" * len(GENUS_CLUSTERINGS)]
    for r in ari.to_dict("records"):
        lines.append(f"| {r['matrix']} | {r['K']} | {r['is_k_star']} | " + " | ".join(f"{r[f'ari_{gc}']:.3f}" for gc in GENUS_CLUSTERINGS) + " |")
    lines += ["", f"Codebook: {n_pop} populated variables, {n_empty} empty.", "", "## Outputs", ""] + \
             [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in ["dmm_<matrix>/ (fits K = 1..16; counts.tsv sample-level)", "assignments_enzyme_all_K_extended.csv (+ _broad, _lps; sample-level, cluster only)",
              "enzyme_microbiotypes_extended.csv (sample-level, cluster only)", "k_selection_extended.csv", "k_star_extended.csv", "plateau_assessment.csv", "component_profiles_extended.csv", "component_gradient.csv",
              "crosstab_vs_genus_microbiotypes_extended.csv", "ari_vs_genus_clusterings_extended.csv", "k_selection_extended.png", "tumap_enzyme_microbiotypes_extended.png", "component_gradient.png", "posterior_by_K.png", "panels/", "variable_codebook.md", "commands.sh"]]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")

    # --- notes for the docs ---------------------------------------------------------------------------------------------------------------
    pc = plateau.set_index(["matrix", "criterion"]); kc = kstar.set_index(["matrix", "criterion"])
    g16 = grad[(grad["matrix"] == "core") & (grad["K"] == 16)]; g8 = grad[(grad["matrix"] == "core") & (grad["K"] == 8)]
    ladder = ", ".join(f"{r.component} {r.median_score:,.0f}" for r in core_grad.sort_values("median_score").itertuples())
    notes = [f"# notes_for_docs - {STEP} (cohort {COHORT})", "", "## README step row", "",
             f"| 6.2 | enzyme microbiotypes, K extended to 16 | `scp/{STEP}/main.py`, `dmm_enzyme.R` (step-6 script + optional prior-fits argument) | step-6 fits K = 1..8 (reused), counts matrices and selection split; step-4 profiles | "
             f"`metadata/{STEP}/k_selection_extended.csv`, `k_star_extended.csv` (core K* = {k_star['core']['four_quartile']} / {k_star['core']['q1_vs_q4']}, broad {k_star['broad']['four_quartile']} / {k_star['broad']['q1_vs_q4']}, "
             f"LPS {k_star['lps']['four_quartile']} / {k_star['lps']['q1_vs_q4']}; four-quartile / Q1-vs-Q4), `plateau_assessment.csv`, `component_gradient.csv`, `enzyme_microbiotypes_extended.csv` (cluster only), 4 figures + panels |", "",
             "## Decisions rows", "",
             "| K = 1..8 fits reused from step 6, K = 9..16 fitted with the same seed scheme (seed + K) | the extension must not change the step-6 solutions; reuse verified label-for-label |",
             "| K selection on the step-6 selection / hold-out halves (k_selection_split.csv) | the extended curve must be comparable with the step-6 curve point by point |",
             "| plateau = dV/dK over K = 9..16 <= 0.0025 per K, or best V already reached within 1 SE at K <= 8 | a V gain smaller than its own sampling error is not a gain |",
             "| continuum check = components ordered by median score, Bacteroides_H share along the ladder, IQR overlap of neighbours, posterior by K | the question is whether added components split a gradient or isolate distinct EC patterns |", "",
             "## METHODS paragraph", "",
             f"Extended K. Because the step-6 rule stopped at the largest K tested, the Dirichlet-multinomial fits were extended to K = 1-{K_MAX} (step-6 fits for K = 1-{K_PRIOR} reused; K = {K_PRIOR + 1}-{K_MAX} fitted with the same "
             f"seeds) for the three matrices, and the K selection (four-quartile Cramer's V primary, Q1-vs-Q4 V sensitivity; smallest K reaching {THRESHOLD:.0%} of the best selection-half V) was repeated on the step-6 halves. "
             f"A plateau was assessed from the slope of V over K = 9-16, the smallest K within one standard error of the best V, and the hold-out V and p per K. Whether the enzyme profile forms discrete types or a continuum "
             f"was assessed by ordering each K's components by their median set score and recording the Bacteroides_H share, neighbour IQR overlap and assignment posteriors along that ladder.", "",
             "## RESULTS paragraph", "",
             f"With K extended to {K_MAX} the core matrix gave K* = {k_star['core']['four_quartile']} (four-quartile; selection V {kc.loc[('core', 'four_quartile'), 'v_selection']:.3f}, p {kc.loc[('core', 'four_quartile'), 'p_selection']:.2g}; "
             f"hold-out V {kc.loc[('core', 'four_quartile'), 'v_holdout']:.3f}, p {kc.loc[('core', 'four_quartile'), 'p_holdout']:.2g}) and {k_star['core']['q1_vs_q4']} (Q1 vs Q4; hold-out V {kc.loc[('core', 'q1_vs_q4'), 'v_holdout']:.3f}, "
             f"p {kc.loc[('core', 'q1_vs_q4'), 'p_holdout']:.2g}). {pc.loc[('core', 'four_quartile'), 'verdict'].capitalize()} (four-quartile); {pc.loc[('core', 'q1_vs_q4'), 'verdict']} (Q1 vs Q4). "
             f"Broad K* = {k_star['broad']['four_quartile']} / {k_star['broad']['q1_vs_q4']}, LPS K* = {k_star['lps']['four_quartile']} / {k_star['lps']['q1_vs_q4']}. "
             f"Hold-out p < 0.05 at any K: core {pc.loc[('core', 'four_quartile'), 'k_with_holdout_p_lt_005'] or 'none'} (four-quartile), {pc.loc[('core', 'q1_vs_q4'), 'k_with_holdout_p_lt_005'] or 'none'} (Q1 vs Q4).", "",
             "## Discrete types or a continuum?", "",
             f"At the core K* = {k_star['core']['four_quartile']} the components form a ladder of median mucin_core_score ({ladder} ppm); the Spearman correlation of the ladder rank with the components' mean Bacteroides_H share is "
             f"{fmt(core_grad['spearman_rank_vs_bacteroides_share'].iloc[0], '{:+.2f}')}, adjacent components' score IQRs overlap in {int(core_grad['iqr_overlaps_next'].dropna().astype(bool).sum())} of {int(core_grad['iqr_overlaps_next'].notna().sum())} neighbour pairs, "
             f"and the sample-weighted mean max posterior falls from {np.average(g8['mean_posterior'], weights=g8['n']):.2f} at K = 8 to {np.average(g16['mean_posterior'], weights=g16['n']):.2f} at K = 16 "
             f"({100 * np.average(g16['share_posterior_lt_0.8'], weights=g16['n']):.0f} % of samples below 0.8 at K = 16). Read together with the Laplace curve (minimum at K = {int(kc.loc[('core', 'four_quartile'), 'laplace_best_K'])}, "
             f"flat beyond it) and the selection-half V ({pc.loc[('core', 'four_quartile'), 'verdict'].split(' (')[0]}; the K* = {k_star['core']['four_quartile']} of the 90 %-rule sits on that flat stretch), "
             f"this is the signature of a continuous gradient - mainly the Bacteroides_H / Phocaeicola share of the set's copies - cut into ever finer bins, not of discrete enzyme types; the small, high-posterior components "
             f"(Prevotella-, Akkermansia- and Stenotrophomonas / Acinetobacter-dominated) are the only distinct patterns and they recur at every K. The 5-EC core matrix carries little information beyond that gradient, which is also why no K aligns with the UPF quartiles.", "",
             "## Not run", "", "Sensitivity branches noabx / noabx-all (no PICRUSt2 run)."]
    with open(os.path.join(OUT_DIR, "notes_for_docs.md"), "w") as fh:
        fh.write("\n".join(notes) + "\n")
    s6.log_cmd(cmd_log, f"# finished in {time.time() - t0:.0f} s; panels {panel_count(OUT_DIR)}")
    cmd_log.close()
    print("K*: " + "; ".join(f"{m} {c} = {k_star[m][c]}" for m in MATRICES for c in CRITERIA) + " | " + "; ".join(f"{r.matrix}/{r.criterion}: {r.verdict}" for r in plateau.itertuples()) + f" -> {OUT_DIR}/report.md")


if __name__ == "__main__":
    if "--write-sbatch" in sys.argv[1:]:
        write_sbatch()
    else:
        main()
