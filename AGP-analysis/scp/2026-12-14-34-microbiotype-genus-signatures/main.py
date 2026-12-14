#!/usr/bin/env python3
"""
Step 34: genus signatures of the microbiotypes - a "bugs list" for every DMM component (K = 2, 4, 10) and every
Phenograph cluster, next to the direction of its ultra-processed-food (UPF) shift from step 29.

For every clustering and every component/cluster, each genus of the step-23 feature set is compared inside vs
outside the component on the step-26 ppm matrix (relative abundance in parts per million, same samples and
features as the t-UMAP / Phenograph / DMM work):
  * mean and median relative abundance (% of reads) inside and outside, prevalence (ppm > 0) inside and outside
  * log2 fold change of the geometric mean of (ppm + 1), the JAMS / step-26 arithmetic
  * two-sided Mann-Whitney U on ppm, Benjamini-Hochberg across all genus x component tests of that clustering
A genus "discriminates" a component when q < 0.01 and |log2FC| >= 1 (the step-26 rule). Per component the
bugs list gives the 15 most enriched and 15 most depleted discriminating genera (by log2FC) and the 10 most
abundant genera with their mean share; a one-line composition label is derived from the dominant enriched genera
(rule in `composition_label`); the step-29 UPF % energy result (Q4-vs-Q1 odds ratio, q_BH, CMH-on-protocol p) is
printed beside it, with direction "enriched" / "depleted" when the cluster survives step 29's rule
(q_BH < 0.05 and CMH-protocol p < 0.05), else "neutral".
Cross-check: the final microbiotype grouping of step 25 (the grouping step 26 actually used for its MWU table
when it had more than one level) is recomputed here and compared with mwu_log2fc_by_microbiotype.csv
(Spearman rho and max |difference| of log2FC); the K = 10 components are compared with step 26 only where
step 26 grouped by dmm_component (a branch whose final microbiotype had one level).
Nothing is excluded: every sample with a cluster label is used; "other" (pooled low-prevalence genera) is
carried in the shares but not tested, as in step 26.

Inputs   ../../metadata/2026-12-11-26-mcculloch-ordination/mcculloch/genus_ppm.csv
         ../../metadata/2026-12-11-26-mcculloch-ordination/mcculloch/tumap_coordinates_clusters.csv
         ../../metadata/2026-12-11-26-mcculloch-ordination/mcculloch/mwu_log2fc_by_microbiotype.csv
         ../../metadata/2026-12-11-25-diet-aligned-microbiotypes/resolve/assignments_all_K.csv
         ../../metadata/2026-12-13-29-cluster-upf-enrichment/enrichment_per_cluster.csv
Outputs  ../../metadata/<step>/genus_signatures_long.csv   every clustering x component x genus, all statistics
         ../../metadata/<step>/component_labels.csv        one row per component: n, label, top genera, UPF direction / OR / q
         ../../metadata/<step>/bugs_list_K2.md, bugs_list_K4.md, bugs_list_K10.md, bugs_list_phenograph.md
         ../../metadata/<step>/heatmap_log2fc_<clustering>.{png,svg,pdf}
         ../../metadata/<step>/crosscheck_step26.csv       per grouping: rho, max |diff|, n pairs
         ../../metadata/<step>/{report.md, variable_codebook.md, commands.sh}
Run      cd AGP-analysis/scp/2026-12-14-34-microbiotype-genus-signatures
         MPLBACKEND=Agg /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python main.py
         (branches: cd sensitivity/<name>/scp/<step> && source ../../env.sh && same command)
"""

import os
import re
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm
import numpy as np
import pandas as pd
from scipy.stats import mannwhitneyu, spearmanr
from scipy.cluster.hierarchy import linkage, leaves_list

STEP = os.path.basename(os.getcwd())
MC = "../../metadata/2026-12-11-26-mcculloch-ordination/mcculloch"
PPM = os.path.join(MC, "genus_ppm.csv")
COORDS = os.path.join(MC, "tumap_coordinates_clusters.csv")
MWU26 = os.path.join(MC, "mwu_log2fc_by_microbiotype.csv")
ASSIGN = "../../metadata/2026-12-11-25-diet-aligned-microbiotypes/resolve/assignments_all_K.csv"
STEP29 = "../../metadata/2026-12-13-29-cluster-upf-enrichment/enrichment_per_cluster.csv"
OUT = f"../../metadata/{STEP}"
CLUSTERINGS = [("dmm_K2", "K2"), ("dmm_K4", "K4"), ("dmm_K10", "K10"), ("phenograph", "phenograph")]
Q_SIG, LFC_SIG = 0.01, 1.0        # step-26 discriminating-genus rule
N_TOP, N_ABUND = 15, 10
UPF_CONTRAST = "upf_energy"
COHORT = os.environ.get("AGP_COHORT", "primary")


def short_genus(feature):
    """'...;f__Lachnospiraceae;g__Blautia_A_141781' -> 'Blautia_A'; an empty genus -> 'Lachnospiraceae (unclassified genus)'."""
    parts = dict(p.split("__", 1) for p in feature.split(";") if "__" in p)
    g = re.sub(r"_\d+$", "", parts.get("g", ""))
    if g:
        return g
    f = re.sub(r"_\d+$", "", parts.get("f", "")) or re.sub(r"_\d+$", "", parts.get("o", ""))
    return f"{f} (unclassified genus)"


def short_names(features):
    """Short genus name per feature; when two GG2 genera differ only by their numeric suffix (e.g. Blautia_A_141781 /
    Blautia_A_141780) the suffix is kept for both so the names stay unique."""
    base = {f: short_genus(f) for f in features}
    counts = pd.Series(list(base.values())).value_counts()
    out = {}
    for f, s in base.items():
        if counts[s] > 1:
            g = dict(p.split("__", 1) for p in f.split(";") if "__" in p).get("g", "")
            out[f] = g if g else s
        else:
            out[f] = s
    return out


def rank(feature, level):
    """Name at taxonomic `level` (the rank prefix: 'p', 'c', 'o', 'f', 'g', ...) of the GG2 lineage string `feature`, with the numeric GG2 suffix (_<digits>)
    stripped; '' when the level is absent.
    """
    parts = dict(p.split("__", 1) for p in feature.split(";") if "__" in p)
    return re.sub(r"_\d+$", "", parts.get(level, ""))


def bh(p):
    """Benjamini-Hochberg adjusted q-values for an array-like of p-values, returned in the input order and capped at 1."""
    p = np.asarray(p, dtype=float)
    n = len(p)
    order = np.argsort(p)
    q = np.empty(n)
    q[order] = np.minimum.accumulate((p[order] * n / np.arange(1, n + 1))[::-1])[::-1]
    return np.minimum(q, 1.0)


def signatures(ppm, feat, labels, clustering):
    """Per component: in-vs-out statistics for every genus. ppm: samples x features (ndarray), labels: Series aligned."""
    rows = []
    X = ppm
    lab = labels.values
    names = short_names(feat)
    for comp in sorted(pd.unique(lab), key=lambda s: (len(s), s)):
        g1 = lab == comp
        a, b = X[g1], X[~g1]
        gm1 = np.exp(np.log(a + 1).mean(axis=0)); gm2 = np.exp(np.log(b + 1).mean(axis=0))
        res = mannwhitneyu(a, b, alternative="two-sided", axis=0)
        rows.append(pd.DataFrame({
            "clustering": clustering, "component": comp, "n_in": int(g1.sum()), "n_out": int((~g1).sum()),
            "feature": feat, "genus": [names[f] for f in feat],
            "family": [rank(f, "f") for f in feat], "order": [rank(f, "o") for f in feat],
            "mean_pct_in": a.mean(axis=0) / 1e4, "mean_pct_out": b.mean(axis=0) / 1e4,
            "median_pct_in": np.median(a, axis=0) / 1e4, "median_pct_out": np.median(b, axis=0) / 1e4,
            "prevalence_in": (a > 0).mean(axis=0), "prevalence_out": (b > 0).mean(axis=0),
            "geom_mean_ppm_in": gm1, "geom_mean_ppm_out": gm2, "log2fc": np.log2(gm1 / gm2),
            "mwu_U": res.statistic, "p_mwu": res.pvalue}))
    df = pd.concat(rows, ignore_index=True)
    df["q_bh"] = bh(df["p_mwu"])            # BH across every genus x component test of this clustering
    df["discriminating"] = (df["q_bh"] < Q_SIG) & (df["log2fc"].abs() >= LFC_SIG)
    return df


def composition_label(sig, abund):
    """One line from the component's dominant and marker genera.
    A-B type         the two most abundant genera (by mean share inside) among the five most abundant that are
                     significantly enriched (q < 0.01, log2FC > 0); if fewer than two, filled with the most abundant
                     genera that are not significantly depleted; '(not distinctive)' when none of the two is enriched.
    ; markers X, Y   the two discriminating enriched genera with the largest log2FC among those present in >= 25 %
                     of the component's samples.
    / X-poor         X = the most abundant-outside genus (mean share outside >= 2 %) depleted with log2FC <= -1, q < 0.01,
                     not already named.
    / <Order>-rich   when >= 50 % of the top-15 enriched discriminating genera (at least 5) belong to one order
                     different from the order of A."""
    top5 = abund.head(5)
    enriched = list(top5[(top5["q_bh"] < Q_SIG) & (top5["log2fc"] > 0)]["genus"].head(2))
    not_depleted = list(abund[~((abund["q_bh"] < Q_SIG) & (abund["log2fc"] <= -LFC_SIG))]["genus"])
    names = enriched + [g for g in not_depleted if g not in enriched][: max(0, 2 - len(enriched))]
    label = "-".join(names) + " type" + ("" if enriched else " (not distinctive)")
    up = sig[sig["discriminating"] & (sig["log2fc"] > 0)].sort_values("log2fc", ascending=False)
    markers = [g for g in up[up["prevalence_in"] >= 0.25]["genus"] if g not in names][:2]
    if markers:
        label += "; markers " + ", ".join(markers)
    poor = sig[(sig["q_bh"] < Q_SIG) & (sig["log2fc"] <= -LFC_SIG) & (sig["mean_pct_out"] >= 2.0) & ~sig["genus"].isin(names)].sort_values("mean_pct_out", ascending=False)
    if len(poor):
        label += f" / {poor['genus'].iloc[0]}-poor"
    up15 = up.head(N_TOP)
    if len(up15) >= 5:
        oc = up15["order"].value_counts()
        if oc.iloc[0] / len(up15) >= 0.5 and oc.index[0] != "" and oc.index[0] != rank(abund["feature"].iloc[0], "o"):
            label += f" / {oc.index[0]}-rich"
    return label


def upf_row(enr, clustering, comp):
    """Step-29 UPF Q4-vs-Q1 result of component `comp` of `clustering` from the enrichment table `enr`, as a dict (upf_direction, upf_or with CI, upf_q_bh,
    upf_cmh_p_protocol, upf_n_contrast); direction is enriched / depleted only when q_BH and CMH-on-protocol p are both < 0.05, else neutral, and 'not tested' with
    NaN values when the row is absent.
    """
    r = enr[(enr["clustering"] == clustering) & (enr["contrast"] == UPF_CONTRAST) & (enr["cluster"] == comp)]
    if len(r) == 0:
        return dict(upf_direction="not tested", upf_or=np.nan, upf_or_lo=np.nan, upf_or_hi=np.nan, upf_q_bh=np.nan, upf_cmh_p_protocol=np.nan, upf_n_contrast=np.nan)
    r = r.iloc[0]
    survives = (r["q_bh"] < 0.05) and (r["cmh_p_ffq_protocol"] < 0.05)
    direction = ("enriched" if r["odds_ratio"] > 1 else "depleted") if survives else "neutral"
    return dict(upf_direction=direction, upf_or=r["odds_ratio"], upf_or_lo=r["or_lo"], upf_or_hi=r["or_hi"], upf_q_bh=r["q_bh"],
                upf_cmh_p_protocol=r["cmh_p_ffq_protocol"], upf_n_contrast=r["n"])


def upf_text(u):
    """One-line bugs-list text of an upf_row() dict `u`: UPF-high / UPF-low / UPF-neutral with OR, CI, q_BH, CMH p and n, or the 'not tested in step 29' note."""
    if u["upf_direction"] == "not tested":
        return "UPF % energy: not tested in step 29"
    arrow = {"enriched": "UPF-high (Q4 enriched)", "depleted": "UPF-low (Q4 depleted)", "neutral": "UPF-neutral"}[u["upf_direction"]]
    return f"{arrow}: OR Q4 vs Q1 {u['upf_or']:.2f} ({u['upf_or_lo']:.2f}-{u['upf_or_hi']:.2f}), q_BH {u['upf_q_bh']:.2g}, CMH-protocol p {u['upf_cmh_p_protocol']:.2g}, n {int(u['upf_n_contrast'])}"


def md_table(df, cols, fmt):
    """Markdown table lines of `df` for the (column, header) pairs in `cols`, formatting each value with fmt[column] when present, else str()."""
    lines = ["| " + " | ".join(c[1] for c in cols) + " |", "|" + "---|" * len(cols)]
    for r in df.itertuples(index=False):
        d = r._asdict()
        lines.append("| " + " | ".join(fmt[c[0]](d[c[0]]) if c[0] in fmt else str(d[c[0]]) for c in cols) + " |")
    return lines


FMT = {"log2fc": lambda v: f"{v:+.2f}", "mean_pct_in": lambda v: f"{v:.2f}", "mean_pct_out": lambda v: f"{v:.2f}",
       "median_pct_in": lambda v: f"{v:.2f}", "median_pct_out": lambda v: f"{v:.2f}",
       "prevalence_in": lambda v: f"{100*v:.0f}%", "prevalence_out": lambda v: f"{100*v:.0f}%", "q_bh": lambda v: f"{v:.1e}"}
COLS_SIG = [("genus", "genus"), ("family", "family"), ("log2fc", "log2FC"), ("mean_pct_in", "mean % in"), ("mean_pct_out", "mean % out"),
            ("prevalence_in", "prev. in"), ("prevalence_out", "prev. out"), ("q_bh", "q_BH")]
COLS_AB = [("genus", "genus"), ("family", "family"), ("mean_pct_in", "mean % in"), ("median_pct_in", "median % in"), ("mean_pct_out", "mean % out"),
           ("prevalence_in", "prev. in"), ("log2fc", "log2FC"), ("q_bh", "q_BH")]


def bugs_list_md(sig_all, labels_df, clustering, tag, n_samples):
    """Write bugs_list_<tag>.md under OUT for one `clustering`: an overview table of its components from `labels_df` and, per component, the top N_TOP enriched and
    depleted discriminating genera and the N_ABUND most abundant genera from `sig_all`; `n_samples` goes into the title.
    """
    sub = sig_all[sig_all["clustering"] == clustering]
    L = labels_df[labels_df["clustering"] == clustering]
    lines = [f"# Bugs list - {clustering} ({COHORT} cohort, n = {n_samples:,} samples)", "",
             f"Per component: in-vs-out Mann-Whitney U on ppm, BH across all {sub['feature'].nunique()} genera x {L.shape[0]} components; "
             f"discriminating = q < {Q_SIG} and |log2FC| >= {LFC_SIG:g} (log2FC of the geometric mean of ppm + 1). "
             "'mean % in/out' = mean relative abundance (% of reads) inside / outside the component; prev. = fraction of samples with the genus. "
             "UPF line: step 29, Q4 vs Q1 of UPF % energy (quartiles within FFQ protocol); direction given only when q_BH < 0.05 and CMH-on-protocol p < 0.05.", "",
             "## Overview", "", "| component | n | % of cohort | composition label | UPF % energy | n enriched / depleted | top 8 enriched, q < 0.01 (log2FC) |", "|---|---|---|---|---|---|---|"]
    for r in L.itertuples(index=False):
        lines.append(f"| {r.component} | {r.n:,} | {r.pct_of_cohort:.1f} | {r.label} | {r.upf_direction} (OR {r.upf_or:.2f}, q {r.upf_q_bh:.2g}) | {r.n_enriched} / {r.n_depleted} | {r.top8_enriched_q01} |"
                     if pd.notna(r.upf_or) else f"| {r.component} | {r.n:,} | {r.pct_of_cohort:.1f} | {r.label} | {r.upf_direction} | {r.n_enriched} / {r.n_depleted} | {r.top8_enriched_q01} |")
    for r in L.itertuples(index=False):
        s = sub[sub["component"] == r.component]
        up = s[s["discriminating"] & (s["log2fc"] > 0)].sort_values("log2fc", ascending=False).head(N_TOP)
        dn = s[s["discriminating"] & (s["log2fc"] < 0)].sort_values("log2fc").head(N_TOP)
        ab = s.sort_values("mean_pct_in", ascending=False).head(N_ABUND)
        lines += ["", f"## {r.component} - {r.label}", "", f"n = {r.n:,} ({r.pct_of_cohort:.1f} % of the cohort). {upf_text(r._asdict())}.", "",
                  f"### Top {N_TOP} enriched genera ({r.n_enriched} discriminating genera enriched in total)", ""]
        lines += md_table(up, COLS_SIG, FMT) if len(up) else ["(none)"]
        lines += ["", f"### Top {N_TOP} depleted genera ({r.n_depleted} discriminating genera depleted in total)", ""]
        lines += md_table(dn, COLS_SIG, FMT) if len(dn) else ["(none)"]
        lines += ["", f"### {N_ABUND} most abundant genera in the component (share of reads; 'other' = pooled low-prevalence genera)", ""]
        lines += md_table(ab, COLS_AB, FMT)
    with open(os.path.join(OUT, f"bugs_list_{tag}.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")


def heatmap(sig_all, labels_df, clustering, tag):
    """Top discriminating genera (top 15 per component by |log2FC|) x components; cell = log2FC; UPF direction in the column header."""
    sub = sig_all[sig_all["clustering"] == clustering]
    L = labels_df[labels_df["clustering"] == clustering]
    comps = list(L["component"])
    sel = sub[sub["discriminating"]].copy()
    sel["abs"] = sel["log2fc"].abs()
    feats = list(pd.unique(sel.sort_values("abs", ascending=False).groupby("component").head(N_TOP)["feature"]))
    if len(feats) < 2:
        return None
    mat = sub.pivot(index="feature", columns="component", values="log2fc").loc[feats, comps]
    qm = sub.pivot(index="feature", columns="component", values="q_bh").loc[feats, comps]
    if len(feats) > 2:
        order = leaves_list(linkage(mat.fillna(0).values, method="average", metric="euclidean"))
        mat, qm = mat.iloc[order], qm.iloc[order]
    gname = dict(zip(sub["feature"], sub["genus"]))
    names = [gname[f] for f in mat.index]
    vmax = min(6, float(np.nanmax(np.abs(mat.values))))
    plt.rcParams.update({"font.size": 8, "axes.titlesize": 8, "axes.labelsize": 8, "xtick.labelsize": 6, "ytick.labelsize": 6, "legend.fontsize": 7, "svg.fonttype": "none"})
    fig_h = 1.6 + 0.13 * len(names)
    fig, ax = plt.subplots(figsize=(max(8.0, 2.4 + 0.72 * len(comps) + 1.2), fig_h))
    im = ax.imshow(mat.values, cmap="RdBu_r", norm=TwoSlopeNorm(vcenter=0, vmin=-vmax, vmax=vmax), aspect="auto", interpolation="nearest")
    ax.set_yticks(range(len(names))); ax.set_yticklabels(names, fontstyle="italic")
    ax.set_xticks(range(len(comps)))
    xt = []
    for r in L.itertuples(index=False):
        arrow = {"enriched": "UPF-high", "depleted": "UPF-low", "neutral": "neutral", "not tested": "not tested"}[r.upf_direction]
        xt.append(f"{r.component}\n{arrow}\n" + (f"OR {r.upf_or:.2f}" if pd.notna(r.upf_or) else "") + f"\nn {r.n:,}")
    ax.set_xticklabels(xt)
    for lab_obj, r in zip(ax.get_xticklabels(), L.itertuples(index=False)):
        if r.upf_direction in ("enriched", "depleted"):
            lab_obj.set_fontweight("bold")
    ax.tick_params(axis="x", length=0); ax.tick_params(axis="y", length=0)
    # mark the cells that are not discriminating for that component with a small grey dot
    ns = (qm.values >= Q_SIG) | (np.abs(mat.values) < LFC_SIG)
    yy, xx = np.where(ns)
    ax.scatter(xx, yy, s=2, c="#777777", marker=".", linewidths=0)
    for s in ax.spines.values():
        s.set_visible(False)
    cb = fig.colorbar(im, ax=ax, fraction=0.04, pad=0.02, shrink=min(1.0, 8 / fig_h))
    cb.set_label("log2FC, geometric mean (ppm + 1)\nin vs out of component", fontsize=7)
    cb.ax.tick_params(labelsize=6)
    ax.set_title(f"Genera separating the {clustering} components ({COHORT} cohort, n = {int(L['n'].sum()):,})", loc="left", fontsize=8)
    ax.set_xlabel(f"grey dot = not discriminating (q >= {Q_SIG} or |log2FC| < {LFC_SIG:g})\n"
                  "UPF line = step 29, Q4 vs Q1 of UPF % energy (bold = survives q < 0.05 and CMH-protocol p < 0.05)", fontsize=6.5)
    fig.tight_layout()
    paths = []
    for ext in ("png", "svg", "pdf"):
        p = os.path.join(OUT, f"heatmap_log2fc_{tag}.{ext}")
        fig.savefig(p, dpi=300 if ext == "png" else None, bbox_inches="tight")
        paths.append(p)
    plt.close(fig)
    return len(names)


def crosscheck(ppm, feat, groupings, mwu26_path):
    """Recompute log2FC for every grouping and compare with step 26's table where the component labels match."""
    m26 = pd.read_csv(mwu26_path)
    levels26 = set(m26["microbiotype"].unique())
    rows = []
    for name, labels in groupings.items():
        mine = signatures(ppm, feat, labels, name)
        if not set(mine["component"]).issubset(levels26):
            rows.append(dict(grouping=name, step26_levels=";".join(sorted(levels26)), n_pairs=0, spearman_rho=np.nan, max_abs_diff_log2fc=np.nan,
                             max_abs_diff_log10p=np.nan, note="step 26 did not group by this variable - no comparison"))
            continue
        mg = mine.merge(m26, left_on=["component", "feature"], right_on=["microbiotype", "feature"], suffixes=("", "_26"))
        rho = spearmanr(mg["log2fc"], mg["log2fc_26"]).correlation
        d = (mg["log2fc"] - mg["log2fc_26"]).abs().max()
        dp = (np.log10(mg["p_mwu"].clip(1e-300)) - np.log10(mg["p_mwu_26"].clip(1e-300))).abs().max()
        rows.append(dict(grouping=name, step26_levels=";".join(sorted(levels26)), n_pairs=len(mg), spearman_rho=rho, max_abs_diff_log2fc=d,
                         max_abs_diff_log10p=dp, note="same grouping as step 26" if name == "final_microbiotype" else "step 26 grouped by dmm_component"))
    return pd.DataFrame(rows)


def main():
    """Compute in-vs-out genus signatures (Mann-Whitney U, log2FC, BH) for DMM K = 2, 4, 10 and Phenograph on the step-26 ppm matrix, label every component, attach
    the step-29 UPF direction, write the bugs lists and heat maps and cross-check against step 26. Writes genus_signatures_long.csv, component_labels.csv,
    bugs_list_*.md, heatmap_log2fc_*, crosscheck_step26.csv, commands.sh, variable_codebook.md and report.md under OUT; exits if an input is missing.
    """
    for p in (PPM, COORDS, MWU26, ASSIGN, STEP29):
        if not os.path.exists(p):
            sys.exit(f"{p} not found - run steps 25, 26 and 29 first")
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "commands.sh"), "w") as fh:
        fh.write(f"# commands run by scp/{STEP}/main.py (AGP_COHORT={COHORT})\ncd {os.path.abspath(os.getcwd())}\nMPLBACKEND=Agg {sys.executable} main.py\n")
    ppm_df = pd.read_csv(PPM, dtype={"sample_name": str}).set_index("sample_name")
    coords = pd.read_csv(COORDS, dtype=str, keep_default_na=False).set_index("sample_name")
    assign = pd.read_csv(ASSIGN, dtype=str).set_index("sample_name")
    enr = pd.read_csv(STEP29)
    samples = ppm_df.index.intersection(coords.index).intersection(assign.index)
    assert len(samples) == len(ppm_df) == len(coords) == len(assign), (len(samples), len(ppm_df), len(coords), len(assign))
    ppm_df = ppm_df.loc[samples]; coords = coords.loc[samples]; assign = assign.loc[samples]
    feat_all = list(ppm_df.columns)
    feat = [f for f in feat_all if f != "other"]
    X = ppm_df[feat].values.astype(float)
    other_share = ppm_df["other"].values / 1e4
    n = len(samples)

    groupings = {"dmm_K2": assign["K2"], "dmm_K4": assign["K4"], "dmm_K10": assign["K10"], "phenograph": coords["phenograph"]}
    # Phenograph clusters ordered by size (PG1 largest already); DMM components by name
    sig_all = pd.concat([signatures(X, feat, lab, name) for name, lab in groupings.items()], ignore_index=True)
    sig_all["cohort"] = COHORT
    sig_all.to_csv(os.path.join(OUT, "genus_signatures_long.csv"), index=False)

    # component labels
    rows = []
    for name, lab in groupings.items():
        for comp in sorted(pd.unique(lab.values), key=lambda s: (len(s), s)):
            s = sig_all[(sig_all["clustering"] == name) & (sig_all["component"] == comp)]
            ab = s.sort_values("mean_pct_in", ascending=False)
            g1 = (lab.values == comp)
            u = upf_row(enr, name, comp)
            top3 = "; ".join(f"{r.genus} {r.mean_pct_in:.1f}%" for r in ab.head(3).itertuples())
            rows.append(dict(cohort=COHORT, clustering=name, component=comp, n=int(g1.sum()), pct_of_cohort=100 * g1.mean(),
                             label=composition_label(s, ab), top3_genera_mean_share=top3, other_mean_pct=100 * other_share[g1].mean(),
                             n_enriched=int((s["discriminating"] & (s["log2fc"] > 0)).sum()), n_depleted=int((s["discriminating"] & (s["log2fc"] < 0)).sum()),
                             top8_enriched="; ".join(s[s["discriminating"] & (s["log2fc"] > 0)].sort_values("log2fc", ascending=False).head(8)["genus"]),
                             top8_depleted="; ".join(s[s["discriminating"] & (s["log2fc"] < 0)].sort_values("log2fc").head(8)["genus"]),
                             top8_enriched_q01="; ".join(f"{r.genus} ({r.log2fc:+.2f})" for r in s[(s["q_bh"] < Q_SIG) & (s["log2fc"] > 0)].sort_values("log2fc", ascending=False).head(8).itertuples()),
                             top8_depleted_q01="; ".join(f"{r.genus} ({r.log2fc:+.2f})" for r in s[(s["q_bh"] < Q_SIG) & (s["log2fc"] < 0)].sort_values("log2fc").head(8).itertuples()), **u))
    labels_df = pd.DataFrame(rows)
    labels_df.to_csv(os.path.join(OUT, "component_labels.csv"), index=False)

    for name, tag in CLUSTERINGS:
        bugs_list_md(sig_all, labels_df, name, tag, n)
    n_rows_heat = {tag: heatmap(sig_all, labels_df, name, tag) for name, tag in CLUSTERINGS}

    # cross-check against step 26
    cc = crosscheck(X, feat, {"final_microbiotype": coords["microbiotype"], "dmm_K10": assign["K10"]}, MWU26)
    cc.to_csv(os.path.join(OUT, "crosscheck_step26.csv"), index=False)
    # step 26's dmm_component is the step-25 component at the selected K* (10 in the primary cohort; a branch may select
    # another K): the step-25 column at that K must reproduce it exactly
    k_star = int(coords["dmm_component"].nunique())
    agree_k10 = float((assign[f"K{k_star}"].values == coords["dmm_component"].values).mean())

    # codebook (variables of the two tables)
    cb = ["# Step 34 variable codebook", "", "## genus_signatures_long.csv (one row per clustering x component x genus)", "",
          "| variable | meaning |", "|---|---|",
          "| cohort | primary / noabx / noabx-all |",
          "| clustering | dmm_K2, dmm_K4, dmm_K10 (step-25 DMM components at that K) or phenograph (step-26 Phenograph, k = 30) |",
          "| component | component / cluster label (MT1.., PG1..) |",
          "| n_in, n_out | samples inside / outside the component |",
          "| feature | full GG2 lineage of the genus (step-23 feature set, prevalence >= 10 %) |",
          "| genus, family, order | short names (numeric GG2 suffixes stripped; an empty genus is given as 'family (unclassified genus)') |",
          "| mean_pct_in, mean_pct_out | mean relative abundance in % of reads inside / outside |",
          "| median_pct_in, median_pct_out | median relative abundance in % inside / outside |",
          "| prevalence_in, prevalence_out | fraction of samples with ppm > 0 inside / outside |",
          "| geom_mean_ppm_in, geom_mean_ppm_out | geometric mean of (ppm + 1) inside / outside |",
          "| log2fc | log2(geom_mean_ppm_in / geom_mean_ppm_out) - the JAMS / step-26 fold change |",
          "| mwu_U, p_mwu | two-sided Mann-Whitney U statistic (inside sample) and p on ppm |",
          f"| q_bh | Benjamini-Hochberg across every genus x component test of the clustering |",
          f"| discriminating | q_bh < {Q_SIG} and abs(log2fc) >= {LFC_SIG:g} |", "",
          "## component_labels.csv (one row per clustering x component)", "", "| variable | meaning |", "|---|---|",
          "| n, pct_of_cohort | component size and share of the cohort |",
          "| label | composition label: 'A-B type' = two most abundant significantly-enriched genera among the five most abundant inside "
          "(filled with the most abundant non-depleted genera; '(not distinctive)' when neither is enriched); '; markers X, Y' = the two discriminating enriched genera with the largest log2FC "
          "present in >= 25 % of the component's samples; '/ X-poor' = most abundant-outside genus (>= 2 % mean share outside) depleted at log2FC <= -1; "
          "'/ Order-rich' = >= 50 % of the top-15 enriched genera from one order different from A's |",
          "| top3_genera_mean_share | three most abundant genera with mean share inside |",
          "| other_mean_pct | mean share of the pooled low-prevalence genera ('other') |",
          "| n_enriched, n_depleted | discriminating genera with log2fc > 0 / < 0 |",
          "| top8_enriched, top8_depleted | discriminating genera (q < 0.01 and abs(log2fc) >= 1) ranked by log2FC |",
          "| top8_enriched_q01, top8_depleted_q01 | genera with q < 0.01 ranked by log2FC without the fold-change threshold (with log2FC), for components where few genera reach abs(log2fc) >= 1 |",
          f"| upf_direction | step 29, contrast {UPF_CONTRAST}: enriched / depleted when q_BH < 0.05 and CMH-on-FFQ-protocol p < 0.05, else neutral |",
          "| upf_or, upf_or_lo, upf_or_hi | step-29 odds ratio Q4 vs Q1 (in cluster vs others) with Woolf 95 % CI |",
          "| upf_q_bh, upf_cmh_p_protocol, upf_n_contrast | step-29 BH q (across the clusters of the clustering), CMH p stratified on FFQ protocol, Q1+Q4 samples in the cluster |"]
    with open(os.path.join(OUT, "variable_codebook.md"), "w") as fh:
        fh.write("\n".join(cb) + "\n")

    # report
    lines = [f"# Step 34 - genus signatures ('bugs list') per microbiotype ({COHORT} cohort)", "",
             f"Samples {n:,}; genera tested {len(feat)} (step-23 feature set; 'other' carried in shares only); ppm matrix of step 26. "
             f"Per clustering: in-vs-out Mann-Whitney U, log2FC of the geometric mean of (ppm + 1), BH across all genus x component tests; "
             f"discriminating = q < {Q_SIG} and |log2FC| >= {LFC_SIG:g}. UPF direction from step 29 ({UPF_CONTRAST}, Q4 vs Q1 within FFQ protocol; "
             "enriched/depleted only when q_BH < 0.05 and CMH-protocol p < 0.05).", ""]
    for name, tag in CLUSTERINGS:
        L = labels_df[labels_df["clustering"] == name]
        nsig = int(sig_all[(sig_all["clustering"] == name)]["discriminating"].sum())
        lines += [f"## {name} ({len(L)} components; {nsig:,} discriminating genus-component pairs; heat map rows {n_rows_heat[tag]})", "",
                  "| component | n | % | label | UPF % energy | OR (95% CI) | q_BH | top 8 enriched | top 8 depleted |", "|---|---|---|---|---|---|---|---|---|"]
        for r in L.itertuples(index=False):
            orr = f"{r.upf_or:.2f} ({r.upf_or_lo:.2f}-{r.upf_or_hi:.2f})" if pd.notna(r.upf_or) else ""
            q = f"{r.upf_q_bh:.2g}" if pd.notna(r.upf_q_bh) else ""
            lines.append(f"| {r.component} | {r.n:,} | {r.pct_of_cohort:.1f} | {r.label} | {r.upf_direction} | {orr} | {q} | {r.top8_enriched} | {r.top8_depleted} |")
        lines += ["", f"Full tables: `bugs_list_{tag}.md`; figure `heatmap_log2fc_{tag}.png`.", ""]
    lines += ["## Cross-check against step 26 (mwu_log2fc_by_microbiotype.csv)", "",
              f"Step 25 selected K* = {k_star} in this cohort; the step-25 K{k_star} assignment equals step-26 dmm_component for {100*agree_k10:.2f} % of samples.", "",
              "| grouping | step-26 levels | n pairs | Spearman rho (log2FC) | max abs diff log2FC | max abs diff log10 p | note |", "|---|---|---|---|---|---|---|"]
    for r in cc.itertuples(index=False):
        lines.append(f"| {r.grouping} | {r.step26_levels} | {r.n_pairs} | {'' if pd.isna(r.spearman_rho) else f'{r.spearman_rho:.6f}'} | "
                     f"{'' if pd.isna(r.max_abs_diff_log2fc) else f'{r.max_abs_diff_log2fc:.2e}'} | {'' if pd.isna(r.max_abs_diff_log10p) else f'{r.max_abs_diff_log10p:.2e}'} | {r.note} |")
    lines += ["", "## Outputs"] + [f"- {os.path.abspath(os.path.join(OUT, f))}" for f in
                                   ["genus_signatures_long.csv", "component_labels.csv", "bugs_list_K2.md", "bugs_list_K4.md", "bugs_list_K10.md", "bugs_list_phenograph.md"]
                                   + [f"heatmap_log2fc_{t}.{e}" for _, t in CLUSTERINGS for e in ("png", "svg", "pdf")]
                                   + ["crosscheck_step26.csv", "variable_codebook.md", "commands.sh", "report.md"]]
    with open(os.path.join(OUT, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"cohort={COHORT} n={n} genera={len(feat)} components=" + ",".join(f"{k}:{labels_df[labels_df.clustering == k].shape[0]}" for k in groupings)
          + f" sig_pairs={int(sig_all['discriminating'].sum())} K*={k_star} kstar_agree={agree_k10:.4f} -> {OUT}/report.md")
    print(cc.to_string())


if __name__ == "__main__":
    main()
