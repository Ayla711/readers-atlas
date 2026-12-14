"""12-13: film locations. The owner found the atlas thin on film locations (50, of which 23 in the UK and 14 of those
Harry Potter) and set the rule: one film location for a book, more only for a series. Thirty places for books already
in the atlas, each documented in the English or Chinese Wikipedia article of the place or of the film (quoted in
fact_source, fetched 12-13). Coordinates are the article coordinates. Photos are Wikimedia Commons files under a free
licence, landscape, taken as 960 px thumbnails and resized to 800 px with sips (macOS).
Usage: python3 -I add_film_1213.py <app_dir> <dir with the downloaded thumbnails, named <place id>.jpg>"""
import json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, IMG = sys.argv[1], sys.argv[2]
SRC = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "film_1213.json"), encoding="utf-8"))
M = "12-13: film locations, one for a book (tools/content/batches/add_film_1213.py)"
PD = "https://creativecommons.org/publicdomain/mark/1.0/"

def ids(path):
    return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))

def size(path):
    out = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", path], capture_output=True, text=True, check=True).stdout
    return int(re.search(r"pixelWidth: (\d+)", out).group(1)), int(re.search(r"pixelHeight: (\d+)", out).group(1))

all_books = set()
for cc in os.listdir(f"{APP}/data"):
    if os.path.exists(f"{APP}/data/{cc}/books.js"):
        all_books |= ids(f"{APP}/data/{cc}/books.js")

by_cc = {}
for p in SRC["places"]:
    by_cc.setdefault(p["country"], []).append(p)
credits = []
for cc, ps in sorted(by_cc.items()):
    b.init(APP, "", cc, "2026-12-13")
    have = ids(b.data("places.js"))
    recs = []
    for p in ps:
        assert p["id"] not in have, p["id"]
        assert all(x in all_books for x in p["book_ids"]), p["id"]
        rec = b.P(p["id"], p["name"], p["name_zh"], p["lat"], p["lon"], p.get("coord_label") or p["name"], p["coord_source"],
                  "film_location", adaptation=p["adaptation"], scene=p["scene_zh"].rstrip().rstrip("。"),
                  scene_en=p["scene_en"].rstrip().rstrip("."), book_ids=p["book_ids"], fact_source=p["fact_source"])
        if p.get("offshore_island"):
            rec["offshore_island"] = True
        ph = p["photo"]
        src, rel = f"{IMG}/{p['id']}.jpg", f"images/places/{p['id']}.jpg"
        subprocess.run(["sips", "--resampleWidth", "800", "-s", "format", "jpeg", "-s", "formatOptions", "82", src, "--out", f"{APP}/{rel}"],
                       capture_output=True, check=True)
        w, h = size(f"{APP}/{rel}")
        assert w == 800 and w > h, (p["id"], w, h)
        lic_url = ph["license_url"] or (PD if ph["license"] == "Public domain" else "")
        assert lic_url, p["id"]
        rec["photo"] = {"file": rel, "width": w, "height": h, "author": ph["author"], "license": ph["license"], "license_url": lic_url,
                        "source": ph["source"], "alt_en": ph["alt_en"], "alt_zh": ph["alt_zh"]}
        recs.append(rec)
        credits.append(f"| {p['name']} | {ph['author']} | [{ph['license']}]({lic_url}) | [Commons]({ph['source']}) |\n")
    b.append(b.data("places.js"), recs, M)
with open(f"{APP}/docs/photo-credits.md", "a", encoding="utf-8") as f:
    f.writelines(credits)
print(len(SRC["places"]), "film locations in", len(by_cc), "countries")
