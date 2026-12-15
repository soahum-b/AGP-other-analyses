#!/usr/bin/env python3
"""
Step 4: per-sample enzyme profiles and scores for the mucin-degradation and lipid A (Lpx / LPS) EC sets, and the
genera that carry them.

Purpose
    Turn the PICRUSt2 per-sample EC table (step 2) into (a) per-sample profiles of every SCOREABLE EC of the two
    step-3 sets - copies, relative abundance in parts per million of the sample's total EC copies, presence - and
    (b) four per-sample scores: mucin_core_score (sum of the relative abundance of the 5 scoreable core ECs),
    mucin_broad_score (core + 21 scoreable host-glycan ECs), mucin_sulfatase_score (3 sulfatases), lps_score (10
    scoreable Lpx / WaaA ECs); (c) the contribution of every Greengenes2 genus (AGP step 18) to each set, recomputed
    from the normalised ASV table (step-1 counts / 16S copy number, NSTI <= 2, exactly PICRUSt2's seqtab_norm) and
    the per-ASV EC copy numbers (EC_predicted), and checked against EC_unstrat; (d) summaries of the scores by FFQ
    protocol, by genus microbiotype (step 25) and by DMM component (K = 2 / 4 / 10), and the artefact check against
    the per-sample NSTI (step 2).

Scoreable ECs (step 3, in_picrust2_ec_table): core 5 of 10 (3.2.1.18, 3.2.1.50, 3.2.1.51, 3.2.1.52, 3.2.1.97; the
    other five - 3.2.1.111, 3.2.1.217, 3.2.1.49, 3.2.1.63, 4.2.2.15 - are not columns of the PICRUSt2 EC table and
    are EXCLUDED, not scored as zero), host_glycan 21 of 30, optional_sulfatase 3 of 3, LPS 10 of 11 (LpxT 2.7.4.29
    absent). Every table and figure of this step states this.

Inputs (primary cohort; AGP_COHORT=noabx / noabx-all would read sensitivity/<name>/ but those have no PICRUSt2 run yet)
    ../../metadata/2026-12-14-2-picrust2/EC_unstrat.tsv.gz              ECs x samples, copies (3,027 x 9,127)
    ../../metadata/2026-12-14-2-picrust2/EC_predicted.tsv.gz            ASVs x ECs, copies per genome (set ECs read only)
    ../../metadata/2026-12-14-2-picrust2/marker_nsti.tsv.gz             per ASV: 16S copy number, NSTI
    ../../metadata/2026-12-14-2-picrust2/sample_nsti.csv                per sample: abundance-weighted NSTI
    ../../metadata/2026-12-14-1-input-asv-table/table.biom              ASV counts (306,815 x 9,127)
    ../../metadata/2026-12-14-3-enzyme-reference-sets/{mucin_degradation_ec_set.csv, lps_lipidA_ec_set.csv}
    ../../../AGP-analysis/metadata/2026-12-10-18-greengenes2/taxonomy_gg2.tsv              GG2 taxonomy per ASV
    ../../../AGP-analysis/metadata/2026-12-11-25-diet-aligned-microbiotypes/agp_metadata_cohort_microbiotype_final.tsv.gz
    ../../../AGP-analysis/metadata/2026-12-11-25-diet-aligned-microbiotypes/resolve/assignments_all_K.csv
    ../../../AGP-analysis/metadata/2026-12-11-26-mcculloch-ordination/mcculloch/tumap_coordinates_clusters.csv

Outputs (../../metadata/<step>/)
    sample_enzyme_profiles.csv        SAMPLE-LEVEL (cluster only): per scoreable EC copies_<ec>, ppm_<ec>, present_<ec>; total_ec_copies
    enzyme_scores.csv                 SAMPLE-LEVEL (cluster only): the four scores, total EC copies, weighted NSTI, protocol, diet and
                                      microbiotype columns used by steps 6 and 7
    genus_contribution_matrix_<set>.tsv.gz   SAMPLE-LEVEL (cluster only): genus x sample copies of the set, for step 6
    genus_contributions_mucin_core.csv, genus_contributions_mucin_broad.csv, genus_contributions_lps.csv
                                      top 30 genera: copies, share of the set total, median / mean per-sample share, prevalence, per-EC shares
    ec_summary.csv                    per scoreable EC: set, tier, name, median / IQR ppm, prevalence, Spearman with NSTI
    unscoreable_ecs.csv               the set ECs that PICRUSt2 cannot score (excluded)
    score_summary_by_group.csv        medians, IQR and Kruskal-Wallis p of each score by protocol / microbiotype / DMM K = 2, 4, 10
    nsti_check.csv                    Spearman of each score with the sample NSTI; NSTI distribution
    contribution_check.csv            genus-sum vs EC_unstrat agreement per set EC
    figures (PNG + SVG + PDF; panels/ for the multi-panel ones): score_by_protocol, score_by_microbiotype, genus_contributions,
                                      tumap_scores, nsti_histogram, score_vs_nsti
    report.md, variable_codebook.md (+ .csv), commands.sh, notes_for_docs.md

Usage
    cd AGP-enzyme-analysis/scp/2026-12-15-4-enzyme-profiles
    MPLBACKEND=Agg /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python main.py          # ~10 min, ~20 GB
    main.py --write-sbatch && sbatch run.sbatch                                                          # the same inside a 4 CPU / 48 GB job
    main.py --figures-only                                                                               # redraw figures + panels from the saved tables
"""

import datetime as dt
import os
import sys
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy.sparse as sp
from scipy.stats import kruskal, spearmanr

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
                         "legend.fontsize": 6.5, "axes.spines.top": False, "axes.spines.right": False, "figure.dpi": 100})

STEP = os.path.basename(os.getcwd())
COHORT = os.environ.get("AGP_COHORT", "primary")
ROOT = "../.." if COHORT == "primary" else f"../../sensitivity/{COHORT}"
AGP = "../../../AGP-analysis" if COHORT == "primary" else f"../../../AGP-analysis/sensitivity/{COHORT}"
P2 = f"{ROOT}/metadata/2026-12-14-2-picrust2"
SETS = "../../metadata/2026-12-14-3-enzyme-reference-sets"   # the reference sets do not depend on the cohort
TABLE = f"{ROOT}/metadata/2026-12-14-1-input-asv-table/table.biom"
TAX = f"{AGP}/metadata/2026-12-10-18-greengenes2/taxonomy_gg2.tsv"
META = f"{AGP}/metadata/2026-12-11-25-diet-aligned-microbiotypes/agp_metadata_cohort_microbiotype_final.tsv.gz"
ASSIGN = f"{AGP}/metadata/2026-12-11-25-diet-aligned-microbiotypes/resolve/assignments_all_K.csv"
COORDS = f"{AGP}/metadata/2026-12-11-26-mcculloch-ordination/mcculloch/tumap_coordinates_clusters.csv"
OUT_DIR = f"{ROOT}/metadata/{STEP}"
PYTHON = os.environ.get("STEP_PYTHON", "/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python")
MAX_NSTI = 2.0
TOP_N = 30
TOP_BARS = 15
META_COLS = ["sample_name", "ffq_protocol", "has_ffq", "collection_year", "bloom_pct", "reads_after_blooms", "upf_pct_energy", "upf_quartile",
             "upf_pct_grams", "upf_pct_grams_excl_beverages", "hei_total", "hei_quartile_within_protocol", "microbiotype", "dmm_component"]
SCORES = {"mucin_core_score": "mucin core (5 scoreable ECs)", "mucin_broad_score": "mucin broad (core + 21 host-glycan ECs)",
          "mucin_sulfatase_score": "mucin sulfatases (3 ECs)", "lps_score": "lipid A / LPS (10 scoreable Lpx ECs)"}
SET_LABEL = {"mucin_core": "mucin core (5 ECs)", "mucin_broad": "mucin broad (26 ECs)", "lps": "lipid A / LPS (10 ECs)"}
GROUPINGS = {"ffq_protocol": "FFQ protocol", "microbiotype": "genus microbiotype (step 25)", "dmm_K2": "DMM K = 2", "dmm_K4": "DMM K = 4", "dmm_K10": "DMM K = 10"}
PROTOCOL_COLOURS = {"V4": "#4477AA", "V5": "#EE6677", "mexico-V5": "#228833", "none": "#BBBBBB"}
MT_COLOURS = {"UPF-low": "#2166ac", "neutral": "#999999", "UPF-high": "#b2182b"}
SCOREABLE_NOTE = ("Scoreable ECs only (step 3): core 5 of 10 (3.2.1.111, 3.2.1.217, 3.2.1.49, 3.2.1.63, 4.2.2.15 are absent from the PICRUSt2 EC table and excluded, "
                  "not scored as zero); host-glycan 21 of 30; sulfatases 3 of 3; LPS 10 of 11 (LpxT 2.7.4.29 absent).")

SBATCH = """#!/bin/bash
#SBATCH --job-name=enz4-profiles
#SBATCH --cluster=htc
#SBATCH --partition=htc
#SBATCH --cpus-per-task=4
#SBATCH --mem=48000
#SBATCH --time=03:00:00
#SBATCH --mail-user=sba50@pitt.edu
#SBATCH --mail-type=END,FAIL
#SBATCH --output={step_dir}/enz4-profiles_%j.out
#SBATCH --error={step_dir}/enz4-profiles_%j.err
# written by main.py --write-sbatch on {date}
cd {step_dir} || exit 1
export AGP_COHORT={cohort} MPLBACKEND=Agg OMP_NUM_THREADS=4
{python} main.py
"""


def write_sbatch():
    """Write run.sbatch (this folder, PYTHON, AGP_COHORT, today's date) and print the submit command; nothing is submitted."""
    with open("run.sbatch", "w") as fh:
        fh.write(SBATCH.format(step_dir=os.path.abspath(os.getcwd()), python=PYTHON, cohort=COHORT, date=dt.date.today().isoformat()))
    print("wrote run.sbatch - submit with: sbatch run.sbatch")


def log_cmd(fh, text):
    """Append one line to commands.sh and flush."""
    fh.write(text.rstrip("\n") + "\n"); fh.flush()


def load_sets():
    """Read the two step-3 set CSVs.

    Returns (ec_table, sets): ec_table has one row per set EC (ec, set_name, tier, gene, name, kegg_ko, scoreable); sets maps a set name to its
    ordered list of SCOREABLE ECs: mucin_core, mucin_host_glycan, mucin_broad (core + host glycan), mucin_sulfatase, lps.
    """
    m = pd.read_csv(os.path.join(SETS, "mucin_degradation_ec_set.csv"), dtype=str, keep_default_na=False)
    l = pd.read_csv(os.path.join(SETS, "lps_lipidA_ec_set.csv"), dtype=str, keep_default_na=False)
    rows = []
    for r in m.itertuples():
        rows.append({"ec": r.ec, "set_name": "mucin", "tier": r.tier, "gene": "", "name": r.enzyme_name_picrust2 or r.enzyme_name_kegg.split(";")[0],
                     "kegg_ko": r.kegg_ko, "scoreable": r.in_picrust2_ec_table.lower() == "true"})
    for r in l.itertuples():
        rows.append({"ec": r.ec, "set_name": "lps", "tier": "lps", "gene": r.gene, "name": r.enzyme_name, "kegg_ko": r.kegg_ko,
                     "scoreable": r.in_picrust2_ec_table.lower() == "true"})
    ect = pd.DataFrame(rows)
    sc = ect[ect["scoreable"]]
    sets = {"mucin_core": sc.loc[sc["tier"] == "core", "ec"].tolist(),
            "mucin_host_glycan": sc.loc[sc["tier"] == "host_glycan", "ec"].tolist(),
            "mucin_sulfatase": sc.loc[sc["tier"] == "optional_sulfatase", "ec"].tolist(),
            "lps": sc.loc[sc["tier"] == "lps", "ec"].tolist()}
    sets["mucin_broad"] = sets["mucin_core"] + sets["mucin_host_glycan"]
    return ect, sets


def genus_of(taxon):
    """Genus label of a GG2 taxonomy string: the g__ rank without its prefix; 'unclassified <lowest named rank>' when the genus rank is empty or absent."""
    ranks = [t.strip() for t in str(taxon).split(";")]
    named = [t for t in ranks if len(t) > 3]
    g = [t for t in ranks if t.startswith("g__")]
    if g and len(g[0]) > 3:
        return g[0][3:]
    return "unclassified " + (named[-1] if named else "root")


def lineage_of(taxon):
    """'phylum; class; order; family' of a GG2 taxonomy string (prefixes removed), for the genus tables."""
    ranks = {t.strip()[:3]: t.strip()[3:] for t in str(taxon).split(";") if len(t.strip()) > 3}
    return "; ".join(ranks.get(k, "") for k in ("p__", "c__", "o__", "f__"))


def normalised_table(cmd_log):
    """PICRUSt2's seqtab_norm as a sparse matrix.

    Step-1 counts divided by the predicted 16S copy number and rounded to 2 decimals (norm_by_marker_copies), restricted to ASVs with
    NSTI <= MAX_NSTI (drop_tips_by_nsti) - the same arithmetic as step 2, whose result was checked cell by cell against the package's
    EC_metagenome_out/seqtab_norm.tsv.gz. Returns (csr matrix ASV x sample, asv_ids, sample_ids).
    """
    from biom import load_table
    t0 = time.time()
    tab = load_table(TABLE)
    asv = np.array(tab.ids(axis="observation")); samples = np.array(tab.ids(axis="sample"))
    X = sp.csr_matrix(tab.matrix_data).astype(np.float64)   # ASV x sample
    marker = pd.read_csv(os.path.join(P2, "marker_nsti.tsv.gz"), sep="\t", dtype={"sequence": str}).set_index("sequence")
    marker = marker[marker["metadata_NSTI"] <= MAX_NSTI]
    keep = pd.Index(asv).isin(marker.index)
    X = X[keep]; asv = asv[keep]
    copies = marker.loc[asv, "16S_rRNA_Count"].to_numpy(dtype=np.float64)
    X = sp.csr_matrix(sp.diags(1.0 / copies) @ X)
    X.data = np.round(X.data, 2)
    X.eliminate_zeros()
    log_cmd(cmd_log, f"# normalised ASV table: {X.shape[0]:,} ASVs (NSTI <= {MAX_NSTI:g}) x {X.shape[1]:,} samples, {X.nnz:,} non-zero cells, {time.time() - t0:.0f} s")
    return X, asv, samples


def genus_contributions(N, asv, samples, ec_cols, cmd_log):
    """Genus x sample contribution matrices of the sets in `ec_cols` (set name -> EC list) from the normalised table N (ASV x sample) and EC_predicted.

    contribution[g, s] = sum over the ASVs a of genus g of N[a, s] x sum over the set's ECs e of copies[a, e]; the genus x EC totals (summed over
    samples) give the per-EC shares. Returns (dict set -> (genus x sample DataFrame, genus x EC DataFrame, n ASVs per genus, lineage per genus),
    agreement check DataFrame: per EC, the genus-summed per-sample total against EC_unstrat).
    """
    t0 = time.time()
    all_ecs = sorted({e for ecs in ec_cols.values() for e in ecs})
    header = pd.read_csv(os.path.join(P2, "EC_predicted.tsv.gz"), sep="\t", nrows=0).columns
    have = [e for e in all_ecs if e in header]   # ECs predicted in no ASV are absent from EC_predicted (hsp.py drops all-zero columns); they are 0
    pred = pd.read_csv(os.path.join(P2, "EC_predicted.tsv.gz"), sep="\t", usecols=["sequence"] + have, dtype={"sequence": str}).set_index("sequence")
    pred = pred.reindex(index=asv, columns=all_ecs).fillna(0.0)
    log_cmd(cmd_log, f"# EC_predicted read for {len(all_ecs)} set ECs: {time.time() - t0:.0f} s")
    tax = pd.read_csv(TAX, sep="\t", dtype=str).set_index("Feature ID")["Taxon"]
    taxon = tax.reindex(asv)
    genus = pd.Series(np.where(taxon.isna(), "not in GG2", taxon.fillna("").map(genus_of)), index=asv)
    lineage = pd.Series(np.where(taxon.isna(), "", taxon.fillna("").map(lineage_of)), index=asv)
    genera = pd.Index(sorted(genus.unique()))
    gi = genera.get_indexer(genus)
    G = sp.csr_matrix((np.ones(len(asv)), (np.arange(len(asv)), gi)), shape=(len(asv), len(genera)))   # ASV x genus indicator
    rowsum = np.asarray(N.sum(axis=1)).ravel()
    lin_by_genus = lineage.groupby(genus.values).agg(lambda s: s.value_counts().index[0] if len(s) else "")
    n_asv_by_genus = genus.value_counts()
    unstrat = pd.read_csv(os.path.join(P2, "EC_unstrat.tsv.gz"), sep="\t", dtype={"function": str}).set_index("function").reindex(all_ecs).reindex(columns=samples).fillna(0.0)
    res, checks = {}, []
    for sname, ecs in ec_cols.items():
        E = pred[ecs].to_numpy(dtype=np.float64)                 # ASV x EC
        e_set = E.sum(axis=1)                                      # ASV total copies of the set
        GS = pd.DataFrame((G.T @ sp.diags(e_set) @ N).toarray(), index=genera, columns=samples)   # genus x sample
        GE = pd.DataFrame(G.T @ (E * rowsum[:, None]), index=genera, columns=ecs)                  # genus x EC, summed over samples
        res[sname] = (GS, GE, n_asv_by_genus.reindex(genera).fillna(0).astype(int), lin_by_genus.reindex(genera).fillna(""))
        for j, e in enumerate(ecs):
            per_sample = np.asarray((sp.diags(E[:, j]) @ N).sum(axis=0)).ravel()
            ref = unstrat.loc[e].to_numpy(dtype=np.float64)
            d = np.abs(per_sample - ref)
            checks.append({"set_name": sname, "ec": e, "total_recomputed": per_sample.sum(), "total_ec_unstrat": ref.sum(), "max_abs_diff": d.max(),
                           "n_samples_diff_gt_0.05": int((d > 0.05).sum()),
                           "max_rel_diff": float(np.nanmax(d / np.where(ref > 0, ref, np.nan))) if (ref > 0).any() else np.nan})
    log_cmd(cmd_log, f"# genus contributions ({', '.join(ec_cols)}; {len(genera):,} genus labels incl. unclassified / not in GG2): {time.time() - t0:.0f} s")
    return res, pd.DataFrame(checks)


def top_genus_table(GS, GE, n_asv, lineage, top_n=TOP_N):
    """Top `top_n` genera of one set by total copies, plus one 'all other genera' row.

    Columns: rank, genus, lineage, n_asvs, total_copies, share_of_set_total, median_per_sample_share and mean_per_sample_share (over samples with a
    non-zero set total), prevalence (share of samples where the genus contributes > 0), share_<ec> (share of each EC's cohort total).
    """
    total = GS.sum(axis=1)
    set_tot = GS.sum(axis=0)
    ok = set_tot > 0
    share = GS.loc[:, ok].div(set_tot[ok], axis=1)
    order = total.sort_values(ascending=False).index
    top, rest = order[:top_n], order[top_n:]
    rows = []
    for rank, g in enumerate(top, 1):
        row = {"rank": rank, "genus": g, "lineage_p_c_o_f": lineage[g], "n_asvs": int(n_asv[g]), "total_copies": total[g], "share_of_set_total": total[g] / total.sum(),
               "median_per_sample_share": float(share.loc[g].median()), "mean_per_sample_share": float(share.loc[g].mean()), "prevalence": float((GS.loc[g] > 0).mean())}
        for e in GE.columns:
            row[f"share_{e}"] = GE.loc[g, e] / GE[e].sum() if GE[e].sum() > 0 else np.nan
        rows.append(row)
    row = {"rank": top_n + 1, "genus": f"all other genera (n = {len(rest):,})", "lineage_p_c_o_f": "", "n_asvs": int(n_asv[rest].sum()), "total_copies": total[rest].sum(),
           "share_of_set_total": total[rest].sum() / total.sum(), "median_per_sample_share": float(share.loc[rest].sum(axis=0).median()),
           "mean_per_sample_share": float(share.loc[rest].sum(axis=0).mean()), "prevalence": float((GS.loc[rest].sum(axis=0) > 0).mean())}
    for e in GE.columns:
        row[f"share_{e}"] = GE.loc[rest, e].sum() / GE[e].sum() if GE[e].sum() > 0 else np.nan
    rows.append(row)
    return pd.DataFrame(rows)


def group_summary(scores, col, label):
    """Median, IQR, mean and n of every score by the levels of `col` (blank levels dropped), with the Kruskal-Wallis p across the levels."""
    rows = []
    d = scores[scores[col].fillna("") != ""]
    for s in SCORES:
        groups = [g[s].dropna().to_numpy() for _, g in d.groupby(col)]
        p = kruskal(*groups).pvalue if len(groups) > 1 and all(len(g) > 0 for g in groups) else np.nan
        for lev, g in d.groupby(col):
            v = g[s].dropna()
            rows.append({"score": s, "grouping": col, "grouping_label": label, "group": lev, "n": len(v), "median": v.median(), "q1": v.quantile(0.25),
                         "q3": v.quantile(0.75), "mean": v.mean(), "kruskal_p": p, "n_groups": len(groups)})
    return pd.DataFrame(rows)


def box_by_group(ax, scores, score, col, order, colours, title, ylabel):
    """Violin (coloured by level) + box of one score by the levels of `col` on `ax`, with n under each label."""
    data = [scores.loc[scores[col] == lev, score].dropna().to_numpy() for lev in order]
    parts = ax.violinplot(data, positions=np.arange(len(order)), showextrema=False, widths=0.8)
    for body, lev in zip(parts["bodies"], order):
        body.set_facecolor(colours.get(lev, "#888888")); body.set_alpha(0.35); body.set_edgecolor("none")
    ax.boxplot(data, positions=np.arange(len(order)), widths=0.25, showfliers=False, medianprops={"color": "k", "lw": 1.0},
               boxprops={"lw": 0.7}, whiskerprops={"lw": 0.7}, capprops={"lw": 0.7})
    ax.set_xticks(np.arange(len(order))); ax.set_xticklabels([f"{lev}\nn = {len(v):,}" for lev, v in zip(order, data)])
    ax.set_ylabel(ylabel); ax.set_title(title, loc="left"); ax.set_ylim(bottom=0)


def draw_figures(scores, top_tables, coords, summ, nsti_rows, panels=True):
    """Every figure of the step from the saved tables: the combined figures and (panels=True) each panel on its own under OUT_DIR/panels/."""
    protocols = [p for p in ["V4", "V5", "mexico-V5", "none"] if (scores["ffq_protocol"] == p).any()]
    mts = [m for m in ["UPF-low", "neutral", "UPF-high"] if (scores["microbiotype"] == m).any()]

    def kw(col, s):
        r = summ[(summ["grouping"] == col) & (summ["score"] == s)]
        return r["kruskal_p"].iloc[0] if len(r) else np.nan

    for col, order, colours, fname, glabel in [("ffq_protocol", protocols, PROTOCOL_COLOURS, "score_by_protocol", "FFQ protocol"),
                                               ("microbiotype", mts, MT_COLOURS, "score_by_microbiotype", "genus microbiotype (step 25)")]:
        fig, axes = plt.subplots(1, 4, figsize=(11, 3.1), constrained_layout=True)
        for ax, (s, slabel) in zip(axes, SCORES.items()):
            box_by_group(ax, scores, s, col, order, colours, f"{slabel}\nKruskal-Wallis p = {kw(col, s):.2g}", "ppm of total EC copies")
        fig.suptitle(f"Per-sample enzyme scores by {glabel} (n = {int(scores[col].fillna('').ne('').sum()):,} samples with a label). {SCOREABLE_NOTE}", fontsize=7, x=0.01, ha="left")
        save_figure(fig, os.path.join(OUT_DIR, fname)); plt.close(fig)
        if panels:
            for s, slabel in SCORES.items():
                fig, ax = panel_figure((3.6, 3.2))
                box_by_group(ax, scores, s, col, order, colours, f"{slabel} by {glabel}\nKruskal-Wallis p = {kw(col, s):.2g}; scoreable ECs only (step 3)", "ppm of total EC copies")
                save_panel(fig, OUT_DIR, fname, s)

    def bars(ax, sname, label_size=7):
        t = top_tables[sname].head(TOP_BARS)
        y = np.arange(len(t))[::-1]
        ax.barh(y, 100 * t["share_of_set_total"], color="#4477AA", height=0.7, label="share of the set's total copies")
        ax.plot(100 * t["median_per_sample_share"], y, "o", color="#EE6677", ms=3.5, label="median per-sample share")
        ax.set_yticks(y); ax.set_yticklabels(t["genus"], fontsize=label_size - 1)
        ax.set_xlabel("% of the set's copies"); ax.set_title(f"{SET_LABEL[sname]}: top {TOP_BARS} genera", loc="left")
        ax.legend(frameon=False, loc="lower right")
    fig, axes = plt.subplots(1, 3, figsize=(11, 3.8), constrained_layout=True)
    for ax, sname in zip(axes, ["mucin_core", "mucin_broad", "lps"]):
        bars(ax, sname)
    fig.suptitle(f"Genera carrying the enzyme sets (GG2 genus of each ASV, AGP step 18; contribution = normalised ASV abundance x predicted EC copies, summed over the set). {SCOREABLE_NOTE}",
                 fontsize=7, x=0.01, ha="left")
    save_figure(fig, os.path.join(OUT_DIR, "genus_contributions")); plt.close(fig)
    if panels:
        for sname in ["mucin_core", "mucin_broad", "lps"]:
            fig, ax = panel_figure((4.4, 3.8)); bars(ax, sname)
            ax.set_title(f"{SET_LABEL[sname]}: top {TOP_BARS} contributing genera\nbar = share of all copies of the set in the cohort; dot = median per-sample share; scoreable ECs only (step 3)", loc="left")
            save_panel(fig, OUT_DIR, "genus_contributions", sname)

    emb = scores.merge(coords, on="sample_name", how="inner")

    def tumap(ax, s, slabel):
        v = emb[s].to_numpy(); lo, hi = np.nanpercentile(v, [2, 98])
        sc = ax.scatter(emb["tumap1"], emb["tumap2"], c=np.clip(v, lo, hi), s=1.2, cmap="viridis", linewidths=0, rasterized=True)
        ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel("t-UMAP 1"); ax.set_ylabel("t-UMAP 2")
        ax.set_title(f"{slabel}\nn = {len(emb):,} samples; colour clipped at the 2nd / 98th percentile", loc="left")
        cb = plt.colorbar(sc, ax=ax, fraction=0.04, pad=0.02); cb.set_label("ppm of total EC copies")
        for spn in ax.spines.values():
            spn.set_visible(True); spn.set_linewidth(0.5)
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.8), constrained_layout=True)
    tumap(axes[0], "mucin_core_score", SCORES["mucin_core_score"]); tumap(axes[1], "lps_score", SCORES["lps_score"])
    fig.suptitle(f"Enzyme scores on the step-26 t-UMAP (genus-level embedding). {SCOREABLE_NOTE}", fontsize=7, x=0.01, ha="left")
    save_figure(fig, os.path.join(OUT_DIR, "tumap_scores")); plt.close(fig)
    if panels:
        for s in ["mucin_core_score", "lps_score"]:
            fig, ax = panel_figure((4.6, 4.0)); tumap(ax, s, SCORES[s] + " on the step-26 t-UMAP")
            save_panel(fig, OUT_DIR, "tumap_scores", s)

    n = nsti_rows.set_index("score")
    fig, ax = panel_figure((4.2, 3.0))
    ax.hist(scores["weighted_nsti"].dropna(), bins=60, color="#4477AA")
    med = scores["weighted_nsti"].median(); q1, q3 = scores["weighted_nsti"].quantile([0.25, 0.75])
    ax.axvline(med, color="k", ls="--", lw=0.8)
    ax.set_xlabel("abundance-weighted NSTI per sample (step 2)"); ax.set_ylabel("samples")
    ax.set_title(f"Sample NSTI: median {med:.4f}, IQR {q1:.4f}-{q3:.4f}, max {scores['weighted_nsti'].max():.4f}; n = {scores['weighted_nsti'].notna().sum():,}", loc="left")
    save_figure(fig, os.path.join(OUT_DIR, "nsti_histogram")); plt.close(fig)

    def nsti_scatter(ax, s, slabel):
        d = scores[[s, "weighted_nsti"]].dropna()
        ax.scatter(d["weighted_nsti"], d[s], s=1.5, c="#4477AA", alpha=0.4, linewidths=0, rasterized=True)
        ax.set_xlabel("weighted NSTI"); ax.set_ylabel("ppm of total EC copies")
        ax.set_title(f"{slabel}\nSpearman rho = {n.loc[s, 'spearman_rho']:+.3f}, p = {n.loc[s, 'spearman_p']:.2g}, n = {int(n.loc[s, 'n']):,}", loc="left")
    fig, axes = plt.subplots(1, 4, figsize=(11, 3.0), constrained_layout=True)
    for ax, (s, slabel) in zip(axes, SCORES.items()):
        nsti_scatter(ax, s, slabel)
    fig.suptitle("Artefact check: enzyme scores against the per-sample NSTI (a score that tracks NSTI reflects reference coverage, not biology)", fontsize=7, x=0.01, ha="left")
    save_figure(fig, os.path.join(OUT_DIR, "score_vs_nsti")); plt.close(fig)
    if panels:
        for s, slabel in SCORES.items():
            fig, ax = panel_figure((3.8, 3.2)); nsti_scatter(ax, s, slabel + " vs sample NSTI (artefact check)")
            save_panel(fig, OUT_DIR, "score_vs_nsti", s)
        readme = write_panels_readme(OUT_DIR, STEP)
        print(f"panels: {panel_count(OUT_DIR)} written under {os.path.dirname(readme)}")


def main():
    """Profiles, scores, genus contributions, group summaries, NSTI check, figures, codebook, report and notes for the docs (or --figures-only)."""
    figures_only = "--figures-only" in sys.argv[1:]
    for p in (os.path.join(P2, "EC_unstrat.tsv.gz"), TABLE, TAX, META, ASSIGN, COORDS, SETS):
        if not os.path.exists(p):
            sys.exit(f"{p} not found" + (f" - cohort '{COHORT}' has no PICRUSt2 run yet (step 2 was run for the primary cohort only)" if COHORT != "primary" else " - run steps 1-3 first"))
    os.makedirs(OUT_DIR, exist_ok=True)
    ect, sets = load_sets()
    coords = pd.read_csv(COORDS, dtype={"sample_name": str})[["sample_name", "tumap1", "tumap2"]]
    if figures_only:
        scores = pd.read_csv(os.path.join(OUT_DIR, "enzyme_scores.csv"), dtype={"sample_name": str, "ffq_protocol": str, "microbiotype": str}, keep_default_na=False, na_values=[""])
        for c in ("ffq_protocol", "microbiotype"):
            scores[c] = scores[c].fillna("")
        top_tables = {s: pd.read_csv(os.path.join(OUT_DIR, f"genus_contributions_{s}.csv")) for s in ["mucin_core", "mucin_broad", "lps"]}
        summ = pd.read_csv(os.path.join(OUT_DIR, "score_summary_by_group.csv")); nsti_rows = pd.read_csv(os.path.join(OUT_DIR, "nsti_check.csv"))
        draw_figures(scores, top_tables, coords, summ, nsti_rows)
        return
    cmd_log = open(os.path.join(OUT_DIR, "commands.sh"), "w")
    log_cmd(cmd_log, f"# commands run by scp/{STEP}/main.py on {dt.datetime.now():%Y-%m-%d %H:%M} (AGP_COHORT={COHORT})")
    log_cmd(cmd_log, f"cd scp/{STEP} && MPLBACKEND=Agg {PYTHON} main.py")
    t0 = time.time()

    # --- per-sample profiles and scores -------------------------------------------------------------------------
    unstrat = pd.read_csv(os.path.join(P2, "EC_unstrat.tsv.gz"), sep="\t", dtype={"function": str}).set_index("function")
    samples = unstrat.columns.to_numpy()
    total = unstrat.sum(axis=0)
    all_ecs = ect.loc[ect["scoreable"], "ec"].tolist()
    # ECs that are columns of the PICRUSt2 reference but were predicted in no sample are dropped from EC_unstrat by step 2 (all-zero rows);
    # they are scoreable and genuinely zero here, unlike the unscoreable ECs that are absent from the reference altogether
    all_zero = [e for e in all_ecs if e not in unstrat.index]
    copies = unstrat.reindex(all_ecs).fillna(0.0).T                     # sample x EC
    log_cmd(cmd_log, f"# scoreable ECs predicted in no sample (all-zero rows dropped by step 2, scored as 0): {', '.join(all_zero) if all_zero else 'none'}")
    ppm = copies.div(total, axis=0) * 1e6
    present = copies.gt(0)
    prof = pd.DataFrame({"sample_name": samples, "total_ec_copies": total.values})
    for e in all_ecs:
        prof[f"copies_{e}"] = copies[e].values; prof[f"ppm_{e}"] = ppm[e].values; prof[f"present_{e}"] = present[e].values.astype(int)
    prof.to_csv(os.path.join(OUT_DIR, "sample_enzyme_profiles.csv"), index=False, float_format="%.6g")
    log_cmd(cmd_log, f"# EC_unstrat: {unstrat.shape[0]:,} ECs x {unstrat.shape[1]:,} samples; {len(all_ecs)} scoreable set ECs; {time.time() - t0:.0f} s")

    scores = pd.DataFrame({"sample_name": samples, "total_ec_copies": total.values})
    scores["mucin_core_score"] = ppm[sets["mucin_core"]].sum(axis=1).values
    scores["mucin_broad_score"] = ppm[sets["mucin_broad"]].sum(axis=1).values
    scores["mucin_sulfatase_score"] = ppm[sets["mucin_sulfatase"]].sum(axis=1).values
    scores["lps_score"] = ppm[sets["lps"]].sum(axis=1).values
    scores["n_core_ecs_present"] = present[sets["mucin_core"]].sum(axis=1).values
    scores["n_lps_ecs_present"] = present[sets["lps"]].sum(axis=1).values
    nsti = pd.read_csv(os.path.join(P2, "sample_nsti.csv"), dtype={"sample_name": str}).set_index("sample_name")
    scores["weighted_nsti"] = scores["sample_name"].map(nsti["weighted_nsti"])
    meta = pd.read_csv(META, sep="\t", dtype=str, keep_default_na=False, usecols=META_COLS).set_index("sample_name")
    for ccol in META_COLS[1:]:
        scores[ccol] = scores["sample_name"].map(meta[ccol]).fillna("")
    asg = pd.read_csv(ASSIGN, dtype=str).set_index("sample_name")
    for k in (2, 4, 10):
        scores[f"dmm_K{k}"] = scores["sample_name"].map(asg[f"K{k}"]).fillna("")
    for ccol in ("upf_pct_energy", "upf_pct_grams", "upf_pct_grams_excl_beverages", "hei_total", "bloom_pct", "reads_after_blooms"):
        scores[ccol] = pd.to_numeric(scores[ccol], errors="coerce")
    scores["log10_depth"] = np.log10(scores["reads_after_blooms"])
    scores["ffq_protocol"] = scores["ffq_protocol"].replace("", "none")
    scores.to_csv(os.path.join(OUT_DIR, "enzyme_scores.csv"), index=False, float_format="%.6g")

    rows = []
    for r in ect[ect["scoreable"]].itertuples():
        v = ppm[r.ec]; rho, p = spearmanr(v, scores["weighted_nsti"], nan_policy="omit")
        rows.append({"ec": r.ec, "set_name": r.set_name, "tier": r.tier, "gene": r.gene, "name": r.name, "kegg_ko": r.kegg_ko, "total_copies": copies[r.ec].sum(),
                     "median_ppm": v.median(), "q1_ppm": v.quantile(0.25), "q3_ppm": v.quantile(0.75), "mean_ppm": v.mean(), "prevalence": float(present[r.ec].mean()),
                     "spearman_rho_nsti": rho, "spearman_p_nsti": p})
    ec_summary = pd.DataFrame(rows); ec_summary.to_csv(os.path.join(OUT_DIR, "ec_summary.csv"), index=False, float_format="%.6g")
    unscoreable = ect[~ect["scoreable"]][["ec", "set_name", "tier", "gene", "name"]]
    unscoreable.to_csv(os.path.join(OUT_DIR, "unscoreable_ecs.csv"), index=False)

    # --- genus contributions --------------------------------------------------------------------------------------
    N, asv, nsamples = normalised_table(cmd_log)
    if list(nsamples) != list(samples):
        sys.exit("sample order of table.biom differs from EC_unstrat")
    contrib, checks = genus_contributions(N, asv, samples, {"mucin_core": sets["mucin_core"], "mucin_broad": sets["mucin_broad"], "lps": sets["lps"]}, cmd_log)
    checks.to_csv(os.path.join(OUT_DIR, "contribution_check.csv"), index=False, float_format="%.6g")
    top_tables = {}
    for sname, (GS, GE, n_asv, lineage) in contrib.items():
        GS.round(2).to_csv(os.path.join(OUT_DIR, f"genus_contribution_matrix_{sname}.tsv.gz"), sep="\t", index_label="genus")
        top_tables[sname] = top_genus_table(GS, GE, n_asv, lineage)
        top_tables[sname].to_csv(os.path.join(OUT_DIR, f"genus_contributions_{sname}.csv"), index=False, float_format="%.6g")
    n_genera = len(next(iter(contrib.values()))[0])
    del N, contrib

    # --- summaries by group, NSTI check ----------------------------------------------------------------------------
    summ = pd.concat([group_summary(scores, col, lab) for col, lab in GROUPINGS.items()], ignore_index=True)
    summ.to_csv(os.path.join(OUT_DIR, "score_summary_by_group.csv"), index=False, float_format="%.6g")
    nsti_rows = []
    for s in SCORES:
        d = scores[[s, "weighted_nsti"]].dropna(); rho, p = spearmanr(d[s], d["weighted_nsti"])
        nsti_rows.append({"score": s, "n": len(d), "spearman_rho": rho, "spearman_p": p, "score_median": d[s].median(), "score_q1": d[s].quantile(0.25),
                          "score_q3": d[s].quantile(0.75), "nsti_median": d["weighted_nsti"].median(), "nsti_q1": d["weighted_nsti"].quantile(0.25),
                          "nsti_q3": d["weighted_nsti"].quantile(0.75), "nsti_max": d["weighted_nsti"].max()})
    nsti_rows = pd.DataFrame(nsti_rows); nsti_rows.to_csv(os.path.join(OUT_DIR, "nsti_check.csv"), index=False, float_format="%.6g")

    draw_figures(scores, top_tables, coords, summ, nsti_rows)

    # --- codebook ---------------------------------------------------------------------------------------------------
    cb = scores.copy()
    for ccol in cb.columns:
        cb[ccol] = cb[ccol].map(lambda x: "" if (x is None or (isinstance(x, float) and np.isnan(x))) else (f"{x:.6g}" if isinstance(x, float) else str(x)))
    n_pop, n_empty = write_variable_codebook(cb, os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
                                             title=f"AGP-enzyme-analysis step 4 - per-sample enzyme scores (enzyme_scores.csv), cohort {COHORT}",
                                             subset=cb["upf_pct_energy"].ne(""), subset_label="UPF respondents")

    # --- report -----------------------------------------------------------------------------------------------------
    def med_iqr(v):
        return f"{v.median():,.1f} ({v.quantile(0.25):,.1f}-{v.quantile(0.75):,.1f})"
    n_upf = int(scores["upf_pct_energy"].notna().sum())
    lines = [f"# Step 4 - per-sample enzyme profiles, scores and genus contributions (cohort: {COHORT})", "",
             f"Input: step-2 `EC_unstrat.tsv.gz` ({unstrat.shape[0]:,} ECs x {unstrat.shape[1]:,} samples). Relative abundance = copies / total EC copies of the sample, in ppm; "
             f"a score is the sum of the relative abundances of its ECs. {SCOREABLE_NOTE}", "",
             "Unscoreable ECs (excluded): " + "; ".join(f"{r.ec} ({r.tier}{', ' + r.gene if r.gene else ''})" for r in unscoreable.itertuples()) + ". "
             f"Scoreable ECs predicted in no sample (PICRUSt2 reference columns, all-zero here, kept as 0): {', '.join(all_zero) if all_zero else 'none'}.", "",
             f"Samples: {len(scores):,}; with UPF % energy: {n_upf:,}; with a genus microbiotype: {int(scores['microbiotype'].ne('').sum()):,}. "
             f"Total EC copies per sample: median {total.median():,.0f} (IQR {total.quantile(0.25):,.0f}-{total.quantile(0.75):,.0f}).", "",
             "## Scores (all samples)", "", "| score | ECs | median (IQR), ppm | mean | samples with score > 0 |", "|---|---|---|---|---|"]
    for s, ecs in [("mucin_core_score", sets["mucin_core"]), ("mucin_broad_score", sets["mucin_broad"]), ("mucin_sulfatase_score", sets["mucin_sulfatase"]), ("lps_score", sets["lps"])]:
        lines.append(f"| {s} | {len(ecs)} | {med_iqr(scores[s])} | {scores[s].mean():,.1f} | {int((scores[s] > 0).sum()):,} |")
    lines += ["", "## Scoreable ECs", "", "| EC | set | tier | gene | name | median ppm (IQR) | prevalence | Spearman rho vs NSTI |", "|---|---|---|---|---|---|---|---|"]
    for r in ec_summary.itertuples():
        lines.append(f"| {r.ec} | {r.set_name} | {r.tier} | {r.gene} | {r.name} | {r.median_ppm:,.1f} ({r.q1_ppm:,.1f}-{r.q3_ppm:,.1f}) | {100 * r.prevalence:.1f}% | {r.spearman_rho_nsti:+.3f} |")
    lines += ["", "## Scores by group (median (IQR) ppm; Kruskal-Wallis p across the levels)", ""]
    for col, lab in GROUPINGS.items():
        sub = summ[summ["grouping"] == col]
        levels = list(dict.fromkeys(sub["group"]))
        lines += [f"### {lab}", "", "| score | " + " | ".join(f"{l} (n = {int(sub[sub['group'] == l]['n'].iloc[0]):,})" for l in levels) + " | KW p |", "|---|" + "---|" * (len(levels) + 1)]
        for s in SCORES:
            ss = sub[sub["score"] == s].set_index("group")
            lines.append(f"| {s} | " + " | ".join(f"{ss.loc[l, 'median']:,.1f} ({ss.loc[l, 'q1']:,.1f}-{ss.loc[l, 'q3']:,.1f})" for l in levels) + f" | {ss['kruskal_p'].iloc[0]:.2g} |")
        lines.append("")
    lines += ["## Genus contributions (top 5 of each set; full top 30 in the CSVs)", "",
              f"Genus = GG2 genus of the ASV (AGP step 18; {n_genera:,} genus labels including 'unclassified <rank>' and 'not in GG2'); contribution = normalised ASV abundance "
              f"(counts / 16S copies, NSTI <= {MAX_NSTI:g}) x predicted EC copies, summed over the set's ECs. Agreement of the genus sums with EC_unstrat: "
              f"max absolute difference per sample {checks['max_abs_diff'].max():.3g} copies over {len(checks)} ECs.", ""]
    for sname in ["mucin_core", "mucin_broad", "lps"]:
        t = top_tables[sname]
        lines += [f"### {SET_LABEL[sname]}", "", "| rank | genus | lineage (p; c; o; f) | share of set total | median per-sample share | prevalence |", "|---|---|---|---|---|---|"]
        for r in t.head(5).itertuples():
            lines.append(f"| {r.rank} | {r.genus} | {r.lineage_p_c_o_f} | {100 * r.share_of_set_total:.1f}% | {100 * r.median_per_sample_share:.1f}% | {100 * r.prevalence:.1f}% |")
        lines += [f"Top 30 genera together: {100 * t.head(TOP_N)['share_of_set_total'].sum():.1f}% of the set's copies.", ""]
    lines += ["## NSTI artefact check", "", f"Sample NSTI: median {scores['weighted_nsti'].median():.4f}, IQR {scores['weighted_nsti'].quantile(0.25):.4f}-{scores['weighted_nsti'].quantile(0.75):.4f}, "
              f"max {scores['weighted_nsti'].max():.4f}.", "", "| score | Spearman rho vs NSTI | p | n |", "|---|---|---|---|"]
    for r in nsti_rows.itertuples():
        lines.append(f"| {r.score} | {r.spearman_rho:+.3f} | {r.spearman_p:.2g} | {int(r.n):,} |")
    lines += ["", f"Codebook: {n_pop} populated variables, {n_empty} empty.", "", "## Outputs", ""] + \
             [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in ["sample_enzyme_profiles.csv (sample-level, cluster only)", "enzyme_scores.csv (sample-level, cluster only)",
              "genus_contribution_matrix_<set>.tsv.gz (sample-level, cluster only)", "genus_contributions_mucin_core.csv", "genus_contributions_mucin_broad.csv", "genus_contributions_lps.csv",
              "ec_summary.csv", "unscoreable_ecs.csv", "score_summary_by_group.csv", "nsti_check.csv", "contribution_check.csv", "score_by_protocol.png", "score_by_microbiotype.png",
              "genus_contributions.png", "tumap_scores.png", "nsti_histogram.png", "score_vs_nsti.png", "panels/", "variable_codebook.md", "commands.sh"]]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")

    # --- notes for the docs ---------------------------------------------------------------------------------------------
    top5 = {s: ", ".join(f"{r.genus} {100 * r.share_of_set_total:.0f}%" for r in top_tables[s].head(5).itertuples()) for s in top_tables}
    prot = summ[summ["grouping"] == "ffq_protocol"]
    mt = summ[summ["grouping"] == "microbiotype"]

    def gm(tab, s, lev):
        r = tab[(tab["score"] == s) & (tab["group"] == lev)]
        return f"{r['median'].iloc[0]:,.0f}" if len(r) else "-"

    def kwp(tab, s):
        return f"{tab[tab['score'] == s]['kruskal_p'].iloc[0]:.2g}"
    notes = [f"# notes_for_docs - {STEP} (cohort {COHORT})", "", "## README step row", "",
             f"| 4 | enzyme profiles and scores | `scp/{STEP}/main.py` | step-2 `EC_unstrat.tsv.gz`, `EC_predicted.tsv.gz`, `marker_nsti.tsv.gz`, step-1 `table.biom`, step-3 sets, AGP steps 18 / 25 / 26 | "
             f"`metadata/{STEP}/enzyme_scores.csv` (4 scores x {len(scores):,} samples; cluster only), `sample_enzyme_profiles.csv` ({len(all_ecs)} scoreable ECs; cluster only), "
             f"`genus_contributions_<set>.csv` (top 30 genera), `score_summary_by_group.csv`, `nsti_check.csv`, 6 figures + panels |", "",
             "## Decisions rows", "",
             "| relative abundance = copies / total EC copies of the sample (ppm) | removes the per-sample scale of PICRUSt2 copies (depth x genome content) so that scores compare across samples |",
             "| scores sum relative abundances over the SCOREABLE ECs of a set; unscoreable ECs are excluded, not zero | 5 of 10 core, 9 of 30 host-glycan and 1 of 11 Lpx ECs are not PICRUSt2 EC columns; a zero would misstate the evidence |",
             "| genus contributions recomputed from the sparse normalised ASV table x EC_predicted rather than PICRUSt2 --strat | identical arithmetic (checked against EC_unstrat, max abs difference "
             f"{checks['max_abs_diff'].max():.3g} copies), without the per-ASV stratified table of 300k ASVs x 9k samples |",
             "| sensitivity branches (noabx, noabx-all) not run | they have no PICRUSt2 run (step 2 was run for the primary cohort only); the script reads sensitivity/<name>/ when AGP_COHORT is set |", "",
             "## METHODS paragraph", "",
             f"Per-sample enzyme profiles. From the PICRUSt2 EC table ({unstrat.shape[0]:,} ECs x {unstrat.shape[1]:,} samples) the copies of every scoreable EC of the mucin-degradation set "
             f"(core {len(sets['mucin_core'])}, host-glycan {len(sets['mucin_host_glycan'])}, sulfatase {len(sets['mucin_sulfatase'])}) and of the lipid A set ({len(sets['lps'])} ECs) were expressed as parts per million of the "
             f"sample's total EC copies, and four scores were formed as sums of these relative abundances: mucin_core_score, mucin_broad_score (core + host-glycan), mucin_sulfatase_score and lps_score. "
             f"ECs absent from the PICRUSt2 EC table ({', '.join(unscoreable['ec'])}) were excluded rather than scored as zero. The genus contribution to each set was computed as the "
             f"normalised ASV abundance (counts / predicted 16S copies, ASVs with NSTI <= {MAX_NSTI:g}; PICRUSt2's seqtab_norm) multiplied by the ASV's predicted copies of the set's ECs, summed over "
             f"the ASVs of each Greengenes2 genus (AGP step 18; {n_genera:,} genus labels), and reported as the share of the cohort total and as the median per-sample share. Scores were summarised by FFQ "
             f"protocol, by genus microbiotype and by DMM component (Kruskal-Wallis), and correlated (Spearman) with the per-sample abundance-weighted NSTI as an artefact check.", "",
             "## RESULTS paragraph", "",
             f"Across {len(scores):,} samples the mucin core score had a median of {med_iqr(scores['mucin_core_score'])} ppm, the broad score {med_iqr(scores['mucin_broad_score'])} ppm, the sulfatase "
             f"score {med_iqr(scores['mucin_sulfatase_score'])} ppm and the LPS score {med_iqr(scores['lps_score'])} ppm. By protocol (V4 / V5 / mexico-V5 medians) the core score was "
             f"{gm(prot, 'mucin_core_score', 'V4')} / {gm(prot, 'mucin_core_score', 'V5')} / {gm(prot, 'mucin_core_score', 'mexico-V5')} ppm (Kruskal-Wallis p = {kwp(prot, 'mucin_core_score')}) and the "
             f"LPS score {gm(prot, 'lps_score', 'V4')} / {gm(prot, 'lps_score', 'V5')} / {gm(prot, 'lps_score', 'mexico-V5')} ppm (p = {kwp(prot, 'lps_score')}). "
             f"By genus microbiotype (UPF-low / neutral / UPF-high) the core score was {gm(mt, 'mucin_core_score', 'UPF-low')} / {gm(mt, 'mucin_core_score', 'neutral')} / {gm(mt, 'mucin_core_score', 'UPF-high')} ppm "
             f"(p = {kwp(mt, 'mucin_core_score')}) and the LPS score {gm(mt, 'lps_score', 'UPF-low')} / {gm(mt, 'lps_score', 'neutral')} / {gm(mt, 'lps_score', 'UPF-high')} ppm "
             f"(p = {kwp(mt, 'lps_score')}). The top contributing genera were: mucin core - {top5['mucin_core']}; mucin broad - {top5['mucin_broad']}; LPS - {top5['lps']}. "
             f"Spearman correlations with the sample NSTI were " + ", ".join(f"{r.score} {r.spearman_rho:+.2f}" for r in nsti_rows.itertuples()) + ".",
             "", "## Not run", "", "Sensitivity branches noabx / noabx-all: no PICRUSt2 run exists for them (step 2 primary only); rerun this step with AGP_COHORT=<branch> once step 2 has been run there."]
    with open(os.path.join(OUT_DIR, "notes_for_docs.md"), "w") as fh:
        fh.write("\n".join(notes) + "\n")
    log_cmd(cmd_log, f"# finished in {time.time() - t0:.0f} s")
    cmd_log.close()
    print(f"samples={len(scores)} scores median: " + ", ".join(f"{s}={scores[s].median():.1f}" for s in SCORES) + f"; genera={n_genera}; max_abs_diff={checks['max_abs_diff'].max():.3g}; "
          f"nsti rho: " + ", ".join(f"{r.score}={r.spearman_rho:+.3f}" for r in nsti_rows.itertuples()) + f" -> {OUT_DIR}/report.md")


if __name__ == "__main__":
    if "--write-sbatch" in sys.argv[1:]:
        write_sbatch()
    else:
        main()
