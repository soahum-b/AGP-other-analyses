"""
Shared helper: write a codebook (every variable, every response, counts) for a metadata table.

Lives at scp/lib/codebook/main.py. Every step imports it with:
    sys.path.insert(0, "../lib"); from codebook.main import write_variable_codebook
"""

import numpy as np
import pandas as pd


def write_variable_codebook(table, md_path, csv_path, title, subset=None, subset_label="", max_levels=40):
    """Write one section per variable listing every response and its count.

    table        DataFrame with every column as text; "" means missing.
    title        first line of the Markdown file.
    subset       optional boolean Series; if given, a second count column is added for the
                 rows where it is True (labelled `subset_label`).
    max_levels   variables with more distinct values than this get a numeric summary
                 (if numeric) or a top-10 list instead of the full response list.

    Also writes a long-format CSV twin: variable, response, n [, n_<subset>].
    Returns (number of populated variables, number of empty variables).
    """
    n_all = len(table)
    md = [f"# {title}", "", f"All counts are over n = {n_all:,} samples."]
    if subset is not None:
        md[-1] += f" A second column gives counts within {subset_label} (n = {int(subset.sum()):,})."
    md += ["Blank = missing after removing Qiita missing codes.", ""]

    long_rows, empty = [], []
    for col in table.columns:
        values = table[col].astype(str)
        present = values != ""
        if present.sum() == 0:
            empty.append(col)
            continue

        n_levels = values[present].nunique()
        head = f"non-missing: {present.sum():,} of {n_all:,} ({100 * present.mean():.1f}%)"
        if subset is not None:
            head += f"; within {subset_label}: {(present & subset).sum():,} of {int(subset.sum()):,}"
        md += [f"### {col}", "", head + f"; distinct values: {n_levels:,}", ""]

        numeric = pd.to_numeric(values[present], errors="coerce")
        if numeric.notna().mean() > 0.98 and n_levels > max_levels:
            md += _numeric_summary(numeric, values, present, subset, subset_label)
            continue

        counts = values[present].value_counts()
        shown = counts if n_levels <= max_levels else counts.head(10)
        label = "response" if n_levels <= max_levels else f"response (top 10 of {n_levels:,})"
        counts_sub = values[present & subset].value_counts() if subset is not None else None

        header = f"| {label} | n |" + (f" n {subset_label} |" if subset is not None else "")
        md += [header, "|---|---|" + ("---|" if subset is not None else "")]
        for resp, n in shown.items():
            row = {"variable": col, "response": resp, "n": int(n)}
            line = f"| {resp} | {n:,} |"
            if subset is not None:
                n_sub = int(counts_sub.get(resp, 0))
                line += f" {n_sub:,} |"
                row[f"n_{subset_label.replace(' ', '_')}"] = n_sub
            md.append(line)
            long_rows.append(row)
        md.append("")

    md += ["---", "", f"## Variables with no data ({len(empty):,})", "",
           ", ".join(f"`{c}`" for c in empty), ""]
    with open(md_path, "w") as fh:
        fh.write("\n".join(md))
    pd.DataFrame(long_rows).to_csv(csv_path, index=False)
    return len(table.columns) - len(empty), len(empty)


def _numeric_summary(numeric, values, present, subset, subset_label):
    """Markdown lines with min / quartiles / mean / max, excluding inf and unparseable values."""
    finite = numeric[np.isfinite(numeric)]
    n_bad = int(len(numeric) - len(finite))
    lines = []
    if n_bad:
        lines += [f"non-finite values (inf / unparseable) excluded from the summary: {n_bad:,}", ""]
    cols = [("n", finite.describe())]
    if subset is not None:
        sub = pd.to_numeric(values[present & subset], errors="coerce")
        cols.append((subset_label, sub[np.isfinite(sub)].describe()))
    lines += ["| statistic | " + " | ".join(c for c, _ in cols) + " |", "|---|" + "---|" * len(cols)]
    for stat in ["min", "25%", "50%", "mean", "75%", "max"]:
        lines.append(f"| {stat} | " + " | ".join(f"{d[stat]:.2f}" for _, d in cols) + " |")
    return lines + [""]
