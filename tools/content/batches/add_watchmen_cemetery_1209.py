"""12-09: a film-location pin for Watchmen: St Peter's Cemetery in New Westminster, where Zack Snyder's 2009 film shot the
Comedian's (Edward Blake's) funeral. One source names the cemetery for the scene (movie-locations.com); the owner chose
to add it. The only free photo near it is captioned "Grave yard in New Westminster" and cannot be tied to this cemetery
(Fraser Cemetery is next door), so its caption stays neutral.
Usage: <python with Pillow> -I add_watchmen_cemetery_1209.py <app_dir> <downloaded 960px thumbnail>"""
import os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b
APP, IMG = sys.argv[1], sys.argv[2]
M = "12-09: Watchmen film location, the Comedian's funeral (tools/content/batches/add_watchmen_cemetery_1209.py)"
PID = "ca-st-peters-cemetery-watchmen"
SRC = ("https://movie-locations.com/movies/w/Watchmen.php (Watchmen, 2009, director Zack Snyder; 'After his brutal murder, the "
       "funeral of Edward Blake is held at St Peter's Cemetery, 100 Richmond Street in New Westminster, where the eastern entrance, "
       "just south of Alberta Street, was fancied up with some stone pillars and a wrought iron gate. As Moloch leaves and walks "
       "north up Richmond Street, the maskless Rorschach (Jackie Earle Haley), carrying his 'End is Nigh' banner, watches silently.') ; "
       "https://stpeterscemetery.ca/contact/ ('150 Richmond Street New Westminster, BC V3L 4B3') ; "
       "https://www.imdb.com/title/tt0409459/locations/ ('New Westminster, British Columbia, Canada') ; "
       "https://en.wikipedia.org/wiki/Watchmen ('Dreiberg, Veidt, and Manhattan attend Blake's funeral')")
scene_zh = ("扎克·施奈德 2009 年把阿兰·摩尔和戴夫·吉本斯的漫画《守望者》拍成电影，在不列颠哥伦比亚省温哥华一带拍摄。"
            "笑匠爱德华·布莱克的葬礼就在新威斯敏斯特的这座圣彼得墓园拍摄，墓园东门为拍摄临时加了石柱和铁门；"
            "摩洛克离开时沿里士满街往北走，没戴面具的罗夏举着“末日将至”的牌子在一旁默默看着。"
            "漫画里，德赖伯格、维德和曼哈顿博士都来参加了布莱克的葬礼。照片是 2011 年 7 月在附近拍的一处墓地")
scene_en = ("Zack Snyder's 2009 film of Alan Moore and Dave Gibbons's Watchmen was shot around Vancouver, British Columbia. "
            "The funeral of Edward Blake, the Comedian, was filmed here at St Peter's Cemetery in New Westminster, where the eastern "
            "entrance was dressed with stone pillars and a wrought-iron gate for the shoot; as Moloch leaves and walks north up "
            "Richmond Street, the maskless Rorschach, carrying his 'End is Nigh' banner, watches silently. In the comic, Dreiberg, "
            "Veidt and Doctor Manhattan attend Blake's funeral. The picture shows a cemetery nearby, in July 2011")
b.init(APP, "", "ca", "2026-12-09")
rec = b.P(PID, "St Peter's Cemetery, New Westminster (the Comedian's funeral in Watchmen)", "新威斯敏斯特 · 圣彼得墓园（《守望者》里笑匠的葬礼）",
          49.2230443, -122.9002457, "St. Peter's Cemetery, New Westminster", "OpenStreetMap (Nominatim) 'St. Peter's Cemetery, McBride Sapperton, "
          "New Westminster', centre of the cemetery area", "film_location",
          adaptation={"title": "Watchmen", "year": 2009, "kind": "电影"}, scene=scene_zh, scene_en=scene_en, book_ids=["watchmen"], fact_source=SRC)
im = Image.open(IMG).convert("RGB")
im = im.resize((800, round(im.height * 800 / im.width)), Image.LANCZOS); assert im.width >= im.height
rel = f"images/places/{PID}.jpg"; im.save(f"{APP}/{rel}", "JPEG", quality=82, optimize=True, progressive=True)
src = "https://commons.wikimedia.org/wiki/File:Grave_yard_in_New_Westminster,_New_Westminster_-_panoramio.jpg"
rec["photo"] = {"file": rel, "width": im.width, "height": im.height, "author": "Weixi Zeng", "license": "CC BY-SA 3.0",
                "license_url": "https://creativecommons.org/licenses/by-sa/3.0", "source": src,
                "alt_en": "A cemetery lawn with flat grave markers in New Westminster, July 2011",
                "alt_zh": "新威斯敏斯特一处墓地的草坪和平放的墓碑，2011 年 7 月"}
b.append(b.data("places.js"), [rec], M)
with open(f"{APP}/docs/photo-credits.md", "a", encoding="utf-8") as fh:
    fh.write(f"| {rec['name']} | Weixi Zeng | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) | [Commons]({src}) |\n")
print("added", PID)
