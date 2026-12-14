#!/usr/bin/env python3
"""
MD Anderson step 5: harmonised sample metadata - one row per sequenced sample (16S sample or WGS run) with the
identifiers, assay, project, the QC columns of step 3 (both routes) and the BioSample attributes of PRJNA770295
recoded to the vocabulary shared with UPMC-*-analysis and PRIMM-analysis. Nothing is excluded here; one sample per
patient per assay is step 6.

Sources of clinical data
  PRJNA770295 (Spencer 2021): every BioSample is one patient and carries the per-patient attributes the paper used
    (treatment, response, pfs_d/pfsevent, stage_all, bmi_cat, ppi, antibiotics, fiber_cat, dsq*, sci2018, age, sex, ...),
    harvested in step 1 (mda_samples.tsv). Source missing code 'not applicable' -> ''.
  PRJEB22893 / PRJEB22894 (Gopalakrishnan 2018): the deposit has NO patient attributes; clinical fields stay empty
    (they are not filled from the paper's supplement here). The 25 WGS runs and the 43 16S samples demultiplexed from
    ERR2162225 share the numeric part of their alias (24 pairs); patient_id = MDA2018-<alias number>.
  No key links a 2018 patient to a 2021 BioSample (the 43 'sci2018 = 1' BioSamples of PRJNA770295 and the 43 Wargo aliases
    of ERR2162225 are very probably the same patients, but the deposits give no mapping) - they stay separate patient_ids.

Shared vocabulary (empty = the source has no such field or the value is a source missing code)
  assay            16S | WGS
  treatment        anti-PD-1 | anti-PD-1 + anti-CTLA-4 | other   (source: anti-PD1 -> anti-PD-1; 'other ICB' and 'other systemic'
                   -> other, kept apart in treatment_detail; the source does not separate anti-PD-1 + anti-CTLA-4 from other ICB;
                   'not applicable' = no systemic therapy at the time of the stool -> '' with treated = 0)
  setting          advanced (both cohorts: metastatic / advanced melanoma)
  responder        1 | 0 | ''  = the BioSample attribute `response` as deposited (responder_definition names it)
  pfs_days / pfs_event   = `pfs_d` / `pfsevent`
  sex M | F; age years; bmi = body_mass_index; bmi_cat NL | OW | OB
  ppi, antibiotics, probiotics, statins, steroids, metformin, beta_blocker, other_hypertensive, ldh, tmb, pdl1, treatment_naive,
  fiber_cat, adv_substage, primary_cat, sci2018: 1 | 0 | '' as deposited; stage = stage_all code as deposited (0/1/2, not decoded)
  dsq_*            NCI Dietary Screener Questionnaire scores as deposited (dsqfib = fibre g/d, ...)

Inputs   ../../metadata/2026-12-10-1-register-ena-inputs/mda_samples.tsv
         ../../metadata/2026-12-13-2-register-local-fastqs/mda_runs_local.tsv
         ../../metadata/2026-12-13-3b-16s-deblur-gg2/sample_table.csv, sample_read_depth.csv      (16S; depth table may be absent while the job runs)
         ../../metadata/2026-12-13-3-wol2-alignment/sample_alignment.csv, sample_gg2_assignment.csv (WGS; absent until the chain finishes)
Outputs  ../../metadata/<step>/harmonised_metadata.tsv   one row per sample (public BioSample attributes; kept on the cluster like the UPMC tables)
         ../../metadata/<step>/{variable_codebook.md, variable_codebook.csv, report.md, commands.sh}
Run      cd MDAnderson-analysis/scp/2026-12-13-5-harmonised-metadata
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

STEP1 = "../../metadata/2026-12-10-1-register-ena-inputs/mda_samples.tsv"
STEP2 = "../../metadata/2026-12-13-2-register-local-fastqs/mda_runs_local.tsv"
S3B = "../../metadata/2026-12-13-3b-16s-deblur-gg2"
S3A = "../../metadata/2026-12-13-3-wol2-alignment"
OUT_DIR = f"../../metadata/{STEP}"
MISSING = {"", "NA", "N/A", "NAN", "NULL", "NONE", "NOT APPLICABLE", "NOT COLLECTED", "MISSING"}
ID_COLS = ["sample_id", "run_accession", "biosample", "patient_id", "alias"]

TREATMENT = {"anti-PD1": ("anti-PD-1", "anti-PD-1 (source: anti-PD1)", "1"),
             "other ICB": ("other", "other immune checkpoint blockade (source: other ICB; may include anti-PD-1 + anti-CTLA-4)", "1"),
             "other systemic": ("other", "other systemic therapy, not ICB (source: other systemic)", "1"),
             "not applicable": ("", "no systemic therapy (source: not applicable)", "0")}
RAW_FLAGS = ["ppi", "antibiotics", "probiotics", "statins", "steroids", "metformin", "beta_blocker", "other_hypertensive",
             "ldh", "tmb", "pdl1", "treatment_naive", "fiber_cat", "adv_substage", "primary_cat", "sci2018"]
DSQ = ["dsqcalc", "dsqdairy", "dsqfib", "dsqfrt", "dsqfvlnf", "dsqssb", "dsqsug", "dsqvlnf", "dsqwhgr"]


def clean(s):
    """Strip a string Series and blank out values whose upper-cased form is a source missing code (MISSING); returns the cleaned Series."""
    return s.astype(str).str.strip().map(lambda v: "" if v.strip().upper() in MISSING else v)


def main():
    """Build harmonised_metadata.tsv (one row per 16S sample or WGS run) from the step-1 BioSample attributes, the step-2 manifest and the step-3 / 3b
    tables, then write variable_codebook.md/.csv, report.md and commands.sh under OUT_DIR. Exits if a required input is missing."""
    os.makedirs(OUT_DIR, exist_ok=True)
    for p in (STEP1, STEP2, f"{S3B}/sample_table.csv"):
        if not os.path.exists(p):
            sys.exit(f"{p} not found")
    attrs = pd.read_csv(STEP1, sep="\t", dtype=str, na_filter=False).set_index("sample_accession")
    runs = pd.read_csv(STEP2, sep="\t", dtype=str, na_filter=False, quoting=csv.QUOTE_NONE)
    s16 = pd.read_csv(f"{S3B}/sample_table.csv", dtype=str, na_filter=False)

    # --- one row per sequenced sample
    rows = []
    for _, r in s16.iterrows():
        rows.append({"sample_id": r["sample"], "assay": "16S", "run_accession": r["run_accession"], "biosample": r["sample_accession"],
                     "project": r["project"], "alias": r["alias"], "alias_numeric": r["alias_numeric"], "reads_input": r["reads_input"]})
    for _, r in runs[runs["library_strategy"] == "WGS"].iterrows():
        rows.append({"sample_id": r["run_accession"], "assay": "WGS", "run_accession": r["run_accession"], "biosample": r["sample_accession"],
                     "project": r["project"], "alias": r["sample_alias"], "alias_numeric": r["sample_alias"] if r["project"] == "PRJEB22893" else "",
                     "reads_input": r["read_count"]})
    h = pd.DataFrame(rows)
    h["study"] = "MDAnderson"
    h["source_cohort"] = h["project"].map({"PRJNA770295": "Spencer2021", "PRJEB22893": "Gopalakrishnan2018", "PRJEB22894": "Gopalakrishnan2018"})
    h["cohort"] = "MDAnderson-" + h["source_cohort"]
    h["setting"] = "advanced"
    h["patient_id"] = [b if p == "PRJNA770295" else f"MDA2018-{a}" for p, b, a in zip(h["project"], h["biosample"], h["alias_numeric"])]
    h["instrument_model"] = h["run_accession"].map(runs.set_index("run_accession")["instrument_model"])
    h["n_assays_of_patient"] = h.groupby("patient_id")["assay"].transform("nunique").astype(str)
    h["n_samples_of_patient_assay"] = h.groupby(["patient_id", "assay"])["sample_id"].transform("size").astype(str)
    h["has_both_assays"] = (h["n_assays_of_patient"] == "2").map({True: "1", False: "0"})

    # --- QC columns of step 3 (left joins; columns stay empty while a job is still running)
    qc_state = {}
    if os.path.exists(f"{S3B}/sample_read_depth.csv"):
        d = pd.read_csv(f"{S3B}/sample_read_depth.csv", dtype=str, na_filter=False).rename(columns={"sample": "sample_id"})
        h = h.merge(d[["sample_id", "reads_deblur", "reads_gg2", "pct_gg2_of_deblur", "below_1250"]], on="sample_id", how="left")
        qc_state["16S"] = f"sample_read_depth.csv joined ({int(h.loc[h.assay == '16S', 'reads_gg2'].notna().sum())} of {int((h.assay == '16S').sum())} samples)"
    else:
        for c_ in ["reads_deblur", "reads_gg2", "pct_gg2_of_deblur", "below_1250"]:
            h[c_] = ""
        qc_state["16S"] = "sample_read_depth.csv absent (step 3b still running) - columns empty"
    if os.path.exists(f"{S3A}/sample_alignment.csv"):
        a = pd.read_csv(f"{S3A}/sample_alignment.csv", dtype=str, na_filter=False).rename(columns={"sample": "sample_id"})
        h = h.merge(a[["sample_id", "bowtie2_pct_aligned", "reads_assigned_woltka", "ogus_detected"]], on="sample_id", how="left")
        qc_state["WGS alignment"] = f"sample_alignment.csv joined ({int(h.loc[h.assay == 'WGS', 'ogus_detected'].notna().sum())} of {int((h.assay == 'WGS').sum())} runs)"
    else:
        for c_ in ["bowtie2_pct_aligned", "reads_assigned_woltka", "ogus_detected"]:
            h[c_] = ""
        qc_state["WGS alignment"] = "sample_alignment.csv absent (gather job pending) - columns empty"
    if os.path.exists(f"{S3A}/sample_gg2_assignment.csv"):
        g = pd.read_csv(f"{S3A}/sample_gg2_assignment.csv", dtype=str, na_filter=False).rename(columns={"sample": "sample_id"})
        h = h.merge(g[["sample_id", "reads_ogu", "pct_gg2_assigned"]], on="sample_id", how="left")
        qc_state["WGS GG2"] = "sample_gg2_assignment.csv joined"
    else:
        h["reads_ogu"] = ""; h["pct_gg2_assigned"] = ""
        qc_state["WGS GG2"] = "sample_gg2_assignment.csv absent (GG2 job pending) - columns empty"
    h["below_1250"] = h["below_1250"].map({"True": "1", "False": "0"}).fillna("")

    # --- clinical (PRJNA770295 BioSample attributes; empty for the 2018 deposits)
    A = attrs.reindex(h["biosample"]).reset_index(drop=True)
    is21 = (h["project"] == "PRJNA770295").values
    src_t = A["treatment"].where(is21, "")
    h["treatment_source_label"] = src_t.where(is21, "")
    t = src_t.map(lambda v: TREATMENT.get(v, ("", "unmapped source label" if v else "", "")))
    h["treatment"] = t.map(lambda x: x[0])
    h["treatment_detail"] = t.map(lambda x: x[1])
    h["treated"] = t.map(lambda x: x[2])
    h["best_response"] = ""
    h["responder"] = clean(A["response"]).where(is21, "")
    h["responder_definition"] = pd.Series(["PRJNA770295 BioSample attribute 'response' (1/0) as deposited by Spencer 2021; 'not applicable' (untreated) -> empty"] * len(h)).where(is21, "no attributes in the PRJEB22893/PRJEB22894 deposit")
    h["pfs_days"] = clean(A["pfs_d"]).where(is21, "")
    h["pfs_event"] = clean(A["pfsevent"]).where(is21, "")
    h["pfs_endpoint"] = pd.Series(["progression-free survival (source pfs_d / pfsevent)"] * len(h)).where(is21, "")
    h["os_days"] = ""; h["os_event"] = ""
    h["age"] = clean(A["age"]).where(is21, "")
    h["sex"] = clean(A["sex"]).str.upper().map(lambda v: {"MALE": "M", "M": "M", "FEMALE": "F", "F": "F"}.get(v, "")).where(is21, "")
    h["bmi"] = clean(A["body_mass_index"]).where(is21, "")
    h["bmi_cat"] = clean(A["bmi_cat"]).where(is21, "")
    h["stage"] = clean(A["stage_all"]).where(is21, "")
    for c_ in RAW_FLAGS:
        h[c_] = clean(A[c_]).where(is21, "")
    h["abx_3m_prior"] = h["antibiotics"]       # shared name; the source window is the paper's (antibiotics attribute), not re-derived
    h["ppi_h2ra"] = h["ppi"]
    for c_ in DSQ:
        h["dsq_" + c_[3:]] = clean(A[c_]).where(is21, "")
    h["has_dsq"] = (h["dsq_fib"] != "").map({True: "1", False: "0"})
    h["collection_date_range"] = clean(A["collection_date"]).where(is21, "")

    h = h.fillna("").astype(str)
    h = h.sort_values(["project", "patient_id", "assay", "sample_id"]).reset_index(drop=True)
    out_path = os.path.join(OUT_DIR, "harmonised_metadata.tsv")
    h.to_csv(out_path, sep="\t", index=False, quoting=csv.QUOTE_NONE, escapechar="\\")

    # --- checks and report
    pat = h.drop_duplicates("patient_id")
    p21 = pat[pat["project"] == "PRJNA770295"]
    unmapped = sorted(h.loc[h["treatment_detail"] == "unmapped source label", "treatment_source_label"].unique())
    both = h.groupby("patient_id")["assay"].nunique()
    pairs21 = int(((both == 2) & both.index.str.startswith("SAM")).sum())
    pairs18 = int(((both == 2) & both.index.str.startswith("MDA2018")).sum())
    multi = h.groupby(["patient_id", "assay"]).size()
    def cov(col, frame):
        """Number of rows of `frame` with a non-empty value in column `col`."""
        return int((frame[col] != "").sum())
    mapping = [
        ("sample_id", "16S: step 3b sample_table.csv:sample (run accession or Wargo alias); WGS: run accession", "as is"),
        ("assay / run_accession / biosample / project / instrument_model", "step 2 manifest, step 3b sample table", "as is"),
        ("patient_id", "PRJNA770295: biosample (one BioSample per patient); 2018 deposits: MDA2018-<numeric alias>", "derived"),
        ("alias / alias_numeric", "ENA sample_alias (W21.<n>, <n>) or read-header alias (Wargo.<n>)", "as is; numeric part links 2018 16S and WGS"),
        ("study / cohort / source_cohort / setting", "constant / project", "MDAnderson / MDAnderson-<Spencer2021|Gopalakrishnan2018> / advanced"),
        ("n_assays_of_patient / n_samples_of_patient_assay / has_both_assays", "derived", "counts within this table"),
        ("reads_input", "ENA read_count (runs) or demultiplexed reads (aliases)", "as is"),
        ("reads_deblur / reads_gg2 / pct_gg2_of_deblur / below_1250", "step 3b sample_read_depth.csv", "16S only; True/False -> 1/0"),
        ("bowtie2_pct_aligned / reads_assigned_woltka / ogus_detected / reads_ogu / pct_gg2_assigned", "step 3 sample_alignment.csv, sample_gg2_assignment.csv", "WGS only"),
        ("treatment / treatment_detail / treated / treatment_source_label", "BioSample:treatment", "anti-PD1 -> anti-PD-1; other ICB, other systemic -> other; not applicable -> '' and treated = 0"),
        ("best_response / os_days / os_event", "none", "not in the deposit -> empty"),
        ("responder / responder_definition", "BioSample:response", "1/0 as deposited; not applicable -> empty"),
        ("pfs_days / pfs_event / pfs_endpoint", "BioSample:pfs_d, pfsevent", "as deposited (days; event 1/0)"),
        ("age / sex / bmi / bmi_cat / stage", "BioSample:age, sex, body_mass_index, bmi_cat, stage_all", "male/female -> M/F; stage_all code 0/1/2 kept as deposited (not decoded)"),
        (" / ".join(RAW_FLAGS), "BioSample attributes of the same name", "1/0 as deposited; not applicable -> empty"),
        ("abx_3m_prior / ppi_h2ra", "= antibiotics / ppi", "shared column names of the UPMC/PRIMM tables; the source's time window is the paper's"),
        ("dsq_* / has_dsq", "BioSample:dsqcalc, dsqdairy, dsqfib, dsqfrt, dsqfvlnf, dsqssb, dsqsug, dsqvlnf, dsqwhgr", "NCI DSQ scores as deposited; has_dsq = dsq_fib present"),
        ("collection_date_range", "BioSample:collection_date", "range string as deposited (2015-04/2019-01); no per-sample date exists"),
    ]
    tmp = os.path.join(OUT_DIR, "_codebook_body.md")
    n_pop, n_empty = write_variable_codebook(h.drop(columns=ID_COLS + ["responder_definition"]), tmp, os.path.join(OUT_DIR, "variable_codebook.csv"),
                                             title="MD Anderson harmonised metadata - codebook", subset=h["assay"].eq("16S"), subset_label="16S")
    body = open(tmp).read(); os.remove(tmp)
    with open(os.path.join(OUT_DIR, "variable_codebook.md"), "w") as fh:
        fh.write("# MD Anderson harmonised metadata - codebook\n\n## Source column -> harmonised column\n\n| harmonised | source | rule |\n|---|---|---|\n")
        for a, b, c_ in mapping:
            fh.write(f"| {a} | {b} | {c_} |\n")
        fh.write("\n## Treatment mapping (PRJNA770295 patients)\n\n| source treatment | treatment | treatment_detail | treated | n patients |\n|---|---|---|---|---|\n")
        for (lbl, t_, d_, tr), n in p21.groupby(["treatment_source_label", "treatment", "treatment_detail", "treated"]).size().items():
            fh.write(f"| {lbl} | {t_ or '(empty)'} | {d_} | {tr} | {n} |\n")
        fh.write("\n## Per-variable counts (rows = samples; second column = 16S rows)\n\n" + body.split("\n", 1)[1])

    fields_p = ["treatment", "treated", "responder", "pfs_days", "pfs_event", "age", "sex", "bmi", "bmi_cat", "stage", "adv_substage", "primary_cat",
                "ppi", "antibiotics", "probiotics", "statins", "steroids", "metformin", "beta_blocker", "ldh", "tmb", "pdl1", "treatment_naive",
                "fiber_cat", "has_dsq", "dsq_fib", "sci2018"]
    lines = ["# MD Anderson step 5 - harmonised metadata", "",
             f"One row per sequenced sample: {len(h):,} rows = {int((h.assay == '16S').sum())} 16S samples + {int((h.assay == 'WGS').sum())} WGS runs; "
             f"{len(pat):,} patients ({len(p21)} PRJNA770295 BioSamples, {len(pat) - len(p21)} 2018 patients by alias). "
             f"Patients with both assays: {pairs21} PRJNA770295 BioSamples + {pairs18} 2018 alias pairs. "
             f"Patient-assay combinations with more than one sample: {int((multi > 1).sum())}.",
             f"Shared vocabulary as in the docstring of `scp/{STEP}/main.py`; mapping in `variable_codebook.md`. Nothing excluded.", "",
             "## QC columns joined from step 3", ""] + [f"- {k}: {v}" for k, v in qc_state.items()] + ["",
             "## Coverage - patient-level fields (PRJNA770295 patients, n of %d non-empty)" % len(p21), "", "| field | n |", "|---|---|"]
    lines += [f"| {c_} | {cov(c_, p21):,} |" for c_ in fields_p]
    lines += ["", f"The {len(pat) - len(p21)} Gopalakrishnan 2018 patients have no attributes in their deposits: every clinical field is empty for them "
              "(their metadata would have to come from the 2018 paper's supplement - not done here).", "",
              "Fields no deposit has (left empty): best_response, os_days, os_event, per-sample stool date.", "",
              "## Values (PRJNA770295 patients)", "", "| field | values |", "|---|---|"]
    for c_ in ["treatment", "treatment_detail", "treated", "responder", "pfs_event", "sex", "bmi_cat", "stage", "adv_substage", "primary_cat", "ppi",
               "antibiotics", "probiotics", "fiber_cat", "has_dsq", "sci2018", "has_both_assays"]:
        vc = p21[c_].replace("", "(empty)").value_counts()
        lines.append(f"| {c_} | " + ", ".join(f"{k} {v}" for k, v in vc.items()) + " |")
    for c_ in ["age", "bmi", "pfs_days", "dsq_fib", "dsq_sug", "dsq_calc"]:
        v = pd.to_numeric(p21[c_], errors="coerce").dropna()
        if len(v):
            lines.append(f"| {c_} | n {len(v)}, median {v.median():.1f}, IQR {v.quantile(.25):.1f}-{v.quantile(.75):.1f}, range {v.min():.1f}-{v.max():.1f} |")
    xt = pd.crosstab(p21["treatment_source_label"], p21["responder"].replace("", "(empty)"))
    lines += ["", "## Treatment x responder (PRJNA770295 patients)", "", "| treatment (source) | " + " | ".join(map(str, xt.columns)) + " |", "|---|" + "---|" * len(xt.columns)]
    lines += [f"| {i} | " + " | ".join(str(v) for v in row) + " |" for i, row in xt.iterrows()]
    lines += ["", "## Checks", "",
              f"- treatment labels not in the lookup: {unmapped or 'none'}",
              f"- patients with pfs_days but no pfs_event or vice versa: {int(((p21['pfs_days'] != '') != (p21['pfs_event'] != '')).sum())}",
              f"- responder present but treated = 0: {int(((p21['responder'] != '') & (p21['treated'] == '0')).sum())}; treated = 1 but responder empty: {int(((p21['responder'] == '') & (p21['treated'] == '1')).sum())}",
              f"- 16S samples without a BioSample attribute row: {int((h.loc[h.assay == '16S', 'biosample'].map(lambda b: b not in attrs.index)).sum())}",
              f"- sci2018 = 1 patients: {cov('sci2018', p21)} (with both assays: {int(((p21['sci2018'] == '1') & (p21['has_both_assays'] == '1')).sum())}); Wargo aliases in ERR2162225: "
              f"{int((h['alias'].str.startswith('Wargo.')).sum())} - no key in the deposits links the two sets",
              f"- codebook: {n_pop} populated variables, {n_empty} empty", "",
              "## Outputs", f"- {os.path.abspath(out_path)}", f"- {os.path.abspath(OUT_DIR)}/variable_codebook.md, variable_codebook.csv"]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    with open(os.path.join(OUT_DIR, "commands.sh"), "w") as fh:
        fh.write(f"cd {os.getcwd()}\n{sys.executable} main.py\n")
    print(f"rows={len(h)} patients={len(pat)} pairs21={pairs21} pairs18={pairs18} unmapped={unmapped} qc={qc_state}")


if __name__ == "__main__":
    main()
