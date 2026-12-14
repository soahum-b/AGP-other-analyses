# notes_for_docs - steps 14.3 and 24.3 (reviewed NOVA key), step-25 patch, tail-chain3 (2026-12-13)

Written by the sub-agent for the lead; nothing below was applied to README.md or METHODS_AND_RESULTS.md. Every number is copied
from metadata/2026-12-13-14.3-nova-reviewed-key/{report.md,comparison_with_14.2_by_protocol.csv} and
metadata/2026-12-13-24.3-link-hei-upf-reviewed/{report.md,upf_replacement_by_protocol.csv} of the three trees.

## README step rows (AGP-analysis and both branch READMEs)

| step | folder | what | key outputs |
|---|---|---|---|
| 14.3 | scp/2026-12-13-14.3-nova-reviewed-key | NOVA groups / UPF share with the REVIEWED key `scp/reference/nova_classification/nova_all_protocols_v3.csv` (v2 + the user's review of the 45 assignments of 2026-12-13; 10 mexico-V5-only columns change). Supersedes 14.2's UPF values; same script otherwise. Asserts V4 and V5 unchanged. | metadata/2026-12-13-14.3-nova-reviewed-key/agp_metadata_cohort_nova.tsv.gz, comparison_with_14.2_by_protocol.csv, mexicoV5_quartile_changes.csv, upf_by_protocol.csv, nova_v3_changes_2026-12-13.csv, report.md |
| 24.3 | scp/2026-12-13-24.3-link-hei-upf-reviewed | Step 24.2 (HEI-2010 for all protocols) plus replacement of the 27 NOVA/UPF columns of the step-20 (branches: step-17) table by the 14.3 values. Same filenames as 24.2, own folder. | metadata/2026-12-13-24.3-link-hei-upf-reviewed/agp_metadata_cohort_hei.tsv.gz, upf_replacement_by_protocol.csv, report.md |

## Decisions rows

| date | decision |
|---|---|
| 2026-12-13 | User review of the 45 NOVA assignments applied as key v3 (`nova_all_protocols_v3.csv`, built by `scp/reference/nova_classification/apply_review_2026-12-13.py` from the v2 key and `nova_assignments_reviewed_2026-12-13.csv`). 25 of 45 rows carry a decision, 10 differ from v2: review_id 6 Pozole 1->3, 7 Hot chilies 1->4, 9 Vegetable pancakes 1->3, 10 Fried plantain 1->4, 32 Vegetable shortening 2->1, 35 Semi-skimmed-milk hot chocolate 3->1, 38 Japanese nuts 4->1, 39 Yogurt drink with fruit (whole milk) 4->1, 44 Atole nondairy milk + water 4->1, 45 Atole with nondairy milk 4->1. nova_group_sensitivity follows nova_group (the two agreed for all 45 rows in v2); confidence / high-confidence set / beverage flag unchanged. FLAG: review_id 32's comment says "processed fat" while the decision is NOVA 1 - applied as written; the lead should confirm with the reviewer. |
| 2026-12-13 | 14.2 and 24.2 are NOT edited or re-run; 14.3 / 24.3 are sub-steps that supersede their UPF values. The 14.2/24.2 tables stay on disk as the pre-review reference. |
| 2026-12-13 | Step 25 reads the HEI/UPF table through the environment variable `AGP_HEI_STEP` (default `2026-12-13-24.2-link-hei-all-protocols`, so nothing changes when unset; `2026-12-13-24.3-link-hei-upf-reviewed` = reviewed key). Only `META` was changed and the input path is now printed in the report's first line. Steps 26-29 need no change: they read step 25's `agp_metadata_cohort_microbiotype_final.tsv.gz` / `resolve/assignments_all_K.csv` and step 26's outputs, never a 24.x table directly. Steps 30-33 (other track) read 24.2 directly and were NOT touched (rule 7): their `META` constants need the same one-line change before they are re-run on the reviewed key. |
| 2026-12-13 | `tail-chain3.sbatch` (AGP root, sensitivity/noabx, sensitivity/noabx-all) exports `AGP_HEI_STEP=2026-12-13-24.3-link-hei-upf-reviewed` and runs 25 -> 26 -> 27 -> 28 -> 29 in one allocation (16 CPU / 96 GB / 16 h, same pattern as tail-chain.sbatch; step 26 re-runs R fully). The re-run OVERWRITES the step 25-29 outputs in place (lead's design); the chain first copies the pre-run report.md / codebooks / CSV / txt / sh files of those five steps to `metadata/pre-tail-chain3-snapshot-<timestamp>/`. Steps 30-33 are appended behind a guard and are SKIPPED (with a message in the .out) until their main.py contains `AGP_HEI_STEP`. NOT SUBMITTED. |
| 2026-12-13 | Branch `env.sh` files got a commented `# export AGP_HEI_STEP=...` line (inactive). `make_branch.py` was not re-run (it rewrites the branch README/env.sh); the 14.3 / 24.3 symlinks were created by hand with the same `../../../../scp/<step>/main.py` pattern. |

## METHODS paragraph (cite as [14.3], [24.3])

The 45 NOVA assignments made for the Nov2022 VioScreen items without a prior key entry were reviewed by the study team on 2026-12-13;
ten mexico-V5-only items changed group (two to NOVA 3, two to NOVA 4, six to NOVA 1) and the reviewed key (v3) was applied as
step 14.3 [14.3], which re-derives every NOVA / UPF measure with the same code as step 14.2. Because every changed item is asked
only on the mexico-V5 instrument, the V4 and V5 values are identical to step 14.2 (asserted in the script). Among the mexico-V5
respondents of the primary cohort (n = 185), 141 UPF % energy values changed (median
30.9 -> 31.5 %; 14.3 minus 14.2 ranging from -22.4 to +4.4 points), the within-protocol quartile cut-points moved from
23.3 / 30.9 / 38.9 to 22.9 / 31.5 / 38.3 % energy, 21 respondents (11.4 %) changed
within-protocol UPF quartile (all by one quartile), and the Spearman correlation between the 14.2 and 14.3 values was 0.9888.
The high-confidence variant is unaffected (none of the ten items is in the high-confidence set). Step 24.3 [24.3] carries the
reviewed values into the cohort table (27 columns replaced; HEI unchanged); the HEI-UPF Spearman correlation moved from
-0.113 to -0.112 (n = 2,455). The sensitivity branches behave alike (table below).

## Numbers for the lead (per tree; from comparison_with_14.2_by_protocol.csv and the 24.2 / 24.3 reports)

| tree | mexico-V5 n | median UPF % energy 14.2 -> 14.3 | mexico-V5 cut-points Q25/Q50/Q75 14.2 -> 14.3 | values changed | quartile changes | rho 14.2 vs 14.3 | V4 / V5 n (changed) | HEI-UPF rho 24.2 -> 24.3 |
|---|---|---|---|---|---|---|---|---|
| primary | 185 | 30.9 -> 31.5 | 23.3 / 30.9 / 38.9 -> 22.9 / 31.5 / 38.3 | 141 | 21 (11.4%) | 0.9888 | 1625 / 687 (0 / 0 changed) | -0.113 -> -0.112 |
| noabx | 297 | 31.8 -> 31.7 | 23.8 / 31.8 / 39.0 -> 24.2 / 31.7 / 38.3 | 229 | 29 (9.8%) | 0.9863 | 2132 / 978 (0 / 0 changed) | -0.157 -> -0.156 |
| noabx-all | 300 | 31.6 -> 31.6 | 23.7 / 31.6 / 38.9 -> 24.2 / 31.6 / 38.2 | 232 | 31 (10.3%) | 0.9861 | 2321 / 1023 (0 / 0 changed) | -0.161 -> -0.160 |

Per protocol, median UPF % energy (14.2 -> 14.3), values changed, within-protocol quartile changes, Spearman rho:

| tree | protocol | n | median 14.2 | median 14.3 | values changed | quartile changes | rho |
|---|---|---|---|---|---|---|---|
| primary | V4 | 1625 | 21.3 | 21.3 | 0 | 0 | 1.0000 |
| primary | V5 | 687 | 33.5 | 33.5 | 0 | 0 | 1.0000 |
| primary | mexico-V5 | 185 | 30.9 | 31.5 | 141 | 21 | 0.9888 |
| noabx | V4 | 2132 | 21.7 | 21.7 | 0 | 0 | 1.0000 |
| noabx | V5 | 978 | 33.7 | 33.7 | 0 | 0 | 1.0000 |
| noabx | mexico-V5 | 297 | 31.8 | 31.7 | 229 | 29 | 0.9863 |
| noabx-all | V4 | 2321 | 21.8 | 21.8 | 0 | 0 | 1.0000 |
| noabx-all | V5 | 1023 | 33.9 | 33.9 | 0 | 0 | 1.0000 |
| noabx-all | mexico-V5 | 300 | 31.6 | 31.6 | 232 | 31 | 0.9861 |

Quartile transitions, primary mexico-V5 (14.2 rows x 14.3 columns, from the 14.3 report): Q1 44/3/0/0, Q2 3/39/4/0, Q3 0/4/39/3, Q4 0/0/4/42.
Note: n for V4 differs between the 14.3 table (step-13 cohort, 1,625 V4 respondents) and the 24.3 table (step-20 cohort, 1,583);
mexico-V5 counts are identical in both.

## Patched / new files (Mac mirror paths under /Users/soahum/Projects/AGP/AGP-analysis; identical on the cluster under /ix1/ddavar/AGP/AGP-analysis)

- scp/2026-12-11-25-diet-aligned-microbiotypes/main.py - sha256 before f47b6989a54db9fe0653fd7780721012abf6b97cab212aab13d72d4d8a59526b, after 235317448d88715f9f878287eaa6493bc764a0cf961f94417334806dfb6c28f9 (META via AGP_HEI_STEP; input path in report)
- scp/2026-12-13-14.3-nova-reviewed-key/main.py (new), scp/2026-12-13-24.3-link-hei-upf-reviewed/main.py (new)
- scp/reference/nova_classification/: apply_review_2026-12-13.py, nova_assignments_reviewed_2026-12-13.csv, nova_all_protocols_v3.csv, nova_v3_changes_2026-12-13.csv (new); nova_all_protocols_readme.md (section "Review of 2026-12-13 (v3)" appended)
- tail-chain3.sbatch in the AGP root, sensitivity/noabx/, sensitivity/noabx-all/ (new; not submitted); sensitivity/*/env.sh (commented line appended; cluster only)

## Open items for the lead
1. Confirm review_id 32 (Vegetable shortening: comment "processed fat", decision NOVA 1).
2. Steps 30-33: add `HEI_STEP = os.environ.get("AGP_HEI_STEP", "2026-12-13-24.2-link-hei-all-protocols")` and build META from it (as step 25) once that track is finished; tail-chain3 then runs them automatically.
3. Submit the three tail-chain3.sbatch files (`sbatch --cluster=htc <root>/tail-chain3.sbatch`) after the other track finishes; noabx-all's step 26 previously ended non-zero after writing all outputs (tail-chain2 resumed with `--report-only`) - watch for that.
4. After the chains finish, METHODS_AND_RESULTS.md numbers for steps 25-29 must be re-read from the new reports; the pre-run numbers are kept in metadata/pre-tail-chain3-snapshot-*/.
