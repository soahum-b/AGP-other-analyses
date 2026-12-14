# notes_for_docs_figures.md - AGP-analysis (2026-12-14, figure-format track)

Not applied to README.md / METHODS_AND_RESULTS.md by this track (another agent is editing them). Copy the rows below.

## README decisions table - new row

| 2026-12-14 | all figures also written as SVG and PDF (scp/lib/figio.py); PNG names unchanged |

Detail for the row: `scp/lib/figio.py` provides `save_figure(fig, path_without_ext, dpi=200)` which writes `<x>.png`, `<x>.svg` and `<x>.pdf`
(text kept as text: `svg.fonttype = 'none'`, `pdf.fonttype = 42`; rasterised scatters stay rasterised at `dpi`). Every `fig.savefig('<x>.png')` in
steps 27, 28, 29, 30, 31, 32, 33 became `save_figure(fig, '<x>')`. Steps 27, 28, 30, 31, 32, 33 gained a `--figures-only` flag (step 29 already had one)
that re-reads the step's own CSV outputs and redraws without recomputing statistics; tables, codebooks, reports and commands.sh are not touched.
The step-26 R script (`tumap_phenograph_mcculloch.R`) now writes each PDF also as SVG via `svg()`; because step 26 was NOT re-run, the SVGs that exist
today next to the step-26 PDFs were converted from the saved PDFs with `pdftocairo -svg` (poppler), not drawn by R - a future step-26 run replaces them.
Steps 23 and 25 produce no figures (tables only), so nothing was patched there.

Redraw run: `sbatch figs-redraw.sbatch` (AGP-analysis root; job 12509969; log `metadata/figs-redraw_<job>.out`, summary `metadata/figs-redraw-summary_<job>.txt`)
ran `--figures-only` for steps 27-33 in primary, sensitivity/noabx and sensitivity/noabx-all and md5-checked every non-figure output before and after.

## README step table - no new step rows

The change is a format change inside existing steps; no numbers changed (md5 of every CSV/TSV/MD/SH output identical before and after the redraw -
see the summary file).

## METHODS_AND_RESULTS.md - one sentence for the "Software / reproducibility" paragraph

"All figures are written as PNG (200 dpi), SVG and PDF with editable text (`scp/lib/figio.py`); figure-producing steps have a `--figures-only` mode
that redraws from the saved tables without recomputing statistics."
