#!/usr/bin/env python3
"""
UPMC step 5: harmonised sample metadata - one row per sequenced sample (FASTQ pair) with the identifiers,
time point, dates, sequencing batch, the QC columns of steps 2-4 and the clinical / dietary fields recoded
to the vocabulary shared with PRIMM-analysis and MDAnderson-analysis. Nothing is excluded here; the baseline
sample per patient is step 6.

Shared vocabulary (empty = the source has no such field or the value is a source missing code)
  treatment        anti-PD-1 | anti-PD-1 + anti-CTLA-4 | other          (treatment_detail keeps the finer class)
  setting          adjuvant | advanced
  best_response    CR | PR | SD | PD                                     (the UPMC master table has no RECIST field -> empty)
  responder        1 | 0 | ''  as the source defines it; responder_definition says which source column
  pfs_days/pfs_event, os_days/os_event  (adjuvant: the PFS columns of the source are recurrence-free survival)
  sex M | F; age years; bmi (not in the source -> empty); abx_3m_prior, ppi_h2ra, irae_any 1 | 0
  ffq_*            dietary questionnaire fields where the patient returned one (advanced cohort only)

Inputs   ../../metadata/2026-12-10-1-register-inputs/upmc_samples.tsv            (step 1: sample -> patient + master columns)
         ../../metadata/raw/2026-12-10-1-register-inputs/metadata_with_UPF_2group_1030.csv  (NOVA-4 group labels)
         ../../metadata/2026-12-10-2-host-rate-qc/sample_host_rate.csv            (step 2)
         ../../metadata/2026-12-10-3-wol2-alignment/sample_alignment.csv          (step 3)
         ../../metadata/2026-12-13-4-greengenes2-genus/sample_gg2_assignment.csv  (step 4)
Outputs  ../../metadata/<step>/harmonised_metadata.tsv   one row per sample (patient-level: cluster only)
         ../../metadata/<step>/{variable_codebook.md, variable_codebook.csv, report.md, commands.sh}
Run      cd UPMC-<cohort>-analysis/scp/2026-12-13-5-harmonised-metadata
         /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py
"""

import csv
import os
import re
import sys

import numpy as np
import pandas as pd

# ---- COHORT block: the only lines that differ between UPMC-adjuvant-analysis and UPMC-advanced-analysis ----
COHORT = "advanced"            # 'adjuvant' | 'advanced'
SETTING = "advanced"           # shared vocabulary: adjuvant | advanced
RESPONDER_SOURCE = "Response_12_months"   # advanced: 12-month response is the cohort's primary definition; adjuvant uses Response_24_months
# ------------------------------------------------------------------------------------------------------------

STEP = os.path.basename(os.getcwd())
sys.path.insert(0, "../lib")
try:
    from codebook.main import write_variable_codebook
except ModuleNotFoundError:
    sys.exit(f"../lib/codebook/main.py not found - create the symlink scp/lib -> ../../lib and run from scp/{STEP}")

STEP1 = "../../metadata/2026-12-10-1-register-inputs"
RAW1 = "../../metadata/raw/2026-12-10-1-register-inputs"
STEP2 = "../../metadata/2026-12-10-2-host-rate-qc"
STEP3 = "../../metadata/2026-12-10-3-wol2-alignment"
STEP4 = "../../metadata/2026-12-13-4-greengenes2-genus"
OUT_DIR = f"../../metadata/{STEP}"
MISSING = {"", "NA", "N_A", "N/A", "NAN", "NULL", "PENDING", "NONE"}
# identifiers and dates are described in the mapping table only - the per-variable count section stays aggregate
ID_COLS = ["sample_id", "patient_id", "mfid", "stool_date", "rx_start_date", "rx_stop_date", "progression_date", "death_date", "last_followup_date"]

# source regimen label (lower-cased, stripped of line prefixes) -> (treatment, treatment_detail)
REGIMEN = {
    "pembrolizumab": ("anti-PD-1", "anti-PD-1 monotherapy"),
    "pembrolizumab (adj)": ("anti-PD-1", "anti-PD-1 monotherapy"),
    "nivolumab": ("anti-PD-1", "anti-PD-1 monotherapy"),
    "nivolumab (adj)": ("anti-PD-1", "anti-PD-1 monotherapy"),
    "nivo": ("anti-PD-1", "anti-PD-1 monotherapy"),
    "dostarlimab (tsr-042)": ("anti-PD-1", "anti-PD-1 monotherapy"),
    "tsr-042 (dostarlimab)": ("anti-PD-1", "anti-PD-1 monotherapy"),
    "ipi/nivo": ("anti-PD-1 + anti-CTLA-4", "anti-PD-1 + anti-CTLA-4"),
    "nivo/ipi": ("anti-PD-1 + anti-CTLA-4", "anti-PD-1 + anti-CTLA-4"),
    "nivo/rela": ("other", "anti-PD-1 + anti-LAG-3"),
    "nivolumab/relatlimab": ("other", "anti-PD-1 + anti-LAG-3"),
    "pembrolizumab/cmp-001": ("other", "anti-PD-1 + investigational agent"),
    "pembrolizumab/v940": ("other", "anti-PD-1 + investigational agent"),
    "nivolumab/cmp-001": ("other", "anti-PD-1 + investigational agent"),
    "nivolumab/brenetafusp": ("other", "anti-PD-1 + investigational agent"),
    "brenetafusp": ("other", "investigational agent without checkpoint inhibitor"),
    "durva/medi5395": ("other", "anti-PD-L1 + investigational agent"),
}
LINE_RE = re.compile(r"^(?P<line>[1-9])l\s+|\s*\((?P<line2>[1-9])l\)$")


def df_to_md(df):
    """Markdown table of a (cross-tab) DataFrame without the tabulate dependency."""
    cols = [str(c) for c in df.columns]
    out = ["| " + " | ".join([str(df.index.name or "")] + cols) + " |", "|" + "---|" * (len(cols) + 1)]
    for idx, row in df.iterrows():
        out.append("| " + " | ".join([str(idx)] + [str(v) for v in row.values]) + " |")
    return "\n".join(out)


def is_missing(v):
    """True when `v`, stripped and upper-cased, is one of the source missing codes (MISSING)."""
    return str(v).strip().upper() in MISSING


def clean(s):
    """Text series with the source missing codes turned into ''."""
    return s.astype(str).str.strip().map(lambda v: "" if is_missing(v) else v)


def to_date(s):
    """Parse a m/d/yy string Series (cleaned of missing codes) to datetimes; unparsable values become NaT."""
    return pd.to_datetime(clean(s), format="%m/%d/%y", errors="coerce")


def yes_no(s):
    """Recode a Yes/No (also 1/0, True/False) string Series to '1' / '0'; anything else becomes ''."""
    m = {"YES": "1", "NO": "0", "1": "1", "0": "0", "TRUE": "1", "FALSE": "0"}
    return clean(s).str.upper().map(lambda v: m.get(v, ""))


def regimen(label):
    """Map a master-table Rx_primary label to (treatment, treatment_detail, treatment_line): the line prefix is parsed with LINE_RE, the class looked
    up in REGIMEN ('other', 'unmapped source label' when absent); a missing code gives ('', '', '')."""
    raw = str(label).strip()
    if is_missing(raw):
        return "", "", ""
    low = raw.lower()
    line = ""
    m = LINE_RE.search(low)
    if m:
        line = m["line"] or m["line2"]
        low = LINE_RE.sub("", low).strip()
    if low in REGIMEN:
        t, d = REGIMEN[low]
    else:
        t, d = "other", "unmapped source label"
    return t, d, line


def main():
    """Build harmonised_metadata.tsv (one row per FASTQ pair) from the step-1 sample table, the raw FFQ table and the step-2/3/4 QC tables, then write
    variable_codebook.md/.csv, report.md and commands.sh under OUT_DIR. Exits if a required input is missing."""
    os.makedirs(OUT_DIR, exist_ok=True)
    for p in [f"{STEP1}/upmc_samples.tsv", f"{RAW1}/metadata_with_UPF_2group_1030.csv", f"{STEP2}/sample_host_rate.csv",
              f"{STEP3}/sample_alignment.csv", f"{STEP4}/sample_gg2_assignment.csv"]:
        if not os.path.exists(p):
            sys.exit(f"{p} not found")
    s1 = pd.read_csv(f"{STEP1}/upmc_samples.tsv", sep="\t", dtype=str, na_filter=False)
    ffq_raw = pd.read_csv(f"{RAW1}/metadata_with_UPF_2group_1030.csv", dtype=str, na_filter=False, encoding="utf-8-sig")
    host = pd.read_csv(f"{STEP2}/sample_host_rate.csv", dtype=str, na_filter=False)
    aln = pd.read_csv(f"{STEP3}/sample_alignment.csv", dtype=str, na_filter=False)
    gg2 = pd.read_csv(f"{STEP4}/sample_gg2_assignment.csv", dtype=str, na_filter=False)

    h = pd.DataFrame({"sample_id": s1["sample"], "patient_id": s1["studyidcode"], "mfid": s1["mfid"]})
    h["study"] = "UPMC"
    h["cohort"] = f"UPMC-{COHORT}"
    h["source_cohort_label"] = s1["Pitts_cohort"]
    h["setting"] = SETTING

    # --- time point, dates
    h["time_point"] = s1["timepoint"]
    h["time_point_n"] = s1["timepoint"].str.extract(r"Sample(\d+)#")[0].fillna("")
    h["time_point_repeat"] = s1["timepoint"].str.contains(r"\(repeat\)", case=False).map({True: "1", False: "0"})
    stool = to_date(s1["stool_date"])
    rx0 = to_date(s1["Rx_start_primary"])
    rx1 = to_date(s1["Rx_stop_primary"])
    h["stool_date"] = stool.dt.strftime("%Y-%m-%d").fillna("")
    h["rx_start_date"] = rx0.dt.strftime("%Y-%m-%d").fillna("")
    h["rx_stop_date"] = rx1.dt.strftime("%Y-%m-%d").fillna("")
    days = (stool - rx0).dt.days
    h["days_from_rx_start"] = days.map(lambda v: "" if pd.isna(v) else str(int(v)))
    h["pre_treatment"] = days.map(lambda v: "" if pd.isna(v) else ("1" if v <= 0 else "0"))

    # --- sequencing batch from the file-name suffix: <MFID><tag>pGTSH<n>d<yyyymmdd>
    suf = s1["sample"].str.replace(r"^MF\d{4}", "", regex=True)
    m = suf.str.extract(r"^(?P<tag>.*?)(?P<batch>pGTSH\d+d\d{8})$")
    h["seq_batch"] = m["batch"].fillna("")
    h["seq_batch_date"] = pd.to_datetime(m["batch"].str.extract(r"d(\d{8})$")[0], format="%Y%m%d", errors="coerce").dt.strftime("%Y-%m-%d").fillna("")
    h["seq_run_tag"] = m["tag"].fillna("")
    h["n_runs_of_mfid"] = h.groupby("mfid")["sample_id"].transform("size").astype(str)
    h["n_samples_of_patient"] = h.groupby("patient_id")["sample_id"].transform("size").astype(str)
    h["n_stool_dates_of_patient"] = h.groupby("patient_id")["stool_date"].transform("nunique").astype(str)

    # --- QC columns of steps 2-4
    host = host.rename(columns={"sample": "sample_id", "host_rate_pct": "host_rate_pct", "flagged": "host_flagged"})
    aln = aln.rename(columns={"sample": "sample_id"})
    gg2 = gg2.rename(columns={"sample": "sample_id"})
    h = h.merge(host[["sample_id", "read_pairs", "host_rate_pct", "host_flagged"]], on="sample_id", how="left")
    h = h.merge(aln[["sample_id", "bowtie2_pct_aligned", "reads_assigned_woltka", "ogus_detected"]], on="sample_id", how="left")
    h = h.merge(gg2[["sample_id", "reads_ogu", "pct_gg2_assigned"]], on="sample_id", how="left")
    h["host_flagged"] = h["host_flagged"].map({"True": "1", "False": "0"}).fillna("")
    qc_missing = {c: int(h[c].isna().sum()) for c in ["read_pairs", "bowtie2_pct_aligned", "pct_gg2_assigned"]}

    # --- clinical
    reg = s1["Rx_primary"].map(regimen)
    h["treatment"] = reg.map(lambda t: t[0])
    h["treatment_detail"] = reg.map(lambda t: t[1])
    h["treatment_line"] = reg.map(lambda t: t[2])
    h["treatment_source_label"] = clean(s1["Rx_primary"])
    h["treatment_2_source_label"] = clean(s1["Rx_2"])
    h["best_response"] = ""                           # no RECIST / best-overall-response column in the master table
    r12 = clean(s1["Response_12_months"])
    r24 = clean(s1["Response_24_months"])
    h["response_12m"] = r12
    h["response_24m"] = r24
    src = clean(s1[RESPONDER_SOURCE])
    h["responder"] = src.map({"Responder": "1", "Non_Responder": "0"}).fillna("")
    h["responder_definition"] = f"{RESPONDER_SOURCE} (source; Censored -> empty)"
    h["pfs_days"] = clean(s1["PFS_days"])
    h["pfs_event"] = yes_no(s1["Prog_event"])
    h["pfs_endpoint"] = "recurrence-free survival (source columns PFS_days/Prog_event)" if SETTING == "adjuvant" else "progression-free survival"
    h["os_days"] = clean(s1["FollowUp_Time_days"])
    h["os_event"] = yes_no(s1["Death_event"])
    h["progression_date"] = to_date(s1["Prog_date"]).dt.strftime("%Y-%m-%d").fillna("")
    h["death_date"] = to_date(s1["Death_date"]).dt.strftime("%Y-%m-%d").fillna("")
    h["last_followup_date"] = to_date(s1["LFU_date"]).dt.strftime("%Y-%m-%d").fillna("")
    h["age"] = clean(s1["Age_at_Rx_start"])
    h["sex"] = clean(s1["Sex"]).str.upper().map(lambda v: {"M": "M", "MALE": "M", "F": "F", "FEMALE": "F"}.get(v, ""))
    h["bmi"] = ""                                     # not in the source
    h["stage"] = clean(s1["Stage"])
    h["histology"] = clean(s1["Histology"])
    h["abx_3m_prior"] = yes_no(s1["Abx_use_3Mprior_C1D1"])
    h["ppi_h2ra"] = yes_no(s1["PPI_H2RA_use"])
    h["irae_any"] = yes_no(s1["irAE_dichot"])
    h["irae_details"] = clean(s1["irAE_details"])
    h["adi_national"] = clean(s1["ADI_national_score"])
    h["sdi"] = clean(s1["SDI_Score"])

    # --- diet (FFQ) : step-1 ffq_* columns + NOVA-4 group labels from the raw FFQ table
    ffq_raw = ffq_raw.rename(columns={"STUDYIDCODE": "patient_id"}).drop_duplicates("patient_id")
    lab = ffq_raw.set_index("patient_id")
    h["has_ffq"] = s1["has_ffq"].map({"True": "1", "False": "0"}).fillna("0")
    h["ffq_pct_nova4"] = clean(s1["ffq_pct_NOVA_4"])
    h["ffq_total_energy"] = clean(s1["ffq_Total_Energy"])
    h["ffq_total_gram"] = clean(s1["ffq_Total_Gram"])
    h["ffq_total_fiber"] = clean(s1["ffq_Total_Fiber"])
    h["ffq_soluble_fiber"] = clean(s1["ffq_Soluble_Fiber"])
    h["ffq_insoluble_fiber"] = clean(s1["ffq_Insoluble_Fiber"])
    for src_col, new in [("NOVA_4_discreet", "ffq_nova4_group_10"), ("NOVA_4_discreet_30", "ffq_nova4_group_30"),
                         ("NOVA_4_discreet_1030", "ffq_nova4_group_1030")]:
        h[new] = h["patient_id"].map(lab[src_col] if src_col in lab.columns else {}).fillna("").map(lambda v: "" if is_missing(v) else v)
    h.loc[h["has_ffq"] != "1", [c for c in h.columns if c.startswith("ffq_")]] = ""

    h = h.fillna("").astype(str)
    out_path = os.path.join(OUT_DIR, "harmonised_metadata.tsv")
    h = h.sort_values(["patient_id", "stool_date", "sample_id"]).reset_index(drop=True)
    h.to_csv(out_path, sep="\t", index=False, quoting=csv.QUOTE_NONE, escapechar="\\")

    # --- checks
    pat = h.drop_duplicates("patient_id")
    chk = {}
    chk["samples"] = len(h)
    chk["patients"] = len(pat)
    chk["qc_missing"] = qc_missing
    chk["unmapped_regimen"] = sorted(h.loc[h["treatment_detail"] == "unmapped source label", "treatment_source_label"].unique())
    pd_ = pd.to_numeric(pat["pfs_days"], errors="coerce")
    od = pd.to_numeric(pat["os_days"], errors="coerce")
    chk["pfs_gt_os"] = int((pd_ > od).sum())
    chk["death_event_vs_date"] = int(((pat["os_event"] == "1") != (pat["death_date"] != "")).sum())
    chk["prog_event_vs_date"] = int(((pat["pfs_event"] == "1") != (pat["progression_date"] != "")).sum())
    # cohort label vs treatment class: the source label names the regimen class the patient was enrolled under
    xt = pd.crosstab(pat["source_cohort_label"], pat["treatment_detail"])
    expected = {"Adv_PD1_CTLA4_mel": {"anti-PD-1 + anti-CTLA-4"}, "Adv_PD1_LAG3_mel": {"anti-PD-1 + anti-LAG-3"}}
    bad = pat[[d not in expected.get(l, {d}) for l, d in zip(pat["source_cohort_label"], pat["treatment_detail"])]]
    chk["cohort_label_vs_regimen"] = {f"{l} -> {d}": int(n) for (l, d), n in bad.groupby(["source_cohort_label", "treatment_detail"]).size().items()}

    # --- codebook: mapping table + per-variable counts
    mapping = [
        ("sample_id", "upmc_samples.tsv:sample (FASTQ file stem = MFID + run tag + batch)", "as is"),
        ("patient_id", "upmc_samples.tsv:studyidcode (UPF_map STUDYIDCODE)", "as is"),
        ("mfid", "upmc_samples.tsv:mfid", "as is"),
        ("study / cohort / setting", "constant", f"UPMC / UPMC-{COHORT} / {SETTING}"),
        ("source_cohort_label", "master:Pitts_cohort", "as is"),
        ("time_point / time_point_n / time_point_repeat", "UPF_map:TimePoint", "label kept; integer parsed from 'Sample<n>#'; '(repeat)' flagged"),
        ("stool_date / rx_start_date / rx_stop_date", "UPF_map:Stool_Date, master:Rx_start_primary, Rx_stop_primary", "m/d/yy -> ISO"),
        ("days_from_rx_start", "stool_date - rx_start_date", "days; pre_treatment = 1 if <= 0"),
        ("seq_batch / seq_batch_date / seq_run_tag", "file-name suffix", "pGTSH<n>d<yyyymmdd>; tag = P<n>/Repeat prefix between MFID and batch"),
        ("n_runs_of_mfid / n_samples_of_patient / n_stool_dates_of_patient", "derived", "counts within this table"),
        ("read_pairs / host_rate_pct / host_flagged", "step 2 sample_host_rate.csv", "as is; flagged True/False -> 1/0"),
        ("bowtie2_pct_aligned / reads_assigned_woltka / ogus_detected", "step 3 sample_alignment.csv", "as is"),
        ("reads_ogu / pct_gg2_assigned", "step 4 sample_gg2_assignment.csv", "as is"),
        ("treatment / treatment_detail / treatment_line", "master:Rx_primary", "lookup table REGIMEN in main.py; line prefix '2L'/'3L'/'4L' parsed"),
        ("treatment_source_label / treatment_2_source_label", "master:Rx_primary, Rx_2", "as is"),
        ("best_response", "none", "no RECIST column in the master table -> empty"),
        ("response_12m / response_24m", "master:Response_12_months, Response_24_months", "Responder / Non_Responder / Censored; N_A -> empty"),
        ("responder / responder_definition", f"master:{RESPONDER_SOURCE}", "Responder -> 1, Non_Responder -> 0, Censored -> empty"),
        ("pfs_days / pfs_event / pfs_endpoint", "master:PFS_days, Prog_event", "as is; adjuvant = recurrence-free survival"),
        ("os_days / os_event", "master:FollowUp_Time_days, Death_event", "Yes -> 1, No -> 0"),
        ("progression_date / death_date / last_followup_date", "master:Prog_date, Death_date, LFU_date", "m/d/yy -> ISO; N_A -> empty"),
        ("age / sex", "master:Age_at_Rx_start, Sex", "years; M/F ('Female' -> F)"),
        ("bmi", "none", "not in the source -> empty"),
        ("stage / histology", "master:Stage, Histology", "as is"),
        ("abx_3m_prior / ppi_h2ra / irae_any", "master:Abx_use_3Mprior_C1D1, PPI_H2RA_use, irAE_dichot", "Yes -> 1, No -> 0"),
        ("irae_details / adi_national / sdi", "master:irAE_details, ADI_national_score, SDI_Score", "as is"),
        ("has_ffq", "step 1 has_ffq (pct_NOVA_4 present)", "True -> 1"),
        ("ffq_pct_nova4 / ffq_total_energy / ffq_total_gram / ffq_total_fiber / ffq_soluble_fiber / ffq_insoluble_fiber",
         "metadata_with_UPF_2group_1030.csv: pct_NOVA_4, Total_Energy, Total_Gram, Total_Fiber, Soluble_Fiber, Insoluble_Fiber",
         "as is (units as in the source; the NOVA-4 share's denominator is not stated in the source)"),
        ("ffq_nova4_group_10 / _30 / _1030", "metadata_with_UPF_2group_1030.csv: NOVA_4_discreet, NOVA_4_discreet_30, NOVA_4_discreet_1030", "labels as in the source"),
    ]
    tmp_md = os.path.join(OUT_DIR, "_codebook_body.md")
    n_pop, n_empty = write_variable_codebook(
        h.drop(columns=ID_COLS + ["irae_details"]), tmp_md, os.path.join(OUT_DIR, "variable_codebook.csv"),
        title=f"UPMC {COHORT} harmonised metadata - codebook", subset=h["pre_treatment"].eq("1"), subset_label="pre-treatment")
    body = open(tmp_md).read()
    os.remove(tmp_md)
    with open(os.path.join(OUT_DIR, "variable_codebook.md"), "w") as fh:
        fh.write(f"# UPMC {COHORT} harmonised metadata - codebook\n\n## Source column -> harmonised column\n\n| harmonised | source | rule |\n|---|---|---|\n")
        for a, b, c_ in mapping:
            fh.write(f"| {a} | {b} | {c_} |\n")
        fh.write("\n## Regimen mapping (patients)\n\n| source Rx_primary | treatment | treatment_detail | n patients |\n|---|---|---|---|\n")
        for (lbl, t, d), n in pat.groupby(["treatment_source_label", "treatment", "treatment_detail"]).size().items():
            fh.write(f"| {lbl} | {t} | {d} | {n} |\n")
        fh.write("\n## Source cohort label vs treatment_detail (patients)\n\n")
        fh.write(df_to_md(xt) + "\n\n")
        fh.write("## Per-variable counts\n\n" + body.split("\n", 1)[1])

    # --- report
    def cov(col, frame):
        """Number of rows of `frame` with a non-empty value in column `col`."""
        return int((frame[col] != "").sum())
    fields_p = ["treatment", "responder", "response_12m", "response_24m", "pfs_days", "pfs_event", "os_days", "os_event", "age", "sex", "bmi",
                "best_response", "stage", "abx_3m_prior", "ppi_h2ra", "irae_any", "adi_national", "sdi", "has_ffq", "ffq_pct_nova4"]
    fields_s = ["time_point", "stool_date", "rx_start_date", "days_from_rx_start", "seq_batch", "read_pairs", "host_rate_pct",
                "bowtie2_pct_aligned", "ogus_detected", "pct_gg2_assigned"]
    missing_fields = [c for c in ["best_response", "bmi"] + (["ffq_pct_nova4"] if cov("ffq_pct_nova4", pat) == 0 else [])]
    pre = h[h["pre_treatment"] == "1"]
    lines = [f"# UPMC {COHORT} step 5 - harmonised metadata", "",
             f"One row per sequenced sample: {len(h):,} samples, {len(pat):,} patients, {h['mfid'].nunique():,} distinct MFIDs "
             f"({int((h['n_runs_of_mfid'].astype(int) > 1).sum())} rows belong to MFIDs sequenced more than once).",
             f"Shared vocabulary as in the docstring of `scp/{STEP}/main.py`; mapping in `variable_codebook.md`. Nothing excluded.", "",
             "## Coverage - sample-level fields (n samples non-empty)", "", "| field | n of %d |" % len(h), "|---|---|"]
    lines += [f"| {c} | {cov(c, h):,} |" for c in fields_s]
    lines += ["", "## Coverage - patient-level fields (n patients non-empty)", "", "| field | n of %d |" % len(pat), "|---|---|"]
    lines += [f"| {c} | {cov(c, pat):,} |" for c in fields_p]
    lines += ["", f"Fields the source lacks entirely (left empty, not filled from any publication): {', '.join(missing_fields)}.", "",
              "## Values (patients)", "", "| field | values |", "|---|---|"]
    for c in ["treatment", "treatment_detail", "treatment_line", "source_cohort_label", "responder", "response_12m", "response_24m",
              "pfs_event", "os_event", "sex", "stage", "abx_3m_prior", "ppi_h2ra", "irae_any", "has_ffq", "ffq_nova4_group_10", "ffq_nova4_group_30"]:
        vc = pat[c].replace("", "(empty)").value_counts()
        lines.append(f"| {c} | " + ", ".join(f"{k} {v}" for k, v in vc.items()) + " |")
    for c in ["age", "pfs_days", "os_days", "adi_national", "sdi", "ffq_pct_nova4", "ffq_total_energy", "ffq_total_fiber"]:
        v = pd.to_numeric(pat[c], errors="coerce").dropna()
        if len(v):
            lines.append(f"| {c} | n {len(v)}, median {v.median():.1f}, IQR {v.quantile(.25):.1f}-{v.quantile(.75):.1f}, range {v.min():.1f}-{v.max():.1f} |")
    lines += ["", "## Time points and timing (samples)", "", "| time_point | n | days_from_rx_start median (min, max) | n pre-treatment (<= 0 d) |", "|---|---|---|---|"]
    dd = pd.to_numeric(h["days_from_rx_start"], errors="coerce")
    for tp, g in h.assign(d=dd).groupby("time_point", sort=False):
        lines.append(f"| {tp} | {len(g)} | {g.d.median():.0f} ({g.d.min():.0f}, {g.d.max():.0f}) | {(g.d <= 0).sum()} |")
    lines += ["", f"Samples collected at or before the start of the primary regimen: {len(pre)} of {len(h)} ({pre['patient_id'].nunique()} patients). "
              "Time-point labels count stool samples per patient from enrolment, not from treatment start; patients with study codes "
              "containing EXIS/CMP were enrolled during treatment (see days_from_rx_start).", "",
              "## Sequencing batches (samples)", "", "| seq_batch | n | run tags |", "|---|---|---|"]
    for b, g in h.groupby("seq_batch"):
        tags = g["seq_run_tag"].replace("", "(none)").value_counts()
        lines.append(f"| {b} | {len(g)} | " + ", ".join(f"{k} {v}" for k, v in tags.items()) + " |")
    lines += ["", "## Checks", "",
              f"- step 2/3/4 QC columns missing for: {qc_missing}",
              f"- regimen labels not in the lookup table: {chk['unmapped_regimen'] or 'none'}",
              f"- patients with pfs_days > os_days: {chk['pfs_gt_os']}",
              f"- patients where os_event disagrees with the presence of a death date: {chk['death_event_vs_date']}",
              f"- patients where pfs_event disagrees with the presence of a progression date: {chk['prog_event_vs_date']}",
              f"- patients whose source cohort label (Pitts_cohort) disagrees with the regimen class of Rx_primary: {chk['cohort_label_vs_regimen'] or 'none'} "
              "(treatment follows Rx_primary; the source label is kept in source_cohort_label)",
              f"- codebook: {n_pop} populated variables, {n_empty} empty", "",
              "## Outputs", f"- {os.path.abspath(out_path)} (patient-level; stays on the cluster)",
              f"- {os.path.abspath(OUT_DIR)}/variable_codebook.md, variable_codebook.csv"]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    with open(os.path.join(OUT_DIR, "commands.sh"), "w") as fh:
        fh.write(f"cd {os.getcwd()}\n{sys.executable} main.py\n")
    print(f"samples={len(h)} patients={len(pat)} pre_treatment_samples={len(pre)} checks={chk}")


if __name__ == "__main__":
    main()
