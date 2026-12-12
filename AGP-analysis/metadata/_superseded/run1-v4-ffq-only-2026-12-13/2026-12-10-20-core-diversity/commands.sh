# qiime commands run by scp/2026-12-10-20-core-diversity/main.py
/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/qiime tools export --input-path ../../metadata/2026-12-10-19-rarefaction/table_rarefied_d1250.qza --output-path ../../metadata/2026-12-10-19-rarefaction/table_rarefied_d1250.qza.export
# ../../metadata/2026-12-10-20-core-diversity/tree_cohort.qza exists - reused
# ../../metadata/2026-12-10-20-core-diversity/alpha/observed_features.qza exists - reused
/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/qiime tools export --input-path ../../metadata/2026-12-10-20-core-diversity/alpha/observed_features.qza --output-path ../../metadata/2026-12-10-20-core-diversity/alpha/observed_features.qza.export
# ../../metadata/2026-12-10-20-core-diversity/alpha/shannon.qza exists - reused
/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/qiime tools export --input-path ../../metadata/2026-12-10-20-core-diversity/alpha/shannon.qza --output-path ../../metadata/2026-12-10-20-core-diversity/alpha/shannon.qza.export
# ../../metadata/2026-12-10-20-core-diversity/alpha/pielou_evenness.qza exists - reused
/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/qiime tools export --input-path ../../metadata/2026-12-10-20-core-diversity/alpha/pielou_evenness.qza --output-path ../../metadata/2026-12-10-20-core-diversity/alpha/pielou_evenness.qza.export
# ../../metadata/2026-12-10-20-core-diversity/alpha/faith_pd.qza exists - reused
/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/qiime tools export --input-path ../../metadata/2026-12-10-20-core-diversity/alpha/faith_pd.qza --output-path ../../metadata/2026-12-10-20-core-diversity/alpha/faith_pd.qza.export
# ../../metadata/2026-12-10-20-core-diversity/beta/jaccard_distance_matrix.qza exists - reused
/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/qiime diversity pcoa --i-distance-matrix ../../metadata/2026-12-10-20-core-diversity/beta/jaccard_distance_matrix.qza --o-pcoa ../../metadata/2026-12-10-20-core-diversity/beta/jaccard_pcoa.qza
/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/qiime tools export --input-path ../../metadata/2026-12-10-20-core-diversity/beta/jaccard_pcoa.qza --output-path ../../metadata/2026-12-10-20-core-diversity/beta/jaccard_pcoa.qza.export
# ../../metadata/2026-12-10-20-core-diversity/beta/bray_curtis_distance_matrix.qza exists - reused
/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/qiime diversity pcoa --i-distance-matrix ../../metadata/2026-12-10-20-core-diversity/beta/bray_curtis_distance_matrix.qza --o-pcoa ../../metadata/2026-12-10-20-core-diversity/beta/bray_curtis_pcoa.qza
/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/qiime tools export --input-path ../../metadata/2026-12-10-20-core-diversity/beta/bray_curtis_pcoa.qza --output-path ../../metadata/2026-12-10-20-core-diversity/beta/bray_curtis_pcoa.qza.export
# ../../metadata/2026-12-10-20-core-diversity/beta/unweighted_unifrac_distance_matrix.qza exists - reused
/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/qiime diversity pcoa --i-distance-matrix ../../metadata/2026-12-10-20-core-diversity/beta/unweighted_unifrac_distance_matrix.qza --o-pcoa ../../metadata/2026-12-10-20-core-diversity/beta/unweighted_unifrac_pcoa.qza
/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/qiime tools export --input-path ../../metadata/2026-12-10-20-core-diversity/beta/unweighted_unifrac_pcoa.qza --output-path ../../metadata/2026-12-10-20-core-diversity/beta/unweighted_unifrac_pcoa.qza.export
# ../../metadata/2026-12-10-20-core-diversity/beta/weighted_unifrac_distance_matrix.qza exists - reused
/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/qiime diversity pcoa --i-distance-matrix ../../metadata/2026-12-10-20-core-diversity/beta/weighted_unifrac_distance_matrix.qza --o-pcoa ../../metadata/2026-12-10-20-core-diversity/beta/weighted_unifrac_pcoa.qza
/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/qiime tools export --input-path ../../metadata/2026-12-10-20-core-diversity/beta/weighted_unifrac_pcoa.qza --output-path ../../metadata/2026-12-10-20-core-diversity/beta/weighted_unifrac_pcoa.qza.export
