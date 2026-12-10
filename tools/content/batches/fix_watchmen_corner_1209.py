"""12-09: Watchmen moves from Northampton (its writer's home town, a tie the owner found too shallow) to the corner of
West 40th Street and Seventh Avenue in Manhattan, the corner at the centre of the comic: in chapter 5 Rorschach tells
Moloch to leave a note in the trash can opposite the Gunga Diner "at 40th and 7th"; Bernard's newsstand, the Gunga
Diner and the Utopia cinema stand there; the supporting characters converge there at the end of chapter 11 and chapter
12 opens on the dead there. The Northampton pin held only this book and is removed with its picture.
Usage: <python with Pillow> -I fix_watchmen_corner_1209.py <app_dir> <downloaded 960px thumbnail>"""
import json, os, re, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b
APP, IMG = sys.argv[1], sys.argv[2]; HERE = os.path.dirname(os.path.abspath(__file__))
M = "12-09: Watchmen moved to the corner of 40th Street and Seventh Avenue (tools/content/batches/fix_watchmen_corner_1209.py)"
OLD_PID, PID, OLD_LID, LID = "uk-northampton-alan-moore", "us-40th-street-seventh-avenue", "uk-watchmen-1", "us-watchmen-1"
SRC = ("http://www.readingwatchmen.com/2012/05/watchmen-chapter-v-page-6.html (Chapter V, page 6, panel 3: 'The manner in which "
       "Rorschach can be contacted – leaving a note in the trash can opposite the Gunga Diner') ; "
       "https://scrapsfromtheloft.com/movies/watchmen-chapter-one-transcript/ (Rorschach: 'contact me by leaving note, trash can "
       "opposite Gunga Diner, at 40th and 7th') ; "
       "https://ia601902.us.archive.org/32/items/AnnotatedWatchmen/Annotated%20Watchmen.pdf (fan annotations: 'the newsstand "
       "corner of 40th and 7th'; 'The Diner is across from the Utopia'; 'Bernard the newsvendor'; chapter 12, page 4: 'Mass death "
       "and spattered blood at the Gunga Diner') ; "
       "https://chocelot.blogspot.com/2024/01/neighborhood-watchmen-street-where-it.html ('The last few pages of issue #11 show many "
       "of the series' supporting characters converging by chance at that intersection'; 'The first few pages of issue #12 describe "
       "the aftermath')")
note_en = ("The corner of West 40th Street and Seventh Avenue in Midtown Manhattan. In chapter 5 of Watchmen, Rorschach tells "
           "Moloch to leave him a note in the trash can opposite the Gunga Diner, at 40th and 7th. Bernard's newsstand, the Gunga "
           "Diner and the Utopia cinema all stand at this corner in the comic; at the end of chapter 11 many of the supporting "
           "characters converge here, and chapter 12 opens on the dead lying here. The picture looks along 40th Street from "
           "Seventh Avenue, in May 2023")
note_zh = ("曼哈顿中城，西 40 街和第七大道的交叉口。《守望者》第五章里，罗夏对摩洛克说，有事就把纸条留在“甘加餐馆对面的垃圾桶”里，"
           "就在 40 街和第七大道。漫画里伯纳德的报摊、甘加餐馆和乌托邦影院都在这个街口；第十一章末，一群配角在这里不期而遇，"
           "第十二章开头写的就是倒在这里的死者。照片是 2023 年 5 月从第七大道看 40 街")
# 1. the old line and the old place come out of data/uk (each was the only record under the 12-08 marker, which goes too)
MARK = "  // —— 12-08: comics moved off city pins (tools/content/batches/fix_comics_city_pins_1208.py) ——\n"
for f, rid in (("lines.js", OLD_LID), ("places.js", OLD_PID)):
    p = f"{APP}/data/uk/{f}"; s = open(p, encoding="utf-8").read()
    m = re.search(r'^  \{ id: "' + rid + r'".*\n', s, re.M); assert m; s = s[:m.start()] + s[m.end():]
    assert s.endswith(",\n" + MARK + "];\n"), f; s = s[: -len(",\n" + MARK + "];\n")] + "\n];\n"
    open(p, "w", encoding="utf-8").write(s)
os.remove(f"{APP}/images/places/{OLD_PID}.jpg")
# 2. the new place in data/us, with its picture
b.init(APP, "", "us", "2026-12-09")
rec = b.ORIG(PID, "West 40th Street and Seventh Avenue, Manhattan (Watchmen)", "曼哈顿 · 西 40 街和第七大道路口（《守望者》）",
             40.7548, -73.9877, "West 40th Street and Seventh Avenue", "camera position of the Commons photo taken at the corner "
             "(GPS 40.754786, -73.987717) and of 'Parsons David Schwartz Fashion Education Center 560 Seventh Avenue.jpg' "
             "('560 Seventh Avenue at the corner of West 40th Street', GPS 40.754663, -73.987768)", note_en, note_zh, fact_source=SRC)
im = Image.open(IMG).convert("RGB")
im = im.resize((800, round(im.height * 800 / im.width)), Image.LANCZOS); assert im.width >= im.height
rel = f"images/places/{PID}.jpg"; im.save(f"{APP}/{rel}", "JPEG", quality=82, optimize=True, progressive=True)
src = "https://commons.wikimedia.org/wiki/File:40th_Street_(Manhattan)_from_7th_Avenue_(May_2023).JPG"
rec["photo"] = {"file": rel, "width": im.width, "height": im.height, "author": "Benoît Prieur", "license": "CC0",
                "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en", "source": src,
                "alt_en": "West 40th Street seen from Seventh Avenue, Manhattan, May 2023", "alt_zh": "从第七大道看曼哈顿西 40 街，2023 年 5 月"}
b.append(b.data("places.js"), [rec], M)
# 3. the line, rewritten for its new place
jp = os.path.join(HERE, "batch7_1208.json"); d = json.load(open(jp, encoding="utf-8"))
l = next(x for x in d["lines"] if x["id"] == OLD_LID)
en_a, zh_a = "It is pinned on Northampton, the home town of its writer", "这部作品挂在编剧的家乡北安普敦"
assert en_a in l["text_en"] and zh_a in l["text_zh"]
l = dict(l, id=LID, place_id=PID,
         text_en=l["text_en"].replace(en_a, "It is pinned on the corner of 40th Street and Seventh Avenue, where the newsstand and the Gunga Diner of the story stand"),
         text_zh=l["text_zh"].replace(zh_a, "这部作品挂在故事里报摊和甘加餐馆所在的街口：40 街和第七大道"),
         highlight_en=["40th Street and Seventh Avenue"], highlight_zh=["40 街和第七大道"],
         fact_source=l["fact_source"].replace(" ; https://en.wikipedia.org/wiki/Alan_Moore", "") + " ; " + SRC)
b.append(b.data("lines.js"), [b.S(l["id"], l["book_id"], l["place_id"], l["location"], l["location_zh"], l["text_en"], l["text_zh"], l["highlight_en"], l["highlight_zh"], l["fact_source"])], M)
# 4. the batch record and the photo credits follow
d["lines"] = [l if x["id"] == OLD_LID else x for x in d["lines"]]
d["places"] = [x for x in d["places"] if x["id"] != OLD_PID] + [{"id": PID, "country": "us", "name": rec["name"], "name_zh": rec["name_zh"], "lat": rec["lat"], "lon": rec["lon"], "place_type": "original", "note_en": note_en, "note_zh": note_zh, "fact_source": SRC}]
json.dump(d, open(jp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
p = f"{APP}/docs/photo-credits.md"; s = open(p, encoding="utf-8").read()
s = re.sub(r"^\| Northampton \(Alan Moore's home town\) \|.*\n", "", s, flags=re.M)
s += f"| {rec['name']} | Benoît Prieur | [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en) | [Commons]({src}) |\n"
open(p, "w", encoding="utf-8").write(s)
print("moved watchmen")
