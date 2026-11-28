"""Independent verification: csv-only recomputation of decisive figures (separate implementation)."""
import csv, json, re
from collections import Counter, defaultdict

ROOT = __file__.rsplit("/code/", 1)[0]
rows = list(csv.DictReader(open(ROOT + "/data/parcels_raw.csv")))
S = json.load(open(ROOT + "/stats.json"))
checks = {}
checks["rows"] = len(rows) == 287928
prop_zips = {r["PropZip"][:5] for r in rows if re.match(r"^\d{5}", r["PropZip"] or "")} - {"00000"}
def geo(r):
    c = (r["OwnCountry"] or "").strip().upper()
    if c and c not in ("US", "USA", "UNITED STATES"): return "foreign"
    st = (r["OwnState"] or "").strip().upper(); z = (r["OwnZip"] or "")[:5]
    if not st and not re.match(r"^\d{5}", z or ""): return "unknown"
    if z in prop_zips: return "davidson_county"
    if st == "TN": return "elsewhere_tennessee"
    if not st: return "unknown"
    return "out_of_state"
cnt = Counter(geo(r) for r in rows)
val = defaultdict(float); tot = 0.0
for r in rows:
    try: v = float(r["TotlAppr"])
    except (TypeError, ValueError): v = 0.0
    if v > 0: val[geo(r)] += v; tot += v
for k in cnt:
    checks[f"parcels_{k}"] = cnt[k] == S["by_geography"][k]["parcels"]
    checks[f"value_share_{k}"] = abs(100 * val[k] / tot - S["by_geography"][k]["value_share_pct"]) < 0.02
checks["total_value"] = abs(tot - S["total_appraised_value_usd"]) < 1.0
own = Counter(re.sub(r"\s+", " ", (r["Owner"] or "").strip().upper()).rstrip(".") for r in rows)
own.pop("", None)
ge10 = sum(v for v in own.values() if v >= 10)
checks[">=10_parcels"] = ge10 == S["owners"]["concentration"][">=10"]["parcels"]
checks["top_owner"] = own.most_common(1)[0][0] == S["owners"]["top_by_parcel_count"][0]["owner_n"]
print(json.dumps({"pass": all(checks.values()), "checks": checks}, indent=1))
json.dump({"pass": all(checks.values()), "checks": checks}, open(ROOT + "/data/verify_independent_output.json", "w"), indent=1)
assert all(checks.values())
