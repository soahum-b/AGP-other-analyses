# Variable codebook - step 2026-12-14-35-participant-flow: participant_flow.csv

One row per box of the flow diagrams.

| variable | meaning |
|---|---|
| diagram | agp (AGP primary and sensitivity branches) or patients (melanoma cohorts) |
| cohort | agp_primary / noabx / noabx-all, or the cohort name |
| order | position of the box from the top (1 = first) |
| step | AGP-analysis step whose report gives the count (blank for patient cohorts; see source_report) |
| stage | box label |
| n_samples | samples (AGP) or runs / stools / patients (patient cohorts, as the stage says) in the box |
| n_participants | participants in the box when the report gives it |
| excluded | n removed between the previous box and this one (0 = rule disabled; blank = first box) |
| reason | reason for the exclusion, as the report states it |
| ffq_note | FFQ-linked / UPF-scored / HEI counts at this stage (AGP), responder split or strict-baseline note (patients) |
| source_report | report.md file(s) the numbers were copied from, relative to /ix1/ddavar/AGP/ |
