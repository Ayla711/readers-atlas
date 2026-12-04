"""Afghanistan's provinces from Natural Earth admin-1, with two units renamed.

Natural Earth gives Panjshir (split from Parwan in 2004) the name and code of Parwan (AF-PAR), and Daykundi (split from
Uruzgan in 2004) the name and code of Uruzgan (AF-URU), so each pair would merge into one region. This script copies
the Afghan units and gives those two their own ISO 3166-2 codes and names, picked out by Natural Earth's adm1_code
(gn_name and woe_name already say Panjshir and Daykundi). Afghanistan's outline already matches the China view
(ne_10m_admin_0_countries_chn.geojson), so nothing is clipped.

Usage: python3 -I tools/af_admin1.py <ne_10m_admin_1_states_provinces.geojson> <out.geojson>
"""
import json
import sys

A1, OUT = sys.argv[1:3]
FIX = {"AFG-1769": ("AF-PAN", "Panjshir", "潘杰希尔省"), "AFG-1753": ("AF-DAY", "Daykundi", "戴孔迪省")}
out, seen = [], set()
for f in json.load(open(A1, encoding="utf-8"))["features"]:
    p = dict(f["properties"])
    if p["adm0_a3"] != "AFG":
        continue
    if p["adm1_code"] in FIX:
        p["iso_3166_2"], p["name"], p["name_zh"] = FIX[p["adm1_code"]]
        seen.add(p["adm1_code"])
    out.append({"type": "Feature", "properties": p, "geometry": f["geometry"]})
assert seen == set(FIX), set(FIX) - seen
codes = [f["properties"]["iso_3166_2"] for f in out]
assert len(codes) == len(set(codes)), "duplicate codes left"
json.dump({"type": "FeatureCollection", "features": out}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False)
print(f"{len(out)} units -> {OUT}", file=sys.stderr)
