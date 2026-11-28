"""Build stats.json for the Nashville parcels ownership brief. All shares use full stated denominators."""
import json, re
import pandas as pd
import numpy as np

ROOT = __file__.rsplit("/code/", 1)[0]
df = pd.read_csv(ROOT + "/data/parcels_raw.csv", dtype=str, keep_default_na=False)
N = len(df)
for c in ["SalePrice", "TotlAppr", "LandAppr", "ImprAppr", "Acres"]:
    df[c + "_n"] = pd.to_numeric(df[c], errors="coerce")
# sentinel rule from audit: <=0 or null appraisal = unknown value
df["value_known"] = df["TotlAppr_n"] > 0
val = df.loc[df["value_known"], "TotlAppr_n"]
TOTAL_VALUE = float(val.sum()); N_VALUE = int(df["value_known"].sum())

def zip5(z):
    m = re.match(r"^\s*(\d{5})", str(z)); return m.group(1) if m else ""
df["prop_zip5"] = df["PropZip"].map(zip5)
df["own_zip5"] = df["OwnZip"].map(zip5)
prop_zips = set(df.loc[df["prop_zip5"].str.len() == 5, "prop_zip5"]) - {"00000"}
df["own_state"] = df["OwnState"].str.strip().str.upper()
df["own_country"] = df["OwnCountry"].str.strip().str.upper()

def geo(r):
    if r["own_country"] not in ("", "US", "USA", "UNITED STATES"):
        return "foreign"
    if r["own_state"] == "" and r["own_zip5"] == "":
        return "unknown"
    if r["own_zip5"] in prop_zips:
        return "davidson_county"
    if r["own_state"] == "TN":
        return "elsewhere_tennessee"
    if r["own_state"] == "":
        return "unknown"
    return "out_of_state"
df["geo"] = df.apply(geo, axis=1)
assert df["geo"].notna().all()

geo_stats = {}
for g, sub in df.groupby("geo"):
    v = float(sub.loc[sub["value_known"], "TotlAppr_n"].sum())
    geo_stats[g] = {"parcels": int(len(sub)), "parcel_share_pct": round(100 * len(sub) / N, 2),
                    "value_usd": v, "value_share_pct": round(100 * v / TOTAL_VALUE, 2),
                    "median_value_usd": float(sub.loc[sub["value_known"], "TotlAppr_n"].median())}
assert sum(v["parcels"] for v in geo_stats.values()) == N
outside = geo_stats["elsewhere_tennessee"]["parcels"] + geo_stats["out_of_state"]["parcels"] + geo_stats["foreign"]["parcels"]
outside_val = geo_stats["elsewhere_tennessee"]["value_usd"] + geo_stats["out_of_state"]["value_usd"] + geo_stats["foreign"]["value_usd"]

# owner concentration
def norm_owner(s):
    s = re.sub(r"\s+", " ", str(s).strip().upper()).rstrip(".")
    return s
df["owner_n"] = df["Owner"].map(norm_owner)
own = df[df["owner_n"] != ""].copy()
g = own.groupby("owner_n").agg(parcels=("owner_n", "size"),
    value=("TotlAppr_n", lambda s: float(s[own.loc[s.index, "value_known"]].sum()))).reset_index()
g = g.sort_values("parcels", ascending=False)
top_by_count = g.head(15)[["owner_n", "parcels", "value"]].to_dict("records")
gv = g.sort_values("value", ascending=False)
top_by_value = gv.head(15)[["owner_n", "parcels", "value"]].to_dict("records")
def share_at(thr):
    sub = g[g["parcels"] >= thr]
    return {"owners": int(len(sub)), "parcels": int(sub["parcels"].sum()),
            "parcel_share_pct": round(100 * sub["parcels"].sum() / N, 2),
            "value_share_pct": round(100 * sub["value"].sum() / TOTAL_VALUE, 2)}
conc = {f">={t}": share_at(t) for t in (2, 5, 10, 25, 50, 100)}
single = int((g["parcels"] == 1).sum())

# control group: mailing address string equals property address string (owner-occupied proxy)
def norm_addr(s): return re.sub(r"[^A-Z0-9]", "", str(s).upper())
df["same_addr"] = df.apply(lambda r: norm_addr(r["OwnAddr1"]) != "" and norm_addr(r["OwnAddr1"]) == norm_addr(r["PropAddr"]), axis=1)
ctrl = df[df["same_addr"]]
control = {"parcels": int(len(ctrl)), "davidson_share_pct": round(100 * (ctrl["geo"] == "davidson_county").mean(), 2)}

# single-family subset geography
sf = df[df["LUDesc"] == "SINGLE FAMILY"]
sf_geo = {k: {"parcels": int((sf["geo"] == k).sum()), "parcel_share_pct": round(100 * (sf["geo"] == k).mean(), 2)} for k in geo_stats}

# land use groups
def lu_group(s):
    s = s.strip().upper()
    if s == "": return "Not recorded"
    if s == "SINGLE FAMILY": return "Single family"
    if "CONDO" in s: return "Condominium"
    if s.startswith("VACANT"): return "Vacant land"
    if s in ("DUPLEX", "TRIPLEX", "QUADPLEX") or s.startswith("APARTMENT"): return "Multifamily (duplex to apartment)"
    if s in ("CHURCH", "SCHOOL OR COLLEGE") or "METRO" in s or s == "MORTUARY/CEMETERY": return "Institutional / public"
    if "WAREHOUSE" in s or "WARHOUSE" in s or "MANUFACTURING" in s or "INDUSTRIAL" in s: return "Industrial / warehouse"
    return "Commercial / other"
df["lu_group"] = df["LUDesc"].map(lu_group)
lu_stats = {}
for k, sub in df.groupby("lu_group"):
    v = float(sub.loc[sub["value_known"], "TotlAppr_n"].sum())
    lu_stats[k] = {"parcels": int(len(sub)), "parcel_share_pct": round(100 * len(sub) / N, 2),
                   "value_share_pct": round(100 * v / TOTAL_VALUE, 2), "value_usd": v}

# council districts (zero-pad variants normalized to int)
def dist(s):
    s = str(s).strip()
    return int(s) if s.isdigit() else None
df["district"] = df["Council"].map(dist)
dstats = []
for d, sub in df[df["district"].notna()].groupby("district"):
    v = float(sub.loc[sub["value_known"], "TotlAppr_n"].sum())
    out_share = 100 * (sub["geo"].isin(["elsewhere_tennessee", "out_of_state", "foreign"])).mean()
    dstats.append({"district": int(d), "parcels": int(len(sub)), "value_usd": v,
                   "outside_davidson_parcel_share_pct": round(float(out_share), 2)})
dstats_sorted = sorted(dstats, key=lambda x: -x["outside_davidson_parcel_share_pct"])

stats = {
  "dataset": "Nashville Parcels (Parcels_view, ArcGIS FeatureServer layer 0), Metropolitan Government of Nashville and Davidson County",
  "snapshot_date": "2026-11-28", "rows": N, "server_count": N,
  "unit": "one row = one parcel on the Davidson County assessor ownership roll as published in the Parcels view",
  "total_appraised_value_usd": TOTAL_VALUE, "parcels_with_positive_appraisal": N_VALUE,
  "parcels_value_unknown": int(N - N_VALUE),
  "geography_method": "Owner mailing geography from OwnZip/OwnState/OwnCountry. Davidson County = OwnZip 5-digit in the set of ZIP codes that appear as PropZip in this same roll (39 ZIPs incl. shared-boundary ZIPs; the set is printed in data). Elsewhere Tennessee = OwnState TN with a mailing ZIP outside that set. Foreign = OwnCountry recorded and not US. Unknown = no state and no ZIP. Mailing address is a proxy for owner location, not proof of residence.",
  "by_geography": geo_stats,
  "outside_davidson": {"parcels": int(outside), "parcel_share_pct": round(100 * outside / N, 2),
                       "value_usd": outside_val, "value_share_pct": round(100 * outside_val / TOTAL_VALUE, 2)},
  "top_owner_states_outside_tn": df[df["own_state"].isin(["CA","TX","FL","GA","AZ","UT","NY","IL"])].groupby("own_state").size().sort_values(ascending=False).to_dict(),
  "owners": {"distinct_normalized_names": int(len(g)), "single_parcel_owners": single,
             "top_by_parcel_count": top_by_count, "top_by_value": top_by_value, "concentration": conc},
  "control_same_address": control,
  "single_family_by_geography": sf_geo, "single_family_parcels": int(len(sf)),
  "land_use_groups": lu_stats,
  "council": {"districts": len(dstats), "parcels_with_district": int(df["district"].notna().sum()),
              "highest_outside_share": dstats_sorted[:5], "lowest_outside_share": dstats_sorted[-5:]},
  "human_scale_derived": {
    "one_in_x_outside_value": round(1 / (outside_val / TOTAL_VALUE), 1),
    "outside_parcels_per_day_note": "share form used in brief"},
}
json.dump(stats, open(ROOT + "/stats.json", "w"), indent=1)
print(json.dumps({k: stats[k] for k in ("by_geography", "outside_davidson", "control_same_address")}, indent=1))
print("conc:", conc)
print("top count:", top_by_count[:5]); print("top value:", top_by_value[:5])
print("lu:", lu_stats); print("council top:", dstats_sorted[:3])
