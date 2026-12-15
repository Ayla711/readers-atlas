"""12-13: more comics. With the genre filter showing 29 comics the owner found them too few and relaxed the rule of
12-08 (two independent lists): one of the lists recorded in docs/memoir-letters-comics-audit-1208.md is now enough,
provided the work has a place that says something about it. She approved fourteen works, V for Vendetta among them,
and asked for the famous Japanese series to come back in: twenty-one comics, nineteen new places, twenty-one scene
notes (V for Vendetta and From Hell sit on places already in the atlas). All in copyright: scene notes only, draft.
Facts from the Wikipedia pages named in fact_source, fetched 12-13. Photos are Wikimedia Commons files under a free
licence, landscape, taken as 960 px thumbnails and resized to 800 px with sips (macOS).
Lists: sales (Crayon Shin-chan, KochiKame, Detective Conan, Attack on Titan, Naruto, Garfield, Superman, Spider-Man);
Japan Media Arts 100 and sales (Hunter × Hunter, Fullmetal Alchemist); Tezuka Osamu Cultural Prize (Golden Kamuy;
Kingdom, also on the sales list); Angoulême best album (V for Vendetta 1990, Calvin and Hobbes 1992, Jerusalem 2012,
The Arab of the Future 2015); Eisner best album (From Hell 2000, Safe Area Goražde 2001); The Comics Journal's top
three (Krazy Kat, Pogo); Le Monde's 100 books (Gaston).
A second file, comics2_1213.json, holds nine comics from other countries that the owner approved the same day (Father and
Son, The Kampung Boy, Töpffer's Histoire de Mr. Vieux Bois, Suske en Wiske, Condorito, Monica and Friends, Exit Wounds,
Diabolik, and Jimmy Liao's Turn Left, Turn Right): most are on none of the lists; each article states the work's standing.
A third file, comics3_1214.json (12-14), holds five Chinese comics, one for each tradition, as the owner asked: Feng Zikai's
Zikai Manhua (literati cartoons), He Youzhi's Great Changes in a Mountain Village (lianhuanhua), Old Master Q (Hong Kong),
Tsai Chih-chung's Zhuangzi Speaks (Taiwan) and Li Kunwu's A Chinese Life (contemporary). The facts on He Youzhi come from
the newspaper pages quoted in fact_source; the statue of Old Master Q is cropped to landscape from a portrait photograph.
A fourth file, comics4_1214.json (12-14), holds Akira, which the owner approved with only the author's birthplace to pin it on.
A fifth file, comics5_1215.json (12-15), holds one comic for each of ten countries that had none, from the shortlist in
docs/comics-by-country-shortlist-1214.md, which the owner approved as a whole: Ginger Meggs (au), Footrot Flats (nz),
Tom Poes (nl), Dooly the Little Dinosaur (kr), Bamse (se), Rasmus Klump (dk), the Moomin comic strips (fi), Čtyřlístek (cz),
Zé Povinho (pt) and Corridor (in). Nine new places; the Moomin strips go on the Moomin Museum in Tampere, already in the
atlas, whose book_ids the file's "existing_places" extends.
Usage: python3 -I add_comics_1213.py <app_dir> <dir with the downloaded thumbnails, named <place id>.jpg> [json file name]"""
import json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, IMG = sys.argv[1], sys.argv[2]
NAME = sys.argv[3] if len(sys.argv) > 3 else "comics_1213.json"
SRC = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), NAME), encoding="utf-8"))
DATE = "2026-12-15" if NAME == "comics5_1215.json" else "2026-12-14" if NAME in ("comics3_1214.json", "comics4_1214.json") else "2026-12-13"
M = (f"12-15: a comic for each of ten countries that had none (tools/content/batches/add_comics_1213.py, {NAME})" if NAME == "comics5_1215.json"
     else "12-13: more comics and manga (tools/content/batches/add_comics_1213.py)" if NAME == "comics_1213.json"
     else f"12-14: Chinese comics, one for each tradition (tools/content/batches/add_comics_1213.py, {NAME})" if NAME == "comics3_1214.json"
     else f"12-14: Akira (tools/content/batches/add_comics_1213.py, {NAME})" if NAME == "comics4_1214.json"
     else f"12-13: comics from other countries (tools/content/batches/add_comics_1213.py, {NAME})")
PD = "https://creativecommons.org/publicdomain/mark/1.0/"

def ids(path):
    return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read())) if os.path.exists(path) else set()

def by(items, key):
    out = {}
    for x in items:
        out.setdefault(key(x), []).append(x)
    return out

def size(path):
    out = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", path], capture_output=True, text=True, check=True).stdout
    return int(re.search(r"pixelWidth: (\d+)", out).group(1)), int(re.search(r"pixelHeight: (\d+)", out).group(1))

all_books, all_places = set(), set()
for cc in os.listdir(f"{APP}/data"):
    all_books |= ids(f"{APP}/data/{cc}/books.js")
    all_places |= ids(f"{APP}/data/{cc}/places.js")

# ---- books
BOOK_KEYS = ["id", "title", "title_zh", "title_orig", "author", "author_zh", "author_orig", "year", "orig_lang", "form", "public_domain", "source_url"]
for cc, bs in sorted(by(SRC["books"], lambda x: x["country"]).items()):
    recs = []
    for x in bs:
        assert x["id"] not in all_books, x["id"]
        x = dict(x, form="Comics")
        recs.append({k: x[k] for k in BOOK_KEYS if x.get(k) not in (None, "") or k == "source_url"})
    b.append(f"{APP}/data/{cc}/books.js", recs, M)
new_books = {x["id"] for x in SRC["books"]}

# ---- places, each with its picture
credits = []
for cc, ps in sorted(by(SRC["places"], lambda x: x["country"]).items()):
    b.init(APP, "", cc, DATE)
    recs = []
    for p in ps:
        assert p["id"] not in all_places, p["id"]
        # place notes are stored without a closing full stop: the app adds one
        args = (p["id"], p["name"], p["name_zh"], p["lat"], p["lon"], p["coord_label"], p["coord_source"],
                p["note_en"].rstrip().rstrip("."), p["note_zh"].rstrip().rstrip("。"))
        kw = {"fact_source": p["fact_source"]}
        t = p["place_type"]
        if t == "original":
            rec = b.ORIG(*args, **kw)
        elif t == "prototype":
            rec = b.PROTO(*args, **kw)
        else:
            assert t == "pilgrimage" and all(x in new_books | all_books for x in p["book_ids"]), p["id"]
            rec = b.PIL(*args, p["book_ids"], **kw)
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
new_places = {p["id"] for p in SRC["places"]}

# ---- places already in the atlas that take a new book (comics5_1215.json)
for pid, extra in SRC.get("existing_places", {}).items():
    cc = pid.split("-")[0]
    path = f"{APP}/data/{cc}/places.js"
    text = open(path, encoding="utf-8").read()
    m = re.search(r'(\{ id: "' + re.escape(pid) + r'",.*?book_ids: \[)([^\]]*)(\])', text)
    assert m and all(x in new_books for x in extra), pid
    have = re.findall(r'"([^"]+)"', m.group(2))
    add = [x for x in extra if x not in have]
    if add:
        text = text[:m.end(2)] + "".join(f', "{x}"' for x in add) + text[m.end(2):]
        open(path, "w", encoding="utf-8").write(text)

# ---- scene notes
for cc, ls in sorted(by(SRC["lines"], lambda x: x["id"].split("-")[0]).items()):
    b.init(APP, "", cc, DATE)
    have = ids(b.data("lines.js"))
    recs = []
    for l in ls:
        assert l["id"] not in have and l["book_id"] in new_books and l["place_id"] in new_places | all_places, l["id"]
        recs.append(b.S(l["id"], l["book_id"], l["place_id"], l["location"], l["location_zh"], l["text_en"].rstrip().rstrip("."),
                        l["text_zh"].rstrip().rstrip("。"), l["highlight_en"], l["highlight_zh"], l["fact_source"]))
    b.append(b.data("lines.js"), recs, M)

with open(f"{APP}/docs/photo-credits.md", "a", encoding="utf-8") as f:
    f.writelines(credits)
print(len(SRC["books"]), "books,", len(SRC["places"]), "places,", len(SRC["lines"]), "scene notes")
