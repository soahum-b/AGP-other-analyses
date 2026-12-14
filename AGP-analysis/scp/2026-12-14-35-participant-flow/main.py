#!/usr/bin/env python3
"""
Step 35: CONSORT-style participant-flow diagrams.

Every count below was copied by hand from a step's report.md (the `source` field names the file, relative to the
project root) on 2026-12-14; nothing is recomputed here. The script writes the counts as participant_flow.csv (one row per
box or exclusion, with the source report) and draws them with matplotlib (boxes + arrows, exclusion boxes to the side with
the reason and the n removed). If a step is re-run and its counts change, the table in COUNTS must be updated from the new
report - the report.md lists which source files were used.

Diagrams
    participant_flow_agp_primary.png     AGP primary cohort, steps 1 -> 17 with the FFQ-linked / UPF-scored counts at each stage
    participant_flow_agp_branches.png    the two sensitivity branches (noabx, noabx-all) side by side, steps 5 -> 17
    participant_flow_patient_cohorts.png the five melanoma cohorts: sequenced samples -> distinct stools -> one stool per
                                         patient -> responder-labelled -> placed on the AGP reference
    participant_flow_combined.png        the three diagrams in one figure (a, b, c)
    panels/                              each diagram also as a stand-alone panel (figio.save_panel)
Outputs  ../../metadata/<step>/participant_flow.csv, report.md, variable_codebook.md, commands.sh, the figures above (png + svg + pdf)
Run      cd AGP-analysis/scp/2026-12-14-35-participant-flow && MPLBACKEND=Agg <qiime2 env>/bin/python main.py
"""

import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import pandas as pd

sys.path.insert(0, "../lib")
from figio import save_figure, save_panel, write_panels_readme  # noqa: E402

STEP = os.path.basename(os.getcwd())
OUT_DIR = f"../../metadata/{STEP}"
AGP = "AGP-analysis/metadata"
NOABX = "AGP-analysis/sensitivity/noabx/metadata"
NOABXALL = "AGP-analysis/sensitivity/noabx-all/metadata"
OTH = "AGP-other-cohort-comparison"
FS = (8, 7, 6)   # font ladder: box titles / box text / exclusion text
COL_BOX, COL_EXCL, COL_NOTE = "#deebf7", "#fde0dd", "#f0f0f0"

# ---- counts, copied from the reports. One dict per box: stage label, n (samples), participants, excluded, reason, ffq note, source.
COUNTS = {
    "agp_primary": [
        dict(step="1", stage="Registered kits in the Qiita export (study 10317)", n=42464, participants=30811, excluded=None, reason="", ffq="",
             source=f"{AGP}/2026-12-08-1-clean-meta-data/import_report.md"),
        dict(step="2", stage="Sequenced samples", n=36586, participants=None, excluded=5878, reason="no sequencing preparation", ffq="",
             source=f"{AGP}/2026-12-08-2-remove-non-sequenced-samples/report.md"),
        dict(step="3", stage="Human samples with a participant ID", n=31816, participants=24436, excluded=4770,
             reason="not a human sample 4,756 (misc environment 4,717; air 39); no host_subject_id 14", ffq="",
             source=f"{AGP}/2026-12-09-3-human-only-sample/report.md"),
        dict(step="4", stage="Stool samples", n=27205, participants=23772, excluded=4611, reason="other body sites (mouth 2,269; skin, nares, vaginal, other 2,342)", ffq="",
             source=f"{AGP}/2026-12-09-4-human-stool-samples/report.md"),
        dict(step="5", stage="Healthy subset: BMI 18.5-30, no IBD, no diabetes, no antibiotics in the past year", n=12100, participants=10651, excluded=15105,
             reason="BMI outside 18.5-30 or blank 6,696; IBD 2,085; diabetes 541; antibiotics in the past year 5,783 (rules applied in this order)", ffq="",
             source=f"{AGP}/2026-12-09-5-healthy-subset/report.md"),
        dict(step="7", stage=">= 1,250 reads in the Deblur feature table", n=11035, participants=9721, excluded=1065,
             reason="not in the Deblur feature table 957; fewer than 1,250 reads 108", ffq="FFQ linked (step 8.2): 2,935 samples, 2,664 participants (V4 1,730 / V5 711 / mexico-V5 188 / 2019 tables only 306)",
             source=f"{AGP}/2026-12-09-7-min-read-depth/report.md; {AGP}/2026-12-13-8.2-link-vioscreen-all-protocols/report.md"),
        dict(step="9", stage="One sample per participant (FFQ-linked sample preferred, then most reads)", n=9721, participants=9721, excluded=1314,
             reason="repeat samples of the same participant (kept sample has more reads 1,221; kept sample has FFQ 93)", ffq="with FFQ: 2,664",
             source=f"{AGP}/2026-12-09-9-one-sample-per-participant/report.md"),
        dict(step="11", stage="Adults 18-100 years", n=9313, participants=9313, excluded=408, reason="age blank 178; below 18 (incl. 15 negative values) 229; above 100 1",
             ffq="with FFQ: 2,619; UPF scored (step 14.3, Nov2022 intake): 2,497 (V4 1,625 / V5 687 / mexico-V5 185); FFQ without Nov2022 intake 122",
             source=f"{AGP}/2026-12-09-11-adult-participants/report.md; {AGP}/2026-12-13-14.3-nova-reviewed-key/report.md"),
        dict(step="17", stage="Analysis cohort: >= 1,250 reads after bloom removal", n=9127, participants=9127, excluded=186, reason="fewer than 1,250 non-bloom reads (median 92.9% bloom reads)",
             ffq="with FFQ: 2,576; HEI-2010 total 2,576; UPF % energy 2,455 (V4 1,583 / V5 687 / mexico-V5 185); HEI and UPF 2,455 (step 24.3)",
             source=f"{AGP}/2026-12-09-17-min-depth-after-blooms/report.md; {AGP}/2026-12-13-24.3-link-hei-upf-reviewed/report.md"),
    ],
    "noabx": [
        dict(step="4", stage="Stool samples (shared with primary)", n=27205, participants=23772, excluded=None, reason="", ffq="", source=f"{AGP}/2026-12-09-4-human-stool-samples/report.md"),
        dict(step="5", stage="No antibiotics in the past year (BMI / IBD / diabetes rules dropped)", n=17437, participants=15182, excluded=9768, reason="antibiotics in the past year or blank (blank 987)", ffq="",
             source=f"{NOABX}/2026-12-09-5-healthy-subset/report.md"),
        dict(step="7", stage=">= 1,250 reads in the Deblur feature table", n=15828, participants=13769, excluded=1609, reason="not in the Deblur feature table 1,435; fewer than 1,250 reads 174",
             ffq="FFQ linked (8.2): 4,278 samples, 3,679 participants", source=f"{NOABX}/2026-12-09-7-min-read-depth/report.md; {NOABX}/2026-12-13-8.2-link-vioscreen-all-protocols/report.md"),
        dict(step="9", stage="One sample per participant", n=13769, participants=13769, excluded=2059, reason="repeat samples of the same participant (more reads 1,911; kept sample has FFQ 148)", ffq="with FFQ: 3,679",
             source=f"{NOABX}/2026-12-09-9-one-sample-per-participant/report.md"),
        dict(step="11", stage="Adults 18-100 years", n=12520, participants=12520, excluded=1249, reason="age blank 331; below 18 (incl. 22 negative) 916; above 100 2",
             ffq="with FFQ: 3,554; UPF scored (14.3): 3,407 (V4 2,132 / V5 978 / mexico-V5 297); FFQ without Nov2022 intake 147",
             source=f"{NOABX}/2026-12-09-11-adult-participants/report.md; {NOABX}/2026-12-13-14.3-nova-reviewed-key/report.md"),
        dict(step="17", stage="Branch cohort: >= 1,250 reads after bloom removal", n=12238, participants=12238, excluded=282, reason="fewer than 1,250 non-bloom reads",
             ffq="with FFQ: 3,484; UPF % energy 3,340 (V4 2,066 / V5 977 / mexico-V5 297) (24.3)",
             source=f"{NOABX}/2026-12-09-17-min-depth-after-blooms/report.md; {NOABX}/2026-12-13-24.3-link-hei-upf-reviewed/report.md"),
    ],
    "noabx-all": [
        dict(step="4", stage="Stool samples (shared with primary)", n=27205, participants=23772, excluded=None, reason="", ffq="", source=f"{AGP}/2026-12-09-4-human-stool-samples/report.md"),
        dict(step="5", stage="No antibiotics in the past year (BMI / IBD / diabetes rules dropped)", n=17437, participants=15182, excluded=9768, reason="antibiotics in the past year or blank (blank 987)", ffq="",
             source=f"{NOABXALL}/2026-12-09-5-healthy-subset/report.md"),
        dict(step="7", stage=">= 1,250 reads in the Deblur feature table", n=15828, participants=13769, excluded=1609, reason="not in the Deblur feature table 1,435; fewer than 1,250 reads 174",
             ffq="FFQ linked (8.2): 4,278 samples, 3,679 participants", source=f"{NOABXALL}/2026-12-09-7-min-read-depth/report.md; {NOABXALL}/2026-12-13-8.2-link-vioscreen-all-protocols/report.md"),
        dict(step="9", stage="Every sample kept (one-per-participant rule disabled; 851 participants with repeats)", n=15828, participants=13769, excluded=0, reason="rule disabled in this branch", ffq="with FFQ: 4,278 samples",
             source=f"{NOABXALL}/2026-12-09-9-one-sample-per-participant/report.md"),
        dict(step="11", stage="Every age kept (age rule disabled)", n=15828, participants=13769, excluded=0, reason="rule disabled in this branch (would drop 375 blank, 987 < 18, 3 > 100)",
             ffq="with FFQ: 4,278; UPF scored (14.3): 3,644 (V4 2,321 / V5 1,023 / mexico-V5 300); FFQ without Nov2022 intake 634",
             source=f"{NOABXALL}/2026-12-09-11-adult-participants/report.md; {NOABXALL}/2026-12-13-14.3-nova-reviewed-key/report.md"),
        dict(step="17", stage="Branch cohort: >= 1,250 reads after bloom removal", n=15478, participants=13470, excluded=350, reason="fewer than 1,250 non-bloom reads (350 samples of 346 participants)",
             ffq="with FFQ: 4,198; UPF % energy 3,570 (V4 2,248 / V5 1,022 / mexico-V5 300) (24.3)",
             source=f"{NOABXALL}/2026-12-09-17-min-depth-after-blooms/report.md; {NOABXALL}/2026-12-13-24.3-link-hei-upf-reviewed/report.md"),
    ],
}
# patient cohorts: rows = stages, one dict per cohort with n at every stage and the exclusion between stages
PATIENT_STAGES = ["Sequenced samples / runs", "Distinct stools", "One stool per patient (earliest)", "Responder-labelled", "Placed on the AGP reference"]
PATIENT = {
    "UPMC adjuvant": dict(n=[208, 205, 67, 62, 67], patients=67, excl=["3 runs collapsed (re-sequencing of the same stool)", "138 later stools of the same patients", "5 unlabelled (adjudicated label pending / N_A)", "all 67 placed; response tests use the 62 labelled"],
                          label="48 R / 14 NR (PI-adjudicated RFS-24)", strict="strict pre-treatment stool: 3 patients (sensitivity only)",
                          source=f"{OTH}/UPMC-adjuvant-analysis/metadata/2026-12-10-1-register-inputs/report.md; .../2026-12-13-5.2-responder-adjudicated/report.md; .../2026-12-13-6-baseline-sample/report.md; {OTH}/cohort-comparison/metadata/2026-12-14-1-assign-to-agp-reference/report.md; .../2026-12-14-2-response-by-microbiotype/report.md"),
    "UPMC advanced": dict(n=[454, 435, 140, 135, 140], patients=140, excl=["19 runs collapsed (10 stools sequenced more than once)", "295 later stools of the same patients", "5 unlabelled (N_A 3, pending 2)", "all 140 placed; response tests use the 135 labelled"],
                          label="86 R / 49 NR (PI-adjudicated PFS-12)", strict="strict pre-treatment stool: 16 patients (15 labelled; sensitivity only)",
                          source=f"{OTH}/UPMC-advanced-analysis/metadata/2026-12-10-1-register-inputs/report.md; .../2026-12-13-5.2-responder-adjudicated/report.md; .../2026-12-13-6-baseline-sample/report.md; {OTH}/cohort-comparison/metadata/2026-12-14-1-assign-to-agp-reference/report.md; .../2026-12-14-2-response-by-microbiotype/report.md"),
    "PRIMM": dict(n=[161, 161, 161, 161, 161], patients=161, excl=["deposit has no patient ID / dates: one run = one stool", "assumed one patient per run (provisional)", "none unlabelled", "all 161 placed"],
                  label="91 R / 70 NR (Study_Clin_Response)", strict="pre-treatment status not assessable (no dates in the deposit)",
                  source=f"{OTH}/PRIMM-analysis/metadata/2026-12-10-1-register-inputs/report.md; .../2026-12-13-5-harmonised-metadata/report.md; .../2026-12-13-6-baseline-sample/report.md; {OTH}/cohort-comparison/metadata/2026-12-14-1-assign-to-agp-reference/report.md; .../2026-12-14-2-response-by-microbiotype/report.md"),
    "MD Anderson 16S": dict(n=[481, 481, 481, 293, 481], patients=481, excl=["one deposited stool per patient (43 PRJEB22894 + 438 PRJNA770295)", "no dates: deposited stool = baseline by construction", "188 unlabelled (145 untreated PRJNA770295 patients; 43 2018 patients without attributes)", "all 481 placed; response tests use the 293 labelled"],
                            label="193 R / 100 NR (PRJNA770295 attributes)", strict="pre-treatment status not assessable (no dates in the deposit)",
                            source=f"{OTH}/MDAnderson-analysis/metadata/2026-12-13-5-harmonised-metadata/report.md; .../2026-12-13-6-baseline-sample/report.md; {OTH}/cohort-comparison/metadata/2026-12-14-1-assign-to-agp-reference/report.md; .../2026-12-14-2-response-by-microbiotype/report.md"),
    "MD Anderson WGS": dict(n=[192, 192, 192, 167, 192], patients=192, excl=["one deposited stool per patient (25 PRJEB22893 + 167 PRJNA770295)", "no dates: deposited stool = baseline by construction", "25 unlabelled (2018 PRJEB22893 patients without attributes)", "all 192 placed; response tests use the 167 labelled"],
                            label="106 R / 61 NR (PRJNA770295 attributes)", strict="pre-treatment status not assessable (no dates in the deposit)",
                            source=f"{OTH}/MDAnderson-analysis/metadata/2026-12-13-5-harmonised-metadata/report.md; .../2026-12-13-6-baseline-sample/report.md; {OTH}/cohort-comparison/metadata/2026-12-14-1-assign-to-agp-reference/report.md; .../2026-12-14-2-response-by-microbiotype/report.md"),
}


def fmt(n):
    """Format the integer `n` with thousands separators."""
    return f"{n:,}"


def box(ax, x, y, w, h, text, fc, fs, bold_first=False, ls="-"):
    """Draw a rounded box at (x, y) of size w x h on `ax` (face colour `fc`, edge line style `ls`) with `text` centred at font size `fs`; `bold_first` is accepted
    but unused.
    """
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.004,rounding_size=0.01", fc=fc, ec="#333333", lw=0.8, ls=ls))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, wrap=True, linespacing=1.25)


def arrow(ax, x0, y0, x1, y1):
    """Draw a filled-head arrow from (x0, y0) to (x1, y1) on `ax` in data coordinates."""
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=8, lw=0.8, color="#333333", shrinkA=0, shrinkB=0))


def wrap(s, width):
    """Wrap each newline-separated part of `s` to `width` characters with textwrap.fill and rejoin the parts with newlines."""
    import textwrap
    return "\n".join(textwrap.fill(part, width) for part in s.split("\n"))


def draw_linear_flow(ax, rows, title, width_in, height_in, x_main=0.02, w_main=0.54, x_excl=0.60, w_excl=0.39, top=0.95, bottom=0.01, show_ffq=True):
    """Boxes down the left (stage, n samples / participants, FFQ note), exclusion boxes to the right between stages.

    width_in / height_in = the size of the axes in inches: text is wrapped to the box width (0.06 in per character at 7 pt,
    0.05 at 6 pt) and box heights follow the number of lines (0.12 in per line at 7 pt, 0.105 at 6 pt).
    """
    ax.set_position([0, 0, 1, 1]) if ax.get_figure().axes == [ax] else None
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    ax.text(0.0, 0.995, wrap(title, int(width_in / 0.075)), fontsize=FS[0], ha="left", va="top")
    cm = max(30, int(w_main * width_in / 0.06)); ce = max(24, int(w_excl * width_in / 0.052))
    lh, le = 0.125 / height_in, 0.105 / height_in
    n = len(rows)
    texts, heights = [], []
    for r in rows:
        parts = [f"Step {r['step']}: {wrap(r['stage'], cm)}", f"{fmt(r['n'])} samples" + (f" / {fmt(r['participants'])} participants" if r["participants"] else "")]
        if show_ffq and r["ffq"]:
            parts.append(wrap(r["ffq"], cm))
        t = "\n".join(parts); texts.append(t)
        heights.append(lh * (t.count("\n") + 1) + 0.9 * lh)
    gap = (top - bottom - sum(heights)) / max(n - 1, 1)
    y = top
    centres = []
    for i, (r, h, t) in enumerate(zip(rows, heights, texts)):
        y0 = y - h
        box(ax, x_main, y0, w_main, h, t, COL_BOX, FS[1])
        centres.append((y0, y0 + h))
        if i > 0:
            arrow(ax, x_main + w_main / 2, centres[i - 1][0], x_main + w_main / 2, y0 + h)
            if r["excluded"] is not None:
                ymid = (centres[i - 1][0] + y0 + h) / 2
                txt = wrap(f"Excluded {fmt(r['excluded'])}: {r['reason']}" if r["excluded"] else f"No exclusion: {r['reason']}", ce)
                he = le * (txt.count("\n") + 1) + 0.8 * le
                box(ax, x_excl, ymid - he / 2, w_excl, he, txt, COL_EXCL if r["excluded"] else COL_NOTE, FS[2], ls="-" if r["excluded"] else "--")
                arrow(ax, x_main + w_main / 2, ymid, x_excl, ymid)
        y = y0 - gap


def draw_patient_flow(ax, title):
    """Draw the melanoma-cohort flow diagram on `ax` (0-1 data coordinates): one column per cohort in PATIENT, one box per PATIENT_STAGES row with its n (runs /
    stools / patients), the exclusion text beside each arrow and the strict pre-treatment note at the bottom; `title` top-left. When `ax` is the figure's only axes
    it is stretched to the full figure.
    """
    ax.set_position([0, 0, 1, 1]) if ax.get_figure().axes == [ax] else None
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    ax.text(0.0, 0.995, title, fontsize=FS[0], ha="left", va="top")
    cohorts = list(PATIENT)
    ncol = len(cohorts)
    x_left, x_right = 0.16, 0.995
    cw = (x_right - x_left) / ncol
    bw = cw * 0.9
    top, bottom = 0.92, 0.02
    nrow = len(PATIENT_STAGES)
    bh = 0.075
    gap = (top - bottom - nrow * bh) / (nrow - 1)
    for j, st in enumerate(PATIENT_STAGES):
        y0 = top - j * (bh + gap) - bh
        ax.text(x_left - 0.01, y0 + bh / 2, wrap(st, 22), ha="right", va="center", fontsize=FS[1])
    for i, cname in enumerate(cohorts):
        d = PATIENT[cname]
        x0 = x_left + i * cw + (cw - bw) / 2
        ax.text(x0 + bw / 2, top + 0.012, cname, ha="center", va="bottom", fontsize=FS[0])
        for j in range(nrow):
            y0 = top - j * (bh + gap) - bh
            n = d["n"][j]
            unit = "runs" if j == 0 else ("stools" if j == 1 else "patients")
            txt = f"{fmt(n)} {unit}"
            if j == 2:
                txt += f"\n({fmt(d['patients'])} patients)" if d["patients"] != n else ""
            if j == 3:
                txt += "\n" + wrap(d["label"], 24)
            if j == 4:
                txt += "\n" + wrap("DMM posterior + t-UMAP", 24)
            box(ax, x0, y0, bw, bh, txt, COL_BOX, FS[1])
            if j > 0:
                yprev = top - (j - 1) * (bh + gap)
                arrow(ax, x0 + bw / 2, yprev, x0 + bw / 2, y0 + bh)
                e = d["excl"][j - 1]
                ymid = (yprev + y0 + bh) / 2
                ax.text(x0 + bw / 2 + 0.006, ymid, wrap(e, 30), ha="left", va="center", fontsize=FS[2] - 0.5, color="#7f0000" if e[0].isdigit() and not e.startswith("all") else "#555555")
        ax.text(x0 + bw / 2, bottom - 0.005, wrap(d["strict"], 30), ha="center", va="top", fontsize=FS[2] - 0.5, color="#555555", style="italic")


def flow_csv():
    """Return a DataFrame with one row per box of the flow diagrams: the AGP cohorts from COUNTS (diagram 'agp') and the patient cohorts from PATIENT x
    PATIENT_STAGES (diagram 'patients'), with n, exclusion, reason, FFQ note and source report.
    """
    rows = []
    for coh, lst in COUNTS.items():
        for k, r in enumerate(lst):
            rows.append(dict(diagram="agp", cohort=coh, order=k + 1, step=r["step"], stage=r["stage"], n_samples=r["n"], n_participants=r["participants"],
                             excluded=r["excluded"], reason=r["reason"], ffq_note=r["ffq"], source_report=r["source"]))
    for coh, d in PATIENT.items():
        for j, st in enumerate(PATIENT_STAGES):
            rows.append(dict(diagram="patients", cohort=coh, order=j + 1, step="", stage=st, n_samples=d["n"][j], n_participants=d["patients"] if j >= 2 else None,
                             excluded=(d["n"][j - 1] - d["n"][j]) if j > 0 else None, reason=d["excl"][j - 1] if j > 0 else "",
                             ffq_note=(d["label"] if j == 3 else (d["strict"] if j == 4 else "")), source_report=d["source"]))
    return pd.DataFrame(rows)


def main():
    """Build participant_flow.csv from the hard-coded counts, draw the primary, branch, patient-cohort and combined flow figures (+ panels/README) and write
    commands.sh, variable_codebook.md and report.md under OUT_DIR. Nothing is recomputed from data.
    """
    os.makedirs(OUT_DIR, exist_ok=True)
    df = flow_csv()
    df.to_csv(os.path.join(OUT_DIR, "participant_flow.csv"), index=False)
    plt.rcParams.update({"font.size": FS[1]})

    titles = {"agp_primary": "a  AGP primary cohort: 42,464 registered kits -> 9,127 analysis samples (one per adult participant); FFQ / UPF coverage at each stage",
              "noabx": "b  Sensitivity branch noabx: no antibiotics in the past year, one sample per participant, adults",
              "noabx-all": "c  Sensitivity branch noabx-all: no antibiotics in the past year, every sample and every age",
              "patients": "d  Melanoma immunotherapy cohorts: sequenced samples -> one stool per patient -> responder-labelled -> placed on the AGP reference"}
    # primary
    fig, ax = plt.subplots(figsize=(8.5, 11))
    draw_linear_flow(ax, COUNTS["agp_primary"], titles["agp_primary"].replace("a  ", ""), 8.5, 11)
    save_figure(fig, os.path.join(OUT_DIR, "participant_flow_agp_primary"), dpi=200, bbox_inches="tight"); plt.close(fig)
    # branches
    fig, axes = plt.subplots(1, 2, figsize=(16, 8.5))
    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01, wspace=0.08)
    draw_linear_flow(axes[0], COUNTS["noabx"], titles["noabx"].replace("b  ", ""), 7.7, 8.3)
    draw_linear_flow(axes[1], COUNTS["noabx-all"], titles["noabx-all"].replace("c  ", ""), 7.7, 8.3)
    save_figure(fig, os.path.join(OUT_DIR, "participant_flow_agp_branches"), dpi=200, bbox_inches="tight"); plt.close(fig)
    # patient cohorts
    fig, ax = plt.subplots(figsize=(13, 6.5))
    draw_patient_flow(ax, titles["patients"].replace("d  ", ""))
    save_figure(fig, os.path.join(OUT_DIR, "participant_flow_patient_cohorts"), dpi=200, bbox_inches="tight"); plt.close(fig)
    # combined
    fig = plt.figure(figsize=(17, 18.5))
    gs = fig.add_gridspec(2, 3, height_ratios=[11, 7.5], width_ratios=[1, 1, 1])
    ax_a = fig.add_subplot(gs[0, 0]); ax_b = fig.add_subplot(gs[0, 1]); ax_c = fig.add_subplot(gs[0, 2]); ax_d = fig.add_subplot(gs[1, :])
    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01, wspace=0.08, hspace=0.08)
    draw_linear_flow(ax_a, COUNTS["agp_primary"], titles["agp_primary"], 5.4, 10.8)
    draw_linear_flow(ax_b, COUNTS["noabx"], titles["noabx"], 5.4, 10.8)
    draw_linear_flow(ax_c, COUNTS["noabx-all"], titles["noabx-all"], 5.4, 10.8)
    draw_patient_flow(ax_d, titles["patients"])
    save_figure(fig, os.path.join(OUT_DIR, "participant_flow_combined"), dpi=200, bbox_inches="tight"); plt.close(fig)
    # panels
    for key, drawer, size in [("agp_primary", lambda ax: draw_linear_flow(ax, COUNTS["agp_primary"], titles["agp_primary"].replace("a  ", ""), 8.5, 11), (8.5, 11)),
                              ("noabx", lambda ax: draw_linear_flow(ax, COUNTS["noabx"], titles["noabx"].replace("b  ", ""), 8, 8.5), (8, 8.5)),
                              ("noabx-all", lambda ax: draw_linear_flow(ax, COUNTS["noabx-all"], titles["noabx-all"].replace("c  ", ""), 8, 8.5), (8, 8.5)),
                              ("patient_cohorts", lambda ax: draw_patient_flow(ax, titles["patients"].replace("d  ", "")), (13, 6.5))]:
        fig, ax = plt.subplots(figsize=size)
        drawer(ax)
        save_panel(fig, OUT_DIR, "participant_flow_combined", key)
    write_panels_readme(OUT_DIR, STEP)

    with open(os.path.join(OUT_DIR, "commands.sh"), "w") as fh:
        fh.write(f"# step {STEP}: {sys.executable} main.py  (run from scp/{STEP}; counts copied from the reports listed in participant_flow.csv)\n")
    with open(os.path.join(OUT_DIR, "variable_codebook.md"), "w") as fh:
        fh.write("\n".join([f"# Variable codebook - step {STEP}: participant_flow.csv", "", "One row per box of the flow diagrams.", "",
                            "| variable | meaning |", "|---|---|",
                            "| diagram | agp (AGP primary and sensitivity branches) or patients (melanoma cohorts) |",
                            "| cohort | agp_primary / noabx / noabx-all, or the cohort name |",
                            "| order | position of the box from the top (1 = first) |",
                            "| step | AGP-analysis step whose report gives the count (blank for patient cohorts; see source_report) |",
                            "| stage | box label |",
                            "| n_samples | samples (AGP) or runs / stools / patients (patient cohorts, as the stage says) in the box |",
                            "| n_participants | participants in the box when the report gives it |",
                            "| excluded | n removed between the previous box and this one (0 = rule disabled; blank = first box) |",
                            "| reason | reason for the exclusion, as the report states it |",
                            "| ffq_note | FFQ-linked / UPF-scored / HEI counts at this stage (AGP), responder split or strict-baseline note (patients) |",
                            "| source_report | report.md file(s) the numbers were copied from, relative to /ix1/ddavar/AGP/ |"]) + "\n")
    agp = df[df["diagram"] == "agp"]
    pat = df[df["diagram"] == "patients"]
    lines = [f"# Step 35 - participant flow (CONSORT-style)", "",
             "Every number is copied from a step report (participant_flow.csv, column `source_report`); nothing is recomputed. Exclusion boxes give the reason and n removed as the report states them.", "",
             "## AGP primary cohort", "", "| step | stage | samples | participants | excluded | reason | FFQ / UPF note |", "|---|---|---|---|---|---|---|"]
    for r in agp[agp["cohort"] == "agp_primary"].itertuples():
        lines.append(f"| {r.step} | {r.stage} | {fmt(int(r.n_samples))} | {fmt(int(r.n_participants)) if pd.notna(r.n_participants) else ''} | {fmt(int(r.excluded)) if pd.notna(r.excluded) else ''} | {r.reason} | {r.ffq_note} |")
    for coh in ["noabx", "noabx-all"]:
        lines += ["", f"## Sensitivity branch `{coh}`", "", "| step | stage | samples | participants | excluded | reason | FFQ / UPF note |", "|---|---|---|---|---|---|---|"]
        for r in agp[agp["cohort"] == coh].itertuples():
            lines.append(f"| {r.step} | {r.stage} | {fmt(int(r.n_samples))} | {fmt(int(r.n_participants)) if pd.notna(r.n_participants) else ''} | {fmt(int(r.excluded)) if pd.notna(r.excluded) else ''} | {r.reason} | {r.ffq_note} |")
    lines += ["", "## Melanoma immunotherapy cohorts", "", "| cohort | " + " | ".join(PATIENT_STAGES) + " | responder split | pre-treatment note |", "|---|" + "---|" * (len(PATIENT_STAGES) + 2)]
    for coh, d in PATIENT.items():
        lines.append(f"| {coh} | " + " | ".join(fmt(x) for x in d["n"]) + f" | {d['label']} | {d['strict']} |")
    lines += ["", "Between-stage notes (patient cohorts):", ""]
    for coh, d in PATIENT.items():
        lines.append(f"- {coh}: " + "; ".join(f"{PATIENT_STAGES[j]} -> {PATIENT_STAGES[j + 1]}: {e}" for j, e in enumerate(d["excl"])))
    lines += ["", "Placement = cohort-comparison step 1 (`Cohorts placed: UPMC-adjuvant (67 patients), UPMC-advanced (140 patients), PRIMM (161 patients), MDAnderson-16S (481 patients), MDAnderson-WGS (192 patients)`); "
              "the responder-labelled counts and R / NR splits are those of cohort-comparison step 2 (`Labelled patients (one earliest stool each)`), which match the cohort step-5.2 / step-5 / step-6 reports. "
              "USER DECISION 2026-12-13: comparisons use all labelled patients (earliest stool, no pre-treatment restriction); the strict pre-treatment set (UPMC adjuvant 3, UPMC advanced 16) is a sensitivity row only.",
              "", "## Sources", ""] + sorted({s.strip() for r in df.itertuples() for s in str(r.source_report).split(";")}) + \
             ["", "## Figures and tables", ""] + [f"- {os.path.abspath(os.path.join(OUT_DIR, f))}" for f in
              ["participant_flow.csv", "participant_flow_agp_primary.png", "participant_flow_agp_branches.png", "participant_flow_patient_cohorts.png", "participant_flow_combined.png", "panels/README.md", "variable_codebook.md", "commands.sh"]]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"rows={len(df)} agp_boxes={len(agp)} patient_boxes={len(pat)}; report: {os.path.join(OUT_DIR, 'report.md')}")


if __name__ == "__main__":
    main()
