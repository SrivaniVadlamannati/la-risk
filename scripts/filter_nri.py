import glob
import pandas as pd

src = "data/NRI_Table_CensusTracts/NRI_Table_CensusTracts.csv"
print("Reading", src)

keep = ["NRI_ID","STATE","STATEABBRV","COUNTY","STCOFIPS","TRACTFIPS",
        "POPULATION","BUILDVALUE","AGRIVALUE","AREA",
        "RISK_VALUE","RISK_SCORE","RISK_RATNG",
        "SOVI_SCORE","SOVI_RATNG","RESL_SCORE","RESL_RATNG",
        "WFIR_EVNTS","WFIR_AFREQ","WFIR_EXPB","WFIR_EXPP","WFIR_EXPPE",
        "WFIR_EXPA","WFIR_EXPT","WFIR_EXP_AREA",
        "WFIR_HLRB","WFIR_HLRP","WFIR_HLRA","WFIR_HLRR",
        "WFIR_EALB","WFIR_EALP","WFIR_EALPE","WFIR_EALA","WFIR_EALT",
        "WFIR_EALS","WFIR_EALR","WFIR_ALRB","WFIR_ALRP","WFIR_ALRA",
        "WFIR_ALR_NPCTL","WFIR_RISKV","WFIR_RISKS","WFIR_RISKR"]

parts = []
for chunk in pd.read_csv(src, dtype=str, chunksize=20000, low_memory=False):
    la = chunk[chunk["TRACTFIPS"].str.startswith("06037")]
    parts.append(la[[c for c in keep if c in la.columns]])

out = pd.concat(parts)
out.to_csv("data/nri_la_county.csv", index=False)
print(len(out), "LA County tracts saved to data/nri_la_county.csv")

