# Variable codebook - 2026-12-14-3-enzyme-reference-sets

| file | variable | description |
|---|---|---|
| mucin_degradation_ec_set.csv | ec | EC number (level 4; '-' = unresolvable) |
| mucin_degradation_ec_set.csv | tier | core (acts on the mucin O-glycan) / host_glycan (broader host-glycan enzyme) / optional_sulfatase (curated, not dbCAN) |
| mucin_degradation_ec_set.csv | resolvable / unresolvable | False/True when the EC ends in '-' |
| mucin_degradation_ec_set.csv | enzyme_names_dbcan | dbCAN Name strings of the selected rows carrying this EC (;-joined, unique) |
| mucin_degradation_ec_set.csv | enzyme_name_picrust2 / enzyme_name_kegg | EC name from PICRUSt2 ec_level4_info / KEGG list/enzyme snapshot |
| mucin_degradation_ec_set.csv | cazy_families / n_cazy_families | CAZy families whose selected dbCAN rows carry this EC |
| mucin_degradation_ec_set.csv | substrate_terms | dbCAN Substrate_curated strings of those rows |
| mucin_degradation_ec_set.csv | substrate_class | keyword class of the substrate (mucin / sialic acid / fucoside / blood group / HMO / GAG / N-glycan / glycosphingolipid / other) |
| mucin_degradation_ec_set.csv | subfamily_support / n_subfamily_proteins | dbCAN subfamilies (of those families) with this EC and their characterised protein counts (subfam_EC_mapping) |
| mucin_degradation_ec_set.csv | in_picrust2_ec_table | EC is a column of PICRUSt2 default prokaryotic ec.txt.gz |
| mucin_degradation_ec_set.csv | kegg_ko | KO(s) whose PICRUSt2 ko_info description carries [EC:this EC] |
| mucin_degradation_ec_set.csv | kegg_ko_current | KO(s) linked to the EC in KEGG REST link/ko/ec, snapshot 2026-12-14 |
| mucin_degradation_ec_set.csv | kegg_ko_names | KO descriptions |
| mucin_degradation_ec_set.csv | kegg_ko_in_picrust2_ko_table / in_picrust2_ko_table | KOs (any) that are columns of PICRUSt2 prokaryotic ko.txt.gz |
| mucin_degradation_ec_set.csv | ko_source | where the KO ids came from |
| mucin_degradation_ec_set.csv | source / note | dbCAN or curated; decisions and caveats for the row |
| mucin_degradation_family_ec_rows.csv | all | selected dbCAN rows (family x EC) with tier, substrate class, names_mucin, unresolvable, selection_basis |
| unresolvable_ecs.csv | all | subset of the family rows whose EC ends in '-', with why_unresolvable |
| lps_lipidA_ec_set.csv | gene / ec / enzyme_name | user-supplied gene, EC and the PICRUSt2 (or KEGG) EC name |
| lps_lipidA_ec_set.csv | kegg_ko / kegg_ko_current / kegg_ko_names / kegg_ko_in_picrust2_ko_table / in_picrust2_ko_table / ko_source | as in the mucin table |
| lps_lipidA_ec_set.csv | in_picrust2_ec_table | EC is a column of PICRUSt2 prokaryotic ec.txt.gz |
| lps_lipidA_ec_set.csv | in_kegg_map00540_picrust2_mapfile / in_kegg_map00540_current | KOs of the gene in ko00540 per PICRUSt2 KEGG_pathways_to_KO.tsv / KEGG snapshot |
| lps_lipidA_ec_set.csv | metacyc_pathways_picrust2 | prokaryotic MetaCyc pathways (PICRUSt2 filtered set) containing a reaction of this EC |
| lps_lipidA_ec_set.csv | pathway / source / note | pathway label; provenance; LpxL/LpxP and scoreability notes |
