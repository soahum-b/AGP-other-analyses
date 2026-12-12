# commands run by scp/2026-12-11-26-mcculloch-ordination/main.py
/software/rhel9/manual/install/r/4.5.0/bin/Rscript mcculloch.R ../../metadata/2026-12-11-26-mcculloch-ordination/genus_counts_input.tsv ../../metadata/2026-12-11-23-microbiotypes/dmm/feature_filter.csv ../../metadata/2026-12-11-26-mcculloch-ordination/meta_input.csv ../../metadata/2026-12-11-26-mcculloch-ordination/mcculloch 16 30 999
# R: [1] 277
# R: 
# R: 
# R: $pca_models
# R: list()
# R: 
# R: $mod_dir
# R: [1] "/scratch/slurm-12479282/Rtmp11bqPi/dir3c6ec659d0708"
# R: 
# R:   Finding nearest neighbors...DONE ~ 18.784 s
# R:   Compute jaccard coefficient between nearest-neighbor sets...DONE ~ 1.071 s
# R:   Build undirected graph from the weighted links...DONE ~ 0.534 s
# R:   Run louvain clustering on the graph ...DONE ~ 0.27 s
# R:   Return a community class
# R:   -Modularity value: 0.608845 
# R:   -Number of clusters: 11null device 
# R:           1 
# R: null device 
# R:           1 
# R: phenograph_clusters=11 ari_vs_dmm=0.219 ari_vs_final=0.035 permanova_R2_microbiotype=0.0308 n_sig_features=334
