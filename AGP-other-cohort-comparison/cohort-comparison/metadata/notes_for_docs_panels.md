# notes_for_docs_panels.md - cohort-comparison (2026-12-14, panel-split track)

Not applied to README.md / METHODS_AND_RESULTS.md by this track. Copy the rows below.

## README decisions table - new row

| 2026-12-14 | every multi-panel figure is also written panel-by-panel under metadata/<step>/panels/ (--panels mode); combined figures unchanged |

Detail for the row: `lib/figio.py` (shared with AGP-analysis `scp/lib/figio.py`, identical file) gained `panel_figure`, `save_panel`,
`fit_text_to_figure`, `panel_count` and `write_panels_readme`; `save_panel` writes `metadata/<step>/panels/<combined>__<panel>.{png,svg,pdf}`
(over-long titles wrapped, `bbox_inches='tight'`) and `write_panels_readme` lists combined figure -> panel files in `panels/README.md`.
Steps 1-4 gained a `--panels` flag: like `--figures-only` (figures redrawn from the saved tables - assignments, component shares,
or_per_cohort, meta_random_effects, pcoa / discrete_structure / loco_roc_curves, pairs / shares / agreement tables - no statistic recomputed),
plus every panel of every multi-panel figure as a stand-alone figure with its own title, axis labels and legend. A full run writes the panels
too. Combined figures unchanged (their PNGs were byte-identical after the redraw).

What one panel is: step 1 `fig_tumap_cohorts` one map per cohort (5: UPMC-adjuvant, UPMC-advanced, PRIMM, MDAnderson-16S, MDAnderson-WGS),
`fig_component_shares` one bar chart per K = 2, 4, 8, 10 (4); step 2 `fig_forest_components_<ref>_K<K>` one forest per component
(2 + 4 + 10 + 10 = 26), `fig_forest_upf_groupings` one forest per grouping (6); step 3 `fig_pcoa_before_after` before / after (2),
`fig_discrete_structure` one per cohort (5), `fig_loco_roc` one per feature set with every held-out cohort as a curve (3);
step 4 `fig_shares_by_assay` one per K (4), `fig_agreement` % agreement per reference fit (primary, noabx) plus one Cohen's-kappa panel
drawn from the same `agreement_by_K.csv` (3; the kappa panel is new, not a split of the combined figure). The four `fig_pairs_tumap*` figures
are single-panel already and are not repeated.

Redraw run: part of `AGP-analysis/panels-redraw.sbatch` (jobs 12514998, 12516212; summary `AGP-analysis/metadata/panels-redraw-summary_<job>.txt`).
rc = 0 for every step; md5 of every non-figure output unchanged; combined PNG md5 identical. Panel PNG counts: step 1 9, step 2 32, step 3 10,
step 4 7 - 58. SVG/PDF twins on the cluster only; the Mac mirror carries PNGs and panels/README.md.

Code fix recorded here (no number changes): step 1 `main.py` - after `draw_figures(...)` in a full run the script called `plt.close(fig)`
with `fig` undefined in that scope (left over when the figures moved into `draw_figures` for the figio change); a full re-run would have
stopped with NameError before writing its report. Replaced by `plt.close("all")`. No output changed (the step was not re-run; `--panels` only).

## README step table - no new step rows

## METHODS_AND_RESULTS.md - one sentence for the software paragraph

"Every multi-panel figure is also written panel by panel (`metadata/<step>/panels/`, `main.py --panels`), redrawn from the saved tables;
the combined figures are unchanged."
