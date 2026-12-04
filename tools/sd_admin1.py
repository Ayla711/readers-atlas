"""Sudan's states, drawn from China's point of view (decision A-22: the whole map follows Natural Earth's China view).

Natural Earth's admin-1 layer puts Bir Tawil, the strip south of the 22nd parallel that neither Egypt nor Sudan
claims, inside Sudan's Red Sea state; the China view leaves it out of Sudan. This script clips every Sudanese unit to
Sudan's outline in the China view (ne_10m_admin_0_countries_chn.geojson), the same method as tools/sy_admin1.py.
It also fixes two state codes that Natural Earth has swapped: Central Darfur is given SD-DE and East Darfur a second
SD-DS; ISO 3166-2 has SD-DC for Central Darfur and SD-DE for East Darfur.

Usage: python3 -I tools/sd_admin1.py <ne_10m_admin_1_states_provinces.geojson> <ne_10m_admin_0_countries_chn.geojson> <out.geojson>
Needs shapely (pip install shapely).
"""
import json
import sys

from shapely.geometry import mapping, shape
from shapely.ops import unary_union

A1, POV, OUT = sys.argv[1:4]
MIN_PIECE = 1e-4   # square degrees; smaller leftovers are rounding noise

sudan = unary_union([shape(f["geometry"]).buffer(0) for f in json.load(open(POV, encoding="utf-8"))["features"]
                     if f["properties"]["ADM0_A3"] == "SDN"])
units = [f for f in json.load(open(A1, encoding="utf-8"))["features"] if f["properties"]["adm0_a3"] == "SDN"]
geoms = [shape(f["geometry"]).buffer(0) for f in units]

clipped = []
for f, g in zip(units, geoms):
    c = g.intersection(sudan)
    cut = g.area - c.area
    if cut > MIN_PIECE:
        print(f"{f['properties']['name']}: {cut:.3f} sq deg outside Sudan in the China view, left out", file=sys.stderr)
    clipped.append(c)

leftover = sudan.difference(unary_union(geoms))
for piece in getattr(leftover, "geoms", [leftover]):
    if piece.area < MIN_PIECE:
        continue
    shared = [piece.boundary.intersection(c.buffer(1e-6)).length for c in clipped]
    i = max(range(len(clipped)), key=lambda k: shared[k])
    assert shared[i] > 0, ("piece touches no unit", piece.centroid)
    print(f"leftover {piece.area:.3f} sq deg at {piece.centroid.x:.2f},{piece.centroid.y:.2f} -> {units[i]['properties']['name']}",
          file=sys.stderr)
    clipped[i] = unary_union([clipped[i], piece])

ISO_FIX = {"Central Darfur": "SD-DC", "Eastern Darfur": "SD-DE"}
out = []
for f, c, g0 in zip(units, clipped, geoms):
    polys = [p for p in getattr(c, "geoms", [c]) if p.geom_type == "Polygon"]
    if g0.area - c.area > MIN_PIECE:
        polys = [p for p in polys if p.area >= MIN_PIECE]
    assert polys, f["properties"]["name"]
    g = unary_union(polys)
    props = dict(f["properties"])
    if props["name"] in ISO_FIX:
        props["iso_3166_2"] = ISO_FIX[props["name"]]
    out.append({"type": "Feature", "properties": props, "geometry": mapping(g)})
json.dump({"type": "FeatureCollection", "features": out}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False)
print(f"{len(out)} units -> {OUT}", file=sys.stderr)
