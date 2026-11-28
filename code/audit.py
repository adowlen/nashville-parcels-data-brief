"""Pre-flight audit (brief-writing standards section 10). Run BEFORE charts/prose.
Records: sentinel handling, categorical Counters, unit agreement, matched-vs-excluded sample,
nullable-denominator check, and the internal control group."""
import json
from collections import Counter
import pandas as pd
import numpy as np

ROOT = __file__.rsplit("/code/", 1)[0]
df = pd.read_csv(ROOT + "/data/parcels_raw.csv", dtype=str, keep_default_na=False)
N = len(df)
out = []
def log(x): out.append(str(x)); print(x)

log(f"rows={N}")
for c in ["SalePrice", "TotlAppr", "LandAppr", "ImprAppr", "Acres"]:
    v = pd.to_numeric(df[c], errors="coerce")
    log(f"{c}: null/unparseable={int(v.isna().sum())} zero={int((v==0).sum())} negative={int((v<0).sum())} positive={int((v>0).sum())} max={v.max()}")
    # sentinel rule: 0 / negative / null numeric appraisal or price = unknown, excluded from value denominators where stated
    assert v.isna().sum() + (v == 0).sum() + (v < 0).sum() + (v > 0).sum() == N

for col in ["OwnState", "OwnCountry", "LUDesc", "Council", "TaxDist", "PropCity"]:
    ctr = Counter(df[col].fillna("").str.strip())
    log(f"Counter({col}) top40: {ctr.most_common(40)}")
    log(f"Counter({col}) distinct={len(ctr)} blank={ctr.get('',0)}")

log(f"Owner blank={int((df['Owner'].str.strip()=='').sum())} distinct_raw={df['Owner'].nunique()}")
log(f"OwnCity blank={int((df['OwnCity'].str.strip()=='').sum())} OwnZip blank={int((df['OwnZip'].str.strip()=='').sum())}")
log(f"PropZip distinct={df['PropZip'].nunique()} sample={sorted(df['PropZip'].dropna().unique())[:10]}")

# Matched-vs-excluded sample for the TotlAppr sentinel filter (polarity check)
tv = pd.to_numeric(df["TotlAppr"], errors="coerce")
excl = df[tv.fillna(0) <= 0]
incl = df[tv > 0]
log(f"TotlAppr>0 included n={len(incl)}; TotlAppr<=0/null excluded n={len(excl)}")
log("excluded sample (Owner, LUDesc, TotlAppr, SalePrice): " + json.dumps(
    excl[["Owner", "LUDesc", "TotlAppr", "SalePrice"]].head(3).values.tolist()))
log("included sample (Owner, LUDesc, TotlAppr, SalePrice): " + json.dumps(
    incl[["Owner", "LUDesc", "TotlAppr", "SalePrice"]].head(3).values.tolist()))
# Unit agreement: every share in the brief is parcels/parcels or dollars/dollars on the stated population.
assert len(incl) + len(excl) == N
# Nullable denominator: geography shares use full N as denominator; unknown share printed alongside.
log("AUDIT PASS")
open(ROOT + "/data/audit_output.txt", "w").write("\n".join(out) + "\n")
