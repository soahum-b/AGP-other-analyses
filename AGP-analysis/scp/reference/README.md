# scp/reference - hand-authored specification tables

Not code (that is `lib/`), not a step, not downloaded data (that is `metadata/raw/`): these are
tables we wrote that define how variables are interpreted. Steps read them and copy the one
they used into their own output folder, so every output table travels with its key.

| file | defines | used by |
|---|---|---|
| `ordinal_scales.csv` | for each ordinal variable, the order of its answer options and the integer code assigned (columns: variable, value, code, scale_group, kind, code_0_means, zero_from_column, zero_from_value). 70 variables / 355 rows; built from the answer sets present in the 2026-12-03 export and checked against them. Convention: 0 = none / never / lowest, higher = more | step 13 `ordinal-scales` |
| `ordinal_scales.md` | the same key as a readable codebook, generated from the CSV (do not edit by hand) | humans; copied next to step 13's output |
| `nova_classification/nova_foodgroups.csv` | NOVA group (1-4) for each of the 259 VioScreen food-group columns: primary assignment, sensitivity assignment for 5 reviewed items, confidence, rationale, July-2026 original | step 14 `nova-food-groups` |
| `nova_classification/nova_readme.md` | NOVA definitions, provenance of the classification, the 2026-12-09 review decisions, and the caveats (FFQ bundles, yogurt, mixed dishes, % energy vs % grams) | humans |
| `blooms/newbloom.all.fna`, `blooms/newbloom.10.fna` | the 20 candidate room-temperature bloom sequences of Amir et al. 2017 (150 nt, header = MD5, ranked) and the top 10 that the paper recommends removing from AGP, downloaded from knightlab-analyses/bloom-analyses; `blooms/bloom_taxa.txt` their taxonomy and fold changes; `blooms/README.md` sources, checksums, the 10-vs-20 evidence and the removal rule. Downloaded, not hand-written, but kept here because it is a key that defines what is removed | step 16 `remove-bloom-sequences` |

Edit these files deliberately: a change here changes the meaning of downstream codes, so note
it in the README decisions table and re-run the steps that read the file.
