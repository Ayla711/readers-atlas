"""Patch data/world-geo.js after build_geo.py world (12-05).
- Hawaii becomes its own outline, "Hawaii (United States)" (id HAW, like Greenland (Denmark)): the rings of the
  United States outline that lie in the Hawaiian chain move to it, so a click on Hawaii opens the Hawaii entry.
- Western Sahara keeps its outline under its full name instead of Natural Earth's short "W. Sahara".
Runs again without changing anything once applied.
Usage: python3 -I tools/split_world.py data/world-geo.js"""
import json
import sys

PATH = sys.argv[1]
HAWAII = (-179.0, 18.0, -154.0, 29.0)  # lon/lat box of the Hawaiian chain
src = open(PATH, encoding="utf-8").read()
key = "window.RA_WORLD = "
i = src.index(key) + len(key)
j = src.index(";\n", i)
world = json.loads(src[i:j])
ids = [c["id"] for c in world]
if "HAW" not in ids:
    usa = world[ids.index("USA")]
    inside = lambda ring: all(HAWAII[0] <= x <= HAWAII[2] and HAWAII[1] <= y <= HAWAII[3] for x, y in ring)
    haw = [r for r in usa["g"] if inside(r)]
    usa["g"] = [r for r in usa["g"] if not inside(r)]
    world.insert(ids.index("USA") + 1, {"id": "HAW", "name": "Hawaii (United States)", "name_zh": "夏威夷（美国）", "g": haw})
    print("Hawaii rings moved:", len(haw))
for c in world:
    if c["id"] == "SAH":
        c["name"], c["name_zh"] = "Western Sahara", "西撒哈拉"
open(PATH, "w", encoding="utf-8").write(src[:i] + json.dumps(world, ensure_ascii=False, separators=(",", ":")) + src[j:])
