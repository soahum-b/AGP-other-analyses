#!/usr/bin/env python3
"""
Step 3: enzyme reference sets - mucin-degradation ECs (from dbCAN) and the lipid A / LPS (Lpx) ECs.

Purpose
    Build the two EC reference sets that steps 4-7 score on the PICRUSt2 output: (a) the mucin-degradation-capable
    EC set, derived from the dbCAN-sub substrate mapping (rows whose substrate is mucin / mucin-type O-glycan / sialic
    acid / host glycan) with CAZy family -> EC provenance from the dbCAN subfamily table, tiered into 'core' (acts on the
    mucin O-glycan itself), 'host_glycan' (broader host-glycan enzymes) and 'optional_sulfatase' (mucin desulfation; not
    CAZy, added by curation); (b) the 11-gene Lpx / WaaA lipid A biosynthesis set supplied by the user. For every EC the
    script records its KEGG KO(s) (from the PICRUSt2 2.6.3 description map file ko_info.tsv.gz, and from a dated snapshot
    of the KEGG REST link table), whether the EC is a column of the PICRUSt2 default prokaryotic EC table (ec.txt.gz) and
    whether its KO(s) are columns of the default KO table (ko.txt.gz) - i.e. whether PICRUSt2 can score it at all.

Inputs (../../metadata/raw/<step>/, copies with sha256 in provenance.md)
    dbCAN-sub.substrate.mapping.csv   754 rows: Substrate_high_level, Substrate_curated, Family, Name, EC_Number
    subfam_EC_mapping.csv             4,549 rows: Subfamily, EC, Substrate, Num_Proteins, Prot_Accession_Numbers
    kegg_link_ec_ko.tsv               KEGG REST https://rest.kegg.jp/link/ko/ec, snapshot 2026-12-14
    kegg_link_ko_map00540.tsv         KEGG REST link/ko/pathway:map00540 (lipopolysaccharide biosynthesis), same date
    kegg_list_ko.tsv, kegg_list_enzyme.tsv, kegg_info.txt   KO / enzyme names and the KEGG release, same date
    PICRUSt2 default files ($PICRUST2_DEFAULT_FILES, default = the picrust2 conda env on HTC):
        description_mapfiles/ko_info.tsv.gz        KO -> description with [EC:...] tags (the PICRUSt2 EC -> KO map)
        description_mapfiles/ec_level4_info.tsv.gz EC -> enzyme name
        pathway_mapfiles/KEGG_pathways_to_KO.tsv   KEGG pathway -> KO list (ko00540 = LPS biosynthesis)
        pathway_mapfiles/ec_level4_to_metacyc_rxn.tsv + metacyc_path2rxn_struc_filt_pro.txt + metacyc_pathways_info
        prokaryotic/ec.txt.gz, prokaryotic/ko.txt.gz   only the header line is read (the scoreable EC / KO columns)

Outputs (../../metadata/<step>/)
    mucin_degradation_ec_set.csv   one row per EC (resolved and unresolvable): ec, tier, names, CAZy families, substrate
                                   terms, subfamily support, KO ids, PICRUSt2 table membership, flags, note
    mucin_degradation_family_ec_rows.csv   the selected dbCAN rows (one per family x EC) with the tier - the provenance
    unresolvable_ecs.csv           dbCAN rows whose EC ends in '-' (PICRUSt2 cannot score them), with their families
    lps_lipidA_ec_set.csv          the 11 Lpx / WaaA genes with EC, KO ids, table membership, pathways, notes
    report.md, variable_codebook.md (+ .csv), commands.sh, notes_for_docs.md

Usage
    cd AGP-enzyme-analysis/scp/2026-12-14-3-enzyme-reference-sets && ~/.conda/envs/redbiom_env/bin/python main.py
"""

import csv
import datetime as dt
import gzip
import hashlib
import os
import re
import sys

import pandas as pd

STEP = os.path.basename(os.getcwd())
OUT_DIR = f"../../metadata/{STEP}"
RAW_DIR = f"../../metadata/raw/{STEP}"
P2 = os.environ.get(
    "PICRUST2_DEFAULT_FILES",
    "/ihome/ddavar/sba50/.conda/envs/picrust2/lib/python3.12/site-packages/picrust2/default_files",
)
SEP = ";"

# --- curated definitions ------------------------------------------------------------------------------------------
# Core tier: enzymes that act on the mucin O-glycan itself (user-defined list, PLAN.md section 3); any further EC whose
# dbCAN row names mucin explicitly is added to this tier by the code below.
CORE_ECS = {
    "3.2.1.18": "exo-alpha-sialidase",
    "4.2.2.15": "anhydrosialidase",
    "3.2.1.51": "alpha-L-fucosidase",
    "3.2.1.63": "alpha-1,2-L-fucosidase",
    "3.2.1.111": "alpha-1,3/1,4-L-fucosidase",
    "3.2.1.49": "alpha-N-acetylgalactosaminidase",
    "3.2.1.217": "alpha-N-acetylgalactosaminidase (GH31, blood group A / Tn)",
    "3.2.1.97": "endo-alpha-N-acetylgalactosaminidase",
    "3.2.1.52": "beta-N-acetylhexosaminidase",
    "3.2.1.50": "alpha-N-acetylglucosaminidase",
}
# Optional sulfatase tier (not CAZy, so absent from dbCAN). Colonic mucin O-glycans carry GlcNAc-6S, Gal-6S and Gal-3S
# sulfate esters (Luis et al. 2021, Nature 598:332-337, doi:10.1038/s41586-021-03967-5 - B. thetaiotaomicron sulfatases
# active on all of them; the 3S-Gal sulfatase BT1636, S1_20, is the one essential for growth on colonic mucin O-glycans):
# only sulfatases acting on those linkages are included.
SULFATASES = [
    ("3.1.6.14", "N-acetylglucosamine-6-sulfatase",
     "GlcNAc-6S of mucin O-glycans (and keratan / heparan sulfate); KEGG K01137 (GNS). Included."),
    ("3.1.6.4", "N-acetylgalactosamine-6-sulfatase / chondroitinsulfatase",
     "Gal-6S / GalNAc-6S (keratan-sulfate-type Gal-6S epitopes also occur on colonic mucin); KEGG K01132 (GALNS). "
     "Included; broader than mucin."),
    ("3.1.6.1", "arylsulfatase (generic)",
     "Gal-3S mucin sulfatases (e.g. B. thetaiotaomicron BT1636, S1_20; Luis et al. 2021 Nature 598:332-337) have no "
     "dedicated EC; BT1636 is annotated 'arylsulfatase' (UniProt Q8A789) and such S1 sulfatases fall under generic "
     "arylsulfatase K01130 in KEGG. Included with low specificity: many K01130 members are not mucin-active."),
]
SULFATASES_EXCLUDED = [
    ("3.1.6.8", "cerebroside-sulfatase (arylsulfatase A)", "acts on sulfatide / galactosylceramide-3-sulfate, not mucin"),
    ("3.1.6.12", "N-acetylgalactosamine-4-sulfatase", "GalNAc-4S of chondroitin / dermatan sulfate (GAG), not mucin"),
    ("3.1.6.13", "iduronate-2-sulfatase", "GAG (heparan / dermatan sulfate), not mucin"),
    ("3.1.6.18", "glucuronate-2-sulfatase", "GAG, not mucin"),
]
LPX = [  # gene, EC, user list order
    ("LpxA", "2.3.1.129"), ("LpxB", "2.4.1.182"), ("LpxC", "3.5.1.108"), ("LpxD", "2.3.1.191"),
    ("LpxH", "3.6.1.54"), ("LpxK", "2.7.1.130"), ("WaaA (KdtA)", "2.4.99.12"), ("LpxL (HtrB)", "2.3.1.241"),
    ("LpxM (MsbB)", "2.3.1.243"), ("LpxP", "2.3.1.242"), ("LpxT", "2.7.4.29"),
]
# dbCAN row selection: high-level substrate host glycan / sialic acid, or a curated substrate naming mucin,
# O-glycan or host glycan.
SELECT_HIGH = {"host glycan", "sialic acid"}
SELECT_RE = re.compile(r"mucin|o-glycan|host glycan", re.I)
MUCIN_RE = re.compile(r"mucin", re.I)
CLASS_RULES = [  # (regex on curated substrate + name, class label) - first match wins
    (r"mucin", "mucin / mucin-type O-glycan"),
    (r"sialic|sialidase|neuraminidase", "sialic acid"),
    (r"fucos", "fucoside (HMO / blood group / mucin)"),
    (r"blood group", "blood-group antigen"),
    (r"human milk", "human milk oligosaccharide"),
    (r"heparin|heparan|chondroitin|dermatan|hyaluron|glycosaminoglycan|glucuronan|keratan|iduron", "glycosaminoglycan"),
    (r"n-glycan|n-linked|mannos", "N-glycan"),
    (r"glycosphingolipid|ceramid|sphingos", "glycosphingolipid"),
    (r"glcnac|acetylglucosamine", "GlcNAc (O-GlcNAc / amino-sugar)"),
]


def sha256(path):
    """Hex sha256 of a file."""
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_header_columns(gz_path):
    """Return the set of column names in the first line of a gzipped TSV (the PICRUSt2 trait tables are huge; only the
    header is needed to know which ECs / KOs PICRUSt2 can predict)."""
    with gzip.open(gz_path, "rt") as fh:
        cols = fh.readline().rstrip("\n").split("\t")
    return set(cols[1:])  # the first column is the genome / assembly id


def load_picrust2_maps():
    """Load the PICRUSt2 description / pathway map files: EC -> KO list (parsed from the [EC:...] tags of ko_info),
    KO -> description, EC -> name, KEGG pathway -> KO set, EC -> MetaCyc pathways (prokaryotic filtered set)."""
    ko_info = pd.read_csv(f"{P2}/description_mapfiles/ko_info.tsv.gz", sep="\t", header=None, names=["ko", "desc"])
    ec2ko = {}
    for ko, desc in zip(ko_info["ko"], ko_info["desc"]):
        m = re.search(r"\[EC:([^\]]+)\]", str(desc))
        if m:
            for ec in m.group(1).split():
                ec2ko.setdefault(ec, []).append(ko)
    ko_desc = dict(zip(ko_info["ko"], ko_info["desc"]))
    ec_info = pd.read_csv(f"{P2}/description_mapfiles/ec_level4_info.tsv.gz", sep="\t", header=None,
                          names=["ec", "name"])
    ec_name = {e.replace("EC:", ""): n for e, n in zip(ec_info["ec"], ec_info["name"])}
    path2ko = {}
    with open(f"{P2}/pathway_mapfiles/KEGG_pathways_to_KO.tsv") as fh:
        for line in fh:
            parts = line.rstrip("\n").split("\t")
            path2ko[parts[0]] = set(parts[1:])
    # EC -> MetaCyc reactions -> prokaryotic MetaCyc pathways
    ec2rxn = {}
    with open(f"{P2}/pathway_mapfiles/ec_level4_to_metacyc_rxn.tsv") as fh:
        for line in fh:
            ec, rxns = line.rstrip("\n").split("\t")
            ec2rxn[ec.replace("EC:", "")] = set(rxns.split(","))
    rxn2pwy = {}
    with open(f"{P2}/pathway_mapfiles/metacyc_path2rxn_struc_filt_pro.txt") as fh:
        for line in fh:
            pwy, struc = line.rstrip("\n").split("\t", 1)
            for tok in re.findall(r"[A-Za-z0-9.+\-]+-RXN[A-Za-z0-9.\-]*|RXN[A-Za-z0-9.\-]+", struc):
                rxn2pwy.setdefault(tok.lstrip("-"), set()).add(pwy)
    pwy_name = {}
    with gzip.open(f"{P2}/description_mapfiles/metacyc_pathways_info.txt.gz", "rt") as fh:
        for line in fh:
            parts = line.rstrip("\n").split("\t")
            if len(parts) >= 2:
                pwy_name[parts[0]] = parts[1]
    ec2pwy = {ec: sorted({p for r in rxns for p in rxn2pwy.get(r, ())}) for ec, rxns in ec2rxn.items()}
    return ec2ko, ko_desc, ec_name, path2ko, ec2pwy, pwy_name


def load_kegg_snapshot():
    """Load the dated KEGG REST snapshots: EC -> KO list, KO set of map00540, KO -> name, EC -> name, release line."""
    lk = pd.read_csv(f"{RAW_DIR}/kegg_link_ec_ko.tsv", sep="\t", header=None, names=["ec", "ko"])
    ec2ko = {}
    for ec, ko in zip(lk["ec"], lk["ko"]):
        ec2ko.setdefault(ec.replace("ec:", ""), []).append(ko.replace("ko:", ""))
    m540 = pd.read_csv(f"{RAW_DIR}/kegg_link_ko_map00540.tsv", sep="\t", header=None, names=["path", "ko"])
    kos540 = set(m540["ko"].str.replace("ko:", "", regex=False))
    kl = pd.read_csv(f"{RAW_DIR}/kegg_list_ko.tsv", sep="\t", header=None, names=["ko", "desc"], quoting=csv.QUOTE_NONE)
    ko_name = {k.replace("ko:", ""): d for k, d in zip(kl["ko"], kl["desc"])}
    el = pd.read_csv(f"{RAW_DIR}/kegg_list_enzyme.tsv", sep="\t", header=None, names=["ec", "desc"],
                     quoting=csv.QUOTE_NONE)
    ec_name = {e.replace("ec:", ""): d for e, d in zip(el["ec"], el["desc"])}
    release = ""
    with open(f"{RAW_DIR}/kegg_info.txt") as fh:
        lines = [ln.rstrip("\n") for ln in fh]
    rel = [ln.strip() for ln in lines if "Release" in ln]
    if rel:
        release = rel[0]
    else:  # the REST info page no longer prints a release line: record the KO-list date instead
        kol = [ln.strip() for ln in lines if ln.strip().startswith("ko ")]
        release = "KEGG REST info: " + (kol[0] if kol else "no release line")
    return ec2ko, kos540, ko_name, ec_name, release


def classify(text):
    """Substrate class label from the curated substrate string + enzyme name (first matching rule)."""
    for pat, label in CLASS_RULES:
        if re.search(pat, text, re.I):
            return label
    return "other host glycan"


def select_dbcan_rows(db):
    """Select the dbCAN rows with a mucin / O-glycan / sialic acid / host-glycan substrate and assign the tier.
    Returns the selected rows with columns tier, names_mucin (bool), substrate_class, selection_basis."""
    db = db.copy()
    for c in db.columns:  # fill before casting: str(NaN) differs between pandas versions
        db[c] = db[c].fillna("").astype(str).str.strip()
    high = db["Substrate_high_level"].str.lower()
    basis = []
    for h, cur in zip(high, db["Substrate_curated"]):
        b = []
        if h in SELECT_HIGH:
            b.append(f"Substrate_high_level={h}")
        if SELECT_RE.search(cur):
            b.append("Substrate_curated names mucin / O-glycan / host glycan")
        basis.append(SEP.join(b))
    db["selection_basis"] = basis
    sel = db[(db["selection_basis"] != "") & (db["EC_Number"] != "")].copy()
    sel["names_mucin"] = [bool(MUCIN_RE.search(f"{c} {n}")) for c, n in zip(sel["Substrate_curated"], sel["Name"])]
    sel["substrate_class"] = [classify(f"{c} {n}") for c, n in zip(sel["Substrate_curated"], sel["Name"])]
    sel["unresolvable"] = sel["EC_Number"].str.endswith("-")
    sel["tier"] = ["core" if (ec in CORE_ECS or nm) else "host_glycan"
                   for ec, nm in zip(sel["EC_Number"], sel["names_mucin"])]
    dropped_no_ec = db[(db["selection_basis"] != "") & (db["EC_Number"] == "")]
    return sel, dropped_no_ec


def subfamily_support(sub, families, ec):
    """Subfamilies of the given CAZy families that carry this EC in subfam_EC_mapping, with their protein counts."""
    s = sub[(sub["Family"].isin(families)) & (sub["EC"] == ec)]
    if s.empty:
        return "", 0
    n = pd.to_numeric(s["Num_Proteins"], errors="coerce").fillna(0).astype(int)
    return SEP.join(f"{a}({b})" for a, b in zip(s["Subfamily"], n)), int(n.sum())


def main():
    """Build the two reference sets, the provenance tables, the report, codebook, commands and notes."""
    os.makedirs(OUT_DIR, exist_ok=True)
    db = pd.read_csv(f"{RAW_DIR}/dbCAN-sub.substrate.mapping.csv", encoding="utf-8-sig")
    db.columns = [c.strip() for c in db.columns]
    sub = pd.read_csv(f"{RAW_DIR}/subfam_EC_mapping.csv", encoding="utf-8-sig", dtype=str).fillna("")
    sub["Family"] = sub["Subfamily"].str.replace(r"_e\d+$", "", regex=True)
    p2_ec2ko, p2_ko_desc, p2_ec_name, p2_path2ko, p2_ec2pwy, p2_pwy_name = load_picrust2_maps()
    kg_ec2ko, kg_kos540, kg_ko_name, kg_ec_name, kg_release = load_kegg_snapshot()
    ec_cols = {c.replace("EC:", "") for c in read_header_columns(f"{P2}/prokaryotic/ec.txt.gz")}
    ko_cols = read_header_columns(f"{P2}/prokaryotic/ko.txt.gz")

    # ---------------- mucin set ----------------
    sel, dropped_no_ec = select_dbcan_rows(db)
    fam_rows = sel.rename(columns={"EC_Number": "ec", "Family": "cazy_family", "Name": "enzyme_name",
                                   "Substrate_high_level": "substrate_high_level",
                                   "Substrate_curated": "substrate_curated"})
    fam_rows = fam_rows[["ec", "tier", "cazy_family", "enzyme_name", "substrate_high_level", "substrate_curated",
                         "substrate_class", "names_mucin", "unresolvable", "selection_basis"]]
    fam_rows = fam_rows.sort_values(["tier", "ec", "cazy_family"])
    fam_rows.to_csv(f"{OUT_DIR}/mucin_degradation_family_ec_rows.csv", index=False)
    fam_rows = fam_rows.copy()
    unres = fam_rows[fam_rows["unresolvable"]].copy()
    unres["why_unresolvable"] = "EC ends in '-': no level-4 EC, so no PICRUSt2 EC column and no KEGG KO link"
    unres.to_csv(f"{OUT_DIR}/unresolvable_ecs.csv", index=False)

    def ko_fields(ec):
        """KO columns for one EC: PICRUSt2-mapfile KOs, current KEGG KOs, names, KO-table membership. An unresolvable
        EC ('-' at the end) gets no KOs: the partial-EC tags in ko_info (e.g. [EC:2.4.1.-]) cover hundreds of unrelated KOs."""
        if ec.endswith("-"):
            return {"kegg_ko": "", "kegg_ko_current": "", "kegg_ko_names": "", "kegg_ko_in_picrust2_ko_table": "",
                    "in_picrust2_ko_table": False,
                    "ko_source": "none (unresolvable EC; partial-EC KO tags not used)"}
        p2k = p2_ec2ko.get(ec, [])
        kgk = kg_ec2ko.get(ec, [])
        allk = sorted(set(p2k) | set(kgk))
        names = SEP.join(f"{k}: {p2_ko_desc.get(k, kg_ko_name.get(k, ''))}" for k in allk)
        in_ko_tab = [k for k in allk if k in ko_cols]
        return {
            "kegg_ko": SEP.join(p2k), "kegg_ko_current": SEP.join(kgk), "kegg_ko_names": names,
            "kegg_ko_in_picrust2_ko_table": SEP.join(in_ko_tab),
            "in_picrust2_ko_table": bool(in_ko_tab),
            "ko_source": " + ".join((["PICRUSt2 ko_info.tsv.gz"] if p2k else []) +
                                    (["KEGG REST snapshot 2026-12-14"] if kgk else []))
            or "none (no KO assigned to this EC in PICRUSt2 mapfiles or current KEGG)",
        }

    rows = []
    # resolved ECs: one row per EC (an EC carried by core and host-glycan rows is scored once, in the core tier);
    # unresolvable EC strings: one row per (EC string, tier), since they are provenance only
    fam_rows["_key"] = [ec if not u else f"{ec}|{t}" for ec, u, t in
                        zip(fam_rows["ec"], fam_rows["unresolvable"], fam_rows["tier"])]
    for key, g in fam_rows.groupby("_key", sort=False):
        ec = key.split("|")[0]
        tier = "core" if (g["tier"] == "core").any() else "host_glycan"
        fams = sorted(g["cazy_family"].unique(), key=lambda f: (re.sub(r"\d+", "", f), int(re.sub(r"\D", "", f) or 0)))
        support, nprot = subfamily_support(sub, fams, ec)
        note = []
        if ec in CORE_ECS:
            note.append("core by the pre-specified list (PLAN.md section 3)")
        elif tier == "core":
            note.append("core because a dbCAN row names mucin explicitly")
        if g["unresolvable"].any():
            note.append("unresolvable: EC ends in '-' (also listed in unresolvable_ecs.csv)")
        if (g["tier"] == "core").any() and (g["tier"] == "host_glycan").any():
            note.append("some families carry this EC on non-mucin host-glycan rows; the EC is scored once, in the core tier")
        viral = [f for f in fams if f in {"GH34", "GH83", "GH58"}]
        if viral:
            note.append(f"family {','.join(viral)} is viral / phage (provenance only; the EC is scored from bacterial genomes)")
        rows.append({
            "ec": ec, "tier": tier, "resolvable": not g["unresolvable"].any(), "unresolvable": bool(g["unresolvable"].any()),
            "enzyme_names_dbcan": SEP.join(dict.fromkeys(g["enzyme_name"])),
            "enzyme_name_picrust2": p2_ec_name.get(ec, ""), "enzyme_name_kegg": kg_ec_name.get(ec, ""),
            "cazy_families": SEP.join(fams), "n_cazy_families": len(fams),
            "substrate_terms": SEP.join(dict.fromkeys(g["substrate_curated"])),
            "substrate_class": SEP.join(dict.fromkeys(g["substrate_class"])),
            "subfamily_support": support, "n_subfamily_proteins": nprot,
            "in_picrust2_ec_table": ec in ec_cols,
            **ko_fields(ec),
            "source": "dbCAN-sub substrate mapping", "note": " | ".join(note),
        })
    # core ECs from the pre-specified list that have no dbCAN row with a selected substrate (should be none)
    for ec, nm in CORE_ECS.items():
        if ec not in fam_rows["ec"].values:
            rows.append({"ec": ec, "tier": "core", "resolvable": True, "unresolvable": False, "enzyme_names_dbcan": nm,
                         "enzyme_name_picrust2": p2_ec_name.get(ec, ""), "enzyme_name_kegg": kg_ec_name.get(ec, ""),
                         "cazy_families": "", "n_cazy_families": 0, "substrate_terms": "", "substrate_class": "",
                         "subfamily_support": "", "n_subfamily_proteins": 0, "in_picrust2_ec_table": ec in ec_cols,
                         **ko_fields(ec), "source": "pre-specified core list (not found in dbCAN selection)",
                         "note": "core by the pre-specified list; no dbCAN row with a selected substrate"})
    for ec, nm, why in SULFATASES:
        rows.append({"ec": ec, "tier": "optional_sulfatase", "resolvable": True, "unresolvable": False,
                     "enzyme_names_dbcan": "", "enzyme_name_picrust2": p2_ec_name.get(ec, nm),
                     "enzyme_name_kegg": kg_ec_name.get(ec, ""), "cazy_families": "", "n_cazy_families": 0,
                     "substrate_terms": "sulfated mucin O-glycans (curated, not from dbCAN)",
                     "substrate_class": "mucin sulfate ester", "subfamily_support": "", "n_subfamily_proteins": 0,
                     "in_picrust2_ec_table": ec in ec_cols, **ko_fields(ec),
                     "source": "curated (sulfatases are not CAZy; not in dbCAN)", "note": why})
    mucin = pd.DataFrame(rows)
    tier_order = {"core": 0, "host_glycan": 1, "optional_sulfatase": 2}
    mucin["_t"] = mucin["tier"].map(tier_order)
    mucin = mucin.sort_values(["_t", "unresolvable", "ec"]).drop(columns="_t")
    mucin.to_csv(f"{OUT_DIR}/mucin_degradation_ec_set.csv", index=False)

    # ---------------- LPS / lipid A set ----------------
    lrows = []
    for gene, ec in LPX:
        kf = ko_fields(ec)
        allk = sorted(set(kf["kegg_ko"].split(SEP)) | set(kf["kegg_ko_current"].split(SEP))) if (kf["kegg_ko"] or kf["kegg_ko_current"]) else []
        in540_p2 = [k for k in allk if k in p2_path2ko.get("ko00540", set())]
        in540_kg = [k for k in allk if k in kg_kos540]
        mpw = p2_ec2pwy.get(ec, [])
        note = []
        if gene.startswith("LpxL") or gene.startswith("LpxP"):
            note.append("user flagged LpxL and LpxP as sharing an EC; the supplied list gives 2.3.1.241 (LpxL) and "
                        "2.3.1.242 (LpxP). Verified: PICRUSt2 ko_info maps K02517 lpxL -> EC 2.3.1.241 and K12974 lpxP "
                        "-> EC 2.3.1.242, and the KEGG REST snapshot (2026-12-14) gives the same two distinct ECs; "
                        "both are kept as separate rows (before the dedicated ECs existed both genes carried the partial EC "
                        "2.3.1.-, the likely origin of the note)")
        if not kf["kegg_ko"]:
            note.append("no KO carries this EC in the PICRUSt2 2.6.3 ko_info map file (older KEGG release)")
        if ec not in ec_cols:
            note.append("EC is not a column of the PICRUSt2 prokaryotic ec.txt.gz: cannot be scored from the EC table")
        if allk and not kf["kegg_ko_in_picrust2_ko_table"]:
            note.append("KO is not a column of the PICRUSt2 prokaryotic ko.txt.gz: cannot be scored from the KO table")
        if allk and not in540_p2:
            note.append("KO not in ko00540 in PICRUSt2 KEGG_pathways_to_KO.tsv")
        lrows.append({
            "gene": gene, "ec": ec, "enzyme_name": p2_ec_name.get(ec, "") or kg_ec_name.get(ec, ""),
            "enzyme_name_kegg": kg_ec_name.get(ec, ""), **kf,
            "in_picrust2_ec_table": ec in ec_cols,
            "in_kegg_map00540_picrust2_mapfile": SEP.join(in540_p2), "in_kegg_map00540_current": SEP.join(in540_kg),
            "metacyc_pathways_picrust2": SEP.join(f"{p} ({p2_pwy_name.get(p, '')})" for p in mpw),
            "pathway": "KEGG map00540 lipopolysaccharide biosynthesis; MetaCyc lipid IVA biosynthesis (NAGLIPASYN-PWY) / "
                       "(Kdo)2-lipid A biosynthesis (KDO-LIPASYN-PWY, KDO-NAGLIPASYN-PWY)",
            "source": "user-supplied gene list (PLAN.md section 2)", "note": " | ".join(note),
        })
    lps = pd.DataFrame(lrows)
    lps.to_csv(f"{OUT_DIR}/lps_lipidA_ec_set.csv", index=False)

    # ---------------- report ----------------
    n_sel_rows = len(sel)
    tiers = mucin.groupby("tier").size().to_dict()
    res = mucin[~mucin["unresolvable"]]
    by_tier_res = res.groupby("tier").size().to_dict()
    by_tier_ec = res[res["in_picrust2_ec_table"]].groupby("tier").size().to_dict()
    by_tier_ko = res[res["in_picrust2_ko_table"]].groupby("tier").size().to_dict()
    core_missing_ec = res[(res["tier"] == "core") & (~res["in_picrust2_ec_table"])]["ec"].tolist()
    core_missing_both = res[(res["tier"] == "core") & (~res["in_picrust2_ec_table"]) & (~res["in_picrust2_ko_table"])]["ec"].tolist()
    hg_missing_ec = res[(res["tier"] == "host_glycan") & (~res["in_picrust2_ec_table"])]["ec"].tolist()
    unres_ecs = sorted(unres["ec"].unique())
    lps_ec = lps[lps["in_picrust2_ec_table"]]
    lps_ko = lps[lps["in_picrust2_ko_table"]]
    lps_both_missing = lps[(~lps["in_picrust2_ec_table"]) & (~lps["in_picrust2_ko_table"])]
    today = dt.date.today().isoformat()
    L = []
    L.append(f"# Step 3 - enzyme reference sets ({today})\n")
    L.append("Inputs: dbCAN-sub substrate mapping (754 rows), dbCAN subfamily -> EC table (4,549 rows), the user's 11-gene "
             "Lpx / WaaA list, PICRUSt2 2.6.3 default map files (`ko_info.tsv.gz` as the EC -> KO map; header lines of "
             f"prokaryotic `ec.txt.gz` = {len(ec_cols)} EC columns and `ko.txt.gz` = {len(ko_cols)} KO columns), and a "
             f"KEGG REST snapshot of 2026-12-14 ({kg_release or 'release line not found'}).\n")
    L.append("## Mucin-degradation EC set\n")
    L.append(f"- dbCAN rows selected (high-level substrate `host glycan` or `sialic acid`, or curated substrate naming "
             f"mucin / O-glycan / host glycan) with an EC: {n_sel_rows} rows (family x EC), {len(dropped_no_ec)} selected "
             f"rows without an EC (CBMs) dropped; {int(sel['names_mucin'].sum())} rows name mucin explicitly.")
    L.append(f"- Rows in mucin_degradation_ec_set.csv: {len(mucin)} ({mucin['ec'].nunique()} distinct EC strings; an "
             f"unresolvable string appears once per tier) = core {tiers.get('core', 0)}, host_glycan "
             f"{tiers.get('host_glycan', 0)}, optional_sulfatase {tiers.get('optional_sulfatase', 0)} (curated, not dbCAN).")
    L.append(f"- Unresolvable EC strings (ending in '-'): {len(unres_ecs)} ({', '.join(unres_ecs)}) covering "
             f"{len(unres)} family rows ({', '.join(sorted(unres['cazy_family'].unique()))}); listed in unresolvable_ecs.csv.")
    L.append(f"- Resolved ECs by tier: core {by_tier_res.get('core', 0)}, host_glycan {by_tier_res.get('host_glycan', 0)}, "
             f"optional_sulfatase {by_tier_res.get('optional_sulfatase', 0)}.")
    L.append(f"- Present as a column of the PICRUSt2 prokaryotic EC table: core {by_tier_ec.get('core', 0)}/"
             f"{by_tier_res.get('core', 0)}, host_glycan {by_tier_ec.get('host_glycan', 0)}/{by_tier_res.get('host_glycan', 0)}, "
             f"optional_sulfatase {by_tier_ec.get('optional_sulfatase', 0)}/{by_tier_res.get('optional_sulfatase', 0)}.")
    L.append(f"- With at least one KO that is a column of the PICRUSt2 KO table: core {by_tier_ko.get('core', 0)}, "
             f"host_glycan {by_tier_ko.get('host_glycan', 0)}, optional_sulfatase {by_tier_ko.get('optional_sulfatase', 0)}.")
    L.append(f"- Core ECs absent from the PICRUSt2 EC table: {', '.join(core_missing_ec) or 'none'}; of these, absent from "
             f"the KO table as well (not scoreable by PICRUSt2 at all): {', '.join(core_missing_both) or 'none'}.")
    L.append(f"- Host-glycan ECs absent from the PICRUSt2 EC table: {len(hg_missing_ec)} ({', '.join(hg_missing_ec) or 'none'}).")
    L.append("- KO ids: `kegg_ko` = KOs whose PICRUSt2 `ko_info` description carries the EC; `kegg_ko_current` = KOs linked "
             "to the EC in the KEGG REST snapshot. ECs with no KO in either source have an empty `kegg_ko`.")
    L.append("\n### Core tier (scored in step 4)\n")
    L.append("| ec | name (dbCAN) | CAZy families | in EC table | KO (PICRUSt2) | KO (KEGG 2026-12) | KO in KO table |")
    L.append("|---|---|---|---|---|---|---|")
    for r in mucin[mucin["tier"] == "core"].itertuples():
        L.append(f"| {r.ec} | {r.enzyme_names_dbcan.split(SEP)[0]} | {r.cazy_families} | {r.in_picrust2_ec_table} | "
                 f"{r.kegg_ko} | {r.kegg_ko_current} | {r.kegg_ko_in_picrust2_ko_table} |")
    L.append("\n### Optional sulfatase tier (curated)\n")
    for r in mucin[mucin["tier"] == "optional_sulfatase"].itertuples():
        L.append(f"- {r.ec} {r.enzyme_name_picrust2}: KO {r.kegg_ko}; in EC table {r.in_picrust2_ec_table}. {r.note}")
    L.append("- Considered and excluded: " + "; ".join(f"{e} {n} ({w})" for e, n, w in SULFATASES_EXCLUDED) + ".")
    L.append("\n## LPS / lipid A (Lpx) EC set\n")
    L.append(f"- Genes: {len(lps)}; ECs present as a column of the PICRUSt2 EC table: {len(lps_ec)}/{len(lps)} "
             f"(missing: {', '.join(lps[~lps['in_picrust2_ec_table']]['gene'] + ' ' + lps[~lps['in_picrust2_ec_table']]['ec']) or 'none'}); "
             f"with a KO in the PICRUSt2 KO table: {len(lps_ko)}/{len(lps)}; scoreable from neither table: "
             f"{', '.join(lps_both_missing['gene'] + ' ' + lps_both_missing['ec']) or 'none'}.")
    L.append(f"- KOs in ko00540 of the PICRUSt2 pathway map file: "
             f"{int((lps['in_kegg_map00540_picrust2_mapfile'] != '').sum())}/{len(lps)}; in map00540 of the KEGG snapshot: "
             f"{int((lps['in_kegg_map00540_current'] != '').sum())}/{len(lps)}.")
    L.append("- LpxL / LpxP: " + lps[lps["gene"].str.startswith("LpxL")]["note"].iloc[0].split(" | ")[0] + ".")
    L.append("\n| gene | ec | name | KO (PICRUSt2) | KO (KEGG 2026-12) | in EC table | in KO table | ko00540 (PICRUSt2 map) |")
    L.append("|---|---|---|---|---|---|---|---|")
    for r in lps.itertuples():
        L.append(f"| {r.gene} | {r.ec} | {r.enzyme_name} | {r.kegg_ko} | {r.kegg_ko_current} | {r.in_picrust2_ec_table} | "
                 f"{r.in_picrust2_ko_table} | {r.in_kegg_map00540_picrust2_mapfile} |")
    L.append("\n## Limits\n")
    L.append("- EC numbers group enzymes by reaction, not substrate: the set is 'mucin-degradation-capable'. The core tier "
             "is the specific claim; host_glycan and optional_sulfatase are sensitivity tiers.")
    L.append("- PICRUSt2 2.6.3 map files derive from an older KEGG release: KOs created later (K19803 lpxT, K25767 "
             "GH31 alpha-GalNAc-ase) are absent, and several core ECs have no EC column, so step 4 scores each tier "
             "on the ECs flagged `in_picrust2_ec_table` and reports the KO-table alternative where it exists.")
    L.append("- dbCAN substrate labels are family-level curation; one family (GH33) carries both a resolved EC "
             "(3.2.1.18) and an unresolvable one (2.4.1.-, trans-sialidase).")
    with open(f"{OUT_DIR}/report.md", "w") as fh:
        fh.write("\n".join(L) + "\n")

    # ---------------- codebook ----------------
    cb = [
        ("mucin_degradation_ec_set.csv", "ec", "EC number (level 4; '-' = unresolvable)"),
        ("mucin_degradation_ec_set.csv", "tier", "core (acts on the mucin O-glycan) / host_glycan (broader host-glycan enzyme) / optional_sulfatase (curated, not dbCAN)"),
        ("mucin_degradation_ec_set.csv", "resolvable / unresolvable", "False/True when the EC ends in '-'"),
        ("mucin_degradation_ec_set.csv", "enzyme_names_dbcan", "dbCAN Name strings of the selected rows carrying this EC (;-joined, unique)"),
        ("mucin_degradation_ec_set.csv", "enzyme_name_picrust2 / enzyme_name_kegg", "EC name from PICRUSt2 ec_level4_info / KEGG list/enzyme snapshot"),
        ("mucin_degradation_ec_set.csv", "cazy_families / n_cazy_families", "CAZy families whose selected dbCAN rows carry this EC"),
        ("mucin_degradation_ec_set.csv", "substrate_terms", "dbCAN Substrate_curated strings of those rows"),
        ("mucin_degradation_ec_set.csv", "substrate_class", "keyword class of the substrate (mucin / sialic acid / fucoside / blood group / HMO / GAG / N-glycan / glycosphingolipid / other)"),
        ("mucin_degradation_ec_set.csv", "subfamily_support / n_subfamily_proteins", "dbCAN subfamilies (of those families) with this EC and their characterised protein counts (subfam_EC_mapping)"),
        ("mucin_degradation_ec_set.csv", "in_picrust2_ec_table", "EC is a column of PICRUSt2 default prokaryotic ec.txt.gz"),
        ("mucin_degradation_ec_set.csv", "kegg_ko", "KO(s) whose PICRUSt2 ko_info description carries [EC:this EC]"),
        ("mucin_degradation_ec_set.csv", "kegg_ko_current", "KO(s) linked to the EC in KEGG REST link/ko/ec, snapshot 2026-12-14"),
        ("mucin_degradation_ec_set.csv", "kegg_ko_names", "KO descriptions"),
        ("mucin_degradation_ec_set.csv", "kegg_ko_in_picrust2_ko_table / in_picrust2_ko_table", "KOs (any) that are columns of PICRUSt2 prokaryotic ko.txt.gz"),
        ("mucin_degradation_ec_set.csv", "ko_source", "where the KO ids came from"),
        ("mucin_degradation_ec_set.csv", "source / note", "dbCAN or curated; decisions and caveats for the row"),
        ("mucin_degradation_family_ec_rows.csv", "all", "selected dbCAN rows (family x EC) with tier, substrate class, names_mucin, unresolvable, selection_basis"),
        ("unresolvable_ecs.csv", "all", "subset of the family rows whose EC ends in '-', with why_unresolvable"),
        ("lps_lipidA_ec_set.csv", "gene / ec / enzyme_name", "user-supplied gene, EC and the PICRUSt2 (or KEGG) EC name"),
        ("lps_lipidA_ec_set.csv", "kegg_ko / kegg_ko_current / kegg_ko_names / kegg_ko_in_picrust2_ko_table / in_picrust2_ko_table / ko_source", "as in the mucin table"),
        ("lps_lipidA_ec_set.csv", "in_picrust2_ec_table", "EC is a column of PICRUSt2 prokaryotic ec.txt.gz"),
        ("lps_lipidA_ec_set.csv", "in_kegg_map00540_picrust2_mapfile / in_kegg_map00540_current", "KOs of the gene in ko00540 per PICRUSt2 KEGG_pathways_to_KO.tsv / KEGG snapshot"),
        ("lps_lipidA_ec_set.csv", "metacyc_pathways_picrust2", "prokaryotic MetaCyc pathways (PICRUSt2 filtered set) containing a reaction of this EC"),
        ("lps_lipidA_ec_set.csv", "pathway / source / note", "pathway label; provenance; LpxL/LpxP and scoreability notes"),
    ]
    pd.DataFrame(cb, columns=["file", "variable", "description"]).to_csv(f"{OUT_DIR}/variable_codebook.csv", index=False)
    with open(f"{OUT_DIR}/variable_codebook.md", "w") as fh:
        fh.write(f"# Variable codebook - {STEP}\n\n| file | variable | description |\n|---|---|---|\n")
        for f, v, d in cb:
            fh.write(f"| {f} | {v} | {d} |\n")

    # ---------------- provenance, commands, notes ----------------
    with open(f"{RAW_DIR}/provenance.md", "w") as fh:
        fh.write(f"# Raw inputs - {STEP}\n\nCopied {today}. sha256:\n\n")
        for f in sorted(os.listdir(RAW_DIR)):
            if f != "provenance.md":
                fh.write(f"- `{f}`  {sha256(f'{RAW_DIR}/{f}')}\n")
        fh.write("\nSources: dbCAN-sub.substrate.mapping.csv and subfam_EC_mapping.csv - dbCAN-sub (user-supplied copies, "
                 "754 / 4,549 rows); kegg_* - KEGG REST API (rest.kegg.jp) fetched 2026-12-14; PICRUSt2 default files read "
                 f"in place from {P2} (ec.txt.gz md5 3f0d06797dd71139b4a6d9334f7115e9, ko.txt.gz md5 "
                 "57efe6293959df3cd07994f632fa0bb6).\n")
    with open(f"{OUT_DIR}/commands.sh", "w") as fh:
        fh.write("#!/bin/bash\n# Step 3 - enzyme reference sets\n"
                 f"cd /ix1/ddavar/AGP/AGP-enzyme-analysis/scp/{STEP}\n"
                 "~/.conda/envs/redbiom_env/bin/python main.py\n")
    notes = [
        f"# notes_for_docs - {STEP}\n",
        "## README step row\n",
        f"| 3 | enzyme reference sets | `scp/{STEP}/main.py` | dbCAN-sub substrate + subfamily tables, user Lpx list, "
        f"PICRUSt2 2.6.3 map files, KEGG REST snapshot 2026-12-14 | `metadata/{STEP}/mucin_degradation_ec_set.csv` "
        f"({len(res)} resolved ECs: core {by_tier_res.get('core', 0)}, host_glycan {by_tier_res.get('host_glycan', 0)}, "
        f"optional_sulfatase {by_tier_res.get('optional_sulfatase', 0)}; {len(unres_ecs)} unresolvable EC strings), "
        f"`lps_lipidA_ec_set.csv` (11 genes; {len(lps_ec)} ECs in the PICRUSt2 EC table, {len(lps_ko)} with a KO in the KO table) |\n",
        "## Decisions rows\n",
        "| dbCAN row selection = high-level substrate host glycan / sialic acid, or curated substrate naming mucin / O-glycan / host glycan | "
        "captures the 18 mucin rows and the 87 host-glycan rows plus the GH95 / GH112 rows that name host glycans under another high-level label |",
        "| core tier = pre-specified ECs + any EC whose dbCAN row names mucin explicitly | the explicit-mucin rule added no resolved EC beyond the pre-specified 10; it added the unresolvable 3.2.1.- (GH16, GH20) |",
        "| an EC carried by both core and host-glycan rows is scored once, in the core tier | ECs are reaction-level; double counting across tiers would inflate the broader score |",
        f"| sulfatase tier = 3.1.6.14, 3.1.6.4, 3.1.6.1 (curated; not dbCAN) | GlcNAc-6S / Gal-6S / Gal-3S are the mucin sulfate esters; 3.1.6.8 (sulfatide) and the GAG-specific 3.1.6.12/.13/.18 excluded; 3.1.6.1 kept only because Gal-3S mucin sulfatases have no dedicated EC |",
        "| KO ids from PICRUSt2 ko_info [EC:] tags, with current KEGG as a second column | PICRUSt2's map files are the ones the KO table was built with; the KEGG snapshot shows later KOs (K19803 lpxT, K25767) that PICRUSt2 cannot predict |",
        "| LpxL 2.3.1.241 and LpxP 2.3.1.242 kept as separate rows | both PICRUSt2 ko_info and KEGG 2026-12 assign distinct ECs; the user's note that they share an EC is recorded in the note column |",
        f"| ECs absent from the PICRUSt2 EC table stay in the set with in_picrust2_ec_table = False | step 4 scores only the flagged ECs and states which core ECs ({', '.join(core_missing_ec) or 'none'}) are unscoreable |\n",
        "## METHODS paragraph\n",
        f"Enzyme reference sets. The mucin-degradation set was derived from the dbCAN-sub substrate mapping (754 family-level rows): "
        f"rows whose high-level substrate was 'host glycan' or 'sialic acid', or whose curated substrate named mucin, O-glycans or host "
        f"glycans, were selected ({n_sel_rows} family x EC rows with an EC) and collapsed to {fam_rows['ec'].nunique()} distinct EC strings, "
        f"of which {len(unres_ecs)} end in '-' ({len(unres)} family rows) and cannot be scored. ECs were tiered as core ({by_tier_res.get('core', 0)} resolved ECs: "
        f"sialidases 3.2.1.18, fucosidases 3.2.1.51/.63/.111, alpha-GalNAc-ases 3.2.1.49/.217, endo-alpha-GalNAc-ase 3.2.1.97, "
        f"beta-hexosaminidase 3.2.1.52, alpha-GlcNAc-ase 3.2.1.50, anhydrosialidase 4.2.2.15) or host_glycan ({by_tier_res.get('host_glycan', 0)} resolved ECs: "
        f"galactosidases, mannosidases, glucuronidases and glycosaminoglycan lyases); a curated optional_sulfatase tier "
        f"(3.1.6.14, 3.1.6.4, 3.1.6.1) covers mucin desulfation, which CAZy does not annotate. Family -> EC provenance was taken from the "
        f"dbCAN subfamily table (subfamilies and characterised protein counts). The lipid A set comprised the 11 user-specified genes "
        f"(LpxA-D, H, K, L, M, P, T and WaaA). For every EC the KEGG KO(s) were read from the PICRUSt2 2.6.3 ko_info map file and from a "
        f"KEGG REST snapshot (2026-12-14), and membership in the PICRUSt2 default prokaryotic EC ({len(ec_cols)} ECs) and KO ({len(ko_cols)} KOs) "
        f"tables was recorded: {by_tier_ec.get('core', 0)} of {by_tier_res.get('core', 0)} core ECs and {len(lps_ec)} of 11 Lpx ECs are PICRUSt2 EC columns, "
        f"so downstream scores use those ECs and report the KO-table alternative where an EC column is missing.\n",
    ]
    with open(f"{OUT_DIR}/notes_for_docs.md", "w") as fh:
        fh.write("\n".join(notes))
    print("\n".join(L[:14]))
    print("wrote", OUT_DIR)


if __name__ == "__main__":
    main()
