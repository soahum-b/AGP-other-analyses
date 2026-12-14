#!/usr/bin/env python3
"""
UPMC step 6: one sample per patient - the baseline stool.

Rule (applied to the harmonised table - step 5.2 by default - which has a stool date and the primary regimen's start date for every sample)
  1. Runs of the same stool (same MFID sequenced more than once: `P<n>` / `Repeat` file tags) are collapsed to one
     representative run = the run with the most read pairs (step 2); the others are listed in `alternate_runs`.
  2. The patient's earliest stool = minimum stool_date (ties: lowest time_point_n, then sample_id).
  3. Baseline = the earliest stool if it was collected at or before the start of the primary regimen
     (days_from_rx_start <= 0). Patients whose earliest stool is after treatment start have NO baseline under this
     rule and are listed as dropped with their days_from_rx_start. Because the time-point labels (`Sample<n>#`)
     count stools from enrolment, not from treatment start, `Sample1#` is not used as a baseline label.
  The table also carries window flags (earliest stool within 7/14/30/60/90 days after start) so that a relaxed
  'early on-treatment' baseline can be chosen as a documented later decision without re-running this step.

Inputs   ../../metadata/2026-12-13-5.2-responder-adjudicated/harmonised_metadata.tsv  (default; env UPMC_HARMONISED overrides)
Outputs  ../../metadata/<step>/baseline_sample.tsv   one row per patient (kept and dropped; patient-level: cluster only)
         ../../metadata/<step>/baseline_sample_ids.txt  sample_id of the kept baseline samples (strict rule)
         ../../metadata/<step>/{report.md, variable_codebook.md, variable_codebook.csv, commands.sh}
Run      cd UPMC-<cohort>-analysis/scp/2026-12-13-6-baseline-sample
         /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py
"""

import csv
import os
import sys

import pandas as pd

# ---- COHORT block ----
COHORT = "advanced"
# ----------------------

STEP = os.path.basename(os.getcwd())
sys.path.insert(0, "../lib")
try:
    from codebook.main import write_variable_codebook
except ModuleNotFoundError:
    sys.exit(f"../lib/codebook/main.py not found - create the symlink scp/lib -> ../../lib and run from scp/{STEP}")

# Input table: step 5.2 (PI-adjudicated responder) by default since 2026-12-13; override with the environment variable
# UPMC_HARMONISED=<path> (e.g. the step-5 table) - the path used is recorded in the report.
STEP5 = os.environ.get("UPMC_HARMONISED", "../../metadata/2026-12-13-5.2-responder-adjudicated/harmonised_metadata.tsv")
OUT_DIR = f"../../metadata/{STEP}"
WINDOWS = [0, 7, 14, 30, 60, 90]


def main():
    """Read the harmonised table (STEP5), collapse re-sequenced MFIDs to the run with most read pairs, take the earliest stool per patient, flag
    baseline_strict (<= 0 d from regimen start) and the within_<w>d windows, and write baseline_sample.tsv, baseline_sample_ids.txt, the codebook,
    report.md and commands.sh under OUT_DIR. Exits if the input is missing or any sample lacks days_from_rx_start."""
    if not os.path.exists(STEP5):
        sys.exit(f"{STEP5} not found - run step 5 / 5.2 first or set UPMC_HARMONISED")
    os.makedirs(OUT_DIR, exist_ok=True)
    h = pd.read_csv(STEP5, sep="\t", dtype=str, na_filter=False)
    h["read_pairs_n"] = pd.to_numeric(h["read_pairs"], errors="coerce").fillna(0)
    h["days_n"] = pd.to_numeric(h["days_from_rx_start"], errors="coerce")
    h["tp_n"] = pd.to_numeric(h["time_point_n"], errors="coerce").fillna(99)
    if h["days_n"].isna().any():
        sys.exit("days_from_rx_start missing for some samples - the rule needs a date for every sample")

    # 1. representative run per stool (MFID)
    h = h.sort_values(["mfid", "read_pairs_n", "sample_id"], ascending=[True, False, True])
    rep = h.drop_duplicates("mfid").copy()
    alt = h[h.duplicated("mfid")].groupby("mfid")["sample_id"].apply(lambda s: ";".join(sorted(s)))
    rep["alternate_runs"] = rep["mfid"].map(alt).fillna("")
    n_runs_collapsed = int(len(h) - len(rep))

    # 2. earliest stool per patient
    rep = rep.sort_values(["patient_id", "stool_date", "tp_n", "sample_id"])
    first = rep.drop_duplicates("patient_id").copy()
    first["n_stools_of_patient"] = first["patient_id"].map(rep.groupby("patient_id").size()).astype(str)
    first["earliest_is_time_point_1"] = (first["time_point_n"] == "1").map({True: "1", False: "0"})

    # 3. strict rule + windows
    first["baseline_strict"] = (first["days_n"] <= 0).map({True: "1", False: "0"})
    for w in WINDOWS[1:]:
        first[f"within_{w}d"] = (first["days_n"] <= w).map({True: "1", False: "0"})
    first["drop_reason"] = first["days_n"].map(lambda d: "" if d <= 0 else f"earliest stool {int(d)} d after start of primary regimen")

    keep_cols = ["patient_id", "sample_id", "mfid", "cohort", "setting", "time_point", "time_point_n", "stool_date", "rx_start_date",
                 "days_from_rx_start", "baseline_strict", "drop_reason"] + [f"within_{w}d" for w in WINDOWS[1:]] + [
                 "earliest_is_time_point_1", "n_stools_of_patient", "n_samples_of_patient", "n_runs_of_mfid", "alternate_runs",
                 "seq_batch", "read_pairs", "host_rate_pct", "bowtie2_pct_aligned", "ogus_detected", "pct_gg2_assigned",
                 "treatment", "treatment_detail", "source_cohort_label", "responder", "responder_definition", "response_12m", "response_24m",
                 "pfs_days", "pfs_event", "os_days", "os_event", "age", "sex", "stage", "abx_3m_prior", "ppi_h2ra", "irae_any",
                 "adi_national", "sdi", "has_ffq", "ffq_pct_nova4", "ffq_nova4_group_10", "ffq_nova4_group_30"]
    out = first[keep_cols].reset_index(drop=True)
    out_path = os.path.join(OUT_DIR, "baseline_sample.tsv")
    out.to_csv(out_path, sep="\t", index=False, quoting=csv.QUOTE_NONE, escapechar="\\")
    kept = out[out["baseline_strict"] == "1"]
    with open(os.path.join(OUT_DIR, "baseline_sample_ids.txt"), "w") as fh:
        fh.write("\n".join(kept["sample_id"]) + ("\n" if len(kept) else ""))
    id_cols = ["patient_id", "sample_id", "mfid", "stool_date", "rx_start_date", "alternate_runs"]   # identifiers/dates: not in the count codebook
    write_variable_codebook(out.drop(columns=id_cols), os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
                            title=f"UPMC {COHORT} baseline sample per patient - codebook", subset=out["baseline_strict"].eq("1"), subset_label="baseline (strict)")

    # report
    def avail(frame):
        """Counts of patients in `frame` with a responder label, PFS days, OS days and an FFQ (dict)."""
        return {"responder": int((frame["responder"] != "").sum()), "pfs": int((frame["pfs_days"] != "").sum()),
                "os": int((frame["os_days"] != "").sum()), "ffq": int((frame["has_ffq"] == "1").sum())}
    d = first["days_n"]
    lines = [f"# UPMC {COHORT} step 6 - baseline sample per patient", "",
             "Rule: one representative run per stool (most read pairs when the same MFID was sequenced more than once), the earliest stool per patient, "
             "kept as baseline only if collected at or before the start of the primary regimen (days_from_rx_start <= 0). "
             f"Details in the docstring of `scp/{STEP}/main.py`. Input table: `{os.path.abspath(STEP5)}` "
             f"(responder_definition: {h['responder_definition'].iloc[0]}).", "",
             "| | n |", "|---|---|",
             f"| samples in the input table | {len(h):,} |",
             f"| runs collapsed as re-sequencing of the same stool | {n_runs_collapsed:,} ({int((rep['alternate_runs'] != '').sum())} stools with >1 run) |",
             f"| distinct stools | {len(rep):,} |",
             f"| patients | {len(first):,} |",
             f"| patients kept (earliest stool <= 0 d) | {len(kept):,} |",
             f"| patients dropped (earliest stool after treatment start) | {int((out['baseline_strict'] == '0').sum()):,} |",
             f"| patients whose earliest stool is time point 1 | {int((first['earliest_is_time_point_1'] == '1').sum()):,} |", "",
             "## Earliest stool per patient - days from start of the primary regimen", "",
             f"median {d.median():.0f} d, IQR {d.quantile(.25):.0f}-{d.quantile(.75):.0f}, range {d.min():.0f} to {d.max():.0f}; "
             f"{int((d < -30).sum())} patients more than 30 d before start.", "",
             "| earliest stool within | patients | with responder | with PFS | with OS | with FFQ |", "|---|---|---|---|---|---|"]
    for w in WINDOWS:
        sub = first[first["days_n"] <= w]
        a = avail(sub)
        label = "<= 0 d (strict baseline, kept)" if w == 0 else f"<= {w} d after start"
        lines.append(f"| {label} | {len(sub)} | {a['responder']} | {a['pfs']} | {a['os']} | {a['ffq']} |")
    a = avail(first)
    lines.append(f"| any time (all patients) | {len(first)} | {a['responder']} | {a['pfs']} | {a['os']} | {a['ffq']} |")
    lines += ["", "## Time point of the kept baseline samples", "", "| time_point | n |", "|---|---|"]
    for k, v in kept["time_point"].value_counts().items():
        lines.append(f"| {k} | {v} |")
    lines += ["", "## Time point of the earliest stool, all patients", "", "| time_point | n patients | n kept (<= 0 d) |", "|---|---|---|"]
    for k, g in first.groupby("time_point", sort=False):
        lines.append(f"| {k} | {len(g)} | {int((g['baseline_strict'] == '1').sum())} |")
    lines += ["", "## Kept baseline patients - response / outcome / diet availability", "", "| field | n |", "|---|---|",
              f"| responder defined ({kept['responder_definition'].iloc[0] if len(kept) else '-'}) | {avail(kept)['responder']} |",
              f"| PFS days + event | {avail(kept)['pfs']} |", f"| OS days + event | {avail(kept)['os']} |", f"| FFQ (NOVA-4 share) | {avail(kept)['ffq']} |",
              f"| treatment | " + ", ".join(f"{k} {v}" for k, v in kept["treatment"].value_counts().items()) + " |",
              f"| seq_batch | " + ", ".join(f"{k} {v}" for k, v in kept["seq_batch"].value_counts().items()) + " |", "",
              "## Note for the lead", "",
              f"Under the strict rule only {len(kept)} of {len(first)} patients have a pre-treatment stool. The step-5 timing table shows that the first "
              "stool of most patients was collected in the first weeks after the start of therapy and that patients with EXIS/CMP study codes were "
              "enrolled months to years into treatment. Choosing a relaxed window (the `within_<n>d` columns above) is a project decision to be recorded "
              "in the README decisions table; this step does not make it.", "",
              "## Outputs", f"- {os.path.abspath(out_path)} (patient-level; stays on the cluster)",
              f"- {os.path.abspath(OUT_DIR)}/baseline_sample_ids.txt, variable_codebook.md, variable_codebook.csv"]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    with open(os.path.join(OUT_DIR, "commands.sh"), "w") as fh:
        fh.write(f"cd {os.getcwd()}\n{sys.executable} main.py\n")
    print(f"patients={len(first)} kept_strict={len(kept)} collapsed_runs={n_runs_collapsed} windows=" +
          str({w: int((d <= w).sum()) for w in WINDOWS}))


if __name__ == "__main__":
    main()
