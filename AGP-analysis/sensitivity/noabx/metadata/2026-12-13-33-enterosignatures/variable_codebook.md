# Variable codebook - step 2026-12-13-33-enterosignatures

## sample_signature_weights.csv (one row per cohort sample)

| column | meaning |
|---|---|
| sample_name | AGP sample ID |
| ES-Phocaeicola_A | relative weight of the signature (weights sum to 1 per sample); published match: ES-Bact |
| ES-Prevotella | relative weight of the signature (weights sum to 1 per sample); published match: ES-Prev |
| ES-Bacteroides_H | relative weight of the signature (weights sum to 1 per sample); published match: ES-Bact |
| ES-Faecalibacterium | relative weight of the signature (weights sum to 1 per sample); published match: ES-Firm |
| ES-Akkermansia | relative weight of the signature (weights sum to 1 per sample); published match: none |
| dominant_signature, dominant_weight | signature with the largest weight and that weight |
| cosine_fit | cosine similarity between the sample's genus profile and its NMF reconstruction |
| total_weight_raw | row sum of W before normalisation (W scaled so that every signature row of H sums to 1) |

## signature_genus_loadings.csv

lineage, genus, one loading column per signature (each signature sums to 1 over the genera), rank_<signature>.

## signature_top_genera.csv

signature, published_match, rank (1-10), lineage, genus, loading, cohort_mean_abundance (fraction of genus-level reads).

## signature_vs_diet.csv

exposure, stratum (protocol or pooled), signature, n, spearman_rho / p / q_bh (BH over the 5 signatures within exposure x stratum); for UPF % energy and HEI also slope_per_10 / lo / hi / p / q_bh from `weight ~ exposure + C(year_bin) + bloom_pct + log10_depth (+ C(ffq_protocol) pooled)`, HC3 SE, per 10 units.

## signature_vs_dmm.csv

dmm_K, signature, n, kruskal_H, kruskal_p, epsilon_squared, median_<component>, highest_component.

## nmf_fit_by_k.csv

k, reconstruction_err (Frobenius), n_iter, explained (1 - err^2 / ||X||^2).
