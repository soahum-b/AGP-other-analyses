# scp/lib - shared code, not a step

Nothing in this folder is run directly. The step scripts (`scp/<date>-<step>/main.py`) import
from here with:

    sys.path.insert(0, "../lib")
    from codebook.main import write_variable_codebook

| file | provides | used by |
|---|---|---|
| `codebook/main.py` | `write_variable_codebook(table, md_path, csv_path, title, subset=None, ...)` - writes `variable_codebook.md` / `.csv`: every variable, every response, counts | every step that writes a table |
| `submit.sh` | `bash scp/lib/submit.sh <step-folder>` - for SLURM steps (18 onward): runs that step's `main.py --write-sbatch`, submits `run.sbatch` on the htc cluster, prints job id and requested/allocated resources. Shell files live on the cluster (the local mirror cannot store them); the copy of record is in the session artifacts | SLURM steps |

Copy this folder to the cluster once; it has no inputs, no outputs and no date.
