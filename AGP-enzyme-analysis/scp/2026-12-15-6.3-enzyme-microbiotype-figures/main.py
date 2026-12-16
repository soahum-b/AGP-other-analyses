#!/usr/bin/env python3
"""
Step 6.3: individual figures of the enzyme microbiotypes (FIGURE-ONLY step - no statistic is computed or recomputed).

For every matrix (core, broad, LPS) and every K in {2, 4, 8} + the step-6 K* + the step-6.2 K* (both criteria):
  (a) tumap_<matrix>_K<k>              all samples on the step-26 t-UMAP coloured by DMM component, boxed labels EM1..EMk at the
                                       component medians (pushed apart where they overlap, leader line to the median), legend
                                       outside the axes with n per component, footnote 'scoreable ECs only'.
  (b) card_<matrix>_K<k>_EM<j>         one 2 x 2 card per component:
        (i)   t-UMAP, the component's samples in its colour over all others in grey; n and median posterior in the title
        (ii)  EC profile: median ppm of every scoreable set EC in the component vs the whole cohort (paired bars; log axis when
              the medians span > 50-fold)
        (iii) the 10 genera contributing most to the set's copies within the component (mean per-sample share, step-4 genus x
              sample matrices) vs the cohort
        (iv)  UPF % energy quartile composition (Q1-Q4, within FFQ protocol) of the component's respondents vs all respondents
              (dashed), with the step-7 / 7.2 Q4-vs-Q1 OR, q_BH, CMH-on-protocol p and Cochran-Armitage trend z in the title
      Every card's four panels are also written as single panels under panels/ (figio.save_panel; panels/README.md).
Component colours are the same in (a) and (b): EMj -> PALETTE[j - 1], fixed per K.
Descriptive values on the cards (medians, shares, quartile percentages) are read from the step-7 / 7.2 tables where a clustering
was tested there (core K 2..16, broad K 6 / 8 / 13 / 15, LPS K 4 / 8 / 14 / 15; UPF % energy) and otherwise summarised directly
from the sample-level labels and profiles (no test is run; such cards say so in the panel title).
Also written: figure_index.csv (one row per figure), panel_coverage.csv + nonfigure_md5.csv (panel coverage of steps 4, 5, 6,
6.2, 7, 7.2 and the md5 of their non-figure outputs - this step writes nothing outside its own folder), report.md,
notes_for_docs.md, commands.sh.
Inputs  ../../metadata/2026-12-15-4-enzyme-profiles/{sample_enzyme_profiles.csv, enzyme_scores.csv, ec_summary.csv, genus_contribution_matrix_*.tsv.gz}
        ../../metadata/2026-12-15-6-enzyme-microbiotypes/k_star.csv
        ../../metadata/2026-12-15-6.2-enzyme-microbiotypes-extended-K/{assignments_enzyme_all_K_extended{,_broad,_lps}.csv, k_star_extended.csv}
        ../../metadata/2026-12-15-7-upf-association/{enrichment_per_cluster.csv, trend_per_cluster.csv}
        ../../metadata/2026-12-15-7.2-upf-association-extended-K/{enrichment_per_cluster_extended.csv, trend_per_cluster_extended.csv}
        ../../../AGP-analysis/metadata/2026-12-11-26-mcculloch-ordination/mcculloch/tumap_coordinates_clusters.csv
Usage   cd AGP-enzyme-analysis/scp/2026-12-15-6.3-enzyme-microbiotype-figures
        python main.py --write-sbatch && sbatch run.sbatch      # 4 CPU / 16 GB / 3 h
        MPLBACKEND=Agg <qiime2 python> main.py                  # interactive
        python main.py --only core_K8                           # one clustering (debug; report lists only what was drawn)
"""
import datetime as dt
import glob
import hashlib
import importlib.util
import os
import sys
import textwrap
import time
import warnings

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

sys.path.insert(0, "../lib")
from figio import save_figure as _save_figure, panel_figure, save_panel, write_panels_readme, panel_count, fit_text_to_figure  # noqa: E402

STEP6 = "2026-12-15-6-enzyme-microbiotypes"
STEP62 = "2026-12-15-6.2-enzyme-microbiotypes-extended-K"
STEP7 = "2026-12-15-7-upf-association"
STEP72 = "2026-12-15-7.2-upf-association-extended-K"


def _import(name, path):
    """Import a step script as a module (its STEP / OUT_DIR resolve to THIS folder; nothing is run)."""
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


s6 = _import("s6", os.path.join("..", STEP6, "main.py"))      # constants (MATRICES, PALETTE, SCOREABLE_NOTE, paths), log_cmd, rcParams
s62 = _import("s62", os.path.join("..", STEP62, "main.py"))   # repel_labels

STEP = os.path.basename(os.getcwd())
COHORT, ROOT, S4, COORDS = s6.COHORT, s6.ROOT, s6.S4, s6.COORDS
S6, S62, S7, S72 = (f"{ROOT}/metadata/{s}" for s in (STEP6, STEP62, STEP7, STEP72))
OUT_DIR = f"{ROOT}/metadata/{STEP}"
PYTHON = s6.PYTHON
MATRICES, QS, MIN_N, SCOREABLE_NOTE = s6.MATRICES, s6.QS, s6.MIN_N, s6.SCOREABLE_NOTE
FIXED_KS = [2, 4, 8]
PALETTE = list(s6.PALETTE) + ["#117733", "#CC6677", "#F0E442", "#8C564B"]   # 16 colours: EMj -> PALETTE[j - 1]
GREY = "#dcdcdc"
QCOL = {"Q1": "#deebf7", "Q2": "#9ecae1", "Q3": "#4292c6", "Q4": "#08519c"}
PANEL_STEPS = ["2026-12-15-4-enzyme-profiles", "2026-12-15-5-pathways", STEP6, STEP62, STEP7, STEP72]
FIG_EXT = (".png", ".svg", ".pdf")
THREADS = 4

SBATCH = """#!/bin/bash
#SBATCH --job-name=enz63-figs
#SBATCH --cluster=htc
#SBATCH --partition=htc
#SBATCH --cpus-per-task={threads}
#SBATCH --mem=16000
#SBATCH --time=03:00:00
#SBATCH --mail-user=sba50@pitt.edu
#SBATCH --mail-type=END,FAIL
#SBATCH --output={step_dir}/enz63-figs_%j.out
#SBATCH --error={step_dir}/enz63-figs_%j.err
# written by main.py --write-sbatch on {date}
cd {step_dir} || exit 1
export AGP_COHORT={cohort} MPLBACKEND=Agg OMP_NUM_THREADS=1 TMPDIR="${{SLURM_SCRATCH:-/tmp}}"
{python} main.py
"""


def write_sbatch():
    """Write run.sbatch for this folder and print the submit command; nothing is submitted."""
    with open("run.sbatch", "w") as fh:
        fh.write(SBATCH.format(threads=THREADS, step_dir=os.path.abspath(os.getcwd()), python=PYTHON, cohort=COHORT, date=dt.date.today().isoformat()))
    print("wrote run.sbatch - submit with: sbatch run.sbatch")


def save_figure(fig, path, **kw):
    """figio.save_figure after wrapping over-long titles to the figure width."""
    fit_text_to_figure(fig)
    return _save_figure(fig, path, **kw)


def wrap(ax, text, chars_per_inch=13.0):
    """Wrap a panel title to the width of its axes (approximate: ~13 characters per inch at the 8 pt title size)."""
    w_in = ax.get_position().width * ax.figure.get_size_inches()[0]
    return textwrap.fill(text, max(40, int(w_in * chars_per_inch)))


def short_genus(g):
    """Drop the GTDB numeric suffix for display: Bacteroides_H_857956 -> Bacteroides_H."""
    parts = g.split("_")
    return "_".join(parts[:-1]) if parts[-1].isdigit() else g


def md5(path):
    """md5 hex digest of a file."""
    h = hashlib.md5()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# --- drawing helpers -------------------------------------------------------------------------------------------------------

def frame(ax):
    """Thin full frame, no ticks, t-UMAP axis labels."""
    ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel("t-UMAP 1"); ax.set_ylabel("t-UMAP 2")
    for sp in ax.spines.values():
        sp.set_visible(True); sp.set_linewidth(0.5)


def limits(ax, emb, top_pad=0.10):
    """Axis limits from the 0.1-99.9 % range of the coordinates; returns (x0, x1, y0, y1)."""
    x0, x1 = emb["tumap1"].quantile([0.001, 0.999]); y0, y1 = emb["tumap2"].quantile([0.001, 0.999])
    ax.set_xlim(x0 - 0.05 * (x1 - x0), x1 + 0.05 * (x1 - x0)); ax.set_ylim(y0 - 0.08 * (y1 - y0), y1 + top_pad * (y1 - y0))
    return x0, x1, y0, y1


def tumap_all(ax, emb, lab, comps, title, label_size=6.5):
    """(a): every component in its colour, boxed labels at the medians (repelled, leader lines), legend outside with n; returns n per component."""
    ax.scatter(emb["tumap1"], emb["tumap2"], s=0.8, c=GREY, linewidths=0, rasterized=True)
    ns = {}
    for j, cl in enumerate(comps):
        m = (lab == cl).to_numpy(); ns[cl] = int(m.sum())
        ax.scatter(emb.loc[m, "tumap1"], emb.loc[m, "tumap2"], s=0.9, c=PALETTE[j], linewidths=0, rasterized=True)
    x0, x1, y0, y1 = limits(ax, emb)
    meds, texts, idx = [], [], []
    for j, cl in enumerate(comps):
        m = (lab == cl).to_numpy()
        if m.any():
            meds.append((emb.loc[m, "tumap1"].median(), emb.loc[m, "tumap2"].median())); texts.append(cl); idx.append(j)
    bw = 0.075 * (x1 - x0); bh = 0.065 * (y1 - y0)
    pos = s62.repel_labels(meds, [bw] * len(meds), [bh] * len(meds)) if meds else []
    for (mx, my), (px, py), t, j in zip(meds, pos, texts, idx):
        if abs(px - mx) + abs(py - my) > 1e-9:
            ax.plot([mx, px], [my, py], color=PALETTE[j], lw=0.6)
        ax.text(px, py, t, fontsize=label_size, fontweight="bold", ha="center", va="center",
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec=PALETTE[j], lw=0.6, alpha=0.92))
    frame(ax); ax.set_title(wrap(ax, title), loc="left")
    handles = [Line2D([], [], marker="o", ls="", ms=5, color=PALETTE[j], label=f"{cl}  n = {ns[cl]:,}") for j, cl in enumerate(comps)]
    ax.legend(handles=handles, loc="upper left", bbox_to_anchor=(1.01, 1.0), frameon=False, title="component", fontsize=6.5, title_fontsize=7)
    return ns


def tumap_one(ax, emb, mask, colour, title):
    """(b-i): one component in colour over the rest in grey."""
    ax.scatter(emb["tumap1"], emb["tumap2"], s=0.8, c=GREY, linewidths=0, rasterized=True)
    ax.scatter(emb.loc[mask, "tumap1"], emb.loc[mask, "tumap2"], s=1.4, c=colour, linewidths=0, rasterized=True)
    limits(ax, emb); frame(ax); ax.set_title(wrap(ax, title), loc="left")


def paired_bars(ax, labels, comp, cohort, colour, xlabel, title, log=False, comp_label="component", cohort_label="cohort"):
    """Horizontal paired bars (component in colour, cohort in grey) in the given row order; zero medians are written as '0'."""
    y = np.arange(len(labels)); h = 0.38
    c = np.asarray(comp, float); b = np.asarray(cohort, float)
    pos = np.r_[c, b][np.r_[c, b] > 0]
    if log and len(pos):
        floor = max(pos.min() / 3, 1e-3)
        cc = np.where(c > 0, c, floor); bb = np.where(b > 0, b, floor)
        ax.set_xscale("log")
    else:
        cc, bb = c, b
    left = floor if (log and len(pos)) else 0.0
    ax.barh(y - h / 2, cc - left, left=left, height=h, color=colour, label=comp_label)
    ax.barh(y + h / 2, bb - left, left=left, height=h, color="#9e9e9e", label=cohort_label)
    for yi, v in zip(y, c):
        if v == 0:
            ax.text(ax.get_xlim()[0], yi - h / 2, " 0", fontsize=5.5, va="center", ha="left", color=colour)
    if log and len(pos):
        ax.set_xlim(floor, pos.max() * 1.6)
    else:
        ax.set_xlim(0, (pos.max() if len(pos) else 1.0) * 1.15)
    ax.set_yticks(y); ax.set_yticklabels(labels, fontsize=6); ax.invert_yaxis()
    ax.set_xlabel(xlabel); ax.set_title(wrap(ax, title), loc="left"); ax.legend(fontsize=6, frameon=False, loc="lower right")


def composition(ax, pct, base, n, colour, title):
    """(b-iv): stacked Q1-Q4 bar of the component next to the all-respondent bar; dashed = baseline cumulative shares."""
    xs = [0, 1]; bottoms = [0.0, 0.0]
    for q in QS:
        vals = [pct[q], base[q]]
        ax.bar(xs, vals, bottom=bottoms, color=QCOL[q], width=0.6, edgecolor="white", linewidth=0.5, label=q)
        for xi, v, b0 in zip(xs, vals, bottoms):
            if v >= 6:
                ax.text(xi, b0 + v / 2, f"{v:.0f}%", ha="center", va="center", fontsize=6, color="white" if q in ("Q3", "Q4") else "#333333")
        bottoms = [b0 + v for b0, v in zip(bottoms, vals)]
    cum = 0.0
    for q in QS[:-1]:
        cum += base[q]; ax.axhline(cum, color="k", ls="--", lw=0.7)
    ax.set_xticks(xs); ax.set_xticklabels([f"component\nn = {n:,}", f"all respondents\nn = {base['n']:,}"], fontsize=6.5)
    ax.set_ylim(0, 100); ax.set_ylabel("% of the respondents"); ax.set_title(wrap(ax, title), loc="left")
    ax.spines["bottom"].set_color(colour); ax.spines["bottom"].set_linewidth(2)
    h, l = ax.get_legend_handles_labels()
    ax.legend(h[::-1], l[::-1], title="UPF % energy quartile", fontsize=6, title_fontsize=6.5, frameon=False, loc="upper left", bbox_to_anchor=(1.01, 1.0))


# --- main ---------------------------------------------------------------------------------------------------------------

def main():
    """Draw the maps and cards, write the panels, the figure index, the panel-coverage record, the report and the notes."""
    only = sys.argv[sys.argv.index("--only") + 1] if "--only" in sys.argv else None
    for p in (os.path.join(S4, "sample_enzyme_profiles.csv"), os.path.join(S4, "enzyme_scores.csv"), os.path.join(S62, "k_star_extended.csv"), os.path.join(S6, "k_star.csv"),
              os.path.join(S7, "enrichment_per_cluster.csv"), os.path.join(S72, "enrichment_per_cluster_extended.csv"), COORDS):
        if not os.path.exists(p):
            sys.exit(f"{p} not found - run steps 4, 6, 6.2, 7 and 7.2 first")
    os.makedirs(OUT_DIR, exist_ok=True)
    cmd_log = open(os.path.join(OUT_DIR, "commands.sh"), "a")
    s6.log_cmd(cmd_log, f"# commands run by scp/{STEP}/main.py on {dt.datetime.now():%Y-%m-%d %H:%M} (AGP_COHORT={COHORT}); figure-only step, no statistic computed")
    s6.log_cmd(cmd_log, f"cd scp/{STEP} && MPLBACKEND=Agg {sys.executable} main.py {' '.join(sys.argv[1:])}")
    t0 = time.time()

    # --- inputs ------------------------------------------------------------------------------------------------------------
    prof = pd.read_csv(os.path.join(S4, "sample_enzyme_profiles.csv"), dtype={"sample_name": str}).set_index("sample_name")
    ecs = pd.read_csv(os.path.join(S4, "ec_summary.csv"), dtype=str)
    ec_sets = {"core": ecs.loc[ecs["tier"] == "core", "ec"].tolist(), "lps": ecs.loc[ecs["tier"] == "lps", "ec"].tolist()}
    ec_sets["broad"] = ec_sets["core"] + ecs.loc[ecs["tier"] == "host_glycan", "ec"].tolist()
    ec_name = dict(zip(ecs["ec"], ecs["name"])); ec_gene = dict(zip(ecs["ec"], ecs["gene"].fillna("")))
    scores = pd.read_csv(os.path.join(S4, "enzyme_scores.csv"), dtype={"sample_name": str, "ffq_protocol": str, "upf_quartile": str, "collection_year": str}, keep_default_na=False, na_values=[""])
    for c in ("ffq_protocol", "upf_quartile", "collection_year"):
        scores[c] = scores[c].fillna("")
    co = pd.read_csv(COORDS, dtype={"sample_name": str})[["sample_name", "tumap1", "tumap2"]]
    df = scores.merge(co, on="sample_name", how="left")
    df["respondent"] = df["upf_quartile"].isin(QS) & (df["collection_year"] != "")
    kstar6 = pd.read_csv(os.path.join(S6, "k_star.csv")); kstar62 = pd.read_csv(os.path.join(S62, "k_star_extended.csv"))
    enrich = pd.concat([pd.read_csv(os.path.join(S7, "enrichment_per_cluster.csv")), pd.read_csv(os.path.join(S72, "enrichment_per_cluster_extended.csv"))], ignore_index=True)
    trend = pd.concat([pd.read_csv(os.path.join(S7, "trend_per_cluster.csv")), pd.read_csv(os.path.join(S72, "trend_per_cluster_extended.csv"))], ignore_index=True)
    enrich = enrich[enrich["contrast"] == "upf_energy"].set_index(["clustering", "cluster"]); trend = trend[trend["contrast"] == "upf_energy"].set_index(["clustering", "cluster"])
    tested = sorted({c for c, _ in enrich.index}, key=lambda s: (s.split("_K")[0], int(s.split("_K")[1])))
    share, cohort_share, cohort_med = {}, {}, {}
    for m in MATRICES:
        gm = pd.read_csv(os.path.join(S4, f"genus_contribution_matrix_{MATRICES[m][2]}.tsv.gz"), sep="\t", index_col=0)
        tot = gm.sum(axis=0); share[m] = gm.div(tot.where(tot > 0), axis=1)   # genus share of the set's copies per sample
        cohort_share[m] = share[m].mean(axis=1)
        cohort_med[m] = prof[[f"ppm_{e}" for e in ec_sets[m]]].median()
    assigns = {m: pd.read_csv(os.path.join(S62, f"assignments_enzyme_all_K_extended{'' if m == 'core' else '_' + m}.csv"), dtype={"sample_name": str}, keep_default_na=False) for m in MATRICES}
    # K list per matrix: fixed + step-6 K* + step-6.2 K*, with the reason each K is drawn
    k_sets = {}
    for m in MATRICES:
        tags = {k: [] for k in FIXED_KS}
        for r in kstar6[kstar6["matrix"] == m].itertuples():
            tags.setdefault(int(r.K_star), []).append(f"step-6 K* {r.criterion.replace('_', ' ')}")
        for r in kstar62[kstar62["matrix"] == m].itertuples():
            tags.setdefault(int(r.K_star), []).append(f"step-6.2 K* {r.criterion.replace('_', ' ')}")
        k_sets[m] = {k: (tags[k] or ["fixed K"]) for k in sorted(tags)}
    base_sample = {q: 100 * float((df.loc[df["respondent"], "upf_quartile"] == q).mean()) for q in QS}; base_sample["n"] = int(df["respondent"].sum())
    s6.log_cmd(cmd_log, f"# {len(prof):,} samples with profiles; {base_sample['n']:,} UPF respondents (within-protocol quartile + collection year); "
                        f"UPF % energy tests exist (steps 7 / 7.2) for: {', '.join(tested)}")
    s6.log_cmd(cmd_log, "# K per matrix: " + "; ".join(f"{m} {sorted(k_sets[m])}" for m in MATRICES))

    index_rows = []
    n_maps = n_cards = 0
    for m in MATRICES:
        label = MATRICES[m][0]; set_label = MATRICES[m][2].replace("_", " ")
        kcols = [f"K{k}" for k in k_sets[m]] + [f"posterior_max_K{k}" for k in k_sets[m]]
        emb_all = df.merge(assigns[m][["sample_name"] + kcols], on="sample_name", how="left")
        for kc in kcols:
            emb_all[kc] = emb_all[kc].fillna("") if kc.startswith("K") else pd.to_numeric(emb_all[kc], errors="coerce")
        emb = emb_all[emb_all["tumap1"].notna()].reset_index(drop=True)
        ec_labels = [f"{e} {ec_gene[e] + ' ' if ec_gene[e] else ''}{ec_name[e]}" for e in ec_sets[m]]
        for k, tags in k_sets[m].items():
            key = f"{m}_K{k}"
            if only and key != only:
                continue
            col = f"K{k}"; lab = emb[col].astype(str); full_lab = emb_all[col].astype(str); post = emb_all[f"posterior_max_K{k}"]
            comps = [f"EM{j}" for j in range(1, k + 1)]; tag = ", ".join(tags); n_assigned = int((full_lab != "").sum())
            # (a) map
            fig, ax = panel_figure((7.4, 5.4))
            tumap_all(ax, emb, lab, comps, f"{label}: DMM K = {k} ({tag}); {int((lab != '').sum()):,} assigned samples of {len(emb):,} on the step-26 t-UMAP")
            ax.text(0, -0.06, textwrap.fill(f"Scoreable ECs only. {SCOREABLE_NOTE} Labels at the component medians, pushed apart where they overlap (leader line to the median).", 150),
                    transform=ax.transAxes, fontsize=5.5, ha="left", va="top")
            save_figure(fig, os.path.join(OUT_DIR, f"tumap_{m}_K{k}")); plt.close(fig); n_maps += 1
            index_rows.append({"figure": f"tumap_{m}_K{k}", "kind": "map", "matrix": m, "K": k, "criteria": tag, "component": "", "n": n_assigned, "median_posterior": np.nan, "upf_test_source": "",
                               "n_respondents": np.nan, "top_genus": "", "top_genus_share_pct": np.nan})
            # (b) cards
            resp = emb_all[emb_all["respondent"]]
            if key in tested:
                tr_k = trend.loc[key]; base = {q: 100 * float(tr_k[f"n_{q}"].sum()) / float(tr_k["n"].sum()) for q in QS}; base["n"] = int(tr_k["n"].sum())
                if base["n"] != base_sample["n"]:
                    s6.log_cmd(cmd_log, f"# {key}: respondents in the step-7 / 7.2 table {base['n']:,} vs sample-level {base_sample['n']:,} (table used)")
            else:
                base = base_sample
            for j, cl in enumerate(comps):
                colour = PALETTE[j]
                m_all = (full_lab == cl).to_numpy(); n_c = int(m_all.sum()); med_post = float(post[m_all].median()) if n_c else np.nan
                sn = emb_all.loc[m_all, "sample_name"]
                comp_med = prof.loc[prof.index.intersection(sn), [f"ppm_{e}" for e in ec_sets[m]]].median()
                top = share[m][share[m].columns.intersection(sn)].mean(axis=1).sort_values(ascending=False).head(10)
                if key in tested and (key, cl) in enrich.index:
                    e = enrich.loc[(key, cl)]; t = trend.loc[(key, cl)]
                    pct = {q: float(t[f"pct_{q}"]) for q in QS}; n_r = int(t["n"])
                    stats = (f"step {'7' if k <= 8 else '7.2'}: Q4 vs Q1 OR {e['odds_ratio']:.2f} ({e['or_lo']:.2f}-{e['or_hi']:.2f}), q_BH = {e['q_bh']:.2g}, "
                             f"CMH-on-protocol p = {e['cmh_p_ffq_protocol']:.2g}; trend z = {t['trend_z']:+.2f} (q = {t['trend_q_bh']:.2g}){' (* n < 30)' if n_r < MIN_N else ''}")
                    src = "step 7" if k <= 8 else "step 7.2"
                else:
                    rr = resp[resp[col].astype(str) == cl]
                    pct = {q: (100 * float((rr["upf_quartile"] == q).mean()) if len(rr) else 0.0) for q in QS}; n_r = int(len(rr))
                    stats = "not tested in step 7 / 7.2 (this K is not a K*): composition from the sample labels, no test"
                    src = "sample labels (untested)"
                vals = np.r_[comp_med.values, cohort_med[m].values]; pos = vals[vals > 0]
                log_ec = bool(len(pos) and pos.max() / pos.min() > 50)
                gen_labels = [short_genus(g) for g in top.index]; gen_cohort = 100 * cohort_share[m].reindex(top.index).fillna(0).values
                sup = (f"Enzyme microbiotype {cl} of {label}, DMM K = {k} ({tag}): n = {n_c:,} of {n_assigned:,} assigned samples ({100 * n_c / max(n_assigned, 1):.1f} %), "
                       f"median max posterior {med_post:.2f}. Colour as in tumap_{m}_K{k}. Scoreable ECs only ({SCOREABLE_NOTE})")
                t_map = f"{cl} on the step-26 t-UMAP: n = {int((lab == cl).sum()):,} mapped ({n_c:,} assigned), median posterior {med_post:.2f}"
                t_ec = f"EC profile of {cl}: median ppm per scoreable {set_label} EC, component vs cohort (n = {len(prof):,})"
                t_gen = f"Top 10 genera contributing to the {set_label} copies in {cl} (mean per-sample share) vs cohort"
                t_comp = f"UPF % energy quartiles of {cl}'s respondents (n = {n_r:,}) vs all; dashed = baseline. {stats}"
                xlab_ec = "median ppm of total EC copies" + (" (log axis)" if log_ec else ""); xlab_gen = "% of the set's copies (mean per-sample share)"
                fig, axes = plt.subplots(2, 2, figsize=(11.5, 8.2), constrained_layout=True)
                tumap_one(axes[0, 0], emb, (lab == cl).to_numpy(), colour, t_map)
                paired_bars(axes[0, 1], ec_labels, comp_med.values, cohort_med[m].values, colour, xlab_ec, t_ec, log=log_ec, comp_label=cl)
                paired_bars(axes[1, 0], gen_labels, 100 * top.values, gen_cohort, colour, xlab_gen, t_gen, comp_label=cl)
                composition(axes[1, 1], pct, base, n_r, colour, t_comp)
                fig.suptitle(sup, fontsize=7, x=0.01, ha="left")
                save_figure(fig, os.path.join(OUT_DIR, f"card_{m}_K{k}_{cl}")); plt.close(fig); n_cards += 1
                # the four panels on their own
                fig, ax = panel_figure((4.8, 4.4)); tumap_one(ax, emb, (lab == cl).to_numpy(), colour, f"{label} K = {k}, {t_map}"); save_panel(fig, OUT_DIR, f"card_{m}_K{k}_{cl}", "tumap")
                fig, ax = panel_figure((5.6, max(3.2, 0.22 * len(ec_labels) + 1.4)))
                paired_bars(ax, ec_labels, comp_med.values, cohort_med[m].values, colour, xlab_ec, f"{label} K = {k}: {t_ec}", log=log_ec, comp_label=cl); save_panel(fig, OUT_DIR, f"card_{m}_K{k}_{cl}", "ec_profile")
                fig, ax = panel_figure((5.2, 3.8)); paired_bars(ax, gen_labels, 100 * top.values, gen_cohort, colour, xlab_gen, f"{label} K = {k}: {t_gen}", comp_label=cl); save_panel(fig, OUT_DIR, f"card_{m}_K{k}_{cl}", "genera")
                fig, ax = panel_figure((5.0, 3.8)); composition(ax, pct, base, n_r, colour, f"{label} K = {k}: {t_comp}"); save_panel(fig, OUT_DIR, f"card_{m}_K{k}_{cl}", "upf_quartiles")
                index_rows.append({"figure": f"card_{m}_K{k}_{cl}", "kind": "card", "matrix": m, "K": k, "criteria": tag, "component": cl, "n": n_c, "median_posterior": med_post, "upf_test_source": src,
                                   "n_respondents": n_r, "top_genus": gen_labels[0] if gen_labels else "", "top_genus_share_pct": 100 * float(top.iloc[0]) if len(top) else np.nan})
            s6.log_cmd(cmd_log, f"# {key}: map + {k} cards written ({time.time() - t0:.0f} s)")
    write_panels_readme(OUT_DIR, STEP, note=("Cards: card_<matrix>_K<k>_EM<j> = (i) tumap, (ii) ec_profile, (iii) genera, (iv) upf_quartiles. The maps tumap_<matrix>_K<k> are single-panel "
                                             "figures and have no panel copy. Figure-only step: descriptive medians / shares drawn from the saved sample-level tables, test statistics quoted from steps 7 / 7.2."))
    index = pd.DataFrame(index_rows); index.to_csv(os.path.join(OUT_DIR, "figure_index.csv"), index=False, float_format="%.4g")

    # --- panel coverage of the earlier steps (read-only) ---------------------------------------------------------------------
    cov_rows, md5_rows = [], []
    for st in PANEL_STEPS:
        d = f"{ROOT}/metadata/{st}"; pdir = os.path.join(d, "panels")
        figs = sorted(os.path.basename(f)[:-4] for f in glob.glob(os.path.join(d, "*.png")))
        panels = sorted(os.path.basename(f)[:-4] for f in glob.glob(os.path.join(pdir, "*.png")))
        for f in figs:
            mine = [p for p in panels if p.startswith(f + "__")]
            cov_rows.append({"step": st, "figure": f, "n_panels": len(mine), "panels": ";".join(p.split("__", 1)[1] for p in mine), "readme": os.path.exists(os.path.join(pdir, "README.md"))})
        for f in sorted(glob.glob(os.path.join(d, "*"))):
            if os.path.isfile(f) and not f.endswith(FIG_EXT):
                md5_rows.append({"step": st, "file": os.path.basename(f), "bytes": os.path.getsize(f), "md5": md5(f)})
    cov = pd.DataFrame(cov_rows); cov.to_csv(os.path.join(OUT_DIR, "panel_coverage.csv"), index=False)
    pd.DataFrame(md5_rows).to_csv(os.path.join(OUT_DIR, "nonfigure_md5.csv"), index=False)

    # --- report + notes ------------------------------------------------------------------------------------------------------
    cards = index[index["kind"] == "card"]; maps = index[index["kind"] == "map"]
    untested = sorted({f"{r.matrix}_K{r.K}" for r in cards.itertuples() if r.upf_test_source.startswith("sample")})
    lines = [f"# Step {STEP}: individual figures of the enzyme microbiotypes", "",
             f"Figure-only step run on {dt.datetime.now():%Y-%m-%d %H:%M} (cohort {COHORT}). No statistic is computed or recomputed: component labels and posteriors come from step 6.2 "
             f"(K <= 8 identical to step 6), the UPF tests on the cards are quoted from steps 7 / 7.2, and the medians / shares / quartile percentages are descriptive summaries of the saved "
             f"sample-level tables. {SCOREABLE_NOTE}", "",
             "## What was drawn", "",
             f"- {len(maps)} maps `tumap_<matrix>_K<k>`: all samples on the step-26 t-UMAP coloured by DMM component, boxed labels EM1..EMk at the component medians (push-apart repulsion, "
             f"leader line to the median), legend outside with n per component, footnote 'scoreable ECs only'.",
             f"- {len(cards)} cards `card_<matrix>_K<k>_EM<j>` (2 x 2): (i) t-UMAP highlight with n and median posterior; (ii) EC profile, median ppm per scoreable set EC, component vs cohort "
             f"(paired bars, log axis when the medians span > 50-fold); (iii) the 10 genera contributing most to the set's copies in the component (mean per-sample share) vs cohort; "
             f"(iv) UPF % energy quartile composition of the component's respondents vs all respondents (dashed), with the step-7 / 7.2 Q4-vs-Q1 OR, q_BH, CMH-on-protocol p and trend z in the title.",
             f"- {panel_count(OUT_DIR)} single panels under `panels/` (4 per card; `panels/README.md`). Component colours are shared between map and cards (EMj = PALETTE[j - 1]).",
             "- K per matrix: " + "; ".join(f"{m} " + ", ".join(f"{k} ({' + '.join(t)})" for k, t in k_sets[m].items()) for m in MATRICES) + ".",
             f"- UPF % energy tests exist (steps 7 / 7.2) for {', '.join(tested)}; the cards of {', '.join(untested) or 'no clustering'} show the quartile composition from the sample labels and say 'not tested'.", "",
             "## Figures", "", "| figure | matrix | K | criteria | component | n | median posterior | UPF test source |", "|---|---|---|---|---|---|---|---|"]
    for r in index.itertuples():
        lines.append(f"| {r.figure}.png | {r.matrix} | {r.K} | {r.criteria} | {r.component or '-'} | {r.n:,} | {'-' if pd.isna(r.median_posterior) else f'{r.median_posterior:.2f}'} | {r.upf_test_source or '-'} |")
    lines += ["", "## Panel coverage of steps 4, 5, 6, 6.2, 7, 7.2 (checked, not redrawn)", "",
              "Every combined figure of the earlier steps already has one stand-alone panel per subplot under `metadata/<step>/panels/` (with `README.md`); single-axis figures have none. "
              "This step wrote nothing outside its own folder; `nonfigure_md5.csv` records the md5 of every non-figure output of those steps at run time.", "",
              "| step | combined figures (.png) | with panels | panels | README |", "|---|---|---|---|---|"]
    for st, g in cov.groupby("step", sort=False):
        lines.append(f"| {st} | {len(g)} | {int((g['n_panels'] > 0).sum())} | {int(g['n_panels'].sum())} | {'yes' if g['readme'].all() else 'no'} |")
    single = cov[cov["n_panels"] == 0]
    lines += ["", "Figures without panels (single-axis): " + (", ".join(f"{r.step}/{r.figure}" for r in single.itertuples()) or "none") + ".", "", "## Outputs", ""]
    lines += [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in ["tumap_<matrix>_K<k>.{png,svg,pdf}", "card_<matrix>_K<k>_EM<j>.{png,svg,pdf}", "panels/ (+ README.md)", "figure_index.csv",
                                                                       "panel_coverage.csv", "nonfigure_md5.csv", "report.md", "notes_for_docs.md", "commands.sh"]]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    notes = [f"# Notes for the docs - step {STEP}", "", "## README table row", "",
             f"| 6.3 | individual figures of the enzyme microbiotypes (figure-only) | `scp/{STEP}/main.py` | step-6.2 assignments (K <= 8 = step 6), step-4 profiles and genus matrices, "
             f"step-7 / 7.2 tables, step-26 t-UMAP | `metadata/{STEP}/tumap_<matrix>_K<k>` ({len(maps)} maps), `card_<matrix>_K<k>_EM<j>` ({len(cards)} cards, {panel_count(OUT_DIR)} panels), "
             f"figure_index.csv, panel_coverage.csv |", "", "## METHODS paragraph", "",
             "Enzyme-microbiotype figures. For each matrix and for K = 2, 4, 8 and the K* of steps 6 and 6.2, all samples were drawn on the step-26 t-UMAP coloured by Dirichlet-multinomial "
             "component, and one card per component shows its samples on the map, the median ppm of every scoreable set EC against the cohort, the ten genera contributing most to the set's "
             "copies (mean per-sample share) against the cohort, and the UPF % energy quartile composition of its FFQ respondents against all respondents, annotated with the step-7 / 7.2 "
             "Q4-vs-Q1 odds ratio, BH q, CMH-on-protocol p and Cochran-Armitage trend z. No statistic was recomputed; clusterings not tested in steps 7 / 7.2 are labelled as such.", ""]
    with open(os.path.join(OUT_DIR, "notes_for_docs.md"), "w") as fh:
        fh.write("\n".join(notes))
    s6.log_cmd(cmd_log, f"# finished in {time.time() - t0:.0f} s; {n_maps} maps, {n_cards} cards, {panel_count(OUT_DIR)} panels")
    print(f"{n_maps} maps, {n_cards} cards, {panel_count(OUT_DIR)} panels -> {OUT_DIR}")


if __name__ == "__main__":
    if "--write-sbatch" in sys.argv[1:]:
        write_sbatch()
    else:
        warnings.filterwarnings("ignore")
        main()
