"""12-05: Flipped had no excerpt because its one place is a film location (Virginia Park, Ann Arbor). The reader agreed 12-05
to hang the book on a real place instead: the author's home town, San Luis Obispo, with the scene note on it.
Run from the repo root: python3 -I tools/content/batches/add_flipped_place_1205.py"""
import os, re, sys
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); import batchlib as b
b.init(os.getcwd(), os.path.join(os.getcwd(), "cache/pg"), "us", "2026-12-05")
W = "https://en.wikipedia.org/wiki/"
place = b.PIL("us-san-luis-obispo", "San Luis Obispo, California", "圣路易斯奥比斯波", 35.27416667, -120.66305556,
    "San Luis Obispo, California (Wikipedia)", W + "San_Luis_Obispo,_California",
    "Wendelin Van Draanen, who taught high-school maths and computer science before she wrote full time, lives in San Luis Obispo on California's Central Coast. Flipped (2001), told in turn by Juli and Bryce, has no real counterpart on the map for its neighbourhood, so it is hung here, on the author's home town. The photo shows the town's Spanish mission, founded in 1772",
    "范·德拉嫩专职写作之前在中学教数学和计算机，如今住在加州中部海岸的圣路易斯奥比斯波。《怦然心动》（2001）由朱莉和布莱斯轮流讲述，书里的街区在地图上找不到真实的对应地点，所以挂在作者生活的这座城市。照片是城里 1772 年建立的西班牙传教站",
    ["us-flipped"], fact_source=W + "Wendelin_Van_Draanen",
    photo={"file": "images/places/us-san-luis-obispo.jpg", "width": 800, "height": 533, "author": "Rennett Stowe", "license": "CC BY 2.0",
           "license_url": "https://creativecommons.org/licenses/by/2.0", "source": "https://commons.wikimedia.org/wiki/File:Mission_San_Luis_Obispo.jpg",
           "alt_en": "Mission San Luis Obispo de Tolosa", "alt_zh": "圣路易斯奥比斯波传教站"})
line = dict(id="flipped-s1", kind="scene", book_id="us-flipped", place_ids=["us-san-luis-obispo"], location="The novel", location_zh="全书",
    text_en="In elementary school Juli Baker climbs her beloved sycamore tree and will not come down when men arrive to cut it; she is carried off her perch and the tree is felled. Bryce, who stayed out of her protest, later finds an old newspaper story about it and begins to see her differently.",
    text_zh="小学时，朱莉爬上她心爱的那棵梧桐树，工人来砍树时她怎么也不肯下来，最后被人强行抱下树，树还是被砍倒了。当时置身事外的布莱斯，后来翻到一篇报道这件事的旧报纸，开始重新看待她。",
    highlight_en=["sycamore tree"], highlight_zh=["梧桐树"], status="draft", fact_source=W + "Flipped_(novel)")
for path, e in ((b.data("places.js"), place), (b.data("lines.js"), line)):
    assert e["id"] not in set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read())), e["id"]
b.append(b.data("places.js"), [place], "12-05: San Luis Obispo, the author's town, so Flipped has a real place for its excerpt")
b.append(b.data("lines.js"), [line], "12-05: Flipped's scene note, on San Luis Obispo")
print("ok")
