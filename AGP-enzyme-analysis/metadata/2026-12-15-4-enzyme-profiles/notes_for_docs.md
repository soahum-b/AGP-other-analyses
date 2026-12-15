# notes_for_docs - 2026-12-15-4-enzyme-profiles (cohort primary)

## README step row

| 4 | enzyme profiles and scores | `scp/2026-12-15-4-enzyme-profiles/main.py` | step-2 `EC_unstrat.tsv.gz`, `EC_predicted.tsv.gz`, `marker_nsti.tsv.gz`, step-1 `table.biom`, step-3 sets, AGP steps 18 / 25 / 26 | `metadata/2026-12-15-4-enzyme-profiles/enzyme_scores.csv` (4 scores x 9,127 samples; cluster only), `sample_enzyme_profiles.csv` (39 scoreable ECs; cluster only), `genus_contributions_<set>.csv` (top 30 genera), `score_summary_by_group.csv`, `nsti_check.csv`, 6 figures + panels |

## Decisions rows

| relative abundance = copies / total EC copies of the sample (ppm) | removes the per-sample scale of PICRUSt2 copies (depth x genome content) so that scores compare across samples |
| scores sum relative abundances over the SCOREABLE ECs of a set; unscoreable ECs are excluded, not zero | 5 of 10 core, 9 of 30 host-glycan and 1 of 11 Lpx ECs are not PICRUSt2 EC columns; a zero would misstate the evidence |
| genus contributions recomputed from the sparse normalised ASV table x EC_predicted rather than PICRUSt2 --strat | identical arithmetic (checked against EC_unstrat, max abs difference 6.98e-10 copies), without the per-ASV stratified table of 300k ASVs x 9k samples |
| sensitivity branches (noabx, noabx-all) not run | they have no PICRUSt2 run (step 2 was run for the primary cohort only); the script reads sensitivity/<name>/ when AGP_COHORT is set |

## METHODS paragraph

Per-sample enzyme profiles. From the PICRUSt2 EC table (3,027 ECs x 9,127 samples) the copies of every scoreable EC of the mucin-degradation set (core 5, host-glycan 21, sulfatase 3) and of the lipid A set (10 ECs) were expressed as parts per million of the sample's total EC copies, and four scores were formed as sums of these relative abundances: mucin_core_score, mucin_broad_score (core + host-glycan), mucin_sulfatase_score and lps_score. ECs absent from the PICRUSt2 EC table (3.2.1.111, 3.2.1.217, 3.2.1.49, 3.2.1.63, 4.2.2.15, 3.2.1.-, 3.2.1.102, 3.2.1.103, 3.2.1.106, 3.2.1.114, 3.2.1.129, 3.2.1.167, 3.2.1.36, 3.2.1.53, 4.2.2.14, 2.4.1.-, 3.2.1.-, 2.7.4.29) were excluded rather than scored as zero. The genus contribution to each set was computed as the normalised ASV abundance (counts / predicted 16S copies, ASVs with NSTI <= 2; PICRUSt2's seqtab_norm) multiplied by the ASV's predicted copies of the set's ECs, summed over the ASVs of each Greengenes2 genus (AGP step 18; 2,927 genus labels), and reported as the share of the cohort total and as the median per-sample share. Scores were summarised by FFQ protocol, by genus microbiotype and by DMM component (Kruskal-Wallis), and correlated (Spearman) with the per-sample abundance-weighted NSTI as an artefact check.

## RESULTS paragraph

Across 9,127 samples the mucin core score had a median of 7,899.7 (5,949.5-10,237.7) ppm, the broad score 14,139.9 (11,246.8-17,426.1) ppm, the sulfatase score 571.3 (358.7-826.0) ppm and the LPS score 5,428.6 (4,022.3-6,834.4) ppm. By protocol (V4 / V5 / mexico-V5 medians) the core score was 7,695 / 10,217 / 6,921 ppm (Kruskal-Wallis p = 3.9e-62) and the LPS score 5,129 / 7,209 / 5,688 ppm (p = 7.5e-73). By genus microbiotype (UPF-low / neutral / UPF-high) the core score was 7,082 / 8,272 / - ppm (p = 1.3e-66) and the LPS score 4,959 / 5,573 / - ppm (p = 2.8e-23). The top contributing genera were: mucin core - Bacteroides_H_857956 46%, Phocaeicola_A 16%, Akkermansia 6%, Parabacteroides_B_862066 4%, Prevotella 4%; mucin broad - Bacteroides_H_857956 43%, Phocaeicola_A 13%, Akkermansia 4%, Parabacteroides_B_862066 4%, Blautia_A_141781 3%; LPS - Bacteroides_H_857956 36%, Phocaeicola_A 11%, Prevotella 8%, Alistipes_A_871400 6%, Parabacteroides_B_862066 5%. Spearman correlations with the sample NSTI were mucin_core_score -0.17, mucin_broad_score -0.21, mucin_sulfatase_score -0.24, lps_score -0.05.

## Not run

Sensitivity branches noabx / noabx-all: no PICRUSt2 run exists for them (step 2 primary only); rerun this step with AGP_COHORT=<branch> once step 2 has been run there.
