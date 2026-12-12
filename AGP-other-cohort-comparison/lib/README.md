# lib - shared code for the cohort pipelines

| file | role |
|---|---|
| `codebook/main.py` | identical to `AGP-analysis/scp/lib/codebook/main.py` - `write_variable_codebook(...)`; each cohort pipeline reaches it through `scp/lib` (a symlink to `../../lib`, created by that pipeline's README instructions) |
| `submit.sh` | `bash lib/submit.sh <cohort>-analysis <step-folder>` - runs the step's `main.py --write-sbatch`, submits, prints the allocation (cluster only; shell files are not mirrored locally) |
