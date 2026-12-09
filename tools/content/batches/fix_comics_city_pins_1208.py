"""12-08: three comics come off the big-city pins they were hung on (the owner's rule: do not force a comic onto the
large city where its story merely happens). Watchmen moves from New York City to Northampton, Alan Moore's home town;
Jimmy Corrigan from Chicago to Jackson Park, the site of the 1893 World's Columbian Exposition; My Favorite Thing Is
Monsters from Chicago to the Art Institute of Chicago, which appears in the book. batch7_1208.json is rewritten to match.
Usage: python3 -I fix_comics_city_pins_1208.py <app_dir>"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b
APP = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
W = "https://en.wikipedia.org/wiki/"
M = "12-08: comics moved off city pins (tools/content/batches/fix_comics_city_pins_1208.py)"
places = [
 {"id": "uk-northampton-alan-moore", "country": "uk", "name": "Northampton (Alan Moore's home town)", "name_zh": "北安普敦（阿兰·摩尔的家乡）", "lat": 52.2303748, "lon": -0.8937527, "place_type": "pilgrimage",
  "coord_source": "English Wikipedia 'Northampton', article coordinates", "city": True, "book_ids": ["watchmen"],
  "note_en": "The county town of Northamptonshire, on the River Nene. Alan Moore, who wrote Watchmen, was born here and has spent his whole life in the town; he has said that his stories draw heavily on his experience of living here, and his novel Jerusalem (2016) is set in it. Watchmen itself takes place in an alternative New York of 1985, so it is pinned on its writer's town and not on that city. The picture shows All Saints' Church in the town centre",
  "note_zh": "北安普敦郡的郡治，在宁河边。《守望者》的编剧阿兰·摩尔生在这里，一辈子都住在这座城里；他说过自己的故事很多取自在这里的生活，他的长篇小说《耶路撒冷》（2016）写的就是这座城。《守望者》的故事发生在另一个 1985 年的纽约，这里不把它挂在纽约，而是挂在编剧的家乡。照片是市中心的诸圣教堂",
  "fact_source": W + "Alan_Moore (infobox: 'birth_place = Northampton, England'; 'In 2016, he published Jerusalem: a 1,266-page experimental novel set in his hometown of Northampton'; 'He has lived a significant portion of his life in Northampton, England, and he has said in various interviews that his stories draw heavily from his experiences living there'; caption: 'the town where Moore has spent his entire life') ; " + W + "Northampton ('the county town of Northamptonshire ... situated on the River Nene')"},
 {"id": "us-jackson-park-chicago", "country": "us", "name": "Jackson Park, Chicago (site of the 1893 World's Columbian Exposition)", "name_zh": "芝加哥 · 杰克逊公园（1893 年世界哥伦布博览会旧址）", "lat": 41.783, "lon": -87.58, "place_type": "original",
  "coord_source": "English Wikipedia 'Jackson Park (Chicago)', article coordinates",
  "note_en": "A park on the shore of Lake Michigan on the South Side of Chicago, laid out in 1871 and remodelled in 1893 as the site of the World's Columbian Exposition. Chris Ware's Jimmy Corrigan, the Smartest Kid on Earth has a long sequence set at that fair, following Jimmy's grandfather as a lonely child. The picture, taken in 1893, looks west across the Grand Basin and the Court of Honor",
  "note_zh": "芝加哥南区密歇根湖边的公园，1871 年设计，1893 年为举办世界哥伦布博览会改建。克里斯·韦尔的《吉米·科瑞根：地球上最聪明的小子》里有一大段就发生在这届博览会上，写的是吉米的祖父孤单的童年。照片摄于 1893 年，隔着大水池向西看荣誉广场",
  "fact_source": W + "Jackson_Park_(Chicago) ('an urban park on the shore of Lake Michigan on the South Side of Chicago ... designed in 1871 by Frederick Law Olmsted and Calvert Vaux and remodeled in 1893 to serve as the site of the World's Columbian Exposition') ; " + W + "Jimmy_Corrigan,_the_Smartest_Kid_on_Earth ('an extended historical sequence set during the 1893 World's Columbian Exposition in Chicago, following Jimmy's grandfather as a lonely child living with an abusive father')"},
 {"id": "us-art-institute-of-chicago", "country": "us", "name": "Art Institute of Chicago (My Favorite Thing Is Monsters)", "name_zh": "芝加哥艺术博物馆（《我最爱的是怪物》）", "lat": 41.87944444, "lon": -87.62388889, "place_type": "original",
  "coord_source": "English Wikipedia 'Art Institute of Chicago', article coordinates",
  "note_en": "An art museum in Grant Park, founded in 1879. It appears in Emil Ferris's graphic novel My Favorite Thing Is Monsters: her parents were both artists, and as a child growing up in Chicago's Uptown she often came here with them. The picture shows the main building from Michigan Avenue",
  "note_zh": "格兰特公园里的美术馆，1879 年创办。埃米尔·费里斯的图像小说《我最爱的是怪物》里就有它：她的父母都是画家，她在芝加哥上城区长大，小时候常跟着他们来这里。照片是从密歇根大道看主楼",
  "fact_source": W + "My_Favorite_Thing_Is_Monsters ('The graphic novel is set in Chicago during the late 1960s, and Ferris grew up in Chicago's Uptown neighborhood. Her parents were both artists, and she would often visit the Art Institute of Chicago, which is featured in the graphic novel, with them') ; " + W + "Art_Institute_of_Chicago ('an art museum in Grant Park, Chicago ... Founded in 1879')"}]
moves = {"us-watchmen-1": ("uk-watchmen-1", "uk-northampton-alan-moore"), "us-jimmy-corrigan-1": ("us-jimmy-corrigan-1", "us-jackson-park-chicago"), "us-monsters-1": ("us-monsters-1", "us-art-institute-of-chicago")}
edits = {"us-watchmen-1": [("Time magazine put the book on its list of the hundred best English-language novels published since 1923", "Time magazine put the book on its list of the hundred best English-language novels published since 1923. It is pinned on Northampton, the home town of its writer", ["Northampton"]),
                           ("《时代》周刊把它列进 1923 年以来一百部最佳英语小说", "《时代》周刊把它列进 1923 年以来一百部最佳英语小说。这部作品挂在编剧的家乡北安普敦", ["北安普敦"])],
         "us-jimmy-corrigan-1": [("set at the 1893 World's Columbian Exposition in Chicago, which", "set at the 1893 World's Columbian Exposition in Chicago, held in Jackson Park, which", ["Jackson Park"]),
                                 ("穿插着一大段 1893 年芝加哥世界哥伦布博览会的往事", "穿插着一大段 1893 年芝加哥世界哥伦布博览会的往事，会场就在杰克逊公园", ["杰克逊公园"])],
         "us-monsters-1": [("and her love of monsters and horror", "and her love of monsters and horror; the Art Institute of Chicago, where her artist parents often took her, appears in the book", ["Art Institute of Chicago"]),
                           ("和她对怪物、恐怖片的喜爱", "和她对怪物、恐怖片的喜爱；当画家的父母常带她去的芝加哥艺术博物馆也画进了书里", ["芝加哥艺术博物馆"])]}
jp = os.path.join(HERE, "batch7_1208.json"); d = json.load(open(jp, encoding="utf-8"))
new_lines = []
for l in d["lines"]:
    if l["id"] in moves:
        (en_a, en_b, hen), (zh_a, zh_b, hzh) = edits[l["id"]]
        assert en_a in l["text_en"] and zh_a in l["text_zh"], l["id"]
        nid, pid = moves[l["id"]]
        old = l["id"]; l = dict(l, id=nid, place_id=pid, text_en=l["text_en"].replace(en_a, en_b), text_zh=l["text_zh"].replace(zh_a, zh_b), highlight_en=hen, highlight_zh=hzh)
        if old == "us-monsters-1": l["fact_source"] += " ; ('she would often visit the Art Institute of Chicago, which is featured in the graphic novel')"
        if old == "us-jimmy-corrigan-1": l["fact_source"] += " ; " + W + "Jackson_Park_(Chicago)"
        if old == "us-watchmen-1": l["fact_source"] += " ; " + W + "Alan_Moore"
        new_lines.append((old, l))
# remove the old lines from the data
p = f"{APP}/data/us/lines.js"; s = open(p, encoding="utf-8").read()
for old, _ in new_lines:
    m = re.search(r'^  \{ id: "' + re.escape(old) + r'".*\n', s, re.M); assert m, old; s = s[:m.start()] + s[m.end():]
open(p, "w", encoding="utf-8").write(s)
# New York loses the book and the sentence that was added for it
p = f"{APP}/data/us/places.js"; s = open(p, encoding="utf-8").read()
for a in ['"flowers-for-algernon", "nuestra-america", "supernatural-horror-in-literature", "watchmen"]']:
    assert s.count(a) == 1, a; s = s.replace(a, a.replace(', "watchmen"', ""))
for a in ["。阿兰·摩尔和戴夫·吉本斯的漫画《守望者》，从 1985 年 10 月 12 日纽约警探调查一桩命案开始", ". Watchmen, the comic by Alan Moore and Dave Gibbons, opens on 12 October 1985 with New York detectives investigating a murder"]:
    assert s.count(a) == 1, a; s = s.replace(a, "")
open(p, "w", encoding="utf-8").write(s)
for cc in ("uk", "us"):
    b.init(APP, "", cc, "2026-12-08")
    recs = []
    for x in places:
        if x["country"] != cc: continue
        args = (x["id"], x["name"], x["name_zh"], x["lat"], x["lon"], x["name"], x["coord_source"], x["note_en"], x["note_zh"])
        recs.append(b.PIL(*args, x["book_ids"], fact_source=x["fact_source"], city=True) if x["place_type"] == "pilgrimage" else b.ORIG(*args, fact_source=x["fact_source"]))
    b.append(b.data("places.js"), recs, M)
    ls = [l for _, l in new_lines if l["id"].startswith(cc + "-")]
    b.append(b.data("lines.js"), [b.S(l["id"], l["book_id"], l["place_id"], l["location"], l["location_zh"], l["text_en"], l["text_zh"], l["highlight_en"], l["highlight_zh"], l["fact_source"]) for l in ls], M)
byold = dict(new_lines)
d["lines"] = [byold.get(l["id"], l) for l in d["lines"]]
d["places"] += [x for x in places if not any(y["id"] == x["id"] for y in d["places"])]
d["existing_book_ids"] = {}; d["place_note_updates"] = {}
json.dump(d, open(jp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("moved 3")
