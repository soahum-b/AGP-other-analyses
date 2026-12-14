#!/usr/bin/env python3
"""
Step 31: alpha diversity against ultra-processed food and HEI-2010 (primary cohort only).

The four step-20 alpha metrics at 1,250 reads (observed ASVs, Shannon, Pielou evenness, Faith's PD) against four diet
exposures - UPF % of energy, UPF % of food weight, UPF % of food weight without beverages (step 14.2) and the HEI-2010
total (step 24.2) - among FFQ respondents:
    Spearman     rho and p, within each FFQ protocol (V4, V5, mexico-V5) and pooled
    OLS          alpha ~ exposure + year_bin + bloom_pct + log10_depth, within protocol; pooled adds ffq_protocol as a factor
                 (statsmodels, HC3 robust SE); the slope is reported per 10 units of the exposure (10 % of energy or weight,
                 10 HEI points) and as a standardised beta (SD of alpha per SD of exposure); Benjamini-Hochberg across the
                 16 pooled tests (4 metrics x 4 exposures), per model family
Nothing is excluded from the cohort; the tests use respondents with the exposure, the alpha metric and a known collection
year. Branches: steps 19/20 (rarefaction, core diversity) are not run in the sensitivity branches, so this step is PRIMARY
ONLY; it exits with a message if the alpha columns are absent.

Inputs   ../../metadata/2026-12-13-24.2-link-hei-all-protocols/agp_metadata_cohort_hei.tsv.gz   (alpha columns <metric>_d1250 from step 20)
Outputs  ../../metadata/<step>/alpha_vs_diet.csv            every metric x exposure x stratum: n, rho, p, slope per 10 units, 95% CI, p, std beta, q_BH
         ../../metadata/<step>/alpha_vs_diet_input.csv      the respondent rows used (sample_name, exposures, alpha, covariates)
         ../../metadata/<step>/alpha_vs_upf.png             4 panels: alpha vs UPF % energy by protocol, with the adjusted slopes
         ../../metadata/<step>/alpha_vs_diet_heatmap.png    standardised adjusted beta for every metric x exposure x stratum
         ../../metadata/<step>/{variable_codebook.md, commands.sh, report.md}
Run      cd AGP-analysis/scp/2026-12-13-31-alpha-diversity-vs-upf && MPLBACKEND=Agg /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python main.py
"""

import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, "../lib")
from figio import save_figure, panel_figure, save_panel, write_panels_readme, panel_count  # noqa: E402  (2026-12-14: PNG + SVG + PDF per figure; panels)
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy.stats import spearmanr

STEP = os.path.basename(os.getcwd())
META = f"../../metadata/{os.environ.get('AGP_HEI_STEP', '2026-12-13-24.2-link-hei-all-protocols')}/agp_metadata_cohort_hei.tsv.gz"   # 2026-12-13: AGP_HEI_STEP selects 24.3 (reviewed NOVA key) when set; default 24.2
OUT_DIR = f"../../metadata/{STEP}"
ALPHA = {"observed_features_d1250": "observed ASVs", "shannon_d1250": "Shannon", "pielou_evenness_d1250": "Pielou evenness", "faith_pd_d1250": "Faith's PD"}
EXPOSURES = {"upf_pct_energy": "UPF % energy", "upf_pct_grams": "UPF % food weight", "upf_pct_grams_excl_beverages": "UPF % food weight, no beverages",
             "hei_total": "HEI-2010 total"}
COVARIATES = "C(year_bin) + bloom_pct + log10_depth"
YEAR_BINS = {"2012": "2012-2013", "2013": "2012-2013", "2022": "2022+", "2023": "2022+", "2024": "2022+", "2025": "2022+", "2026": "2022+"}
COHORT = os.environ.get("AGP_COHORT", "primary")
COLORS = {"V4": "#4477AA", "V5": "#EE6677", "mexico-V5": "#228833"}


def year_bin(y):
    """Map a collection year (any type) to its YEAR_BINS label; an unbinned all-digit year is returned as its own string, anything else as 'unknown'."""
    y = str(y)
    return YEAR_BINS.get(y, y if y.isdigit() else "unknown")


def bh(p):
    """Benjamini-Hochberg adjusted q-values for an array-like of p-values, returned in the input order and capped at 1."""
    p = np.asarray(p, dtype=float); n = len(p); order = np.argsort(p); ranked = np.empty(n)
    q = p[order] * n / (np.arange(n) + 1); q = np.minimum.accumulate(q[::-1])[::-1]
    ranked[order] = np.minimum(q, 1.0)
    return ranked


def fit(df, alpha, exposure, pooled):
    """Spearman + covariate-adjusted OLS of one alpha metric against one exposure on df (complete cases)."""
    d = df[[alpha, exposure, "year_bin", "bloom_pct", "log10_depth", "ffq_protocol"]].dropna()
    d = d[d["year_bin"] != "unknown"]
    out = {"n": len(d)}
    if len(d) < 20:
        return out
    rho, p = spearmanr(d[exposure], d[alpha])
    out.update({"spearman_rho": rho, "spearman_p": p})
    d = d.rename(columns={alpha: "y", exposure: "x"})
    formula = "y ~ x + " + COVARIATES + (" + C(ffq_protocol)" if pooled else "")
    m = smf.ols(formula, data=d).fit(cov_type="HC3")
    b, se = m.params["x"], m.bse["x"]; ci = m.conf_int().loc["x"]
    out.update({"slope_per_10": 10 * b, "slope_lo": 10 * ci[0], "slope_hi": 10 * ci[1], "slope_p": m.pvalues["x"],
                "std_beta": b * d["x"].std() / d["y"].std(), "model_r2": m.rsquared, "n_fit": int(m.nobs),
                "unadjusted_slope_per_10": 10 * smf.ols("y ~ x", data=d).fit().params["x"],
                "alpha_mean": d["y"].mean(), "alpha_sd": d["y"].std(), "exposure_mean": d["x"].mean(), "exposure_sd": d["x"].std()})
    return out


def draw_figures(resp, protocols, res, panels=False):
    """Draw alpha_vs_upf (the four alpha metrics against UPF % energy, points by protocol with the adjusted slope per protocol) and alpha_vs_diet_heatmap
    (standardised betas per exposure x stratum) from the respondent frame `resp`, the `protocols` list and the results table `res`. Saves png/svg/pdf in OUT_DIR;
    panels=True also writes one panel per metric / exposure under OUT_DIR/panels/ with a README.
    """
    # ---- figure 1: alpha vs UPF % energy, 4 panels, points by protocol, adjusted pooled slope drawn at covariate means ----
    plt.rcParams.update({"font.size": 8, "axes.titlesize": 8, "axes.labelsize": 8, "legend.fontsize": 7, "xtick.labelsize": 6, "ytick.labelsize": 6})

    def scatter_panel(ax, a, alab):   # 2026-12-14: the former loop body, shared by the combined figure and the stand-alone panel
        """Scatter alpha metric `a` (label `alab`) against UPF % energy on `ax`, points coloured by protocol, each protocol's adjusted slope drawn through its means,
        and the pooled rho / slope / q in the title; closes over resp, protocols and res.
        """
        d = resp.dropna(subset=[a, "upf_pct_energy"])
        for p in protocols:
            m = d["ffq_protocol"] == p
            ax.scatter(d.loc[m, "upf_pct_energy"], d.loc[m, a], s=4, alpha=0.35, c=COLORS.get(p, "k"), linewidths=0, label=f"{p} (n = {int(m.sum()):,})", rasterized=True)
        for p in protocols:
            r = res[(res["alpha_metric"] == a) & (res["exposure"] == "upf_pct_energy") & (res["stratum"] == p)].iloc[0]
            m = d["ffq_protocol"] == p
            if pd.notna(r.get("slope_per_10")):
                xs = np.linspace(d.loc[m, "upf_pct_energy"].quantile(0.02), d.loc[m, "upf_pct_energy"].quantile(0.98), 20)
                ys = d.loc[m, a].mean() + (r["slope_per_10"] / 10) * (xs - d.loc[m, "upf_pct_energy"].mean())
                ax.plot(xs, ys, color=COLORS.get(p, "k"), lw=1.6)
        rp = res[(res["alpha_metric"] == a) & (res["exposure"] == "upf_pct_energy") & (res["stratum"] == "pooled")].iloc[0]
        ax.set_title(f"{alab} falls with UPF (Spearman rho {rp['spearman_rho']:+.2f})\nadjusted slope {rp['slope_per_10']:+.2g} per 10 % energy, q = {rp['slope_q_bh']:.1g}", fontsize=8, loc="left")
        ax.set_xlabel("UPF, % of energy (NOVA 4)"); ax.set_ylabel(alab + " (1,250 reads)"); ax.margins(0.04)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)

    fig, axes = plt.subplots(2, 2, figsize=(8.0, 6.4), constrained_layout=True)
    for ax, (a, alab) in zip(axes.ravel(), ALPHA.items()):
        scatter_panel(ax, a, alab)
    axes[0, 0].legend(fontsize=7, frameon=False, markerscale=2.5, title="FFQ protocol (line = adjusted slope)", title_fontsize=7)
    for i, ax in enumerate(axes.ravel()):
        ax.text(-0.14, 1.08, "abcd"[i], transform=ax.transAxes, fontsize=10, fontweight="bold", va="bottom", ha="left")
    save_figure(fig, os.path.join(OUT_DIR, "alpha_vs_upf"), dpi=200); plt.close(fig)
    if panels:   # 2026-12-14: one stand-alone figure per alpha metric (OUT_DIR/panels/alpha_vs_upf__<metric>)
        for a, alab in ALPHA.items():
            fig, ax = panel_figure((4.4, 3.6))
            scatter_panel(ax, a, alab)
            ax.set_title(ax.get_title(loc="left") + f"; {COHORT} cohort", fontsize=8, loc="left")
            ax.legend(fontsize=7, frameon=False, markerscale=2.5, title="FFQ protocol (line = adjusted slope)", title_fontsize=7)
            save_panel(fig, OUT_DIR, "alpha_vs_upf", a.replace("_d1250", ""))

    # ---- figure 2: heat map of standardised adjusted betas ----
    strata = protocols + ["pooled"]
    vmax = float(res["std_beta"].abs().max()) or 0.1

    def heat_panel(ax, e, elab):   # 2026-12-14: the former loop body, shared by the combined figure and the stand-alone panel
        """Heat map of the standardised adjusted betas of exposure `e` on `ax` (alpha metrics x strata, '*' when q_BH < 0.05), titled `elab`; returns the image for a
        colour bar. Closes over res, strata and vmax.
        """
        mat = res[res["exposure"] == e].pivot(index="alpha_label", columns="stratum", values="std_beta").reindex(index=list(ALPHA.values()), columns=strata)
        pm = res[res["exposure"] == e].pivot(index="alpha_label", columns="stratum", values="slope_q_bh").reindex(index=list(ALPHA.values()), columns=strata)
        im = ax.imshow(mat.values.astype(float), cmap="RdBu_r", vmin=-vmax, vmax=vmax, aspect="auto")
        for i in range(mat.shape[0]):
            for j in range(mat.shape[1]):
                v, q = mat.values[i, j], pm.values[i, j]
                if pd.notna(v):
                    ax.text(j, i, f"{v:+.2f}" + ("*" if pd.notna(q) and q < 0.05 else ""), ha="center", va="center", fontsize=6)
        ax.set_xticks(range(len(strata))); ax.set_xticklabels(strata, rotation=45, ha="right", fontsize=6)
        ax.set_yticks(range(len(ALPHA))); ax.set_yticklabels(list(ALPHA.values()), fontsize=6); ax.set_title(elab, fontsize=7)
        return im

    fig, axes = plt.subplots(1, len(EXPOSURES), figsize=(2.3 * len(EXPOSURES) + 0.8, 2.6), constrained_layout=True, sharey=True)
    for ax, (e, elab) in zip(np.atleast_1d(axes), EXPOSURES.items()):
        im = heat_panel(ax, e, elab)
    cb_ = fig.colorbar(im, ax=np.atleast_1d(axes).tolist(), shrink=0.8); cb_.set_label("standardised beta\n(SD alpha per SD exposure)", fontsize=7); cb_.ax.tick_params(labelsize=6)
    fig.suptitle("Alpha diversity falls with UPF and rises with HEI in the pooled and V4 strata; V5 is near zero (adjusted standardised beta; * q_BH < 0.05)", fontsize=8, x=0.01, ha="left")
    save_figure(fig, os.path.join(OUT_DIR, "alpha_vs_diet_heatmap"), dpi=200); plt.close(fig)
    if panels:   # 2026-12-14: one stand-alone heat map per exposure (OUT_DIR/panels/alpha_vs_diet_heatmap__<exposure>), each with its own colour bar
        for e, elab in EXPOSURES.items():
            fig, ax = panel_figure((3.6, 3.0))
            im = heat_panel(ax, e, elab)
            ax.set_title(f"Alpha diversity vs {elab}, per FFQ protocol and pooled\nadjusted standardised beta; * q_BH < 0.05; {COHORT} cohort", fontsize=8, loc="left")
            cb_ = fig.colorbar(im, ax=ax, shrink=0.8); cb_.set_label("standardised beta\n(SD alpha per SD exposure)", fontsize=7); cb_.ax.tick_params(labelsize=6)
            save_panel(fig, OUT_DIR, "alpha_vs_diet_heatmap", e)
        readme = write_panels_readme(OUT_DIR, STEP)
        print(f"panels: {panel_count(OUT_DIR)} written under {os.path.dirname(readme)}")


def main():
    """Relate the four step-20 alpha metrics to UPF (% energy, % weight, % weight excl.

    beverages) and HEI in FFQ respondents, per protocol and pooled (Spearman; OLS with HC3 SE, year / bloom / depth adjusted; BH per stratum), and draw the figures.
    Writes alpha_vs_diet_input.csv, alpha_vs_diet.csv, commands.sh, variable_codebook.md and report.md under OUT_DIR; in a sensitivity branch (or without the alpha
    columns) writes a not-run report.md only; --figures-only / --panels redraw from the saved tables.
    """
    if "--figures-only" in sys.argv[1:] or "--panels" in sys.argv[1:]:   # 2026-12-14: redraw both figures (png/svg/pdf) from the saved tables; nothing else touched; --panels adds the single panels
        f_res, f_in = os.path.join(OUT_DIR, "alpha_vs_diet.csv"), os.path.join(OUT_DIR, "alpha_vs_diet_input.csv")
        if not (os.path.exists(f_res) and os.path.exists(f_in)):
            print(f"--figures-only: {f_res} not found (step 31 is primary-cohort only; cohort {COHORT}); nothing to redraw"); return
        res, resp = pd.read_csv(f_res), pd.read_csv(f_in)
        draw_figures(resp, sorted(resp["ffq_protocol"].astype(str).unique()), res, panels="--panels" in sys.argv[1:])
        print(f"--figures-only: redrew alpha_vs_upf and alpha_vs_diet_heatmap as png/svg/pdf in {OUT_DIR}; tables, codebook and report untouched"); return
    if not os.path.exists(META):
        sys.exit(f"{META} not found")
    meta = pd.read_csv(META, sep="\t", dtype=str, keep_default_na=False)
    missing = [a for a in ALPHA if a not in meta.columns]
    if missing or COHORT != "primary":
        os.makedirs(OUT_DIR, exist_ok=True)
        msg = (f"# Step 31 - not run in cohort {COHORT}\n\nThe alpha-diversity columns {missing or list(ALPHA)} come from step 20 (core diversity on the "
               "rarefied table), which is not run in the sensitivity branches (see scp/lib/make_branch.py). This step is primary-cohort only.\n")
        open(os.path.join(OUT_DIR, "report.md"), "w").write(msg); print(msg); return
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "commands.sh"), "w") as fh:
        fh.write(f"# commands run by scp/{STEP}/main.py\ncd scp/{STEP} && MPLBACKEND=Agg python main.py\n")
    n_cohort = len(meta)
    df = meta[["sample_name", "ffq_protocol", "collection_year", "bloom_pct", "reads_after_blooms"] + list(ALPHA) + list(EXPOSURES)].copy()
    for col in list(ALPHA) + list(EXPOSURES) + ["bloom_pct", "reads_after_blooms"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df["log10_depth"] = np.log10(df["reads_after_blooms"])
    df["year_bin"] = df["collection_year"].map(year_bin)
    resp = df[(df["ffq_protocol"] != "") & df[list(EXPOSURES)].notna().any(axis=1)].copy()
    resp.drop(columns=["collection_year", "reads_after_blooms"]).to_csv(os.path.join(OUT_DIR, "alpha_vs_diet_input.csv"), index=False)
    protocols = sorted(resp["ffq_protocol"].unique())

    rows = []
    for a, alab in ALPHA.items():
        for e, elab in EXPOSURES.items():
            for stratum in protocols + ["pooled"]:
                sub = resp if stratum == "pooled" else resp[resp["ffq_protocol"] == stratum]
                r = fit(sub, a, e, pooled=(stratum == "pooled"))
                rows.append({"alpha_metric": a, "alpha_label": alab, "exposure": e, "exposure_label": elab, "stratum": stratum, **r})
    res = pd.DataFrame(rows)
    for stratum in protocols + ["pooled"]:
        m = (res["stratum"] == stratum) & res["slope_p"].notna()
        res.loc[m, "slope_q_bh"] = bh(res.loc[m, "slope_p"])
        m2 = (res["stratum"] == stratum) & res["spearman_p"].notna()
        res.loc[m2, "spearman_q_bh"] = bh(res.loc[m2, "spearman_p"])
    res.to_csv(os.path.join(OUT_DIR, "alpha_vs_diet.csv"), index=False)

    draw_figures(resp, protocols, res, panels=True)   # a full run writes the panels too (2026-12-14)

    # ---- codebook ----
    cb = [f"# Variable codebook - step {STEP}", "", "## alpha_vs_diet.csv (one row per alpha metric x exposure x stratum)", "",
          "| column | meaning |", "|---|---|",
          "| alpha_metric / alpha_label | step-20 alpha column (rarefied to 1,250 reads) |",
          "| exposure / exposure_label | diet variable: upf_pct_energy, upf_pct_grams, upf_pct_grams_excl_beverages (step 14.2), hei_total (step 24.2) |",
          "| stratum | FFQ protocol (V4, V5, mexico-V5) or pooled (protocol as a factor in the OLS) |",
          "| n | respondents with the exposure, the metric and a known collection year |",
          "| spearman_rho, spearman_p, spearman_q_bh | Spearman correlation (unadjusted); BH across the 16 tests of the stratum |",
          "| slope_per_10, slope_lo, slope_hi, slope_p, slope_q_bh | OLS slope of alpha per 10 units of exposure (10 % or 10 HEI points), 95% CI and p (HC3 SE), adjusted for year_bin, bloom_pct, log10_depth (+ ffq_protocol when pooled); BH across the stratum's 16 tests |",
          "| std_beta | slope x SD(exposure) / SD(alpha) |",
          "| unadjusted_slope_per_10 | the same slope without covariates |",
          "| model_r2, n_fit | OLS R2 and rows fitted |",
          "| alpha_mean, alpha_sd, exposure_mean, exposure_sd | descriptive, on the fitted rows |", "",
          "## alpha_vs_diet_input.csv", "", f"Respondent rows ({len(resp):,}): sample_name, ffq_protocol, bloom_pct, the four alpha columns, the four exposures, log10_depth, year_bin."]
    open(os.path.join(OUT_DIR, "variable_codebook.md"), "w").write("\n".join(cb) + "\n")

    # ---- report ----
    def tab(stratum):
        """Markdown table lines of the results of one `stratum`: per alpha metric x exposure, n, Spearman rho (p), adjusted slope with CI, p, q_BH and standardised
        beta, '(n < 20)' when not fitted; closes over res.
        """
        d = res[res["stratum"] == stratum]
        rows = ["| alpha metric | exposure | n | Spearman rho (p) | adjusted slope per 10 units (95% CI) | p | q_BH | std beta |", "|---|---|---|---|---|---|---|---|"]
        for r in d.itertuples():
            if pd.isna(r.spearman_rho):
                rows.append(f"| {r.alpha_label} | {r.exposure_label} | {r.n} | (n < 20) | | | | |"); continue
            rows.append(f"| {r.alpha_label} | {r.exposure_label} | {r.n:,} | {r.spearman_rho:+.3f} ({r.spearman_p:.2g}) | {r.slope_per_10:+.3g} ({r.slope_lo:+.3g} to {r.slope_hi:+.3g}) | "
                        f"{r.slope_p:.2g} | {r.slope_q_bh:.2g} | {r.std_beta:+.3f} |")
        return rows
    n_by = {e: int(resp[e].notna().sum()) for e in EXPOSURES}
    pooled = res[res["stratum"] == "pooled"]
    sig = pooled[pooled["slope_q_bh"] < 0.05]
    lines = [f"# Step 31 - alpha diversity (1,250 reads) vs UPF and HEI-2010, {COHORT} cohort", "",
             f"Cohort rows {n_cohort:,}; FFQ respondents with at least one exposure {len(resp):,} (" + ", ".join(f"{p} {int((resp['ffq_protocol'] == p).sum()):,}" for p in protocols) + "); "
             f"with UPF % energy {n_by['upf_pct_energy']:,}, UPF % weight {n_by['upf_pct_grams']:,}, UPF % weight excl. beverages {n_by['upf_pct_grams_excl_beverages']:,}, HEI total {n_by['hei_total']:,}.", "",
             "Spearman is unadjusted. OLS: `alpha ~ exposure + C(year_bin) + bloom_pct + log10_depth` (+ `C(ffq_protocol)` pooled), HC3 robust SE; slope per 10 units of the exposure; "
             "BH over the 16 tests of each stratum. Alpha column names are those of step 20 (`observed_features_d1250`, `shannon_d1250`, `pielou_evenness_d1250`, `faith_pd_d1250`).", "",
             "## Pooled (protocol as covariate)", ""] + tab("pooled")
    for p in protocols:
        lines += ["", f"## Within protocol {p}", ""] + tab(p)
    lines += ["", f"## Pooled associations with q_BH < 0.05: {len(sig)}", ""] + \
             ([f"- {r.alpha_label} vs {r.exposure_label}: slope {r.slope_per_10:+.3g} per 10 units (95% CI {r.slope_lo:+.3g} to {r.slope_hi:+.3g}), p = {r.slope_p:.2g}, q = {r.slope_q_bh:.2g}, rho = {r.spearman_rho:+.3f}" for r in sig.itertuples()] or ["(none)"]) + \
             ["", "Figures: `alpha_vs_upf.png` (4 panels, UPF % energy), `alpha_vs_diet_heatmap.png` (standardised betas, every exposure and stratum).", "",
              "Sensitivity branches: steps 19/20 are not run there, so this step is primary-only (no branch report).", "",
              "## Outputs", ""] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
              ["alpha_vs_diet.csv", "alpha_vs_diet_input.csv", "alpha_vs_upf.png", "alpha_vs_diet_heatmap.png", "variable_codebook.md", "commands.sh"]]
    open(os.path.join(OUT_DIR, "report.md"), "w").write("\n".join(lines) + "\n")
    print(f"respondents={len(resp)} pooled_sig={len(sig)} " + "; ".join(
        f"{r.alpha_label}/{r.exposure}: rho={r.spearman_rho:+.3f} slope10={r.slope_per_10:+.3g} p={r.slope_p:.2g}" for r in pooled.itertuples() if pd.notna(r.spearman_rho)))
    print(f"report: {os.path.join(OUT_DIR, 'report.md')}")


if __name__ == "__main__":
    main()
