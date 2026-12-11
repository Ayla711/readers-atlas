"""12-11: Yu Qiuyu was missing from the atlas. His best-known book, A Bitter Journey through Culture (文化苦旅, 1992), goes
on a new pin at the Mogao Caves, Dunhuang, the subject of two of its essays, 'The Taoist's Pagoda' and 'Mogao Caves'.
The book is in copyright, so the line is a scene note, not a quotation.

usage: <venv python> -I add_yu_qiuyu_1211.py <app_dir> <mogao 960px jpg>
"""
import sys
from PIL import Image

APP, PHOTO = sys.argv[1:3]
sys.path.insert(0, APP + "/tools/content")
import batchlib as b
b.init(APP, "", "cn", "2026-12-11")

books = [
    dict(id="a-bitter-journey-through-culture", title="A Bitter Journey through Culture", title_zh="文化苦旅",
         title_orig="文化苦旅", author="Yu Qiuyu", author_zh="余秋雨", author_orig="余秋雨", year="1992", orig_lang="zh",
         public_domain=False, source_url=None),
]

# photo: 800 px wide, q82
im = Image.open(PHOTO).convert("RGB")
w, h = 800, round(im.height * 800 / im.width)
im.resize((w, h), Image.LANCZOS).save(f"{APP}/images/places/cn-mogao.jpg", quality=82)

SRC = "https://commons.wikimedia.org/wiki/File:Mogao_Caves_(42265422972).jpg"
place = b.ORIG(
    "cn-mogao", "Mogao Caves, Dunhuang, Gansu", "甘肃敦煌 · 莫高窟", 40.0372, 94.8042,
    "Mogao Caves (English Wikipedia, coordinates)", "https://en.wikipedia.org/wiki/Mogao_Caves",
    "The Buddhist cave temples of Mogao, cut into a cliff southeast of Dunhuang. In 1900 the Taoist Wang Yuanlu, who lived "
    "at the caves, found the sealed library cave (now Cave 17), with tens of thousands of manuscripts and paintings from "
    "the 4th to the 11th century; from 1907 he sold large parts of it to Aurel Stein and other foreign explorers. Yu "
    "Qiuyu's A Bitter Journey through Culture has two essays on this place, 'The Taoist's Pagoda' and 'Mogao "
    "Caves'. The photo shows cave fronts in the cliff, with a pavilion built against it",
    "敦煌东南崖壁上开凿的佛教石窟。1900 年，住在莫高窟的道士王圆箓发现了封存的藏经洞（今第 17 窟），里面有 4 至 11 世纪的"
    "文书、绢画等数万件；1907 年起，他把其中大量卖给了斯坦因等外国探险者。余秋雨《文化苦旅》中的《道士塔》《莫高窟》两篇"
    "写的就是这里。照片是崖壁上的窟口和一座倚崖而建的楼阁",
    fact_source="https://zh.wikipedia.org/wiki/莫高窟 ; https://zh.wikipedia.org/wiki/王圆箓 ; "
                "https://zh.wikipedia.org/wiki/文化苦旅",
    photo={"file": "images/places/cn-mogao.jpg", "width": w, "height": h, "author": "David Stanley",
           "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0", "source": SRC,
           "alt_en": "Cave fronts in the cliff at Mogao, with a pavilion built against it",
           "alt_zh": "莫高窟崖壁上的窟口和倚崖而建的楼阁"})

lines = [
    b.S("cn-bjc-s1", "a-bitter-journey-through-culture", "cn-mogao", "The Taoist's Pagoda", "《道士塔》",
        "Yu Qiuyu writes of Wang Yuanlu, the Taoist who lived at the Mogao Caves and sold the manuscripts of the library "
        "cave to foreign explorers in the early 1900s, and grieves over what was lost; critics have since faulted the "
        "essay for getting parts of Wang's story wrong.",
        "余秋雨写住在莫高窟的道士王圆箓：20 世纪初，他把藏经洞的经卷卖给了外国探险者，余秋雨为这场损失深感痛惜；"
        "后来也有人指出，文中对王圆箓的描写与史实有不少出入。",
        ["the Mogao Caves"], ["莫高窟"], "https://zh.wikipedia.org/wiki/王圆箓"),
]

b.append(b.data("books.js"), books, "12-11: Yu Qiuyu")
b.append(b.data("places.js"), [place], "12-11: Mogao Caves")
b.append(b.data("lines.js"), lines, "12-11: A Bitter Journey through Culture")

with open(f"{APP}/docs/photo-credits.md", "a", encoding="utf-8") as f:
    f.write(f"| Mogao Caves, Dunhuang (A Bitter Journey through Culture) | David Stanley | "
            f"[CC BY 2.0](https://creativecommons.org/licenses/by/2.0) | [Commons]({SRC}) |\n")
print("ok", w, h)
