# Provenance - 2026-12-09-6-fetch-feature-table

- fetched (UTC): 2026-12-09T15:43:08+00:00
- tool: redbiom, version 0.3.9
- context: `Deblur_2021.09-Illumina-16S-V4-150nt-ac8c0b`
- command: `redbiom fetch samples --from ../../metadata/raw/2026-12-09-6-fetch-feature-table/requested_sample_ids.txt --context Deblur_2021.09-Illumina-16S-V4-150nt-ac8c0b --resolve-ambiguities most-reads --output ../../metadata/raw/2026-12-09-6-fetch-feature-table/feature_table.biom`
- requested sample IDs: 27,205 (requested_sample_ids.txt, from step 4)
- feature_table.biom: 195.2 MB, sha256 `9bb99e9f297f1466b02e4ff672c6f904b8a9a28c1f1e0c712276827e9195fbe2`
- samples with more than one sequencing prep (deepest run kept by --resolve-ambiguities most-reads): 6,599
- redbiom stderr: 1299 sample ambiguities observed. Writing ambiguity mappings to: ../../metadata/raw/2026-12-09-6-fetch-feature-table/feature_table.biom.ambiguities
