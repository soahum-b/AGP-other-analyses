#!/usr/bin/env python3
"""
Build nova_all_protocols_v3.csv: the v2 key (nova_all_protocols.csv) with the user's review of the 45
assignments made on 2026-12-13 applied (nova_assignments_reviewed_2026-12-13.csv, columns
reviewer_decision / reviewer_comment; an empty reviewer_decision means "keep").

Rules
- nova_group AND nova_group_sensitivity of a reviewed column are set to reviewer_decision (for all 45
  reviewed columns the two were equal in v2, so the sensitivity variant follows the review).
- confidence, in_high_confidence_set, is_beverage, source, rationale are left as in v2; two columns
  are added: reviewer_decision_2026-12-13 (blank = not reviewed / kept) and reviewer_comment.
- A "## Review of 2026-12-13 (v3)" section listing every change is appended to
  nova_all_protocols_readme.md (idempotent: an existing section is replaced).

Run      cd AGP-analysis/scp/reference/nova_classification && python3 apply_review_2026-12-13.py
Outputs  nova_all_protocols_v3.csv, nova_all_protocols_readme.md (section appended)
"""

import re
import sys

import pandas as pd

V2 = "nova_all_protocols.csv"
REVIEW = "nova_assignments_reviewed_2026-12-13.csv"
V3 = "nova_all_protocols_v3.csv"
README = "nova_all_protocols_readme.md"
MARK = "## Review of 2026-12-13 (v3)"


def main():
    """Apply the reviewer's NOVA decisions (REVIEW) to the 45 'assigned-2026-12-13' columns of the v2 key (V2): set nova_group and nova_group_sensitivity to each
    decision, write the v3 key (V3) and nova_v3_changes_2026-12-13.csv, and append the change table to README (replacing everything from MARK on). Exits when the
    reviewed columns do not match the key, a decision is not a NOVA group, or the two v2 group columns disagree.
    """
    key = pd.read_csv(V2, dtype=str, keep_default_na=False)
    rev = pd.read_csv(REVIEW, dtype=str, keep_default_na=False)
    missing = sorted(set(rev["column"]) - set(key["column"]))
    if missing:
        sys.exit(f"{len(missing)} reviewed columns are not in {V2}: {missing[:5]}")
    assigned = set(key.loc[key["source"] == "assigned-2026-12-13", "column"])
    if set(rev["column"]) != assigned:
        sys.exit("the reviewed columns are not exactly the 45 'assigned-2026-12-13' columns of the key")
    rev = rev.set_index("column")
    key = key.set_index("column")
    key["reviewer_decision_2026-12-13"] = ""
    key["reviewer_comment"] = ""
    changes = []
    for col, r in rev.iterrows():
        dec = r["reviewer_decision"].strip()
        key.loc[col, "reviewer_comment"] = r["reviewer_comment"].strip()
        if dec == "":
            continue
        dec = str(int(float(dec)))
        if dec not in {"1", "2", "3", "4"}:
            sys.exit(f"{col}: reviewer_decision {dec!r} is not a NOVA group")
        key.loc[col, "reviewer_decision_2026-12-13"] = dec
        old, old_s = key.loc[col, "nova_group"], key.loc[col, "nova_group_sensitivity"]
        if old != old_s:
            sys.exit(f"{col}: nova_group {old} != nova_group_sensitivity {old_s}; rule assumes they agree")
        if dec != old:
            changes.append({"review_id": int(r["review_id"]), "column": col, "protocols": key.loc[col, "protocols"],
                            "nova_v2": old, "nova_v3": dec, "reviewer_comment": r["reviewer_comment"].strip(),
                            "v2_rationale": key.loc[col, "rationale"]})
            key.loc[col, "nova_group"] = dec
            key.loc[col, "nova_group_sensitivity"] = dec
    key.reset_index().to_csv(V3, index=False)
    ch = pd.DataFrame(changes).sort_values("review_id")
    ch.to_csv("nova_v3_changes_2026-12-13.csv", index=False)
    n_dec = int((key["reviewer_decision_2026-12-13"] != "").sum())
    flags = []
    for _, r in ch.iterrows():
        if r["review_id"] == 32:
            flags.append(f"- review_id 32 ({r['column']}): the comment says \"{r['reviewer_comment']}\" but the decision is NOVA {r['nova_v3']}; "
                         "the decision was applied as written - confirm with the reviewer.")
    lines = ["", MARK, "",
             f"`{V3}` = this key with the reviewer's decisions applied (`{REVIEW}`: {n_dec} of the 45 assigned columns carry an explicit "
             f"decision, {len(ch)} differ from v2). nova_group and nova_group_sensitivity are both set to the decision; confidence, "
             "high-confidence set and beverage flag are unchanged. Columns added: reviewer_decision_2026-12-13, reviewer_comment. "
             "Used from step 14.3 on; steps 14.2 / 24.2 keep the v2 values. All changed columns are mexico-V5-only, so V4 and V5 "
             "UPF values are identical under v2 and v3.", "",
             "| review_id | column | protocols | NOVA v2 | NOVA v3 | reviewer comment | v2 rationale |", "|---|---|---|---|---|---|---|"] + \
            [f"| {r.review_id} | {r.column} | {r.protocols} | {r.nova_v2} | {r.nova_v3} | {r.reviewer_comment} | {r.v2_rationale} |" for r in ch.itertuples()] + \
            ([""] + flags if flags else []) + [""]
    text = open(README).read()
    if MARK in text:
        text = text[:text.index(MARK)].rstrip("\n") + "\n"
    with open(README, "w") as fh:
        fh.write(text.rstrip("\n") + "\n" + "\n".join(lines))
    print(f"v3 written: {len(key)} columns; decisions={n_dec}; changes={len(ch)}; by v2->v3: "
          + ", ".join(f"{a}->{b}: {n}" for (a, b), n in ch.groupby(['nova_v2', 'nova_v3']).size().items()))
    print(ch[["review_id", "column", "nova_v2", "nova_v3"]].to_string(index=False))


if __name__ == "__main__":
    main()
