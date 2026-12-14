#!/usr/bin/env python3
"""
Create a sensitivity branch of the AGP-analysis pipeline: the same step scripts, a different cohort rule,
its own metadata tree.

    python3 scp/lib/make_branch.py noabx        # run from the AGP-analysis root
    python3 scp/lib/make_branch.py noabx-all

Branch layout (sensitivity/<name>/):
    scp/<step>/<file>  -> symlink to ../../../../scp/<step>/<file>   (every step folder; real directories, linked files,
                          so os.getcwd() inside a step is the branch folder and "../../metadata/..." resolves to the branch's own tree)
    scp/lib, scp/reference -> symlinks to the shared folders
    metadata/raw       -> symlink to ../../../metadata/raw            (Qiita export, VioScreen mirror, Deblur feature table)
    metadata/<steps 1-4> -> symlinks to the primary outputs           (identical up to the stool table; the cohort rule starts at step 5)
    metadata/<later steps>  written by running the steps inside the branch
    README.md, env.sh  what the branch is and how to run it

Cohort rules (read by steps 5, 9 and 11 from the environment variable AGP_COHORT; set it with `source env.sh`):
    noabx       stool, no antibiotics in the past year (BMI / IBD / diabetes rules dropped); one sample per participant; adults 18-100
    noabx-all   stool, no antibiotics in the past year; EVERY sample (repeat samples of a participant kept) and every age
Steps that are not run in a branch: 6 (feature-table download, shared), 14 and 24 (superseded by 14.2 / 24.2), 19, 20 and 22
(rarefaction, core diversity, technical PERMANOVA - not needed for the diet question; step 24.2 falls back to the step-17 table).
Re-running this script is safe: existing links are left alone, existing outputs are never touched.
"""

import os
import sys

SHARED_META = ["raw", "2026-12-08-1-clean-meta-data", "2026-12-08-2-remove-non-sequenced-samples",
               "2026-12-09-3-human-only-sample", "2026-12-09-4-human-stool-samples"]
SKIP_FILES = ("run.sbatch", "gather.sbatch", "__pycache__", ".DS_Store")
NOT_RUN = ["2026-12-09-6-fetch-feature-table", "2026-12-09-14-nova-food-groups", "2026-12-11-24-link-hei",
           "2026-12-10-19-rarefaction", "2026-12-10-20-core-diversity", "2026-12-10-22-technical-permanova"]
RULES = {"noabx": "stool, no antibiotics in the past year; one sample per participant; adults 18-100 "
                  "(the BMI, IBD and diabetes rules of step 5 are dropped)",
         "noabx-all": "stool, no antibiotics in the past year; every sample (repeats kept, step 9 disabled) and every age (step 11 disabled)"}


def link(target_rel, path):
    """Create the symlink `path` -> `target_rel` unless something already exists at `path`; return True when a link was made, else False."""
    if os.path.lexists(path):
        return False
    os.symlink(target_rel, path)
    return True


def main():
    """Build the sensitivity branch sensitivity/<name> (name = argv[1], one of RULES) under the AGP-analysis root: symlink every step script, scp/lib, scp/reference
    and the SHARED_META metadata into it, write env.sh (AGP_COHORT=<name>) and README.md, and print the link count. Exits on a bad argument or when not run from the
    root.
    """
    if len(sys.argv) != 2 or sys.argv[1] not in RULES:
        sys.exit(f"usage: python3 scp/lib/make_branch.py <{'|'.join(RULES)}>  (from the AGP-analysis root)")
    name = sys.argv[1]
    if not (os.path.isdir("scp") and os.path.isdir("metadata")):
        sys.exit("run from the AGP-analysis root (the folder that holds scp/ and metadata/)")
    root = os.path.join("sensitivity", name)
    os.makedirs(os.path.join(root, "scp"), exist_ok=True)
    os.makedirs(os.path.join(root, "metadata"), exist_ok=True)
    n_links, steps = 0, []
    for entry in sorted(os.listdir("scp")):
        src = os.path.join("scp", entry)
        if entry in ("lib", "reference"):
            n_links += link(os.path.join("..", "..", "..", "scp", entry), os.path.join(root, "scp", entry))
            continue
        if not os.path.isdir(src):
            continue
        dst = os.path.join(root, "scp", entry)
        os.makedirs(dst, exist_ok=True)
        steps.append(entry)
        for f in sorted(os.listdir(src)):
            if f in SKIP_FILES or f.endswith(".out") or f.endswith(".err"):
                continue
            if os.path.isfile(os.path.join(src, f)):
                n_links += link(os.path.join("..", "..", "..", "..", "scp", entry, f), os.path.join(dst, f))
    for m in SHARED_META:
        if os.path.exists(os.path.join("metadata", m)):
            n_links += link(os.path.join("..", "..", "..", "metadata", m), os.path.join(root, "metadata", m))
        else:
            print(f"warning: metadata/{m} not found in the primary tree; not linked")
    with open(os.path.join(root, "env.sh"), "w") as fh:
        fh.write(f"# source this before running any step of the branch\nexport AGP_COHORT={name}\n")
    run_steps = [s for s in steps if s not in NOT_RUN and not s.startswith(("2026-12-08-1-", "2026-12-08-2-", "2026-12-09-3-", "2026-12-09-4-"))]
    with open(os.path.join(root, "README.md"), "w") as fh:
        fh.write("\n".join([
            f"# Sensitivity branch `{name}`", "",
            f"Cohort rule: {RULES[name]}.", "",
            "Same step scripts as the primary pipeline (symlinked from `../../scp/`), run inside this folder so every output lands in "
            "`metadata/` here. Steps 1-4 and `metadata/raw` are shared with the primary tree (symlinks). The cohort rule is applied by "
            f"steps 5, 9 and 11 through the environment variable `AGP_COHORT={name}` (`source env.sh`).", "",
            "## How to run", "```", f"cd {root} && source env.sh", "cd scp/<step> && python3 main.py          # light steps, on a node",
            "cd scp/<step> && python3 main.py --write-sbatch && sbatch -M htc run.sbatch   # batch steps", "```", "",
            "## Steps run in this branch (in order)"] + [f"- {s}" for s in run_steps] + [
            "", "## Steps not run here"] + [f"- {s}" for s in NOT_RUN] + [
            "", "Step 24.2 reads the step-17 table because step 20 is not run here. Results are reported in the primary "
            "README / METHODS_AND_RESULTS under the sensitivity section, never pooled with the primary cohort."]) + "\n")
    print(f"branch {root}: {len(steps)} step folders, {n_links} new links; run steps: {len(run_steps)}; AGP_COHORT={name}")


if __name__ == "__main__":
    main()
