#!/bin/bash
# Submit one pipeline step as a SLURM job.
#   bash scp/lib/submit.sh 2026-12-10-18-greengenes2
# The step's main.py must support --write-sbatch (steps 18 onward). Writes run.sbatch in the
# step folder, submits it on the htc cluster, and prints the allocation so a silently
# ignored resource request is caught before the job runs out of memory.
set -euo pipefail
ROOT=/ix1/ddavar/AGP/AGP-analysis
PY=/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python
STEP=${1:?usage: submit.sh <step-folder-name>}
cd "$ROOT/scp/$STEP"
$PY main.py --write-sbatch
JOB=$(sbatch --parsable run.sbatch)
JOB=${JOB%%;*}                                     # "12345;htc" -> "12345"
echo "submitted job $JOB from $PWD"
sleep 2
scontrol -M htc show job "$JOB" | grep -oE 'JobState=[A-Z]+|TimeLimit=[0-9:-]+|AllocTRES=[^ ]+|ReqTRES=[^ ]+' | tr '\n' ' '; echo
echo "logs: $PWD/agp*_${JOB}.out   status: squeue -M htc -j $JOB"
