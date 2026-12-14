#!/usr/bin/env python3
"""
PRIMM step 6: one sample per patient - the baseline run.

The deposited metadata (step 1 / step 5) carries no patient identifier, time point or collection date, so neither the
'earliest stool per patient' nor the 'at or before treatment start' part of the shared rule can be evaluated. This step
therefore keeps every run and records the assumption under which it is a baseline: one run = one patient's baseline
stool. The assumption is taken from the structure of the deposit (161 runs, no repeated identifiers), NOT from the
publication; the resulting counts are provisional until a patient/time-point table is obtained.

Inputs   ../../metadata/2026-12-13-5-harmonised-metadata/harmonised_metadata.tsv
Outputs  ../../metadata/<step>/baseline_sample.tsv, baseline_sample_ids.txt, report.md, variable_codebook.{md,csv}, commands.sh
Run      cd PRIMM-analysis/scp/2026-12-13-6-baseline-sample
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

STEP5 = "../../metadata/2026-12-13-5-harmonised-metadata/harmonised_metadata.tsv"
OUT_DIR = f"../../metadata/{STEP}"


def main():
    """Read the step-5 harmonised table, keep every run as one assumed patient (patient_id = sample_id, baseline_strict = ''), and write
    baseline_sample.tsv, baseline_sample_ids.txt, the codebook, report.md and commands.sh under OUT_DIR. Exits if the step-5 table is missing."""
    if not os.path.exists(STEP5):
        sys.exit(f"{STEP5} not found - run step 5 first")
    os.makedirs(OUT_DIR, exist_ok=True)
    h = pd.read_csv(STEP5, sep="\t", dtype=str, na_filter=False)
    dup_runs = int(h["sample_id"].duplicated().sum())
    dup_exp = int(h["ena_experiment"].duplicated().sum())
    out = h.copy()
    out["patient_id"] = out["sample_id"]
    out["patient_id_assumed"] = "1"
    out["baseline_rule"] = "all runs kept: no patient id / time point / date in the deposit (one run = one patient assumed)"
    out["baseline_strict"] = ""      # cannot be evaluated
    cols = ["patient_id", "patient_id_assumed", "sample_id", "ena_run", "ena_experiment", "cohort", "country", "baseline_rule", "baseline_strict",
            "time_point", "stool_date", "days_from_rx_start", "read_pairs", "host_rate_pct", "bowtie2_pct_aligned", "ogus_detected", "pct_gg2_assigned",
            "treatment", "treatment_detail", "ctla4_use", "responder", "responder_definition", "responder_pfs360", "pfs_days", "pfs_event",
            "os_days", "os_event", "age", "sex", "bmi", "abx_3m_prior", "ppi_h2ra", "has_ffq", "ffq_pct_nova4"]
    out = out[cols]
    out_path = os.path.join(OUT_DIR, "baseline_sample.tsv")
    out.to_csv(out_path, sep="\t", index=False, quoting=csv.QUOTE_NONE, escapechar="\\")
    with open(os.path.join(OUT_DIR, "baseline_sample_ids.txt"), "w") as fh:
        fh.write("\n".join(out["sample_id"]) + "\n")
    write_variable_codebook(out, os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
                            title="PRIMM baseline sample per patient - codebook")
    xt = pd.crosstab(out["cohort"], out["treatment"])
    lines = ["# PRIMM step 6 - baseline sample per patient", "",
             "Rule: the shared rule (earliest stool per patient at or before treatment start) cannot be evaluated - the deposit has no patient "
             "identifier, time point or collection date. All runs are kept under the assumption one run = one patient's baseline stool "
             "(provisional; see docstring).", "",
             "| | n |", "|---|---|", f"| runs in step 5 | {len(h)} |", f"| duplicated run accessions | {dup_runs} |",
             f"| duplicated experiment accessions | {dup_exp} |", f"| patients (assumed = runs) kept | {len(out)} |", "| dropped | 0 |", "",
             "## Time-point distribution of kept samples", "", "Not available: the deposit has no time-point field (all 161 empty).", "",
             "## Kept patients - response / outcome / diet availability", "", "| field | n |", "|---|---|",
             f"| responder (Study_Clin_Response) | {int((out['responder'] != '').sum())} |",
             f"| responder_pfs360 (PFS_Response_at_360) | {int((out['responder_pfs360'] != '').sum())} |",
             f"| PFS days + event | {int((out['pfs_days'] != '').sum())} |", f"| OS days + event | {int((out['os_days'] != '').sum())} |",
             f"| FFQ / UPF | {int((out['has_ffq'] == '1').sum())} |",
             f"| treatment | " + ", ".join(f"{k} {v}" for k, v in out["treatment"].value_counts().items()) + " |", "",
             "## Treatment by cohort", "", "| cohort | " + " | ".join(xt.columns) + " |", "|---|" + "---|" * len(xt.columns)]
    lines += [f"| {i} | " + " | ".join(str(v) for v in r.values) + " |" for i, r in xt.iterrows()]
    lines += ["", "## Outputs", f"- {os.path.abspath(out_path)}", f"- {os.path.abspath(OUT_DIR)}/baseline_sample_ids.txt, variable_codebook.md, variable_codebook.csv"]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    with open(os.path.join(OUT_DIR, "commands.sh"), "w") as fh:
        fh.write(f"cd {os.getcwd()}\n{sys.executable} main.py\n")
    print(f"runs={len(h)} kept={len(out)} dup_runs={dup_runs}")


if __name__ == "__main__":
    main()
