# notes_for_docs - 2026-12-14-3-enzyme-reference-sets

## README step row

| 3 | enzyme reference sets | `scp/2026-12-14-3-enzyme-reference-sets/main.py` | dbCAN-sub substrate + subfamily tables, user Lpx list, PICRUSt2 2.6.3 map files, KEGG REST snapshot 2026-12-14 | `metadata/2026-12-14-3-enzyme-reference-sets/mucin_degradation_ec_set.csv` (43 resolved ECs: core 10, host_glycan 30, optional_sulfatase 3; 2 unresolvable EC strings), `lps_lipidA_ec_set.csv` (11 genes; 10 ECs in the PICRUSt2 EC table, 10 with a KO in the KO table) |

## Decisions rows

| dbCAN row selection = high-level substrate host glycan / sialic acid, or curated substrate naming mucin / O-glycan / host glycan | captures the 18 mucin rows and the 87 host-glycan rows plus the GH95 / GH112 rows that name host glycans under another high-level label |
| core tier = pre-specified ECs + any EC whose dbCAN row names mucin explicitly | the explicit-mucin rule added no resolved EC beyond the pre-specified 10; it added the unresolvable 3.2.1.- (GH16, GH20) |
| an EC carried by both core and host-glycan rows is scored once, in the core tier | ECs are reaction-level; double counting across tiers would inflate the broader score |
| sulfatase tier = 3.1.6.14, 3.1.6.4, 3.1.6.1 (curated; not dbCAN) | GlcNAc-6S / Gal-6S / Gal-3S are the mucin sulfate esters; 3.1.6.8 (sulfatide) and the GAG-specific 3.1.6.12/.13/.18 excluded; 3.1.6.1 kept only because Gal-3S mucin sulfatases have no dedicated EC |
| KO ids from PICRUSt2 ko_info [EC:] tags, with current KEGG as a second column | PICRUSt2's map files are the ones the KO table was built with; the KEGG snapshot shows later KOs (K19803 lpxT, K25767) that PICRUSt2 cannot predict |
| LpxL 2.3.1.241 and LpxP 2.3.1.242 kept as separate rows | both PICRUSt2 ko_info and KEGG 2026-12 assign distinct ECs; the user's note that they share an EC is recorded in the note column |
| ECs absent from the PICRUSt2 EC table stay in the set with in_picrust2_ec_table = False | step 4 scores only the flagged ECs and states which core ECs (3.2.1.111, 3.2.1.217, 3.2.1.49, 3.2.1.63, 4.2.2.15) are unscoreable |

## METHODS paragraph

Enzyme reference sets. The mucin-degradation set was derived from the dbCAN-sub substrate mapping (754 family-level rows): rows whose high-level substrate was 'host glycan' or 'sialic acid', or whose curated substrate named mucin, O-glycans or host glycans, were selected (90 family x EC rows with an EC) and collapsed to 42 distinct EC strings, of which 2 end in '-' (15 family rows) and cannot be scored. ECs were tiered as core (10 resolved ECs: sialidases 3.2.1.18, fucosidases 3.2.1.51/.63/.111, alpha-GalNAc-ases 3.2.1.49/.217, endo-alpha-GalNAc-ase 3.2.1.97, beta-hexosaminidase 3.2.1.52, alpha-GlcNAc-ase 3.2.1.50, anhydrosialidase 4.2.2.15) or host_glycan (30 resolved ECs: galactosidases, mannosidases, glucuronidases and glycosaminoglycan lyases); a curated optional_sulfatase tier (3.1.6.14, 3.1.6.4, 3.1.6.1) covers mucin desulfation, which CAZy does not annotate. Family -> EC provenance was taken from the dbCAN subfamily table (subfamilies and characterised protein counts). The lipid A set comprised the 11 user-specified genes (LpxA-D, H, K, L, M, P, T and WaaA). For every EC the KEGG KO(s) were read from the PICRUSt2 2.6.3 ko_info map file and from a KEGG REST snapshot (2026-12-14), and membership in the PICRUSt2 default prokaryotic EC (2913 ECs) and KO (10543 KOs) tables was recorded: 5 of 10 core ECs and 10 of 11 Lpx ECs are PICRUSt2 EC columns, so downstream scores use those ECs and report the KO-table alternative where an EC column is missing.
