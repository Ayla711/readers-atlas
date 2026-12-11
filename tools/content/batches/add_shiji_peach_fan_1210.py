"""12-10: two books that place notes already named but the atlas lacked: the Shiji (Records of the Grand Historian)
and The Peach Blossom Fan. Both excerpts are cut verbatim from zh.wikisource (wikitext saved locally), not typed.

usage: <venv python> -I add_shiji_peach_fan_1210.py <app_dir> <shiji130.json> <thf_yuyun.json> <temple 960px jpg>
"""
import json, re, sys
from PIL import Image

APP, SHIJI, THF, PHOTO = sys.argv[1:5]
sys.path.insert(0, APP + "/tools/content")
import batchlib as b
b.init(APP, "", "cn", "2026-12-10")

def wikitext(path):
    s = json.load(open(path, encoding="utf-8"))["parse"]["wikitext"]
    return re.sub(r"\{\{(?:\+\+|--)\|([^}]*)\}\}", r"\1", s)   # unwrap the {{++|…}} line templates

def cut(text, start, end):
    i = text.index(start); j = text.index(end, i)
    return text[i:j + len(end)]

WS = "https://zh.wikisource.org/wiki/"
shiji = cut(wikitext(SHIJI), "遷生龍門", "過梁、楚以歸。")
fan = cut(wikitext(THF), "俺曾見金陵玉殿鶯啼曉", "將五十年興亡看飽。")
assert "【" not in fan
fan = re.sub(r"([，。])", r"\1\n", fan).strip()   # one clause to a line, as the song is sung
assert fan.count("\n") == 8, fan

books = [
    dict(id="shiji", title="Records of the Grand Historian (Shiji)", title_zh="史记", title_orig="史記", author="Sima Qian",
         author_zh="司马迁", author_orig="司馬遷", year="late 2nd–early 1st century BC", orig_lang="zh", public_domain=True,
         source_url=WS + "史記"),
    dict(id="peach-blossom-fan", title="The Peach Blossom Fan", title_zh="桃花扇", title_orig="桃花扇", author="Kong Shangren",
         author_zh="孔尚任", author_orig="孔尚任", year="1699", orig_lang="zh", public_domain=True, source_url=WS + "桃花扇"),
]

# photo: 800 px wide, q82
im = Image.open(PHOTO).convert("RGB")
w, h = 800, round(im.height * 800 / im.width)
im.resize((w, h), Image.LANCZOS).save(f"{APP}/images/places/cn-sima-qian-temple.jpg", quality=82)

place = b.PIL(
    "cn-sima-qian-temple", "Temple and Tomb of Sima Qian, Hancheng, Shaanxi", "陕西韩城 · 司马迁祠墓", 35.3712, 110.4071,
    "File:Tombstone of Sima Qian (20250113111453).jpg (Wikimedia Commons, photo location)",
    "https://commons.wikimedia.org/wiki/File:Tombstone_of_Sima_Qian_(20250113111453).jpg",
    "The temple and tomb of Sima Qian stand on the Hanyi slope at Zhichuan, in Hancheng, Shaanxi; the temple was first built in "
    "309, under the Jin. In the last chapter of the Shiji, his own afterword, Sima Qian writes that he was born at Longmen; "
    "Longmen is usually placed in today's Hancheng, though one account puts it across the Yellow River at Hejin in Shanxi. "
    "The photo, taken in January 2025, shows one of the temple's halls, its steles lined up under the eaves",
    "陕西韩城芝川镇的韩奕坡上，有司马迁的祠和墓，祠始建于晋永嘉三年（309 年）。《史记》最后一篇《太史公自序》里，"
    "司马迁说自己“生龙门”；龙门一般认为在今韩城，也有一说在黄河对岸的山西河津。照片是 2025 年 1 月拍的祠中一座殿，"
    "廊下立着历代碑刻",
    ["shiji"],
    fact_source="https://zh.wikipedia.org/wiki/司马迁 ; https://en.wikipedia.org/wiki/Sima_Qian",
    photo={"file": "images/places/cn-sima-qian-temple.jpg", "width": w, "height": h, "author": "N509FZ",
           "license": "CC BY-SA 4.0", "license_url": "https://creativecommons.org/licenses/by-sa/4.0",
           "source": "https://commons.wikimedia.org/wiki/File:Temple_of_Sima_Qian,_Hancheng_(20250113111702).jpg",
           "alt_en": "A hall of the Temple of Sima Qian in Hancheng, with steles under its eaves",
           "alt_zh": "韩城司马迁祠中的一座殿，廊下立着碑刻"})

def simp(s, table):
    for a, z in table:
        s = s.replace(a, z)
    return s

SHIJI_ZH = simp(shiji, [("遷", "迁"), ("龍門", "龙门"), ("陽", "阳"), ("歲", "岁"), ("則", "则"), ("誦", "诵"), ("遊", "游"),
                        ("會稽", "会稽"), ("闚", "窥"), ("於", "于"), ("講業", "讲业"), ("齊", "齐"), ("魯", "鲁"),
                        ("觀", "观"), ("遺風", "遗风"), ("鄉", "乡"), ("鄒", "邹"), ("嶧", "峄"), ("戹", "厄"),
                        ("過", "过"), ("歸", "归")])
FAN_ZH = simp(fan, [("見", "见"), ("鶯", "莺"), ("啼曉", "啼晓"), ("開", "开"), ("誰", "谁"),
                    ("樓", "楼"), ("賓", "宾"), ("這", "这"),
                    ("風", "风"), ("覺", "觉"), ("將", "将"), ("興亡", "兴亡"), ("飽", "饱")])
for t in (SHIJI_ZH, FAN_ZH):
    print(t, "\n")

lines = [
    dict(id="cn-shiji-1", book_id="shiji", place_ids=["cn-sima-qian-temple"],
         location="Chapter 130, the Grand Historian's Afterword", location_zh="卷一百三十《太史公自序》",
         text_orig=shiji, highlight_orig=["遷生龍門"],
         text_en="Qian was born at Longmen, and farmed and herded on the sunny side of the river and the hills. At ten he "
                 "could recite the old texts. At twenty he travelled south to the Yangtze and the Huai, climbed Kuaiji to "
                 "search out the cave of Yu, peered at Jiuyi, and floated down the Yuan and the Xiang; north, he forded the "
                 "Wen and the Si, studied in the capitals of Qi and Lu, saw the ways Confucius had left behind, and joined "
                 "the archery rites at Zou and Yi; he met hardship at Po, Xue and Pengcheng, and came home by way of Liang "
                 "and Chu.",
         highlight_en=["Qian was born at Longmen"], text_zh=SHIJI_ZH, highlight_zh=["迁生龙门"],
         translation="own", status="draft", checked=f"Wikisource {WS}史記/卷130, 2026-12-10"),
    dict(id="cn-thf-1", book_id="peach-blossom-fan", place_ids=["cn-qinhuai"],
         location="Scene 40, continued: 'Lingering Notes', the song 'Lament for the South'",
         location_zh="续四十出《余韵》·《哀江南》末曲", text_orig=fan, highlight_orig=["秦淮水榭"],
         text_en="I once saw orioles sing at dawn in the jade halls of Jinling,\nand flowers open early by the pavilions on "
                 "the Qinhuai;\nwho knew it would all melt away like ice?\nI watched him raise his red towers,\nI watched him "
                 "feast his guests,\nI watched his towers fall.\nOn this heap of green moss and blue tiles\nI once slept the "
                 "sleep of the gay and idle;\nfifty years of rise and fall I have seen enough of.",
         highlight_en=["the Qinhuai"], text_zh=FAN_ZH, highlight_zh=["秦淮水榭"],
         translation="own", status="draft", checked=f"Wikisource {WS}桃花扇/餘韻, 2026-12-10"),
]
for l in lines:
    for k in ("orig", "en", "zh"):
        for hl in l["highlight_" + k]:
            assert hl in l["text_" + k], (l["id"], hl)

b.append(b.data("books.js"), books, "12-10: books named in place notes")
b.append(b.data("places.js"), [place], "12-10: Sima Qian's temple and tomb")
b.append(b.data("lines.js"), lines, "12-10: Shiji and The Peach Blossom Fan")

with open(f"{APP}/docs/photo-credits.md", "a", encoding="utf-8") as f:
    f.write("| Temple and Tomb of Sima Qian, Hancheng (Records of the Grand Historian) | N509FZ | "
            "[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) | "
            "[Commons](https://commons.wikimedia.org/wiki/File:Temple_of_Sima_Qian,_Hancheng_(20250113111702).jpg) |\n")
print("ok", w, h)
