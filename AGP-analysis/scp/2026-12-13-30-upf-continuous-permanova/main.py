#!/usr/bin/env python3
"""
Step 30: ultra-processed food as a continuous PERMANOVA term.

Steps 25 and 29 asked whether the UPF extremes (Q1 vs Q4) sort into clusters. This step asks the simpler, cluster-free
question: how much of the community distance between respondents does the UPF share of energy explain once the
technical covariates are in the model? vegan::adonis2 (R 4.5.0, vegan 2.7.3; 999 permutations, seed 20261213,
by = "margin" so every term is adjusted for the others, plus the whole-model test) on each distance matrix with
three models:
    A  distance ~ upf_pct_energy + ffq_protocol + year_bin + bloom_pct + log10_depth        (UPF continuous)
    B  distance ~ upf_q4         + ffq_protocol + year_bin + bloom_pct + log10_depth        (UPF Q4 vs Q1-Q3; quartiles within protocol)
    C  distance ~ hei_total      + ffq_protocol + year_bin + bloom_pct + log10_depth        (HEI-2010 total, continuous)
Sample set: FFQ respondents with UPF % energy AND an HEI total AND a known collection year (one set for all three
models, so the R2 are comparable). year_bin: 2012-2013, 2014, ..., 2021, 2022+ (as steps 25-29); log10_depth =
log10(reads_after_blooms).

Distance matrices
    primary cohort   the four step-20 matrices (unweighted / weighted UniFrac, Bray-Curtis, Jaccard on the table
                     rarefied to 1,250 reads), taken from the step-22 TSV exports when they exist, otherwise exported here
                     from the .qza (qiime tools export); PLUS Bray-Curtis on the step-26 log2(ppm + 1) genus table
                     (feature set of step 23), computed in R (vegdist) - the metric the sensitivity branches have.
    sensitivity branches   only the genus-table Bray-Curtis (steps 19, 20 and 22 are not run there - see make_branch.py);
                     the step-20 matrices are skipped and the report says so.

    main.py --write-sbatch     write run.sbatch (8 CPU / 48 GB / 4 h), then: sbatch run.sbatch
    main.py                    run (inside the job, or on a node for a branch)
    main.py --report-only      reuse every permanova_*.csv that exists (fit only the missing ones); rebuild the figure and report

Inputs   ../../metadata/2026-12-13-24.2-link-hei-all-protocols/agp_metadata_cohort_hei.tsv.gz
         ../../metadata/2026-12-10-22-technical-permanova/<metric>_distance_matrix.tsv   (primary; or step-20 beta/*.qza)
         ../../metadata/2026-12-11-26-mcculloch-ordination/mcculloch/genus_ppm.csv
         permanova_upf.R (this folder)
Outputs  ../../metadata/<step>/model_input.csv                   the respondent set with the model variables
         ../../metadata/<step>/permanova_<metric>_<model>.csv    adonis2 tables (margin + whole model)
         ../../metadata/<step>/permanova_upf_all.csv            everything stacked
         ../../metadata/<step>/permanova_upf_r2.png             marginal R2 of the diet term per metric and model
         ../../metadata/<step>/{variable_codebook.md, commands.sh, report.md}
Run      cd AGP-analysis/scp/2026-12-13-30-upf-continuous-permanova
         /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python main.py --write-sbatch && sbatch run.sbatch
"""

import os
import shutil
import subprocess
import sys

import numpy as np
import pandas as pd

STEP = os.path.basename(os.getcwd())
PYTHON = os.environ.get("STEP_PYTHON", "/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python")
RSCRIPT = os.environ.get("RSCRIPT", "/software/rhel9/manual/install/r/4.5.0/bin/Rscript")   # module r/4.5.0, vegan 2.7.3
QIIME = os.environ.get("QIIME", "/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/qiime")
META = f"../../metadata/{os.environ.get('AGP_HEI_STEP', '2026-12-13-24.2-link-hei-all-protocols')}/agp_metadata_cohort_hei.tsv.gz"   # 2026-12-13: AGP_HEI_STEP selects 24.3 (reviewed NOVA key) when set; default 24.2
DM22 = "../../metadata/2026-12-10-22-technical-permanova"
BETA20 = "../../metadata/2026-12-10-20-core-diversity/beta"
PPM26 = "../../metadata/2026-12-11-26-mcculloch-ordination/mcculloch/genus_ppm.csv"
OUT_DIR = f"../../metadata/{STEP}"
METRICS20 = ["unweighted_unifrac", "weighted_unifrac", "bray_curtis", "jaccard"]
GENUS_METRIC = "genus_bray_log2ppm"
MODELS = {"A_upf_continuous": "upf_pct_energy", "B_upf_q4_vs_rest": "upf_q4", "C_hei_continuous": "hei_total"}
COVARIATES = "ffq_protocol+year_bin+bloom_pct+log10_depth"
PERMUTATIONS = 999
SEED = 20261213
THREADS = 8
YEAR_BINS = {"2012": "2012-2013", "2013": "2012-2013", "2022": "2022+", "2023": "2022+", "2024": "2022+", "2025": "2022+", "2026": "2022+"}
COHORT = os.environ.get("AGP_COHORT", "primary")

SBATCH = """#!/bin/bash
#SBATCH --job-name=agp30-upf-permanova
#SBATCH --cluster=htc
#SBATCH --partition=htc
#SBATCH --cpus-per-task={threads}
#SBATCH --mem=48000
#SBATCH --time=04:00:00
#SBATCH --mail-user=sba50@pitt.edu
#SBATCH --mail-type=END,FAIL
#SBATCH --output={step_dir}/agp30-upf-permanova_%j.out
#SBATCH --error={step_dir}/agp30-upf-permanova_%j.err
# written by main.py --write-sbatch on {date}
cd {step_dir} || exit 1
export TMPDIR="${{SLURM_SCRATCH:-/tmp}}"
export OMP_NUM_THREADS=1
export AGP_COHORT={cohort}
{python} main.py
"""


def write_sbatch():
    """Write run.sbatch in the current step folder from the SBATCH template (THREADS, this folder's absolute path, PYTHON, COHORT, today's date) and print the sbatch
    command; nothing is submitted.
    """
    with open("run.sbatch", "w") as fh:
        fh.write(SBATCH.format(threads=THREADS, step_dir=os.path.abspath(os.getcwd()), python=PYTHON, cohort=COHORT,
                               date=pd.Timestamp.now().strftime("%Y-%m-%d")))
    print("wrote run.sbatch - submit with: sbatch run.sbatch")


def year_bin(y):
    """Map a collection year (any type) to its YEAR_BINS label; an unbinned all-digit year is returned as its own string, anything else as 'unknown'."""
    y = str(y)
    return YEAR_BINS.get(y, y if y.isdigit() else "unknown")


def quartiles_within_protocol(df, col):
    """Quartile label ('Q1'..'Q4') of column `col` of `df`, cut within each ffq_protocol among the respondents with a value; '' for everyone else.

    Returns a str Series aligned to df.
    """
    v = pd.to_numeric(df[col], errors="coerce"); has = v.notna() & (df["ffq_protocol"] != "")
    q = pd.Series("", index=df.index, dtype=object)
    for p in sorted(df.loc[has, "ffq_protocol"].unique()):
        m = has & (df["ffq_protocol"] == p)
        cuts = v[m].quantile([0.25, 0.5, 0.75]).values
        q[m] = pd.cut(v[m], bins=[-np.inf, *cuts, np.inf], labels=["Q1", "Q2", "Q3", "Q4"]).astype(str)
    return q


def run(cmd, log):
    """Run `cmd` with subprocess after writing the command line to `log`; exit with the stdout/stderr tails on a non-zero return code, otherwise return the captured
    stdout.
    """
    log.write(" ".join(cmd) + "\n"); log.flush()
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"command failed: {' '.join(cmd)}\n{r.stdout[-1500:]}\n{r.stderr[-3000:]}")
    return r.stdout


def draw_figure(res, metrics, n_used, panels=False):
    """Draw permanova_upf_r2 from the stacked adonis2 table `res`: marginal R2 of the diet term of models A / B / C and of the technical covariates of model A, one
    row per distance matrix in `metrics`; `n_used` goes into the title. Saves png/svg/pdf in OUT_DIR, with panels=True one panel per metric under OUT_DIR/panels/
    with a README; returns the diet-term rows of `res`.
    """
    # ---- figure: marginal R2 of every term, one row per distance matrix ----
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    sys.path.insert(0, "../lib")
    from figio import save_figure, panel_figure, save_panel, write_panels_readme, panel_count   # 2026-12-14: PNG + SVG + PDF per figure; panels
    plt.rcParams.update({"font.size": 8, "axes.titlesize": 8, "axes.labelsize": 8, "legend.fontsize": 7, "xtick.labelsize": 6, "ytick.labelsize": 7})
    diet = res[(res["by"] == "margin") & (res["term"] == res["diet_term"])].copy()
    tech = res[(res["by"] == "margin") & (res["term"].isin(["ffq_protocol", "year_bin", "bloom_pct", "log10_depth"])) & (res["model"] == "A_upf_continuous")]
    DIET_STYLE = {"A_upf_continuous": ("#b2182b", "o", "UPF % energy (continuous)"), "B_upf_q4_vs_rest": ("#ef8a62", "s", "UPF Q4 vs Q1-Q3"), "C_hei_continuous": ("#2166ac", "D", "HEI-2010 total")}
    TECH_STYLE = {"ffq_protocol": "s", "year_bin": "^", "bloom_pct": "o", "log10_depth": "D"}
    fig, ax = plt.subplots(figsize=(7.2, 0.7 * len(metrics) + 1.6), constrained_layout=True)
    y = np.arange(len(metrics))[::-1]
    xspan = 100 * max(diet["R2"].max(), tech["R2"].max())
    for term, mk in TECH_STYLE.items():
        vals = [100 * float(tech[(tech["metric"] == m) & (tech["term"] == term)]["R2"].iloc[0]) for m in metrics]
        ax.plot(vals, y - 0.3, mk, color="#7f7f7f", mfc="none", ms=6, mew=0.9, ls="none", label=f"{term} (model A)")
    for model, (col, mk, lab) in DIET_STYLE.items():
        d = diet[diet["model"] == model].set_index("metric").reindex(metrics)
        off = {"A_upf_continuous": 0.26, "B_upf_q4_vs_rest": 0.08, "C_hei_continuous": -0.10}[model]
        ax.plot(100 * d["R2"], y + off, mk, color=col, ms=6, ls="none", label=lab)
        for yi, r2, p in zip(y + off, d["R2"], d["p"]):
            ax.text(100 * r2 + 0.012 * xspan, yi, f"{100 * r2:.2f}%" + ("" if p < 0.05 else f" (p = {p:.2f})"), fontsize=6, color=col, va="center", ha="left")
    ax.set_yticks(y); ax.set_yticklabels([m.replace("_", " ").replace("genus bray log2ppm", "Bray-Curtis, genus log2 ppm") for m in metrics])
    ax.set_xlabel("marginal R2 (% of distance variation), adonis2 by = margin, 999 permutations"); ax.set_xlim(0, xspan * 1.22); ax.set_ylim(-0.55, len(metrics) - 0.55)
    ax.axvline(0, color="k", lw=0.5)
    dmax = 100 * diet["R2"].max(); tmax = 100 * tech["R2"].max()
    ax.set_title(f"Diet terms explain {100 * diet['R2'].min():.2f}-{dmax:.2f}% of community distance after adjustment;\n"
                 f"technical covariates up to {tmax:.2f}% ({n_used:,} respondents, {COHORT} cohort)", loc="left")
    ax.legend(frameon=False, ncol=4, loc="upper center", bbox_to_anchor=(0.5, -0.22))
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    save_figure(fig, os.path.join(OUT_DIR, "permanova_upf_r2"), dpi=200); plt.close(fig)
    if panels:   # 2026-12-14: one stand-alone panel per distance matrix (OUT_DIR/panels/permanova_upf_r2__<metric>); same numbers, same marks
        for m in metrics:
            fig, ax = panel_figure((5.6, 3.2))
            terms = [(model, lab, col, mk, True) for model, (col, mk, lab) in DIET_STYLE.items()] + [(term, f"{term} (model A)", "#7f7f7f", mk, False) for term, mk in TECH_STYLE.items()]
            yy = np.arange(len(terms))[::-1]
            vals = []
            for yi, (key, lab, col, mk, is_diet) in zip(yy, terms):
                if is_diet:
                    r = diet[(diet["metric"] == m) & (diet["model"] == key)].iloc[0]
                else:
                    r = tech[(tech["metric"] == m) & (tech["term"] == key)].iloc[0]
                vals.append(100 * r["R2"])
                ax.plot([0, 100 * r["R2"]], [yi, yi], color=col, lw=0.8, alpha=0.6)
                ax.plot(100 * r["R2"], yi, mk, color=col, mfc=col if is_diet else "none", ms=6, mew=0.9, ls="none")
                ax.text(100 * r["R2"] + 0.012 * xspan, yi, f"{100 * r['R2']:.2f}%" + ("" if r["p"] < 0.05 else f" (p = {r['p']:.2f})"), fontsize=6, color=col, va="center", ha="left")
            ax.set_yticks(yy); ax.set_yticklabels([lab for _, lab, *_ in terms])
            ax.set_xlim(0, max(vals) * 1.35 if max(vals) > 0 else 1); ax.axvline(0, color="k", lw=0.5)
            ax.set_xlabel("marginal R2 (% of distance variation), adonis2 by = margin, 999 permutations")
            mlab = m.replace("_", " ").replace("genus bray log2ppm", "Bray-Curtis, genus log2 ppm")
            dm = diet[diet["metric"] == m]
            ax.set_title(f"{mlab}: diet terms explain {100 * dm['R2'].min():.2f}-{100 * dm['R2'].max():.2f}% of community distance after adjustment\n"
                         f"filled = diet term (its own model), open grey = technical covariate (model A); {n_used:,} respondents, {COHORT} cohort", loc="left")
            for sp in ("top", "right"):
                ax.spines[sp].set_visible(False)
            save_panel(fig, OUT_DIR, "permanova_upf_r2", m)
        readme = write_panels_readme(OUT_DIR, STEP)
        print(f"panels: {panel_count(OUT_DIR)} written under {os.path.dirname(readme)}")
    return diet


def main():
    """Build model_input.csv (respondents with UPF % energy, HEI total, a protocol and a known year), run permanova_upf.R for every distance matrix x model
    (step-20/22 matrices in the primary cohort, Bray-Curtis on step-26 log2 ppm in every cohort), stack the results and draw the figure. Writes
    permanova_<metric>_<model>.csv, permanova_upf_all.csv, commands.sh, variable_codebook.md and report.md under OUT_DIR; --report-only reuses existing per-model
    CSVs, --figures-only / --panels redraw from permanova_upf_all.csv.
    """
    for p in (META, PPM26, RSCRIPT, "permanova_upf.R"):
        if not os.path.exists(p):
            sys.exit(f"{p} not found")
    os.makedirs(OUT_DIR, exist_ok=True)
    if "--figures-only" in sys.argv[1:] or "--panels" in sys.argv[1:]:   # 2026-12-14: redraw permanova_upf_r2 (png/svg/pdf) from the saved table; nothing else touched; --panels adds one figure per metric under panels/
        res = pd.read_csv(os.path.join(OUT_DIR, "permanova_upf_all.csv"))
        draw_figure(res, list(dict.fromkeys(res["metric"])), int(res["n_samples"].iloc[0]), panels="--panels" in sys.argv[1:])
        print(f"--figures-only: redrew permanova_upf_r2 as png/svg/pdf from {OUT_DIR}/permanova_upf_all.csv; PERMANOVA tables, codebook and report untouched")
        return
    report_only = "--report-only" in sys.argv[1:]
    log = open(os.path.join(OUT_DIR, "commands.sh"), "a" if report_only else "w")
    log.write(f"# commands run by scp/{STEP}/main.py (AGP_COHORT={COHORT}){' --report-only' if report_only else ''}\n")

    # ---- model input: respondents with UPF % energy, HEI total and a known year ----
    meta = pd.read_csv(META, sep="\t", dtype=str, keep_default_na=False)
    n_cohort = len(meta)
    meta["year_bin"] = meta["collection_year"].map(year_bin)
    meta["upf_pct_energy_num"] = pd.to_numeric(meta["upf_pct_energy"], errors="coerce")
    meta["hei_total_num"] = pd.to_numeric(meta["hei_total"], errors="coerce")
    meta["upf_quartile_within_protocol"] = quartiles_within_protocol(meta, "upf_pct_energy")
    n_upf = int(meta["upf_pct_energy_num"].notna().sum()); n_hei = int(meta["hei_total_num"].notna().sum())
    keep = meta["upf_pct_energy_num"].notna() & meta["hei_total_num"].notna() & (meta["ffq_protocol"] != "") & (meta["year_bin"] != "unknown")
    n_both = int((meta["upf_pct_energy_num"].notna() & meta["hei_total_num"].notna()).sum())
    mi = meta.loc[keep, ["sample_name", "ffq_protocol", "year_bin", "upf_quartile_within_protocol"]].copy()
    mi["upf_pct_energy"] = meta.loc[keep, "upf_pct_energy_num"].round(4)
    mi["upf_q4"] = np.where(mi["upf_quartile_within_protocol"] == "Q4", "Q4", "Q1-Q3")
    mi["hei_total"] = meta.loc[keep, "hei_total_num"].round(4)
    mi["bloom_pct"] = pd.to_numeric(meta.loc[keep, "bloom_pct"], errors="coerce").round(6)
    mi["log10_depth"] = np.log10(pd.to_numeric(meta.loc[keep, "reads_after_blooms"], errors="coerce")).round(6)
    mi_path = os.path.join(OUT_DIR, "model_input.csv")
    mi.to_csv(mi_path, index=False)

    # ---- distance matrices ----
    sources = {}
    if COHORT == "primary":
        for m in METRICS20:
            tsv = os.path.join(DM22, f"{m}_distance_matrix.tsv")
            if os.path.exists(tsv):
                sources[m] = ("dm", tsv); log.write(f"# {m}: step-22 export {tsv} reused\n")
            else:
                qza = os.path.join(BETA20, f"{m}_distance_matrix.qza")
                if not os.path.exists(qza):
                    sys.exit(f"{qza} not found")
                out = os.path.join(OUT_DIR, f"{m}_export"); run([QIIME, "tools", "export", "--input-path", qza, "--output-path", out], log)
                tsv = os.path.join(OUT_DIR, f"{m}_distance_matrix.tsv"); shutil.move(os.path.join(out, "distance-matrix.tsv"), tsv); shutil.rmtree(out, ignore_errors=True)
                sources[m] = ("dm", tsv)
    else:
        log.write("# sensitivity branch: steps 19/20/22 not run here - the four rarefied-table matrices are skipped\n")
    sources[GENUS_METRIC] = ("ppm", PPM26)

    frames = []
    for metric, (kind, path) in sources.items():
        for model, term in MODELS.items():
            csv = os.path.join(OUT_DIR, f"permanova_{metric}_{model}.csv")
            if report_only and os.path.exists(csv):
                log.write(f"# --report-only: {csv} reused\n")
            else:
                run([RSCRIPT, "permanova_upf.R", kind, path, mi_path, f"{term}+{COVARIATES}", str(PERMUTATIONS), str(THREADS), str(SEED), csv], log)
            r = pd.read_csv(csv); r.insert(0, "model", model); r.insert(0, "metric", metric); r.insert(2, "diet_term", term)
            frames.append(r)
    res = pd.concat(frames, ignore_index=True)
    res.to_csv(os.path.join(OUT_DIR, "permanova_upf_all.csv"), index=False)
    n_used = int(res["n_samples"].iloc[0])

    metrics = list(sources)
    diet = draw_figure(res, metrics, n_used, panels=True)   # a full run writes the per-metric panels too (2026-12-14)

    # ---- codebook for model_input.csv ----
    prot = mi["ffq_protocol"].value_counts(); yb = mi["year_bin"].value_counts().sort_index(); q4 = mi["upf_q4"].value_counts()
    cb = [f"# Variable codebook - step {STEP}: model_input.csv", "", f"One row per respondent in the PERMANOVA sample set (n = {len(mi):,}).", "",
          "| variable | meaning | values / summary |", "|---|---|---|",
          "| sample_name | AGP sample ID | |",
          "| ffq_protocol | VioScreen protocol (step 8.2) | " + ", ".join(f"{k} {v:,}" for k, v in prot.items()) + " |",
          "| year_bin | collection year binned (2012-2013, single years 2014-2021, 2022+) | " + ", ".join(f"{k} {v:,}" for k, v in yb.items()) + " |",
          "| upf_quartile_within_protocol | quartile of upf_pct_energy among the cohort's respondents of the same protocol | " + ", ".join(f"{k} {v:,}" for k, v in mi["upf_quartile_within_protocol"].value_counts().sort_index().items()) + " |",
          f"| upf_pct_energy | UPF (NOVA 4) share of energy, % (step 14.2) | median {mi['upf_pct_energy'].median():.1f}, IQR {mi['upf_pct_energy'].quantile(.25):.1f}-{mi['upf_pct_energy'].quantile(.75):.1f} |",
          "| upf_q4 | Q4 vs Q1-Q3 of the within-protocol UPF quartile | " + ", ".join(f"{k} {v:,}" for k, v in q4.items()) + " |",
          f"| hei_total | HEI-2010 total (step 24.2) | median {mi['hei_total'].median():.1f}, IQR {mi['hei_total'].quantile(.25):.1f}-{mi['hei_total'].quantile(.75):.1f} |",
          f"| bloom_pct | % of reads removed as blooms (step 17) | median {mi['bloom_pct'].median():.2f} |",
          f"| log10_depth | log10(reads_after_blooms) | median {mi['log10_depth'].median():.3f} |", "",
          "permanova_*.csv columns: by (margin / model), term, df, sum_sq, R2, F, p, n_samples, permutations; permanova_upf_all.csv adds metric, model, diet_term."]
    with open(os.path.join(OUT_DIR, "variable_codebook.md"), "w") as fh:
        fh.write("\n".join(cb) + "\n")

    # ---- report ----
    def table(model):
        """Markdown table lines of the marginal terms (Residual and Total dropped) of `model` for every metric: term, df, R2, F, p; closes over res and metrics."""
        d = res[(res["model"] == model) & (res["by"] == "margin") & (~res["term"].isin(["Residual", "Total"]))]
        rows = ["| metric | term | df | R2 | F | p |", "|---|---|---|---|---|---|"]
        for m in metrics:
            for r in d[d["metric"] == m].itertuples():
                rows.append(f"| {m} | {r.term} | {int(r.df)} | {100 * r.R2:.3f}% | {r.F:.2f} | {r.p:.3g} |")
        return rows
    whole = res[(res["by"] == "model") & (res["term"] == "Model")]
    lines = [f"# Step 30 - UPF as a continuous PERMANOVA term (vegan::adonis2, {PERMUTATIONS} permutations, seed {SEED}, by = margin)", "",
             f"Cohort: {COHORT}. Metadata rows {n_cohort:,}; with UPF % energy {n_upf:,}; with HEI total {n_hei:,}; with both {n_both:,}; "
             f"with both, a protocol and a known collection year (the sample set of every model here) **{len(mi):,}** "
             f"(protocol " + ", ".join(f"{k} {v:,}" for k, v in prot.items()) + f"; UPF Q4 {int((mi['upf_q4'] == 'Q4').sum()):,}).", "",
             "Models (each term adjusted for all others): A `~ upf_pct_energy + " + COVARIATES.replace("+", " + ") + "`; B `~ upf_q4 + ...` (Q4 vs Q1-Q3, quartiles within protocol); "
             "C `~ hei_total + ...`.", "",
             "Distance matrices: " + ("the four step-20 matrices (rarefied to 1,250 reads; TSV exports of step 22) and " if COHORT == "primary" else
                                      "steps 19/20/22 are not run in this sensitivity branch, so the four rarefied-table matrices are not available; only ")
             + "Bray-Curtis on log2(ppm + 1) of the step-26 genus table (step-23 feature set: genera with prevalence >= 10% + other).", "",
             "## Diet term: marginal R2 and p", "", "| metric | A: upf_pct_energy R2 (p) | B: upf_q4 R2 (p) | C: hei_total R2 (p) | whole model A R2 (p) |", "|---|---|---|---|---|"]
    for m in metrics:
        cells = []
        for model, term in MODELS.items():
            r = diet[(diet["metric"] == m) & (diet["model"] == model)].iloc[0]
            cells.append(f"{100 * r.R2:.3f}% ({r.p:.3g})")
        wa = whole[(whole["metric"] == m) & (whole["model"] == "A_upf_continuous")].iloc[0]
        lines.append(f"| {m} | " + " | ".join(cells) + f" | {100 * wa.R2:.2f}% ({wa.p:.3g}) |")
    for model in MODELS:
        lines += ["", f"## Model {model}: all marginal terms", ""] + table(model)
    lines += ["", "## Whole models", "", "| metric | model | df | R2 | F | p |", "|---|---|---|---|---|---|"] + \
             [f"| {r.metric} | {r.model} | {int(r.df)} | {100 * r.R2:.2f}% | {r.F:.2f} | {r.p:.3g} |" for r in whole.itertuples()] + \
             ["", "R2 is the share of the distance variation attributable to the term after the other terms (marginal). The diet terms are compared "
              "with the technical covariates in the same model (figure). Nothing here is causal: it is the size of the diet-composition association "
              "in respondents after protocol, era, bloom and depth adjustment.", "",
              "## Outputs", ""] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
              ["permanova_upf_all.csv", "model_input.csv", "variable_codebook.md", "permanova_upf_r2.png", "commands.sh"] +
              [f"permanova_{m}_{mo}.csv" for m in metrics for mo in MODELS]]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    log.close()
    print(f"cohort={COHORT} n={len(mi)} " + "; ".join(f"{r.metric}/{r.model} R2={100 * r.R2:.3f}% p={r.p:.3g}" for r in diet.itertuples()))
    print(f"report: {os.path.join(OUT_DIR, 'report.md')}")


if __name__ == "__main__":
    if "--write-sbatch" in sys.argv[1:]:
        write_sbatch()
    else:
        main()
