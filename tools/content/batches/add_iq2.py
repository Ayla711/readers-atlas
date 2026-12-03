"""12-03: Iraq, second pack. The first Iraqi table (12-03) used only the Arab Writers Union and Banipal lists; The
National's lists of the most important Arabic novels of the 20th and 21st centuries (A3, as in the Algerian, Syrian,
Jordanian and Saudi tables) were then added to it. With them Abdul Rahman Majeed al-Rubaie's The Tattoo Mark (1972;
12th on the Arab Writers Union list, on The National's 20th-century list) qualifies, and its setting has been found:
al-Rubaie took his birthplace, Nasiriyah, as the stage of the novel and named its hero Karim al-Nasiri after it. Scene
note in our own words. (The Long Way Back, also on The National's list, now qualifies by the rule and is no longer
an exception; that only changes the table, tools/selection/spec_iq.py.)

Usage: python3 -I tools/content/batches/add_iq2.py <app_dir> tools/content/batches/coords/add_iq2.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
def C(pid):
    c = CO[pid]; return c["lat"], c["lon"], c["st"], c["su"]
def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
b.init(APP, "", "iq", DATE)

books = [
    dict(id="tattoo-rubaie", title="The Tattoo Mark", title_zh="文身", title_orig="الوشم", author="Abdul Rahman Majeed al-Rubaie",
         author_zh="阿卜杜勒-拉赫曼·马吉德·鲁拜伊", year="1972", orig_lang="ar", public_domain=False, source_url=None,
         aliases=["Al-Washm", "Tattoo", "The Tattoo", "Karim al-Nasiri"]),
]

places = [
    b.ORIG("iq-nasiriyah", "Nasiriyah", "纳西里耶", *C("iq-nasiriyah"),
        "City on the Euphrates in southern Iraq, capital of Dhi Qar province. Abdul Rahman Majeed al-Rubaie (1939–2023) was born here, studied art in Baghdad and was imprisoned for his leftist writing after the Baathist coup of 1963; he later settled in Tunisia. He made Nasiriyah the stage of his first novel, The Tattoo Mark (1972), and named its hero, Karim al-Nasiri, after the city. The novel is 12th on the Arab Writers Union's list of the 105 best Arabic novels of the 20th century and on The National's list of the most important Arabic novels of that century. The photo shows the city's Bahoo auditorium in 1962. The pin is the city",
        "伊拉克南部幼发拉底河边的城市，济加尔省首府。阿卜杜勒-拉赫曼·马吉德·鲁拜伊（1939—2023）生在这里，在巴格达学美术，1963 年复兴党政变后因左翼文章入狱，后来定居突尼斯。他把纳西里耶作为第一部小说《文身》（1972）的舞台，主人公卡里姆·纳西里的名字也取自这座城。这部小说在阿拉伯作家联合会“20 世纪最佳阿拉伯语小说 105 部”里排第 12，也进了《国民报》“20 世纪最重要的阿拉伯语小说”名单。照片是 1962 年城里的巴胡礼堂。图钉标在城里"),
]

lines = [
    b.S("iq-tm-1", "tattoo-rubaie", "iq-nasiriyah", "The novel as a whole", "全书",
        "Between the revolution of 1958 and 1967, Karim al-Nasiri, a young Iraqi who has joined one party after another and longs to be a hero of the revolution, is arrested. Prison breaks him: he comes out a different man, sickened, defeated and without principles, his old and new selves at war, and he drifts into drink and affairs with women, looking back at the life he had before the prison walls closed round him.",
        "1958 年革命到 1967 年之间，伊拉克青年卡里姆·纳西里先后加入过好几个政党，一心想当革命英雄，后来被捕了。监狱把他压垮了：出来时他已经换了一个人，厌恶、颓丧、没有了原则，新旧两个自我互相厮杀；他沉溺于酒和女人，回望着被关进监狱之前的那段生活。",
        ["Karim al-Nasiri"], ["卡里姆·纳西里"], "https://en.wikipedia.org/wiki/The_Tattoo_Mark ; https://www.youm7.com/story/2020/2/10/100-رواية-عربية-الوشم-شهادة-عبد-الرحمن-مجيد-الربيعى-عن/4623932 ; https://www.omandaily.om/ampArticle/1135587"),
]

allb = set()
for f in glob.glob(os.path.join(APP, "data", "*", "books.js")): allb |= ids_in(f)
assert not {x["id"] for x in books} & allb
assert not {p["id"] for p in places} & ids_in(b.data("places.js")) and {p["id"] for p in places} == set(CO)
assert not {l["id"] for l in lines} & ids_in(b.data("lines.js"))
for l in lines: assert l["book_id"] in {x["id"] for x in books} and l["place_ids"][0] in set(CO), l["id"]

if __name__ == "__main__":
    M = "12-03: second pack, The Tattoo Mark (tools/content/batches/add_iq2.py)"
    b.append(b.data("books.js"), books, M); b.append(b.data("places.js"), places, M); b.append(b.data("lines.js"), lines, M)
    print(len(books), "books,", len(places), "places,", len(lines), "lines")
