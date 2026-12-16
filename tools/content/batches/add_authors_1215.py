"""12-15: the first batch of authors the audit of 12-15 found missing (docs/full-audit-1215.md, part 4): fifty writers,
fifty-five books, forty-five new places, from the shortlist in docs/authors-first-60-shortlist-1215.md, which the owner
approved ("take the fifty first"). The ten writers whose place has no free photograph yet are left for later: Wang Wei,
Tang Xianzu, Guan Hanqing, Sima Guang, Yang Jiang, Jia Pingwa, Kabir, Yunus Emre, Horace, Pinter.
All new lines are drafts. Excerpts were cut by script from the editions named in "checked", never typed; translations
marked "own" are ours. Works still in copyright have scene notes only. The rule of docs/content-pack-spec.md 3.1 (seventy
years after the author's death; fifty for Chinese works) also keeps Something Fresh, "In a Station of the Metro" and "The
Case of the Murder on D. Hill" to scene notes, though they are free in the United States.
Places: coordinates from the sources named in coord_checked; facts from the pages quoted in fact_source. Photographs are
Wikimedia Commons files under a free licence, taken as 960 px thumbnails, each one looked at; two are cropped from
taller pictures. Seven places already in the atlas get a sentence about the new work ("notes").
A second file, authors2_1215.json, holds the other ten, which the owner approved the same evening after a second search
for photographs: Wang Wei, Sima Guang and Horace at the places first proposed; Tang Xianzu at Mei Pass, which his play
crosses; Guan Hanqing at the Huai'an yamen; Kabir at Maghar, where he died; Yunus Emre at his mosque in Karaman; and, with
another work than the one first proposed, Yang Jiang (We Three, on the Qian house in Wuxi, already in the atlas), Jia Pingwa
(Ruined City, on the wall of Xi'an) and Pinter (The Homecoming, on his house in Worthing).
A third file, works_1215.json, holds 42 works the same audit missed although most of their authors were in the atlas, and
ancient works without a known author (Ayla, 12-15: take the 42). Left out: the Panchatantra (nobody knows where its city
was) and the Story of Sinuhe (no usable photograph of Lisht). The Tempest is on Shakespeare's Globe, because Bermuda has no
country file. Capital is a scene note: no German text could be fetched to check an excerpt against.
A fourth file, authors3_1215.json, holds the second list of 48 authors (Ayla, 12-15: take them as listed). Cao Cao and
Lai He were left out because no usable photograph of Jieshi Mountain or the Lai He Memorial Hall was found. Most of the
authors are Chinese. Zhang Henshui is a scene note because no text of Fate in Tears and Laughter could be found to check
against; Sade is a scene note by choice.
Usage: python3 -I add_authors_1215.py <app_dir> <dir with the downloaded thumbnails> [json file name]"""
import json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, IMG = sys.argv[1], sys.argv[2]
NAME = sys.argv[3] if len(sys.argv) > 3 else "authors_1215.json"
SRC = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), NAME), encoding="utf-8"))
DATE = "2026-12-15"
M = ("12-15: the second list of authors found missing by the audit (tools/content/batches/add_authors_1215.py, authors3_1215.json)" if NAME == "authors3_1215.json"
     else "12-15: major works found missing by the audit (tools/content/batches/add_authors_1215.py, works_1215.json)" if NAME == "works_1215.json"
     else "12-15: fifty authors found missing by the audit (tools/content/batches/add_authors_1215.py)" if NAME == "authors_1215.json"
     else f"12-15: the other ten of the first sixty (tools/content/batches/add_authors_1215.py, {NAME})")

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

have = {k: set() for k in ("books", "places", "lines")}
for cc in os.listdir(f"{APP}/data"):
    for k in have:
        have[k] |= ids(f"{APP}/data/{cc}/{k}.js")
new = {"books": [x["id"] for x in SRC["books"]], "places": [x["id"] for x in SRC["places"]], "lines": [x["id"] for x in SRC["quotes"] + SRC["scenes"]]}
for k, v in new.items():
    assert len(v) == len(set(v)) and not have[k] & set(v), (k, have[k] & set(v))
for x in SRC["quotes"] + SRC["scenes"]:
    assert x["book_id"] in new["books"] and all(p in have["places"] or p in new["places"] for p in x["place_ids"]), x["id"]

KEYS = ["id", "title", "title_zh", "title_orig", "author", "author_zh", "author_orig", "year", "orig_lang", "form", "public_domain", "source_url", "aliases"]
for cc, bs in sorted(by(SRC["books"], lambda x: x["country"]).items()):
    b.append(f"{APP}/data/{cc}/books.js", [{k: x[k] for k in KEYS if x[k] not in (None, []) or k == "source_url"} for x in bs], M)

credits = []
for cc, ps in sorted(by(SRC["places"], lambda x: x["country"]).items()):
    b.init(APP, "", cc, DATE)
    recs = []
    for p in ps:
        args = (p["id"], p["name"], p["name_zh"], p["lat"], p["lon"], p["coord_label"], p["coord_source"], p["note_en"], p["note_zh"])
        kw = {"fact_source": p["fact_source"]}
        rec = (b.ORIG(*args, **kw) if p["place_type"] == "original" else b.PROTO(*args, **kw) if p["place_type"] == "prototype"
               else b.PIL(*args, p["book_ids"], **kw))
        ph, rel = p["photo"], f"images/places/{p['id']}.jpg"
        src = f"{IMG}/{ph['file']}"
        if ph.get("crop"):
            w, h = size(src)
            x0, y0, x1, y1 = ph["crop"]
            cut = f"{IMG}/{p['id']}.cut.jpg"
            subprocess.run(["sips", "--cropToHeightWidth", str(round((y1 - y0) * h)), str(round((x1 - x0) * w)), "--cropOffset", str(round(y0 * h)), str(round(x0 * w)),
                            src, "--out", cut], capture_output=True, check=True)
            src = cut
        subprocess.run(["sips", "--resampleWidth", "800", "-s", "format", "jpeg", "-s", "formatOptions", "82", src, "--out", f"{APP}/{rel}"], capture_output=True, check=True)
        w, h = size(f"{APP}/{rel}")
        assert w == 800 and w > h, (p["id"], w, h)
        rec["photo"] = {"file": rel, "width": w, "height": h, **{k: ph[k] for k in ("author", "license", "license_url", "source", "alt_en", "alt_zh")},
                        **({"cropped": True} if ph.get("crop") else {})}
        recs.append(rec)
        credits.append(f"| {p['name']} | {ph['author']}{' (cropped)' if ph.get('crop') else ''} | [{ph['license']}]({ph['license_url']}) | [Commons]({ph['source']}) |\n")
    b.append(b.data("places.js"), recs, M)

Q = ["id", "book_id", "place_ids", "location", "location_zh", "text_orig", "highlight_orig", "text_en", "highlight_en", "text_zh", "highlight_zh", "translation"]
home = {x["id"]: x["country"] for x in SRC["places"]}
for cc in os.listdir(f"{APP}/data"):
    for x in ids(f"{APP}/data/{cc}/places.js"):
        home.setdefault(x, cc)
recs = {}
for x in SRC["quotes"]:
    recs.setdefault(home[x["place_ids"][0]], []).append({**{k: x[k] for k in Q if k in x}, "status": "draft", "checked": f"{x['checked']}, {DATE}"})
for x in SRC["scenes"]:
    recs.setdefault(home[x["place_ids"][0]], []).append({"id": x["id"], "kind": "scene", **{k: v for k, v in x.items() if k not in ("id", "fact_source")}, "status": "draft", "fact_source": x["fact_source"]})
for cc, ls in sorted(recs.items()):
    b.append(f"{APP}/data/{cc}/lines.js", ls, M)

# a sentence on the new work in the notes of places the atlas already had
for pid, n in SRC["notes"].items():
    path = f"{APP}/data/{home[pid]}/places.js"
    rows = open(path, encoding="utf-8").read().split("\n")
    k = [i for i, r in enumerate(rows) if r.startswith(f'  {{ id: "{pid}"')]
    assert len(k) == 1, pid
    r = rows[k[0]]
    for key, add, sep in (("note", n["zh"], "。"), ("note_en", n["en"], ". ")):
        m = re.search(r'\b' + key + r': ("(?:[^"\\]|\\.)*")', r)
        assert m, (pid, key)
        r = r[:m.start(1)] + json.dumps(json.loads(m.group(1)) + sep + add, ensure_ascii=False) + r[m.end(1):]
    if n.get("book_ids"):  # a pilgrimage place lists the books it stands for
        m = re.search(r'(book_ids: \[)([^\]]*)(\])', r)
        assert m, pid
        r = r[:m.end(2)] + "".join(f', "{x}"' for x in n["book_ids"]) + r[m.end(2):]
    rows[k[0]] = r
    open(path, "w", encoding="utf-8").write("\n".join(rows))

# further search names for books the atlas already had
for bid, more in SRC.get("aliases", {}).items():
    hits = [f"{APP}/data/{cc}/books.js" for cc in os.listdir(f"{APP}/data") if bid in ids(f"{APP}/data/{cc}/books.js")]
    assert len(hits) == 1, bid
    rows = open(hits[0], encoding="utf-8").read().split("\n")
    k = [i for i, r in enumerate(rows) if r.startswith(f'  {{ id: "{bid}"')]
    m = re.search(r'(aliases: \[)([^\]]*)(\])', rows[k[0]])
    assert len(k) == 1 and m, bid
    rows[k[0]] = rows[k[0]][:m.end(2)] + "".join(", " + json.dumps(x, ensure_ascii=False) for x in more) + rows[k[0]][m.end(2):]
    open(hits[0], "w", encoding="utf-8").write("\n".join(rows))

with open(f"{APP}/docs/photo-credits.md", "a", encoding="utf-8") as f:
    f.writelines(credits)
print(len(SRC["books"]), "books,", len(SRC["places"]), "places,", len(SRC["quotes"]), "excerpts,", len(SRC["scenes"]), "scene notes")
