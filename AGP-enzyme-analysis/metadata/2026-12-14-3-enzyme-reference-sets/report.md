# Step 3 - enzyme reference sets (2026-12-14)

Inputs: dbCAN-sub substrate mapping (754 rows), dbCAN subfamily -> EC table (4,549 rows), the user's 11-gene Lpx / WaaA list, PICRUSt2 2.6.3 default map files (`ko_info.tsv.gz` as the EC -> KO map; header lines of prokaryotic `ec.txt.gz` = 2913 EC columns and `ko.txt.gz` = 10543 KO columns), and a KEGG REST snapshot of 2026-12-14 (KEGG REST info: ko          28,647  2026/12/14).

## Mucin-degradation EC set

- dbCAN rows selected (high-level substrate `host glycan` or `sialic acid`, or curated substrate naming mucin / O-glycan / host glycan) with an EC: 90 rows (family x EC), 5 selected rows without an EC (CBMs) dropped; 18 rows name mucin explicitly.
- Rows in mucin_degradation_ec_set.csv: 46 (45 distinct EC strings; an unresolvable string appears once per tier) = core 11, host_glycan 32, optional_sulfatase 3 (curated, not dbCAN).
- Unresolvable EC strings (ending in '-'): 2 (2.4.1.-, 3.2.1.-) covering 15 family rows (GH110, GH111, GH123, GH16, GH163, GH20, GH33, GH56, GH88, GH92); listed in unresolvable_ecs.csv.
- Resolved ECs by tier: core 10, host_glycan 30, optional_sulfatase 3.
- Present as a column of the PICRUSt2 prokaryotic EC table: core 5/10, host_glycan 21/30, optional_sulfatase 3/3.
- With at least one KO that is a column of the PICRUSt2 KO table: core 5, host_glycan 21, optional_sulfatase 3.
- Core ECs absent from the PICRUSt2 EC table: 3.2.1.111, 3.2.1.217, 3.2.1.49, 3.2.1.63, 4.2.2.15; of these, absent from the KO table as well (not scoreable by PICRUSt2 at all): 3.2.1.111, 3.2.1.217, 3.2.1.49, 3.2.1.63, 4.2.2.15.
- Host-glycan ECs absent from the PICRUSt2 EC table: 9 (3.2.1.102, 3.2.1.103, 3.2.1.106, 3.2.1.114, 3.2.1.129, 3.2.1.167, 3.2.1.36, 3.2.1.53, 4.2.2.14).
- KO ids: `kegg_ko` = KOs whose PICRUSt2 `ko_info` description carries the EC; `kegg_ko_current` = KOs linked to the EC in the KEGG REST snapshot. ECs with no KO in either source have an empty `kegg_ko`.

### Core tier (scored in step 4)

| ec | name (dbCAN) | CAZy families | in EC table | KO (PICRUSt2) | KO (KEGG 2026-12) | KO in KO table |
|---|---|---|---|---|---|---|
| 3.2.1.111 | alpha-1,3/1,4-L-fucosidase | GH29 | False |  |  |  |
| 3.2.1.18 | exo-alpha-sialidase | GH33;GH34;GH83;GH156 | True | K01186;K12357 | K01186;K12357;K19247;K19392;K23550 | K01186;K12357 |
| 3.2.1.217 | alpha-N-acetylgalactosaminidase | GH31 | False |  | K25767 |  |
| 3.2.1.49 | alpha-N-acetylgalactosaminidase | GH27;GH36;GH109;GH129 | False | K01204 | K01204 |  |
| 3.2.1.50 | alpha-N-acetylglucosaminidase | GH89 | True | K01205 | K01205 | K01205 |
| 3.2.1.51 | alpha-L-fucosidase | GH29;GH95 | True | K01206;K15923 | K01206;K15923 | K01206;K15923 |
| 3.2.1.52 | beta-N-acetylhexosaminidase | GH20;GH84;GH109 | True | K01207;K12373;K14459 | K01207;K12373;K14459;K20730 | K01207;K12373;K14459 |
| 3.2.1.63 | alpha-1,2-L-fucosidase | GH29 | False |  |  |  |
| 3.2.1.97 | endo-alpha-N-acetylgalactosaminidase | GH101 | True | K17624 | K17624 | K17624 |
| 4.2.2.15 | anhydrosialidase | GH33 | False |  |  |  |
| 3.2.1.- | endo-beta-1,4-galactosidase | GH16;GH20 | False |  |  |  |

### Optional sulfatase tier (curated)

- 3.1.6.1 Arylsulfatase: KO K01130; in EC table True. Gal-3S mucin sulfatases (e.g. B. thetaiotaomicron BT1636, S1_20; Luis et al. 2021 Nature 598:332-337) have no dedicated EC; BT1636 is annotated 'arylsulfatase' (UniProt Q8A789) and such S1 sulfatases fall under generic arylsulfatase K01130 in KEGG. Included with low specificity: many K01130 members are not mucin-active.
- 3.1.6.14 N-acetylglucosamine-6-sulfatase: KO K01137; in EC table True. GlcNAc-6S of mucin O-glycans (and keratan / heparan sulfate); KEGG K01137 (GNS). Included.
- 3.1.6.4 N-acetylgalactosamine-6-sulfatase: KO K01132; in EC table True. Gal-6S / GalNAc-6S (keratan-sulfate-type Gal-6S epitopes also occur on colonic mucin); KEGG K01132 (GALNS). Included; broader than mucin.
- Considered and excluded: 3.1.6.8 cerebroside-sulfatase (arylsulfatase A) (acts on sulfatide / galactosylceramide-3-sulfate, not mucin); 3.1.6.12 N-acetylgalactosamine-4-sulfatase (GalNAc-4S of chondroitin / dermatan sulfate (GAG), not mucin); 3.1.6.13 iduronate-2-sulfatase (GAG (heparan / dermatan sulfate), not mucin); 3.1.6.18 glucuronate-2-sulfatase (GAG, not mucin).

## LPS / lipid A (Lpx) EC set

- Genes: 11; ECs present as a column of the PICRUSt2 EC table: 10/11 (missing: LpxT 2.7.4.29); with a KO in the PICRUSt2 KO table: 10/11; scoreable from neither table: LpxT 2.7.4.29.
- KOs in ko00540 of the PICRUSt2 pathway map file: 9/11; in map00540 of the KEGG snapshot: 11/11.
- LpxL / LpxP: user flagged LpxL and LpxP as sharing an EC; the supplied list gives 2.3.1.241 (LpxL) and 2.3.1.242 (LpxP). Verified: PICRUSt2 ko_info maps K02517 lpxL -> EC 2.3.1.241 and K12974 lpxP -> EC 2.3.1.242, and the KEGG REST snapshot (2026-12-14) gives the same two distinct ECs; both are kept as separate rows (before the dedicated ECs existed both genes carried the partial EC 2.3.1.-, the likely origin of the note).

| gene | ec | name | KO (PICRUSt2) | KO (KEGG 2026-12) | in EC table | in KO table | ko00540 (PICRUSt2 map) |
|---|---|---|---|---|---|---|---|
| LpxA | 2.3.1.129 | Acyl-[acyl-carrier-protein]--UDP-N-acetylglucosamine O-acyltransferase | K00677 | K00677 | True | True | K00677 |
| LpxB | 2.4.1.182 | Lipid-A-disaccharide synthase | K00748 | K00748 | True | True | K00748 |
| LpxC | 3.5.1.108 | UDP-3-O-acyl-N-acetylglucosamine deacetylase | K02535;K16363 | K02535;K16363 | True | True | K02535 |
| LpxD | 2.3.1.191 | UDP-3-O-(3-hydroxymyristoyl)glucosamine N-acyltransferase | K02536 | K02536 | True | True | K02536 |
| LpxH | 3.6.1.54 | UDP-2,3-diacylglucosamine diphosphatase | K03269 | K03269;K09949 | True | True | K03269 |
| LpxK | 2.7.1.130 | Tetraacyldisaccharide 4'-kinase | K00912 | K00912 | True | True | K00912 |
| WaaA (KdtA) | 2.4.99.12 | Lipid IV(A) 3-deoxy-D-manno-octulosonic acid transferase | K02527 | K02527 | True | True | K02527 |
| LpxL (HtrB) | 2.3.1.241 | Kdo(2)-lipid IV(A) lauroyltransferase | K02517 | K02517 | True | True | K02517 |
| LpxM (MsbB) | 2.3.1.243 | Lauroyl-Kdo(2)-lipid IV(A) myristoyltransferase | K02560 | K02560 | True | True | K02560 |
| LpxP | 2.3.1.242 | Kdo(2)-lipid IV(A) palmitoleoyltransferase | K12974 | K12974 | True | True |  |
| LpxT | 2.7.4.29 | Kdo2-lipid A phosphotransferase; lipid A undecaprenyl phosphotransferase; LpxT; YeiU |  | K19803 | False | False |  |

## Limits

- EC numbers group enzymes by reaction, not substrate: the set is 'mucin-degradation-capable'. The core tier is the specific claim; host_glycan and optional_sulfatase are sensitivity tiers.
- PICRUSt2 2.6.3 map files derive from an older KEGG release: KOs created later (K19803 lpxT, K25767 GH31 alpha-GalNAc-ase) are absent, and several core ECs have no EC column, so step 4 scores each tier on the ECs flagged `in_picrust2_ec_table` and reports the KO-table alternative where it exists.
- dbCAN substrate labels are family-level curation; one family (GH33) carries both a resolved EC (3.2.1.18) and an unresolvable one (2.4.1.-, trans-sialidase).
