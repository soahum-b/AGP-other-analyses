
import pandas as pd, numpy as np
D="/ix1/ddavar/AGP/AGP-analysis/metadata/2026-12-11-25-diet-aligned-microbiotypes"
cols=["sample_name","host_subject_id","ffq_protocol","collection_year_bin","nova1_pct_energy","nova2_pct_energy","nova3_pct_energy","nova4_pct_energy","upf_pct_energy","upf_pct_energy_excl_beverages","upf_pct_grams","upf_pct_grams_excl_beverages","upf_pct_energy_highconf","upf_pct_energy_sensitivity","hei_total","hei_quartile_within_protocol","upf_quartile","dmm_component","microbiotype","microbiotype_posterior"]
hdr=pd.read_csv(f"{D}/agp_metadata_cohort_microbiotype_final.tsv.gz",sep="\t",nrows=0,dtype=str).columns
use=[c for c in cols if c in hdr]; missing=[c for c in cols if c not in hdr]
t=pd.read_csv(f"{D}/agp_metadata_cohort_microbiotype_final.tsv.gz",sep="\t",usecols=use,dtype=str,keep_default_na=False)
a=pd.read_csv(f"{D}/resolve/assignments_all_K.csv",dtype=str,keep_default_na=False)
print("assign cols:",list(a.columns)[:14]); key=[c for c in a.columns if c.lower() in ("sample_name","sample","sample_id")][0]
a=a.rename(columns={key:"sample_name"}); a.columns=[c if c=="sample_name" else ("dmm_"+c if c.startswith("K") else c) for c in a.columns]
out=t.merge(a,on="sample_name",how="left")
out.to_csv(f"{D}/sample_upf_microbiotype_export.csv",index=False)
print("rows",len(out),"cols",len(out.columns),"missing requested cols:",missing)
print("with UPF % energy:",(out["upf_pct_energy"]!="").sum()," quartile counts:",out["upf_quartile"].value_counts().to_dict())
