#!/usr/bin/env python3
"""Diagnostic for step 3b (2026-12-13): why did greengenes2 filter-features keep nothing? Compares Deblur feature ids and raw-read 150-mers
(forward, reverse-complement, offsets 0-39) with the 424,216 GG2-tip ASVs of AGP step 18. Output: ../../metadata/<step>/tip_diagnosis.txt.
Run: cd scp/2026-12-13-3b-16s-deblur-gg2 && /ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/python diagnose_tips.py > ../../metadata/2026-12-13-3b-16s-deblur-gg2/tip_diagnosis.txt
"""

import gzip, re, sys
from biom import load_table
import pandas as pd
agp = load_table("/ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-10-18-greengenes2/feature_table_cohort_gg2.biom")
tips = set(agp.ids(axis="observation"))
print("AGP GG2 ASVs", len(tips), "example", next(iter(tips))[:40], "len", len(next(iter(tips))))
deb = load_table("/ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-3b-16s-deblur-gg2/feature_table_deblur.biom")
ids = list(deb.ids(axis="observation")); print("Deblur features", len(ids), "samples", len(deb.ids()), "reads", deb.sum(), "idlen", set(len(i) for i in ids[:50]))
comp = str.maketrans("ACGTN", "TGCAN")
def rc(s):
    """Reverse complement of a DNA string (ACGTN alphabet)."""
    return s.translate(comp)[::-1]
reads = pd.Series(deb.sum(axis="observation"), index=ids)
fwd = [i for i in ids if i in tips]; rev = [i for i in ids if rc(i) in tips]
print("exact tips fwd", len(fwd), "reads", reads[fwd].sum(), "| revcomp tips", len(rev), "reads", reads[rev].sum())
gg = load_table("/ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-3b-16s-deblur-gg2/feature_table_gg2.biom")
print("table_gg2 features", len(gg.ids(axis="observation")), "samples", len(gg.ids()), "reads", gg.sum())
print("top deblur seqs:"); 
for s, n in reads.sort_values(ascending=False).head(5).items(): print(n, s[:60])
# per-source: which samples carry fwd hits
print("prefix of AGP tips (first 12):", pd.Series([t[:12] for t in list(tips)[:200000]]).value_counts().head(5).to_dict())
print("prefix of Deblur seqs (first 12):", pd.Series([i[:12] for i in ids]).value_counts().head(5).to_dict())
# offsets from raw reads
def kmers(fq, n=20000, L=150, maxoff=40):
    """Over the first `n` reads of the gzipped FASTQ `fq`, count the L-mers at offsets 0..maxoff-1 (as read and reverse-complemented) that are AGP GG2
    tips; returns (reads scanned, the four best (orientation, offset) -> hits)."""
    hits = {("fwd",k):0 for k in range(maxoff)}; hits.update({("rc",k):0 for k in range(maxoff)}); tot=0
    with gzip.open(fq,"rt") as fh:
        for i,l in enumerate(fh):
            if i%4==1:
                s=l.strip(); tot+=1
                for k in range(maxoff):
                    if len(s)>=k+L:
                        if s[k:k+L] in tips: hits[("fwd",k)]+=1
                        if rc(s[k:k+L]) in tips: hits[("rc",k)]+=1
                    # also revcomp whole read first then take prefix
                if tot>=n: break
    r=rc(s)
    best = sorted(hits.items(), key=lambda x:-x[1])[:4]
    return tot, best
for name, fq in [("SRR16506871_R1","/ix1/ddavar/Public_Data/Soahum/MDACC_Fiber/fastq/SRR16506871_1.fastq.gz"),
                 ("SRR16506871_R2","/ix1/ddavar/Public_Data/Soahum/MDACC_Fiber/fastq/SRR16506871_2.fastq.gz"),
                 ("SRR16506990_R1","/ix1/ddavar/Public_Data/Soahum/MDACC_Fiber/fastq/SRR16506990_1.fastq.gz"),
                 ("ERR2162225_Wargo.109865","/ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-3b-16s-deblur-gg2/demux_ERR2162225/Wargo.109865.fastq.gz")]:
    tot, best = kmers(fq); print(name, tot, best)
# whole-read revcomp then prefix offsets
def rc_prefix(fq, n=20000, L=150, maxoff=40):
    """Reverse-complement each of the first `n` reads of `fq` first, then count the L-mers at offsets 0..maxoff-1 that are AGP GG2 tips; returns the
    three best (offset, hits)."""
    hits={k:0 for k in range(maxoff)}; tot=0
    with gzip.open(fq,"rt") as fh:
        for i,l in enumerate(fh):
            if i%4==1:
                s=rc(l.strip()); tot+=1
                for k in range(maxoff):
                    if s[k:k+L] in tips: hits[k]+=1
                if tot>=n: break
    return sorted(hits.items(), key=lambda x:-x[1])[:3]
print("R2 rc-then-prefix", rc_prefix("/ix1/ddavar/Public_Data/Soahum/MDACC_Fiber/fastq/SRR16506871_2.fastq.gz"))
print("ERR rc-then-prefix", rc_prefix("/ix1/ddavar/AGP/AGP-other-cohort-comparison/MDAnderson-analysis/metadata/2026-12-13-3b-16s-deblur-gg2/demux_ERR2162225/Wargo.109865.fastq.gz"))
