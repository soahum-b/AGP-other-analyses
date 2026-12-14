#!/usr/bin/env python3
"""
MD Anderson step 6: one sample per patient per assay.

Rule. The deposits hold ONE stool per patient: every PRJNA770295 BioSample (= patient) has exactly one 16S run and at most
one WGS run, every 2018 alias has one 16S sample (ERR2162225) and/or one WGS run; there are no stool dates, time points
or repeat runs in either deposit (step 5 verifies: no patient-assay combination with more than one sample - the script
stops if that ever changes). The deposited stool is therefore the baseline sample by construction, separately per assay:
  - 16S: the one 16S sample of the patient (481 patients);
  - WGS: the one WGS run of the patient (192 patients);
  - the 167 PRJNA770295 BioSamples and 24 2018 aliases with both assays appear once per assay (same stool, two assays).
No patient is dropped. Flags for downstream choices (recorded, not applied): `treated` (systemic therapy at the time of the
stool per the BioSample `treatment` attribute; the 145 'not applicable' patients of Spencer 2021 were not on systemic therapy
and have no response), `on_icb` (anti-PD1 or other ICB), `has_response`, `has_pfs`, `sci2018`, `has_both_assays`.
Per the source papers the treated patients' stools were collected before the start of ICB (baseline), but no per-sample date
is deposited, so pre-treatment status is taken from the papers' design, not verified here.

Inputs   ../../metadata/2026-12-13-5-harmonised-metadata/harmonised_metadata.tsv
Outputs  ../../metadata/<step>/baseline_sample.tsv        one row per patient per assay (`assay` column; 16S + WGS)
         ../../metadata/<step>/baseline_sample_16s.tsv    the 16S rows   (linked as MDAnderson-16S-analysis/metadata/<step>/baseline_sample.tsv)
         ../../metadata/<step>/baseline_sample_wgs.tsv    the WGS rows   (linked as MDAnderson-WGS-analysis/metadata/<step>/baseline_sample.tsv)
         ../../metadata/<step>/baseline_sample_ids_16s.txt, baseline_sample_ids_wgs.txt
         ../../metadata/<step>/{report.md, variable_codebook.md, variable_codebook.csv, commands.sh}
Run      cd MDAnderson-analysis/scp/2026-12-13-6-baseline-sample
         /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py
"""

import csv
import os
import sys

import pandas as pd

STEP = os.path.basename(os.getcwd())
sys.path.insert(0, "../lib")
try:
    from codebook.main import write_variable_codebook
except ModuleNotFoundError:
    sys.exit(f"../lib/codebook/main.py not found - run from scp/{STEP} (scp/lib -> ../../lib)")

STEP5 = "../../metadata/2026-12-13-5-harmonised-metadata/harmonised_metadata.tsv"
OUT_DIR = f"../../metadata/{STEP}"
PROJECT_ROOT = os.path.abspath("../../..")      # AGP-other-cohort-comparison
TREES = {"16S": "MDAnderson-16S-analysis", "WGS": "MDAnderson-WGS-analysis"}

KEEP = ["patient_id", "assay", "sample_id", "run_accession", "biosample", "project", "source_cohort", "cohort", "setting", "alias", "alias_numeric",
        "instrument_model", "has_both_assays", "baseline", "treated", "on_icb", "has_response", "has_pfs",
        "reads_input", "reads_deblur", "reads_gg2", "pct_gg2_of_deblur", "below_1250",
        "bowtie2_pct_aligned", "reads_assigned_woltka", "ogus_detected", "reads_ogu", "pct_gg2_assigned",
        "treatment", "treatment_detail", "treatment_source_label", "responder", "responder_definition", "pfs_days", "pfs_event", "pfs_endpoint",
        "age", "sex", "bmi", "bmi_cat", "stage", "adv_substage", "primary_cat", "ppi", "ppi_h2ra", "antibiotics", "abx_3m_prior", "probiotics",
        "statins", "steroids", "metformin", "beta_blocker", "other_hypertensive", "ldh", "tmb", "pdl1", "treatment_naive", "fiber_cat", "has_dsq",
        "dsq_calc", "dsq_dairy", "dsq_fib", "dsq_frt", "dsq_fvlnf", "dsq_ssb", "dsq_sug", "dsq_vlnf", "dsq_whgr", "sci2018"]


def link_tree(assay, src):
    """MDAnderson-<assay>-analysis/metadata/<step>/baseline_sample.tsv -> this step's per-assay table (relative symlink)."""
    d = os.path.join(PROJECT_ROOT, TREES[assay], "metadata", STEP)
    os.makedirs(d, exist_ok=True)
    dst = os.path.join(d, "baseline_sample.tsv")
    if os.path.islink(dst) or os.path.exists(dst):
        os.remove(dst)
    os.symlink(os.path.relpath(os.path.abspath(src), d), dst)
    return dst


def main():
    """Read the step-5 harmonised table, exit if any patient-assay combination has more than one sample, add the baseline / on_icb / has_response /
    has_pfs flags, and write baseline_sample.tsv, the per-assay tables and id lists, the assay-tree links, the codebook, report.md and commands.sh
    under OUT_DIR."""
    if not os.path.exists(STEP5):
        sys.exit(f"{STEP5} not found - run step 5 first")
    os.makedirs(OUT_DIR, exist_ok=True)
    h = pd.read_csv(STEP5, sep="\t", dtype=str, na_filter=False)
    multi = h.groupby(["patient_id", "assay"]).size()
    if (multi > 1).any():
        sys.exit(f"{int((multi > 1).sum())} patient-assay combinations have more than one sample - the one-stool rule no longer holds; add a selection rule")
    h["baseline"] = "1"
    h["on_icb"] = h["treatment_source_label"].isin(["anti-PD1", "other ICB"]).map({True: "1", False: "0"})
    h.loc[h["project"] != "PRJNA770295", "on_icb"] = ""
    h["has_response"] = (h["responder"] != "").map({True: "1", False: "0"})
    h["has_pfs"] = ((h["pfs_days"] != "") & (h["pfs_event"] != "")).map({True: "1", False: "0"})
    out = h[KEEP].sort_values(["assay", "project", "patient_id"]).reset_index(drop=True)
    paths = {"all": os.path.join(OUT_DIR, "baseline_sample.tsv")}
    out.to_csv(paths["all"], sep="\t", index=False, quoting=csv.QUOTE_NONE, escapechar="\\")
    links = {}
    for assay, tag in [("16S", "16s"), ("WGS", "wgs")]:
        sub = out[out["assay"] == assay]
        p = os.path.join(OUT_DIR, f"baseline_sample_{tag}.tsv")
        sub.to_csv(p, sep="\t", index=False, quoting=csv.QUOTE_NONE, escapechar="\\")
        with open(os.path.join(OUT_DIR, f"baseline_sample_ids_{tag}.txt"), "w") as fh:
            fh.write("\n".join(sub["sample_id"]) + "\n")
        links[assay] = link_tree(assay, p)
        paths[assay] = p
    id_cols = ["patient_id", "sample_id", "run_accession", "biosample", "alias", "alias_numeric", "responder_definition"]
    write_variable_codebook(out.drop(columns=id_cols), os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
                            title="MD Anderson baseline sample per patient per assay - codebook", subset=out["assay"].eq("16S"), subset_label="16S")

    def block(frame):
        """Counts for one report row of `frame`: patients, treated, on ICB, with responder, with PFS, with DSQ, with fiber_cat, with both assays
        (dict)."""
        return {"patients": len(frame), "treated": int((frame["treated"] == "1").sum()), "on_icb": int((frame["on_icb"] == "1").sum()),
                "responder": int((frame["has_response"] == "1").sum()), "pfs": int((frame["has_pfs"] == "1").sum()),
                "dsq": int((frame["has_dsq"] == "1").sum()), "fiber_cat": int((frame["fiber_cat"] != "").sum()), "both": int((frame["has_both_assays"] == "1").sum())}
    lines = [f"# MD Anderson step 6 - one sample per patient per assay", "",
             "Rule: the deposits hold one stool per patient and no dates, so the deposited sample is the baseline by construction, taken separately "
             f"for the 16S and the WGS assay (details and flags in the docstring of `scp/{STEP}/main.py`). No patient dropped; "
             f"patient-assay combinations with more than one sample: {int((multi > 1).sum())} (checked).", "",
             "| assay | project | patients | treated | on ICB | with responder | with PFS | with DSQ | with fiber_cat | with both assays |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    for (assay, proj), g in out.groupby(["assay", "project"]):
        b = block(g)
        lines.append(f"| {assay} | {proj} | {b['patients']} | {b['treated']} | {b['on_icb']} | {b['responder']} | {b['pfs']} | {b['dsq']} | {b['fiber_cat']} | {b['both']} |")
    for assay, g in out.groupby("assay"):
        b = block(g)
        lines.append(f"| {assay} | all | {b['patients']} | {b['treated']} | {b['on_icb']} | {b['responder']} | {b['pfs']} | {b['dsq']} | {b['fiber_cat']} | {b['both']} |")
    cal = out[(out["has_both_assays"] == "1") & (out["assay"] == "16S")]
    lines += ["", f"Calibration set (same stool, both assays): {len(cal)} patients = {int((cal['project'] == 'PRJNA770295').sum())} PRJNA770295 BioSamples "
              f"({int((cal['has_response'] == '1').sum())} with responder, {int((cal['has_pfs'] == '1').sum())} with PFS) + "
              f"{int((cal['project'] != 'PRJNA770295').sum())} 2018 alias pairs (no attributes).", "",
              "## Responder by treatment class (PRJNA770295 patients, 16S rows = all 438)", "", "| treatment | responder 1 | responder 0 | empty |", "|---|---|---|---|"]
    p16 = out[(out["assay"] == "16S") & (out["project"] == "PRJNA770295")]
    for t, g in p16.groupby(p16["treatment"].replace("", "(none)")):
        lines.append(f"| {t} | {int((g['responder'] == '1').sum())} | {int((g['responder'] == '0').sum())} | {int((g['responder'] == '').sum())} |")
    lines += ["", "## Note for the lead", "",
              "Response and PFS exist only for the 293 PRJNA770295 patients on systemic therapy (170 anti-PD-1); PFS for 163 of them. The 145 untreated "
              "patients have a stool but no outcome; the 2018 patients have no attributes. For a projection that needs outcomes, filter on `treated = 1` "
              "(or `on_icb = 1`) - a project decision for the README, not applied here.", "",
              "## Outputs", f"- {os.path.abspath(paths['all'])} (assay column)",
              f"- {os.path.abspath(paths['16S'])} <- {links['16S']}", f"- {os.path.abspath(paths['WGS'])} <- {links['WGS']}",
              f"- {os.path.abspath(OUT_DIR)}/baseline_sample_ids_16s.txt, baseline_sample_ids_wgs.txt, variable_codebook.md, variable_codebook.csv"]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    with open(os.path.join(OUT_DIR, "commands.sh"), "w") as fh:
        fh.write(f"cd {os.getcwd()}\n{sys.executable} main.py\n")
    print(f"rows={len(out)} 16S={int((out.assay == '16S').sum())} WGS={int((out.assay == 'WGS').sum())} calibration={len(cal)} links={links}")


if __name__ == "__main__":
    main()
