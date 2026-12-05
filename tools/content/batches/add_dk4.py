"""12-05: Denmark, The Little Mermaid: one quotation added, the ending (the book had none), and a clearer photo for the statue at
Langelinie. Danish text from Danish Wikisource (Den lille Havfrue, 1837, public domain); English and Chinese are our own
translations. The photo (CC0, Gary Lee Todd) shows the statue during its 2010 loan to the Shanghai Expo; the sculpture
itself (Edvard Eriksen, died 1959) is in copyright in Denmark until 2030, which the place note and docs/photo-credits.md say.

Usage: python3 -I tools/content/batches/add_dk4.py <app_dir>"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b
APP = sys.argv[1]; DATE = "2026-12-05"
b.init(APP, "", "dk", DATE)
def Q(id, loc, loc_zh, orig, hl_orig, en, hl_en, zh, hl_zh):
    for text, hls in ((orig, hl_orig), (en, hl_en), (zh, hl_zh)):
        for h in hls: assert h in text, (id, h)
    return dict(id=id, book_id="little-mermaid", place_ids=["dk-little-mermaid"], location=loc, location_zh=loc_zh,
                text_orig=orig, highlight_orig=hl_orig, text_en=en, highlight_en=hl_en, text_zh=zh, highlight_zh=hl_zh, translation="own",
                status="draft", checked=f"Danish Wikisource, Den lille Havfrue, {DATE}")
lines = [
    Q("dk-lm-3", "Ending", "结尾", "Nu steeg Solen frem af Havet. Straalerne faldt saa mildt og varmt paa det dødskolde Havskum og den lille Havfrue følte ikke til Døden, hun saae den klare Sol, og oppe over hende svævede hundrede gjennemsigtige, deilige Skabninger; hun kunde gjennem dem see Skibets hvide Seil og Himlens røde Skyer, deres Stemme var Melodie, men saa aandig, at intet menneskeligt Øre kunde høre den, ligesom intet jordisk Øie kunde see dem; uden Vinger svævede de ved deres egen Lethed gjennem Luften. Den lille Havfrue saae, at hun havde et Legeme som de, det hævede sig meer og meer op af Skummet.", ["Skummet"],
      "Now the sun rose out of the sea. Its rays fell so mild and warm on the deathly cold sea foam, and the little mermaid did not feel death; she saw the bright sun, and above her floated hundreds of lovely transparent beings; through them she could see the ship's white sails and the red clouds of the sky. Their voice was melody, but so ethereal that no human ear could hear it, just as no earthly eye could see them; without wings they floated through the air by their own lightness. The little mermaid saw that she had a body like theirs; it rose higher and higher out of the foam.", ["foam"],
      "这时太阳从海里升起来了。阳光温柔而暖和地照在冰冷的泡沫上，小美人鱼并没有感到死亡；她看见明亮的太阳，看见头顶上飘着几百个透明的、美丽的生命；透过她们，她能看见船上的白帆和天上的红云。她们的声音是和谐的音乐，可是那样空灵，人的耳朵听不见，正如尘世的眼睛也看不见她们；她们没有翅膀，只凭自身的轻盈在空中飘浮。小美人鱼发现自己也有了和她们一样的身体，正从泡沫里渐渐升起来。", ["泡沫"]),
]
have = set(re.findall(r'\{ id: "([^"]+)"', open(b.data("lines.js"), encoding="utf-8").read()))
assert not {l["id"] for l in lines} & have
b.append(b.data("lines.js"), lines, "12-05: The Little Mermaid, the ending (tools/content/batches/add_dk4.py)")
p = b.data("places.js"); s = open(p, encoding="utf-8").read()
i = s.index('{ id: "dk-little-mermaid"'); j = s.index("\n", i); line = s[i:j]
old_zh = "埃里克森的妻子埃莉娜是他的模特"; old_en = "Eriksen's wife Eline was his model"
assert old_zh in line and old_en in line
line = line.replace(old_zh, old_zh + "。照片是 2010 年铜像借展上海世博会时拍的").replace(old_en, old_en + ". The photo shows the statue during its loan to the Shanghai Expo in 2010")
k = line.index("photo: {"); e = line.index("}", k)
photo = {"file": "images/places/dk-little-mermaid.jpg", "width": 800, "height": 533, "author": "Gary Lee Todd", "license": "CC0", "license_url": "https://creativecommons.org/publicdomain/zero/1.0/", "source": "https://commons.wikimedia.org/wiki/File:Expo_2010_Denmark_Pavilion-_Little_Mermaid_Statue_from_Copenhagen_Harbor_01.jpg", "alt_en": "The Little Mermaid on her rock, photographed at the Shanghai Expo in 2010", "alt_zh": "岩石上的小美人鱼像，2010 年摄于上海世博会"}
line = line[:k] + "photo: " + b.js(photo) + line[e + 1:]
open(p, "w", encoding="utf-8").write(s[:i] + line + s[j:])
c = "docs/photo-credits.md"; t = open(os.path.join(APP, c), encoding="utf-8").read().split("\n")
n = [x for x, l in enumerate(t) if l.startswith("| The Little Mermaid, Langelinie |")]; assert len(n) == 1
t[n[0]] = "| The Little Mermaid, Langelinie | Gary Lee Todd | [CC0](https://creativecommons.org/publicdomain/zero/1.0/) | [Commons](" + photo["source"] + ") (photo CC0; the sculpture by Edvard Eriksen is in copyright in Denmark until 2030) |"
open(os.path.join(APP, c), "w", encoding="utf-8").write("\n".join(t))
print(len(lines), "lines added; photo replaced")
