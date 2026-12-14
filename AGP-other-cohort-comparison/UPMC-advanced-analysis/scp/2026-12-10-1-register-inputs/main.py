#!/usr/bin/env python3
"""
UPMC step 1: register the inputs - the cohort's FASTQ pairs joined to stool-sample and patient metadata.

The UPMC melanoma cohorts are the laboratory's own sequencing. Three tables under
/ix1/ddavar/soahum_metagenome (read-only) describe them: `relabund_map.csv` (FASTQ file ->
MF batch ID -> MFID), `UPF_map_05.06.26.csv` (MFID -> patient STUDYIDCODE, time point, stool date)
and `Master_patient_metadata_DH_01.26.26.csv` (one row per patient: cohort, regimen, dates, progression,
death, response at 12/24 months, PFS, irAE, PPI, antibiotics, ADI/SDI neighbourhood deprivation, age).
`metadata_with_UPF_2group_1030.csv` holds the dietary questionnaire results (fiber, energy, NOVA-4 share) for the
advanced-cohort patients who returned one; it lists 200 patients but only those with a NOVA-4 value count as having an FFQ. This step joins them: one row per FASTQ pair with its MFID, patient, time point and all
patient columns, flags FFQ availability, and checks that every patient belongs to the cohort labels
expected for this folder. Nothing is excluded; choosing one sample per patient (the baseline) is a
later step.

The two UPMC pipelines run this same script; only the COHORT block below differs.

Inputs   FASTQ_DIR/<MFID>pGTSH10d<date>_Microbiota_reads_R{1,2}.fastq.gz
         /ix1/ddavar/soahum_metagenome/{relabund_map.csv, UPF_map_05.06.26.csv, Master_patient_metadata_DH_01.26.26.csv, metadata_with_UPF_2group_1030.csv}
Outputs  ../../metadata/raw/<step>/ copies of the four metadata files + checksums.sha256 + provenance.md
         ../../metadata/<step>/upmc_samples.tsv       sample (= MF batch ID), mfid, fastq_r1, fastq_r2, bytes, studyidcode, timepoint, stool_date, has_ffq, ffq_* (fiber, energy, NOVA-4), + patient columns
         ../../metadata/<step>/{variable_codebook.md, variable_codebook.csv, report.md}
Run      cd UPMC-<cohort>-analysis/scp/2026-12-10-1-register-inputs
         /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py
"""

import csv
import hashlib
import os
import re
import shutil
import sys

import pandas as pd

# ---- COHORT block: the only lines that differ between UPMC-adjuvant-analysis and UPMC-advanced-analysis ----
COHORT = "advanced"
FASTQ_DIR = "/ix1/ddavar/Public_Data/UPF_Adv_Mel_Met_Fastqs/raw"
EXPECTED_PITTS_COHORTS = ["Adv_PD1_CTLA4_mel", "Adv_PD1_mel", "Adv_PD1_LAG3_mel"]
# ------------------------------------------------------------------------------------------------------------

STEP = os.path.basename(os.getcwd())
sys.path.insert(0, "../lib")
try:
    from codebook.main import write_variable_codebook
except ModuleNotFoundError:
    sys.exit(f"../lib/codebook/main.py not found - create the symlink scp/lib -> ../../lib and run from scp/{STEP}")

META_DIR = os.environ.get("UPMC_META_DIR", "/ix1/ddavar/soahum_metagenome")
FASTQ_DIR = os.environ.get("UPMC_FASTQ_DIR", FASTQ_DIR)
FILES = {"relabund": "relabund_map.csv", "upf_map": "UPF_map_05.06.26.csv",
         "master": "Master_patient_metadata_DH_01.26.26.csv", "ffq": "metadata_with_UPF_2group_1030.csv"}
FFQ_COLS = ['Total_Fiber', 'Soluble_Fiber', 'Insoluble_Fiber', 'Total_Energy', 'Total_Gram', 'pct_NOVA_4', 'NOVA_4_groups']
RAW_DIR = f"../../metadata/raw/{STEP}"
OUT_DIR = f"../../metadata/{STEP}"
FASTQ_PATTERN = re.compile(r"^(?P<batch>(?P<mfid>MF\d{4})\w*?)_Microbiota_reads_R(?P<read>[12])\.fastq\.gz$")


def sha256(path):
    """Hex SHA-256 digest of the file at `path`, read in 1 MiB blocks."""
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def read_csv_text(path):
    """Read a CSV with every column as text (utf-8-sig, no NA parsing), strip the column names and every cell; returns the DataFrame."""
    df = pd.read_csv(path, dtype=str, na_filter=False, encoding="utf-8-sig")
    df.columns = [c.strip() for c in df.columns]
    return df.apply(lambda s: s.str.strip())


def inventory():
    """Scan FASTQ_DIR for files matching FASTQ_PATTERN; returns (DataFrame with one row per sample: sample, mfid, fastq_r1/fastq_r2 absolute paths,
    bytes_r1/bytes_r2) and the list of .fastq.gz / .fq.gz names that did not match."""
    rows, odd = {}, []
    for name in sorted(os.listdir(FASTQ_DIR)):
        m = FASTQ_PATTERN.match(name)
        if not m:
            if name.endswith((".fastq.gz", ".fq.gz")):
                odd.append(name)
            continue
        row = rows.setdefault(m["batch"], {"sample": m["batch"], "mfid": m["mfid"]})
        row[f"fastq_r{m['read']}"] = os.path.abspath(os.path.join(FASTQ_DIR, name))
        row[f"bytes_r{m['read']}"] = os.path.getsize(os.path.join(FASTQ_DIR, name))
    return pd.DataFrame(rows.values()), odd


def main():
    """Join FASTQ inventory -> MFID -> patient, copy the metadata with checksums, write table/codebook/report.

    Steps
    1. Inventory FASTQ pairs; MFID = the MF#### prefix of the file name (cross-checked against relabund_map).
    2. UPF_map gives patient (STUDYIDCODE), time point and stool date per MFID.
    3. Master table gives the patient columns; the FFQ table marks has_ffq.
    4. Every patient's Pitts_cohort must be one of EXPECTED_PITTS_COHORTS (stop otherwise).
    5. Copy the four source files to metadata/raw with SHA-256; write upmc_samples.tsv, codebook, report.
    """
    for p in [FASTQ_DIR] + [os.path.join(META_DIR, f) for f in FILES.values()]:
        if not os.path.exists(p):
            sys.exit(f"{p} not found")
    os.makedirs(RAW_DIR, exist_ok=True)
    os.makedirs(OUT_DIR, exist_ok=True)

    fq, odd = inventory()
    if fq.empty:
        sys.exit(f"no FASTQ pairs matching the pattern in {FASTQ_DIR}")
    relab = read_csv_text(os.path.join(META_DIR, FILES["relabund"]))
    upf = read_csv_text(os.path.join(META_DIR, FILES["upf_map"]))
    master = read_csv_text(os.path.join(META_DIR, FILES["master"]))
    ffq = read_csv_text(os.path.join(META_DIR, FILES["ffq"]))

    # 1. cross-check MFID against relabund_map (file name -> MFID)
    rmap = relab.set_index("files")["MFID"] if "files" in relab.columns else pd.Series(dtype=str)
    fq["mfid_relabund"] = fq["fastq_r1"].map(lambda p: rmap.get(os.path.basename(p), ""))
    mismatch = fq[(fq["mfid_relabund"] != "") & (fq["mfid_relabund"] != fq["mfid"])]

    # 2. stool sample metadata
    upf = upf.rename(columns={"STUDYIDCODE": "studyidcode", "TimePoint": "timepoint", "Stool_Date": "stool_date"})
    upf["timepoint"] = upf["timepoint"].str.replace("sample", "Sample").str.strip()
    table = fq.merge(upf[["MFID", "studyidcode", "timepoint", "stool_date"]].rename(columns={"MFID": "mfid"}), on="mfid", how="left")
    no_map = table[table["studyidcode"].isna()]
    table["studyidcode"] = table["studyidcode"].fillna("")

    # 3. patient columns, FFQ flag
    master = master.rename(columns={"STUDYIDCODE": "studyidcode"})
    if master["studyidcode"].duplicated().any():
        sys.exit("duplicate STUDYIDCODE in the master table")
    table = table.merge(master, on="studyidcode", how="left")
    # the FFQ table lists patients whether or not a questionnaire was returned: a patient "has FFQ" only if the
    # NOVA-4 share is present (pct_NOVA_4, Total_Energy and Total_Fiber are populated together)
    ffq = ffq.rename(columns={"STUDYIDCODE": "studyidcode"})
    ffq_cols = [c for c in FFQ_COLS if c in ffq.columns]
    if ffq_cols:
        ffq = ffq[["studyidcode"] + ffq_cols].drop_duplicates("studyidcode")
        ffq = ffq.rename(columns={c: f"ffq_{c}" for c in ffq_cols})
        table = table.merge(ffq, on="studyidcode", how="left")
    nova = table.get("ffq_pct_NOVA_4", pd.Series("", index=table.index)).fillna("").astype(str).str.strip()
    table["has_ffq"] = ~nova.str.upper().isin({"", "NA", "N_A", "N/A", "NAN", "NULL"})
    no_master = table[(table["studyidcode"] != "") & table["Pitts_cohort"].isna()]

    # 4. cohort check
    cohorts = table["Pitts_cohort"].dropna().value_counts()
    unexpected = [c for c in cohorts.index if c not in EXPECTED_PITTS_COHORTS]
    if unexpected:
        sys.exit(f"patients from unexpected cohorts in {FASTQ_DIR}: {unexpected} - check EXPECTED_PITTS_COHORTS")

    # 5. outputs
    for f in FILES.values():
        shutil.copy(os.path.join(META_DIR, f), os.path.join(RAW_DIR, f))
    with open(os.path.join(RAW_DIR, "checksums.sha256"), "w") as fh:
        for f in FILES.values():
            fh.write(f"{sha256(os.path.join(RAW_DIR, f))}  {f}\n")
    with open(os.path.join(RAW_DIR, "provenance.md"), "w") as fh:
        fh.write(f"# UPMC {COHORT} inputs\n\nMetadata copied by scp/{STEP}/main.py on {pd.Timestamp.now():%Y-%m-%d} from `{META_DIR}` "
                 f"(checksums in checksums.sha256). FASTQ files are not copied; `upmc_samples.tsv` holds their absolute paths under `{FASTQ_DIR}`.\n")
    for c in ("bytes_r1", "bytes_r2"):
        table[c] = table[c].fillna(0).astype(int)
    table = table.fillna("").astype(str)
    front = ["sample", "mfid", "studyidcode", "timepoint", "stool_date", "has_ffq", "Pitts_cohort", "fastq_r1", "fastq_r2", "bytes_r1", "bytes_r2"]
    table = table[front + [c for c in table.columns if c not in front]].sort_values(["studyidcode", "timepoint", "sample"]).reset_index(drop=True)
    out_path = os.path.join(OUT_DIR, "upmc_samples.tsv")
    table.to_csv(out_path, sep="\t", index=False, quoting=csv.QUOTE_NONE, escapechar="\\")
    n_populated, n_empty = write_variable_codebook(
        table.drop(columns=["fastq_r1", "fastq_r2"]), os.path.join(OUT_DIR, "variable_codebook.md"),
        os.path.join(OUT_DIR, "variable_codebook.csv"), title=f"UPMC {COHORT} registered samples - codebook",
        subset=table["timepoint"].eq("Sample1#"), subset_label="time point 1")

    per_patient = table[table["studyidcode"] != ""].groupby("studyidcode").size()
    gb = (table["bytes_r1"].astype(int) + table["bytes_r2"].astype(int)).sum() / 1e9
    def vc(col, n=10):
        """Top-`n` value counts of `table[col]` (blank shown as '(blank)') formatted as 'value n, ...' for the report."""
        s = table[col].replace("", "(blank)").value_counts().head(n)
        return ", ".join(f"{k} {v:,}" for k, v in s.items())
    pat = table.drop_duplicates("studyidcode")
    pat = pat[pat["studyidcode"] != ""]
    def pvc(col, n=8):
        """Top-`n` value counts of `pat[col]` (one row per patient; blank shown as '(blank)') formatted as 'value n, ...' for the report."""
        s = pat[col].replace("", "(blank)").value_counts().head(n)
        return ", ".join(f"{k} {v:,}" for k, v in s.items())
    lines = [
        f"# UPMC {COHORT} step 1 - registered inputs",
        "",
        "| | n |",
        "|---|---|",
        f"| FASTQ pairs | {len(table):,} ({gb:,.1f} GB) |",
        f"| MFIDs found in UPF_map | {int((table['studyidcode'] != '').sum()):,} |",
        f"| samples without stool metadata | {len(no_map):,} |",
        f"| samples whose patient is missing from the master table | {len(no_master):,} |",
        f"| MFID disagreements file name vs relabund_map | {len(mismatch):,} |",
        f"| FASTQ files not matching the naming pattern | {len(odd):,} |",
        f"| patients | {len(per_patient):,}; samples per patient median {per_patient.median():.0f}, max {per_patient.max()} |",
        f"| patients with FFQ (NOVA/fiber) | {int(pat['has_ffq'].eq('True').sum()):,} |",
        "",
        "## Samples",
        "| field | values |",
        "|---|---|",
        f"| timepoint | {vc('timepoint', 12)} |",
        f"| Pitts_cohort | {vc('Pitts_cohort')} |",
        "",
        "## Patients (one row each)",
        "| field | values |",
        "|---|---|",
    ] + [f"| {col} | {pvc(col)} |" for col in ["Pitts_cohort", "Sex", "Stage", "Rx_primary", "Response_12_months", "Response_24_months",
                                              "Prog_event", "Death_event", "PPI_H2RA_use", "Abx_use_3Mprior_C1D1", "irAE_dichot"] if col in pat.columns] + [
        "",
        f"PFS_days numeric for {int(pd.to_numeric(pat['PFS_days'], errors='coerce').notna().sum()):,} patients; "
        f"ADI_national_score numeric for {int(pd.to_numeric(pat['ADI_national_score'], errors='coerce').notna().sum()):,}; "
        f"SDI_Score numeric for {int(pd.to_numeric(pat['SDI_Score'], errors='coerce').notna().sum()):,}; "
        f"Age_at_Rx_start numeric for {int(pd.to_numeric(pat['Age_at_Rx_start'], errors='coerce').notna().sum()):,}.",
        "",
        f"- variables with data: {n_populated}; empty: {n_empty}",
        "",
        "## Outputs",
        f"- {os.path.abspath(out_path)}",
        f"- {os.path.abspath(RAW_DIR)}/",
    ]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"samples={len(table)} patients={len(per_patient)} no_map={len(no_map)} no_master={len(no_master)} "
          f"ffq_patients={int(pat['has_ffq'].eq('True').sum())} -> {out_path}")


if __name__ == "__main__":
    main()
