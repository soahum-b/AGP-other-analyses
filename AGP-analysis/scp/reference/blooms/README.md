# Bloom sequences (Amir et al. 2017)

American Gut samples travel to the lab at room temperature, and a small set of bacteria grow
("bloom") in the tube during shipping. Amir et al. 2017 compared AGP samples with frozen and
storage-experiment samples and identified the sequence variants that increase under
room-temperature storage. McDonald et al. 2018 removed these sequences from every AGP sample
before analysis; so does the AGP / Microsetta processing pipeline. Step 16 of this pipeline does
the same.

References (identifiers checked against the publisher records on 2026-12-09)
- PMC5340865. Amir A, McDonald D, Navas-Molina JA, Debelius J, Morton JT, Hyde E, Robbins-Pianka A, Knight R.
  Correcting for microbial blooms in fecal samples during room-temperature shipping.
  mSystems 2017;2(2):e00199-16. https://doi.org/10.1128/mSystems.00199-16
- McDonald D, Hyde E, Debelius JW, et al. American Gut: an open platform for citizen science
  microbiome research. mSystems 2018;3(3):e00031-18. https://doi.org/10.1128/mSystems.00031-18

## Files

| file | content | source |
|---|---|---|
| `newbloom.all.fna` | the 20 candidate bloom sequences, all 150 nt, 16S V4, in the paper's rank order (fold change under room-temperature storage, highest first); header = MD5 of the sequence | `data/newbloom.all.fna` in github.com/knightlab-analyses/bloom-analyses, commit 998e5bc (2016-11-10); SHA-256 `16a8584a62f197713785d93bb6bac50152308aafd081357b784c04b844bb67c2` |
| `newbloom.10.fna` | the first 10 of the same list - the set Amir et al. recommend removing from American Gut | `data/newbloom.10.fna`, same repository; SHA-256 `d43fb89bae9879f85a9581dfbd19d8e3cb9d9a19b301eb15646951d97f544721` |
| `bloom_taxa.txt` | the 20 sequences with their fold change under storage and freeze-thaw, and Greengenes 13_8 taxonomy | `data/bloom_taxa.txt`, same repository |

Downloaded 2026-12-09. Headers verified to be the MD5 of each sequence; `newbloom.10.fna`
verified to be records 1-10 of `newbloom.all.fna` (step 16 checks this again at run time).

## 10 or 20? What the papers say

- Amir et al. 2017 identified the 20 candidates (fold increase >= 2 in storage studies and in AGP vs
  fresh-frozen samples, or >= 50 in storage studies alone, or >= 2 in AGP alone), then tested nested
  subsets: removing the top 4 already restored the known age / alpha-diversity relation, and they
  write that for the AGP cohort they *recommend removal of the top 10*, as this maximised that
  positive control. Removing all 20 from the 2017 AGP data dropped a median 13.1% of reads per
  sample (IQR 0.4-45.3%).
- McDonald et al. 2018 (the American Gut paper) removed "previously recognized bloom sequences"
  (their ref. 14 = Amir et al.) with a median of 7.9% of reads removed per sample; the paper does
  not state whether 10 or 20 were used.
- The older `data/AG/BLOOM.fasta` in github.com/biocore/American-Gut (2014, pre-dating the paper)
  is a different list of 10 that overlaps 8 of the top 10; it is superseded by the 2017 lists and
  is not used here.

Step 16 therefore removes the **top 10** by default (`BLOOM_SET = "top10"`, the published
recommendation for this cohort) and reports the reads of all 20 candidates, so the effect of
switching to `all20` can be read off the report before deciding to.

## What they are

Mostly Gammaproteobacteria that grow at room temperature. Top 10: *Pseudomonas fragi*,
*Trabulsiella farmeri*, an unnamed Enterobacteriaceae, *Escherichia coli*, *Morganella*,
*Pseudomonas* (2), *Citrobacter*, *Lactobacillus zeae*, *Klebsiella*. Ranks 11-20: unnamed
Enterobacteriaceae (2), *Staphylococcus*, *Sporosarcina ginsengi*, *Bacteroides uniformis*,
*Proteus*, *Providencia*, *Bacillus clausii*, a Lactobacillaceae, *Pseudomonas*.

## How they are removed (same rule as the bloom-analyses package)

1. Trim each bloom sequence to the length of the sequences in the feature table (the
   Deblur context used here is 150 nt, the same length as the bloom sequences, so no trimming
   happens; the code still does it so the rule is explicit).
2. Drop every ASV whose sequence equals a trimmed bloom sequence - exact match only.

Removing a bloom ASV removes it from every sample, including samples where it may have been a
true resident (Amir et al. note *E. coli* and *Citrobacter* were present at non-negligible
frequency in fresh-frozen samples). That is the published trade-off: the sequence cannot be
split into "resident" and "bloomed" reads, and leaving it in would make shipping time a
confounder of every comparison. Amir et al. also stress that whichever set is chosen must be
applied identically to every sample.
