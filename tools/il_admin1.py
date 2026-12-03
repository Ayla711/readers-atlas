"""Israel's districts, drawn from China's point of view (decision A-22: the whole map follows Natural Earth's China
view).

Natural Earth's admin-1 layer follows de facto control, so it draws the part of the Golan Heights that Israel has held
since 1967 inside the Northern District (IL-Z). The China view draws the Golan in Syria (tools/sy_admin1.py gives it
to Quneitra).

This script clips every Israeli unit to Israel's outline in the China view (ne_10m_admin_0_countries_chn.geojson) and
gives each piece of that outline no unit covers to the unit it shares the longest border with (there are none today).
Units keep their Natural Earth properties, so build_geo.py reads the output like any admin-1 file. Same method as
tools/in_admin1.py and tools/sy_admin1.py.

Usage: python3 -I tools/il_admin1.py <ne_10m_admin_1_states_provinces.geojson> <ne_10m_admin_0_countries_chn.geojson> <out.geojson>
Needs shapely (pip install shapely).
"""
import json
import sys

from shapely.geometry import mapping, shape
from shapely.ops import unary_union

A1, POV, OUT = sys.argv[1:4]
MIN_PIECE = 1e-4   # square degrees; smaller leftovers are rounding noise

israel = unary_union([shape(f["geometry"]).buffer(0) for f in json.load(open(POV, encoding="utf-8"))["features"]
                     if f["properties"]["ADM0_A3"] == "ISR"])
units = [f for f in json.load(open(A1, encoding="utf-8"))["features"] if f["properties"]["adm0_a3"] == "ISR"]
geoms = [shape(f["geometry"]).buffer(0) for f in units]

clipped = []
for f, g in zip(units, geoms):
    c = g.intersection(israel)
    cut = g.area - c.area
    if cut > MIN_PIECE:
        print(f"{f['properties']['name']}: {cut:.3f} sq deg outside Israel in the China view, left out", file=sys.stderr)
    clipped.append(c)

leftover = israel.difference(unary_union(geoms))
for piece in getattr(leftover, "geoms", [leftover]):
    if piece.area < MIN_PIECE:
        continue
    shared = [piece.boundary.intersection(c.buffer(1e-6)).length for c in clipped]
    i = max(range(len(clipped)), key=lambda k: shared[k])
    assert shared[i] > 0, ("piece touches no unit", piece.centroid)
    print(f"leftover {piece.area:.3f} sq deg at {piece.centroid.x:.2f},{piece.centroid.y:.2f} -> {units[i]['properties']['name']}",
          file=sys.stderr)
    clipped[i] = unary_union([clipped[i], piece])

out = []
for f, c, g0 in zip(units, clipped, geoms):
    polys = [p for p in getattr(c, "geoms", [c]) if p.geom_type == "Polygon"]
    if g0.area - c.area > MIN_PIECE:
        polys = [p for p in polys if p.area >= MIN_PIECE]
    assert polys, f["properties"]["name"]
    g = unary_union(polys)
    out.append({"type": "Feature", "properties": f["properties"], "geometry": mapping(g)})
json.dump({"type": "FeatureCollection", "features": out}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False)
print(f"{len(out)} units -> {OUT}", file=sys.stderr)
