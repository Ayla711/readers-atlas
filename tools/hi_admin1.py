"""Hawaii as its own entry, "Hawaii (United States)" (12-05, like Greenland (Denmark)).
Natural Earth draws Hawaii as one admin-1 unit of the United States (US-HI). This script splits it into its four
counties by island, for build_geo.py (country "hi", iso HAW), and leaves out the Northwestern Hawaiian Islands
(Papahanaumokuakea), which lie far off the main chain. Kalawao County (the Kalaupapa peninsula of Molokai) is part
of the Molokai outline in Natural Earth, so it is counted in Maui County.
Usage: python3 -I tools/hi_admin1.py <ne_10m_admin_1_states_provinces.geojson> <out.geojson>
Needs shapely. The United States entry leaves US-HI out ("pov_drop" in tools/countries.json)."""
import json
import sys

from shapely.geometry import mapping, shape
from shapely.ops import unary_union

SRC, OUT = sys.argv[1], sys.argv[2]
COUNTIES = [  # by the longitude of each island's centre, east to west
    ("US-HI-HAW", "Hawaii County", "夏威夷县", -155.9, 0),
    ("US-HI-MAU", "Maui County", "茂宜县", -157.35, -155.9),
    ("US-HI-HON", "Honolulu", "檀香山市县", -158.5, -157.35),
    ("US-HI-KAU", "Kauai County", "考艾县", -160.6, -159.0),
]
hi = next(f for f in json.load(open(SRC, encoding="utf-8"))["features"] if f["properties"].get("iso_3166_2") == "US-HI")
parts = list(shape(hi["geometry"]).geoms)
feats = []
for iso, name, zh, lo, hi_lon in COUNTIES:
    own = [g for g in parts if lo <= g.centroid.x < hi_lon]
    feats.append({"type": "Feature", "properties": {"adm0_a3": "HAW", "iso_3166_2": iso, "name": name, "name_zh": zh},
                  "geometry": mapping(unary_union(own))})
    print(iso, name, len(own), "islands")
json.dump({"type": "FeatureCollection", "features": feats}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False)
