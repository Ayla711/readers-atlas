"""Antarctica with its ice shelves (2026-12-06). Natural Earth draws the continent's admin-0 and admin-1 shapes
without the floating ice shelves, so the Ross Ice Shelf (the "Barrier" of Scott and Amundsen) and the Bay of Whales
would lie in open sea. This adds Natural Earth's ice-shelf polygons (ne_*_antarctic_ice_shelves_polys, public domain)
to Antarctica, as part of the land.
Usage:
  python3 -I tools/aq_shelves.py admin1 <ne_10m_admin_1_states_provinces.geojson> <ne_10m_antarctic_ice_shelves_polys.geojson> <out.geojson>
      -> the admin-1 file for `build_geo.py <out> <admin0> aq data/aq/geo.js` (Antarctica's units plus one unit per shelf, AQ-SHELF)
  python3 -I tools/aq_shelves.py admin0 <ne_50m_admin_0_countries.geojson> <ne_50m_antarctic_ice_shelves_polys.geojson> <out.geojson>
      -> the admin-0 file for `build_geo.py <admin1> <out> world data/world-geo.js` (the shelves joined to the ATA outline)
"""
import json, sys
MODE, BASE, SHELVES, OUT = sys.argv[1:5]
base, shelves = json.load(open(BASE)), json.load(open(SHELVES))
def polys(g): return [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
if MODE == "admin1":
    feats = [f for f in base["features"] if f["properties"].get("adm0_a3") == "ATA"]
    for f in shelves["features"]:
        feats.append({"type": "Feature", "properties": {"adm0_a3": "ATA", "iso_3166_2": "AQ-SHELF", "name": f["properties"].get("name") or "Ice shelf"}, "geometry": f["geometry"]})
    base["features"] = feats
else:
    extra = [p for f in shelves["features"] for p in polys(f["geometry"])]
    for f in base["features"]:
        if f["properties"].get("ADM0_A3") == "ATA":
            f["geometry"] = {"type": "MultiPolygon", "coordinates": polys(f["geometry"]) + extra}
json.dump(base, open(OUT, "w"))
print(MODE, len(base["features"]), "features")
