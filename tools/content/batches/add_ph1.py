"""12-02: the Philippines (tools/selection/ph.md; the reader chose on 12-01 to open the countries not yet covered, the
great literatures first, 5 to 10 books each). No national poll or critics' list of the best Filipino books was found,
and by the rules no book qualifies: even Rizal's Noli Me Tangere has only the Rizal Law (required reading in every
high school) and 9,221 Goodreads ratings. On 12-02 the reader chose to take the classics as exceptions, as for Iran:
Noli Me Tangere and Florante at Laura (both required in school), and four novels with a national prize or wide
readership: Dekada '70, Smaller and Smaller Circles, America Is in the Heart and Po-on. All given as scene notes.
Places, with the reason for each:
- Rizal Shrine, Calamba (pilgrimage): San Diego in Noli Me Tangere is invented; Rizal was born here, in the same
  province of Laguna.
- Balagtas, Bulacan (pilgrimage): Francisco Balagtas's birthplace, renamed after him, for Florante at Laura.
- Plaza Miranda, Manila: the 1971 bombing that opens the decade of Dekada '70.
- Payatas, Quezon City: the murders of Smaller and Smaller Circles.
- Binalonan, Pangasinan: Carlos Bulosan's town, where America Is in the Heart begins.
- Rosales, Pangasinan: where the family of Po-on settles, F. Sionil Jose's town.
The map (data/ph/geo.js) merges Natural Earth's provinces and cities into the 17 regions as Natural Earth has them:
before the Bangsamoro region replaced the ARMM (2019) and before the Negros Island Region (2024).
Usage: python3 -I tools/content/batches/add_ph1.py <app_dir> tools/content/batches/coords/add_ph1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-02"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "ph", DATE)
ALL = {}
for f in glob.glob(f"{APP}/data/*/books.js"):
    for m in re.finditer(r'\{ id: "([^"]+)".*?author: "([^"]*)", author_zh: "([^"]*)"(?:.*?author_orig: "([^"]*)")?', open(f, encoding="utf-8").read()):
        ALL.setdefault(m.group(2), (m.group(2), m.group(3), m.group(4)))
def C(pid):
    c = CO[pid]; return c["lat"], c["lon"], c["st"], c["su"]
def BK(id, title, zh, orig, author, author_zh, year, lang, pd, aliases=()):
    a = ALL.get(author) or (author, author_zh, None)
    d = dict(id=id, title=title, title_zh=zh)
    if orig: d["title_orig"] = orig
    d.update(author=a[0], author_zh=a[1])
    if a[2]: d["author_orig"] = a[2]
    d.update(year=year, orig_lang=lang, public_domain=pd, source_url=None)
    if aliases: d["aliases"] = list(aliases)
    return d

books = [
    BK("noli-me-tangere", "Noli Me Tángere", "社会毒瘤", None, "José Rizal", "何塞·黎刹", "1887", "es", True, ["Touch Me Not", "The Social Cancer", "不许犯我", "Crisóstomo Ibarra", "Padre Dámaso"]),
    BK("florante-at-laura", "Florante and Laura", "弗洛兰特与劳拉", "Florante at Laura", "Francisco Balagtas", "弗朗西斯科·巴拉格塔斯", "1838", "tl", True, ["Florante at Laura", "Selya", "Albania"]),
    BK("dekada-70", "Dekada '70", "七十年代", None, "Lualhati Bautista", "卢阿哈蒂·包蒂斯塔", "1983", "tl", False, ["Amanda Bartolome"]),
    BK("smaller-and-smaller-circles", "Smaller and Smaller Circles", "越来越小的圆", None, "F. H. Batacan", "F. H. 巴塔坎", "2002", "en", False, ["Gus Saenz", "Jerome Lucero", "Payatas"]),
    BK("america-is-in-the-heart", "America Is in the Heart", "美国在心中", None, "Carlos Bulosan", "卡洛斯·布洛桑", "1946", "en", False, ["A Personal History"]),
    BK("po-on", "Po-on", "波恩", None, "F. Sionil José", "F. 西奥尼尔·何塞", "1984", "en", False, ["Rosales Saga", "Dusk", "Istak Samson"]),
]
OLD = []

places = [
    b.PIL("ph-rizal-shrine", "Rizal Shrine, Calamba: José Rizal's birthplace", "卡兰巴黎刹故居", *C("ph-rizal-shrine"),
        "Rebuilt two-storey stone house (bahay na bato) in Calamba, Laguna, where José Rizal was born on 19 June 1861; opened on 19 June 1950 to keep his belongings, and since 1998 given over to his childhood. His novel Noli Me Tángere (1887) follows Crisóstomo Ibarra home to the town of San Diego in Laguna; San Diego is invented, so the atlas places the book at Rizal's birthplace in the same province. The Rizal Law requires every high-school student in the country to read it and its sequel El filibusterismo (1891). The photo shows the house. The pin is the house",
        "拉古纳省卡兰巴一栋重建的两层石屋，何塞·黎刹 1861 年 6 月 19 日生在这里；1950 年 6 月 19 日开放，陈列他的遗物，1998 年起专门展示他的童年。他的小说《社会毒瘤》（1887）写克里索斯托莫·伊瓦拉回到拉古纳省的圣迭戈镇；圣迭戈是虚构的，所以地图把这本书放在同一省里黎刹的出生地。菲律宾的《黎刹法》规定全国高中生都要读它和续篇《起义者》（1891）。照片是故居。图钉标在故居",
        ["noli-me-tangere"]),
    b.PIL("ph-balagtas", "Balagtas, Bulacan: Francisco Balagtas's birthplace", "布拉干省巴拉格塔斯：巴拉格塔斯的故乡", *C("ph-balagtas"),
        "Town in Bulacan, formerly Bigaa, renamed in honour of the poet Francisco Balagtas, who was born in its barrio of Panginay. He wrote Florante at Laura (1838), an awit in twelve-syllable quatrains, while imprisoned in Manila, and dedicated it to Selya, his former sweetheart María Asunción Rivera; Filipino pupils read it in school, and debates in improvised verse are still called balagtasan after him. The photo shows a street on MacArthur Highway in the town. The pin is the town",
        "布拉干省的城镇，旧名比加阿，为纪念诗人弗朗西斯科·巴拉格塔斯而改名，他生在这里的潘吉奈村。他在马尼拉坐牢时写下《弗洛兰特与劳拉》（1838），一部每节四行、每行十二音节的叙事长诗，献给昔日的恋人玛丽亚·阿松森·里韦拉，诗里叫她“塞丽娅”；菲律宾学生在学校里都要读它，即兴的诗体辩论至今仍以他的名字叫作“巴拉格塔斯辩”。照片是镇上麦克阿瑟公路边的街景。图钉标在镇上",
        ["florante-at-laura"]),
    b.ORIG("ph-plaza-miranda", "Plaza Miranda, Quiapo, Manila", "马尼拉奎阿坡的米兰达广场", *C("ph-plaza-miranda"),
        "Square in front of Quiapo Church in Manila, the centre of political rallies before martial law; on 21 August 1971 two grenades thrown at a Liberal Party rally here killed nine people. In Lualhati Bautista's Dekada '70, grand prize of the 1983 Palanca Awards, the bombing of Plaza Miranda, the suspension of habeas corpus and the declaration of martial law are among the events a middle-class Manila family lives through. The photo shows the plaza and Quiapo Church. The pin is the square",
        "马尼拉奎阿坡教堂前的广场，戒严以前是政治集会的中心；1971 年 8 月 21 日，有人向自由党的集会投掷两枚手榴弹，炸死九人。卢阿哈蒂·包蒂斯塔的《七十年代》获 1983 年帕兰卡文学奖首奖，书里马尼拉一个中产之家亲历的，就有米兰达广场爆炸、人身保护令被中止和戒严令的颁布。照片是广场和奎阿坡教堂。图钉标在广场"),
    b.ORIG("ph-payatas", "Payatas, Quezon City", "奎松市帕亚塔斯", *C("ph-payatas"),
        "District of Quezon City, part of San Mateo, Rizal until 1949, that grew around the Payatas dumpsite, where some 2,000 scavengers make a living. F. H. Batacan's Smaller and Smaller Circles, grand prize for the English novel at the 1999 Palanca Awards and, once published in 2002, winner of the National Book Award, is set among the murders of young boys here. The photo shows the Payatas dumpsite in 2010. The pin is the district",
        "奎松市的一个区，1949 年以前属于黎刹省的圣马特奥，围绕帕亚塔斯垃圾场发展起来，约有两千名拾荒者靠它为生。F. H. 巴塔坎的《越来越小的圆》获 1999 年帕兰卡文学奖英文长篇首奖，2002 年出版后又得了国家图书奖，写的就是发生在这里的连环杀害男孩案。照片是 2010 年的帕亚塔斯垃圾场。图钉标在区里"),
    b.ORIG("ph-binalonan", "Binalonan, Pangasinan", "邦阿西楠省比纳洛南", *C("ph-binalonan"),
        "Town in Pangasinan where Carlos Bulosan was born. His semi-autobiographical America Is in the Heart (1946), regarded as the premier text of the Filipino-American experience, begins with his boyhood between his father's farm and his mother's barrio in Binalonan, before following him to the fisheries of the American Northwest and the fields of California. The town has a memorial and a street named after him. The photo shows the town hall. The pin is the town",
        "邦阿西楠省的城镇，卡洛斯·布洛桑生在这里。他的半自传体小说《美国在心中》（1946）被看作菲律宾裔美国人经历的头号文本，开头写他童年时往返于父亲的农田和母亲在比纳洛南的村子之间，后来才跟着他去了美国西北部的渔场和加州的农田。镇上有纪念他的碑和以他命名的街道。照片是镇政府。图钉标在镇上"),
    b.ORIG("ph-rosales", "Rosales, Pangasinan", "邦阿西楠省罗萨莱斯", *C("ph-rosales"),
        "Town in Pangasinan where F. Sionil José grew up and the setting of his five-novel Rosales Saga. Po-on (1984), the last of the five to be written but the first in the story, follows an Ilocano family that flees its barrio in the 1880s and finds a new home at Rosales. The photo shows rice fields in Rosales. The pin is the town",
        "邦阿西楠省的城镇，F. 西奥尼尔·何塞在这里长大，这里也是他五部曲“罗萨莱斯传奇”的舞台。《波恩》（1984）是五部里最后写成、故事上排在最前的一部，写一个伊洛卡诺家庭在 1880 年代离开故乡的村子，最后在罗萨莱斯落脚。照片是罗萨莱斯的稻田。图钉标在镇上"),
]

lines = [
    b.S("ph-nm-1", "noli-me-tangere", "ph-rizal-shrine", "The opening chapters", "开头几章",
        "Crisóstomo Ibarra, the mestizo son of the late Don Rafael Ibarra, comes home after seven years of study in Europe. At a reunion in Manila given by Kapitán Tiago, the friar Padre Dámaso, once parish priest of San Diego, treats him with open hostility; back in San Diego, Ibarra finds that his father's grave has been desecrated.",
        "已故的拉斐尔·伊瓦拉的混血儿子克里索斯托莫·伊瓦拉在欧洲读了七年书后回国。在蒂亚戈上尉于马尼拉为他办的接风宴上，曾任圣迭戈本堂神父的修士达马索对他毫不掩饰地敌视；回到圣迭戈，伊瓦拉发现父亲的坟墓遭到了亵渎。",
        ["San Diego"], ["圣迭戈"], W + "Noli_Me_T%C3%A1ngere_(novel) ; " + W + "Rizal_Shrine_(Calamba)"),
    b.S("ph-fl-1", "florante-at-laura", "ph-balagtas", "The story of Florante", "弗洛兰特的故事",
        "Florante, son of a princess and a royal adviser of Albania, leads Albania's army to help the kingdom of Crotone against the Persians. In Albania he falls in love with Laura, daughter of King Linceo, and when he returns from Crotone he sees a Persian flag flying over the city.",
        "弗洛兰特是阿尔巴尼亚一位公主和王室顾问的儿子，他率阿尔巴尼亚的军队去援助克罗托内王国抵抗波斯人。他在阿尔巴尼亚爱上了国王林塞奥的女儿劳拉；等他从克罗托内回来，却看见城头飘着波斯人的旗帜。",
        ["Persian flag"], ["波斯人的旗帜"], W + "Florante_at_Laura ; " + W + "Francisco_Balagtas"),
    b.S("ph-d7-1", "dekada-70", "ph-plaza-miranda", "The novel as a whole", "全书",
        "Amanda Bartolome, wife and mother of five boys in a middle-class Manila family, watches the 1970s unfold: the bombing of Plaza Miranda, the suspension of habeas corpus, martial law and the random arrests of political prisoners. The decade's changes push the family, and Amanda herself, to stand against the regime.",
        "阿曼达·巴托洛梅是马尼拉一个中产家庭的妻子，五个男孩的母亲。她看着 1970 年代一幕幕展开：米兰达广场爆炸、人身保护令被中止、戒严、政治犯被随意逮捕。这十年的变化把这个家庭、也把阿曼达自己，推向了反抗政权的一边。",
        ["Plaza Miranda"], ["米兰达广场"], W + "Lualhati_Bautista ; " + W + "Dekada_%2770_(novel)"),
    b.S("ph-ss-1", "smaller-and-smaller-circles", "ph-payatas", "The novel as a whole", "全书",
        "Young boys are being found murdered in Payatas, and the police do little. Two Jesuit priests who also do forensic work, Gus Saenz and Jerome Lucero, take on the case themselves with the help of the reporter Joanna Bonifacio, and track down the serial killer.",
        "帕亚塔斯接连发现男孩被杀，警方却没什么作为。两位兼做法医工作的耶稣会神父，古斯·萨恩斯和杰罗姆·卢塞罗，在记者乔安娜·博尼法西奥的帮助下亲自追查，最终找出了连环杀手。",
        ["Payatas"], ["帕亚塔斯"], W + "Smaller_and_Smaller_Circles ; " + W + "Payatas"),
    b.S("ph-ah-1", "america-is-in-the-heart", "ph-binalonan", "The book as a whole", "全书",
        "The narrator grows up poor between his father's farm and his mother's barrio in Binalonan, then sails for America. There he and other Filipinos meet prejudice and injustice, first in the fisheries of the Northwest and then in the fields of California; yet he holds that America is an unfinished ideal that everyone must work to build.",
        "叙述者在贫困中长大，往返于父亲的农田和母亲在比纳洛南的村子之间，后来远渡美国。在那里，他和其他菲律宾人先在西北部的渔场、后在加州的农田里饱受歧视和不公；可他依然认为，美国是一个尚未完成的理想，每个人都得出力把它建成。",
        ["Binalonan"], ["比纳洛南"], W + "America_Is_in_the_Heart ; " + W + "Binalonan"),
    b.S("ph-po-1", "po-on", "ph-rosales", "The novel as a whole", "全书",
        "In the 1880s Eustaquio \"Istak\" Salvador, a farmer, joins the Ilocanos fleeing their barrio, the family changing its name to Samson to escape the Guardia Civil. Their journey ends at Rosales in Pangasinan, under the care of the landowner Don Jacinto; Istak lives to see the Philippine Republic proclaimed, a joy that lasts only a moment.",
        "1880 年代，农民尤斯塔基奥·“伊斯塔克”·萨尔瓦多跟着出逃的伊洛卡诺人离开故乡的村子，全家为躲避西班牙宪兵改姓萨姆森。他们最终在邦阿西楠的罗萨莱斯落脚，受到地主唐·哈辛托的照应；伊斯塔克看到了菲律宾共和国的成立，那份喜悦却只维持了片刻。",
        ["Rosales"], ["罗萨莱斯"], W + "Po-on ; " + W + "Rosales,_Pangasinan"),
]
def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
all_books = set()
for f in glob.glob(os.path.join(APP, "data", "*", "books.js")): all_books |= ids_in(f)
new_b, new_p = {x["id"] for x in books}, {x["id"] for x in places}
assert not new_b & all_books, new_b & all_books
assert all(o in all_books for o in OLD)
assert new_p == set(CO), new_p ^ set(CO)
for l in lines: assert l["book_id"] in new_b | set(OLD) and l["place_ids"][0] in new_p, l["id"]
assert {l["book_id"] for l in lines} == new_b | set(OLD)

HEAD = "// Philippines, hand-written content (tools/content/batches/add_ph1.py, 2026-12-02).\n"
def write(name, key, entries, extra=""):
    os.makedirs(os.path.dirname(b.data(name)), exist_ok=True)
    with open(b.data(name) + ".new", "w", encoding="utf-8") as fh:
        fh.write(HEAD + extra + "window.RA_DATA = window.RA_DATA || {};\nwindow.RA_DATA." + key + " = [\n"
                 + ",\n".join("  " + b.obj(e) for e in entries) + "\n];\n")
    os.replace(b.data(name) + ".new", b.data(name))
if __name__ == "__main__":
    for f in ("books.js", "places.js", "lines.js"):
        assert not os.path.exists(b.data(f)), ("already there", f)
    write("books.js", "books", books)
    write("places.js", "places", places, "// Each place's admin-1 region is worked out from its coordinates by app.js.\n")
    write("lines.js", "lines", lines)
    print(len(books), "books,", len(places), "places,", len(lines), "lines")
