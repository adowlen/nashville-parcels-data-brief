"""Pull the full Nashville Parcels_view layer (layer 0) via ArcGIS REST pagination."""
import json, time
import requests
import pandas as pd

BASE = "https://services2.arcgis.com/HdTo6HJqh92wn4D8/arcgis/rest/services/Parcels_view/FeatureServer/0"
FIELDS = "OBJECTID,STANPAR,ParID,Council,TaxDist,Owner,OwnDate,SalePrice,OwnAddr1,OwnAddr2,OwnAddr3,OwnCity,OwnState,OwnCountry,OwnZip,PropAddr,PropCity,PropZip,Acres,LUCode,LUDesc,LandAppr,ImprAppr,TotlAppr,Zoning,Lat,Lon"
OUT = __file__.rsplit("/code/", 1)[0] + "/data/parcels_raw.csv"

s = requests.Session()
cnt = s.get(BASE + "/query", params={"where": "1=1", "returnCountOnly": "true", "f": "json"}, timeout=60).json()["count"]
print("server count:", cnt)
rows, offset = [], 0
while True:
    r = s.get(BASE + "/query", params={
        "where": "1=1", "outFields": FIELDS, "returnGeometry": "false",
        "resultOffset": offset, "resultRecordCount": 2000,
        "orderByFields": "OBJECTID", "f": "json"}, timeout=120)
    feats = r.json().get("features", [])
    if not feats:
        break
    rows.extend(f["attributes"] for f in feats)
    offset += len(feats)
    print("pulled", len(rows))
    if len(feats) < 2000:
        break
    time.sleep(0.2)
df = pd.DataFrame(rows)
assert len(df) == cnt, (len(df), cnt)
df.to_csv(OUT, index=False)
json.dump({"server_count": cnt, "pulled_rows": len(df), "pulled_at": "2026-11-28"},
          open(OUT.rsplit("/", 1)[0] + "/pull_log.json", "w"), indent=1)
print("saved", OUT, len(df))
