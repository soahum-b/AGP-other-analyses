#!/bin/bash
#SBATCH --job-name=agp-noabx-all-tail2
#SBATCH --cluster=htc
#SBATCH --partition=htc
#SBATCH --cpus-per-task=8
#SBATCH --mem=64000
#SBATCH --time=4:00:00
#SBATCH --mail-user=sba50@pitt.edu
#SBATCH --mail-type=END,FAIL
#SBATCH --output=/ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/tail-chain2_%j.out
# resume of tail-chain.sbatch (job 12500426) after step 26's R process ended non-zero with all its outputs written:
# 26 --report-only -> 27 -> 28 -> 29 (2026-12-13)
set -o pipefail
export TMPDIR="${SLURM_SCRATCH:-/tmp}"
export OMP_NUM_THREADS=1
export MPLBACKEND=Agg
export AGP_COHORT=noabx-all
B=/ix1/ddavar/AGP/AGP-analysis/sensitivity/noabx-all/scp
P1=/ihome/ddavar/sba50/.conda/envs/redbiom_env/bin/python
P2=/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python
cd $B/2026-12-11-26-mcculloch-ordination && echo "## 2026-12-11-26-mcculloch-ordination $(date +%H:%M)" && $P1 main.py --report-only || { echo FAILED 26; exit 1; }
cd $B/2026-12-12-27-lowk-embedding-figures && echo "## 2026-12-12-27-lowk-embedding-figures $(date +%H:%M)" && $P2 main.py || { echo FAILED 27; exit 1; }
cd $B/2026-12-12-28-diet-by-component-figure && echo "## 2026-12-12-28-diet-by-component-figure $(date +%H:%M)" && $P2 main.py || { echo FAILED 28; exit 1; }
cd $B/2026-12-13-29-cluster-upf-enrichment && echo "## 2026-12-13-29-cluster-upf-enrichment $(date +%H:%M)" && $P2 main.py || { echo FAILED 29; exit 1; }
echo "CHAIN_DONE $(date +%H:%M)"
