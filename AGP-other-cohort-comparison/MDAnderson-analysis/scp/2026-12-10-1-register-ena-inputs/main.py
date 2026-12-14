#!/usr/bin/env python3
"""
MD Anderson step 1: register the public inputs - ENA run tables and BioSample attributes.

Three BioProjects hold the MD Anderson melanoma microbiome data: PRJEB22893 (25 WGS runs,
Gopalakrishnan 2018; already on disk), PRJEB22894 (the 2018 16S deposit) and PRJNA770295
(Spencer 2021: 16S V4 and metagenomes for the patients, plus the mouse experiments). This step
asks the ENA portal API for every run of the three projects, keeps the human samples, fetches
each human BioSample's attribute list (treatment, response-related fields, stage, BMI category,
fiber and dietary-screener values, ...), marks the runs whose FASTQ files already exist on disk,
and identifies samples with both 16S and WGS data (the calibration set for the 16S-vs-shotgun
comparison). Nothing is downloaded beyond the tables; FASTQ download is step 2.

Inputs   ENA portal API (https://www.ebi.ac.uk/ena/portal/api/) and ENA browser XML for BioSamples
         /ix1/ddavar/Public_Data/MDAnderson/raw_fastqs/<ERR>_{1,2}.fastq.gz  (read-only, existing WGS)
Outputs  ../../metadata/raw/<step>/ena_read_run_<project>.tsv       raw API responses, with checksums.sha256
         ../../metadata/raw/<step>/biosample_attributes.tsv        sample_accession, tag, value (long format, as served)
         ../../metadata/<step>/mda_runs.tsv                        one row per human run: project, run, sample, strategy, instrument, reads, bytes, fastq URLs, on_disk, local paths
         ../../metadata/<step>/mda_samples.tsv                     one row per human BioSample: attributes as columns + n_16s_runs, n_wgs_runs, has_both
         ../../metadata/<step>/{variable_codebook.md, variable_codebook.csv, report.md}
Run      cd MDAnderson-analysis/scp/2026-12-10-1-register-ena-inputs
         /ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python main.py      (needs internet: run on the interactive node, not in a batch job)
"""

import csv
import hashlib
import os
import re
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET

import pandas as pd

STEP = os.path.basename(os.getcwd())
sys.path.insert(0, "../lib")
try:
    from codebook.main import write_variable_codebook
except ModuleNotFoundError:
    sys.exit(f"../lib/codebook/main.py not found - create the symlink scp/lib -> ../../lib and run from scp/{STEP}")

PROJECTS = ["PRJEB22893", "PRJEB22894", "PRJNA770295"]
ON_DISK = os.environ.get("MDA_FASTQ_DIR", "/ix1/ddavar/Public_Data/MDAnderson/raw_fastqs")
ENA_API = os.environ.get("ENA_API", "https://www.ebi.ac.uk/ena/portal/api/filereport")
ENA_XML = os.environ.get("ENA_XML", "https://www.ebi.ac.uk/ena/browser/api/xml/")
RAW_DIR = f"../../metadata/raw/{STEP}"
OUT_DIR = f"../../metadata/{STEP}"
RUN_FIELDS = ["run_accession", "sample_accession", "secondary_sample_accession", "experiment_accession", "library_strategy",
              "library_source", "library_layout", "instrument_model", "read_count", "base_count", "fastq_bytes", "fastq_ftp",
              "fastq_md5", "sample_alias", "sample_title", "library_name", "first_public"]


def fetch(url, retries=8):
    """GET with retries and growing back-off: the ENA browser API intermittently stalls for minutes."""
    for i in range(retries):
        try:
            with urllib.request.urlopen(url, timeout=180) as r:
                return r.read().decode()
        except Exception as e:
            if i == retries - 1:
                raise
            time.sleep(min(300, 15 * 2 ** i))


def sha256(path):
    """Hex SHA-256 digest of the file at `path`, read in 1 MiB blocks."""
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


ENA_SEARCH = os.environ.get("ENA_SEARCH", "https://www.ebi.ac.uk/ena/portal/api/search")


def run_table(project, attempts=4):
    """ENA read_run report for one project, saved raw and returned as a DataFrame (all text).

    The portal occasionally returns a truncated table without an error (2026-12-11: 22 of 25 PRJEB22893 runs), so the
    run list is fetched twice through different endpoints (filereport by accession; search by study_accession) and
    accepted only when the two sets of run accessions agree; otherwise both are fetched again.
    """
    url = f"{ENA_API}?accession={project}&result=read_run&fields={','.join(RUN_FIELDS)}&format=tsv&limit=0"
    check = f"{ENA_SEARCH}?result=read_run&query=study_accession%3D{project}&fields=run_accession&format=tsv&limit=0"
    for attempt in range(attempts):
        text = fetch(url)
        runs_a = {l.split("\t")[0] for l in text.strip().split("\n")[1:] if l.strip()}
        runs_b = {l.strip() for l in fetch(check).strip().split("\n")[1:] if l.strip()}
        if runs_a and runs_a == runs_b:
            break
        print(f"  {project}: run lists disagree ({len(runs_a)} vs {len(runs_b)}), retrying", flush=True)
        time.sleep(30 * (attempt + 1))
    else:
        sys.exit(f"{project}: ENA run lists still disagree after {attempts} attempts - try later")
    path = os.path.join(RAW_DIR, f"ena_read_run_{project}.tsv")
    with open(path, "w") as fh:
        fh.write(text)
    df = pd.read_csv(path, sep="\t", dtype=str, na_filter=False, quoting=csv.QUOTE_NONE)
    df.insert(0, "project", project)
    return df



NCBI_EFETCH = os.environ.get("NCBI_EFETCH", "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=biosample&retmode=xml&id=")


def _parse_ncbi(xml, wanted):
    """NCBI BioSample XML -> rows; matches each <BioSample> to one of the requested accessions by any of its Ids."""
    rows, seen = [], set()
    root = ET.fromstring(xml)
    for bs in root.iter("BioSample"):
        ids = {bs.get("accession", "")} | {e.text.strip() for e in bs.iter("Id") if e.text}
        match = next((a for a in wanted if a in ids), bs.get("accession", ""))
        seen.add(match)
        for attr in bs.iter("Attribute"):
            tag = (attr.get("harmonized_name") or attr.get("attribute_name") or "").strip()
            val = (attr.text or "").strip()
            if tag:
                rows.append({"sample_accession": match, "tag": tag, "value": val})
                if attr.get("attribute_name") and attr.get("harmonized_name") and attr.get("attribute_name") != attr.get("harmonized_name"):
                    rows.append({"sample_accession": match, "tag": "_raw_name:" + attr.get("harmonized_name"), "value": attr.get("attribute_name")})
    return rows, seen


def _parse_ena(xml, wanted):
    """Parse ENA sample XML into (rows, seen): rows = {sample_accession, tag, value} dicts for every SAMPLE_ATTRIBUTE, with the accession matched to
    `wanted` through the sample's primary / secondary / external ids; seen = the accessions found."""
    rows, seen = [], set()
    root = ET.fromstring(xml)
    for sample in root.iter("SAMPLE"):
        ids = {sample.get("accession", "")} | {e.text.strip() for e in sample.iter("PRIMARY_ID") if e.text} | \
              {e.text.strip() for e in sample.iter("SECONDARY_ID") if e.text} | {e.text.strip() for e in sample.iter("EXTERNAL_ID") if e.text}
        match = next((a for a in wanted if a in ids), sample.get("accession", ""))
        seen.add(match)
        for attr in sample.iter("SAMPLE_ATTRIBUTE"):
            tag = attr.findtext("TAG", "").strip(); val = attr.findtext("VALUE", "").strip()
            if tag:
                rows.append({"sample_accession": match, "tag": tag, "value": val})
    return rows, seen


def biosample_attributes(sample_accessions, chunk=100):
    """Long table (sample_accession, tag, value) of every BioSample's attributes.

    Source: NCBI BioSample (efetch, batches of `chunk` accessions; ENA- and NCBI-registered samples are both mirrored
    there) - the ENA browser XML endpoint stalled for minutes on 2026-12-11, so it is the fallback, not the primary.
    Each batch's XML is cached under metadata/raw/<step>/biosample_xml so an interrupted run resumes. Tags use NCBI's
    harmonized name when one exists; the submitter's original name is kept as `_raw_name:<harmonized>` rows.
    """
    cache = os.path.join(RAW_DIR, "biosample_xml")
    os.makedirs(cache, exist_ok=True)
    rows, accs, sources = [], list(sample_accessions), set()
    for k in range(0, len(accs), chunk):
        part = accs[k:k + chunk]
        path = os.path.join(cache, f"{part[0]}_{part[-1]}.xml")
        if os.path.exists(path) and os.path.getsize(path) > 0:
            xml = open(path).read()
        else:
            try:
                xml = fetch(NCBI_EFETCH + ",".join(part), retries=4)
                time.sleep(0.5)
            except Exception as e:
                print(f"  NCBI efetch failed ({e}); trying ENA XML", flush=True)
                xml = fetch(f"{ENA_XML}{','.join(part)}")
            with open(path, "w") as fh:
                fh.write(xml)
        if "<BioSampleSet" in xml[:500] or "<BioSample " in xml[:500]:
            r, seen = _parse_ncbi(xml, part); sources.add("ncbi")
        else:
            r, seen = _parse_ena(xml, part); sources.add("ena")
        rows += r
        for a in part:
            if a not in seen:
                rows.append({"sample_accession": a, "tag": "_not_returned", "value": "1"})
        print(f"  {min(k + chunk, len(accs))}/{len(accs)} BioSamples", flush=True)
    with open(os.path.join(RAW_DIR, "biosample_source.txt"), "w") as fh:
        fh.write("attribute source(s): " + ", ".join(sorted(sources)) + "\n")
    return pd.DataFrame(rows, columns=["sample_accession", "tag", "value"])


def main():
    """Harvest, filter to human, flag on-disk runs, identify dual-assay samples, write tables and report.

    Steps
    1. Run tables for the three projects (raw TSVs kept with checksums).
    2. Human runs = sample_title not mentioning mouse (PRJNA770295 mixes the two); every run of the two PRJEB projects is human.
    3. BioSample attributes for every human sample (one XML request each; cached in metadata/raw).
    4. Runs already on disk: <run>_1.fastq.gz and _2.fastq.gz in ON_DISK.
    5. Per-sample table: attributes pivoted to columns, run counts by strategy, has_both.
    6. Codebook (per-sample table) and report.
    """
    os.makedirs(RAW_DIR, exist_ok=True)
    os.makedirs(OUT_DIR, exist_ok=True)

    # 1-2. runs
    runs = pd.concat([run_table(p) for p in PROJECTS], ignore_index=True)
    runs["is_mouse"] = runs["sample_title"].str.contains("mouse", case=False) | runs["sample_alias"].str.match(r"^Mm\d")
    human = runs[~runs["is_mouse"]].copy()

    # 3. BioSample attributes (cached)
    attr_path = os.path.join(RAW_DIR, "biosample_attributes.tsv")
    if os.path.exists(attr_path):
        attrs = pd.read_csv(attr_path, sep="\t", dtype=str, na_filter=False, quoting=csv.QUOTE_NONE)
    else:
        print(f"fetching attributes for {human['sample_accession'].nunique():,} BioSamples ...", flush=True)
        attrs = biosample_attributes(sorted(human["sample_accession"].unique()))
        attrs.to_csv(attr_path, sep="\t", index=False, quoting=csv.QUOTE_NONE, escapechar="\\")
    with open(os.path.join(RAW_DIR, "checksums.sha256"), "w") as fh:
        for name in sorted(os.listdir(RAW_DIR)):
            if name.endswith(".tsv"):
                fh.write(f"{sha256(os.path.join(RAW_DIR, name))}  {name}\n")

    # 4. on disk
    def local(run, mate):
        """Absolute path of <ON_DISK>/<run>_<mate>.fastq.gz if the file exists, else ''."""
        p = os.path.join(ON_DISK, f"{run}_{mate}.fastq.gz")
        return os.path.abspath(p) if os.path.exists(p) else ""
    human["local_r1"] = human["run_accession"].map(lambda r: local(r, 1))
    human["local_r2"] = human["run_accession"].map(lambda r: local(r, 2))
    human["on_disk"] = (human["local_r1"] != "") & (human["local_r2"] != "")
    human["fastq_gb"] = human["fastq_bytes"].map(lambda s: sum(int(x) for x in s.split(";") if x) / 1e9 if s else 0.0).round(3)
    runs_out = human.drop(columns=["is_mouse"]).astype(str)
    runs_out.to_csv(os.path.join(OUT_DIR, "mda_runs.tsv"), sep="\t", index=False, quoting=csv.QUOTE_NONE, escapechar="\\")

    # 5. per-sample table
    wide = attrs.drop_duplicates(["sample_accession", "tag"]).pivot(index="sample_accession", columns="tag", values="value").fillna("")
    wide.columns = [re.sub(r"[^A-Za-z0-9_]+", "_", c).strip("_").lower() for c in wide.columns]
    counts = human.groupby(["sample_accession", "library_strategy"]).size().unstack(fill_value=0)
    samples = pd.DataFrame(index=sorted(human["sample_accession"].unique()))
    samples["project"] = human.groupby("sample_accession")["project"].agg(lambda s: ";".join(sorted(set(s))))
    samples["sample_alias"] = human.groupby("sample_accession")["sample_alias"].first()
    samples["n_16s_runs"] = counts.get("AMPLICON", pd.Series(0, index=counts.index)).reindex(samples.index).fillna(0).astype(int)
    samples["n_wgs_runs"] = counts.get("WGS", pd.Series(0, index=counts.index)).reindex(samples.index).fillna(0).astype(int)
    samples["has_both"] = (samples["n_16s_runs"] > 0) & (samples["n_wgs_runs"] > 0)
    samples = samples.join(wide, how="left").fillna("").reset_index().rename(columns={"index": "sample_accession"}).astype(str)
    samples.to_csv(os.path.join(OUT_DIR, "mda_samples.tsv"), sep="\t", index=False, quoting=csv.QUOTE_NONE, escapechar="\\")
    n_populated, n_empty = write_variable_codebook(
        samples, os.path.join(OUT_DIR, "variable_codebook.md"), os.path.join(OUT_DIR, "variable_codebook.csv"),
        title="MD Anderson registered BioSamples - codebook", subset=samples["has_both"].eq("True"), subset_label="16S + WGS")

    # 6. report
    by = human.groupby(["project", "library_strategy", "instrument_model"]).agg(runs=("run_accession", "size"), gb=("fastq_gb", "sum")).reset_index()
    # the same patient can appear under several BioSamples (one per assay); try the alias as the patient key
    alias_key = human["sample_alias"].str.replace(r"[._-]?(16S|WGS|MGX|SG|AMP)\w*$", "", regex=True, case=False)
    dual_alias = (human.assign(k=alias_key).groupby("k")["library_strategy"].nunique() > 1).sum()
    lines = [
        "# MD Anderson step 1 - registered ENA inputs",
        "",
        f"Projects: {', '.join(PROJECTS)}. Runs found: {len(runs):,}; human: {len(human):,}; mouse excluded: {int(runs['is_mouse'].sum()):,}.",
        "",
        "| project | strategy | instrument | runs | FASTQ GB |",
        "|---|---|---|---|---|",
    ] + [f"| {r.project} | {r.library_strategy} | {r.instrument_model} | {r.runs:,} | {r.gb:,.1f} |" for r in by.itertuples()] + [
        "",
        f"Runs already on disk ({ON_DISK}): {int(human['on_disk'].sum()):,} of {len(human):,}; to download: "
        f"{len(human) - int(human['on_disk'].sum()):,} runs, {human.loc[~human['on_disk'], 'fastq_gb'].sum():,.1f} GB.",
        "",
        f"Human BioSamples: {len(samples):,}; with both 16S and WGS runs under the same BioSample: {int(samples['has_both'].eq('True').sum()):,}; "
        f"sample aliases that appear with more than one strategy (patient-level dual assay, heuristic): {int(dual_alias):,}.",
        f"BioSample attribute tags harvested: {attrs['tag'].nunique():,} (see the codebook for their values).",
        "",
        f"- variables with data: {n_populated}; empty: {n_empty}",
        "",
        "## Outputs",
        f"- {os.path.abspath(os.path.join(OUT_DIR, 'mda_runs.tsv'))}",
        f"- {os.path.abspath(os.path.join(OUT_DIR, 'mda_samples.tsv'))}",
        f"- {os.path.abspath(RAW_DIR)}/ (ENA tables, BioSample attributes, checksums)",
    ]
    with open(os.path.join(OUT_DIR, "report.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"runs={len(runs)} human={len(human)} on_disk={int(human['on_disk'].sum())} samples={len(samples)} "
          f"has_both={int(samples['has_both'].eq('True').sum())} tags={attrs['tag'].nunique()}")


if __name__ == "__main__":
    main()
