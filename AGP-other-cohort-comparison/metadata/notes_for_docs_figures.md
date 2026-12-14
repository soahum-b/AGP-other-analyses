# notes_for_docs_figures.md - AGP-other-cohort-comparison (2026-12-14, figure-format track)

Not applied to README.md / METHODS_AND_RESULTS.md by this track (another agent is editing them). Copy the rows below.

## README decisions table - new rows

| 2026-12-14 | all figures also written as SVG and PDF (scp/lib/figio.py); PNG names unchanged |
| 2026-12-14 | cohort-comparison step 4: the same-stool pair figure is also written as three figures on identical axes - `fig_pairs_tumap_16s` (16S profiles only), `fig_pairs_tumap_wgs` (WGS profiles only), `fig_pairs_tumap_pairs` (both + grey segments, = `fig_pairs_tumap`) - user request |
| 2026-12-14 | cohort-comparison step 3 writes `loco_roc_curves.csv` (ROC curves of the LOCO forest) so `--figures-only` can redraw `fig_loco_roc`; the 2026-12-14 redraw recomputed the seeded LOCO forest once for the curves (AUCs checked against loco_auc.csv, which was not rewritten); MMUPHin was not re-run |

Detail: `lib/figio.py` (reached by each pipeline through `scp/lib -> ../../lib`) provides `save_figure(fig, path_without_ext, dpi)`, writing
`<x>.png`, `<x>.svg`, `<x>.pdf` (text kept as text). cohort-comparison steps 1-4 use it (dpi 300 as before) and all four gained `--figures-only`
(re-read their own CSV outputs, redraw, touch nothing else). UPMC-adjuvant, UPMC-advanced, PRIMM and MD Anderson pipelines produce no figures - nothing to patch.

## cohort-comparison step-4 report - Outputs list

Add `fig_pairs_tumap_16s.png`, `fig_pairs_tumap_wgs.png`, `fig_pairs_tumap_pairs.png` (each with .svg/.pdf) - already in the Outputs list of main.py
for the next full run; the current report.md predates them (not rewritten by the figures-only redraw).

## METHODS_AND_RESULTS.md - one sentence

"All figures are written as PNG, SVG and PDF with editable text (`lib/figio.py`); each step has a `--figures-only` mode that redraws from the saved tables."
