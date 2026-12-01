"""11-30: France, one pilgrimage place: the grave of Albert Camus at Lourmarin, which puts The Stranger and The Plague
on France's map. Both books are set in Algeria and their records, places and scene notes are in data/dz; before this
no place in France pointed at them, so Camus was missing from the French portrait (docs/selection-rubric.md
section 13) although The Stranger is the third-ranked French book on thegreatestbooks.org.

France is a pack country (packs/fr, tools/import_pack.py). A re-import was not possible on the day (Project Gutenberg
answered 503 to the text checks), so the record is appended to data/fr/places.js here and written into
packs/fr/places.json and packs/fr/photos.json as well, so that the pack and the data stay the same and the next
re-import keeps it. The photo itself is attached with tools/content/photos/attach_photos.py.

Coordinates: French Wikipedia, article coordinates (coords/add_fr_1130.json).

Usage: python3 -I add_fr_1130.py <app_dir> <coords.json>"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
b.init(APP, "", "fr", "")

PID = "fr-lourmarin-cemetery"
c = CO[PID]
EN = ("Camus bought a house in this village of the Luberon in 1958 with the money of his Nobel Prize, and was writing The First Man here "
      "when he was killed in a car crash on 4 January 1960, on the road back to Paris; the book was left unfinished. He lies in the small "
      "cemetery at the edge of the village beside his wife Francine, under a rough stone cut with his name and dates, among rosemary and "
      "irises. The Stranger and The Plague are set in Algeria, where he was born and grew up; in France this is where readers come to find him")
ZH = ("1958 年，加缪用诺贝尔奖的奖金在吕贝隆山区的这座村子买了房子，在这里写《第一个人》；1960 年 1 月 4 日，他在返回巴黎的路上死于车祸，"
      "书没有写完。他葬在村边的小墓园里，身旁是妻子弗朗辛，一块粗石上只刻着姓名和生卒年，四周长着迷迭香和鸢尾。《局外人》和《鼠疫》写的是他出生、"
      "长大的阿尔及利亚；在法国，读者来这里看他")
SRC = "https://fr.wikipedia.org/wiki/Cimetière_de_Lourmarin ; https://provence-alpes-cotedazur.com/en/get-inspired/lourmarin-the-secret-land-of-albert-camus/"
BOOKS = ["the-stranger", "the-plague"]
place = b.PIL(PID, "Grave of Albert Camus, Lourmarin", "卢尔马兰 · 加缪墓", c["lat"], c["lon"], c["st"], c["su"], EN, ZH, BOOKS, fact_source=SRC)
PHOTO = {"commons_file": "File:Camus Grab bei Lourmarin in Südfrankreich.jpg",
         "alt_en": "The gravestone of Albert Camus in Lourmarin cemetery", "alt_zh": "卢尔马兰墓园里加缪的墓石", "crop": None}

old = set(re.findall(r'\{ id: "([^"]+)"', open(b.data("places.js"), encoding="utf-8").read()))
assert PID not in old
dz = set(re.findall(r'\{ id: "([^"]+)"', open(f"{APP}/data/dz/books.js", encoding="utf-8").read()))
assert all(i in dz for i in BOOKS), BOOKS

def pack(name, change):
    """a pack file rewritten as the importer's tools write it (2-space JSON); refuses a file that is not in that form"""
    p = f"{APP}/packs/fr/{name}"
    s = open(p, encoding="utf-8").read()
    d = json.loads(s)
    assert json.dumps(d, ensure_ascii=False, indent=2) + "\n" == s, name
    change(d)
    open(p + ".new", "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
    os.replace(p + ".new", p)

def add_place(d):
    assert all(x["id"] != PID for x in d)
    d.append({"id": PID, "name": place["name"], "name_zh": place["name_zh"], "lat": place["lat"], "lon": place["lon"],
              "place_type": "pilgrimage", "note_en": EN, "note": ZH, "coord_checked": place["coord_checked"], "fact_source": SRC,
              "book_ids": BOOKS})

def add_photo(d):
    assert PID not in d
    d[PID] = PHOTO

if __name__ == "__main__":
    b.append(b.data("places.js"), [place], "11-30: the grave of Camus (tools/content/batches/add_fr_1130.py; also in packs/fr)")
    pack("places.json", add_place)
    pack("photos.json", add_photo)
    print("1 place")
