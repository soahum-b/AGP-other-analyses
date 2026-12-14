#!/usr/bin/env python3
"""
Step 25: choose the number of microbiotypes by how the ultra-processed-food share projects onto them.

Decision (README 2026-12-11): the DMM of step 23 is kept unsupervised and its fits for K = 1..10 are
reused; this step picks the resolution. Among FFQ respondents the UPF extremes (Q1 = lowest, Q4 =
highest quartile of % energy from NOVA-4 foods) are cross-tabulated with the K components. Quartiles
are cut WITHIN FFQ PROTOCOL (V4 / V5 / mexico-V5, column ffq_protocol from step 24.2; method since
2026-12-13): the UPF share is not comparable across the three VioScreen instruments (step 14.2), so
each respondent's Q1-Q4 label is relative to the in-cohort respondents of the same protocol, and Q1 vs
Q4 is balanced within protocol by construction. On a random half of the Q1+Q4 respondents (the
selection half) the separation is measured (Cramer's V; the odds ratio of Q4 vs Q1 in the most
UPF-enriched component; the share of Q1+Q4 samples in the two most polarised components; and a
likelihood-ratio test of UPF in a multinomial model that already contains ffq_protocol, year bin,
bloom % and log depth - ffq_protocol is a covariate because cluster membership, unlike the quartile
label, is not balanced across protocols). K* is the
SMALLEST K whose Cramer's V reaches THRESHOLD x the best K's. The same metrics on the other half are
the honest report. Components are then merged by their UPF profile - odds ratio of Q4 vs Q1 >= 1.5
is "UPF-high", <= 1/1.5 "UPF-low", otherwise "neutral" - and the merged groups are the final
microbiotypes, with a group posterior per sample. HEI-2010 (step 24) is then projected onto the final
groups as an independent check; it takes no part in the choice of K or the merging.

    main.py --write-sbatch     write run.sbatch (4 CPU / 32 GB / 4 h), then: sbatch run.sbatch
    main.py                    run (inside the job)

Inputs   ../../metadata/2026-12-11-23-microbiotypes/dmm/dmm_fits_all_K.rds
         ../../metadata/${AGP_HEI_STEP:-2026-12-13-24.2-link-hei-all-protocols}/agp_metadata_cohort_hei.tsv.gz
Outputs  ../../metadata/<step>/resolve/   k_selection_upf.csv, merge_map.csv, sample_microbiotype_final.csv,
                                        crosstab_upf_quartile_by_microbiotype.csv, crosstab_hei_quartile_by_microbiotype.csv,
                                        validation_half_final_by_upf_extreme.csv, summary.txt
         ../../metadata/<step>/ffq_input.csv                                   what R saw (sample, within-protocol quartiles, ffq_protocol + covariates)
         ../../metadata/<step>/agp_metadata_cohort_microbiotype_final.tsv.gz   step-24.2 metadata + upf_quartile (within protocol), dmm_component, microbiotype, microbiotype_posterior
         ../../metadata/<step>/{variable_codebook.md, variable_codebook.csv, commands.sh, report.md}
Run      cd AGP-analysis/scp/2026-12-11-25-diet-aligned-microbiotypes
         /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py --write-sbatch && sbatch run.sbatch
"""

import gzip
import os
import subprocess
import sys

import numpy as np
import pandas as pd

STEP = os.path.basename(os.getcwd())
sys.path.insert(0, "../lib")
try:
    from codebook.main import write_variable_codebook
except ModuleNotFoundError:
    sys.exit(f"../lib/codebook/main.py not found - run this from inside scp/{STEP}")

PYTHON = os.environ.get("STEP_PYTHON", "/ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python")
RSCRIPT = os.environ.get("RSCRIPT", "/software/rhel9/manual/install/r/4.5.0/bin/Rscript")   # module r/4.5.0
FITS = "../../metadata/2026-12-11-23-microbiotypes/dmm/dmm_fits_all_K.rds"
# input moved from step 24 to step 24.2 on 2026-12-13 (HEI and UPF for all VioScreen protocols); since 2026-12-13 the folder can be
# switched with AGP_HEI_STEP (e.g. 2026-12-13-24.3-link-hei-upf-reviewed = reviewed NOVA key, step 14.3) - unset, nothing changes
HEI_STEP = os.environ.get("AGP_HEI_STEP", "2026-12-13-24.2-link-hei-all-protocols")
META = f"../../metadata/{HEI_STEP}/agp_metadata_cohort_hei.tsv.gz"
OUT_DIR = f"../../metadata/{STEP}"
RES_DIR = os.path.join(OUT_DIR, "resolve")
UPF_COLUMN = "upf_pct_energy"       # % energy from NOVA-4 foods (step 14, primary definition)
THRESHOLD = 0.90
SEED = 20261211
YEAR_BINS = {"2012": "2012-2013", "2013": "2012-2013", "2022": "2022+", "2023": "2022+", "2024": "2022+", "2025": "2022+", "2026": "2022+"}

SBATCH = """#!/bin/bash
#SBATCH --job-name=agp25-resolve
#SBATCH --cluster=htc
#SBATCH --partition=htc
#SBATCH --cpus-per-task=4
#SBATCH --mem=32000
#SBATCH --time=04:00:00
#SBATCH --mail-user=sba50@pitt.edu
#SBATCH --mail-type=END,FAIL
#SBATCH --output={step_dir}/agp25-resolve_%j.out
#SBATCH --error={step_dir}/agp25-resolve_%j.err
# written by main.py --write-sbatch on {date}
cd {step_dir} || exit 1
export TMPDIR="${{SLURM_SCRATCH:-/tmp}}"
{python} main.py
"""


def write_sbatch():
    """Write run.sbatch in the current step folder from the SBATCH template (this folder's absolute path, PYTHON, today's date) and print the sbatch command; nothing
    is submitted.
    """
    with open("run.sbatch", "w") as fh:
        fh.write(SBATCH.format(step_dir=os.path.abspath(os.getcwd()), python=PYTHON, date=pd.Timestamp.now().strftime("%Y-%m-%d")))
    print("wrote run.sbatch - submit with: sbatch run.sbatch")


def run(cmd, log):
    """Run `cmd` with subprocess, writing the command line and then the last 20 lines of its stdout (prefixed '# R: ') to `log`; exit with the stdout/stderr tails on
    a non-zero return code. Returns None.
    """
    log.write(" ".join(cmd) + "\n"); log.flush()
    r = subprocess.run(cmd, capture_output=True, text=True)
    log.write("".join(f"# R: {l}\n" for l in r.stdout.strip().splitlines()[-20:]))
    if r.returncode != 0:
        sys.exit(f"command failed: {' '.join(cmd)}\n{r.stdout[-1500:]}\n{r.stderr[-3000:]}")


def year_bin(y):
    """Map a collection year (any type) to its YEAR_BINS label; an unbinned all-digit year is returned as its own string, anything else as 'unknown'."""
    y = str(y)
    return YEAR_BINS.get(y, y if y.isdigit() else "unknown")


def main():
    """Build the FFQ input (UPF/HEI quartiles + covariates), run resolve.R, join final labels, report."""
    for p in (FITS, META, RSCRIPT, "resolve.R"):
        if not os.path.exists(p):
            sys.exit(f"{p} not found - run steps 23 and 24 first")
    os.makedirs(RES_DIR, exist_ok=True)
    log = open(os.path.join(OUT_DIR, "commands.sh"), "w")
    log.write(f"# commands run by scp/{STEP}/main.py\n")
    meta = pd.read_csv(META, sep="\t", dtype=str, keep_default_na=False)

    upf = pd.to_numeric(meta[UPF_COLUMN], errors="coerce")
    has = upf.notna()
    # quartiles cut WITHIN FFQ protocol (2026-12-13): the UPF share is not comparable across the V4 / V5 / mexico-V5
    # instruments (step 14.2), so Q1-Q4 are defined per protocol and ffq_protocol is a covariate in the adjusted test.
    meta["upf_quartile"] = ""
    cuts_by_protocol = {}
    for p in sorted(set(meta.loc[has, "ffq_protocol"])):
        m = has & (meta["ffq_protocol"] == p)
        cuts = upf[m].quantile([0.25, 0.5, 0.75]).values
        cuts_by_protocol[p] = (int(m.sum()), cuts)
        meta.loc[m, "upf_quartile"] = pd.cut(upf[m], bins=[-np.inf, *cuts, np.inf], labels=["Q1", "Q2", "Q3", "Q4"]).astype(str)
    cuts = cuts_by_protocol[max(cuts_by_protocol, key=lambda p: cuts_by_protocol[p][0])][1]   # largest protocol's cuts, for the report line
    ffq = meta.loc[has, ["sample_name", "upf_quartile", "hei_quartile", "ffq_protocol", "collection_year", "bloom_pct", "reads_after_blooms"]].copy()
    ffq["year_bin"] = ffq["collection_year"].map(year_bin)
    ffq["log10_depth"] = np.log10(pd.to_numeric(ffq["reads_after_blooms"], errors="coerce"))
    ffq = ffq[ffq["year_bin"] != "unknown"]
    ffq_path = os.path.join(OUT_DIR, "ffq_input.csv")
    ffq[["sample_name", "upf_quartile", "hei_quartile", "ffq_protocol", "year_bin", "bloom_pct", "log10_depth"]].to_csv(ffq_path, index=False)

    run([RSCRIPT, "resolve.R", FITS, ffq_path, RES_DIR, str(SEED), str(THRESHOLD)], log)

    ksel = pd.read_csv(os.path.join(RES_DIR, "k_selection_upf.csv"))
    mm = pd.read_csv(os.path.join(RES_DIR, "merge_map.csv"))
    final = pd.read_csv(os.path.join(RES_DIR, "sample_microbiotype_final.csv"), dtype={"sample_name": str})
    ct_upf = pd.read_csv(os.path.join(RES_DIR, "crosstab_upf_quartile_by_microbiotype.csv"), index_col=0)
    ct_hei = pd.read_csv(os.path.join(RES_DIR, "crosstab_hei_quartile_by_microbiotype.csv"), index_col=0)
    summ = dict(l.split("=", 1) for l in open(os.path.join(RES_DIR, "summary.txt")).read().split("\n") if "=" in l)
    xk = pd.read_csv(os.path.join(RES_DIR, "crosstab_quartiles_by_component_all_K.csv"))
    k_star = int(summ["K_star"])

    f = final.set_index("sample_name")
    meta["dmm_component"] = meta["sample_name"].map(f["dmm_component"]).fillna("")
    meta["microbiotype"] = meta["sample_name"].map(f["microbiotype"]).fillna("")
    meta["microbiotype_posterior"] = meta["sample_name"].map(f["microbiotype_posterior"]).map(lambda x: "" if pd.isna(x) else f"{x:.4f}")
    meta_out = os.path.join(OUT_DIR, "agp_metadata_cohort_microbiotype_final.tsv.gz")
    with gzip.open(meta_out, "wt", newline="") as fh:
        meta.to_csv(fh, sep="\t", index=False)
    n_populated, n_empty = write_variable_codebook(
        meta, os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
        title="AGP metadata codebook - cohort with final microbiotypes", subset=meta["has_ffq"].str.lower().eq("true"), subset_label="FFQ respondents")

    def pct_table(ct):
        """Markdown table rows of the crosstab `ct`: one row per index level with its total n and the row percentage of every column."""
        pct = ct.div(ct.sum(axis=1), axis=0) * 100
        return [f"| {idx} | {int(ct.loc[idx].sum()):,} | " + " | ".join(f"{pct.loc[idx, c]:.1f}" for c in ct.columns) + " |" for idx in ct.index]
    sizes = meta["microbiotype"].replace("", np.nan).value_counts()
    lines = [
        "# Step 25 - diet-aligned resolution of the microbiotypes (UPF selects K; HEI projected afterwards)",
        "",
        f"Input metadata: `{META}` (AGP_HEI_STEP = {HEI_STEP}).", "",
        f"UPF variable: `{UPF_COLUMN}`; respondents with a value: {int(has.sum()):,}; quartiles cut within FFQ protocol - cut-points (% energy): " + "; ".join(f"{p} (n = {n:,}) {c[0]:.1f} / {c[1]:.1f} / {c[2]:.1f}" for p, (n, c) in cuts_by_protocol.items()) + ". "
        f"Rows passed to R (known collection year): {len(ffq):,}. Selection rule: smallest K with Cramer's V >= {THRESHOLD:.0%} of the best (K > 1), on the selection half; seed {SEED}.",
        "",
        "## K selection (UPF Q1 vs Q4; selection half | validation half)",
        "| K | Laplace | V (sel) | max OR | min OR | share polarised | p chi2 (sel) | p adjusted (sel) | V (val) | p chi2 (val) | chosen |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ] + [f"| {int(r.K)} | {r.laplace:,.0f} | {r.cramers_v:.3f} | {r.max_or:.2f} | {r.min_or:.2f} | {r.share_polarised if pd.isna(r.share_polarised) else f'{100*r.share_polarised:.0f}%'} | "
         f"{r.p_chisq:.2g} | {'' if pd.isna(r.p_adjusted_selection) else f'{r.p_adjusted_selection:.2g}'} | {r.val_cramers_v:.3f} | {r.val_p_chisq:.2g} | {'**yes**' if r.chosen else ''} |" for r in ksel.itertuples()] + [
        "",
        f"**K\\* = {k_star}** (best Cramer's V {float(summ['best_cramers_v']):.3f}).",
        "",
        "## Merge map at K* (all Q1+Q4 respondents; OR = odds of Q4 vs Q1 in the component relative to the rest)",
        "| component | n cohort | n Q1 | n Q4 | OR Q4:Q1 (95% CI) | microbiotype |",
        "|---|---|---|---|---|---|",
    ] + [f"| {r.component} | {int(r.n_cohort):,} | {int(r.n_Q1)} | {int(r.n_Q4)} | {r.or_Q4_vs_Q1:.2f} ({r.or_lo95:.2f}-{r.or_hi95:.2f}) | {r.microbiotype} |" for r in mm.itertuples()] + [
        "",
        "Final microbiotypes (whole cohort): " + ", ".join(f"{k} {v:,}" for k, v in sizes.items()) + ".",
        "",
        "## UPF quartile by final microbiotype (FFQ respondents, % of each quartile)",
        "| UPF quartile | n | " + " | ".join(ct_upf.columns) + " |",
        "|---|---|" + "---|" * len(ct_upf.columns),
    ] + pct_table(ct_upf) + [
        f"chi-square p = {float(summ['p_upf_all_quartiles']):.2g} (all respondents; circular by construction for Q1/Q4 - see the validation half); "
        f"validation half, Q1 vs Q4 only: p = {summ['p_validation_half_Q1Q4']}.",
        "",
        "## Low-K solutions: % of each UPF quartile falling in each DMM component (all respondents; from `resolve/crosstab_quartiles_by_component_all_K.csv`)",
        "| K | component | n FFQ | Q1 | Q2 | Q3 | Q4 |",
        "|---|---|---|---|---|---|---|",
    ] + [f"| {int(r.K)} | {r.component} | {int(r.n_component_ffq)} | {r.Q1} | {r.Q2} | {r.Q3} | {r.Q4} |" for r in xk[(xk["variable"] == "upf_quartile") & (xk["K"] <= 5)].itertuples()] + [
        "",
        "## HEI-2010 quartile by final microbiotype (independent check; HEI played no part above)",
        "| HEI quartile | n | " + " | ".join(ct_hei.columns) + " |",
        "|---|---|" + "---|" * len(ct_hei.columns),
    ] + pct_table(ct_hei) + [
        f"chi-square p = {summ['p_hei_all_quartiles']}; Cramer's V = {summ['cramers_v_hei']}.",
        "",
        f"- variables with data: {n_populated}; empty: {n_empty}",
        "",
        "## Outputs",
    ] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in ["resolve/", "ffq_input.csv", "agp_metadata_cohort_microbiotype_final.tsv.gz", "variable_codebook.md", "commands.sh"]]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    log.close()
    print(f"K_star={k_star} microbiotypes={dict(sizes)} p_validation={summ['p_validation_half_Q1Q4']} p_hei={summ['p_hei_all_quartiles']} -> {OUT_DIR}/report.md")


if __name__ == "__main__":
    if "--write-sbatch" in sys.argv[1:]:
        write_sbatch()
    else:
        main()
