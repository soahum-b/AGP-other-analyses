#!/usr/bin/env python3
"""
Step 6: enzyme microbiotypes - Dirichlet-multinomial mixtures on the per-sample mucin-degradation EC counts, K chosen
by how the UPF quartiles project onto the components (all four quartiles; step-25 Q1-vs-Q4 as sensitivity).

Matrices (rounded per-sample copies from step 4 sample_enzyme_profiles.csv)
    core   PRIMARY   the 5 scoreable core mucin ECs (3.2.1.18, 3.2.1.50, 3.2.1.51, 3.2.1.52, 3.2.1.97); the other 5 core ECs
                     are not PICRUSt2 EC columns and cannot enter the matrix (stated in every output)
    broad  variant   the 26 scoreable core + host-glycan ECs (2 of them, 3.2.1.152 and 3.2.1.76, are predicted in no sample
                     and are dropped by dmm_enzyme.R as zero-total features)
    lps    secondary the 10 scoreable Lpx / WaaA ECs (LpxT 2.7.4.29 absent)

DMM   dmm_enzyme.R (R 4.5.0, DirichletMultinomial; adapted from AGP step 23 dmm.R: dmn(M, k, seed = SEED + k), K = 1..K_MAX,
      Laplace / BIC / AIC per K, max-posterior assignment at every K). Samples whose set total is 0 are excluded from the fit
      (unassigned, blank label).
K selection (AGP step 25 logic on the UPF respondents - samples with a within-protocol UPF quartile and a known collection year):
      a random half (numpy default_rng(SEED), SEED = 20261211 as step 25; the split itself cannot be R's) is the SELECTION half,
      the other half the HOLD-OUT (validation) half.
      PRIMARY criterion     Cramer's V of component x UPF quartile over ALL FOUR quartiles Q1-Q4 on the selection half;
                            K* = the smallest K (> 1) whose V reaches THRESHOLD (90 %) of the best K's V.
      SENSITIVITY criterion the step-25 statistic: V of component x (Q1 vs Q4) on the Q1 + Q4 members of the selection half,
                            same rule.
      Both are reported with the hold-out V, chi-square p, and a multinomial likelihood-ratio p of the quartile term adjusted
      for ffq_protocol, year bin, bloom %, log10 depth and sample NSTI (statsmodels MNLogit; selection and hold-out halves).
Characterisation at K*: median ppm of each EC per component, mean / median score, posterior, dominant contributing genera (step-4
      genus x sample matrices: mean per-sample share within the component), crosstab + adjusted Rand index against the genus
      microbiotypes (UPF-low / neutral / UPF-high, step 25), the genus DMM components at K = 2 / 4 / 10 and Phenograph (step 26).

Inputs  ../../metadata/2026-12-15-4-enzyme-profiles/{sample_enzyme_profiles.csv, enzyme_scores.csv, ec_summary.csv, genus_contribution_matrix_{mucin_core,mucin_broad,lps}.tsv.gz}
        ../../../AGP-analysis/metadata/2026-12-11-25-diet-aligned-microbiotypes/resolve/assignments_all_K.csv     genus DMM components
        ../../../AGP-analysis/metadata/2026-12-11-26-mcculloch-ordination/mcculloch/tumap_coordinates_clusters.csv  t-UMAP + Phenograph
Outputs (../../metadata/<step>/)
        dmm_<matrix>/            counts.tsv (sample-level), dmm_fits_all_K.rds, dmm_fit_statistics.csv, assignments_all_K.csv, posterior_max_all_K.csv, fitted_all_K.csv
        assignments_enzyme_all_K.csv (core), assignments_enzyme_all_K_broad.csv, assignments_enzyme_all_K_lps.csv   SAMPLE-LEVEL (cluster only): EM labels at every K
        enzyme_microbiotypes.csv   SAMPLE-LEVEL (cluster only): the K* labels of every matrix x criterion, with posteriors - the input of step 7
        k_selection_split.csv      SAMPLE-LEVEL (cluster only): selection / hold-out half of every UPF respondent
        k_selection.csv            per matrix x K: Laplace, BIC, both criteria on both halves, adjusted LR p, chosen flags
        k_star.csv                 per matrix x criterion: K*, best V, selection and hold-out V and p
        component_profiles.csv     per matrix x criterion x component: n, EC medians (ppm), scores, posterior, top genera, protocol shares
        crosstab_vs_genus_microbiotypes.csv   enzyme component x genus microbiotype / DMM K2, K4, K10 / Phenograph: n and row %
        ari_vs_genus_clusterings.csv          ARI of every enzyme clustering (every K) against the genus clusterings; ARI between the enzyme matrices at K*
        figures (PNG + SVG + PDF + panels/): k_selection, tumap_enzyme_microbiotypes, ec_profile_heatmap, genus_microbiotype_composition (+ _lps variants inside)
        report.md, variable_codebook.md (+ .csv), commands.sh, notes_for_docs.md
Usage   cd AGP-enzyme-analysis/scp/2026-12-15-6-enzyme-microbiotypes
        python main.py --write-sbatch && sbatch run.sbatch      # 8 CPU / 32 GB / 6 h: R fits (resumable) then the Python part
        MPLBACKEND=Agg <qiime2 python> main.py                  # after the fits exist: K selection, characterisation, figures, report only
"""

import datetime as dt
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
from scipy.stats import chi2, chi2_contingency
from sklearn.metrics import adjusted_rand_score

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
warnings.filterwarnings("ignore", category=RuntimeWarning)

STEP = os.path.basename(os.getcwd())
COHORT = os.environ.get("AGP_COHORT", "primary")
ROOT = "../.." if COHORT == "primary" else f"../../sensitivity/{COHORT}"
AGP = "../../../AGP-analysis" if COHORT == "primary" else f"../../../AGP-analysis/sensitivity/{COHORT}"
S4 = f"{ROOT}/metadata/2026-12-15-4-enzyme-profiles"
ASSIGN_GENUS = f"{AGP}/metadata/2026-12-11-25-diet-aligned-microbiotypes/resolve/assignments_all_K.csv"
COORDS = f"{AGP}/metadata/2026-12-11-26-mcculloch-ordination/mcculloch/tumap_coordinates_clusters.csv"
OUT_DIR = f"{ROOT}/metadata/{STEP}"
PYTHON = os.environ.get("STEP_PYTHON", "/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python")
RSCRIPT = os.environ.get("RSCRIPT", "/software/rhel9/manual/install/r/4.5.0/bin/Rscript")
K_MAX = 8
THREADS = 8
SEED = 20261211            # AGP step 23 / 25
THRESHOLD = 0.90           # step 25: smallest K reaching 90 % of the best V
MIN_N = 30
QS = ["Q1", "Q2", "Q3", "Q4"]
YEAR_BINS = {"2012": "2012-2013", "2013": "2012-2013", "2022": "2022+", "2023": "2022+", "2024": "2022+", "2025": "2022+", "2026": "2022+"}
MATRICES = {"core": ("mucin core (5 scoreable ECs)", "mucin_core_score", "mucin_core"), "broad": ("mucin broad (26 scoreable core + host-glycan ECs)", "mucin_broad_score", "mucin_broad"),
            "lps": ("lipid A / LPS (10 scoreable Lpx ECs)", "lps_score", "lps")}
CRITERIA = {"four_quartile": "all four UPF quartiles (primary)", "q1_vs_q4": "Q1 vs Q4 (step-25 sensitivity)"}
GENUS_CLUSTERINGS = {"microbiotype": "genus microbiotype", "dmm_K2": "genus DMM K = 2", "dmm_K4": "genus DMM K = 4", "dmm_K10": "genus DMM K = 10", "phenograph": "Phenograph"}
MT_ORDER = ["UPF-low", "neutral", "UPF-high"]
MT_COLOURS = {"UPF-low": "#2166ac", "neutral": "#999999", "UPF-high": "#b2182b"}
PALETTE = ["#4477AA", "#EE6677", "#228833", "#CCBB44", "#66CCEE", "#AA3377", "#E69F00", "#882255", "#44AA99", "#999933", "#332288", "#BBBBBB"]
SCOREABLE_NOTE = "Matrix = scoreable ECs only: core 5 of 10 (3.2.1.111, 3.2.1.217, 3.2.1.49, 3.2.1.63, 4.2.2.15 absent from PICRUSt2), LPS 10 of 11 (LpxT absent)."

SBATCH = """#!/bin/bash
#SBATCH --job-name=enz6-dmm
#SBATCH --cluster=htc
#SBATCH --partition=htc
#SBATCH --cpus-per-task={threads}
#SBATCH --mem=32000
#SBATCH --time=06:00:00
#SBATCH --mail-user=sba50@pitt.edu
#SBATCH --mail-type=END,FAIL
#SBATCH --output={step_dir}/enz6-dmm_%j.out
#SBATCH --error={step_dir}/enz6-dmm_%j.err
# written by main.py --write-sbatch on {date}
cd {step_dir} || exit 1
export AGP_COHORT={cohort} MPLBACKEND=Agg OMP_NUM_THREADS=1 TMPDIR="${{SLURM_SCRATCH:-/tmp}}"
{python} main.py
"""


def write_sbatch():
    """Write run.sbatch (THREADS, this folder, PYTHON, AGP_COHORT, today's date) and print the submit command; nothing is submitted."""
    with open("run.sbatch", "w") as fh:
        fh.write(SBATCH.format(threads=THREADS, step_dir=os.path.abspath(os.getcwd()), python=PYTHON, cohort=COHORT, date=dt.date.today().isoformat()))
    print("wrote run.sbatch - submit with: sbatch run.sbatch")


def log_cmd(fh, text):
    """Append one line to commands.sh and flush."""
    fh.write(text.rstrip("\n") + "\n"); fh.flush()


def run(cmd, log):
    """Run `cmd`, log the command line and the last 15 stdout lines to commands.sh; exit with the tails on failure."""
    log_cmd(log, " ".join(cmd))
    r = subprocess.run(cmd, capture_output=True, text=True)
    for l in r.stdout.strip().splitlines()[-15:]:
        log_cmd(log, f"# R: {l}")
    if r.returncode != 0:
        sys.exit(f"command failed: {' '.join(cmd)}\n{r.stdout[-1500:]}\n{r.stderr[-3000:]}")


def year_bin(y):
    """Map a collection year to its YEAR_BINS label; an unbinned all-digit year is its own string, anything else 'unknown' (AGP step 29)."""
    y = str(y)
    return YEAR_BINS.get(y, y if y.isdigit() else "unknown")


def cramers_v(tab):
    """Cramer's V (chi-square / (n (min(r, c) - 1)))^0.5 of a counts table (rows / columns with zero total dropped); (V, chi-square p, n); V = 0 when < 2 x 2."""
    t = np.asarray(tab, dtype=float)
    t = t[t.sum(axis=1) > 0][:, t.sum(axis=0) > 0]
    if t.shape[0] < 2 or t.shape[1] < 2:
        return 0.0, 1.0, int(t.sum())
    chi, p, _, _ = chi2_contingency(t, correction=False)
    return float(np.sqrt(chi / (t.sum() * (min(t.shape) - 1)))), float(p), int(t.sum())


def lr_test_quartile(d, label_col, qcol, levels):
    """Multinomial likelihood-ratio test of the quartile term on data frame d.

    Model: component ~ C(quartile, levels) + C(ffq_protocol) + C(year_bin) + bloom_pct + log10_depth + weighted_nsti versus the same without the
    quartile term (statsmodels MNLogit; newton, then lbfgs, then bfgs; only converged fits are used). Components with fewer than 20 rows in d are
    dropped first. Returns (p, df, n) or (nan, nan, n) when either model did not converge.
    """
    import statsmodels.api as sm
    d = d[d[qcol].isin(levels)].copy()
    keep = d[label_col].map(d[label_col].value_counts()) >= 20   # components with < 20 rows in the half are dropped (separation, non-convergence)
    d = d[keep]
    if d[label_col].nunique() < 2 or len(d) < 50:
        return np.nan, np.nan, len(d)
    y = pd.Categorical(d[label_col]).codes
    cov = pd.get_dummies(d[["ffq_protocol", "year_bin"]].astype(str), drop_first=True).astype(float)
    cov["bloom_pct"] = d["bloom_pct"].to_numpy(); cov["log10_depth"] = d["log10_depth"].to_numpy(); cov["weighted_nsti"] = d["weighted_nsti"].to_numpy()
    cov = cov.loc[:, cov.std() > 0]
    qd = pd.get_dummies(pd.Categorical(d[qcol], categories=levels), drop_first=True).astype(float); qd.index = d.index
    X1 = sm.add_constant(pd.concat([qd, cov], axis=1)); X0 = sm.add_constant(cov)

    def fit(X):
        """Log-likelihood of a converged MNLogit fit (newton, then lbfgs, then bfgs); nan when no method converges - a non-converged fit is not reported."""
        for method in ("newton", "lbfgs", "bfgs"):
            try:
                m = sm.MNLogit(y, X.to_numpy()).fit(method=method, maxiter=1000, disp=0)
                if np.isfinite(m.llf) and bool(m.mle_retvals.get("converged", False)):
                    return m.llf
            except Exception:
                continue
        return np.nan
    l1, l0 = fit(X1), fit(X0)
    if not (np.isfinite(l1) and np.isfinite(l0)):
        return np.nan, np.nan, len(d)
    df = qd.shape[1] * (len(np.unique(y)) - 1)
    return float(chi2.sf(max(0.0, 2 * (l1 - l0)), df)), int(df), len(d)


def select_k(resp, assign, matrix, cmd_log):
    """K-selection table of one matrix: for K = 1..K_MAX both criteria on the selection and hold-out halves + adjusted LR p; chosen flags.

    resp: UPF respondents with columns upf_quartile, half ('selection' / 'holdout'), covariates; assign: sample_name -> K1..Kmax EM labels.
    Returns (table, {criterion: K*}).
    """
    d = resp.merge(assign, on="sample_name", how="inner")
    fit_stats = pd.read_csv(os.path.join(OUT_DIR, f"dmm_{matrix}", "dmm_fit_statistics.csv")).set_index("K")
    rows = []
    for k in range(1, K_MAX + 1):
        col = f"K{k}"
        row = {"matrix": matrix, "K": k, "laplace": fit_stats.loc[k, "laplace"], "bic": fit_stats.loc[k, "bic"], "aic": fit_stats.loc[k, "aic"],
               "n_components_nonempty": d[col].nunique(), "n_respondents": len(d)}
        for half in ("selection", "holdout"):
            s = d[d["half"] == half]
            v4, p4, n4 = cramers_v(pd.crosstab(s[col], s["upf_quartile"]).reindex(columns=QS, fill_value=0))
            s2 = s[s["upf_quartile"].isin(["Q1", "Q4"])]
            v2, p2, n2 = cramers_v(pd.crosstab(s2[col], s2["upf_quartile"]).reindex(columns=["Q1", "Q4"], fill_value=0))
            row.update({f"v_four_quartile_{half}": v4, f"p_four_quartile_{half}": p4, f"n_{half}": n4,
                        f"v_q1_vs_q4_{half}": v2, f"p_q1_vs_q4_{half}": p2, f"n_q1q4_{half}": n2})
            if k > 1:
                pa4, df4, _ = lr_test_quartile(s, col, "upf_quartile", QS)
                pa2, df2, _ = lr_test_quartile(s2, col, "upf_quartile", ["Q1", "Q4"])
            else:
                pa4 = pa2 = df4 = df2 = np.nan
            row.update({f"p_adj_four_quartile_{half}": pa4, f"df_adj_four_quartile_{half}": df4, f"p_adj_q1_vs_q4_{half}": pa2, f"df_adj_q1_vs_q4_{half}": df2})
        rows.append(row)
    tab = pd.DataFrame(rows)
    k_star = {}
    for crit in CRITERIA:
        v = tab[f"v_{crit}_selection"].where(tab["K"] > 1)
        best = v.max()
        tab[f"reaches_threshold_{crit}"] = (tab["K"] > 1) & (v >= THRESHOLD * best)
        k_star[crit] = int(tab.loc[tab[f"reaches_threshold_{crit}"], "K"].min())
        tab[f"chosen_{crit}"] = tab["K"] == k_star[crit]
        tab[f"best_v_{crit}"] = best
        tab[f"k_star_at_k_max_{crit}"] = k_star[crit] == K_MAX   # the V curve has not plateaued inside K = 1..K_MAX; the choice is the boundary, not an optimum
    log_cmd(cmd_log, f"# {matrix}: K* four-quartile = {k_star['four_quartile']}, K* Q1-vs-Q4 = {k_star['q1_vs_q4']}; respondents {len(d):,} (selection {int((d['half'] == 'selection').sum()):,})")
    return tab, k_star


def main():
    """R fits (if missing), K selection, characterisation, ARI, figures, codebook, report and notes."""
    for p in (os.path.join(S4, "sample_enzyme_profiles.csv"), os.path.join(S4, "enzyme_scores.csv"), ASSIGN_GENUS, COORDS, "dmm_enzyme.R"):
        if not os.path.exists(p):
            sys.exit(f"{p} not found" + (f" - cohort '{COHORT}' has no PICRUSt2 / step-4 run yet" if COHORT != "primary" else " - run step 4 first"))
    os.makedirs(OUT_DIR, exist_ok=True)
    cmd_log = open(os.path.join(OUT_DIR, "commands.sh"), "a")
    log_cmd(cmd_log, f"# commands run by scp/{STEP}/main.py on {dt.datetime.now():%Y-%m-%d %H:%M} (AGP_COHORT={COHORT})")
    t0 = time.time()

    # --- matrices from the step-4 profiles ---------------------------------------------------------------------------
    prof = pd.read_csv(os.path.join(S4, "sample_enzyme_profiles.csv"), dtype={"sample_name": str}).set_index("sample_name")
    ecs = pd.read_csv(os.path.join(S4, "ec_summary.csv"), dtype=str)
    ec_sets = {"core": ecs.loc[ecs["tier"] == "core", "ec"].tolist(), "lps": ecs.loc[ecs["tier"] == "lps", "ec"].tolist()}
    ec_sets["broad"] = ec_sets["core"] + ecs.loc[ecs["tier"] == "host_glycan", "ec"].tolist()
    ec_name = dict(zip(ecs["ec"], ecs["name"])); ec_gene = dict(zip(ecs["ec"], ecs["gene"].fillna("")))
    scores = pd.read_csv(os.path.join(S4, "enzyme_scores.csv"), dtype={"sample_name": str, "ffq_protocol": str, "microbiotype": str, "upf_quartile": str, "collection_year": str,
                                                                        "dmm_K2": str, "dmm_K4": str, "dmm_K10": str, "dmm_component": str}, keep_default_na=False, na_values=[""])
    for ccol in ("ffq_protocol", "microbiotype", "upf_quartile", "collection_year", "dmm_K2", "dmm_K4", "dmm_K10"):
        scores[ccol] = scores[ccol].fillna("")
    scores["year_bin"] = scores["collection_year"].map(year_bin)
    global MT_ORDER
    MT_ORDER = [m for m in MT_ORDER if (scores["microbiotype"] == m).any()]   # step 25 produced UPF-low and neutral only
    co = pd.read_csv(COORDS, dtype={"sample_name": str})[["sample_name", "tumap1", "tumap2", "phenograph"]]
    scores = scores.merge(co, on="sample_name", how="left")
    scores["phenograph"] = scores["phenograph"].fillna("")

    # --- DMM fits (R; resumable) ----------------------------------------------------------------------------------------
    assigns = {}
    for matrix, ec_list in ec_sets.items():
        ddir = os.path.join(OUT_DIR, f"dmm_{matrix}"); os.makedirs(ddir, exist_ok=True)
        if not os.path.exists(os.path.join(ddir, "assignments_all_K.csv")):
            counts = prof[[f"copies_{e}" for e in ec_list]].round().astype(int).T
            counts.index = ec_list; counts.index.name = "ec"
            counts.to_csv(os.path.join(ddir, "counts.tsv"), sep="\t")
            log_cmd(cmd_log, f"# {matrix}: {counts.shape[0]} ECs x {counts.shape[1]:,} samples, rounded copies; samples with zero total: {int((counts.sum(axis=0) == 0).sum())}")
            run([RSCRIPT, "dmm_enzyme.R", os.path.join(ddir, "counts.tsv"), ddir, str(K_MAX), str(THREADS), str(SEED)], cmd_log)
        a = pd.read_csv(os.path.join(ddir, "assignments_all_K.csv"), dtype=str)
        pm = pd.read_csv(os.path.join(ddir, "posterior_max_all_K.csv"), dtype={"sample_name": str})
        a = a.merge(pm.rename(columns={f"K{k}": f"posterior_max_K{k}" for k in range(1, K_MAX + 1)}), on="sample_name")
        full = pd.DataFrame({"sample_name": prof.index}).merge(a, on="sample_name", how="left")
        for k in range(1, K_MAX + 1):
            full[f"K{k}"] = full[f"K{k}"].fillna("")
        suffix = "" if matrix == "core" else f"_{matrix}"
        full.to_csv(os.path.join(OUT_DIR, f"assignments_enzyme_all_K{suffix}.csv"), index=False, float_format="%.4f")
        assigns[matrix] = full

    # --- UPF respondents and the random half ---------------------------------------------------------------------------
    resp = scores[scores["upf_quartile"].isin(QS) & (scores["year_bin"] != "unknown")][["sample_name", "upf_quartile", "ffq_protocol", "year_bin", "bloom_pct", "log10_depth", "weighted_nsti"]].copy()
    resp = resp.dropna(subset=["bloom_pct", "log10_depth", "weighted_nsti"]).reset_index(drop=True)
    rng = np.random.default_rng(SEED)
    resp["half"] = np.where(rng.random(len(resp)) < 0.5, "selection", "holdout")
    resp.to_csv(os.path.join(OUT_DIR, "k_selection_split.csv"), index=False)
    n_sel, n_hold = int((resp["half"] == "selection").sum()), int((resp["half"] == "holdout").sum())
    log_cmd(cmd_log, f"# UPF respondents {len(resp):,} (upf_quartile Q1-Q4, known year bin): selection {n_sel:,}, hold-out {n_hold:,}; numpy default_rng({SEED})")

    # --- K selection -------------------------------------------------------------------------------------------------
    ksel_tabs, k_star = [], {}
    for matrix in MATRICES:
        tab, ks = select_k(resp, assigns[matrix][["sample_name"] + [f"K{k}" for k in range(1, K_MAX + 1)]].replace("", np.nan).dropna(), matrix, cmd_log)
        ksel_tabs.append(tab); k_star[matrix] = ks
    ksel = pd.concat(ksel_tabs, ignore_index=True)
    ksel.to_csv(os.path.join(OUT_DIR, "k_selection.csv"), index=False, float_format="%.6g")
    kstar_rows = []
    for matrix in MATRICES:
        for crit in CRITERIA:
            k = k_star[matrix][crit]; r = ksel[(ksel["matrix"] == matrix) & (ksel["K"] == k)].iloc[0]
            kstar_rows.append({"matrix": matrix, "criterion": crit, "K_star": k, "best_v_selection": r[f"best_v_{crit}"], "v_selection": r[f"v_{crit}_selection"],
                               "p_selection": r[f"p_{crit}_selection"], "p_adj_selection": r[f"p_adj_{crit}_selection"], "v_holdout": r[f"v_{crit}_holdout"],
                               "p_holdout": r[f"p_{crit}_holdout"], "p_adj_holdout": r[f"p_adj_{crit}_holdout"], "laplace": r["laplace"], "bic": r["bic"],
                               "laplace_best_K": int(ksel[ksel["matrix"] == matrix].sort_values("laplace")["K"].iloc[0]), "k_star_at_k_max": k == K_MAX,
                               "n_selection": int(r[f"n_{'selection'}"]), "n_holdout": int(r["n_holdout"])})
    kstar = pd.DataFrame(kstar_rows); kstar.to_csv(os.path.join(OUT_DIR, "k_star.csv"), index=False, float_format="%.6g")

    # --- K* labels for every sample (step-7 input) -------------------------------------------------------------------
    em = pd.DataFrame({"sample_name": prof.index})
    solutions = []   # (matrix, criterion, K, label column)
    for matrix in MATRICES:
        for crit in CRITERIA:
            k = k_star[matrix][crit]; col = f"em_{matrix}_{crit}"
            em[col] = em["sample_name"].map(assigns[matrix].set_index("sample_name")[f"K{k}"]).fillna("")
            em[f"{col}_posterior"] = em["sample_name"].map(assigns[matrix].set_index("sample_name")[f"posterior_max_K{k}"])
            em[f"{col}_K"] = k
            solutions.append((matrix, crit, k, col))
    em.to_csv(os.path.join(OUT_DIR, "enzyme_microbiotypes.csv"), index=False, float_format="%.4f")
    uniq = []   # distinct (matrix, K) solutions to characterise, with the criteria that chose them
    for matrix, crit, k, col in solutions:
        hit = [u for u in uniq if u[0] == matrix and u[2] == k]
        if hit:
            hit[0][1].append(crit)
        else:
            uniq.append((matrix, [crit], k, col))
    df = scores.merge(em, on="sample_name", how="left")

    # --- characterisation --------------------------------------------------------------------------------------------
    genus_mats = {m: pd.read_csv(os.path.join(S4, f"genus_contribution_matrix_{MATRICES[m][2]}.tsv.gz"), sep="\t", index_col=0) for m in MATRICES}
    ppm_cols = {m: {e: f"ppm_{e}" for e in ec_sets[m]} for m in MATRICES}
    prof_rows, ct_rows = [], []
    for matrix, crits, k, col in uniq:
        label, score_col, _ = MATRICES[matrix]
        d = df[df[col] != ""]
        gm = genus_mats[matrix]
        share = gm.div(gm.sum(axis=0).where(gm.sum(axis=0) > 0), axis=1)
        comps = sorted(d[col].unique(), key=lambda s: int(s[2:]))
        for comp in comps:
            m = d[col] == comp
            sn = d.loc[m, "sample_name"]
            top = share[share.columns.intersection(sn)].mean(axis=1).sort_values(ascending=False).head(3)
            row = {"matrix": matrix, "criteria": ";".join(crits), "K": k, "component": comp, "n": int(m.sum()), "pct_of_assigned": 100 * m.mean(),
                   f"mean_{score_col}": d.loc[m, score_col].mean(), f"median_{score_col}": d.loc[m, score_col].median(),
                   "median_posterior": d.loc[m, f"{col}_posterior"].median(), "share_posterior_lt_0.8": float((d.loc[m, f"{col}_posterior"] < 0.8).mean()),
                   "median_weighted_nsti": d.loc[m, "weighted_nsti"].median(), "median_total_ec_copies": d.loc[m, "total_ec_copies"].median(),
                   "top_genera": "; ".join(f"{g} {100 * v:.0f}%" for g, v in top.items())}
            for p in ("V4", "V5", "mexico-V5", "none"):
                row[f"pct_protocol_{p}"] = 100 * (d.loc[m, "ffq_protocol"] == p).mean()
            for mt in MT_ORDER:
                row[f"pct_{mt}"] = 100 * (d.loc[m, "microbiotype"] == mt).mean()
            pr = prof.loc[sn]
            for e in ec_sets[matrix]:
                row[f"median_ppm_{e}"] = pr[f"ppm_{e}"].median()
            prof_rows.append(row)
            for gc, glabel in GENUS_CLUSTERINGS.items():
                dd = d[(d[col] == comp) & (d[gc] != "")]
                vc = dd[gc].value_counts()
                for lev, n in vc.items():
                    ct_rows.append({"matrix": matrix, "criteria": ";".join(crits), "K": k, "enzyme_component": comp, "genus_clustering": gc, "genus_cluster": lev,
                                    "n": int(n), "row_pct": 100 * n / len(dd), "col_pct": 100 * n / int((d[gc] == lev).sum())})
    profiles = pd.DataFrame(prof_rows); profiles.to_csv(os.path.join(OUT_DIR, "component_profiles.csv"), index=False, float_format="%.6g")
    crosstab = pd.DataFrame(ct_rows); crosstab.to_csv(os.path.join(OUT_DIR, "crosstab_vs_genus_microbiotypes.csv"), index=False, float_format="%.4g")

    # --- ARI -----------------------------------------------------------------------------------------------------------
    ari_rows = []
    for matrix in MATRICES:
        a = assigns[matrix].set_index("sample_name")
        for k in range(1, K_MAX + 1):
            lab = df["sample_name"].map(a[f"K{k}"]).fillna("")
            row = {"matrix": matrix, "K": k, "is_k_star": ";".join(c for c in CRITERIA if k_star[matrix][c] == k)}
            for gc in GENUS_CLUSTERINGS:
                m = (lab != "") & (df[gc] != "")
                row[f"ari_{gc}"] = adjusted_rand_score(df.loc[m, gc], lab[m]) if m.sum() > 1 else np.nan
                row[f"n_{gc}"] = int(m.sum())
            for other in MATRICES:
                if other != matrix:
                    ko = k_star[other]["four_quartile"]; lo = df["sample_name"].map(assigns[other].set_index("sample_name")[f"K{ko}"]).fillna("")
                    m = (lab != "") & (lo != "")
                    row[f"ari_{other}_K{ko}_four_quartile"] = adjusted_rand_score(lo[m], lab[m])
            ari_rows.append(row)
    ari = pd.DataFrame(ari_rows); ari.to_csv(os.path.join(OUT_DIR, "ari_vs_genus_clusterings.csv"), index=False, float_format="%.4g")

    # --- figures -------------------------------------------------------------------------------------------------------
    def k_curve(ax, matrix, show_legend=True):
        """V versus K for both criteria on both halves, with the 90 %-of-best lines (selection half) and K* markers."""
        t = ksel[ksel["matrix"] == matrix]
        styles = {("four_quartile", "selection"): ("#b2182b", "-", "o"), ("four_quartile", "holdout"): ("#b2182b", "--", "o"),
                  ("q1_vs_q4", "selection"): ("#2166ac", "-", "s"), ("q1_vs_q4", "holdout"): ("#2166ac", "--", "s")}
        for (crit, half), (c, ls, mk) in styles.items():
            ax.plot(t["K"], t[f"v_{crit}_{half}"], ls, color=c, marker=mk, ms=3.5, lw=1, label=f"{CRITERIA[crit].split(' (')[0]}, {half}")
        for crit, c in (("four_quartile", "#b2182b"), ("q1_vs_q4", "#2166ac")):
            ax.axhline(THRESHOLD * t[f"best_v_{crit}"].iloc[0], color=c, lw=0.6, ls=":")
            k = k_star[matrix][crit]
            ax.annotate(f"K* = {k}", (k, t.loc[t['K'] == k, f'v_{crit}_selection'].iloc[0]), textcoords="offset points", xytext=(6, 6 if crit == "four_quartile" else -10), color=c, fontsize=6.5)
        ax.set_xlabel("K (DMM components)"); ax.set_ylabel("Cramer's V (component x UPF quartile)"); ax.set_xticks(range(1, K_MAX + 1))
        ax.set_title(f"{MATRICES[matrix][0].split(' (')[0]}: K* = {k_star[matrix]['four_quartile']} (four-quartile), {k_star[matrix]['q1_vs_q4']} (Q1 vs Q4)", loc="left")
        if show_legend:
            ax.legend(frameon=False, fontsize=6)

    def laplace_curve(ax, matrix):
        t = ksel[ksel["matrix"] == matrix]
        ax.plot(t["K"], t["laplace"], "o-", color="#444444", ms=3.5, lw=1, label="Laplace")
        ax2 = ax.twinx(); ax2.plot(t["K"], t["bic"], "s--", color="#888888", ms=3, lw=0.8, label="BIC"); ax2.set_ylabel("BIC", fontsize=6.5); ax2.tick_params(labelsize=6)
        ax.set_xlabel("K"); ax.set_ylabel("Laplace approximation (lower = better)"); ax.set_xticks(range(1, K_MAX + 1))
        kb = int(t.sort_values("laplace")["K"].iloc[0])
        ax.set_title(f"{MATRICES[matrix][0].split(' (')[0]}: Laplace / BIC per K (minimum at K = {kb})", loc="left")
    fig, axes = plt.subplots(2, 3, figsize=(11, 6), constrained_layout=True)
    for j, matrix in enumerate(MATRICES):
        k_curve(axes[0, j], matrix, show_legend=(j == 0)); laplace_curve(axes[1, j], matrix)
    fig.suptitle(f"K selection of the enzyme microbiotypes: Cramer's V of DMM component x UPF quartile (within FFQ protocol) on the selection half (n = {n_sel:,}; solid) and the hold-out half "
                 f"(n = {n_hold:,}; dashed); dotted = {THRESHOLD:.0%} of the best selection-half V; K* = smallest K above it. {SCOREABLE_NOTE}", fontsize=7, x=0.01, ha="left")
    save_figure(fig, os.path.join(OUT_DIR, "k_selection")); plt.close(fig)
    for matrix in MATRICES:
        fig, ax = panel_figure((4.6, 3.4)); k_curve(ax, matrix); save_panel(fig, OUT_DIR, "k_selection", f"{matrix}_cramers_v")
        fig, ax = panel_figure((4.6, 3.4)); laplace_curve(ax, matrix); save_panel(fig, OUT_DIR, "k_selection", f"{matrix}_laplace")

    emb = df[df["tumap1"].notna()]

    def tumap_panel(ax, col, title, label_size=7):
        """Every enzyme component in its own colour on the step-26 t-UMAP, labelled at its median position (box), unassigned samples light grey."""
        lab = emb[col].astype(str)
        comps = sorted([c for c in lab.unique() if c], key=lambda s: int(s[2:]))
        ax.scatter(emb["tumap1"], emb["tumap2"], s=0.8, c="#e0e0e0", linewidths=0, rasterized=True)
        for j, cl in enumerate(comps):
            m = (lab == cl).to_numpy()
            ax.scatter(emb.loc[m, "tumap1"], emb.loc[m, "tumap2"], s=0.9, c=PALETTE[j % len(PALETTE)], linewidths=0, rasterized=True)
        for j, cl in enumerate(comps):
            m = (lab == cl).to_numpy()
            if m.sum() >= MIN_N:
                ax.text(emb.loc[m, "tumap1"].median(), emb.loc[m, "tumap2"].median(), f"{cl}\nn={int(m.sum()):,}", fontsize=label_size, fontweight="bold", ha="center", va="center",
                        bbox=dict(boxstyle="round,pad=0.15", fc="white", ec=PALETTE[j % len(PALETTE)], lw=0.6, alpha=0.9))
        x0, x1 = emb["tumap1"].quantile([0.001, 0.999]); y0, y1 = emb["tumap2"].quantile([0.001, 0.999])
        ax.set_xlim(x0 - 0.05 * (x1 - x0), x1 + 0.05 * (x1 - x0)); ax.set_ylim(y0 - 0.1 * (y1 - y0), y1 + 0.1 * (y1 - y0))
        ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel("t-UMAP 1"); ax.set_ylabel("t-UMAP 2"); ax.set_title(title, loc="left")
        for sp in ax.spines.values():
            sp.set_visible(True); sp.set_linewidth(0.5)
    fig, axes = plt.subplots(1, len(uniq), figsize=(3.5 * len(uniq), 3.6), constrained_layout=True)
    for ax, (matrix, crits, k, col) in zip(np.atleast_1d(axes), uniq):
        tumap_panel(ax, col, f"{MATRICES[matrix][0].split(' (')[0]}: K* = {k} ({' + '.join(c.replace('_', ' ') for c in crits)})")
    fig.suptitle(f"Enzyme microbiotypes at K* on the step-26 t-UMAP (genus-level embedding; n = {len(emb):,} samples on the map); labels at the component medians. {SCOREABLE_NOTE}",
                 fontsize=7, x=0.01, ha="left")
    save_figure(fig, os.path.join(OUT_DIR, "tumap_enzyme_microbiotypes")); plt.close(fig)
    for matrix, crits, k, col in uniq:
        fig, ax = panel_figure((4.6, 4.4))
        tumap_panel(ax, col, f"Enzyme microbiotypes of the {MATRICES[matrix][0]} at K* = {k} ({' + '.join(c.replace('_', ' ') for c in crits)}) on the step-26 t-UMAP\n"
                             f"n = {len(emb):,} samples; labels at component medians; grey = no set copies (unassigned)")
        save_panel(fig, OUT_DIR, "tumap_enzyme_microbiotypes", f"{matrix}_K{k}")

    def heat_panel(ax, matrix, crits, k, cbar=True):
        """Rows = ECs, columns = components: colour = row-wise z-score of log10(median ppm + 1), text = median ppm; n per component in the column label."""
        p = profiles[(profiles["matrix"] == matrix) & (profiles["K"] == k)].set_index("component")
        mat = p[[f"median_ppm_{e}" for e in ec_sets[matrix]]].T
        mat.index = [f"{e} {ec_gene.get(e, '') or ec_name.get(e, '')[:34]}" for e in ec_sets[matrix]]
        lg = np.log10(mat.to_numpy(dtype=float) + 1)
        z = (lg - lg.mean(axis=1, keepdims=True)) / np.where(lg.std(axis=1, keepdims=True) > 0, lg.std(axis=1, keepdims=True), 1)
        im = ax.imshow(z, aspect="auto", cmap="RdBu_r", vmin=-2, vmax=2)
        ax.set_xticks(range(mat.shape[1])); ax.set_xticklabels([f"{c}\nn={int(p.loc[c, 'n']):,}" for c in mat.columns])
        ax.set_yticks(range(mat.shape[0])); ax.set_yticklabels(mat.index, fontsize=6)
        for i in range(mat.shape[0]):
            for j in range(mat.shape[1]):
                ax.text(j, i, f"{mat.iat[i, j]:,.0f}", ha="center", va="center", fontsize=5.5)
        ax.set_title(f"{MATRICES[matrix][0]}, K* = {k} ({' + '.join(c.replace('_', ' ') for c in crits)}): median ppm per component", loc="left")
        for sp in ax.spines.values():
            sp.set_visible(False)
        if cbar:
            cb = plt.colorbar(im, ax=ax, fraction=0.04, pad=0.02); cb.set_label("row z-score of log10(median ppm + 1)")
    heights = [max(1.4, 0.22 * len(ec_sets[m]) + 1.0) for m, _, _, _ in uniq]
    fig, axes = plt.subplots(len(uniq), 1, figsize=(7.6, sum(heights)), gridspec_kw={"height_ratios": heights}, constrained_layout=True)
    for ax, (matrix, crits, k, col) in zip(np.atleast_1d(axes), uniq):
        heat_panel(ax, matrix, crits, k)
    fig.suptitle(f"EC profile of each enzyme microbiotype (median relative abundance in ppm of total EC copies; colour = within-EC z-score across components). {SCOREABLE_NOTE}", fontsize=7, x=0.01, ha="left")
    save_figure(fig, os.path.join(OUT_DIR, "ec_profile_heatmap")); plt.close(fig)
    for matrix, crits, k, col in uniq:
        fig, ax = panel_figure((7.0, max(2.0, 0.26 * len(ec_sets[matrix]) + 1.4))); heat_panel(ax, matrix, crits, k)
        save_panel(fig, OUT_DIR, "ec_profile_heatmap", f"{matrix}_K{k}")

    base = {mt: 100 * (df["microbiotype"] == mt).sum() / (df["microbiotype"] != "").sum() for mt in MT_ORDER}

    def comp_panel(ax, matrix, crits, k, col, show_legend=True):
        """Stacked % of genus microbiotype (UPF-low / neutral / UPF-high) per enzyme component, cohort composition as dashed cumulative lines."""
        d = df[(df[col] != "") & (df["microbiotype"] != "")]
        comps = sorted(d[col].unique(), key=lambda s: int(s[2:]))
        ct = pd.crosstab(d[col], d["microbiotype"]).reindex(index=comps, columns=MT_ORDER, fill_value=0)
        pct = ct.div(ct.sum(axis=1), axis=0) * 100
        x = np.arange(len(comps)); bottom = np.zeros(len(comps))
        for mt in MT_ORDER:
            ax.bar(x, pct[mt], bottom=bottom, color=MT_COLOURS[mt], width=0.75, edgecolor="white", linewidth=0.5, label=mt if show_legend else None); bottom += pct[mt].to_numpy()
        cum = 0
        for mt in MT_ORDER[:-1]:
            cum += base[mt]; ax.axhline(cum, color="k", ls="--", lw=0.7)
        for xi, c in zip(x, comps):
            ax.text(xi, 101, f"n={int(ct.loc[c].sum()):,}", ha="center", va="bottom", fontsize=6)
        ax.set_xticks(x); ax.set_xticklabels(comps); ax.set_ylim(0, 112); ax.set_yticks([0, 25, 50, 75, 100]); ax.set_ylabel("% of the component's samples")
        ax.set_title(f"{MATRICES[matrix][0].split(' (')[0]} K* = {k}", loc="left")
        if show_legend:
            ax.legend(frameon=False, title="genus microbiotype", loc="upper left", bbox_to_anchor=(1.0, 1.0))
    fig, axes = plt.subplots(1, len(uniq), figsize=(3.4 * len(uniq) + 1.2, 3.2), constrained_layout=True)
    for j, (ax, (matrix, crits, k, col)) in enumerate(zip(np.atleast_1d(axes), uniq)):
        comp_panel(ax, matrix, crits, k, col, show_legend=(j == len(uniq) - 1))
    fig.suptitle(f"Genus microbiotype (step 25) composition of every enzyme microbiotype at K*; samples with both labels (n = {int(((df['microbiotype'] != '') & (df[uniq[0][3]] != '')).sum()):,}). {SCOREABLE_NOTE}", fontsize=7, x=0.01, ha="left")
    save_figure(fig, os.path.join(OUT_DIR, "genus_microbiotype_composition")); plt.close(fig)
    for matrix, crits, k, col in uniq:
        fig, ax = panel_figure((4.4, 3.4)); comp_panel(ax, matrix, crits, k, col); save_panel(fig, OUT_DIR, "genus_microbiotype_composition", f"{matrix}_K{k}")
    write_panels_readme(OUT_DIR, STEP)

    # --- codebook ------------------------------------------------------------------------------------------------------
    cb = em.copy()
    for ccol in cb.columns:
        cb[ccol] = cb[ccol].map(lambda x: "" if (x is None or (isinstance(x, float) and np.isnan(x))) else (f"{x:.4g}" if isinstance(x, float) else str(x)))
    n_pop, n_empty = write_variable_codebook(cb, os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
                                             title=f"AGP-enzyme-analysis step 6 - enzyme microbiotypes at K* (enzyme_microbiotypes.csv), cohort {COHORT}")

    # --- report ----------------------------------------------------------------------------------------------------------
    def fmt(x, f="{:.3f}"):
        return "" if pd.isna(x) else f.format(x)
    lines = [f"# Step 6 - enzyme microbiotypes (DMM on the enzyme EC count matrices; cohort {COHORT})", "",
             f"DMM (R 4.5.0 DirichletMultinomial, dmm_enzyme.R adapted from AGP step 23; seed {SEED} + K; K = 1..{K_MAX}) on the rounded per-sample copies of: core = {len(ec_sets['core'])} ECs, "
             f"broad = {len(ec_sets['broad'])} ECs, LPS = {len(ec_sets['lps'])} ECs. {SCOREABLE_NOTE}", "",
             f"K selection on the UPF respondents (within-protocol UPF quartile, known year bin, covariates present): n = {len(resp):,}; selection half {n_sel:,}, hold-out half {n_hold:,} "
             f"(numpy default_rng({SEED})). Primary criterion: Cramer's V of component x quartile over Q1-Q4; sensitivity: V of component x (Q1 vs Q4) (step 25). Rule: smallest K > 1 with "
             f"V >= {THRESHOLD:.0%} of the best selection-half V. Adjusted p: multinomial LR test of the quartile term with ffq_protocol, year bin, bloom %, log10 depth and sample NSTI.", "",
             "## K* per matrix and criterion", "", "| matrix | criterion | K* | best V (sel) | V sel | p sel | adj p sel | V hold-out | p hold-out | adj p hold-out | Laplace | Laplace-best K |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in kstar.itertuples():
        lines.append(f"| {r.matrix} | {r.criterion} | **{r.K_star}**{' (= K_MAX)' if r.k_star_at_k_max else ''} | {r.best_v_selection:.3f} | {r.v_selection:.3f} | {r.p_selection:.2g} | {fmt(r.p_adj_selection, '{:.2g}')} | {r.v_holdout:.3f} | "
                     f"{r.p_holdout:.2g} | {fmt(r.p_adj_holdout, '{:.2g}')} | {r.laplace:,.0f} | {r.laplace_best_K} |")
    at_max = kstar[kstar["k_star_at_k_max"]]
    lines += ["", f"K* = K_MAX ({K_MAX}) for: " + (", ".join(f"{r.matrix} / {r.criterion}" for r in at_max.itertuples()) if len(at_max) else "none") +
              ". Where K* sits at the boundary the selection-half V has not plateaued within K = 1..8 and the rule returns the largest K tested, not an optimum; the hold-out V and p "
              "(and the adjusted p) say whether the chosen solution carries any UPF signal at all. A selection-half chi-square p > 0.05 at every K means no K aligns with the quartiles."]
    for matrix in MATRICES:
        t = ksel[ksel["matrix"] == matrix]
        lines += ["", f"## {MATRICES[matrix][0]}: every K", "",
                  "| K | Laplace | BIC | components | V 4Q sel | V 4Q hold | adj p 4Q sel | adj p 4Q hold | V Q1Q4 sel | V Q1Q4 hold | adj p Q1Q4 sel | adj p Q1Q4 hold | chosen |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for r in t.itertuples():
            ch = ", ".join(c for c in CRITERIA if getattr(r, f"chosen_{c}"))
            lines.append(f"| {r.K} | {r.laplace:,.0f} | {r.bic:,.0f} | {r.n_components_nonempty} | {r.v_four_quartile_selection:.3f} | {r.v_four_quartile_holdout:.3f} | {fmt(r.p_adj_four_quartile_selection, '{:.2g}')} | "
                         f"{fmt(r.p_adj_four_quartile_holdout, '{:.2g}')} | {r.v_q1_vs_q4_selection:.3f} | {r.v_q1_vs_q4_holdout:.3f} | {fmt(r.p_adj_q1_vs_q4_selection, '{:.2g}')} | {fmt(r.p_adj_q1_vs_q4_holdout, '{:.2g}')} | {ch} |")
    lines += ["", "## Components at K*", ""]
    for matrix, crits, k, col in uniq:
        score_col = MATRICES[matrix][1]
        p = profiles[(profiles["matrix"] == matrix) & (profiles["K"] == k)]
        lines += [f"### {MATRICES[matrix][0]}, K* = {k} ({', '.join(crits)})", "",
                  f"| component | n | % | mean {score_col} | median posterior | % posterior < 0.8 | median NSTI | % {' / '.join(MT_ORDER)} | top genera (mean per-sample share) | " + " | ".join(f"{e}" for e in ec_sets[matrix][:6]) + (" | ..." if len(ec_sets[matrix]) > 6 else "") + " |",
                  "|---|---|---|---|---|---|---|---|---|" + "---|" * min(6, len(ec_sets[matrix])) + ("---|" if len(ec_sets[matrix]) > 6 else "")]
        for r in p.to_dict("records"):
            lines.append(f"| {r['component']} | {r['n']:,} | {r['pct_of_assigned']:.1f} | {r[f'mean_{score_col}']:,.0f} | {r['median_posterior']:.3f} | {100 * r['share_posterior_lt_0.8']:.1f} | {r['median_weighted_nsti']:.4f} | "
                         + " / ".join(f"{r[f'pct_{mt}']:.0f}" for mt in MT_ORDER) + f" | {r['top_genera']} | " + " | ".join(f"{r[f'median_ppm_{e}']:,.0f}" for e in ec_sets[matrix][:6]) + (" | " if len(ec_sets[matrix]) > 6 else "") + " |")
        lines.append("")
    lines += ["## Adjusted Rand index against the genus clusterings (every K; K* marked)", "", "| matrix | K | K* of | " + " | ".join(GENUS_CLUSTERINGS.values()) + " |", "|---|---|---|" + "---|" * len(GENUS_CLUSTERINGS)]
    for r in ari.to_dict("records"):
        lines.append(f"| {r['matrix']} | {r['K']} | {r['is_k_star']} | " + " | ".join(f"{r[f'ari_{gc}']:.3f}" for gc in GENUS_CLUSTERINGS) + " |")
    lines += ["", "ARI between the enzyme matrices at the four-quartile K*: " + "; ".join(f"{r['matrix']} K{r['K']} vs {c.replace('ari_', '').replace('_four_quartile', '')} = {r[c]:.3f}"
              for r in ari.to_dict("records") if "four_quartile" in r["is_k_star"]
              for c in ari.columns if c.startswith("ari_") and c.endswith("_four_quartile") and not c.startswith(f"ari_{r['matrix']}_") and pd.notna(r[c])) + ".", "",
              f"Codebook: {n_pop} populated variables, {n_empty} empty.", "", "## Outputs", ""] + \
             [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in ["dmm_<matrix>/ (fits; counts.tsv sample-level)", "assignments_enzyme_all_K.csv (+ _broad, _lps; sample-level, cluster only)",
              "enzyme_microbiotypes.csv (sample-level, cluster only)", "k_selection_split.csv (sample-level, cluster only)", "k_selection.csv", "k_star.csv", "component_profiles.csv",
              "crosstab_vs_genus_microbiotypes.csv", "ari_vs_genus_clusterings.csv", "k_selection.png", "tumap_enzyme_microbiotypes.png", "ec_profile_heatmap.png", "genus_microbiotype_composition.png",
              "panels/", "variable_codebook.md", "commands.sh"]]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")

    # --- notes for the docs ----------------------------------------------------------------------------------------------
    kc = kstar.set_index(["matrix", "criterion"])
    ari_core = ari[(ari["matrix"] == "core") & (ari["K"] == k_star["core"]["four_quartile"])].iloc[0]
    notes = [f"# notes_for_docs - {STEP} (cohort {COHORT})", "", "## README step row", "",
             f"| 6 | enzyme microbiotypes | `scp/{STEP}/main.py`, `dmm_enzyme.R` | step-4 profiles / scores / genus matrices, AGP steps 25 / 26 | `metadata/{STEP}/k_selection.csv`, `k_star.csv` "
             f"(core K* = {k_star['core']['four_quartile']} four-quartile / {k_star['core']['q1_vs_q4']} Q1-vs-Q4; broad {k_star['broad']['four_quartile']} / {k_star['broad']['q1_vs_q4']}; LPS {k_star['lps']['four_quartile']} / {k_star['lps']['q1_vs_q4']}), "
             f"`enzyme_microbiotypes.csv` (cluster only), `component_profiles.csv`, `crosstab_vs_genus_microbiotypes.csv`, `ari_vs_genus_clusterings.csv`, 4 figures + panels |", "",
             "## Decisions rows", "",
             "| DMM on rounded copies of the scoreable set ECs; no prevalence filter / 'other' pool | the matrix is a pre-specified set of 5-26 ECs; zero-total features dropped, zero-total samples unassigned |",
             f"| K selection: four-quartile Cramer's V (primary) with the step-25 Q1-vs-Q4 V as sensitivity; {THRESHOLD:.0%}-of-best rule on a random half, reported on the other half | PLAN.md section 5; both reported because the criteria can disagree |",
             f"| random half drawn with numpy default_rng({SEED}) over all UPF respondents | same seed value as step 25, but the split is not R's sample() and covers Q2 / Q3 too; the Q1-vs-Q4 criterion uses the Q1 + Q4 members of the same halves |",
             "| adjusted test adds sample NSTI to the step-25 covariates | an enzyme-UPF association that tracks NSTI would be a reference-coverage artefact (PLAN.md section 3) |",
             "| sensitivity branches not run | no PICRUSt2 run for noabx / noabx-all |", "",
             "## METHODS paragraph", "",
             f"Enzyme microbiotypes. Dirichlet-multinomial mixtures (R 4.5.0, DirichletMultinomial, seeds as the genus microbiotypes) were fitted for K = 1-{K_MAX} to the rounded per-sample copies of the "
             f"{len(ec_sets['core'])} scoreable core mucin-degradation ECs (primary matrix), of the {len(ec_sets['broad'])} scoreable core + host-glycan ECs (broad variant) and of the {len(ec_sets['lps'])} scoreable Lpx / WaaA ECs "
             f"(secondary). K was chosen on the {len(resp):,} UPF respondents split at random into a selection half (n = {n_sel:,}) and a hold-out half (n = {n_hold:,}): the primary criterion was Cramer's V of "
             f"component x UPF quartile over all four within-protocol quartiles, the sensitivity criterion the step-25 V of component x (Q1 vs Q4); K* was the smallest K reaching {THRESHOLD:.0%} of the best selection-half V, "
             f"and the hold-out V, chi-square p and a multinomial likelihood-ratio p adjusted for FFQ protocol, collection-year bin, bloom %, log10 depth and sample NSTI are reported. Components were characterised by their "
             f"median EC relative abundances, scores, dominant contributing genera (step 4) and cross-tabulated (adjusted Rand index) against the genus microbiotypes, the genus DMM components at K = 2 / 4 / 10 and the Phenograph clusters.", "",
             "## RESULTS paragraph", "",
             f"For the core matrix the four-quartile criterion chose K* = {k_star['core']['four_quartile']} (selection V = {kc.loc[('core', 'four_quartile'), 'v_selection']:.3f}, hold-out V = {kc.loc[('core', 'four_quartile'), 'v_holdout']:.3f}, "
             f"hold-out adjusted p = {fmt(kc.loc[('core', 'four_quartile'), 'p_adj_holdout'], '{:.2g}')}) and the Q1-vs-Q4 criterion K* = {k_star['core']['q1_vs_q4']} (hold-out V = {kc.loc[('core', 'q1_vs_q4'), 'v_holdout']:.3f}, "
             f"adjusted p = {fmt(kc.loc[('core', 'q1_vs_q4'), 'p_adj_holdout'], '{:.2g}')}); the Laplace minimum was at K = {int(kc.loc[('core', 'four_quartile'), 'laplace_best_K'])}. "
             f"For the broad matrix K* = {k_star['broad']['four_quartile']} / {k_star['broad']['q1_vs_q4']} and for the LPS matrix K* = {k_star['lps']['four_quartile']} / {k_star['lps']['q1_vs_q4']} "
             f"(hold-out V {kc.loc[('lps', 'four_quartile'), 'v_holdout']:.3f} / {kc.loc[('lps', 'q1_vs_q4'), 'v_holdout']:.3f}). The core enzyme microbiotypes at the four-quartile K* agreed only weakly with the genus clusterings "
             f"(ARI vs genus microbiotype {ari_core['ari_microbiotype']:.3f}, vs DMM K = 4 {ari_core['ari_dmm_K4']:.3f}, vs DMM K = 10 {ari_core['ari_dmm_K10']:.3f}, vs Phenograph {ari_core['ari_phenograph']:.3f}). "
             f"Component sizes and EC profiles: component_profiles.csv.", "",
             "## Not run", "", "Sensitivity branches noabx / noabx-all (no PICRUSt2 run)."]
    with open(os.path.join(OUT_DIR, "notes_for_docs.md"), "w") as fh:
        fh.write("\n".join(notes) + "\n")
    log_cmd(cmd_log, f"# finished in {time.time() - t0:.0f} s; panels {panel_count(OUT_DIR)}")
    cmd_log.close()
    print("K*: " + "; ".join(f"{m} {c} = {k_star[m][c]}" for m in MATRICES for c in CRITERIA) + f"; ARI core vs genus microbiotype = {ari_core['ari_microbiotype']:.3f} -> {OUT_DIR}/report.md")


if __name__ == "__main__":
    if "--write-sbatch" in sys.argv[1:]:
        write_sbatch()
    else:
        main()
