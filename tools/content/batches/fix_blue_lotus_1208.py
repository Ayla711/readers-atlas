"""12-08: The Blue Lotus moves from the Shanghai pin to a new pin on the Hergé Museum in Louvain-la-Neuve (the owner's
call: the city pin was a poor fit). Rewrites the records in batch7_1208.json as well, so that file stays the source.
Usage: python3 -I fix_blue_lotus_1208.py <app_dir>"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b
APP = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
W = "https://en.wikipedia.org/wiki/"
M = "12-08: The Blue Lotus moved to the Hergé Museum (tools/content/batches/fix_blue_lotus_1208.py)"
place = {"id": "be-herge-museum", "country": "be", "name": "Hergé Museum, Louvain-la-Neuve", "name_zh": "新鲁汶 · 埃尔热博物馆", "lat": 50.6712, "lon": 4.613, "place_type": "pilgrimage",
 "coord_source": "English Wikipedia 'Musée Hergé', article coordinates",
 "note_en": "A museum in Louvain-la-Neuve devoted to the life and work of Georges Remi, who signed himself Hergé and created The Adventures of Tintin. It was designed by the French architect Christian de Portzamparc and opened in June 2009; its address, Rue Labrador 26, is Tintin's first home in the books. The Blue Lotus is pinned here and not on Shanghai, where its story is set",
 "note_zh": "新鲁汶的一座博物馆，纪念乔治·雷米的生平和作品；他的笔名是埃尔热，《丁丁历险记》的作者。博物馆由法国建筑师克里斯蒂安·德·波尔藏帕克设计，2009 年 6 月开馆；门牌“拉布拉多街 26 号”正是书里丁丁最早的住址。《蓝莲花》的故事发生在上海，这里把它挂在博物馆",
 "book_ids": ["the-blue-lotus"],
 "fact_source": W + "Mus%C3%A9e_Herg%C3%A9 ('a museum in Louvain-la-Neuve, Belgium, dedicated to the life and work of the cartoonist Georges Remi, who wrote under the pen name Hergé, creator of the series of comic albums The Adventures of Tintin'; 'Its address is \"Rue Labrador 26\", Tintin's first home in the books. It was designed by the French architect Christian de Portzamparc ... and opened in June 2009')"}
line = {"id": "be-blue-lotus-1", "book_id": "the-blue-lotus", "place_id": "be-herge-museum", "location": "The work as a whole", "location_zh": "全书",
 "text_en": "The Blue Lotus is the fifth of Hergé's Adventures of Tintin, first serialised from August 1934 to October 1935. A visitor from Shanghai comes to find Tintin in India and is struck by a poisoned dart before he can finish his message; Tintin and his dog Snowy travel to Shanghai, where he survives several attempts on his life. In making it Hergé took new care over accuracy, much influenced by his close friend Zhang Chongren, a Chinese student in Belgium. Le Monde's list of the hundred books of the twentieth century includes it. It is pinned on the Hergé Museum",
 "text_zh": "《蓝莲花》是埃尔热《丁丁历险记》的第五部，1934 年 8 月到 1935 年 10 月连载。一个从上海来的人到印度找丁丁，话没说完就中了毒镖；丁丁带着小狗白雪去了上海，在那里几次遭人暗算。画这一部时，埃尔热头一回下功夫查证，他的好友、在比利时留学的中国学生张充仁对他影响很大。《世界报》的二十世纪一百本书里有它。这部作品挂在埃尔热博物馆",
 "highlight_en": ["Hergé Museum"], "highlight_zh": ["埃尔热博物馆"],
 "fact_source": W + "The_Blue_Lotus (infobox: 'origdate=9 August 1934 – 17 October 1935'; 'Tintin is approached by a visitor from Shanghai in China ... is hit by a dart dipped in Rajaijah ... Tintin and his Fox Terrier Snowy travel to Shanghai ... Surviving several attempts on his life'; 'Hergé exhibited a newfound emphasis on accuracy and documentation ... He was heavily influenced by his close friend Zhang Chongren, a Chinese student studying in Belgium') ; " + W + "Le_Monde%27s_100_Books_of_the_Century"}

# the Shanghai line goes
p = f"{APP}/data/cn/lines.js"; s = open(p, encoding="utf-8").read()
m = re.search(r'^  \{ id: "cn-blue-lotus-1".*\n', s, re.M); assert m
s = s[:m.start()] + s[m.end():]
s = re.sub(r'\n[^\n]*12-08: comics and manga[^\n]*\n(?=\];?\s*$|\s*$)', "\n", s)   # a batch comment left with nothing under it
open(p, "w", encoding="utf-8").write(s)
b.init(APP, "", "be", "2026-12-08")
b.append(b.data("places.js"), [b.PIL(place["id"], place["name"], place["name_zh"], place["lat"], place["lon"], place["name"], place["coord_source"],
                                     place["note_en"], place["note_zh"], place["book_ids"], fact_source=place["fact_source"])], M)
b.append(b.data("lines.js"), [b.S(line["id"], line["book_id"], line["place_id"], line["location"], line["location_zh"], line["text_en"], line["text_zh"],
                                  line["highlight_en"], line["highlight_zh"], line["fact_source"])], M)
# keep batch7_1208.json in step
jp = os.path.join(HERE, "batch7_1208.json"); d = json.load(open(jp, encoding="utf-8"))
d["lines"] = [line if l["id"] == "cn-blue-lotus-1" else l for l in d["lines"]]
if not any(x["id"] == place["id"] for x in d["places"]): d["places"].append(place)
json.dump(d, open(jp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("moved")
