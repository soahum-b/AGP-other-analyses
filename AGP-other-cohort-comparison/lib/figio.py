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
"""

import os

import matplotlib

FORMATS = ("png", "svg", "pdf")
VECTOR_RC = {"svg.fonttype": "none", "pdf.fonttype": 42, "ps.fonttype": 42}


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
