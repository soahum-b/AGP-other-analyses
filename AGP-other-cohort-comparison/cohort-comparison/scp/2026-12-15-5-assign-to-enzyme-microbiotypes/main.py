#!/usr/bin/env python3
"""
Cohort comparison step 5: assign the melanoma cohorts to the AGP ENZYME microbiotypes (AGP-enzyme-analysis steps 6 / 6.2)
through genus-level EC copy numbers learned on AGP, with the calibration that says which K can be trusted.

Why genus level. The enzyme microbiotypes were fitted on per-sample EC counts predicted by PICRUSt2 from AGP's 16S ASVs; the
melanoma cohorts are shotgun (UPMC adjuvant / advanced, PRIMM, MD Anderson WGS) or a different 16S run (MD Anderson 16S) and
only exist as Greengenes2 genus tables (their steps 4, harmonised in step 1). The bridge is the genus: on AGP every genus gets
an abundance-weighted mean EC copy number per genome, and a cohort sample's EC vector is its genus composition times those
copy numbers.

(1) Genus EC copy numbers learned on AGP (genus_ec_copies.csv)
    For every GG2 genus g (lineage collapsed to 6 ranks, the step-21 / cohort-step-4 convention) and every EC e of the scoreable
    mucin-core, mucin-broad (core + host-glycan) and LPS sets:
        copies_e(g) = sum_s sum_{a in g} N[a, s] * E[a, e]  /  sum_s sum_{a in g} N[a, s]
    with N = PICRUSt2's seqtab_norm (step-1 ASV counts / predicted 16S copies, NSTI <= 2; recomputed exactly as step 4) and
    E = EC_predicted (copies per genome of ASV a). total_ec_copies(g) is the same quantity for the sum over ALL 3,027 PICRUSt2
    ECs (needed to express the inferred set abundances in ppm of total EC copies, the step-4 score scale). The genus 16S copy
    number is c_eff(g) = sum_s sum_{a in g} X[a, s] / sum_s sum_{a in g} N[a, s] (reads per normalised read, i.e. the copy number
    that turns the genus's 16S read count into its genome-level abundance; also the read-weighted mean of the ASV copy numbers
    for reference). Support per genus: n ASVs and summed normalised abundance; genera with < 5 ASVs or < 100 summed normalised
    reads are flagged low_support (kept, flagged in the coverage report).
(2) Cohort EC vectors (inferred_ec_<cohort>.csv, cluster only)
    a(g, sample) = genus relative abundance: shotgun cohorts = genus read share of the harmonised step-1 table (genome level);
    MD Anderson 16S = genus read count / c_eff(g), renormalised. EC_e(sample) = sum_g a(g, sample) copies_e(g) over the genera
    with an AGP profile; coverage = share of the sample's genus abundance (read share) that has a profile, unmatched genera
    listed per cohort (unmatched_genera.csv). Inferred scores = set ppm of the inferred total EC copies (step-4 scale).
    For the DMM the set vector is scaled to the AGP median set total of the fitted matrix (median column sum of the step-6
    counts.tsv over the features the fit used) and rounded to integers, so that the Dirichlet-multinomial likelihood sees
    AGP depth (the step-1 'rescaled' convention).
(3) Assignment (enzyme_assignments_<cohort>.csv, cluster only; component_shares_by_cohort.csv)
    Posterior of sample x (counts x_1..x_J, n = sum x_j) under the saved fit with mixture weights pi_k and Dirichlet parameters
    alpha_k (A_k = sum_j alpha_kj), exported from the .rds by export_dmm_params.R:
        log p(x | k) = lgamma(A_k) - lgamma(n + A_k) + sum_j [ lgamma(x_j + alpha_kj) - lgamma(alpha_kj) ]        (+ the
        multinomial coefficient lgamma(n + 1) - sum_j lgamma(x_j + 1), identical for all k and dropped)
        P(k | x) = pi_k exp(log p(x | k)) / sum_l pi_l exp(log p(x | l))         (log-sum-exp)
    which is DirichletMultinomial::predict / mixture(). Validation: the AGP samples' own ASV-level counts (step-6 counts.tsv)
    pushed through this formula reproduce the step-6 / 6.2 labels (agreement reported; > 99 % expected).
    Clusterings: core K = 2, 4, 8, 14; broad K = 6, 13 (+ K = 8, needed for the step-7 UPF-enriched grouping broad K8 EM7 that
    step 6 of this project tests); LPS K = 4, 14. Fits: step 6 (K <= 8) and step 6.2 (K > 8); for K <= 8 both .rds files are
    exported and checked to be identical.
(4) Calibration (calibration_agreement.csv, ec_displacement.csv, trusted_K.csv)
    The genus-based inference applied to AGP ITSELF, two ways - (i) genome path: the normalised ASV table aggregated to genus
    (what a shotgun cohort offers, minus the assay), (ii) 16S path: the step-21 AGP genus read counts / c_eff (what MD Anderson
    16S offers) - and compared with the ASV-level assignment: % agreement, Cohen's kappa per clustering, and the displacement of
    the inferred EC profile (Bray-Curtis and Aitchison distance between the genus-based and the ASV-based set profile of the
    same sample, against the distance between random AGP pairs). Plus the 191 MD Anderson same-stool 16S / WGS pairs (step 4's
    pairs_assignments.csv): agreement and kappa of the enzyme assignment between the two assays, Spearman of the inferred
    scores. Verdict rule (trusted_K.csv): a clustering is 'trusted' when AGP genome-path agreement >= 90 %, AGP 16S-path
    agreement >= 80 % and pair agreement >= 70 % with kappa >= 0.5 on all three; 'usable with caution' when all three
    agreements >= 60 %; 'needs calibration' otherwise.
Figures (PNG + SVG + PDF, panels/)  fig_tumap_enzyme_<clustering> (one panel per cohort: cohort samples at their step-1 t-UMAP
    coordinates coloured by enzyme microbiotype over AGP in the same colours, faint), fig_component_shares_by_cohort (stacked
    bars per clustering, AGP next to the cohorts), fig_calibration_agreement (agreement and kappa by K, three calibrations),
    fig_ec_displacement (distance histograms per matrix).
Inputs   AGP-enzyme-analysis/metadata/2026-12-14-1-input-asv-table/table.biom; 2026-12-14-2-picrust2/{EC_predicted.tsv.gz, marker_nsti.tsv.gz}
         AGP-enzyme-analysis/metadata/2026-12-15-4-enzyme-profiles/{ec_summary.csv, enzyme_scores.csv}
         AGP-enzyme-analysis/metadata/2026-12-15-6-enzyme-microbiotypes/dmm_<matrix>/{counts.tsv, dmm_fits_all_K.rds}
         AGP-enzyme-analysis/metadata/2026-12-15-6.2-enzyme-microbiotypes-extended-K/{dmm_<matrix>/dmm_fits_all_K.rds, assignments_enzyme_all_K_extended*.csv}
         AGP-analysis/metadata/2026-12-10-18-greengenes2/taxonomy_gg2.tsv; 2026-12-10-21-genus-table/genus_counts.tsv.gz
         AGP-analysis/metadata/2026-12-11-26-mcculloch-ordination/mcculloch/tumap_coordinates_clusters.csv
         <cohort>-analysis/metadata/*-4-greengenes2-genus/genus_gg2.tsv and *-6-baseline-sample/baseline_sample.tsv (via step 1's loader)
         ../../metadata/2026-12-14-1-assign-to-agp-reference/{tumap_cohorts.csv, assignments_all_cohorts.csv}
         ../../metadata/2026-12-14-4-assay-calibration/pairs_assignments.csv
Outputs  ../../metadata/<step>/genus_ec_copies.csv                genus x EC copies per genome, c_eff, support, low_support flag
         ../../metadata/<step>/inferred_ec_<cohort>.csv              SAMPLE-LEVEL (cluster only): inferred EC copies, scores, coverage
         ../../metadata/<step>/enzyme_assignments_<cohort>.csv       SAMPLE-LEVEL (cluster only): component + posterior per clustering
         ../../metadata/<step>/enzyme_assignments_all_cohorts.csv    the same, stacked (cluster only)
         ../../metadata/<step>/component_shares_by_cohort.csv        cohort x clustering x component: n, share, AGP n / share
         ../../metadata/<step>/coverage_by_cohort.csv, unmatched_genera.csv
         ../../metadata/<step>/validation_asv_level.csv              formula check on AGP's own counts
         ../../metadata/<step>/calibration_agreement.csv, ec_displacement.csv, trusted_K.csv, pairs_enzyme_assignments.csv (cluster only)
         ../../metadata/<step>/agp_genus_based_assignments.csv       SAMPLE-LEVEL (cluster only)
         ../../metadata/<step>/{report.md, variable_codebook.md, variable_codebook.csv, commands.sh, notes_for_docs.md}
Run      cd cohort-comparison/scp/2026-12-15-5-assign-to-enzyme-microbiotypes && python main.py --write-sbatch && sbatch run.sbatch   (4 CPU / 48 GB / 4 h)
         main.py --figures-only   redraw the figures from the saved tables
"""
import datetime as dt
import glob
import importlib.util
import os
import subprocess
import sys
import textwrap
import time
import warnings

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy.sparse as sp
from matplotlib.lines import Line2D
from scipy.special import gammaln, logsumexp
from scipy.stats import spearmanr
from sklearn.metrics import cohen_kappa_score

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
warnings.filterwarnings("ignore", category=RuntimeWarning)


def _import(name, path):
    """Import a step script as a module (nothing is run)."""
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


c1 = _import("c1", "../2026-12-14-1-assign-to-agp-reference/main.py")   # COHORTS, load_cohort, find_one

OUT = f"../../metadata/{STEP}"
WORK = os.path.join(OUT, "work")
STEP1 = "../../metadata/2026-12-14-1-assign-to-agp-reference"
STEP4C = "../../metadata/2026-12-14-4-assay-calibration"
AGP = "/ix1/ddavar/AGP/AGP-analysis"
ENZ = "/ix1/ddavar/AGP/AGP-enzyme-analysis/metadata"
P1 = f"{ENZ}/2026-12-14-1-input-asv-table/table.biom"
P2 = f"{ENZ}/2026-12-14-2-picrust2"
S4 = f"{ENZ}/2026-12-15-4-enzyme-profiles"
S6 = f"{ENZ}/2026-12-15-6-enzyme-microbiotypes"
S62 = f"{ENZ}/2026-12-15-6.2-enzyme-microbiotypes-extended-K"
TAX = f"{AGP}/metadata/2026-12-10-18-greengenes2/taxonomy_gg2.tsv"
GENUS21 = f"{AGP}/metadata/2026-12-10-21-genus-table/genus_counts.tsv.gz"
COORDS = f"{AGP}/metadata/2026-12-11-26-mcculloch-ordination/mcculloch/tumap_coordinates_clusters.csv"
RSCRIPT = "/software/rhel9/manual/install/r/4.5.0/bin/Rscript"
PYTHON = os.environ.get("STEP_PYTHON", "/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python")
MAX_NSTI = 2.0
MIN_ASVS, MIN_ABUND = 5, 100.0
CLUSTERINGS = {"core": [2, 4, 8, 14], "broad": [6, 8, 13], "lps": [4, 14]}
KSTAR = {"core": [8, 14], "broad": [6, 13], "lps": [4, 14]}                   # the maps
MATRIX_LABEL = {"core": "mucin core (5 scoreable ECs)", "broad": "mucin broad (26 scoreable core + host-glycan ECs)", "lps": "lipid A / LPS (10 scoreable Lpx ECs)"}
MATRIX_SCORE = {"core": "mucin_core_score", "broad": "mucin_broad_score", "lps": "lps_score"}
PALETTE = ["#4477AA", "#EE6677", "#228833", "#CCBB44", "#66CCEE", "#AA3377", "#E69F00", "#882255", "#44AA99", "#999933", "#332288", "#BBBBBB", "#117733", "#CC6677", "#F0E442", "#8C564B"]
GREY = "#dcdcdc"
COHORT_ORDER = ["UPMC-adjuvant", "UPMC-advanced", "PRIMM", "MDAnderson-16S", "MDAnderson-WGS"]
SIXTEEN_S = {"MDAnderson-16S"}
SEED = 20261215
THREADS = 4
SCOREABLE_NOTE = "Scoreable ECs only: core 5 of 10 (3.2.1.111, 3.2.1.217, 3.2.1.49, 3.2.1.63, 4.2.2.15 absent from PICRUSt2), LPS 10 of 11 (LpxT absent)."

SBATCH = """#!/bin/bash
#SBATCH --job-name=cc5-enzyme
#SBATCH --cluster=htc
#SBATCH --partition=htc
#SBATCH --cpus-per-task={threads}
#SBATCH --mem=48000
#SBATCH --time=04:00:00
#SBATCH --mail-user=sba50@pitt.edu
#SBATCH --mail-type=END,FAIL
#SBATCH --output={step_dir}/cc5-enzyme_%j.out
#SBATCH --error={step_dir}/cc5-enzyme_%j.err
# written by main.py --write-sbatch on {date}
cd {step_dir} || exit 1
export MPLBACKEND=Agg OMP_NUM_THREADS={threads} TMPDIR="${{SLURM_SCRATCH:-/tmp}}"
{python} main.py
"""


def write_sbatch():
    """Write run.sbatch for this folder and print the submit command; nothing is submitted."""
    with open("run.sbatch", "w") as fh:
        fh.write(SBATCH.format(threads=THREADS, step_dir=os.path.abspath(os.getcwd()), python=PYTHON, date=dt.date.today().isoformat()))
    print("wrote run.sbatch - submit with: sbatch run.sbatch")


def log_cmd(fh, text):
    """Append one line to commands.sh and flush."""
    fh.write(text.rstrip("\n") + "\n"); fh.flush()


def save_figure(fig, path, **kw):
    """figio.save_figure after wrapping over-long titles / labels to the figure width."""
    fit_text_to_figure(fig)
    return _save_figure(fig, path, **kw)


def lineage6(taxon):
    """GG2 taxonomy string -> 6-rank lineage 'd__..;p__..;c__..;o__..;f__..;g__..' (qiime taxa collapse --p-level 6: ranks stripped, padded with '__' when fewer than 7 ranks),
    the key of the AGP step-21 genus table and of every cohort's step-4 genus table."""
    ranks = [t.strip() for t in str(taxon).split(";")]
    ranks += ["__"] * max(0, 7 - len(ranks))
    return ";".join(ranks[:6])


def ec_sets():
    """Scoreable EC lists per matrix from the step-4 ec_summary.csv: core, broad (= core + host_glycan), lps; plus the union, names and genes."""
    ecs = pd.read_csv(os.path.join(S4, "ec_summary.csv"), dtype=str)
    sets = {"core": ecs.loc[ecs["tier"] == "core", "ec"].tolist(), "lps": ecs.loc[ecs["tier"] == "lps", "ec"].tolist()}
    sets["broad"] = sets["core"] + ecs.loc[ecs["tier"] == "host_glycan", "ec"].tolist()
    union = list(dict.fromkeys(sets["broad"] + sets["lps"]))
    return sets, union, dict(zip(ecs["ec"], ecs["name"]))


def normalised_table(cmd_log):
    """PICRUSt2's seqtab_norm as a sparse matrix (step-4 arithmetic): step-1 counts / predicted 16S copies, rounded to 2 decimals, ASVs with NSTI <= MAX_NSTI.
    Returns (N csr ASV x sample, X csr raw counts of the same ASVs, asv ids, sample ids, 16S copies per ASV)."""
    from biom import load_table
    t0 = time.time()
    tab = load_table(P1)
    asv = np.array(tab.ids(axis="observation")); samples = np.array(tab.ids(axis="sample"))
    X = sp.csr_matrix(tab.matrix_data).astype(np.float64)
    marker = pd.read_csv(os.path.join(P2, "marker_nsti.tsv.gz"), sep="\t", dtype={"sequence": str}).set_index("sequence")
    marker = marker[marker["metadata_NSTI"] <= MAX_NSTI]
    keep = pd.Index(asv).isin(marker.index)
    X = X[keep]; asv = asv[keep]
    copies = marker.loc[asv, "16S_rRNA_Count"].to_numpy(dtype=np.float64)
    N = sp.csr_matrix(sp.diags(1.0 / copies) @ X); N.data = np.round(N.data, 2); N.eliminate_zeros()
    log_cmd(cmd_log, f"# normalised ASV table: {N.shape[0]:,} ASVs (NSTI <= {MAX_NSTI:g}) x {N.shape[1]:,} samples, {N.nnz:,} non-zero cells ({time.time() - t0:.0f} s)")
    return N, X, asv, samples, copies


def asv_total_ec(asv, cmd_log):
    """Per-ASV total EC copies per genome = row sum of EC_predicted over all its EC columns (read in chunks; cached in work/asv_total_ec.csv.gz)."""
    cache = os.path.join(WORK, "asv_total_ec.csv.gz")
    if os.path.exists(cache):
        tot = pd.read_csv(cache, dtype={"sequence": str}).set_index("sequence")["total_ec_copies"]
        return tot.reindex(asv).fillna(0.0).to_numpy()
    t0 = time.time(); parts = []
    for chunk in pd.read_csv(os.path.join(P2, "EC_predicted.tsv.gz"), sep="\t", dtype={"sequence": str}, index_col="sequence", chunksize=20000):
        parts.append(chunk.sum(axis=1).astype(np.float64))
    tot = pd.concat(parts); tot.name = "total_ec_copies"
    tot.to_frame().to_csv(cache, index_label="sequence")
    log_cmd(cmd_log, f"# EC_predicted row sums (total EC copies per ASV genome): {len(tot):,} ASVs ({time.time() - t0:.0f} s)")
    return tot.reindex(asv).fillna(0.0).to_numpy()


def learn_genus_copies(union, cmd_log):
    """Stage (1): genus x EC copies per genome on AGP (genus_ec_copies.csv) + the genus-level AGP matrices for the calibration.
    Returns (genus table DataFrame indexed by lineage6, genome-path genus x sample normalised abundance (DataFrame), sample ids)."""
    t0 = time.time()
    N, X, asv, samples, copies = normalised_table(cmd_log)
    header = pd.read_csv(os.path.join(P2, "EC_predicted.tsv.gz"), sep="\t", nrows=0).columns
    have = [e for e in union if e in header]
    pred = pd.read_csv(os.path.join(P2, "EC_predicted.tsv.gz"), sep="\t", usecols=["sequence"] + have, dtype={"sequence": str}).set_index("sequence")
    E = pred.reindex(index=asv, columns=union).fillna(0.0).to_numpy(dtype=np.float64)            # ASV x EC (union)
    T = asv_total_ec(asv, cmd_log)                                                               # ASV total EC copies
    tax = pd.read_csv(TAX, sep="\t", dtype=str).set_index("Feature ID")["Taxon"].reindex(asv)
    genus = pd.Series(np.where(tax.isna(), "not in GG2", tax.fillna("").map(lineage6)), index=asv)
    genera = pd.Index(sorted(genus.unique())); gi = genera.get_indexer(genus)
    G = sp.csr_matrix((np.ones(len(asv)), (np.arange(len(asv)), gi)), shape=(len(asv), len(genera)))   # ASV x genus indicator
    n_norm = np.asarray(N.sum(axis=1)).ravel(); n_reads = np.asarray(X.sum(axis=1)).ravel()
    num = G.T @ (E * n_norm[:, None]); den = G.T @ n_norm; reads = G.T @ n_reads
    tot_num = G.T @ (T * n_norm)
    with np.errstate(divide="ignore", invalid="ignore"):
        cop = pd.DataFrame(num / den[:, None], index=genera, columns=[f"copies_{e}" for e in union])
        cop["total_ec_copies"] = tot_num / den
        cop["c_eff_16S"] = reads / den                                     # reads per normalised read = effective 16S copy number of the genus
        cop["mean_16S_copies_read_weighted"] = (G.T @ (copies * n_reads)) / reads
    cop.insert(0, "n_asvs", np.asarray(G.sum(axis=0)).ravel().astype(int))
    cop.insert(1, "sum_normalised_abundance", den); cop.insert(2, "sum_reads", reads)
    cop.insert(3, "low_support", (cop["n_asvs"] < MIN_ASVS) | (cop["sum_normalised_abundance"] < MIN_ABUND))
    cop.insert(0, "genus", cop.index.str.split(";").str[-1].str.replace("g__", "", regex=False))
    cop.index.name = "lineage"
    # genome-path AGP genus abundances (normalised reads aggregated per genus) for the calibration
    GN = pd.DataFrame((G.T @ N).toarray(), index=genera, columns=samples)
    not_gg2 = float(GN.loc["not in GG2"].sum() / GN.to_numpy().sum()) if "not in GG2" in GN.index else 0.0
    cop = cop.drop(index="not in GG2", errors="ignore")
    cop.to_csv(os.path.join(OUT, "genus_ec_copies.csv"), float_format="%.6g")
    log_cmd(cmd_log, f"# genus EC copies: {len(cop):,} genera ({int(cop['low_support'].sum()):,} low-support: < {MIN_ASVS} ASVs or < {MIN_ABUND:g} summed normalised reads); "
                     f"ASVs without GG2 taxonomy carry {100 * not_gg2:.2f} % of the normalised abundance ({time.time() - t0:.0f} s)")
    return cop, GN.drop(index="not in GG2", errors="ignore"), samples, not_gg2


def infer_ec(abund, cop, union, sixteen_s=False):
    """Stage (2) core: abund = genus x sample table (reads or read shares; rows = lineage6). Returns (EC DataFrame sample x [copies_<e>, total_ec_copies], coverage Series,
    unmatched genus abundance Series). 16S path: counts are divided by the genus c_eff first (genera without a profile keep their read share only for the coverage)."""
    share = abund.div(abund.sum(axis=0).replace(0, np.nan), axis=1)
    matched = [g for g in abund.index if g in cop.index]
    coverage = share.loc[matched].sum(axis=0)
    unmatched = share.drop(index=matched).sum(axis=1).sort_values(ascending=False)
    A = abund.loc[matched].astype(float)
    if sixteen_s:
        A = A.div(cop.loc[matched, "c_eff_16S"].replace(0, np.nan), axis=0).fillna(0.0)
    A = A.div(A.sum(axis=0).replace(0, np.nan), axis=1).fillna(0.0)                 # genome-level relative abundance over the matched genera
    C = cop.loc[matched, [f"copies_{e}" for e in union] + ["total_ec_copies"]].fillna(0.0).to_numpy()
    V = pd.DataFrame(A.to_numpy().T @ C, index=abund.columns, columns=[f"copies_{e}" for e in union] + ["total_ec_copies"])
    return V, coverage, unmatched


def add_scores(V, sets):
    """Inferred step-4 scores (ppm of the inferred total EC copies) for every matrix; adds mucin_core_score, mucin_broad_score, lps_score columns."""
    for m, col in MATRIX_SCORE.items():
        V[col] = V[[f"copies_{e}" for e in sets[m]]].sum(axis=1) / V["total_ec_copies"].replace(0, np.nan) * 1e6
    return V


def dm_posterior(Xc, alpha, pi):
    """Dirichlet-multinomial posterior (formula in the module docstring). Xc: n x J counts (feature order = alpha rows); alpha: J x K; pi: K. Returns n x K posteriors."""
    Xc = np.asarray(Xc, dtype=np.float64); A = alpha.sum(axis=0); n = Xc.sum(axis=1)
    ll = gammaln(A)[None, :] - gammaln(n[:, None] + A[None, :])
    for k in range(alpha.shape[1]):
        ll[:, k] += (gammaln(Xc + alpha[:, k][None, :]) - gammaln(alpha[:, k])[None, :]).sum(axis=1)
    lp = ll + np.log(pi)[None, :]
    return np.exp(lp - logsumexp(lp, axis=1, keepdims=True))


def export_params(cmd_log):
    """Run export_dmm_params.R for the step-6 (K <= 8) and step-6.2 (K > 8, and the same K <= 8 for the identity check) fits; returns {matrix: {K: (features, alpha J x K, pi)}}
    and the maximum |alpha difference| between the two exports at K <= 8."""
    params, maxdiff = {}, 0.0
    for m, ks in CLUSTERINGS.items():
        exports = {}
        for tag, folder in (("s6", S6), ("s62", S62)):
            kk = [k for k in ks if (k <= 8 or tag == "s62")]
            a_path, p_path = os.path.join(WORK, f"alpha_{m}_{tag}.csv"), os.path.join(WORK, f"pi_{m}_{tag}.csv")
            if not (os.path.exists(a_path) and os.path.exists(p_path)):
                cmd = [RSCRIPT, "export_dmm_params.R", os.path.join(folder, f"dmm_{m}", "dmm_fits_all_K.rds"), ",".join(map(str, kk)), a_path, p_path]
                log_cmd(cmd_log, " ".join(cmd))
                r = subprocess.run(cmd, capture_output=True, text=True)
                if r.returncode != 0:
                    sys.exit(f"export_dmm_params.R failed for {m} {tag}:\n{r.stdout[-1000:]}\n{r.stderr[-2000:]}")
                for l in r.stdout.strip().splitlines():
                    log_cmd(cmd_log, f"# R: {l}")
            exports[tag] = (pd.read_csv(a_path, dtype={"feature": str}), pd.read_csv(p_path))
        params[m] = {}
        for k in ks:
            tag = "s6" if k <= 8 else "s62"
            a, p = exports[tag]
            ak = a[a["K"] == k].pivot(index="feature", columns="component", values="alpha")
            comps = [f"EM{j}" for j in range(1, k + 1)]; ak = ak[comps]
            pk = p[p["K"] == k].set_index("component").loc[comps, "pi"].to_numpy()
            params[m][k] = (ak.index.tolist(), ak.to_numpy(), pk)
            if k <= 8:
                a2 = exports["s62"][0]; a2k = a2[a2["K"] == k].pivot(index="feature", columns="component", values="alpha").loc[ak.index, comps]
                maxdiff = max(maxdiff, float(np.abs(a2k.to_numpy() - ak.to_numpy()).max()))
    log_cmd(cmd_log, f"# step-6 vs step-6.2 exports at K <= 8: max |alpha difference| = {maxdiff:.3g}")
    return params, maxdiff


def assign(V, params, medians, prefix=""):
    """Assign the EC table V (sample x copies_<e>) to every clustering: scale the matrix's features to the AGP median set total, round, posterior. Returns a DataFrame
    with em_<matrix>_K<k>, pmax_<matrix>_K<k>, p_<matrix>_K<k>_EM<j> and n_<matrix>_K<k> (scaled total) columns; samples with a zero set total are left blank."""
    out = pd.DataFrame(index=V.index)
    for m, ks in CLUSTERINGS.items():
        for k in ks:
            feats, alpha, pi = params[m][k]
            raw = V[[f"copies_{f}" for f in feats]].to_numpy(dtype=np.float64)
            tot = raw.sum(axis=1); ok = tot > 0
            Xc = np.zeros_like(raw); Xc[ok] = np.round(raw[ok] / tot[ok, None] * medians[m])
            P = np.full((len(V), k), np.nan); P[ok] = dm_posterior(Xc[ok], alpha, pi)
            comp = np.where(ok, np.array([f"EM{j}" for j in range(1, k + 1)])[np.nan_to_num(P, nan=-1).argmax(axis=1)], "")
            out[f"{prefix}em_{m}_K{k}"] = comp; out[f"{prefix}pmax_{m}_K{k}"] = np.nanmax(P, axis=1) if ok.any() else np.nan
            out[f"{prefix}n_{m}_K{k}"] = Xc.sum(axis=1).astype(int)
            for j in range(k):
                out[f"{prefix}p_{m}_K{k}_EM{j + 1}"] = P[:, j]
    return out


def bray_curtis(P, Q):
    """Row-wise Bray-Curtis distance between two proportion matrices."""
    return np.abs(P - Q).sum(axis=1) / np.clip((P + Q).sum(axis=1), 1e-12, None)


def aitchison(P, Q, pseudo):
    """Row-wise Aitchison distance between two proportion matrices after adding `pseudo` to every entry (closure, CLR, Euclidean)."""
    def clr(M):
        """CLR of the rows of M after adding the pseudocount and re-closing."""
        M = M + pseudo; M = M / M.sum(axis=1, keepdims=True); L = np.log(M)
        return L - L.mean(axis=1, keepdims=True)
    return np.sqrt(((clr(P) - clr(Q)) ** 2).sum(axis=1))


def repel(xy, w, h, n_iter=200, step=0.08):
    """Push label boxes (centres xy, width w, height h) apart until none overlap; returns the new centres (small, self-contained version of step 6.2's repel_labels)."""
    P = np.array(xy, dtype=float)
    for _ in range(n_iter):
        moved = False
        for i in range(len(P)):
            for j in range(i + 1, len(P)):
                dx, dy = P[j] - P[i]
                if abs(dx) < w and abs(dy) < h:
                    moved = True
                    sx = step * w * (1 if dx >= 0 else -1); sy = step * h * (1 if dy >= 0 else -1)
                    P[i] -= (sx / 2, sy / 2); P[j] += (sx / 2, sy / 2)
        if not moved:
            break
    return P


def tumap_cohort_panel(ax, agp, agp_lab, co, co_lab, k, title):
    """One cohort on the AGP t-UMAP: AGP faint in its ASV-level enzyme component colours with boxed labels at the medians, cohort samples as larger points coloured by their
    inferred enzyme component (black edge; blank = not assignable, drawn hollow)."""
    comps = [f"EM{j}" for j in range(1, k + 1)]
    ax.scatter(agp["tumap1"], agp["tumap2"], s=0.6, c=GREY, linewidths=0, rasterized=True)
    for j, cl in enumerate(comps):
        m = (agp_lab == cl).to_numpy()
        ax.scatter(agp.loc[m, "tumap1"], agp.loc[m, "tumap2"], s=0.8, c=PALETTE[j], alpha=0.6, linewidths=0, rasterized=True)
    x0, x1 = agp["tumap1"].quantile([0.001, 0.999]); y0, y1 = agp["tumap2"].quantile([0.001, 0.999])
    ax.set_xlim(x0 - 0.05 * (x1 - x0), x1 + 0.05 * (x1 - x0)); ax.set_ylim(y0 - 0.08 * (y1 - y0), y1 + 0.10 * (y1 - y0))
    meds, idx = [], []
    for j, cl in enumerate(comps):
        m = (agp_lab == cl).to_numpy()
        if m.any():
            meds.append((agp.loc[m, "tumap1"].median(), agp.loc[m, "tumap2"].median())); idx.append(j)
    pos = repel(meds, 0.075 * (x1 - x0), 0.065 * (y1 - y0)) if meds else []
    for (mx, my), (px, py), j in zip(meds, pos, idx):
        if abs(px - mx) + abs(py - my) > 1e-9:
            ax.plot([mx, px], [my, py], color=PALETTE[j], lw=0.6)
        ax.text(px, py, comps[j], fontsize=6, fontweight="bold", ha="center", va="center", bbox=dict(boxstyle="round,pad=0.15", fc="white", ec=PALETTE[j], lw=0.7, alpha=0.95))
    ns = {}
    blank = (co_lab == "").to_numpy()
    if blank.any():
        ax.scatter(co.loc[blank, "tumap1"], co.loc[blank, "tumap2"], s=14, facecolors="none", edgecolors="black", linewidths=0.4)
    for j, cl in enumerate(comps):
        m = (co_lab == cl).to_numpy(); ns[cl] = int(m.sum())
        if m.any():
            ax.scatter(co.loc[m, "tumap1"], co.loc[m, "tumap2"], s=14, c=PALETTE[j], edgecolors="black", linewidths=0.3)
    ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel("t-UMAP 1"); ax.set_ylabel("t-UMAP 2")
    for spn in ax.spines.values():
        spn.set_visible(True); spn.set_linewidth(0.5)
    ax.set_title(title, loc="left")
    handles = [Line2D([], [], marker="o", ls="", ms=4, color=PALETTE[j], markeredgecolor="black", markeredgewidth=0.3, label=f"{cl} n = {ns[cl]}") for j, cl in enumerate(comps) if ns[cl] > 0]
    if blank.any():
        handles.append(Line2D([], [], marker="o", ls="", ms=4, markerfacecolor="none", markeredgecolor="black", label=f"not assignable n = {int(blank.sum())}"))
    ax.legend(handles=handles, loc="upper left", bbox_to_anchor=(1.01, 1.0), frameon=False, fontsize=5.5, title="cohort sample's\nenzyme microbiotype", title_fontsize=6)


def shares_panel(ax, sh, key, k, title):
    """Stacked horizontal bars of the component shares of AGP (ASV level) and every cohort for one clustering."""
    rows = ["AGP (ASV level)"] + [c for c in COHORT_ORDER if c in set(sh["cohort"])]
    comps = [f"EM{j}" for j in range(1, k + 1)]
    y = np.arange(len(rows))[::-1]
    for i, r in enumerate(rows):
        left = 0.0
        d = sh[(sh["clustering"] == key) & (sh["cohort"] == r)].set_index("component") if r != "AGP (ASV level)" else None
        for j, cl in enumerate(comps):
            if r == "AGP (ASV level)":
                v = float(sh[(sh["clustering"] == key) & (sh["component"] == cl)]["agp_share"].iloc[0])
            else:
                v = float(d.loc[cl, "share"]) if cl in d.index else 0.0
            ax.barh(y[i], 100 * v, left=100 * left, color=PALETTE[j], height=0.7, linewidth=0)
            if v >= 0.08:
                ax.text(100 * (left + v / 2), y[i], cl, ha="center", va="center", fontsize=5.5, color="white", fontweight="bold")
            left += v
    ns = {r: (int(sh[(sh["clustering"] == key) & (sh["component"] == comps[0])]["agp_n_total"].iloc[0]) if r == "AGP (ASV level)" else int(sh[(sh["clustering"] == key) & (sh["cohort"] == r)]["n_total"].iloc[0])) for r in rows}
    ax.set_yticks(y); ax.set_yticklabels([f"{r} (n = {ns[r]:,})" for r in rows], fontsize=6)
    ax.set_xlim(0, 100); ax.set_xlabel("% of samples"); ax.set_title(title, loc="left")


def main():
    """Learn, infer, assign, calibrate, draw, report (or --figures-only)."""
    figures_only = "--figures-only" in sys.argv[1:]
    os.makedirs(WORK, exist_ok=True)
    cmd_log = open(os.path.join(OUT, "commands.sh"), "a" if figures_only else "w")
    log_cmd(cmd_log, f"# commands run by scp/{STEP}/main.py on {dt.datetime.now():%Y-%m-%d %H:%M}")
    log_cmd(cmd_log, f"cd scp/{STEP} && MPLBACKEND=Agg {sys.executable} main.py {' '.join(sys.argv[1:])}")
    t0 = time.time()
    sets, union, ec_name = ec_sets()
    agp_lab = {m: pd.read_csv(os.path.join(S62, f"assignments_enzyme_all_K_extended{'' if m == 'core' else '_' + m}.csv"), dtype=str, keep_default_na=False).set_index("sample_name") for m in CLUSTERINGS}
    coords = pd.read_csv(COORDS, dtype={"sample_name": str}).set_index("sample_name")[["tumap1", "tumap2"]]
    tum = pd.read_csv(os.path.join(STEP1, "tumap_cohorts.csv"), dtype={"sample_id": str, "responder": str, "baseline_strict": str}).set_index("sample_id")
    keys = [f"{m}_K{k}" for m, ks in CLUSTERINGS.items() for k in ks]

    if figures_only:
        AA = pd.read_csv(os.path.join(OUT, "enzyme_assignments_all_cohorts.csv"), dtype=str, keep_default_na=False).set_index("sample_id")
        sh = pd.read_csv(os.path.join(OUT, "component_shares_by_cohort.csv")); cal = pd.read_csv(os.path.join(OUT, "calibration_agreement.csv"))
        disp = pd.read_csv(os.path.join(OUT, "work", "displacement_values.csv.gz"))
        draw_figures(AA, sh, cal, disp, agp_lab, coords, tum); print("--figures-only: figures redrawn"); return

    # ---- AGP median set totals (features the fits used) ----
    medians, agp_counts = {}, {}
    for m in CLUSTERINGS:
        cnt = pd.read_csv(os.path.join(S6, f"dmm_{m}", "counts.tsv"), sep="\t", dtype={"ec": str}).set_index("ec")
        feats = pd.read_csv(os.path.join(S6, f"dmm_{m}", "features_used.csv"), dtype={"feature": str})["feature"].tolist()
        agp_counts[m] = cnt.loc[feats].T                                     # sample x feature (ASV-level EC counts)
        medians[m] = float(agp_counts[m].sum(axis=1).median())
    log_cmd(cmd_log, "# AGP median set totals (fit features): " + ", ".join(f"{m} {medians[m]:,.0f}" for m in medians))

    # ---- (1) learn ----
    if os.path.exists(os.path.join(OUT, "genus_ec_copies.csv")) and os.path.exists(os.path.join(WORK, "agp_genus_norm.tsv.gz")):
        cop = pd.read_csv(os.path.join(OUT, "genus_ec_copies.csv"), dtype={"lineage": str, "genus": str}).set_index("lineage")
        GN = pd.read_csv(os.path.join(WORK, "agp_genus_norm.tsv.gz"), sep="\t", index_col=0); GN.columns = GN.columns.astype(str)
        not_gg2 = float(open(os.path.join(WORK, "not_gg2_share.txt")).read())
        log_cmd(cmd_log, "# genus_ec_copies.csv and work/agp_genus_norm.tsv.gz reused")
    else:
        cop, GN, samples, not_gg2 = learn_genus_copies(union, cmd_log)
        GN.round(3).to_csv(os.path.join(WORK, "agp_genus_norm.tsv.gz"), sep="\t"); open(os.path.join(WORK, "not_gg2_share.txt"), "w").write(f"{not_gg2:.6f}")
    g21 = pd.read_csv(GENUS21, sep="\t", index_col=0); g21.columns = g21.columns.astype(str)
    in21 = cop.index.isin(g21.index)
    log_cmd(cmd_log, f"# lineage check: {int(in21.sum()):,} of {len(cop):,} learned genera are rows of the step-21 AGP genus table ({len(g21):,} rows); step-21 genera without a profile: {int((~g21.index.isin(cop.index)).sum()):,}")

    # ---- R export + ASV-level validation of the formula ----
    params, maxdiff = export_params(cmd_log)
    val_rows = []
    for m, ks in CLUSTERINGS.items():
        for k in ks:
            feats, alpha, pi = params[m][k]
            Xc = agp_counts[m][feats]; ok = Xc.sum(axis=1) > 0
            P = dm_posterior(Xc[ok].to_numpy(), alpha, pi)
            lab = pd.Series([f"EM{j + 1}" for j in P.argmax(axis=1)], index=Xc.index[ok])
            ref = agp_lab[m].loc[lab.index, f"K{k}"]
            pm = agp_lab[m].loc[lab.index, f"posterior_max_K{k}"].astype(float)
            val_rows.append({"clustering": f"{m}_K{k}", "n": len(lab), "agreement_pct": 100 * float((lab == ref).mean()), "max_abs_posterior_diff": float(np.abs(P.max(axis=1) - pm.to_numpy()).max()),
                             "fit_source": "step 6" if k <= 8 else "step 6.2", "n_features": len(feats)})
    val = pd.DataFrame(val_rows); val.to_csv(os.path.join(OUT, "validation_asv_level.csv"), index=False, float_format="%.6g")
    log_cmd(cmd_log, "# formula validation on AGP ASV-level counts: " + "; ".join(f"{r.clustering} {r.agreement_pct:.2f} %" for r in val.itertuples()))

    # ---- (2) + (3) cohorts ----
    cov_rows, unm_rows, all_assign, share_rows = [], [], [], []
    A1 = pd.read_csv(os.path.join(STEP1, "assignments_all_cohorts.csv"), dtype=str, keep_default_na=False).set_index("sample_id")
    for name, root in c1.COHORTS.items():
        got, msg = c1.load_cohort(name, root)
        log_cmd(cmd_log, f"# {msg}")
        if got is None:
            continue
        b, X, gpath, bpath = got
        X.index = X.index.astype(str)
        V, coverage, unmatched = infer_ec(X, cop, union, sixteen_s=name in SIXTEEN_S)
        V = add_scores(V, sets)
        low = cop["low_support"].reindex([g for g in X.index if g in cop.index]).fillna(False)
        share = X.div(X.sum(axis=0), axis=1)
        low_share = share.loc[low[low].index].sum(axis=0) if low.any() else pd.Series(0.0, index=X.columns)
        V.insert(0, "coverage", coverage.reindex(V.index).to_numpy()); V.insert(1, "low_support_share", low_share.reindex(V.index).to_numpy())
        V.insert(0, "cohort", name); V.index.name = "sample_id"
        V.to_csv(os.path.join(OUT, f"inferred_ec_{name}.csv"), float_format="%.6g")
        asg = assign(V, params, medians)
        E = pd.concat([pd.DataFrame({"cohort": name, "patient_id": b["patient_id"].reindex(V.index).to_numpy(), "responder": A1["responder"].reindex(V.index).to_numpy(),
                                     "baseline_strict": A1["baseline_strict"].reindex(V.index).to_numpy(), "assay": "16S" if name in SIXTEEN_S else "shotgun",
                                     "coverage": V["coverage"], "low_support_share": V["low_support_share"], "total_ec_copies_per_genome": V["total_ec_copies"]}, index=V.index),
                       V[list(MATRIX_SCORE.values())], asg], axis=1)
        E.index.name = "sample_id"; E.to_csv(os.path.join(OUT, f"enzyme_assignments_{name}.csv"), float_format="%.5g"); all_assign.append(E)
        cov_rows.append({"cohort": name, "assay": E["assay"].iloc[0], "n_samples": len(E), "n_genera_in_table": len(X), "n_genera_with_profile": int(X.index.isin(cop.index).sum()),
                         "coverage_median": float(coverage.median()), "coverage_min": float(coverage.min()), "coverage_max": float(coverage.max()), "low_support_share_median": float(low_share.median()),
                         "unmatched_abundance_pct_median": 100 * (1 - float(coverage.median())), "n_unassignable_core": int((asg["em_core_K2"] == "").sum()),
                         **{f"pmax_median_{key}": float(pd.to_numeric(asg[f"pmax_{key}"], errors="coerce").median()) for key in keys},
                         **{f"{s}_median": float(V[s].median()) for s in MATRIX_SCORE.values()}})
        for g, v in unmatched.head(30).items():
            unm_rows.append({"cohort": name, "lineage": g, "mean_read_share": v / len(X.columns), "summed_read_share": v})
        for key in keys:
            m, k = key.split("_K"); k = int(k)
            lab = asg[f"em_{key}"]; n_tot = int((lab != "").sum())
            ref = agp_lab[m][f"K{k}"]; ref_n = int((ref != "").sum())
            for j in range(1, k + 1):
                cl = f"EM{j}"
                share_rows.append({"cohort": name, "clustering": key, "matrix": m, "K": k, "component": cl, "n": int((lab == cl).sum()), "n_total": n_tot, "share": float((lab == cl).sum() / n_tot) if n_tot else np.nan,
                                   "agp_n": int((ref == cl).sum()), "agp_n_total": ref_n, "agp_share": float((ref == cl).sum() / ref_n)})
        log_cmd(cmd_log, f"# {name}: {len(E)} samples, coverage median {coverage.median():.3f}; core K2 sizes " + "/".join(str(int((asg['em_core_K2'] == f'EM{j}').sum())) for j in (1, 2)) + f" ({time.time() - t0:.0f} s)")
    AA = pd.concat(all_assign); AA.to_csv(os.path.join(OUT, "enzyme_assignments_all_cohorts.csv"), float_format="%.5g")
    cov = pd.DataFrame(cov_rows); cov.to_csv(os.path.join(OUT, "coverage_by_cohort.csv"), index=False, float_format="%.6g")
    pd.DataFrame(unm_rows).to_csv(os.path.join(OUT, "unmatched_genera.csv"), index=False, float_format="%.6g")
    sh = pd.DataFrame(share_rows); sh["ratio_to_agp"] = sh["share"] / sh["agp_share"].replace(0, np.nan)
    sh.to_csv(os.path.join(OUT, "component_shares_by_cohort.csv"), index=False, float_format="%.6g")

    # ---- (4) calibration on AGP: genome path and 16S path ----
    cal_rows, disp_rows, agp_gb = [], [], []
    rng = np.random.default_rng(SEED)
    for path, abund, s16 in (("AGP genome path (normalised ASVs by genus)", GN, False), ("AGP 16S path (step-21 genus reads / c_eff)", g21, True)):
        V, coverage, _ = infer_ec(abund, cop, union, sixteen_s=s16); V = add_scores(V, sets)
        asg = assign(V, params, medians, prefix="gb_"); asg.insert(0, "path", path); asg.insert(1, "coverage", coverage.reindex(asg.index).to_numpy())
        for s in MATRIX_SCORE.values():
            asg[f"gb_{s}"] = V[s]
        agp_gb.append(asg)
        sc = pd.read_csv(os.path.join(S4, "enzyme_scores.csv"), dtype={"sample_name": str}).set_index("sample_name")
        for key in keys:
            m, k = key.split("_K"); k = int(k)
            ref = agp_lab[m][f"K{k}"].reindex(asg.index); got = asg[f"gb_em_{key}"]
            ok = (ref != "") & (got != "")
            agree = float((ref[ok] == got[ok]).mean()); kappa = float(cohen_kappa_score(ref[ok], got[ok]))
            # chance agreement from the marginals
            pr = ref[ok].value_counts(normalize=True); pg = got[ok].value_counts(normalize=True)
            chance = float(sum(pr.get(c, 0) * pg.get(c, 0) for c in set(pr.index) | set(pg.index)))
            rho = spearmanr(sc[MATRIX_SCORE[m]].reindex(asg.index)[ok], asg[f"gb_{MATRIX_SCORE[m]}"][ok], nan_policy="omit")[0]
            cal_rows.append({"calibration": path, "clustering": key, "matrix": m, "K": k, "n": int(ok.sum()), "agreement_pct": 100 * agree, "kappa": kappa, "chance_agreement_pct": 100 * chance,
                             "spearman_score_vs_asv_level": float(rho), "coverage_median": float(coverage.median())})
        for m in CLUSTERINGS:
            feats = params[m][CLUSTERINGS[m][0]][0]
            Pasv = agp_counts[m][feats].reindex(asg.index).to_numpy(dtype=float); Pgb = V[[f"copies_{f}" for f in feats]].to_numpy(dtype=float)
            ok = (Pasv.sum(axis=1) > 0) & (Pgb.sum(axis=1) > 0)
            Pasv = Pasv[ok] / Pasv[ok].sum(axis=1, keepdims=True); Pgb = Pgb[ok] / Pgb[ok].sum(axis=1, keepdims=True)
            perm = rng.permutation(len(Pasv)); pseudo = 0.5 / medians[m]
            d_same_bc, d_rand_bc = bray_curtis(Pgb, Pasv), bray_curtis(Pasv, Pasv[perm])
            d_same_ai, d_rand_ai = aitchison(Pgb, Pasv, pseudo), aitchison(Pasv, Pasv[perm], pseudo)
            disp_rows.append(pd.DataFrame({"calibration": path, "matrix": m, "sample_name": asg.index[ok], "bray_curtis_same_sample": d_same_bc, "bray_curtis_random_pair": d_rand_bc,
                                           "aitchison_same_sample": d_same_ai, "aitchison_random_pair": d_rand_ai}))
    AGB = pd.concat(agp_gb); AGB.index.name = "sample_name"; AGB.to_csv(os.path.join(OUT, "agp_genus_based_assignments.csv"), float_format="%.5g")
    disp = pd.concat(disp_rows, ignore_index=True); disp.to_csv(os.path.join(WORK, "displacement_values.csv.gz"), index=False, float_format="%.5g")
    dsum = disp.groupby(["calibration", "matrix"]).agg(n=("sample_name", "size"), bc_same_median=("bray_curtis_same_sample", "median"), bc_same_q90=("bray_curtis_same_sample", lambda s: s.quantile(0.9)),
                                                      bc_random_median=("bray_curtis_random_pair", "median"), aitchison_same_median=("aitchison_same_sample", "median"), aitchison_random_median=("aitchison_random_pair", "median")).reset_index()
    dsum["share_same_below_random_median_bc"] = [float((disp[(disp["calibration"] == r.calibration) & (disp["matrix"] == r.matrix)]["bray_curtis_same_sample"] < r.bc_random_median).mean()) for r in dsum.itertuples()]
    dsum.to_csv(os.path.join(OUT, "ec_displacement.csv"), index=False, float_format="%.6g")

    # ---- (4b) MD Anderson same-stool pairs ----
    pairs = pd.read_csv(os.path.join(STEP4C, "pairs_assignments.csv"), dtype=str, keep_default_na=False)
    a16 = AA[AA["cohort"] == "MDAnderson-16S"]; aw = AA[AA["cohort"] == "MDAnderson-WGS"]
    P = pairs[["patient_id", "pair_set", "sample_16s", "sample_wgs", "responder"]].copy()
    P = P[P["sample_16s"].isin(a16.index) & P["sample_wgs"].isin(aw.index)].reset_index(drop=True)
    for key in keys:
        P[f"em_{key}_16s"] = a16[f"em_{key}"].reindex(P["sample_16s"]).to_numpy(); P[f"em_{key}_wgs"] = aw[f"em_{key}"].reindex(P["sample_wgs"]).to_numpy()
        ok = (P[f"em_{key}_16s"] != "") & (P[f"em_{key}_wgs"] != "")
        m, k = key.split("_K"); k = int(k)
        agree = float((P.loc[ok, f"em_{key}_16s"] == P.loc[ok, f"em_{key}_wgs"]).mean()); kappa = float(cohen_kappa_score(P.loc[ok, f"em_{key}_16s"], P.loc[ok, f"em_{key}_wgs"])) if ok.sum() > 1 else np.nan
        pr = P.loc[ok, f"em_{key}_16s"].value_counts(normalize=True); pg = P.loc[ok, f"em_{key}_wgs"].value_counts(normalize=True)
        chance = float(sum(pr.get(c_, 0) * pg.get(c_, 0) for c_ in set(pr.index) | set(pg.index)))
        rho = spearmanr(pd.to_numeric(a16[MATRIX_SCORE[m]].reindex(P["sample_16s"])), pd.to_numeric(aw[MATRIX_SCORE[m]].reindex(P["sample_wgs"])), nan_policy="omit")[0]
        cal_rows.append({"calibration": "MD Anderson same-stool pairs (16S vs WGS)", "clustering": key, "matrix": m, "K": k, "n": int(ok.sum()), "agreement_pct": 100 * agree, "kappa": kappa,
                         "chance_agreement_pct": 100 * chance, "spearman_score_vs_asv_level": float(rho), "coverage_median": np.nan})
    for s in MATRIX_SCORE.values():
        P[f"{s}_16s"] = pd.to_numeric(a16[s].reindex(P["sample_16s"])).to_numpy(); P[f"{s}_wgs"] = pd.to_numeric(aw[s].reindex(P["sample_wgs"])).to_numpy()
    P.to_csv(os.path.join(OUT, "pairs_enzyme_assignments.csv"), index=False, float_format="%.5g")
    cal = pd.DataFrame(cal_rows); cal.to_csv(os.path.join(OUT, "calibration_agreement.csv"), index=False, float_format="%.6g")

    # ---- verdict per clustering ----
    tr_rows = []
    for key in keys:
        g = cal[cal["clustering"] == key].set_index("calibration")
        a_gen = g.loc["AGP genome path (normalised ASVs by genus)", "agreement_pct"]; a_16 = g.loc["AGP 16S path (step-21 genus reads / c_eff)", "agreement_pct"]; a_pair = g.loc["MD Anderson same-stool pairs (16S vs WGS)", "agreement_pct"]
        kmin = float(g["kappa"].min())
        verdict = "trusted" if (a_gen >= 90 and a_16 >= 80 and a_pair >= 70 and kmin >= 0.5) else ("usable with caution" if min(a_gen, a_16, a_pair) >= 60 else "needs calibration")
        tr_rows.append({"clustering": key, "agreement_agp_genome_path_pct": a_gen, "agreement_agp_16s_path_pct": a_16, "agreement_mda_pairs_pct": a_pair, "kappa_min": kmin, "verdict": verdict})
    trusted = pd.DataFrame(tr_rows); trusted.to_csv(os.path.join(OUT, "trusted_K.csv"), index=False, float_format="%.6g")
    log_cmd(cmd_log, "# verdicts: " + "; ".join(f"{r.clustering} {r.verdict}" for r in trusted.itertuples()))

    draw_figures(AA, sh, cal, disp, agp_lab, coords, tum)
    write_report(cop, not_gg2, in21, g21, medians, val, maxdiff, cov, sh, cal, dsum, trusted, P, AA, t0)
    log_cmd(cmd_log, f"# finished in {time.time() - t0:.0f} s")
    print(f"done in {time.time() - t0:.0f} s -> {OUT}")


def draw_figures(AA, sh, cal, disp, agp_lab, coords, tum):
    """fig_tumap_enzyme_<clustering> (K* clusterings), fig_component_shares_by_cohort, fig_calibration_agreement, fig_ec_displacement; panels of each."""
    cohorts = [c for c in COHORT_ORDER if c in set(AA["cohort"])]
    agp = coords.copy()
    for m, ks in KSTAR.items():
        for k in ks:
            key = f"{m}_K{k}"
            lab_agp = agp_lab[m][f"K{k}"].reindex(agp.index).fillna("")
            fig, axes = plt.subplots(1, len(cohorts), figsize=(3.6 * len(cohorts) + 1.0, 3.6), constrained_layout=True)
            for ax, co in zip(np.atleast_1d(axes), cohorts):
                sub = AA[AA["cohort"] == co]; xy = tum.reindex(sub.index)[["tumap1", "tumap2"]].astype(float)
                ok = xy["tumap1"].notna()
                title = f"{co}: n = {int(ok.sum())} on the map, {int((sub['em_' + key] != '').sum())} assigned"
                tumap_cohort_panel(ax, agp, lab_agp, xy[ok], sub.loc[ok, f"em_{key}"], k, title)
                figp, axp = panel_figure((5.0, 3.8)); tumap_cohort_panel(axp, agp, lab_agp, xy[ok], sub.loc[ok, f"em_{key}"], k, f"{MATRIX_LABEL[m]} K = {k}; {title}")
                save_panel(figp, OUT, f"fig_tumap_enzyme_{key}", co)
            fig.suptitle(f"{MATRIX_LABEL[m]}, DMM K = {k}: cohort samples at their step-1 t-UMAP position, coloured by the enzyme microbiotype inferred from their genus profile; AGP faint in its ASV-level components (boxed labels = component medians). {SCOREABLE_NOTE}",
                         fontsize=7, x=0.01, ha="left")
            save_figure(fig, os.path.join(OUT, f"fig_tumap_enzyme_{key}")); plt.close(fig)
    keys = [f"{m}_K{k}" for m, ks in CLUSTERINGS.items() for k in ks]
    fig, axes = plt.subplots(3, 3, figsize=(13, 7.5), constrained_layout=True)
    for ax, key in zip(axes.ravel(), keys):
        m, k = key.split("_K"); k = int(k)
        shares_panel(ax, sh, key, k, f"{MATRIX_LABEL[m].split(' (')[0]} K = {k}")
        figp, axp = panel_figure((5.6, 2.8)); shares_panel(axp, sh, key, k, f"{MATRIX_LABEL[m]} K = {k}: component shares, cohorts vs AGP"); save_panel(figp, OUT, "fig_component_shares_by_cohort", key)
    fig.suptitle(f"Enzyme-microbiotype shares of every cohort (genus-based inference) next to AGP (ASV level). {SCOREABLE_NOTE}", fontsize=7, x=0.01, ha="left")
    save_figure(fig, os.path.join(OUT, "fig_component_shares_by_cohort")); plt.close(fig)
    # calibration agreement
    styles = {"AGP genome path (normalised ASVs by genus)": "-", "AGP 16S path (step-21 genus reads / c_eff)": "--", "MD Anderson same-stool pairs (16S vs WGS)": ":"}
    mcol = {"core": "#4477AA", "broad": "#EE6677", "lps": "#228833"}

    def agreement_panel(ax, col, ylabel, title):
        """One line per matrix x calibration: `col` against K."""
        for m in CLUSTERINGS:
            for calib, ls in styles.items():
                d = cal[(cal["matrix"] == m) & (cal["calibration"] == calib)].sort_values("K")
                ax.plot(d["K"], d[col], ls=ls, marker="o", ms=3, color=mcol[m], lw=1)
        ax.set_xlabel("K (DMM components)"); ax.set_ylabel(ylabel); ax.set_title(title, loc="left")
        if col == "agreement_pct":
            ax.set_ylim(0, 102); ax.axhline(90, color="grey", lw=0.5, ls="-"); ax.axhline(80, color="grey", lw=0.5, ls="--"); ax.axhline(70, color="grey", lw=0.5, ls=":")
        else:
            ax.set_ylim(-0.05, 1.02); ax.axhline(0.5, color="grey", lw=0.5)
        handles = [Line2D([], [], color=mcol[m], label=MATRIX_LABEL[m].split(" (")[0]) for m in CLUSTERINGS] + [Line2D([], [], color="black", ls=ls, label=calib) for calib, ls in styles.items()]
        ax.legend(handles=handles, frameon=False, fontsize=5.5, loc="lower left")
    fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.6), constrained_layout=True)
    agreement_panel(axes[0], "agreement_pct", "% same component as the ASV-level / paired assignment", "Agreement by K (grey: 90 / 80 / 70 % thresholds of the verdict rule)")
    agreement_panel(axes[1], "kappa", "Cohen's kappa", "Chance-corrected agreement by K (grey: kappa 0.5)")
    fig.suptitle("Calibration of the genus-based enzyme assignment: AGP genome path (solid), AGP 16S path (dashed), MD Anderson same-stool 16S vs WGS pairs (dotted)", fontsize=7, x=0.01, ha="left")
    save_figure(fig, os.path.join(OUT, "fig_calibration_agreement")); plt.close(fig)
    for col, yl, ttl in (("agreement_pct", "% agreement", "Agreement by K"), ("kappa", "Cohen's kappa", "Chance-corrected agreement by K")):
        figp, axp = panel_figure((5.0, 3.6)); agreement_panel(axp, col, yl, ttl); save_panel(figp, OUT, "fig_calibration_agreement", col)
    # displacement
    def disp_panel(ax, m, calib):
        """Histograms of the Bray-Curtis distance genus-based vs ASV-level profile of the same sample and between random AGP pairs, one matrix and path."""
        d = disp[(disp["matrix"] == m) & (disp["calibration"] == calib)]
        bins = np.linspace(0, 1, 41)
        ax.hist(d["bray_curtis_random_pair"], bins=bins, color="#bbbbbb", alpha=0.9, label=f"random AGP pairs (median {d['bray_curtis_random_pair'].median():.3f})")
        ax.hist(d["bray_curtis_same_sample"], bins=bins, color=mcol[m], alpha=0.7, label=f"same sample, genus- vs ASV-based (median {d['bray_curtis_same_sample'].median():.3f})")
        ax.set_xlabel("Bray-Curtis distance between set EC profiles"); ax.set_ylabel("samples"); ax.legend(frameon=False, fontsize=5.5)
        ax.set_title(f"{MATRIX_LABEL[m].split(' (')[0]}: {calib.split(' (')[0]} (n = {len(d):,})", loc="left")
    calibs = [c for c in styles if c.startswith("AGP")]
    fig, axes = plt.subplots(len(calibs), 3, figsize=(12, 3.2 * len(calibs)), constrained_layout=True)
    for i, calib in enumerate(calibs):
        for j, m in enumerate(CLUSTERINGS):
            disp_panel(axes[i, j], m, calib)
            figp, axp = panel_figure((4.4, 3.2)); disp_panel(axp, m, calib); save_panel(figp, OUT, "fig_ec_displacement", f"{m}_{'genome' if 'genome' in calib else '16s'}")
    fig.suptitle("Displacement of the inferred set EC profile: genus-based inference on AGP itself vs the ASV-level profile of the same sample, against random AGP pairs (Bray-Curtis; Aitchison in ec_displacement.csv)", fontsize=7, x=0.01, ha="left")
    save_figure(fig, os.path.join(OUT, "fig_ec_displacement")); plt.close(fig)
    write_panels_readme(OUT, STEP)


def write_report(cop, not_gg2, in21, g21, medians, val, maxdiff, cov, sh, cal, dsum, trusted, P, AA, t0):
    """report.md (every number the docs will quote), variable_codebook (component_shares_by_cohort.csv + coverage), notes_for_docs.md."""
    keys = [f"{m}_K{k}" for m, ks in CLUSTERINGS.items() for k in ks]
    cohorts = [c for c in COHORT_ORDER if c in set(AA["cohort"])]
    n_low = int(cop["low_support"].sum())
    lines = [f"# Cohort comparison step 5 - assignment of the melanoma cohorts to the AGP enzyme microbiotypes (genus-level EC inference + calibration)", "",
             f"{SCOREABLE_NOTE} Clusterings: " + "; ".join(f"{m} K = {', '.join(map(str, ks))}" for m, ks in CLUSTERINGS.items()) + " (broad K = 8 added for the step-7 UPF-enriched grouping broad K8 EM7).", "",
             "## (1) Genus EC copy numbers learned on AGP", "",
             f"- {len(cop):,} GG2 genera (6-rank lineages) with an EC profile; {n_low:,} flagged low_support (< {MIN_ASVS} ASVs or < {MIN_ABUND:g} summed normalised reads). "
             f"ASVs without a GG2 taxonomy carry {100 * not_gg2:.2f} % of AGP's normalised abundance and enter no genus. {int(in21.sum()):,} of the learned lineages are rows of the step-21 AGP genus table ({len(g21):,} rows).",
             f"- AGP median set totals used as the Dirichlet-multinomial depth: " + ", ".join(f"{m} {medians[m]:,.0f} copies" for m in medians) + ".",
             "- Top genera by summed normalised abundance: " + "; ".join(f"{r.genus} ({r.n_asvs:,} ASVs; core copies / genome {r.core_copies:.2f}, total EC {r.total_ec_copies:,.0f}, c_eff {r.c_eff_16S:.2f})" for r in cop.assign(core_copies=cop[[c for c in cop.columns if c in [f"copies_{e}" for e in ["3.2.1.18", "3.2.1.50", "3.2.1.51", "3.2.1.52", "3.2.1.97"]]]].sum(axis=1)).sort_values("sum_normalised_abundance", ascending=False).head(8).itertuples()) + ".", "",
             "## (3) Formula validation on AGP's own ASV-level counts", "", "| clustering | fit | n | agreement with step-6 / 6.2 labels | max abs. difference of the max posterior |", "|---|---|---|---|---|"]
    for r in val.itertuples():
        lines.append(f"| {r.clustering} | {r.fit_source} ({r.n_features} ECs) | {r.n:,} | {r.agreement_pct:.2f} % | {r.max_abs_posterior_diff:.2g} |")
    lines += [f"Step-6 and step-6.2 exports of the K <= 8 fits: max |alpha difference| = {maxdiff:.2g}.", "", "## (2) Coverage of the cohort genus tables", "",
              "| cohort | assay | n | genera in table | with profile | coverage median (min-max) | low-support share median | " + " | ".join(f"pmax {k}" for k in keys) + " |", "|---|---|---|---|---|---|---|" + "---|" * len(keys)]
    for r in cov.itertuples():
        lines.append(f"| {r.cohort} | {r.assay} | {r.n_samples} | {r.n_genera_in_table:,} | {r.n_genera_with_profile:,} | {r.coverage_median:.3f} ({r.coverage_min:.3f}-{r.coverage_max:.3f}) | {r.low_support_share_median:.3f} | "
                     + " | ".join(f"{getattr(r, f'pmax_median_{k}'):.2f}" for k in keys) + " |")
    lines += ["", "Inferred score medians (ppm of inferred total EC copies): " + "; ".join(f"{r.cohort} core {r.mucin_core_score_median:,.0f}, broad {r.mucin_broad_score_median:,.0f}, LPS {r.lps_score_median:,.0f}" for r in cov.itertuples()) + ".", "",
              "## (3) Component shares per cohort (genus-based) next to AGP (ASV level)", ""]
    for key in keys:
        m, k = key.split("_K"); k = int(k)
        d = sh[sh["clustering"] == key]
        comps = [f"EM{j}" for j in range(1, k + 1)]
        lines += [f"### {key}", "", "| cohort | n | " + " | ".join(comps) + " |", "|---|---|" + "---|" * k]
        a = d.drop_duplicates("component").set_index("component")
        lines.append("| AGP (ASV level) | " + f"{int(a['agp_n_total'].iloc[0]):,} | " + " | ".join(f"{100 * a.loc[c_, 'agp_share']:.1f} %" for c_ in comps) + " |")
        for co in cohorts:
            dd = d[d["cohort"] == co].set_index("component")
            lines.append(f"| {co} | {int(dd['n_total'].iloc[0])} | " + " | ".join(f"{100 * dd.loc[c_, 'share']:.1f} % ({int(dd.loc[c_, 'n'])})" for c_ in comps) + " |")
        lines.append("")
    lines += ["## (4) Calibration", "", "| calibration | clustering | n | agreement | kappa | chance agreement | Spearman of the matrix score (genus-based vs ASV-level / 16S vs WGS) |", "|---|---|---|---|---|---|---|"]
    for r in cal.itertuples():
        lines.append(f"| {r.calibration} | {r.clustering} | {r.n:,} | {r.agreement_pct:.1f} % | {r.kappa:.3f} | {r.chance_agreement_pct:.1f} % | {r.spearman_score_vs_asv_level:.3f} |")
    lines += ["", "### EC-profile displacement (genus-based vs ASV-level profile of the same AGP sample; random AGP pairs for scale)", "",
              "| calibration | matrix | n | Bray-Curtis same sample median (q90) | Bray-Curtis random pair median | share of samples below the random median | Aitchison same median | Aitchison random median |", "|---|---|---|---|---|---|---|---|"]
    for r in dsum.itertuples():
        lines.append(f"| {r.calibration} | {r.matrix} | {r.n:,} | {r.bc_same_median:.3f} ({r.bc_same_q90:.3f}) | {r.bc_random_median:.3f} | {100 * r.share_same_below_random_median_bc:.1f} % | {r.aitchison_same_median:.3f} | {r.aitchison_random_median:.3f} |")
    lines += ["", f"MD Anderson same-stool pairs used: {len(P)} (step-4 pair list restricted to samples present in both enzyme assignment tables).", "",
              "### Verdict per clustering (rule: trusted = AGP genome-path agreement >= 90 %, AGP 16S-path >= 80 %, pair agreement >= 70 %, all kappa >= 0.5; usable with caution = all three agreements >= 60 %; else needs calibration)", "",
              "| clustering | AGP genome path | AGP 16S path | MD Anderson pairs | min kappa | verdict |", "|---|---|---|---|---|---|"]
    for r in trusted.itertuples():
        lines.append(f"| {r.clustering} | {r.agreement_agp_genome_path_pct:.1f} % | {r.agreement_agp_16s_path_pct:.1f} % | {r.agreement_mda_pairs_pct:.1f} % | {r.kappa_min:.3f} | **{r.verdict}** |")
    lines += ["", "## Outputs", ""] + [f"- {os.path.abspath(os.path.join(OUT, f))}" for f in ["genus_ec_copies.csv", "inferred_ec_<cohort>.csv (cluster only)", "enzyme_assignments_<cohort>.csv, enzyme_assignments_all_cohorts.csv (cluster only)",
              "component_shares_by_cohort.csv", "coverage_by_cohort.csv", "unmatched_genera.csv", "validation_asv_level.csv", "calibration_agreement.csv", "ec_displacement.csv", "trusted_K.csv",
              "pairs_enzyme_assignments.csv, agp_genus_based_assignments.csv (cluster only)", "fig_tumap_enzyme_<clustering>.{png,svg,pdf}", "fig_component_shares_by_cohort", "fig_calibration_agreement", "fig_ec_displacement", "panels/", "variable_codebook.md / .csv", "commands.sh", "notes_for_docs.md"]]
    lines += ["", f"Run: {dt.datetime.now():%Y-%m-%d %H:%M}, {time.time() - t0:.0f} s, {sys.executable}."]
    open(os.path.join(OUT, "report.md"), "w").write("\n".join(lines) + "\n")
    cb = pd.concat([sh.assign(table="component_shares_by_cohort.csv"), cal.assign(table="calibration_agreement.csv")], ignore_index=True).astype(str).replace("nan", "")
    write_variable_codebook(cb, os.path.join(OUT, "variable_codebook.md"), os.path.join(OUT, "variable_codebook.csv"), "Cohort comparison step 5 - component_shares_by_cohort.csv + calibration_agreement.csv codebook")
    tv = trusted.set_index("clustering")
    notes = [f"# notes_for_docs - cohort-comparison step 5 ({STEP})", "", f"Numbers from `metadata/{STEP}/report.md` and CSVs.", "", "## README step row", "", "| step | decision / action | output |", "|---|---|---|",
             f"| `{STEP}` | genus-level EC copy numbers learned on AGP ({len(cop):,} GG2 genera; abundance-weighted mean of PICRUSt2 EC_predicted over the genus's ASVs), cohort EC vectors = genus shares x copies (MD Anderson 16S divided by the genus 16S copy number first), "
             f"scaled to the AGP median set total and assigned to the step-6 / 6.2 enzyme DMM fits by the Dirichlet-multinomial posterior (formula reproduces the AGP labels at {val['agreement_pct'].min():.1f}-{val['agreement_pct'].max():.1f} %); "
             f"calibration on AGP itself (genome path / 16S path) and on the {len(P)} MD Anderson same-stool pairs; verdicts: " + ", ".join(f"{k} {tv.loc[k, 'verdict']}" for k in keys) + " | "
             f"`genus_ec_copies.csv`, `component_shares_by_cohort.csv`, `coverage_by_cohort.csv`, `calibration_agreement.csv`, `ec_displacement.csv`, `trusted_K.csv`, figures, report, codebook |", "",
             "## Decisions rows", "", "| date | decision | reason |", "|---|---|---|",
             f"| {dt.date.today().isoformat()} | Genus = 6-rank GG2 lineage (qiime taxa collapse level 6), the key shared by the AGP step-21 table and every cohort's step-4 table | the only level at which 16S-ASV predictions and shotgun / other-16S tables meet |",
             f"| {dt.date.today().isoformat()} | Cohort set vectors scaled to the AGP median set total before the DM posterior | the DM posterior sharpens with depth; the step-1 'rescaled' convention |",
             f"| {dt.date.today().isoformat()} | Verdict rule for which K to carry into the response tests: trusted (genome >= 90 %, 16S >= 80 %, pairs >= 70 %, kappa >= 0.5), usable with caution (all >= 60 %), needs calibration | as the genus project did (K = 2 / 4 trusted, K >= 8 needing calibration), made explicit |",
             f"| {dt.date.today().isoformat()} | broad K = 8 assigned in addition to K = 6 / 13 | the step-7 UPF-enriched components are broad K6 EM6 and broad K8 EM7 (step 6 grouping test) |", "",
             "## METHODS paragraph", "",
             f"Enzyme microbiotypes in the melanoma cohorts. Because the enzyme microbiotypes were fitted on PICRUSt2 EC counts of AGP 16S ASVs, the cohorts were placed through genus-level EC copy numbers: for each of {len(cop):,} Greengenes2 genera the abundance-weighted mean copy number per genome of every scoreable mucin-core, host-glycan and LPS EC was computed over AGP's normalised ASV abundances (ASV count / predicted 16S copies, NSTI <= 2) and EC_predicted, together with the genus's effective 16S copy number and total EC copies. "
             f"A cohort sample's EC vector was its genus composition (read shares for the shotgun cohorts; 16S reads divided by the genus copy number for MD Anderson 16S) times these copy numbers (median coverage " + ", ".join(f"{r.cohort} {100 * r.coverage_median:.1f} %" for r in cov.itertuples()) + "), scaled to the AGP median set total and assigned to the saved Dirichlet-multinomial fits by the posterior "
             f"P(k | x) proportional to pi_k Gamma(A_k) / Gamma(n + A_k) prod_j Gamma(x_j + alpha_kj) / Gamma(alpha_kj), which reproduced the AGP samples' own labels from their ASV-level counts ({val['agreement_pct'].min():.1f}-{val['agreement_pct'].max():.1f} %). "
             f"The genus-level shortcut was calibrated on AGP itself (ASV table aggregated to genus: agreement " + ", ".join(f"{k} {tv.loc[k, 'agreement_agp_genome_path_pct']:.0f} %" for k in keys) + "; step-21 genus reads / copy number: " + ", ".join(f"{tv.loc[k, 'agreement_agp_16s_path_pct']:.0f} %" for k in keys) + ") and on the {len(P)} MD Anderson stools sequenced by both assays (" + ", ".join(f"{tv.loc[k, 'agreement_mda_pairs_pct']:.0f} %" for k in keys) + ").", ""]
    open(os.path.join(OUT, "notes_for_docs.md"), "w").write("\n".join(notes) + "\n")


if __name__ == "__main__":
    if "--write-sbatch" in sys.argv[1:]:
        write_sbatch()
    else:
        main()
