"""Charts for the Nashville parcels brief. Brand palette: charcoal #232323, amber #E8A33D, teal #2A9D8F."""
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = __file__.rsplit("/code/", 1)[0]
S = json.load(open(ROOT + "/stats.json"))
CHAR, AMBER, TEAL, GREY = "#232323", "#E8A33D", "#2A9D8F", "#8A8A8A"
plt.rcParams.update({"font.size": 11, "axes.edgecolor": CHAR, "text.color": CHAR,
                     "axes.labelcolor": CHAR, "xtick.color": CHAR, "ytick.color": CHAR})
FOOT = "Source: Nashville Parcels view (Parcels_view layer 0), pulled 2026-11-28, n=287,928 parcels. Shares derived."

def save(fig, name):
    fig.tight_layout(); fig.savefig(ROOT + "/charts/" + name, dpi=160, bbox_inches="tight"); plt.close(fig); print(name)

g = S["by_geography"]
order = [("davidson_county", "Davidson County", TEAL), ("elsewhere_tennessee", "Elsewhere in TN", GREY),
         ("out_of_state", "Out of state", AMBER), ("foreign", "Foreign (56 parcels)", CHAR), ("unknown", "Unknown (60)", "#CCCCCC")]
fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
for ax, key, title in ((axes[0], "parcel_share_pct", "Share of parcels (%)"), (axes[1], "value_share_pct", "Share of appraised value (%)")):
    vals = [g[k][key] for k, _, _ in order]
    ax.barh([l for _, l, _ in order][::-1], vals[::-1], color=[c for _, _, c in order][::-1])
    for i, v in enumerate(vals[::-1]): ax.text(v + 0.6, i, f"{v:.2f}%" if v < 1 else f"{v:.1f}%", va="center")
    ax.set_xlabel(title); ax.set_xlim(0, 100)
axes[0].set_title("Owner mailing geography: parcels vs value", loc="left", fontweight="bold")
fig.text(0.005, 0.005, FOOT, fontsize=8, color=GREY)
save(fig, "chart_geography_parcels_vs_value.png")

c = S["owners"]["concentration"]
labels = list(c.keys()); pv = [c[k]["parcel_share_pct"] for k in labels]; vv = [c[k]["value_share_pct"] for k in labels]
fig, ax = plt.subplots(figsize=(9, 4.4))
x = range(len(labels)); w = 0.38
ax.bar([i - w/2 for i in x], pv, w, color=TEAL, label="Share of all parcels")
ax.bar([i + w/2 for i in x], vv, w, color=AMBER, label="Share of all appraised value")
ax.set_xticks(list(x)); ax.set_xticklabels([f"{k} parcels\n({c[k]['owners']:,} owners)" for k in labels])
ax.set_ylabel("Share (%)"); ax.legend(frameon=False)
ax.set_title("Repeat owners: share held by owners at each holding size", loc="left", fontweight="bold")
fig.text(0.005, 0.005, FOOT, fontsize=8, color=GREY)
save(fig, "chart_owner_concentration.png")

lu = S["land_use_groups"]
items = sorted(lu.items(), key=lambda kv: -kv[1]["parcels"])
fig, ax = plt.subplots(figsize=(9, 4.6))
ax.barh([k for k, _ in items][::-1], [v["parcel_share_pct"] for _, v in items][::-1], color=TEAL)
for i, (_, v) in enumerate(items[::-1]):
    ax.text(v["parcel_share_pct"] + 0.8, i, f"{v['parcel_share_pct']:.1f}% parcels, {v['value_share_pct']:.1f}% of value", va="center")
ax.set_xlim(0, 88); ax.set_xlabel("Share of parcels (%)")
ax.set_title("Land-use groups: parcels and appraised value", loc="left", fontweight="bold")
fig.text(0.005, 0.005, FOOT, fontsize=8, color=GREY)
save(fig, "chart_land_use.png")

cd = S["council"]["highest_outside_share"] + S["council"]["lowest_outside_share"]
cd = sorted(cd, key=lambda d: d["outside_davidson_parcel_share_pct"])
fig, ax = plt.subplots(figsize=(9, 4.4))
ax.barh([f"District {d['district']}" for d in cd], [d["outside_davidson_parcel_share_pct"] for d in cd],
        color=[AMBER if d["outside_davidson_parcel_share_pct"] > 20 else TEAL for d in cd])
for i, d in enumerate(cd):
    ax.text(d["outside_davidson_parcel_share_pct"] + 0.7, i, f"{d['outside_davidson_parcel_share_pct']:.1f}% ({d['parcels']:,} parcels)", va="center")
ax.set_xlim(0, 52); ax.set_xlabel("Parcels with owner mailing address outside Davidson County (%)")
ax.set_title("Council districts: highest and lowest outside-county mailing shares", loc="left", fontweight="bold")
fig.text(0.005, 0.005, FOOT, fontsize=8, color=GREY)
save(fig, "chart_council_outside_share.png")
