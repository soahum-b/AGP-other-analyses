# qiime commands run by scp/2026-12-10-21-genus-table/main.py
/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/qiime taxa collapse --i-table ../../metadata/2026-12-10-18-greengenes2/table_gg2.qza --i-taxonomy ../../metadata/2026-12-10-18-greengenes2/taxonomy_gg2.qza --p-level 6 --o-collapsed-table ../../metadata/2026-12-10-21-genus-table/genus_table.qza
/ihome/ddavar/sba50/.conda/envs/qiime2-amplicon-2024.10/bin/qiime tools export --input-path ../../metadata/2026-12-10-21-genus-table/genus_table.qza --output-path ../../metadata/2026-12-10-21-genus-table/genus_table.qza.export
