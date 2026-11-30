"""Write data/countries.js (what the app needs: code, names, bounds, data files) from tools/countries.json (R-1),
plus the totals over every open country that the world page shows (counted by tools/world_stats.js).
Usage: python3 -I build_countries.py"""
import collections, json, os, subprocess
here = os.path.dirname(os.path.abspath(__file__))
cfg = json.load(open(os.path.join(here, "countries.json"), encoding="utf-8"))["countries"]
pub = [{k: c[k] for k in ["code", "iso", "name", "name_zh", "short", "short_zh", "region_term", "bounds", "small_regions", "wash", "groups", "data", "open"] if k in c} for c in cfg]
out = os.path.join(here, "..", "data", "countries.js")
def write(stats):
    with open(out, "w", encoding="utf-8") as fh:
        fh.write("// Generated from tools/countries.json by tools/build_countries.py. Do not edit by hand.\n")
        fh.write("window.RA_COUNTRIES = " + json.dumps(pub, ensure_ascii=False, indent=1) + ";\n")
        if stats:
            fh.write("// Totals over every open country, for the world page.\n")
            fh.write("window.RA_WORLD_STATS = " + json.dumps(stats) + ";\n")
write(None)  # the country list first: the counter reads it to find the data files
stats = json.loads(subprocess.run(["node", os.path.join(here, "world_stats.js"), os.path.join(here, "..")],
                                  check=True, capture_output=True, text=True).stdout)
write(stats)
# data/index.js: which countries hold each place, book, author and region, for shared links; and "needs": the countries
# whose books a country's places and lines use, which the app loads first (tools/build_index.js)
idx = json.loads(subprocess.run(["node", os.path.join(here, "build_index.js"), os.path.join(here, "..")], check=True, capture_output=True, text=True).stdout)
for c in pub:
    c.pop("needs", None)
    if c["code"] in idx["needs"]:
        c["needs"] = idx["needs"][c["code"]]
    c.pop("stats", None)
    if c["code"] in idx["stats"]:
        c["stats"] = idx["stats"][c["code"]]  # for the country's label on the map (js/app.js, country level)
# The wash of each open country on the map at country level (js/app.js, .country.is-open): one of five of the region
# washes (not lilac: too close to the land of the countries that are not open), given out so that countries that
# share a border differ and countries near each other mostly do. Borders are read off data/world-geo.js (the
# outlines share their border points); "near" is a point within two 2-degree squares. Most neighbours first.
TINTS = ["--wash-rose", "--wash-sage", "--wash-ochre", "--wash-aqua", "--wash-peach"]
def tints():
    src = open(os.path.join(here, "..", "data", "world-geo.js"), encoding="utf-8").read()
    world = json.JSONDecoder().raw_decode(src, src.index("window.RA_WORLD = ") + len("window.RA_WORLD = "))[0]
    isos = sorted(c["iso"] for c in pub if c.get("open"))
    points, squares = collections.defaultdict(set), collections.defaultdict(set)
    for w in world:
        if w["id"] in isos:
            for ring in w["g"]:
                for x, y in ring:
                    points[(x, y)].add(w["id"])
                    squares[(int(x // 2), int(y // 2))].add(w["id"])
    border, near = collections.defaultdict(set), collections.defaultdict(set)
    for ids in points.values():
        for a in ids:
            border[a] |= ids - {a}
    for (sx, sy), ids in squares.items():
        around = set().union(*(squares.get((sx + dx, sy + dy), set()) for dx in (-1, 0, 1) for dy in (-1, 0, 1)))
        for a in ids:
            near[a] |= around - {a}
    out, used = {}, collections.Counter()
    for iso in sorted(isos, key=lambda k: (-len(border[k]), -len(near[k]), k)):
        cost = lambda t: (sum(out.get(n) == t for n in border[iso]), sum(out.get(n) == t for n in near[iso]), used[t], TINTS.index(t))
        out[iso] = min(TINTS, key=cost)
        used[out[iso]] += 1
    same = sorted((a, b) for a in out for b in border[a] if a < b and out[a] == out[b])
    return out, same
tint, same = tints()
for c in pub:
    c.pop("tint", None)
    if c.get("open"):
        c["tint"] = tint[c["iso"]]
write(stats)
print("countries", [c["code"] for c in pub], "world", stats)
print("washes", dict(collections.Counter(tint.values())), "neighbours with the same wash:", same or "none")
print("index", {k: v for k, v in idx.items() if k != "stats"})
