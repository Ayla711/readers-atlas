"""Syria's governorates, drawn from China's point of view (decision A-22: the whole map follows Natural Earth's China
view).

Natural Earth's admin-1 layer follows de facto control, so it draws the part of the Golan Heights that Israel has held
since 1967 inside Israel's Northern District (IL-Z), and the UN buffer zone as a separate unit (SY-X01~, UNDOF). The
China view draws the whole Golan in Syria.

This script clips every Syrian unit to Syria's outline in the China view (ne_10m_admin_0_countries_chn.geojson) and
gives each piece of that outline no unit covers (the Golan) to the unit it shares the longest border with; the buffer
zone is folded into Quneitra in tools/countries.json (regions map SY-X01~ -> SY-QU). Units keep their Natural Earth
properties, so build_geo.py reads the output like any admin-1 file. Same method as tools/in_admin1.py.

Usage: python3 -I tools/sy_admin1.py <ne_10m_admin_1_states_provinces.geojson> <ne_10m_admin_0_countries_chn.geojson> <out.geojson>
Needs shapely (pip install shapely).
"""
import json
import sys

from shapely.geometry import mapping, shape
from shapely.ops import unary_union

A1, POV, OUT = sys.argv[1:4]
MIN_PIECE = 1e-4   # square degrees; smaller leftovers are rounding noise

syria = unary_union([shape(f["geometry"]).buffer(0) for f in json.load(open(POV, encoding="utf-8"))["features"]
                     if f["properties"]["ADM0_A3"] == "SYR"])
units = [f for f in json.load(open(A1, encoding="utf-8"))["features"] if f["properties"]["adm0_a3"] == "SYR"]
geoms = [shape(f["geometry"]).buffer(0) for f in units]

clipped = []
for f, g in zip(units, geoms):
    c = g.intersection(syria)
    cut = g.area - c.area
    if cut > MIN_PIECE:
        print(f"{f['properties']['name']}: {cut:.3f} sq deg outside Syria in the China view, left out", file=sys.stderr)
    clipped.append(c)

leftover = syria.difference(unary_union(geoms))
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
