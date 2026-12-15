#!/usr/bin/env python3
"""
Step 5: pathway table and KEGG-level view - which MetaCyc pathways, KEGG pathways and KEGG modules contain the
mucin-degradation and lipid A (Lpx) ECs, and how abundant they are per sample.

Purpose
    Summarise the three step-2 pathway tables (MetaCyc via MinPath; KEGG pathways and KEGG modules from the KO table
    with the PICRUSt2 2.6.3 map files) per sample as relative abundance (parts per million of the sample's total
    pathway abundance in that table): median, IQR, mean, prevalence. Identify the pathways / modules that contain
    the step-3 set ECs - KEGG through the ECs' KO ids (KEGG_pathways_to_KO.tsv, KEGG_modules_to_KO.tsv), MetaCyc
    through EC -> reaction (ec_level4_to_metacyc_rxn.tsv) -> pathway reaction structure
    (metacyc_path2rxn_struc_filt_pro.txt) - and whether each is in the predicted tables. Put the per-sample relative
    abundance of those pathways next to the step-4 scores (Spearman). One figure: heatmap of the set-linked
    pathways' median relative abundance by genus microbiotype. No diet statistics in this step.

Inputs (primary cohort; AGP_COHORT selects sensitivity/<name>/ - no PICRUSt2 run exists there yet)
    ../../metadata/2026-12-14-2-picrust2/pathways_out/path_abun_unstrat_descrip.tsv.gz        MetaCyc (555 pathways x 9,127 samples)
    ../../metadata/2026-12-14-2-picrust2/pathways_kegg_out/path_abun_unstrat_descrip.tsv.gz   KEGG pathways (211)
    ../../metadata/2026-12-14-2-picrust2/modules_kegg_out/path_abun_unstrat_descrip.tsv.gz    KEGG modules (320)
    ../../metadata/2026-12-14-3-enzyme-reference-sets/{mucin_degradation_ec_set.csv, lps_lipidA_ec_set.csv}   ECs, tiers, KO ids
    ../../metadata/2026-12-15-4-enzyme-profiles/enzyme_scores.csv                            scores, microbiotype per sample
    $PICRUST2_DEFAULT_FILES/pathway_mapfiles/{KEGG_pathways_to_KO.tsv, KEGG_modules_to_KO.tsv, ec_level4_to_metacyc_rxn.tsv, metacyc_path2rxn_struc_filt_pro.txt}
    $PICRUST2_DEFAULT_FILES/description_mapfiles/{metacyc_pathways_info.txt.gz, KEGG_pathways_info.tsv.gz, KEGG_modules_info.tsv.gz}

Outputs (../../metadata/<step>/)
    pathway_abundance_summary.csv   every pathway of the three tables: table, id, description, median / IQR / mean ppm, prevalence, set links
    pathways_with_set_ecs.csv       pathways / modules containing >= 1 set EC (all map-file pathways, with in_predicted_table): set, tier,
                                    member ECs / KOs, number of set ECs, share of the pathway's KOs / reactions that are set members
    pathway_ec_members.csv          long form: pathway x set EC (x KO / reaction)
    pathway_vs_score.csv            Spearman of each set-linked predicted pathway's ppm with the four step-4 scores
    pathway_by_microbiotype.csv     median ppm of each set-linked pathway by genus microbiotype (the heatmap's numbers)
    pathway_heatmap_by_microbiotype.{png,svg,pdf} (+ panels/ per table), report.md, variable_codebook.md (+ .csv), commands.sh, notes_for_docs.md

Usage
    cd AGP-enzyme-analysis/scp/2026-12-15-5-pathways && MPLBACKEND=Agg /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python main.py
"""

import datetime as dt
import gzip
import os
import re
import sys
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import spearmanr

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

STEP = os.path.basename(os.getcwd())
COHORT = os.environ.get("AGP_COHORT", "primary")
ROOT = "../.." if COHORT == "primary" else f"../../sensitivity/{COHORT}"
P2 = f"{ROOT}/metadata/2026-12-14-2-picrust2"
SETS = "../../metadata/2026-12-14-3-enzyme-reference-sets"
SCORES_CSV = f"{ROOT}/metadata/2026-12-15-4-enzyme-profiles/enzyme_scores.csv"
OUT_DIR = f"{ROOT}/metadata/{STEP}"
DEF = os.environ.get("PICRUST2_DEFAULT_FILES", "/ihome/ddavar/sba50/.conda/envs/picrust2/lib/python3.12/site-packages/picrust2/default_files")
MAPS = os.path.join(DEF, "pathway_mapfiles")
DESC = os.path.join(DEF, "description_mapfiles")
TABLES = {"metacyc": ("pathways_out/path_abun_unstrat_descrip.tsv.gz", "MetaCyc pathway"),
          "kegg_pathway": ("pathways_kegg_out/path_abun_unstrat_descrip.tsv.gz", "KEGG pathway"),
          "kegg_module": ("modules_kegg_out/path_abun_unstrat_descrip.tsv.gz", "KEGG module")}
SCORES = ["mucin_core_score", "mucin_broad_score", "mucin_sulfatase_score", "lps_score"]
MT_ORDER = ["UPF-low", "neutral", "UPF-high"]
SCOREABLE_NOTE = ("Set ECs that PICRUSt2 cannot score (core 3.2.1.111, 3.2.1.217, 3.2.1.49, 3.2.1.63, 4.2.2.15; 9 host-glycan ECs; LpxT 2.7.4.29) are mapped through their "
                  "KO / reaction ids where those exist but contribute no abundance; a pathway is 'set-linked' by map-file membership, not by evidence of the enzyme in these samples.")


def log_cmd(fh, text):
    """Append one line to commands.sh and flush."""
    fh.write(text.rstrip("\n") + "\n"); fh.flush()


def load_sets():
    """One row per set EC: ec, set_name (mucin / lps), tier, gene, name, kos (list from kegg_ko), scoreable."""
    m = pd.read_csv(os.path.join(SETS, "mucin_degradation_ec_set.csv"), dtype=str, keep_default_na=False)
    l = pd.read_csv(os.path.join(SETS, "lps_lipidA_ec_set.csv"), dtype=str, keep_default_na=False)
    rows = []
    for r in m.itertuples():
        if r.unresolvable.lower() == "true":
            continue
        rows.append({"ec": r.ec, "set_name": "mucin", "tier": r.tier, "gene": "", "name": r.enzyme_name_picrust2 or r.enzyme_name_kegg.split(";")[0],
                     "kos": [k for k in (r.kegg_ko or r.kegg_ko_current).split(";") if k], "scoreable": r.in_picrust2_ec_table.lower() == "true"})
    for r in l.itertuples():
        rows.append({"ec": r.ec, "set_name": "lps", "tier": "lps", "gene": r.gene, "name": r.enzyme_name,
                     "kos": [k for k in (r.kegg_ko or r.kegg_ko_current).split(";") if k], "scoreable": r.in_picrust2_ec_table.lower() == "true"})
    return pd.DataFrame(rows)


def read_ko_map(path):
    """KEGG_pathways_to_KO.tsv / KEGG_modules_to_KO.tsv: first field = pathway / module id, the rest = KO ids. Returns dict id -> set of KOs."""
    out = {}
    with open(path) as fh:
        for line in fh:
            parts = line.rstrip("\n").split("\t")
            if parts and parts[0]:
                out[parts[0]] = set(p for p in parts[1:] if p)
    return out


def read_metacyc_maps():
    """EC -> MetaCyc reactions (ec_level4_to_metacyc_rxn.tsv) and pathway -> reactions (metacyc_path2rxn_struc_filt_pro.txt; the structure tokens are
    flattened: brackets, commas, '+' and the leading '-' of a reaction id are dropped). Returns (dict EC -> set(rxn), dict pathway -> set(rxn)).
    """
    ec2rxn = {}
    with open(os.path.join(MAPS, "ec_level4_to_metacyc_rxn.tsv")) as fh:
        for line in fh:
            ec, rx = line.rstrip("\n").split("\t")[:2]
            ec2rxn[ec.replace("EC:", "")] = set(r for r in rx.split(",") if r)
    pwy2rxn = {}
    with open(os.path.join(MAPS, "metacyc_path2rxn_struc_filt_pro.txt")) as fh:
        for line in fh:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 2:
                continue
            toks = [t.lstrip("-") for t in re.sub(r"[(),+]", " ", parts[1]).split() if t.strip("-")]
            pwy2rxn[parts[0]] = set(toks)
    return ec2rxn, pwy2rxn


def read_descriptions():
    """id -> description for MetaCyc pathways, KEGG pathways and KEGG modules from the PICRUSt2 description map files."""
    d = {}
    with gzip.open(os.path.join(DESC, "metacyc_pathways_info.txt.gz"), "rt") as fh:
        for line in fh:
            p = line.rstrip("\n").split("\t")
            if len(p) >= 2:
                d[p[0]] = p[1]
    for f in ("KEGG_pathways_info.tsv.gz", "KEGG_modules_info.tsv.gz"):
        with gzip.open(os.path.join(DESC, f), "rt") as fh:
            for line in fh:
                p = line.rstrip("\n").split("\t")
                if len(p) >= 2:
                    d[p[0]] = p[1]
    return d


def link_pathways(ect, ko_maps, ec2rxn, pwy2rxn, descriptions, predicted_ids):
    """Pathways / modules of the map files that contain >= 1 set EC.

    KEGG: an EC is a member of a pathway when one of its KO ids is in the pathway's KO list; MetaCyc: when one of its reactions is in the pathway's
    reaction structure. Returns (pathways_with_set_ecs DataFrame: one row per table x pathway, pathway_ec_members DataFrame: long form).
    """
    members, summary = [], []
    sources = {"kegg_pathway": ("ko", ko_maps["kegg_pathway"]), "kegg_module": ("ko", ko_maps["kegg_module"]), "metacyc": ("rxn", pwy2rxn)}
    for table, (kind, pmap) in sources.items():
        for pid, items in pmap.items():
            hits = []
            for r in ect.itertuples():
                ids = set(r.kos) if kind == "ko" else ec2rxn.get(r.ec, set())
                shared = sorted(ids & items)
                if shared:
                    hits.append((r, shared))
            if not hits:
                continue
            for r, shared in hits:
                members.append({"table": table, "pathway": pid, "description": descriptions.get(pid, ""), "ec": r.ec, "set_name": r.set_name, "tier": r.tier, "gene": r.gene,
                                "enzyme_name": r.name, "matched_ids": ";".join(shared), "ec_scoreable": r.scoreable})
            sets_hit = sorted({r.set_name for r, _ in hits}); tiers = sorted({r.tier for r, _ in hits})
            n_items_set = len({i for _, shared in hits for i in shared})
            summary.append({"table": table, "pathway": pid, "description": descriptions.get(pid, ""), "in_predicted_table": pid in predicted_ids[table],
                            "sets": ";".join(sets_hit), "tiers": ";".join(tiers), "n_set_ecs": len({r.ec for r, _ in hits}),
                            "n_set_ecs_scoreable": len({r.ec for r, _ in hits if r.scoreable}),
                            "set_ecs": ";".join(sorted({r.ec for r, _ in hits})), "set_genes": ";".join(sorted({r.gene for r, _ in hits if r.gene})),
                            "n_items_in_pathway": len(items), "n_items_from_set": n_items_set, "share_items_from_set": n_items_set / len(items) if items else np.nan,
                            "item_kind": "KO" if kind == "ko" else "MetaCyc reaction"})
    return pd.DataFrame(summary), pd.DataFrame(members)


def heatmap(ax, mat, title, cbar=True):
    """log10(median ppm + 1) heatmap of pathways (rows) x microbiotypes (columns) with the median ppm printed in each cell."""
    vals = np.log10(mat.to_numpy(dtype=float) + 1)
    im = ax.imshow(vals, aspect="auto", cmap="YlGnBu", vmin=0, vmax=max(1.0, np.nanmax(vals)))
    ax.set_xticks(range(mat.shape[1])); ax.set_xticklabels(mat.columns)
    ax.set_yticks(range(mat.shape[0])); ax.set_yticklabels(mat.index, fontsize=6)
    for i in range(mat.shape[0]):
        for j in range(mat.shape[1]):
            v = mat.iat[i, j]
            ax.text(j, i, f"{v:,.0f}" if v >= 10 else f"{v:.1f}", ha="center", va="center", fontsize=5.5, color="white" if vals[i, j] > 0.6 * np.nanmax(vals) else "black")
    ax.set_title(title, loc="left")
    for s in ax.spines.values():
        s.set_visible(False)
    if cbar:
        cb = plt.colorbar(im, ax=ax, fraction=0.05, pad=0.02); cb.set_label("log10(median ppm + 1)")
    return im


def main():
    """Pathway summaries, set-linked pathways, pathway vs score, heatmap by microbiotype, codebook, report, notes."""
    for p in [os.path.join(P2, f) for f, _ in TABLES.values()] + [SCORES_CSV, MAPS, DESC]:
        if not os.path.exists(p):
            sys.exit(f"{p} not found" + (f" - cohort '{COHORT}' has no PICRUSt2 run yet" if COHORT != "primary" else " - run steps 2-4 first"))
    os.makedirs(OUT_DIR, exist_ok=True)
    cmd_log = open(os.path.join(OUT_DIR, "commands.sh"), "w")
    log_cmd(cmd_log, f"# commands run by scp/{STEP}/main.py on {dt.datetime.now():%Y-%m-%d %H:%M} (AGP_COHORT={COHORT})")
    log_cmd(cmd_log, f"cd scp/{STEP} && MPLBACKEND=Agg {sys.executable} main.py")
    t0 = time.time()
    ect = load_sets()
    scores = pd.read_csv(SCORES_CSV, dtype={"sample_name": str, "microbiotype": str}, keep_default_na=False, na_values=[""]).set_index("sample_name")
    scores["microbiotype"] = scores["microbiotype"].fillna("")
    global MT_ORDER
    MT_ORDER = [m for m in MT_ORDER if (scores["microbiotype"] == m).any()]   # step 25 produced UPF-low and neutral only

    # --- tables and per-sample relative abundance ------------------------------------------------------------------
    rel, desc_tab, summary_rows, predicted_ids = {}, {}, [], {}
    for table, (f, label) in TABLES.items():
        df = pd.read_csv(os.path.join(P2, f), sep="\t", dtype={"pathway": str, "description": str}).set_index("pathway")
        desc_tab[table] = df["description"]
        ab = df.drop(columns="description").astype(float)
        tot = ab.sum(axis=0)
        ppm = ab.div(tot.where(tot > 0), axis=1) * 1e6
        rel[table] = ppm
        predicted_ids[table] = set(df.index)
        for pid in ppm.index:
            v = ppm.loc[pid]
            summary_rows.append({"table": table, "pathway": pid, "description": desc_tab[table][pid], "n_samples": int(v.notna().sum()), "median_ppm": v.median(),
                                 "q1_ppm": v.quantile(0.25), "q3_ppm": v.quantile(0.75), "mean_ppm": v.mean(), "prevalence": float((v > 0).mean()), "total_abundance": ab.loc[pid].sum()})
        log_cmd(cmd_log, f"# {label}: {ab.shape[0]:,} x {ab.shape[1]:,}; per-sample total median {tot.median():,.0f}")
    summary = pd.DataFrame(summary_rows)

    # --- set-linked pathways ----------------------------------------------------------------------------------------
    ko_maps = {"kegg_pathway": read_ko_map(os.path.join(MAPS, "KEGG_pathways_to_KO.tsv")), "kegg_module": read_ko_map(os.path.join(MAPS, "KEGG_modules_to_KO.tsv"))}
    ec2rxn, pwy2rxn = read_metacyc_maps()
    descriptions = read_descriptions()
    linked, members = link_pathways(ect, ko_maps, ec2rxn, pwy2rxn, descriptions, predicted_ids)
    linked = linked.sort_values(["table", "sets", "n_set_ecs"], ascending=[True, True, False])
    linked.to_csv(os.path.join(OUT_DIR, "pathways_with_set_ecs.csv"), index=False, float_format="%.4g")
    members.to_csv(os.path.join(OUT_DIR, "pathway_ec_members.csv"), index=False)
    key = linked.set_index(["table", "pathway"])
    summary["set_linked"] = [(t, p) in key.index for t, p in zip(summary["table"], summary["pathway"])]
    summary["sets"] = [key.loc[(t, p), "sets"] if (t, p) in key.index else "" for t, p in zip(summary["table"], summary["pathway"])]
    summary["set_ecs"] = [key.loc[(t, p), "set_ecs"] if (t, p) in key.index else "" for t, p in zip(summary["table"], summary["pathway"])]
    summary.to_csv(os.path.join(OUT_DIR, "pathway_abundance_summary.csv"), index=False, float_format="%.6g")
    log_cmd(cmd_log, f"# map files: {len(ko_maps['kegg_pathway'])} KEGG pathways, {len(ko_maps['kegg_module'])} KEGG modules, {len(pwy2rxn)} MetaCyc pathways, {len(ec2rxn)} ECs with reactions")

    # --- pathway vs score and by microbiotype (set-linked pathways present in the predicted tables) ------------------
    present = linked[linked["in_predicted_table"]]
    vs_rows, mt_rows = [], []
    for r in present.itertuples():
        v = rel[r.table].loc[r.pathway].reindex(scores.index)
        row = {"table": r.table, "pathway": r.pathway, "description": r.description, "sets": r.sets, "set_ecs": r.set_ecs, "n": int(v.notna().sum()),
               "median_ppm": v.median(), "prevalence": float((v > 0).mean())}
        for s in SCORES:
            d = pd.concat([v, scores[s]], axis=1).dropna()
            rho, p = spearmanr(d.iloc[:, 0], d.iloc[:, 1])
            row[f"spearman_rho_{s}"] = rho; row[f"spearman_p_{s}"] = p
        vs_rows.append(row)
        mrow = {"table": r.table, "pathway": r.pathway, "description": r.description, "sets": r.sets}
        for m in MT_ORDER:
            vm = v[scores["microbiotype"] == m]
            mrow[f"median_ppm_{m}"] = vm.median(); mrow[f"n_{m}"] = int(vm.notna().sum())
        mrow["median_ppm_all"] = v.median()
        mt_rows.append(mrow)
    vs = pd.DataFrame(vs_rows); vs.to_csv(os.path.join(OUT_DIR, "pathway_vs_score.csv"), index=False, float_format="%.6g")
    bymt = pd.DataFrame(mt_rows); bymt.to_csv(os.path.join(OUT_DIR, "pathway_by_microbiotype.csv"), index=False, float_format="%.6g")

    # --- figure: heatmap by microbiotype, one panel per table ---------------------------------------------------------
    n_mt = {m: int((scores["microbiotype"] == m).sum()) for m in MT_ORDER}
    panels_data = {}
    for table, (_, label) in TABLES.items():
        b = bymt[bymt["table"] == table]
        if len(b) == 0:
            continue
        mat = b.set_index(b["pathway"] + "  " + b["description"].str.slice(0, 48) + "  [" + b["sets"] + "]")[[f"median_ppm_{m}" for m in MT_ORDER]]
        mat.columns = [f"{m}\nn = {n_mt[m]:,}" for m in MT_ORDER]
        panels_data[table] = (mat.sort_values(mat.columns[1], ascending=False), label)
    heights = [max(1.2, 0.22 * len(m) + 0.9) for m, _ in panels_data.values()]
    fig, axes = plt.subplots(len(panels_data), 1, figsize=(7.4, sum(heights)), gridspec_kw={"height_ratios": heights}, constrained_layout=True)
    for ax, (table, (mat, label)) in zip(np.atleast_1d(axes), panels_data.items()):
        heatmap(ax, mat, f"{label}s with set ECs ({len(mat)} of {len(rel[table]):,} predicted)")
    fig.suptitle(f"Set-linked pathways by genus microbiotype (step 25; n = {sum(n_mt.values()):,} samples with a label). Cell = median relative abundance in ppm of the "
                 f"table's total; colour = log10(ppm + 1).\n{SCOREABLE_NOTE}", fontsize=7, x=0.01, ha="left")
    save_figure(fig, os.path.join(OUT_DIR, "pathway_heatmap_by_microbiotype")); plt.close(fig)
    for table, (mat, label) in panels_data.items():
        fig, ax = panel_figure((7.0, max(1.6, 0.24 * len(mat) + 1.2)))
        heatmap(ax, mat, f"{label}s containing mucin-set or LPS-set ECs ({len(mat)} of {len(rel[table]):,} predicted): median ppm of the table's total per genus microbiotype "
                         f"(n = {sum(n_mt.values()):,} labelled samples)")
        save_panel(fig, OUT_DIR, "pathway_heatmap_by_microbiotype", table)
    write_panels_readme(OUT_DIR, STEP)

    # --- codebook (pathway_abundance_summary) --------------------------------------------------------------------------
    cb = summary.copy()
    for ccol in cb.columns:
        cb[ccol] = cb[ccol].map(lambda x: "" if (x is None or (isinstance(x, float) and np.isnan(x))) else (f"{x:.6g}" if isinstance(x, float) else str(x)))
    n_pop, n_empty = write_variable_codebook(cb, os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
                                             title=f"AGP-enzyme-analysis step 5 - pathway abundance summary (pathway_abundance_summary.csv; one row per pathway), cohort {COHORT}")

    # --- report ---------------------------------------------------------------------------------------------------------
    lines = [f"# Step 5 - pathway table and KEGG-level view (cohort: {COHORT})", "",
             "Relative abundance of a pathway = its PICRUSt2 abundance / the sample's total over all pathways of the same table, in ppm. " + SCOREABLE_NOTE, "",
             "## Tables", "", "| table | pathways predicted | pathways in the map file | set-linked in map file | set-linked and predicted |", "|---|---|---|---|---|"]
    map_n = {"metacyc": len(pwy2rxn), "kegg_pathway": len(ko_maps["kegg_pathway"]), "kegg_module": len(ko_maps["kegg_module"])}
    for table, (_, label) in TABLES.items():
        l_ = linked[linked["table"] == table]
        lines.append(f"| {label} | {len(rel[table]):,} | {map_n[table]:,} | {len(l_)} | {int(l_['in_predicted_table'].sum())} |")
    lines += ["", "## Set-linked pathways (map-file membership; predicted = present in the step-2 table)", "",
              "| table | pathway | description | sets | set ECs (n scoreable) | set items / pathway items | predicted | median ppm | prevalence |", "|---|---|---|---|---|---|---|---|---|"]
    s_idx = summary.set_index(["table", "pathway"])
    for r in linked.itertuples():
        med = s_idx.loc[(r.table, r.pathway), "median_ppm"] if r.in_predicted_table else np.nan
        prev = s_idx.loc[(r.table, r.pathway), "prevalence"] if r.in_predicted_table else np.nan
        lines.append(f"| {r.table} | {r.pathway} | {r.description} | {r.sets} | {r.set_ecs} ({r.n_set_ecs_scoreable}) | {r.n_items_from_set} / {r.n_items_in_pathway} | "
                     f"{'yes' if r.in_predicted_table else 'no'} | {'' if pd.isna(med) else f'{med:,.1f}'} | {'' if pd.isna(prev) else f'{100 * prev:.1f}%'} |")
    lines += ["", "## Set-linked predicted pathways vs the step-4 scores (Spearman rho over all samples)", "",
              "| table | pathway | description | sets | rho mucin core | rho mucin broad | rho sulfatase | rho LPS |", "|---|---|---|---|---|---|---|---|"]
    for r in vs.itertuples():
        lines.append(f"| {r.table} | {r.pathway} | {r.description} | {r.sets} | {r.spearman_rho_mucin_core_score:+.3f} | {r.spearman_rho_mucin_broad_score:+.3f} | "
                     f"{r.spearman_rho_mucin_sulfatase_score:+.3f} | {r.spearman_rho_lps_score:+.3f} |")
    lines += ["", "## Median ppm by genus microbiotype (" + ", ".join(f"{m} n = {n_mt[m]:,}" for m in MT_ORDER) + ")", "",
              "| table | pathway | description | " + " | ".join(MT_ORDER) + " | all |", "|---|---|---|" + "---|" * (len(MT_ORDER) + 1)]
    for r in bymt.to_dict("records"):
        lines.append(f"| {r['table']} | {r['pathway']} | {r['description']} | " + " | ".join(f"{r[f'median_ppm_{m}']:,.1f}" for m in MT_ORDER) + f" | {r['median_ppm_all']:,.1f} |")
    lines += ["", "## Most abundant pathways per table (top 5 by median ppm)", ""]
    for table, (_, label) in TABLES.items():
        s_ = summary[summary["table"] == table].sort_values("median_ppm", ascending=False).head(5)
        lines += [f"### {label}", "", "| pathway | description | median ppm (IQR) | prevalence |", "|---|---|---|---|"] + \
                 [f"| {r.pathway} | {r.description} | {r.median_ppm:,.0f} ({r.q1_ppm:,.0f}-{r.q3_ppm:,.0f}) | {100 * r.prevalence:.1f}% |" for r in s_.itertuples()] + [""]
    lines += [f"Codebook: {n_pop} populated variables, {n_empty} empty. No diet statistics in this step (step 7).", "", "## Outputs", ""] + \
             [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in ["pathway_abundance_summary.csv", "pathways_with_set_ecs.csv", "pathway_ec_members.csv", "pathway_vs_score.csv",
              "pathway_by_microbiotype.csv", "pathway_heatmap_by_microbiotype.png", "panels/", "variable_codebook.md", "commands.sh"]]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")

    # --- notes for the docs ------------------------------------------------------------------------------------------------
    lps_pred = linked[(linked["sets"].str.contains("lps")) & linked["in_predicted_table"]]
    muc_pred = linked[(linked["sets"].str.contains("mucin")) & linked["in_predicted_table"]]
    best = vs.loc[vs["spearman_rho_lps_score"].idxmax()] if len(vs) else None
    notes = [f"# notes_for_docs - {STEP} (cohort {COHORT})", "", "## README step row", "",
             f"| 5 | pathway table and KEGG-level view | `scp/{STEP}/main.py` | step-2 MetaCyc / KEGG pathway / KEGG module tables, step-3 sets (KO ids), step-4 scores, PICRUSt2 2.6.3 map files | "
             f"`metadata/{STEP}/pathway_abundance_summary.csv` ({len(summary):,} pathways), `pathways_with_set_ecs.csv` ({len(linked)} set-linked, {int(linked['in_predicted_table'].sum())} predicted), "
             f"`pathway_vs_score.csv`, `pathway_by_microbiotype.csv`, heatmap + panels |", "",
             "## Decisions rows", "",
             "| relative abundance per table (ppm of the sample's total MetaCyc / KEGG-pathway / KEGG-module abundance) | the three tables have different scales (MinPath vs KO sums); within-table normalisation keeps them comparable across samples |",
             "| set membership by map-file ids (KO for KEGG, reaction for MetaCyc), scoreable and unscoreable ECs alike | documents where the sets sit in the pathway hierarchy; abundance evidence comes only from the scoreable ECs (stated in every table) |",
             "| no diet statistics | reserved for step 7 so the pathway view stays descriptive |", "",
             "## METHODS paragraph", "",
             f"Pathway view. The step-2 MetaCyc ({len(rel['metacyc']):,}), KEGG pathway ({len(rel['kegg_pathway']):,}) and KEGG module ({len(rel['kegg_module']):,}) abundances were expressed per sample as parts per million "
             f"of the table's total and summarised (median, IQR, prevalence). Pathways containing set enzymes were identified from the PICRUSt2 2.6.3 map files: KEGG pathways and modules through the "
             f"ECs' KO ids, MetaCyc pathways through EC -> reaction -> pathway structure; {len(linked)} entries were set-linked, {int(linked['in_predicted_table'].sum())} of them present in the predicted tables "
             f"({len(lps_pred)} lipid A / LPS, {len(muc_pred)} mucin-set). Their per-sample relative abundance was correlated (Spearman) with the step-4 scores and tabulated by genus microbiotype.", "",
             "## RESULTS paragraph", "",
             f"The lipid A set maps to " + ", ".join(f"{r.pathway} ({r.description})" for r in lps_pred.itertuples()) + ". " +
             (f"The strongest LPS-score correlate was {best['pathway']} ({best['description']}; rho = {best['spearman_rho_lps_score']:+.2f}). " if best is not None else "") +
             f"Mucin-set ECs map to " + ", ".join(f"{r.pathway} ({r.description})" for r in muc_pred.itertuples()) + ".", "",
             "## Not run", "", "Sensitivity branches noabx / noabx-all: no PICRUSt2 run exists for them (step 2 primary only)."]
    with open(os.path.join(OUT_DIR, "notes_for_docs.md"), "w") as fh:
        fh.write("\n".join(notes) + "\n")
    log_cmd(cmd_log, f"# finished in {time.time() - t0:.0f} s; panels {panel_count(OUT_DIR)}")
    cmd_log.close()
    print(f"pathways={len(summary)} linked={len(linked)} predicted_linked={int(linked['in_predicted_table'].sum())} lps_predicted={len(lps_pred)} mucin_predicted={len(muc_pred)} -> {OUT_DIR}/report.md")


if __name__ == "__main__":
    main()
