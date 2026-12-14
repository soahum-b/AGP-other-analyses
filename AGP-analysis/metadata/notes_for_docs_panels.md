# notes_for_docs_panels.md - AGP-analysis (2026-12-14, panel-split track)

Not applied to README.md / METHODS_AND_RESULTS.md by this track (another agent is editing them). Copy the rows below.

## README decisions table - new row

| 2026-12-14 | every multi-panel figure is also written panel-by-panel under metadata/<step>/panels/ (--panels mode); combined figures unchanged |

Detail for the row: the user found the combined figures too crowded. `scp/lib/figio.py` gained `panel_figure`, `save_panel`,
`fit_text_to_figure`, `panel_count` and `write_panels_readme`: `save_panel(fig, OUT_DIR, "<combined>", "<panel>")` writes
`metadata/<step>/panels/<combined>__<panel>.{png,svg,pdf}` (titles and axis labels longer than the small canvas are wrapped, files are
written with `bbox_inches='tight'`) and `write_panels_readme` lists combined figure -> panel files in `metadata/<step>/panels/README.md`.
Steps 27, 28, 29, 30, 31, 32 and 33 gained a `--panels` flag: it behaves like `--figures-only` (every figure is redrawn from the step's own
saved CSV outputs; no statistic is recomputed, no table / codebook / report / commands.sh is touched) and in addition draws every panel of
every multi-panel figure a second time as a stand-alone figure with its own title (cohort, K, contrast), axis labels, legend and colour
bar. A full run of these steps now writes the panels too; plain `--figures-only` still redraws only the combined figures. The combined
figures are unchanged by design, and in the redraw their PNGs came back byte-identical (md5) to the previous ones.

What one panel is, per figure: step 27 `tumap_components_by_K` one map per K = 2..10 (9), `tumap_phenograph_upf_hei` 4,
`tumap_upf_weight` 4; step 28 `diet_by_component_K{2,3,4,10}` the four box panels and the HEI-component heat map (5 per K); step 29
`forest_<contrast>` one forest per clustering (3), `forest_<contrast>_allK` one per clustering K = 2..10 + Phenograph (10),
`forest_tumap_<contrast>_allK` forest + surviving-clusters map + labelled all-clusters map per clustering (30),
`tumap_enriched_clusters_<contrast>` one map per clustering (3), `enrichment_by_K` Cramer's V / extreme odds ratios / surviving clusters (3);
step 30 `permanova_upf_r2` one lollipop panel per distance matrix (5 in primary; 1 in the sensitivity branches, which have only the genus
Bray-Curtis matrix); step 31 `alpha_vs_upf` one per alpha metric (4), `alpha_vs_diet_heatmap` one per exposure, each with its own colour bar
(4); step 32 `volcano_upf_hei` one per exposure (2; `forest_top_hits` is single-panel already); step 33 `tumap_signature_weights` and
`signature_top_genera` one per enterosignature (5 each), `signature_weights_by_dmm` one per K (2). Steps 27.2 and 34 are single-panel
already and were left alone; steps 23 and 25 produce no figures.

Redraw run: `sbatch panels-redraw.sbatch` (AGP-analysis root; jobs 12514998 and 12516212 - the second after `figio.save_panel` gained the
title wrapping; log `metadata/panels-redraw_<job>.out`, summary `metadata/panels-redraw-summary_<job>.txt`). Every step returned rc = 0;
the md5 of every CSV / TSV / MD / SH / RDS / TXT output was identical before and after, and so was the md5 of every combined PNG. Step 29 was
redrawn once more interactively (same script, `--panels`, all three cohorts) after four three-line panel titles added during review were
reverted at the user's request. That interactive run rewrote the combined PNGs (as every `--panels` / `--figures-only` run does; mtimes
2026-12-14) while the tables kept their 2026-12-13 mtimes; a subsequent `--figures-only` redraw reproduced the current combined PNGs
byte-for-byte (md5 identical, 17 per cohort) and left every CSV/MD md5 unchanged, and the sbatch runs had already shown that this
deterministic redraw equals the pre-track PNGs, so the combined figures are unchanged in content and bytes.

Panel PNG counts (primary / noabx / noabx-all): step 27 17 / 17 / 17; step 28 20 / 20 / 20; step 29 187 / 187 / 187; step 30 5 / 1 / 1;
step 31 8 / - / - (primary-cohort step); step 32 2 / 2 / 2; step 33 12 / 12 / 12 - 251 / 239 / 239, 729 in AGP-analysis. SVG and PDF
twins of every panel exist on the cluster only; the Mac mirror carries the PNGs and the panels/README.md files.

Code fixes recorded here (no number changes): none in AGP-analysis.

## README step table - no new step rows

The change is a figure-output change inside existing steps; no numbers changed.

## METHODS_AND_RESULTS.md - one sentence for the "Software / reproducibility" paragraph

"Every multi-panel figure is also written panel by panel (`metadata/<step>/panels/<figure>__<panel>.{png,svg,pdf}`, `main.py --panels`),
redrawn from the saved tables without recomputing any statistic; the combined figures are unchanged."
