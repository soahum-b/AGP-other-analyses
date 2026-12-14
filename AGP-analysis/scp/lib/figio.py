"""figio - write every matplotlib figure as PNG + SVG + PDF with one call.

Usage (from any step's main.py, run from inside its scp/<step>/ folder):

    import sys; sys.path.insert(0, "../lib")
    from figio import save_figure
    save_figure(fig, os.path.join(OUT_DIR, "my_figure"), dpi=200)   # -> my_figure.png, .svg, .pdf

The PNG name is unchanged relative to a plain ``fig.savefig("<x>.png")`` so report / README links keep working.
Text stays text in the vector files (svg.fonttype = 'none'; pdf.fonttype = 42 = TrueType, editable in Illustrator /
Inkscape).  Artists drawn with ``rasterized=True`` (the dense t-UMAP scatters) are rasterised at ``dpi`` inside the
SVG/PDF; everything else is vector.  ``extra`` is forwarded to ``fig.savefig`` for every format (e.g. bbox_inches).

2026-12-14: all figures also written as SVG and PDF (scp/lib/figio.py); PNG names unchanged.

2026-12-14 (panels): every multi-panel figure is also written panel by panel.  A step's main.py draws each panel a second
time on its own figure and calls ``save_panel(fig, OUT_DIR, "<combined_name>", "<panel_name>")``, which writes
``<OUT_DIR>/panels/<combined_name>__<panel_name>.{png,svg,pdf}`` and records the file; ``write_panels_readme(OUT_DIR, step)``
then lists combined figure -> panel files in ``<OUT_DIR>/panels/README.md``.  ``main.py --panels`` redraws from the step's
saved tables (like --figures-only) and writes the panels; the combined figures are unchanged.
"""

import os

import matplotlib

FORMATS = ("png", "svg", "pdf")
VECTOR_RC = {"svg.fonttype": "none", "pdf.fonttype": 42, "ps.fonttype": 42}
PANEL_REGISTRY = []   # (out_dir, combined_name, panel_name, png_path) in the order the panels were written


def save_figure(fig, path_without_ext, dpi=200, formats=FORMATS, **extra):
    """Write ``fig`` as <path>.png, <path>.svg and <path>.pdf; return the three paths (in that order).

    ``path_without_ext`` may carry a trailing .png/.svg/.pdf, which is stripped.  ``dpi`` applies to the PNG and to
    rasterised artists inside the vector files; pass ``dpi=None`` to use ``rcParams['savefig.dpi']``.
    """
    base, ext = os.path.splitext(path_without_ext)
    if ext.lower() not in {".png", ".svg", ".pdf"}:
        base = path_without_ext
    kw = dict(extra)
    if dpi is not None:
        kw["dpi"] = dpi
    paths = []
    with matplotlib.rc_context(VECTOR_RC):
        for fmt in formats:
            p = f"{base}.{fmt}"
            fig.savefig(p, format=fmt, **kw)
            paths.append(p)
    return tuple(paths)


def panel_figure(figsize=(4.4, 3.6), **kw):
    """A stand-alone single-axes figure for one panel (constrained layout); returns (fig, ax)."""
    import matplotlib.pyplot as plt
    kw.setdefault("constrained_layout", True)
    return plt.subplots(figsize=figsize, **kw)


def fit_text_to_figure(fig, frac=0.96):
    """Re-wrap any axes title, axis label or suptitle that is wider (taller, for rotated y-labels) than ``frac`` of the figure.

    Panels are drawn with the combined figure's font sizes on a much smaller canvas, so a title written for a 14-inch figure
    can run past a 4.6-inch one; this wraps such strings (textwrap, preserving explicit line breaks) and leaves the rest alone.
    """
    import textwrap
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    fw, fh = fig.bbox.width, fig.bbox.height
    texts = []
    for ax in fig.axes:
        texts += [(ax.title, "w"), (getattr(ax, "_left_title", None), "w"), (getattr(ax, "_right_title", None), "w"),
                  (ax.xaxis.label, "w"), (ax.yaxis.label, "h")]
    sup = getattr(fig, "_suptitle", None)
    if sup is not None:
        texts.append((sup, "w"))
    for t, dim in texts:
        if t is None or not t.get_text().strip():
            continue
        bb = t.get_window_extent(r)
        extent, limit = (bb.width, fw) if dim == "w" else (bb.height, fh)
        if extent <= frac * limit:
            continue
        lines = t.get_text().split("\n")
        longest = max(len(l) for l in lines)
        budget = max(20, int(longest * frac * limit / extent) - 1)
        t.set_text("\n".join(textwrap.fill(l, budget) if len(l) > budget else l for l in lines))


def save_panel(fig, out_dir, combined_name, panel_name, dpi=200, **extra):
    """Write one stand-alone panel as <out_dir>/panels/<combined_name>__<panel_name>.{png,svg,pdf}, close it, record it.

    Over-long titles / axis labels are wrapped to the figure width first (``fit_text_to_figure``) and the files are written with
    ``bbox_inches='tight'`` unless the caller passes its own, so no label is clipped.
    """
    import matplotlib.pyplot as plt
    pdir = os.path.join(out_dir, "panels")
    os.makedirs(pdir, exist_ok=True)
    safe = "".join(ch if (ch.isalnum() or ch in "-_.") else "_" for ch in str(panel_name))
    fit_text_to_figure(fig)
    extra.setdefault("bbox_inches", "tight")
    paths = save_figure(fig, os.path.join(pdir, f"{combined_name}__{safe}"), dpi=dpi, **extra)
    plt.close(fig)
    PANEL_REGISTRY.append((os.path.abspath(out_dir), combined_name, safe, paths[0]))
    return paths


def panel_count(out_dir):
    """Number of panels written to <out_dir>/panels in this process."""
    return sum(1 for r in PANEL_REGISTRY if r[0] == os.path.abspath(out_dir))


def write_panels_readme(out_dir, step, note=""):
    """List combined figure -> panel files for the panels written to <out_dir>/panels in this process; returns the path."""
    recs = [r for r in PANEL_REGISTRY if r[0] == os.path.abspath(out_dir)]
    pdir = os.path.join(out_dir, "panels")
    os.makedirs(pdir, exist_ok=True)
    by_fig = {}
    for _, comb, pan, png in recs:
        by_fig.setdefault(comb, []).append((pan, os.path.basename(png)))
    lines = [f"# Panels of step {step}", "",
             "Every multi-panel figure of this step is also written panel by panel (2026-12-14, `main.py --panels`): one stand-alone figure per panel, "
             "with its own title, axis labels, legend and colour bar, redrawn from the step's saved tables - no statistic is recomputed. "
             "Each panel exists as `.png`, `.svg` and `.pdf` (same base name). The combined figures in the parent folder are unchanged.", ""]
    if note:
        lines += [note, ""]
    lines += [f"{len(recs)} panels from {len(by_fig)} combined figures.", "", "| combined figure | panel | file |", "|---|---|---|"]
    for comb, items in by_fig.items():
        for pan, png in items:
            lines.append(f"| {comb}.png | {pan} | {png} |")
    path = os.path.join(pdir, "README.md")
    with open(path, "w") as fh:
        fh.write("\n".join(lines) + "\n")
    return path
