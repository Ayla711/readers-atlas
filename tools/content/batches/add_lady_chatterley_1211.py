"""12-11: Lady Chatterley's Lover, missing from the atlas (found through the Le Monde 100 check). Pinned on Shipley
Hall, Derbyshire, which the novel names: in chapter 11 Connie calls on Squire Winter there, and after his death the
heirs pull it down for a housing estate. The real hall was demolished in 1943 (Wikipedia, Shipley Hall).

usage: <venv python> -I add_lady_chatterley_1211.py <app_dir> <folder with 73144.txt> <960px photo>
"""
import sys
from PIL import Image

APP, TX, PHOTO = sys.argv[1:4]
sys.path.insert(0, APP + "/tools/content")
import batchlib as b
b.init(APP, TX, "uk", "2026-12-11")

PID = "uk-shipley-hall"
im = Image.open(PHOTO).convert("RGB")
w, h = 800, round(im.height * 800 / im.width)
im.resize((w, h), Image.LANCZOS).save(f"{APP}/images/places/{PID}.jpg", quality=82)

book = b.B("lady-chatterleys-lover", "Lady Chatterley's Lover", "查泰莱夫人的情人", "D. H. Lawrence", "劳伦斯", "1928", 73144)

place = b.ORIG(
    PID, "Site of Shipley Hall, Shipley Country Park, Derbyshire", "德比郡 · 希普利庄园旧址（希普利乡村公园）",
    52.9937, -1.3486, "Shipley Hall (Wikipedia infobox)", "https://en.wikipedia.org/wiki/Shipley_Hall",
    "Shipley Hall, near Heanor and Ilkeston, was the seat of the Miller Mundy family, who owned the collieries around it. "
    "Lady Chatterley's Lover names it: in chapter 11 Connie calls on Clifford's godfather, the old coal-owner Leslie "
    "Winter, at Shipley Hall, and when he dies his heirs pull it down and run up a housing estate on the park. In the "
    "same chapter Connie reflects that 'Fritchley was gone, Eastwood was gone, Shipley was going'; Eastwood, where "
    "Lawrence was born, is about 4 km away. The real hall, damaged by subsidence from the mines, was demolished in 1943. "
    "Its foundations are laid out in what is now Shipley Country Park; the photo shows them, with a tower left from the "
    "estate behind",
    "希普利庄园在德比郡的希纳和伊尔克斯顿附近，原是米勒·芒迪家族的宅邸，周围的煤矿也归这家所有。《查泰莱夫人的情人》"
    "直接写到了它：第十一章里，康妮去希普利庄园拜访克利福德的教父、老矿主莱斯利·温特；温特死后，继承人把庄园拆掉，"
    "在园子里盖起了住宅区。同一章里康妮想到，“弗里奇利没了，伊斯特伍德没了，希普利也要没了”；劳伦斯的出生地伊斯特伍德"
    "离这里约 4 公里。真实的庄园因为采煤造成的地面沉降，在 1943 年被拆除，今天是希普利乡村公园，庄园的地基用矮墙标了出来。"
    "照片拍的就是这片地基，后面是庄园留下的一座塔楼",
    fact_source="https://en.wikipedia.org/wiki/Shipley_Hall ; https://en.wikipedia.org/wiki/Lady_Chatterley%27s_Lover",
    photo={"file": f"images/places/{PID}.jpg", "width": w, "height": h, "author": "Alan Murray-Rust",
           "license": "CC BY-SA 2.0", "license_url": "https://creativecommons.org/licenses/by-sa/2.0",
           "source": "https://commons.wikimedia.org/wiki/File:The_site_of_Shipley_Hall_-_geograph.org.uk_-_5469096.jpg",
           "alt_en": "The laid-out foundations of Shipley Hall, with a tower of the old estate behind",
           "alt_zh": "希普利庄园用矮墙标出的地基，后面是庄园留下的塔楼"})

text = b.paras(73144, ("The heirs at once gave out", "The Shipley Hall Estate!"),
               ("Within a year of Connie's last call", "twelve months before."))
line = b.L("lcl-1", "lady-chatterleys-lover", PID, "Chapter 11", "第 11 章", text, ["Shipley Hall Estate"], 73144)
print(text)

b.append(b.data("books.js"), [book], "12-11: Lady Chatterley's Lover")
b.append(b.data("places.js"), [place], "12-11: Shipley Hall (Lady Chatterley's Lover)")
b.append(b.data("lines.js"), [line], "12-11: Lady Chatterley's Lover")
with open(f"{APP}/docs/photo-credits.md", "a", encoding="utf-8") as f:
    f.write("| Site of Shipley Hall, Shipley Country Park (Lady Chatterley's Lover) | Alan Murray-Rust | "
            "[CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0) | "
            "[Commons](https://commons.wikimedia.org/wiki/File:The_site_of_Shipley_Hall_-_geograph.org.uk_-_5469096.jpg) |\n")
print("ok", w, h)
