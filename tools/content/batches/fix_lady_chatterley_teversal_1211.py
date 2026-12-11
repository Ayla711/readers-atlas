"""12-11: Lady Chatterley's Lover moves from Shipley Hall (named in the novel, but only in one episode of chapter 11) to
Teversal Manor, Nottinghamshire, the house generally taken as the model for Wragby Hall: the village's old names
include 'Tevershall', the novel's pit village (Wikipedia, Teversal); the Friends of Teversal and Ashfield District
Council's visitor site both call the manor the inspiration or setting for Wragby Hall. The Shipley pin, which held only
this book, is removed with its photo and credit row.

usage: <venv python> -I fix_lady_chatterley_teversal_1211.py <app_dir> <folder with 73144.txt> <960px photo>
"""
import os, sys
from PIL import Image

APP, TX, PHOTO = sys.argv[1:4]
sys.path.insert(0, APP + "/tools/content")
import batchlib as b
b.init(APP, TX, "uk", "2026-12-11")

OLD, PID = "uk-shipley-hall", "uk-teversal-manor"

# 1. take out the Shipley place and the line: each is the last record of its file, under its own 12-11 marker
for f, marker in (("places.js", "12-11: Shipley Hall (Lady Chatterley's Lover)"), ("lines.js", "12-11: Lady Chatterley's Lover")):
    p = b.data(f); s = open(p, encoding="utf-8").read()
    i = s.rindex(",\n  // —— " + marker + " ——\n")
    tail = s[i:]
    assert tail.count("\n  { id: ") == 1 and (OLD in tail), f
    open(p, "w", encoding="utf-8").write(s[:i] + "\n];\n")
os.remove(f"{APP}/images/places/{OLD}.jpg")
cp = f"{APP}/docs/photo-credits.md"
rows = open(cp, encoding="utf-8").read().split("\n")
keep = [r for r in rows if not r.startswith("| Site of Shipley Hall")]
assert len(keep) == len(rows) - 1
open(cp, "w", encoding="utf-8").write("\n".join(keep))

# 2. the Teversal place, with its photo
im = Image.open(PHOTO).convert("RGB")
w, h = 800, round(im.height * 800 / im.width)
im.resize((w, h), Image.LANCZOS).save(f"{APP}/images/places/{PID}.jpg", quality=82)
SRC = ("https://en.wikipedia.org/wiki/Teversal ; https://en.wikipedia.org/wiki/Teversal_Manor ; "
       "https://teversal-manorroom.org/about/ ('the house is said to be the inspiration for Wragby Hall') ; "
       "https://discoverashfield.co.uk/places-to-visit/teversal-village/ ('the fictional setting for Wragby Hall')")
place = b.PROTO(
    PID, "Teversal Manor, Teversal, Nottinghamshire", "诺丁汉郡 · 特弗瑟尔庄园", 53.1513, -1.2792,
    "Teversal Manor (Wikipedia infobox)", "https://en.wikipedia.org/wiki/Teversal_Manor",
    "Wragby Hall, Clifford and Connie Chatterley's house in Lady Chatterley's Lover, is generally taken to be modelled on "
    "this small seventeenth-century manor in Teversal, about 5 km west of Mansfield, and the novel's pit village, "
    "Tevershall, carries one of the village's own old names. The local heritage group and the district council's visitor "
    "site both call the manor the model for Wragby; Lawrence himself never said so, and in the novel Wragby is an "
    "eighteenth-century house. The manor was once the home of the Molyneux and Carnarvon families and is now divided into private homes; "
    "the photo looks up its drive from the gate",
    "《查泰莱夫人的情人》里克利福德和康妮住的勒格贝府，一般认为原型是这座 17 世纪的小庄园。它在曼斯菲尔德以西约 5 公里的"
    "特弗瑟尔村，小说里的矿工村叫“特弗瑟尔”（Tevershall），正是这个村子历史上的一个旧名。当地的遗产团体和区政府的旅游网站"
    "都说它是勒格贝府的原型；不过劳伦斯本人没有这样说过，小说里的勒格贝府也写成了 18 世纪的房子。庄园先后是莫利纽克斯家和卡那封家的宅邸，"
    "现在分成了几户私人住宅；照片是从大门口望向车道和庄园",
    fact_source=SRC,
    photo={"file": f"images/places/{PID}.jpg", "width": w, "height": h, "author": "Enchufla Con Clave",
           "license": "CC BY-SA 4.0", "license_url": "https://creativecommons.org/licenses/by-sa/4.0",
           "source": "https://commons.wikimedia.org/wiki/File:Teversal_Manor,_Buttery_Lane,_Teversal,_Mansfield_(4).jpg",
           "alt_en": "The gateway and drive of Teversal Manor", "alt_zh": "特弗瑟尔庄园的大门和车道"})

# 3. the line: the opening description of Wragby and Tevershall in chapter 2
text = b.prose(73144, "Wragby was a long low old house", "blank dreariness.")
line = b.L("lcl-1", "lady-chatterleys-lover", PID, "Chapter 2", "第 2 章", text, ["Wragby", "Tevershall village"], 73144)
print(text)

b.append(b.data("places.js"), [place], "12-11: Teversal Manor (Lady Chatterley's Lover; replaces Shipley Hall)")
b.append(b.data("lines.js"), [line], "12-11: Lady Chatterley's Lover")
with open(cp, "a", encoding="utf-8") as f:
    f.write("| Teversal Manor (Lady Chatterley's Lover) | Enchufla Con Clave | "
            "[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) | "
            "[Commons](https://commons.wikimedia.org/wiki/File:Teversal_Manor,_Buttery_Lane,_Teversal,_Mansfield_(4).jpg) |\n")
print("ok", w, h)
