#!/usr/bin/env python3
"""
UPMC step 5.2: PI-adjudicated responder label - supersedes the `responder` column of step 5.

Step 5 took the responder flag from the landmark columns of the master table (`Response_24_months` for the adjuvant
cohort, `Response_12_months` for the advanced cohort), whose `Censored` value left 23 adjuvant / 9 advanced patients
unlabelled. The user's decision (2026-12-13) is to use the PI-adjudicated columns instead:
`Response_RFS_24_Diwakar` (adjuvant) / `Response_PFS_12_Diwakar` (advanced): leading digit '1' -> 1, '0' -> 0
(annotated values such as '0 (treat as PD-1 NR)' are stripped to their leading digit and every annotated value is
listed in the report); 'pending', 'N_A', 'N/A', blank -> empty.

Output = the step-5 table with the same columns, where `responder` now holds the adjudicated label and
`responder_definition` = 'Diwakar adjudicated RFS-24 / PFS-12', plus
  responder_landmark            the step-5 label (landmark Responder -> 1, Non_Responder -> 0, Censored -> empty)
  responder_adjudicated_source  the raw adjudicated value as written in the master table
Step 5's outputs are not modified. When this step is re-run (new adjudication round in the master sheet), the previous
harmonised_metadata.tsv, report and codebook are copied to metadata/<step>/previous/<timestamp>/ before being overwritten.

Inputs   ../../metadata/2026-12-13-5-harmonised-metadata/harmonised_metadata.tsv
         the master patient sheet (default /ix1/ddavar/soahum_metagenome/Master_patient_metadata_DH_01.26.26.csv; override with
         the environment variable UPMC_MASTER_SHEET) - read directly so that a new adjudication round needs no step-1 re-run;
         the sheet's path, SHA-256 and modification time are recorded in the report
Outputs  ../../metadata/<step>/harmonised_metadata.tsv (patient-level: cluster only), variable_codebook.{md,csv}, report.md, commands.sh
Run      cd UPMC-<cohort>-analysis/scp/2026-12-13-5.2-responder-adjudicated
         /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py
"""

import csv
import hashlib
import os
import re
import shutil
import sys

import pandas as pd

# ---- COHORT block ----
COHORT = "adjuvant"
ADJUDICATED_COL = "Response_RFS_24_Diwakar"     # advanced: Response_PFS_12_Diwakar
LANDMARK_COL = "Response_24_months"             # advanced: Response_12_months (the step-5 source)
DEFINITION_LABEL = "Diwakar adjudicated RFS-24"  # advanced: 'Diwakar adjudicated PFS-12'
# ----------------------
RESPONDER_DEFINITION = "Diwakar adjudicated RFS-24 / PFS-12"

STEP = os.path.basename(os.getcwd())
sys.path.insert(0, "../lib")
try:
    from codebook.main import write_variable_codebook
except ModuleNotFoundError:
    sys.exit(f"../lib/codebook/main.py not found - create the symlink scp/lib -> ../../lib and run from scp/{STEP}")

STEP5 = "../../metadata/2026-12-13-5-harmonised-metadata/harmonised_metadata.tsv"
SHEET = os.environ.get("UPMC_MASTER_SHEET", "/ix1/ddavar/soahum_metagenome/Master_patient_metadata_DH_01.26.26.csv")
OUT_DIR = f"../../metadata/{STEP}"
MISSING = {"", "NA", "N_A", "N/A", "NAN", "NULL", "PENDING", "NONE"}
ID_COLS = ["sample_id", "patient_id", "mfid", "stool_date", "rx_start_date", "rx_stop_date", "progression_date", "death_date", "last_followup_date"]
LEAD_DIGIT = re.compile(r"^\s*([01])\b")


def adjudicate(raw):
    """Raw adjudicated value -> ('1'|'0'|'', annotated: bool)."""
    v = str(raw).strip()
    if v.upper() in MISSING:
        return "", False
    m = LEAD_DIGIT.match(v)
    if not m:
        return "", True          # unparsable non-missing value: left empty and listed
    return m.group(1), v != m.group(1)


def main():
    """Replace `responder` in the step-5 harmonised table with the PI-adjudicated label (ADJUDICATED_COL of the master sheet, joined on patient_id =
    STUDYIDCODE), keep the landmark label as responder_landmark, copy the previous outputs to previous/<timestamp>/, and write
    harmonised_metadata.tsv, the codebook, report.md and commands.sh under OUT_DIR. Exits on a missing input or column, duplicate STUDYIDCODE, or
    step-5 patients absent from the sheet."""
    for p in (STEP5, SHEET):
        if not os.path.exists(p):
            sys.exit(f"{p} not found")
    os.makedirs(OUT_DIR, exist_ok=True)
    h = pd.read_csv(STEP5, sep="\t", dtype=str, na_filter=False)
    sheet = pd.read_csv(SHEET, dtype=str, na_filter=False, encoding="utf-8-sig")
    sheet.columns = [c.strip() for c in sheet.columns]
    if ADJUDICATED_COL not in sheet.columns:
        sys.exit(f"{ADJUDICATED_COL} not in {SHEET}")
    sheet["STUDYIDCODE"] = sheet["STUDYIDCODE"].str.strip()
    if sheet["STUDYIDCODE"].duplicated().any():
        sys.exit("duplicate STUDYIDCODE in the master sheet")
    src = sheet.set_index("STUDYIDCODE")[ADJUDICATED_COL]
    missing_pat = sorted(set(h["patient_id"]) - set(src.index))
    if missing_pat:
        sys.exit(f"{len(missing_pat)} step-5 patients missing from the master sheet")
    sheet_sha = hashlib.sha256(open(SHEET, "rb").read()).hexdigest()
    sheet_mtime = pd.Timestamp(os.path.getmtime(SHEET), unit="s").strftime("%Y-%m-%d %H:%M")
    raw = h["patient_id"].map(src).fillna("").astype(str).str.strip()
    parsed = raw.map(adjudicate)
    h["responder_landmark"] = h["responder"]
    h["responder"] = parsed.map(lambda t: t[0])
    h["responder_adjudicated_source"] = raw
    h["responder_definition"] = RESPONDER_DEFINITION
    # column order: keep step 5's, insert the two new columns right after responder_definition
    cols = list(h.columns)
    for c in ("responder_landmark", "responder_adjudicated_source"):
        cols.remove(c)
    i = cols.index("responder_definition") + 1
    cols = cols[:i] + ["responder_landmark", "responder_adjudicated_source"] + cols[i:]
    h = h[cols]
    out_path = os.path.join(OUT_DIR, "harmonised_metadata.tsv")
    snapshot = ""
    if os.path.exists(out_path):   # keep every adjudication round: move the previous table (and its report) aside before overwriting
        stamp = pd.Timestamp.now().strftime("%Y-%m-%dT%H%M%S")
        prev_dir = os.path.join(OUT_DIR, "previous", stamp)
        os.makedirs(prev_dir, exist_ok=True)
        for f in ("harmonised_metadata.tsv", "report.md", "variable_codebook.md", "variable_codebook.csv"):
            if os.path.exists(os.path.join(OUT_DIR, f)):
                shutil.copy2(os.path.join(OUT_DIR, f), os.path.join(prev_dir, f))
        snapshot = os.path.abspath(prev_dir)
    h.to_csv(out_path, sep="\t", index=False, quoting=csv.QUOTE_NONE, escapechar="\\")

    pat = h.drop_duplicates("patient_id")
    annotated = sorted(set(v for v, (d, a) in zip(raw, parsed) if a))
    unparsable = sorted(set(v for v, (d, a) in zip(raw, parsed) if a and d == ""))
    lm = pat["responder_landmark"].replace("", "unlabelled")
    ad = pat["responder"].replace("", "unlabelled")
    xt = pd.crosstab(lm, ad).reindex(index=["1", "0", "unlabelled"], columns=["1", "0", "unlabelled"], fill_value=0)
    xt.index.name, xt.columns.name = "landmark \\ adjudicated", None
    flips = {"landmark R -> adjudicated NR": int(xt.loc["1", "0"]), "landmark NR -> adjudicated R": int(xt.loc["0", "1"]),
             "landmark unlabelled -> adjudicated R": int(xt.loc["unlabelled", "1"]), "landmark unlabelled -> adjudicated NR": int(xt.loc["unlabelled", "0"]),
             "landmark R -> adjudicated unlabelled": int(xt.loc["1", "unlabelled"]), "landmark NR -> adjudicated unlabelled": int(xt.loc["0", "unlabelled"])}
    raw_counts = pat["responder_adjudicated_source"].replace("", "(blank)").value_counts()

    write_variable_codebook(h.drop(columns=ID_COLS + ["irae_details"]), os.path.join(OUT_DIR, "_codebook_body.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
                            title=f"UPMC {COHORT} harmonised metadata (adjudicated responder) - codebook", subset=h["pre_treatment"].eq("1"), subset_label="pre-treatment")
    body = open(os.path.join(OUT_DIR, "_codebook_body.md")).read()
    os.remove(os.path.join(OUT_DIR, "_codebook_body.md"))
    with open(os.path.join(OUT_DIR, "variable_codebook.md"), "w") as fh:
        fh.write(f"# UPMC {COHORT} harmonised metadata (adjudicated responder) - codebook\n\n"
                 "All columns as in step 5 (`../2026-12-13-5-harmonised-metadata/variable_codebook.md`) except:\n\n"
                 "| harmonised | source | rule |\n|---|---|---|\n"
                 f"| responder | master:{ADJUDICATED_COL} | leading digit 1 -> 1, 0 -> 0; pending / N_A / N/A / blank -> empty; annotations stripped |\n"
                 f"| responder_definition | constant | '{RESPONDER_DEFINITION}' (this cohort: {DEFINITION_LABEL}) |\n"
                 f"| responder_landmark | step 5 responder (master:{LANDMARK_COL}) | Responder -> 1, Non_Responder -> 0, Censored -> empty |\n"
                 f"| responder_adjudicated_source | master:{ADJUDICATED_COL} | raw value as written |\n\n"
                 "## Per-variable counts\n\n" + body.split("\n", 1)[1])

    n = len(pat)
    lines = [f"# UPMC {COHORT} step 5.2 - PI-adjudicated responder", "",
             f"Supersedes the `responder` column of step 5 for {len(h):,} samples / {n} patients; all other columns unchanged. "
             f"Source: column `{ADJUDICATED_COL}` of the master sheet `{SHEET}` (SHA-256 {sheet_sha[:16]}..., modified {sheet_mtime}), "
             f"joined on patient_id = STUDYIDCODE; landmark label kept as `responder_landmark` (step 5, from `{LANDMARK_COL}`).", "",
             "## Adjudicated label (patients)", "", "| responder | n |", "|---|---|",
             f"| 1 (R) | {int((pat['responder'] == '1').sum())} |", f"| 0 (NR) | {int((pat['responder'] == '0').sum())} |",
             f"| unlabelled | {int((pat['responder'] == '').sum())} |", "",
             f"Raw values of `{ADJUDICATED_COL}` (patients): " + ", ".join(f"`{k}` {v}" for k, v in raw_counts.items()) + ".", "",
             f"Annotated values stripped to their leading digit: {', '.join('`' + a + '`' for a in annotated) if annotated else 'none'}. "
             f"Non-missing values without a leading 0/1 (left empty): {', '.join('`' + a + '`' for a in unparsable) if unparsable else 'none'}.", "",
             "## Landmark (step 5) x adjudicated (patients)", "",
             "| landmark \\ adjudicated | 1 | 0 | unlabelled |", "|---|---|---|---|"]
    lines += [f"| {i} | " + " | ".join(str(v) for v in r.values) + " |" for i, r in xt.iterrows()]
    lines += ["", "## Flips (patients, counts only)", "", "| change | n |", "|---|---|"] + [f"| {k} | {v} |" for k, v in flips.items()]
    lines += ["", f"Landmark label: R {int((pat['responder_landmark'] == '1').sum())}, NR {int((pat['responder_landmark'] == '0').sum())}, "
              f"unlabelled {int((pat['responder_landmark'] == '').sum())}. Adjudicated: R {int((pat['responder'] == '1').sum())}, "
              f"NR {int((pat['responder'] == '0').sum())}, unlabelled {int((pat['responder'] == '').sum())}.", "",
              f"Previous round snapshot: {snapshot or 'none (first run)'}.", "",
              "## Outputs", f"- {os.path.abspath(out_path)} (patient-level; stays on the cluster)",
              f"- {os.path.abspath(OUT_DIR)}/variable_codebook.md, variable_codebook.csv"]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    with open(os.path.join(OUT_DIR, "commands.sh"), "w") as fh:
        fh.write(f"cd {os.getcwd()}\n{sys.executable} main.py\n")
    print(f"patients={n} adjudicated R={int((pat['responder'] == '1').sum())} NR={int((pat['responder'] == '0').sum())} "
          f"unlabelled={int((pat['responder'] == '').sum())} flips={flips} annotated={annotated} unparsable={unparsable}")


if __name__ == "__main__":
    main()
