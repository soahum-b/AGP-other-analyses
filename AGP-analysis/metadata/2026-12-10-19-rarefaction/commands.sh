# qiime commands run by scp/2026-12-10-19-rarefaction/main.py
/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/qiime tools export --input-path ../../metadata/2026-12-10-18-greengenes2/table_gg2.qza --output-path ../../metadata/2026-12-10-18-greengenes2/table_gg2.qza.export
/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/qiime feature-table rarefy --i-table ../../metadata/2026-12-10-18-greengenes2/table_gg2.qza --p-sampling-depth 1250 --o-rarefied-table ../../metadata/2026-12-10-19-rarefaction/table_rarefied_d1250.qza
/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/qiime tools export --input-path ../../metadata/2026-12-10-19-rarefaction/table_rarefied_d1250.qza --output-path ../../metadata/2026-12-10-19-rarefaction/table_rarefied_d1250.qza.export
