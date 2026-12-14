#!/usr/bin/env python3
"""
PRIMM step 5: harmonised sample metadata - one row per sequenced run (ERR accession) with the identifiers, the
QC columns of steps 2-4 and the clinical fields of the deposited table (`Segata_metadata.csv`, registered in step 1)
recoded to the vocabulary shared with the UPMC projects. Fields the deposit lacks are left empty and listed in the
report; nothing is taken from the publication (Lee et al. 2022). Nothing is excluded; step 6 picks the baseline run.

Shared vocabulary (empty = the source has no such field or the value is a source missing code)
  treatment        anti-PD-1 | anti-PD-1 + anti-CTLA-4 | other          (treatment_detail keeps the finer class)
  setting          adjuvant | advanced                                   (not in the deposit -> empty)
  best_response    CR | PR | SD | PD                                     (not in the deposit -> empty)
  responder        1 | 0 | ''  as the source defines it (Study_Clin_Response); responder_definition says so
  pfs_days/pfs_event, os_days/os_event, age, sex, bmi, abx_3m_prior, ppi_h2ra, time_point, stool_date -> empty (not deposited)

Inputs   ../../metadata/2026-12-10-1-register-inputs/primm_samples.tsv           (step 1)
         ../../metadata/2026-12-10-2-host-rate-qc/sample_host_rate.csv            (step 2)
         ../../metadata/2026-12-10-3-wol2-alignment/sample_alignment.csv          (step 3)
         ../../metadata/2026-12-10-4-greengenes2-genus/sample_gg2_assignment.csv  (step 4)
Outputs  ../../metadata/<step>/harmonised_metadata.tsv   one row per run (public ENA data)
         ../../metadata/<step>/{variable_codebook.md, variable_codebook.csv, report.md, commands.sh}
Run      cd PRIMM-analysis/scp/2026-12-13-5-harmonised-metadata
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
    sys.exit(f"../lib/codebook/main.py not found - create the symlink scp/lib -> ../../lib and run from scp/{STEP}")

STEP1 = "../../metadata/2026-12-10-1-register-inputs"
STEP2 = "../../metadata/2026-12-10-2-host-rate-qc"
STEP3 = "../../metadata/2026-12-10-3-wol2-alignment"
STEP4 = "../../metadata/2026-12-10-4-greengenes2-genus"
OUT_DIR = f"../../metadata/{STEP}"
MISSING = {"", "NA", "N_A", "N/A", "NAN", "NULL", "PENDING", "NONE"}

TREATMENT = {"PD1_only": ("anti-PD-1", "anti-PD-1 monotherapy"),
             "PD1+CTLA4": ("anti-PD-1 + anti-CTLA-4", "anti-PD-1 + anti-CTLA-4"),
             "CTLA4_only": ("other", "anti-CTLA-4 monotherapy")}
# harmonised fields the deposit has no column for
NOT_DEPOSITED = ["patient_id", "time_point", "stool_date", "rx_start_date", "days_from_rx_start", "setting", "best_response",
                 "pfs_days", "pfs_event", "os_days", "os_event", "age", "sex", "bmi", "abx_3m_prior", "ppi_h2ra",
                 "has_ffq", "ffq_pct_nova4", "seq_batch"]


def clean(s):
    """Strip a string Series and blank out values whose upper-cased form is a source missing code (MISSING); returns the cleaned Series."""
    return s.astype(str).str.strip().map(lambda v: "" if v.upper() in MISSING else v)


def main():
    """Build harmonised_metadata.tsv (one row per ERR run) from the step-1 sample table and the step-2/3/4 QC tables, then write
    variable_codebook.md/.csv, report.md and commands.sh under OUT_DIR. Exits if a required input is missing."""
    os.makedirs(OUT_DIR, exist_ok=True)
    for p in [f"{STEP1}/primm_samples.tsv", f"{STEP2}/sample_host_rate.csv", f"{STEP3}/sample_alignment.csv", f"{STEP4}/sample_gg2_assignment.csv"]:
        if not os.path.exists(p):
            sys.exit(f"{p} not found")
    s1 = pd.read_csv(f"{STEP1}/primm_samples.tsv", sep="\t", dtype=str, na_filter=False)
    host = pd.read_csv(f"{STEP2}/sample_host_rate.csv", dtype=str, na_filter=False).rename(columns={"sample": "sample_id", "flagged": "host_flagged"})
    aln = pd.read_csv(f"{STEP3}/sample_alignment.csv", dtype=str, na_filter=False).rename(columns={"sample": "sample_id"})
    gg2 = pd.read_csv(f"{STEP4}/sample_gg2_assignment.csv", dtype=str, na_filter=False).rename(columns={"sample": "sample_id"})

    h = pd.DataFrame({"sample_id": s1["sample"], "ena_experiment": s1["erx"], "ena_run": s1["err"]})
    h["patient_id"] = ""                      # the deposit has no patient identifier
    h["patient_id_note"] = "no patient identifier in the deposit; step 6 treats each run as one patient (assumption)"
    h["study"] = "PRIMM"
    h["cohort"] = s1["Cohort"].map(lambda v: v if v.startswith("PRIMM") else f"PRIMM-{v}")
    h["source_cohort_label"] = s1["Cohort"]
    h["country"] = s1["Country"]
    h["setting"] = ""
    h["time_point"] = ""
    h["stool_date"] = ""
    h["rx_start_date"] = ""
    h["days_from_rx_start"] = ""
    h["pre_treatment"] = ""
    h["seq_batch"] = ""
    # QC from steps 2-4
    h = h.merge(host[["sample_id", "read_pairs", "host_rate_pct", "host_flagged"]], on="sample_id", how="left")
    h = h.merge(aln[["sample_id", "bowtie2_pct_aligned", "reads_assigned_woltka", "ogus_detected"]], on="sample_id", how="left")
    h = h.merge(gg2[["sample_id", "reads_ogu", "pct_gg2_assigned"]], on="sample_id", how="left")
    h["host_flagged"] = h["host_flagged"].map({"True": "1", "False": "0"}).fillna("")
    qc_missing = {c: int(h[c].isna().sum()) for c in ["read_pairs", "bowtie2_pct_aligned", "pct_gg2_assigned"]}
    # clinical
    tt = s1["ICI_treatment_type"].map(lambda v: TREATMENT.get(v, ("other", "unmapped source label")))
    h["treatment"] = tt.map(lambda t: t[0])
    h["treatment_detail"] = tt.map(lambda t: t[1])
    h["treatment_source_label"] = s1["ICI_treatment_drug"]
    h["ctla4_use"] = s1["CTLA4_use"].map({"Ipilimubab_used": "1", "No_Ipilimubab": "0"}).fillna("")
    h["best_response"] = ""
    h["responder"] = clean(s1["Study_Clin_Response"]).map({"Responder": "1", "Non_Responder": "0"}).fillna("")
    h["responder_definition"] = "Study_Clin_Response (deposit)"
    h["responder_pfs360"] = clean(s1["PFS_Response_at_360"]).map({"Responder": "1", "Non_Responder": "0"}).fillna("")
    h["pfs_days"] = clean(s1["PFS_days"])
    h["pfs_event"] = clean(s1["Progression_Event"])
    h["os_days"] = ""
    h["os_event"] = ""
    h["age"] = ""
    h["sex"] = ""
    h["bmi"] = ""
    h["abx_3m_prior"] = ""
    h["ppi_h2ra"] = clean(s1["H2RA_PPI_Use"]).map({"Yes": "1", "No": "0"}).fillna("")
    h["has_ffq"] = "0"
    h["ffq_pct_nova4"] = ""
    h["jams_gb_nonhost"] = s1["GbNAHS"]
    h["jams_pct_assigned"] = s1["PctAss"]
    h = h.fillna("").astype(str).sort_values(["cohort", "sample_id"]).reset_index(drop=True)
    out_path = os.path.join(OUT_DIR, "harmonised_metadata.tsv")
    h.to_csv(out_path, sep="\t", index=False, quoting=csv.QUOTE_NONE, escapechar="\\")

    mapping = [
        ("sample_id / ena_run / ena_experiment", "primm_samples.tsv: sample, err, erx", "as is"),
        ("patient_id", "none", "no patient identifier in the deposit -> empty (patient_id_note)"),
        ("study / cohort / source_cohort_label / country", "constant; Segata_metadata.csv: Cohort, Country", "Cohort as is for PRIMM-UK/PRIMM-NL, 'PRIMM-' + Cohort for the collaborating sites (Leeds, Barcelona)"),
        ("setting, time_point, stool_date, rx_start_date, days_from_rx_start, pre_treatment, seq_batch", "none", "not in the deposit -> empty"),
        ("read_pairs / host_rate_pct / host_flagged", "step 2 sample_host_rate.csv", "as is; flagged True/False -> 1/0"),
        ("bowtie2_pct_aligned / reads_assigned_woltka / ogus_detected", "step 3 sample_alignment.csv", "as is"),
        ("reads_ogu / pct_gg2_assigned", "step 4 sample_gg2_assignment.csv", "as is"),
        ("treatment / treatment_detail", "Segata_metadata.csv: ICI_treatment_type", "PD1_only -> anti-PD-1; PD1+CTLA4 -> anti-PD-1 + anti-CTLA-4; CTLA4_only -> other (anti-CTLA-4 monotherapy)"),
        ("treatment_source_label / ctla4_use", "ICI_treatment_drug, CTLA4_use", "as is; Ipilimubab_used -> 1"),
        ("best_response", "none", "not in the deposit -> empty"),
        ("responder / responder_definition", "Study_Clin_Response", "Responder -> 1, Non_Responder -> 0"),
        ("responder_pfs360", "PFS_Response_at_360", "Responder -> 1, Non_Responder -> 0, N_A -> empty"),
        ("pfs_days / pfs_event", "PFS_days, Progression_Event", "N_A for every row in the deposit -> empty"),
        ("os_days / os_event / age / sex / bmi / abx_3m_prior", "none", "not in the deposit -> empty"),
        ("ppi_h2ra", "H2RA_PPI_Use", "N_A for every row -> empty"),
        ("has_ffq / ffq_pct_nova4", "none", "no dietary data in the deposit -> 0 / empty"),
        ("jams_gb_nonhost / jams_pct_assigned", "GbNAHS, PctAss", "the depositors' JAMS run statistics, as is"),
    ]
    tmp_md = os.path.join(OUT_DIR, "_codebook_body.md")
    n_pop, n_empty = write_variable_codebook(h.drop(columns=["patient_id_note"]), tmp_md, os.path.join(OUT_DIR, "variable_codebook.csv"),
                                             title="PRIMM harmonised metadata - codebook")
    body = open(tmp_md).read()
    os.remove(tmp_md)
    with open(os.path.join(OUT_DIR, "variable_codebook.md"), "w") as fh:
        fh.write("# PRIMM harmonised metadata - codebook\n\n## Source column -> harmonised column\n\n| harmonised | source | rule |\n|---|---|---|\n")
        for a, b, c_ in mapping:
            fh.write(f"| {a} | {b} | {c_} |\n")
        fh.write("\n## Per-variable counts\n\n" + body.split("\n", 1)[1])

    def cov(col):
        """Number of rows of the harmonised table `h` with a non-empty value in column `col`."""
        return int((h[col] != "").sum())
    fields = ["cohort", "country", "treatment", "responder", "responder_pfs360", "pfs_days", "pfs_event", "os_days", "age", "sex", "bmi",
              "best_response", "ppi_h2ra", "abx_3m_prior", "ffq_pct_nova4", "time_point", "stool_date", "patient_id", "seq_batch",
              "read_pairs", "host_rate_pct", "bowtie2_pct_aligned", "ogus_detected", "pct_gg2_assigned"]
    empty = [c for c in fields if cov(c) == 0]
    lines = [f"# PRIMM step 5 - harmonised metadata", "",
             f"One row per sequenced run: {len(h):,} runs. The deposited table (`Segata_metadata.csv`, step 1) has no patient identifier, time point, "
             "collection date, survival time, age, sex, BMI or medication fields; those harmonised columns are empty and are NOT filled from the "
             "publication. Nothing excluded.", "",
             f"## Coverage (n runs non-empty, of {len(h)})", "", "| field | n |", "|---|---|"]
    lines += [f"| {c} | {cov(c):,} |" for c in fields]
    lines += ["", f"Empty in the deposit: {', '.join(empty)}.", "", "## Values", "", "| field | values |", "|---|---|"]
    for c in ["cohort", "country", "treatment", "treatment_detail", "treatment_source_label", "ctla4_use", "responder", "responder_pfs360"]:
        vc = h[c].replace("", "(empty)").value_counts()
        lines.append(f"| {c} | " + ", ".join(f"{k} {v}" for k, v in vc.items()) + " |")
    xt = pd.crosstab(h["cohort"], h["treatment"])
    lines += ["", "## Treatment by cohort (runs)", "", "| cohort | " + " | ".join(xt.columns) + " |", "|---|" + "---|" * len(xt.columns)]
    lines += [f"| {i} | " + " | ".join(str(v) for v in r.values) + " |" for i, r in xt.iterrows()]
    xr = pd.crosstab(h["cohort"], h["responder"].replace("", "(empty)"))
    lines += ["", "## Responder (Study_Clin_Response) by cohort (runs)", "", "| cohort | " + " | ".join(xr.columns) + " |", "|---|" + "---|" * len(xr.columns)]
    lines += [f"| {i} | " + " | ".join(str(v) for v in r.values) + " |" for i, r in xr.iterrows()]
    agree = pd.crosstab(h["responder"].replace("", "(empty)"), h["responder_pfs360"].replace("", "(empty)"))
    lines += ["", "## Study_Clin_Response (rows) vs PFS_Response_at_360 (columns)", "", "| responder \\ pfs360 | " + " | ".join(agree.columns) + " |", "|---|" + "---|" * len(agree.columns)]
    lines += [f"| {i} | " + " | ".join(str(v) for v in r.values) + " |" for i, r in agree.iterrows()]
    lines += ["", "## Checks", "", f"- step 2/3/4 QC columns missing for: {qc_missing}",
              f"- unmapped ICI_treatment_type labels: {sorted(h.loc[h['treatment_detail'] == 'unmapped source label', 'treatment_source_label'].unique()) or 'none'}",
              f"- codebook: {n_pop} populated variables, {n_empty} empty", "",
              "## Outputs", f"- {os.path.abspath(out_path)}", f"- {os.path.abspath(OUT_DIR)}/variable_codebook.md, variable_codebook.csv"]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    with open(os.path.join(OUT_DIR, "commands.sh"), "w") as fh:
        fh.write(f"cd {os.getcwd()}\n{sys.executable} main.py\n")
    print(f"runs={len(h)} empty_fields={empty} qc_missing={qc_missing}")


if __name__ == "__main__":
    main()
